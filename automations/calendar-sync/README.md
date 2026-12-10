# calendar-sync — busy sync across SoftServe, GigaCloud and Google

Always-on busy sync between Alex's two work calendars, **SoftServe** and **GigaCloud**, and his
**Google** calendars, for **this week + next week**:
- **Forward** — each SoftServe meeting is mirrored into Google as an `SS:`-prefixed copy (with the real
  Busy/Free status + organizer/participants).
- **Reverse** — wherever Alex is busy in **any** Google calendar (Alex Orlov / Family) or in GigaCloud's
  Exchange calendar, a content-free **"Busy"** placeholder is written into SoftServe so colleagues can't
  book over it.
- **GigaCloud** (since 2026-11-27) — wherever Alex is busy at SoftServe (every meeting he hasn't
  declined) or in a personal Google calendar, a content-free **"Busy"** placeholder is written into
  GigaCloud's «Календар», so GigaCloud colleagues can't book over it either.

Reads both work calendars from their **Exchange accounts in Apple Calendar (EventKit)**, reads/writes
Google via the **Calendar API**, and writes the placeholders back via **EventKit**. A pass follows
**each change**: seconds after one in Apple Calendar (SoftServe, GigaCloud), within a minute of one in
Google, and at least every 15 minutes, **around the clock, Monday–Friday, on the Mac's own clock**
(Alex is in San Francisco and works with Europe and the US at once). Sends **one** Telegram status per
day, and a weekly check alerts when Apple Calendar's copy of SoftServe drifts from the server. Every
leg guards against feedback loops (see Anti-recursion).

## Architecture — pure code, no Claude session, no browser
SoftServe is Intune/VPN-managed (no third-party API login) and the new Outlook for Mac keeps no
parseable local store — so the only headless read is **EventKit**. The whole pipeline is deterministic
code; there is no live Claude session, no Chrome MCP, no Google connector.

```
forward:   SoftServe (EventKit read)        →  sync_core.reconcile          →  Google Calendar API
reverse:   Google Calendar API (all cals)   →  sync_core.reverse_reconcile  →  SoftServe (EventKit write)
           + GigaCloud (EventKit read)
gigacloud: SoftServe (EventKit read)        →  sync_core.reverse_reconcile  →  GigaCloud (EventKit write)
           + Google Calendar API (personal cals)
             ss_cal_read.swift / gcal.py        sync_core.py                    ss_cal_write.swift / gcal.py
   all three passes orchestrated by run.py; launchd → CalendarSyncWatch.app (no window) → run.sh tick
```

