#!/usr/bin/env python3
"""
drift_check.py — does Apple Calendar still hold what SoftServe's Exchange server holds?

The sync copies Apple Calendar faithfully, but Apple Calendar's local copy of the Exchange account
can drift from the server: on 2026-12-10 it held three meeting series their organizers had ended
weeks before, lacked a new bi-weekly series, and had never pushed one Busy block's new time to the
server (README, Limits). Nothing in the sync can see that, so once a week the scheduled task
`calendar-sync-drift-check` (procedure: drift-check.md) lists the server's events through the
Microsoft 365 connector and runs this script against the last EventKit read.

  python3 -I drift_check.py <server.json> [--last-read <path>] [--from ISO --to ISO]

server.json: the connector's outlook_calendar_search rows for SoftServe's own calendar, as returned
(uri, subject, start/end {dateTime, timeZone}, isCancelled, isAllDay, summary), one JSON array.
Prints JSON: {"window", "counts", "drift": [...], "ok"}; exit 0 = no drift, 1 = drift, 2 = bad input.
Each drift item names its kind:
  missing      a meeting on the server that Apple Calendar lacks
  ghost        a meeting in Apple Calendar that the server no longer has
  block-time   one of our Busy blocks whose time differs between Apple Calendar and the server
  block-unsent one of our Busy blocks that never reached the server
"""
import os
import re
import sys
import json
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sync_core as sc  # noqa: E402

# Windows zone names Exchange uses -> IANA. The mailbox zone is Pacific (2026-12); the rest cover a
# mailbox set back to Kyiv or to Central Europe.
WINZONES = {
    "Pacific Standard Time": "America/Los_Angeles", "Mountain Standard Time": "America/Denver",
    "Central Standard Time": "America/Chicago", "Eastern Standard Time": "America/New_York",
    "FLE Standard Time": "Europe/Kyiv", "E. Europe Standard Time": "Europe/Chisinau",
    "Central European Standard Time": "Europe/Warsaw", "W. Europe Standard Time": "Europe/Berlin",
    "GMT Standard Time": "Europe/London", "UTC": "UTC", "Coordinated Universal Time": "UTC",
}
_MARK = re.compile(r"\[\[gcal-busy:([^\]]+)\]\]")


def server_instant(t):
    """{dateTime: wall clock, timeZone: Windows or IANA name} -> aware UTC datetime."""
    wall = datetime.fromisoformat(t["dateTime"][:19])
    zone = t.get("timeZone") or "UTC"
    tz = ZoneInfo(WINZONES.get(zone, zone))
    return wall.replace(tzinfo=tz).astimezone(timezone.utc)


def _k(title, start, end):
    return (sc.normalize_title(title), start.strftime("%Y%m%dT%H%M"), end.strftime("%Y%m%dT%H%M"))


def compare(server_rows, local_rows, lo, hi):
    """-> (drift items, counts). Only timed events that start inside [lo, hi) are compared."""
    s_meet, s_block, l_meet, l_block, s_uri = {}, {}, {}, {}, {}
    for r in server_rows:
        if r.get("isAllDay") or r.get("isCancelled"):
            continue
        st, en = server_instant(r["start"]), server_instant(r["end"])
        if not (lo <= st < hi):
            continue
        m = _MARK.search(r.get("summary") or "")
        if m:
            s_block[m.group(1)] = (st, en)
            s_uri[m.group(1)] = r.get("uri")
        elif not sc.is_cancelled(r.get("subject", "")):
            s_meet[_k(r.get("subject", ""), st, en)] = r.get("subject", "")
            s_uri[_k(r.get("subject", ""), st, en)] = r.get("uri")
    for r in local_rows:
        if r.get("all_day") or r.get("status") == "canceled":
            continue
        st, en = sc._utc(r["start"]), sc._utc(r["end"])
        if not (lo <= st < hi):
            continue
        m = _MARK.search(r.get("notes") or "")
        if m:
            l_block[m.group(1)] = (st, en)
        elif not sc.is_cancelled(r.get("title", "")):
            l_meet[_k(r.get("title", ""), st, en)] = r.get("title", "")
    drift = []
    for k in sorted(set(s_meet) - set(l_meet), key=lambda x: x[1]):
        drift.append({"kind": "missing", "title": s_meet[k], "start_utc": k[1], "uri": s_uri.get(k)})
    for k in sorted(set(l_meet) - set(s_meet), key=lambda x: x[1]):
        drift.append({"kind": "ghost", "title": l_meet[k], "start_utc": k[1]})
    for key, (st, en) in sorted(l_block.items(), key=lambda x: x[1][0]):
        if key not in s_block:
            drift.append({"kind": "block-unsent", "key": key, "start_utc": st.strftime("%Y%m%dT%H%M")})
        elif s_block[key] != (st, en):
            drift.append({"kind": "block-time", "key": key,
                          "local": [st.strftime("%Y%m%dT%H%M"), en.strftime("%H%M")],
                          "server": [s_block[key][0].strftime("%Y%m%dT%H%M"), s_block[key][1].strftime("%H%M")],
                          "uri": s_uri.get(key)})
    counts = {"server_meetings": len(s_meet), "local_meetings": len(l_meet),
              "server_blocks": len(s_block), "local_blocks": len(l_block)}
    return drift, counts


def main(argv):
    args = argv[1:]
    if not args:
        sys.stderr.write(__doc__)
        return 2
    opt = {"--last-read": os.path.join(HERE, ".work/state/last-read.json"), "--from": None, "--to": None}
    server_path = None
    i = 0
    while i < len(args):
        if args[i] in opt:
            opt[args[i]] = args[i + 1]
            i += 2
        else:
            server_path = args[i]
            i += 1
    try:
        with open(server_path, encoding="utf-8") as f:
            server = json.load(f)
        with open(opt["--last-read"], encoding="utf-8") as f:
            local = json.load(f)
    except (OSError, TypeError, json.JSONDecodeError) as e:
        print(json.dumps({"ok": False, "error": "input: %s" % e}))
        return 2
    read_at = datetime.fromtimestamp(os.path.getmtime(opt["--last-read"]), timezone.utc)
    lo = sc._utc(opt["--from"]) if opt["--from"] else read_at
    hi = sc._utc(opt["--to"]) if opt["--to"] else read_at + timedelta(days=13)
    drift, counts = compare(server, local, lo, hi)
    print(json.dumps({"ok": not drift, "last_read_at": read_at.isoformat(),
                      "window": [lo.isoformat(), hi.isoformat()], "counts": counts, "drift": drift},
                     ensure_ascii=False, indent=1))
    return 1 if drift else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
