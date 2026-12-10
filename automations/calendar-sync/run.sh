#!/usr/bin/env bash
# run.sh — one calendar-sync pass. Started by the faceless watcher app ~/Applications/CalendarSyncWatch.app
# (no window), whose Calendar + Documents grants it and everything it runs inherit; a shell without
# those grants gets EVENTKIT_DENIED. The watcher runs `tick` once a minute and a few seconds after any
# change in Apple Calendar.
#   run.sh tick     Mon-Fri on the Mac's own clock: a full pass only when one is due (a calendar changed,
#                   15 minutes since the last pass, or a retry after errors); silent when none is
#   run.sh daemon   Mon-Fri: always a full pass (the half-hourly agent used before the watcher)
#   run.sh now      force a full pass regardless of the clock (testing)
# In tick and daemon mode the first run of the 08:00 hour also sends the daily summary.
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
source "$HERE/config.sh"
PY="$(command -v python3 || echo /usr/bin/python3)"
core() { ( cd /tmp && "$PY" -I "$CALSYNC_HERE/sync_core.py" "$@" ); }
field() { "$PY" -I -c "import sys,json;print(json.load(sys.stdin).get('$1'))" 2>/dev/null; }

# The gate reads the same clock launchd's StartCalendarInterval fires on (the Mac's zone),
# so the window follows the Mac from Kyiv to CET to PST. A Kyiv-only gate let 3 of 13 ticks
# through on PST and never reached the 08:00 summary. It only turns away weekend ticks.
LOCAL_TZ="$(readlink /etc/localtime 2>/dev/null | sed 's#.*/zoneinfo/##')"
[ -n "$LOCAL_TZ" ] && [ -f "/usr/share/zoneinfo/$LOCAL_TZ" ] || LOCAL_TZ="Europe/Kyiv"

MODE="${1:-daemon}"
OPEN8="False"
if [ "$MODE" = "daemon" ] || [ "$MODE" = "tick" ]; then
  SCHED="$(printf '{"config":{"tz":"%s"}}' "$LOCAL_TZ" | core schedule)"
  if [ "$(printf '%s' "$SCHED" | field in_window)" != "True" ]; then
    [ "$MODE" = "tick" ] || echo "[calendar-sync] weekend in $LOCAL_TZ — skip"; exit 0
  fi
  OPEN8="$(printf '%s' "$SCHED" | field is_open_hour)"
fi

# One run at a time (half-hourly ticks, a manual run, or two hosts during a switch must not write the
# ledgers at once). A lock whose PID is gone is stale and taken over, so a killed run can't wedge it.
LOCK="$CALSYNC_STATE/run.lock"
if ! mkdir "$LOCK" 2>/dev/null; then
  OWNER="$(cat "$LOCK/pid" 2>/dev/null || true)"
  if [ -n "$OWNER" ] && kill -0 "$OWNER" 2>/dev/null; then
    [ "$MODE" = "tick" ] || echo "[calendar-sync] run $OWNER still in progress — skip"; exit 0
  fi
  rm -rf "$LOCK"; mkdir "$LOCK" || { echo "[calendar-sync] cannot take $LOCK — skip"; exit 1; }
fi
echo $$ > "$LOCK/pid"; trap 'rm -rf "$LOCK"' EXIT

if [ "$MODE" = "tick" ]; then
  # Most ticks find nothing due and print nothing, so the log holds only the passes that ran.
  OUT="$( cd /tmp && "$PY" -I "$CALSYNC_HERE/run.py" --if-changed 2>&1 )"; RC=$?
  if [ -n "$OUT" ] || [ "$RC" -ne 0 ]; then
    echo "[calendar-sync] $(date '+%F %T %Z')  tick  DRY_RUN=$CALSYNC_DRY_RUN"
    printf '%s\n' "$OUT"
  fi
else
  echo "[calendar-sync] $(date '+%F %T %Z')  DRY_RUN=$CALSYNC_DRY_RUN"
  ( cd /tmp && "$PY" -I "$CALSYNC_HERE/run.py" ); RC=$?
fi

# Daily status: only on the 08:00 hour, once per day, to General (no TG_TOPIC).
if [ "$OPEN8" = "True" ]; then
  TODAY="$(TZ="$LOCAL_TZ" date +%F)"
  if [ "$TODAY" != "$(cat "$CALSYNC_STATE/last-summary-date" 2>/dev/null || true)" ]; then
    MSG="$(printf '{"path":"%s","dry_run":true}' "$CALSYNC_RUNLOG" | core daily-summary | "$PY" -I -c 'import sys,json;print(json.load(sys.stdin)["message"])')"
    if printf '%s' "$MSG" | bash "$CALSYNC_REPO/automations/telegram/telegram_send.sh"; then
      printf '{"path":"%s"}' "$CALSYNC_RUNLOG" | core daily-summary >/dev/null
      printf '%s' "$TODAY" > "$CALSYNC_STATE/last-summary-date"
    fi
  fi
fi
exit $RC