- **`ss_cal_read.swift`** → compiled to `.work/ss-cal-read`. Reads one account (`--type exchange
  --source Exchange`, SoftServe's) or one named calendar (`--type exchange --calendar Календар --from
  <iso>`, or `--source <account> --calendar <title>`; names exact and case-insensitive, as `--list`
  prints them) and emits one JSON row per event: uid, title, start/end (absolute ISO instants carrying
  the Mac's local offset), `all_day`, `recurring`, location, organizer (+email), **`my_status`** (the
  user's RSVP), online/join_url, notes, `attendees[{name,email,status,is_me}]`, and the event's
  `calendar`/`source`/`source_type`, `external_id` (iCal UID), `occurrence` (original start in a
  series), `detached`, `availability`, `status`. It never reads more than was named: an unknown flag
  exits 4 (`BAD_ARG`, e.g. the retired `--exchange`), a filter that matches no calendar exits 5
  (`NO_MATCHING_CALENDAR`; EventKit reads every calendar for an empty list), and a `--source` title two
  accounts share exits 6 (`AMBIGUOUS_SOURCE`).
- **`ss_cal_write.swift`** → compiled to `.work/ss-cal-write`. Both block legs: reads
  `create|update|delete` JSON commands on stdin and writes/removes `availability=.busy` "Busy" events (no
  attendees, a `[[<marker>:<key>]]` note) in exactly one calendar. With no flags that is SoftServe's:
  `CALSYNC_SS_WRITE_CAL` of the Exchange account `CALSYNC_SS_SOURCE`, marker `gcal-busy`. The GigaCloud
  leg passes `--source <its account> --calendar Календар --marker busy-sync`. It exits 3 when that isn't
  exactly one writable calendar (an empty `[]` input is the preflight a plan-only run uses) and 4 on a
  bad flag, before touching Calendar. It updates or deletes only events in that calendar that carry its
  marker, refuses any other, and echoes each event's `calendarItemIdentifier`. **An update is a new
  block, then the old one removed** (make-before-break), never an in-place edit: on 2026-12-09 Exchange
  sync never pushed an in-place time change to the server (gotcha 11), while a create and a delete need
  no change key. The result carries the new block's id; an old block it could not remove is reported
  and pruned as a duplicate by the next pass.
- **`sync_core.py`** — deterministic brain: timezone math, per-occurrence keys, content-hash diff,
  ledgers, payload + description building, status→Busy/Free mapping, the busy filters
  (`reverse_sources`, `eventkit_busy`, `gc_google_busy`) + `reverse_reconcile` for either work calendar,
  schedule gate, daily-summary aggregation. Stdlib only, fully unit-tested.
- **`gcal.py`** — dependency-free Google client (stdlib urllib). OAuth installed-app flow (scopes:
  `calendar.events` for forward writes + `calendar.readonly` for the multi-calendar reads);
  `list_calendars` / list / create / update / delete, always `sendUpdates=none`.
- **`run.py`** — one tick = **forward pass** (EventKit read of SoftServe's account only, from Monday of
  this week to 14 days from now → `reconcile` → `gcal`), **reverse pass** (all Google calendars +
  `CALSYNC_EK_SOURCES` → `reverse_reconcile` → `ss-cal-write`), then **GigaCloud pass** (SoftServe's
  account + personal Google calendars → `reverse_reconcile` → `ss-cal-write` pinned to GigaCloud).
  Skips all-day events; pulls our own `[[gcal-busy]]` placeholders out of the forward source. Writes,
  for diagnostics, `.work/state/last-read.json` (the forward SS read) and `.work/state/calendars.txt` (every Apple
  Calendar calendar with its count of timed events in the window). A DRY run lists every create and
  delete it would make, in every leg. **Holds the whole pass** (logged as a failure, nothing written)
  when the SoftServe read holds under half the meetings the forward ledger has copies of in the same
  span: Apple Calendar empties an Exchange account while it re-downloads it, and a pass on that read
  would delete every copy and Busy block. `run.py --if-changed` first asks whether a pass is due (When a
  pass runs) and exits silently when none is.
- **Host (since 2026-12-10):** launchd `com.user.calendar-sync.watch` (RunAtLoad, KeepAlive) runs `open
  -g -j -W ~/Applications/CalendarSyncWatch.app --args --run …/run.sh …`. The app (`cal_watch.swift`,
  built by `setup.sh`; `LSUIElement`: no window, no Dock icon) only decides **when**: it runs `run.sh
  tick` 5 seconds after Apple Calendar reports a change (EventKit's change notification; 30 seconds at
  most while changes keep coming) and once a minute otherwise, one tick at a time, and stops a tick
  that runs over 5 minutes. It holds the macOS privacy grants the run needs, Calendar and the
  Documents folder; a plain launchd process is denied both, and `run.sh` and all it starts inherit
  them. Output goes to `~/Library/Logs/calendar-sync/host.log` (outside `~/Documents`, so a lost
  Documents grant still leaves a trace; kept under 5 MB, one `.1` copy), and three failed ticks in a
  row post a macOS notification (at most one per 6 hours). Keep it small: a rebuild changes its
  ad-hoc signature and macOS asks for both grants again.
- **Fallback host:** the half-hourly agent used until 2026-12-10, launchd `com.user.calendar-sync`
  running `open -g -j -W ~/Applications/CalendarSync.app` (a faceless AppleScript applet that runs
  `run.sh daemon`) at :00 and :30 Mon–Fri; `setup.sh --plist-only` reinstalls it. Until 2026-11-20
  each tick opened a Terminal window to borrow Terminal's grants; the windows popped up every hour and
  never closed (335 open). `setup.sh --terminal-host` keeps that path too, with each window closing
  itself.

## Files
| File | Role |
|---|---|
| `ss_cal_read.swift` | EventKit **reader** (built to `.work/ss-cal-read` by `setup.sh`) |
| `ss_cal_write.swift` | EventKit **writer** — "Busy" placeholders in SoftServe or, with flags, GigaCloud (built to `.work/ss-cal-write`) |
| `sync_core.py` | deterministic core (`reconcile` / `extract` / `reverse-sources` / `eventkit-busy` / `gc-google-busy` / `reverse-reconcile` / `schedule` / `log-run` / `daily-summary` / `commit`) |
| `gcal.py` | dependency-free Google Calendar client (`auth`/`authurl`/`exchange` once, then library calls) |
| `run.py` | orchestrator — forward pass (SS→Google), reverse pass (Google+GigaCloud→SS), GigaCloud pass (SS+Google→GigaCloud) |
| `run.sh` | runner, one run at a time (`.work/state/run.lock`, stale locks taken over): `tick` (Mon–Fri; a full pass only when one is due, silent otherwise) / `daemon` (Mon–Fri, always a pass) / `now` (force); `tick` and `daemon` send the 08:00 daily summary |
| `cal_watch.swift` | the watcher app's code (built into `~/Applications/CalendarSyncWatch.app` by `setup.sh`) |
| `drift_check.py` + `drift-check.md` | the weekly drift check: compares the SoftServe server's events (Microsoft 365 connector) with the last EventKit read; the procedure the scheduled task follows |
| `test_sync_core.py` | unit tests (61) |
| `config.sh` | constants + Keychain creds + `LIVE`/`LIVE-GC` flags + `CALSYNC_SS_SOURCE`/`CALSYNC_SS_WRITE_CAL` (SoftServe's account and calendar) + `CALSYNC_GC_*` (GigaCloud's account, calendar, address, Google copy) + `CALSYNC_EK_SOURCES` (calendars read from Apple Calendar) |
| `setup.sh` | builds the reader + writer (swiftc), builds the watcher app if missing, installs its agent. `--watch` reinstalls just the agent · `--rebuild-watch` rebuilds the app and reinstalls (macOS asks for the grants again) · `--retire-legacy` removes the half-hourly agent · `--plist-only` / `--build-host` / `--rebuild-host` / `--terminal-host` install the fallback hosts. Lints each plist before replacing anything. |
| `~/Applications/CalendarSyncWatch.app` | the watcher app (built by `setup.sh`, not in git); its grants live in System Settings → Privacy & Security → Calendars / Files and Folders. `~/Applications/CalendarSync.app` is the fallback host |
| `~/Library/Logs/calendar-sync/host.log` | the output of every pass that ran (ticks that find nothing due print nothing) and the watcher's own lines (`watch: …`); `watch-launchd.log` beside it holds launchd's |
| `.work/state/` | ledger.json, **reverse-ledger.json**, **gc-ledger.json**, run-log.jsonl, gtoken.json, last-read.json, calendars.txt, **watch.json** (last pass's start/end, the Apple Calendar fingerprint, a retry time), fp-rows.json(.prev) (what the last two checks compared), server-events.json (the drift check's server read), last-summary-date, LIVE, LIVE-GC (git-ignored) |

## Rules it enforces
- **One-way** SS → Google. Sole attendee is **always** `orlov.alexej@gmail.com`; every write uses
  `sendUpdates=none` — **nothing is emailed to SS colleagues**. The "Busy" placeholders in SoftServe
  and GigaCloud have no attendees, so nothing is emailed from either work calendar.
- Only events carrying our `extendedProperties.private.ssSync` marker (legacy: `[[ss-sync:…]]` in the
  description) are ever updated/deleted in Google, and only events carrying the leg's own marker in
  SoftServe or GigaCloud — **never** a native event.
- Cancellations (`Отменено:` / `Cancelled:` … in the title, or EventKit's status `canceled`) and
  out-of-window meetings → the copy is **deleted**
  (suppressed entirely if the read was incomplete). A copy is deleted only for a time the read covered
  (from Monday of this week): a meeting that has ended keeps its copy, and past weeks are never touched
  (gotcha 10).
- **Native dedup:** an SS meeting already on Google (same title, `olekorlov@softserveinc.com` as
  organizer/attendee) is **skipped**, not duplicated. Likewise a meeting that already invites the other
  work address gets no block there (it is on that calendar already).
- **One copy per meeting, every leg:** when a slot ends up with two copies (two `SS:` events in Google
  with one `ssSync` key, or two "Busy" blocks with one key in SoftServe or GigaCloud), each run keeps the
  one the ledger points at (else the first listed) and deletes the rest; the kept one's ledger entry
  stays. Until 2026-11-24 a duplicate of a live slot was never pruned: one `SS:` copy left an hour early
  by the CET bug and three doubled "Busy" blocks sat there for days. How one arises: a create times out
  on our side after the server already took it (the `SS:` copy, 2026-11-18), so the ledger never records
  it, and when it lies past the window the next run lists (the Google read stops at Monday + 16 days
  while the SS read runs to 14 days from now, so Wed–Fri), that run creates it again. Such a pair is
  pruned once both are listed.

## Status sync — Busy/Free + "Your response"
Each copy mirrors the user's real SS RSVP:

| SS status (`my_status`) | Google `transparency` | Description line |
|---|---|---|
| accepted | **Busy** (opaque) | `Your response: accepted` |
| tentative | **Busy** (opaque) | `Your response: tentative` |
| declined | **Free** (transparent) | `Your response: declined` |
| not answered / unknown / not individually invited | **Free** (transparent) | `Your response: no response` |

Only meetings you positively committed to (accepted/tentative) hold your time in the Google copy. The
GigaCloud leg uses a different rule for the same meetings: an unanswered one blocks GigaCloud too (see
there). The description also lists the organizer and the full participant roster with each person's
status.

## Reverse leg — Google and GigaCloud busy → SS "Busy"
After the forward pass, `run.py` blocks SS time wherever Alex is busy in Google:
- **Source:** every Google calendar (`list_calendars`) — primary, Family, Дети, **GigaCloud** — read
  in-window. Calendars hidden in Google's calendar list are skipped (2026-11-24: only "a.orlov", an
  empty URL import). A slot counts as **busy** if it is timed (not all-day), not `transparent` (Free),
  not cancelled, and not self-declined. iCloud Home/Work are not read (no timed events, 2026-11-24).
- **GigaCloud straight from Apple Calendar** (`CALSYNC_EK_SOURCES="exchange:Календар=<Google copy's
  id>"`, since 2026-11-24): Google's GigaCloud is a copy of its published Outlook feed that Google
  refreshes every 5–6 h (see Limits). Apple Calendar holds GigaCloud's own Exchange account (titled by
  its address; its main calendar is «Календар»), so the reverse leg reads that calendar through EventKit
  and skips Google's copy. `sync_core.eventkit_busy` applies the same busy rule, plus one the feed could
  not: a meeting Alex declined doesn't block. SoftServe's own account never counts as a source. The key
  is `ek:<iCal UID>` (plus the original start for an occurrence of a series) and names no calendar or
  account, because it sits in the SS block's notes, which SS colleagues with full-details access can
  read. If the account leaves Apple Calendar, Google's copy is the source again. If Apple Calendar can't
  be listed or read, neither copy is used and nothing is pruned that run, so one bad read never re-keys
  GigaCloud's blocks twice. The switch re-keyed them once (2026-11-24 16:42 PT: 25 Google-keyed blocks
  deleted, the same 25 slots created from Exchange; the next run changed nothing). EventKit reports some
  feeds' availability as `notSupported`; that counts as busy.
