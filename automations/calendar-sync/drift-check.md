# Weekly drift check — does Apple Calendar still match SoftServe's server?

Run by the desktop app's scheduled task `calendar-sync-drift-check` (Mondays, 07:10 Mac-local),
or by hand. The sync copies Apple Calendar faithfully, but Apple Calendar's local copy of the
SoftServe Exchange account can drift from the server (README, Limits): on 2026-12-10 it held three
meeting series their organizers had ended weeks before, lacked a new bi-weekly series, and had never
pushed one Busy block's new time to the server. This check compares the two and alerts only when
they differ. A run that finds no drift sends nothing.

Work only with the commands below, each as its own call. Read files with Read; never print the
Keychain or token files.

## 1. Fetch the server's events
With the Microsoft 365 connector's `outlook_calendar_search` (SoftServe's own calendar, no
`calendarName`): `query "*"`, `order "oldest"`, `limit 25`, `afterDateTime` = now,
`beforeDateTime` = now + 13 days (ISO, Mac-local). Page with `offset` = each response's `nextOffset`
until a response has no `moreResults`. Keep, per event, only `uri`, `subject`, `start`, `end`,
`isCancelled`, `isAllDay` and `summary`, exactly as returned, and write them as one JSON array to
`automations/calendar-sync/.work/state/server-events.json` with the Write tool (`.work/` is
git-ignored: the file stays on this Mac).

If the connector fails or asks for sign-in, go to step 4 with the failure.

## 2. Compare
```bash
python3 -I /Users/olekorlov/Documents/GitHub/AO-Personal-OS/automations/calendar-sync/drift_check.py /Users/olekorlov/Documents/GitHub/AO-Personal-OS/automations/calendar-sync/.work/state/server-events.json --from <afterDateTime as ISO with offset> --to <beforeDateTime as ISO with offset>
```
Exit 0 = no drift: stop here, send nothing. Exit 2 = bad input: step 4 with the error. Exit 1 =
drift: step 3. It compares against `.work/state/last-read.json`, the SoftServe read of the latest
sync pass; if its `last_read_at` is more than 30 minutes old on a weekday, the sync itself is not
running: report that instead (step 4).

## 3. Weed out changes the sync simply hasn't seen yet
For each `missing` or `block-time` item, open its server event with the connector's `read_resource`
(the item's `uri`) and read `lastModifiedDateTime`. Drop the item when the server
changed it less than 20 minutes before `last_read_at`, or after it. `ghost` and `block-unsent`
items stay. If nothing is left, stop: no drift.

## 4. Alert
One Telegram message to the General topic (no `TG_TOPIC`):
```bash
printf '%s' "<message>" | bash /Users/olekorlov/Documents/GitHub/AO-Personal-OS/automations/telegram/telegram_send.sh
```
The message, in English, at most ~12 lines:
- First line: `Calendar sync: Apple Calendar has drifted from the SoftServe server` (or `Calendar sync:
  drift check failed: <cause>`).
- One line per item, up to 8: kind in plain words (`on the server, missing on the Mac` / `on the Mac,
  gone from the server` / `Busy block not on the server` / `Busy block at another time on the
  server`), the title or block key, and the date.
- Last line, for drift: `Fix: pause the sync, then System Settings → Internet Accounts → the
  SoftServe Exchange account → Calendars off, wait 10 s, on; see README "Resetting Apple
  Calendar's copy".`

## Notes
- Our Busy blocks carry `[[gcal-busy:<key>]]` in their notes; the server returns it in `summary`.
- Cancelled meetings and all-day events are not compared.
- Title matching ignores case, spacing and a `Canceled:` prefix; a meeting whose time differs shows as
  one `missing` and one `ghost`.
