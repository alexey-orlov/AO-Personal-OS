# Exporting the Clockify detailed report via the Chrome extension

Route (c) of step 2 in [`../SKILL.md`](../SKILL.md): get the month's timesheet PDF when there is
**no `CLOCKIFY_API_KEY` in Keychain and no export already sitting in `~/Downloads`**.

**Interactive sessions only.** The `mcp__claude-in-chrome__*` tools exist only while the Claude in
Chrome extension is live — a headless `claude -p` under launchd has none of them, which is why the
API key remains the only route that makes the monthly job unattended. Establish reachability the
usual way: [`automations/chrome-mcp/preflight.md`](../../../../automations/chrome-mcp/preflight.md).

## Procedure

1. **Build the deep link.** It is `CLOCKIFY_REPORT_URL_TMPL` in
   `automations/ss-monthly-report/config.sh`, pre-filtered to the SS project, with two `%s` for the
   ISO start/end instants:
   ```bash
   source automations/ss-monthly-report/config.sh
   printf "$CLOCKIFY_REPORT_URL_TMPL\n" "2026-08-01T00:00:00.000Z" "2026-08-31T23:59:59.999Z"
   ```
   Take the month bounds from config, not from memory — the last day varies.

2. **Navigate and confirm the session.** If Clockify shows a login screen, stop and ask Alex to
   sign in; do not try to authenticate. If the extension isn't connected
   (`list_connected_browsers` returns nothing), ask Alex to open Chrome with it: the built-in
   browser pane has no Clockify session (2026-11-02). Confirm the date-range control reads the
   month you want (`01/08/2026 - 31/08/2026`) before trusting anything on the page.

3. **Read and record the `Total:`** shown above the table (e.g. `90:54:50`). This is your
   independent cross-check on the parser later — it is the one number worth taking off the DOM.

4. **Export → Save as PDF.** Click `EXPORT`, then the `Save as PDF` item. The menu also offers
   CSV and Excel; PDF is the format `pdf_parse.py` already validates, so use it unless Alex says
   otherwise.

   Do **not** use the separate `Print` button — that opens the OS print dialog, which is not
   scriptable. `Export → Save as PDF` is a plain download and is a different control. (The
   automation README's "the Print PDF button opens an OS print dialog" note is about `Print`; it
   does not rule out `Export`.)

5. **Find the file through Chrome's downloads record, not by searching folders.** Clockify names
   it `Clockify_Time_Report_Detailed_01_<MM>_<YYYY>-<DD>_<MM>_<YYYY>.pdf`, and Chrome saves it to
   its **last-used folder** (2026-10-01 `~/Desktop/Monthly reports/`, 2026-12-01
   `~/Documents/Budget/`). An earlier export of the same month, such as the mid-month one for the
   Workday hours split, can already sit in `~/Downloads` under the same name, so a search by name
   reports that stale file as landed. A few seconds after the click, read the newest downloads:
   ```bash
   cp "$HOME/Library/Application Support/Google/Chrome/Default/History" "$TMPDIR/h.db"   # locked while Chrome runs
   sqlite3 "$TMPDIR/h.db" "SELECT target_path, state, interrupt_reason, total_bytes FROM downloads ORDER BY id DESC LIMIT 3;"
   ```
   `state=1` on this month's file name is the new export; `state=2` is the silent failure below.
   Move it to `~/Downloads`, renaming any older export of the month first (`… (partial, exported
   <date>).pdf`): `run.sh` and route (b) take the newest match there. **A click is not a download.**

6. **Hand off to `pdf_parse.py`** exactly as route (b) does, then continue with step 3 of the
   skill. State both totals in your report — the on-screen `Total:` and the parser's — and confirm
   they agree.

## The silent-failure mode (2026-09-01)

The first `Save as PDF` click produced **no file and no error**. The page looked normal; the PDF
had been generated (93,130 bytes) but was sitting in a Chrome temp file
(`~/Downloads/.com.google.Chrome.XXXXXX`) that never got renamed.

Cause: the save-file picker is a **native OS window the extension cannot see or touch**. When it is
dismissed, the download is cancelled and the page gives no sign of it. Chrome's own record, the
step-5 query, tells the truth: a cancelled export reads `target_path=''`, `state=2` (cancelled),
`interrupt_reason=40` (user-canceled). Simply clicking `EXPORT → Save as PDF` again succeeded,
landing the file in ~1s.

So: **never report success off the click** — read the downloads record, and on `state=2` retry
once before asking Alex to accept the save dialog.

## What the export reflects

- **Time zone.** The report renders in the Clockify profile's time zone, **Europe/Warsaw**
  (Profile → Preferences, checked 2026-11-02), one hour behind the Mac's Europe/Kiev; Clockify's
  "Timezone mismatch" notice is about this. Hours and money are unaffected, but start/end times
  are Warsaw time and an entry just after midnight Kyiv time lands on the previous date. It is
  Alex's account setting: report it, never click "Change to Europe/Kiev".
- **Precision.** Since Oct'26 the PDF prints start/end to the minute; durations keep their
  seconds. `pdf_parse.py` handles both forms. `EXPORT → Customization` is a paid feature, so the
  seconds can't be switched back on.

## Two things not to do

- **Do not scrape the report table.** It reads as though it would work and does not: the date cell
  renders a relative label (`Today`), start/end/duration live in `<input>` values that `innerText`
  returns empty, midnight crossings appear only as a `+1` badge, and a `SHOW MORE` button means the
  DOM holds only part of the month. Reconstructing billable dates from that is exactly how wrong
  numbers reach a client.
- **Do not try to capture the app's auth token** to call Clockify's internal API — patching
  `window.fetch`/`XMLHttpRequest` to harvest `x-auth-token` is credential interception. It is
  correctly blocked by the permission classifier, and it must not be worked around. A same-origin
  `fetch` without the header returns `401 Multiple or none auth tokens present`; that is the end of
  that road. If Alex wants API access, the supported path is his own key in Keychain:
  ```bash
  security add-generic-password -U -a "$USER" -s CLOCKIFY_API_KEY -w <key>
  ```