- **1:1 placeholders:** each busy slot → one SS event titled **"Busy"**, `availability=.busy`, **no
  attendees** (nothing emailed), **no details** (colleagues see only that the time is taken). Keyed by
  `calendarId::eventId` (Google) or `ek:<iCal UID>` (Apple Calendar); create/update/delete tracked in
  `reverse-ledger.json`. The idempotency hash is over the **absolute UTC instant** (Google and EventKit
  render the same moment with different offsets).
- **Disable** with `CALSYNC_REVERSE=0`. Scope/granularity (e.g. work-hours only, or a calendar subset) is
  a small change in `sync_core.reverse_sources`.

## GigaCloud leg — SoftServe and personal busy → GigaCloud "Busy"
After the reverse pass, `run.py` blocks GigaCloud time the same way (since 2026-11-27):
- **Target:** «Календар» (`CALSYNC_GC_WRITE_CAL`) of GigaCloud's Exchange account in Apple Calendar,
  pinned by the account's title (`CALSYNC_GC_SOURCE`, its address). Same 1:1 content-free "Busy" blocks
  as in SoftServe, each with a `[[busy-sync:<key>]]` note, tracked in `gc-ledger.json`.
- **SoftServe meetings:** SoftServe's account read over the same window. A meeting blocks GigaCloud
  unless Alex declined it, it is Free, or it is cancelled; **an unanswered invite blocks too** (Alex,
  2026-11-27: of 43 SS meetings in two weeks, 34 had no reply, mostly the Jumpstart dailies). This is the
  rule GigaCloud meetings follow when they block SoftServe, not the forward leg's, so an unanswered
  meeting is Free as an `SS:` copy in Google and still blocks GigaCloud. A meeting that also invites
  `CALSYNC_GC_EMAIL` is skipped (GigaCloud holds it). Key `ek:<iCal UID>[@original start]`.
- **Personal Google calendars:** every Google calendar except Google's copy of GigaCloud
  (`CALSYNC_GC_GOOGLE_COPY`), by the reverse leg's busy rule, minus SoftServe meetings and their `SS:`
  copies (SoftServe blocks GigaCloud directly) and meetings that invite the GigaCloud address (Alex,
  2026-11-27: personal time blocks GigaCloud as it blocks SoftServe). Key `g:<hash of calendar and event
  id>`: GigaCloud colleagues with full-details access can read a block's notes, so the key names no
  personal calendar or address. On 2026-11-27 all of these were old Kyiv-time series in Google primary
  ("Crossfit" Mon/Wed/Fri 08:00, "Аня - Gym", "LinkedIn post" on Tuesdays, "Аня йога" on Sundays), which
  block SoftServe the same way.
- **No new blocks in the past:** a slot that has already ended gets no block (`create_after`), so the
  first run did not backfill the week so far; a block already there stays until its slot leaves the
  window. First live run, 2026-11-27 10:10 PT: 44 created (30 SoftServe, 14 personal), 33 ended slots
  skipped; the next run changed nothing in any leg, and `exchangesyncd` logged 44 items pushed to
  GigaCloud's server with no error.
- **Guards:** if GigaCloud's account or «Календар» isn't in Apple Calendar, or the calendar can't be
  read, the leg writes nothing that run and logs an error (without its current blocks it would create
  every slot twice). If the SoftServe or a Google read fails, it creates and updates but prunes nothing.
- **Live switch:** writes only when `.work/state/LIVE` **and** `.work/state/LIVE-GC` exist; without
  `LIVE-GC` a run lists its plan in host.log and preflights the writer (`GigaCloud calendar writable:
  yes`). `CALSYNC_GC_SOURCE=""` turns the leg off. Turning it off leaves the blocks already written in
  GigaCloud; nothing removes them in bulk yet (the latest ends about two weeks out).

## Anti-recursion (every loop, all broken)
- *SS→Google→SS:* the reverse source filter skips forward copies (`SS:` prefix **or** `ssSync` marker)
  and any event with `olekorlov@softserveinc.com` as organizer/attendee — so real SS meetings and our
  own copies are never blocked back.
- *Google→SS→Google:* every SS placeholder carries a `[[gcal-busy:<key>]]` note; the forward reader pulls
  those out of its source, so placeholders are never mirrored into Google as `SS: Busy`.
- *SS→GigaCloud→SS* and *GigaCloud→SS→GigaCloud:* no leg reads a block as busy time. `eventkit_busy`,
  `reverse_sources` and `gc_google_busy` skip any event whose notes or description carry either marker
  (`gcal-busy` or `busy-sync`), so an SS meeting's GigaCloud block never comes back as an SS block over
  the meeting it came from, and a GigaCloud meeting's SS block never returns to GigaCloud. That includes
  Google's copy of the GigaCloud feed, the reverse source while GigaCloud's account is out of Apple
  Calendar, which carries the blocks with their notes.
- *GigaCloud→Google→GigaCloud:* Google's copy of GigaCloud never feeds the GigaCloud leg: it is not
  listed, and `gc_google_busy` drops its calendar id too.

## Platform gotchas (hard-won — don't regress these)
1. **The Mac's timezone is not Kyiv's.** The reader sets `iso.timeZone = .current` (EventKit's default
   is GMT), so each start/end carries the Mac's local offset: `+02:00` in Kyiv, `+01:00` in Poland,
   `-08:00` in California. `sync_core._to_tz` converts that **instant** to Kyiv and never re-reads the
   wall clock as Kyiv time. When it did (until 2026-11-19), a trip put the Mac on CET and every `SS:`
   copy in Google landed an hour early; on PST it would have been ten. Only an offset-less wall time
   (the legacy OWA scrape) is interpreted via `owa_tz`.
2. **Copies are keyed per occurrence by EventKit's external id** (`external_id`,
   `calendarItemExternalIdentifier`). A series shares one id across its instances, so a recurring or
   detached occurrence adds the UTC date of its **original** start (`uid:<id>@YYYYMMDD`); a detached
   one carries that start as `/RID=<seconds since 2001>` in its id, so moving one occurrence, even to
   another day, updates its copy (2026-12-10: the Bio AI review moved from Monday to Wednesday kept its
   key). Until 2026-12-10 the key was the local id plus the Kyiv date, so a cross-day move re-created
   the copy; copies under that legacy key (`id:…`) are adopted onto the new key by an update, never
   re-created (64 on the 10:30 PT pass that day), and items without an external id keep it. **For an
   Exchange account the external id is made by macOS, not the server's iCal UID** (verified
   2026-12-10: after a re-download every meeting had a new one), so re-downloading the account
   re-creates every copy and Busy block once, silently (no attendees, `sendUpdates=none`). No id that
   EventKit exposes survives that. The delete pass dedupes by Google event id, so collided copies get
   cleaned up.
3. **EventKit returns `attendees` in an unstable order across reads.** `build_description` sorts the
   roster deterministically — without this the description re-hashes every run and the daemon never
   converges (phantom hourly "N modified").
4. **Google forces the calendar OWNER's attendee `responseStatus` to `accepted`** on events you own, so
   the RSVP badge can't show tentative/needsAction. The honest signal is `transparency` (Busy/Free) plus
   the `Your response:` description line — not the attendee status.
5. **Read "my status" via `EKParticipant.isCurrentUser`**, not an SMTP email match — Exchange attendee
   URLs are often X500/DN and miss. An empty/unknown status is treated as **no response** (never accepted).
6. **TCC:** EventKit and `~/Documents` are granted to the **host app** (the watcher, or the fallback
   applet), and `run.sh`, python and the Swift tools inherit them; a plain background/CLI process (including a Claude session's shell) gets
   `EVENTKIT_DENIED`. The app is ad-hoc signed, so **rebuilding it drops its grants**: `setup.sh` builds
   it only when missing, and after `--rebuild-host` macOS asks again (Calendar, Documents folder) and a
   run that can't get them fails with `EVENTKIT_DENIED` in the daily summary or a host.log line plus a
   notification. Rebuilding the reader or writer keeps them (2026-11-27). The host's shell gets a bare
   environment, so it sets PATH to Terminal's (Homebrew python3 3.14, not `/usr/bin`'s 3.9) and
   `config.sh` defaults USER/HOME for the Keychain lookups.
7. **AppleScript `contents of t` on a tab held in a variable returns the tab, not its text** (the
   built-in `contents` operator dereferences the variable). Use Terminal's `history of tab 1 of w`.
   It silently matched nothing in the 2026-11-20 window cleanup until switched.
8. **Two Exchange accounts: every read and write is pinned by account title.** Apple Calendar holds
   SoftServe's account ("Exchange", the name macOS gives a new Exchange account) and, since 2026-11-24,
   GigaCloud's (titled by its address). `CALSYNC_SS_SOURCE` pins the forward read (`--type exchange
   --source Exchange`) and SoftServe's writer (`CALSYNC_SS_WRITE_CAL` of that account, nothing else);
   `CALSYNC_GC_SOURCE` pins GigaCloud's read and writer; the reverse leg never reads SoftServe's
   account. A title two accounts share stops the run (reader exit 6, writer exit 3), so if another
   Exchange account ever arrives under the default name, rename one in System Settings → Internet
   Accounts. Why: the 16:30 PT run on 2026-11-24, minutes after the GigaCloud account was added, read its
   19 meetings as SoftServe (the old `--exchange` took every Exchange account) and put 18 `SS:` copies
   into Google (no one notified: Alex is their only attendee). The guard meant to stop it looked for a
   second calendar titled "Calendar", and GigaCloud's is «Календар». The pinned run at 16:42 deleted
   all 18.
9. **A write lands in Apple Calendar first; `exchangesyncd` pushes it to the server.** A clean writer
   result proves the local save only. To see the push, read the unified log with the real binary (in
   zsh a bare `log` is a builtin and prints nothing): `/usr/bin/log show --last 15m --style compact
   --predicate 'process == "exchangesyncd"'` shows one `pushing items` and one `updating event` per
   written block, and any server error.
10. **The read must cover every time the delete pass judges.** Until 2026-11-27 the forward read
    started at "now" while its delete pass took Monday onward as covered, so a meeting that had ended
    looked gone and its `SS:` copy was deleted at the next run. That was so from 2026-06-17 on; a copy
    survived only when no run came between its meeting's end and Monday (Friday evenings, weekends, the
    Mac off), and since the round-the-clock runs of 11-19 almost none did. Now the read starts Monday,
    `reconcile` gets the read's start as `source_from`, and it never deletes a copy for a time before
    that (nor before Monday). The fix restored this week's 27 copies; earlier weeks' are gone.
11. **Apple Calendar's copy of an Exchange account can drift from the server, and the sync can't see
    it.** macOS's `exchangesyncd` keeps that copy by Exchange (EWS) sync, and it drops changes: on
    2026-12-10 the copy held three meeting series their organizers had ended or replaced weeks before
    ("(PW) Daily: Jumpstart Program" ×2, "PDLC Agentic Jumpstart - Daily Stand up"; they copied into
    Google as Free and blocked 28 GigaCloud slots), lacked the new bi-weekly "INT Oracle AI Tech
    SteerCo", and had never pushed one GigaCloud-driven Busy block's new time to the server (moved
    locally on 12-09, still at the old time on the server). Its log shows `Error getting event with
    uniqueId … EKCADErrorDomain Code=1010` (local item not found while applying a change) and re-made
    exceptions of old July/August series (inferred mechanism: an organizer ending a series and sending a
    new one, and an edit carrying a stale change key after the server touched the item). The sync copied
    Apple Calendar exactly: Apple Calendar vs Google matched to the event. **Fix:** re-download the
    account (Resetting Apple Calendar's copy, below). **Guard:** the weekly drift check
    (`drift-check.md`) compares the server with the last read and alerts on Telegram; the writer never
    edits a block in place (`ss_cal_write.swift`); a pass on a half-downloaded account is held
    (`run.py`). The reset on 2026-12-10 cleared all three findings.

## Setup (one-time)
1. Add the SoftServe Exchange account to **Apple Calendar** (System Settings → Internet Accounts), so SS
   events appear in EventKit.
2. `bash automations/calendar-sync/setup.sh` — builds the reader **and writer** and the watcher app,
   and installs its launchd agent. The watcher's first run may ask for **Calendar** and **Documents
   folder** access: allow both (on 2026-12-10 neither prompt appeared on KN7X2Y65NX). It then prints the **Google OAuth** steps:
   - Enable the Calendar API; create a **Desktop-app** OAuth client; set the consent screen to **In
     production** (a "Testing" app expires the refresh token every 7 days).
   - Store the client id/secret in Keychain (`CALSYNC_GOOGLE_CLIENT_ID` / `_SECRET`).
   - `source config.sh && python3 -I gcal.py auth` to authorize once. Scopes: **`calendar.events`**
     (forward writes) **+ `calendar.readonly`** (reverse multi-calendar read). Authorizing from another
     device? Use `gcal.py authurl` (prints the consent URL) then `gcal.py exchange '<pasted redirect URL>'`.
3. It runs in **DRY-RUN** (plans only) until you go live: `touch .work/state/LIVE`.
4. **GigaCloud without Google's delay** (done 2026-11-24; only Alex can sign in): add the GigaCloud
   Microsoft 365 account to Apple Calendar as a Microsoft Exchange account. The next run reads its
   «Календар» instead of Google's copy; `.work/state/calendars.txt` lists it with its event count. A
   different title, or a calendar subscription to the published feed instead, needs only a new
   `CALSYNC_EK_SOURCES` value (`exchange:<title>` or `subscribed:<title>`).
5. **GigaCloud blocks** (done 2026-11-27): `config.sh` names GigaCloud's account, calendar, address and
   Google copy (`CALSYNC_GC_*`); runs plan only until `touch .work/state/LIVE-GC`.

## Schedule & notifications
### When a pass runs (since 2026-12-10)
Alex wanted a change in one calendar to reach the others at once (2026-12-10; every 30 minutes from
2026-11-24, hourly from 11-19). Google can't notify this Mac (push needs a public HTTPS endpoint), so
it is asked; Apple Calendar notifies. Every tick (`run.sh tick` → `run.py --if-changed`) runs a full
pass only when one of these holds, checked in this order:
1. **15 minutes since the last pass** started (`CALSYNC_FULL_EVERY_MIN`), the backstop;
2. **a retry** 3 minutes after a pass that had errors (`CALSYNC_RETRY_MIN`);
3. **Apple Calendar changed:** a hash of every event the passes read from Apple Calendar over the
   window (SoftServe's and GigaCloud's accounts, our own Busy blocks left out, attendees sorted)
   differs from the one taken before the last pass. One reader call, no network;
4. **Google changed:** any calendar the passes read has an event created, changed or deleted since the
   last pass started (`events.list` with `updatedMin`, one call per calendar, ~4 a minute, far inside
   the API quota), not counting our own `SS:` copies, the copies the last pass deleted, or Google's
   copy of GigaCloud (it follows the Busy blocks we write).
A tick that finds none prints nothing and costs about a second; a pass takes 6–10 seconds. No Claude,
no tokens, at any frequency. So a change reaches the other calendars about 5–15 seconds after Apple
Calendar has it (Exchange pushes to the Mac within seconds) and within about 70 seconds of a change
in Google. Ticks run around the clock **Mon–Fri on the Mac's local clock**: `run.sh` reads the zone
from `/etc/localtime`, so the schedule follows the Mac when it changes timezone. A tick that finds
`.work/state/run.lock` held skips silently.
- **Weekend gap:** nothing runs from Friday 24:00 to Monday 00:00 Mac-local (Alex, 2026-11-24), so a
  busy slot added over the weekend reaches SS and GigaCloud at Monday 00:00 PT, 09:00 CET / 10:00 Kyiv.
- **One** message/day to the **General** Telegram topic right after the 08:00 (local) run:
  `SoftServe calendar sync: X attempts, Y successful. A events added/modified.` — plus a
  `Google+GigaCloud→SS busy-blocks: N added/updated` line when the reverse leg changed something, a
  `SS+Google→GigaCloud busy-blocks: N added/updated` line when the GigaCloud leg did, and error lines
  if any. It covers every run since the previous summary (on Monday, Friday 09:00 onward plus Monday's
  night).

## Test / verify
```bash
# unit tests (no Calendar/network needed)
cd /Users/olekorlov/Documents/GitHub/AO-Personal-OS/automations/calendar-sync && python3 -m unittest test_sync_core
# force a pass at the next tick (within a minute): make the backstop due
python3 -c "import json;p='.work/state/watch.json';w=json.load(open(p));w['full_start']='2000-01-01T00:00:00+00:00';json.dump(w,open(p,'w'))"
# restart the watcher (it ticks at once on start)
launchctl kickstart -k "gui/$(id -u)/com.user.calendar-sync.watch"
# is it running? ('watch: started … Calendar access granted' in host.log on every start)
launchctl list | grep calendar-sync; pgrep -lx cal-watch
```
A Claude session's shell can't read Calendar (gotcha 6): it reads host.log, `.work/state/
last-read.json`, `calendars.txt`, `watch.json` and the ledgers. It can copy Apple Calendar's database
(`~/Library/Group Containers/group.com.apple.calendar/Calendar.sqlitedb*`) to the scratchpad and query
the copy with sqlite3 (dates are seconds since 2001; add 978307200 for Unix time).

## Limits
- Runs only while the **Mac is awake**. The daily summary makes liveness observable. On the power
  adapter KN7X2Y65NX never sleeps (`pmset` AC `sleep 0`); on battery it sleeps after 15 idle minutes,
  so the European-morning runs in the Pacific night need it plugged in (2026-11-23 02:15–06:56 it
  slept, on battery (inferred): the only two runs came in brief wakes and both timed out).
- **GigaCloud through Google lags by hours.** GigaCloud is an Exchange calendar that reaches Google
  only as a subscription by URL (`…@import.calendar.google.com`), and Google fetches that feed on its
  own timer. Observed 2026-10-26 → 11-24: GigaCloud changes landed in Google in 28 batches, always at
  :15 past an hour and never less than 5 h apart (25 of 27 gaps 6 h or more), so Google fetches the
  feed about every 5–6 h or less often (inferred). Reading GigaCloud's Exchange account in Apple
  Calendar (Reverse leg) cuts that to Exchange's push to the Mac plus a few seconds. Google's own
  GigaCloud calendar stays hours behind, and Apple Calendar syncs only while the Mac is awake.
- **Apple Calendar's copy of SoftServe can drift from the server** (gotcha 11); the sync copies the
  copy. The weekly drift check finds it within a week; between checks a meeting someone ended or moved
  may still show in Google, or a new one be missing. The fix is a re-download (next section).
- **GigaCloud's blocks show up in Google, hours later** (inferred: the feed publishes every event with
  its details). After Google's next fetch, the GigaCloud calendar in Google shows a "Busy" next to each
  `SS:` copy and personal event it came from. They never feed back (Anti-recursion).
- A Google refresh-token lapse (only if the consent screen reverts to "Testing") needs a re-`auth`;
  surfaced via the daily summary as a write error.

## Weekly drift check
The desktop app's scheduled task `calendar-sync-drift-check` (Mondays 07:10 Mac-local; runs while
the app is open and the Mac awake, or at the next launch) follows `drift-check.md`: it lists
SoftServe's events for the next 13 days through the Microsoft 365 connector, runs `drift_check.py`
against the last EventKit read, drops changes the sync simply hasn't seen yet (server
`lastModifiedDateTime` vs the read's time), and sends one Telegram message to General only when
something differs or the check fails. It is a Claude session on Opus (Alex, 2026-12-10: the first
run took 12 minutes on Fable for mechanical paging), so it costs tokens once a week; the sync itself
uses none.

## Resetting Apple Calendar's copy
When the drift check (or a missing or ghost meeting) shows Apple Calendar's copy of SoftServe is
off, re-download it:
1. **Pause the sync:** `launchctl bootout "gui/$(id -u)/com.user.calendar-sync.watch"; pkill -x
   cal-watch`. While an account re-downloads, Apple Calendar holds part of it; `run.py` holds any pass
   whose SoftServe read shrank by half or more, but a pass on a read 60% complete would still delete
   the copies of the meetings not yet back.
2. **System Settings → Internet Accounts → the SoftServe Exchange account → Calendars off**, wait
   ~10 seconds, **on**. Apple Calendar drops the account's events and downloads them again from the
   server (a minute or two).
3. **Check it is complete:** the copied database (Test / verify) holds about as many timed events in
   the window as before, the ghosts are gone and the missing meetings are there.
4. **Resume:** `bash setup.sh --watch`. Every meeting comes back with a new external id (gotcha 2),
   so the first pass re-creates every `SS:` copy and GigaCloud block once, and removes the ghosts'
   copies and blocks; SoftServe's Busy blocks are relinked by their markers. Nobody is notified. On
   2026-12-10: Google +37 −65, GigaCloud +22 −61, one SoftServe block moved; afterwards Google held
   exactly one copy per meeting.

## Uninstall
```bash
launchctl bootout "gui/$(id -u)" "$HOME/Library/LaunchAgents/com.user.calendar-sync.watch.plist"; pkill -x cal-watch
launchctl bootout "gui/$(id -u)" "$HOME/Library/LaunchAgents/com.user.calendar-sync.plist"   # the fallback agent, if installed
```
