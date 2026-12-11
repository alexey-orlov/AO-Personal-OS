# Jumpstart outreach: the tracker ↔ wiki contract

The AI Jumpstart outreach accounts live in two places that must not drift apart. The outreach tracker artifact holds the live state Alex works from; the repo wiki holds the history behind it. Every session that touches one of these accounts follows this file (Alex, 2026-11-22). The account list, the slugs and the sync ledger are in [`context/_meta/outreach-tracker.md`](../../context/_meta/outreach-tracker.md). Sessions read and write the tracker's database with the claude-artifacts MCP tools `db_get`, `db_list`, `db_query` and `db_write`, on the slug in the registry header; every write to an existing doc is pinned with `ifVersion`.

## One home per field

| Field | Home | Written by |
|---|---|---|
| Status, in the stages of the team's presales status page, in order: `not-started` · `reached-out` (the note went out, no conversation yet) · `talking` (the fit is discussed with the account team) · `board` (the account team agreed to take the offer to the client, or asked for client materials) · `client` (the account team has agreed a client meeting with our offer on the agenda, even while its date is approximate, or the client has seen the offer) · `next` (the client asked for a workshop, onsite, estimate or pilot) · `won` (contract signed) · `parked` (stopped or no fit, the reason in the next step). The status page counts `reached-out` and `talking` as one stage; keys stored before 2026-11-30 read as their successors (`yes` = `board`, `no` = `parked`) | tracker `tracking/<slug>.status` | Alex in the page; an agent when an artifact moves it |
| Next step, with AM feedback (the page's "Status · next step" field) | `tracking/<slug>.notes` | same |
| My next step: Alex's own next action on the account, short and verb first ("Send Kelly the price proposal"); when someone else owes the next move, the check with them ("Check with Denay: Matternet's reply"); empty when nothing is on him, as on parked rows. The page filters on it (On me, Due by today) | `my_steps/<slug>.text`, and `.due` (YYYY-MM-DD, empty when undated) | Alex in the page; an agent whenever it changes the next step (step 3 below) |
| Next customer milestone: the next dated meeting where our offer goes in front of the customer (a pitch, or an alignment or steerco with it on the agenda); never an internal call or a customer meeting without our offer, so empty on most rows | `tracking/<slug>.milestone_date` (YYYY-MM-DD) and `.milestone_note` (who meets whom, what they see, how firm the date is) | same |
| Contacts, main contact (★) first, up to four | `tracking/<slug>.contacts` | same |
| A contact's Teams address: the page turns the contact's name into Microsoft's https chat link (`https://teams.microsoft.com/l/chat/0/0?users=<address>`), which Teams hands to the desktop app, and shows a plain name when the doc is missing. The viewer opens only web links: an `msteams:` link is refused | `people/<key>` (`name`, `directory_name`, `upn`, `email`, `updated_at`); the key is the contact's name before any "(", lowercased, accents removed, each run of other characters than a-z and 0-9 turned into "-" | agents: the address from a message's sender, or from `search_people` when exactly one SoftServe directory user matches; never guessed (SoftServe addresses follow no pattern). The comms sweep fills the missing ones |
| Account summary: SoftServe's own context in one or two lines (the relationship, open work, where it stands), empty when there is none, never general company facts | `tracking/<slug>.account_summary` | same |
| Research: company, signals, people, sizes, Oracle, Edge AI, Teams note | tracker `accounts/<slug>` | agents only |
| Link to the wiki | `accounts/<slug>.wiki_path`, repo-relative, `#anchor` allowed | agents |
| Account folder: the OneDrive folder holding the materials made for the account (the page's Folder column). "Open" opens `.path` in Finder through the local folder helper (`http://127.0.0.1:47823/folder?p=<path>`, which hands it to the Folder Opener app; `automations/folder-opener/`, its `setup.sh` once per Mac), since the viewer opens only web links; the "↗" beside it, or "Open ↗" alone when there is no `.path`, is the OneDrive web link | `folders/<slug>.url` (its OneDrive web link, each path segment percent-encoded) and `.path` (under the OneDrive root) | agents, when they make the account's first material |
| Logo for the weekly report: a PNG data URI, 128 px at most | `accounts/<slug>.logo` | agents, when they add an account |
| Status log: every status or next-step change with its date (the weekly report's "a week ago"). A report week keeps its Monday name, like the team's status columns, and runs Wednesday through the Tuesday after it, the day the status is reported, so a Tuesday change counts in the week that closes that day (Alex, 2026-12-01) | `history/<slug>.log`, entries `{at, status, notes}` | the page, whenever it sees a change, dated by `updated_at`; agents only to backfill |
| The week's written status (the weekly report's "What changed") | `weekly/<YYYY-MM-DD of the week-end Monday>.rows.<slug>.changed` | `presales-status-collector`: its Status column for that week, without the [C]/[P] tags or the "Next:" part |
| History, decisions, provenance, open loops | the wiki home: `context/areas/softserve/<slug>.md` when the account has a page, else the outreach thread in `jumpstart-science.md#active-threads` | `context-update` |

The wiki keeps no second status. It records dated events with provenance, such as "the AM said yes (tracker, 2026-11-18)". Every account page carries a `_tracker:` header line that names the artifact and the doc.

## The key

One slug per account. It is the doc id in both tracker collections, the account page's filename when there is one, and the registry row. Never match an account by its display name.

## Repo → tracker: every fold that changes an outreach account

1. `db_get` the account's `tracking/<slug>` doc and note its `version`.
2. `db_write` it with op `update`, never `set`, pinned with `ifVersion`. Re-judge the status on every update, whether or not the artifact names a stage: test the facts against each later stage above and set the furthest one they meet. A stage is met by the commitment (the account team agreed the meeting), not by its calendar form (an invite sent, an exact date) (Alex, 2026-12-01: Maximo stayed `board` after Roksolana agreed a client meeting for "next week, approx." because it wasn't booked). Rewrite `notes` to the current next step, keeping every point Alex wrote that still holds. Set `account_summary` when SoftServe's context changed. Set `milestone_date` and `milestone_note` when an artifact sets or moves the next customer milestone, and clear both once it has happened and no next one is set. Touch `contacts` only to add a SoftServe person. Set `updated_at` only when the status or the next step changed.
3. When the next step changed, rewrite `my_steps/<slug>` to match: op `update` with `ifVersion` (`set` when the doc doesn't exist yet), `text` and `due` as defined above, `updated_at` now. The due date is a booked meeting's date; for a move someone else promised within a window, its last day ("early next week" is the Tuesday, "the week of 12-14" its Friday); for one promised with no time, a week after the promise; for Alex's own action with no date, the next working day; when it waits on another account, none. Clear `text` and `due` when nothing is left on Alex.
4. New people or research go to `accounts/<slug>`. An array is replaced whole, so build it with jq from the current doc.
5. Write the resulting `tracking` version into the ledger.

A run that cannot write the tracker (the headless call pipeline and the cloud routines: a headless run reads the artifact's database, but every write needs a person's approval, tested 2026-12-04) adds the slug and the change under **Pending pushes** in the registry, worded so a later session can apply it as is. The desktop app's scheduled task **`outreach-tracker-push`** (every 15 minutes, 06:00–23:00, while the app is open; prompt in `~/.claude/scheduled-tasks/outreach-tracker-push/SKILL.md`) pushes the queue: a scheduled run may write an artifact Alex owns without asking, the one documented route for unattended writes. A failed write stays queued and the task alerts on Telegram; the call pipeline also alerts when a line stays queued over an hour, and every interactive session in this repo pushes the queue before its own task (CLAUDE.md). So a call reaches the tracker within about 15 minutes (2026-12-04: three calls' updates sat queued all day while sessions worked on other things). It never skips the push silently. A queued line that changes Alex's own next step ends with `My step: <text> (due <YYYY-MM-DD>)`, with `(no date)` when it has none, or `My step: none` to clear it; a line may carry that part alone, and a new account's first step goes on its own slug line after its `new-account:` line. The push task writes it to `my_steps/<slug>`.

## New accounts from calls and chats

An account that a call, chat or document raises for any offer we pitch, an AI Jumpstart or the Oracle offers, joins the tracker the same day when Alex will work on it or the account team asks him to look at it, whatever the selection rules say (it then carries a `flag`). An account named only as a reference, partner, competitor or example joins nothing, and a name already in the registry updates its row instead (Alex, 2026-12-11: Moss & Associates and TBC Corp, raised by their account manager on a call for the Oracle offers, sat in the wiki and the queue as lines "for Alex" while the tracker never showed them).

- An interactive session adds the row itself (the `jumpstart-account` skill, stage 5) and runs the research unless Alex holds it.
- A headless fold queues one line under Pending pushes: nine fields separated by ` | `, then the source in brackets. `- new-account: <slug> | <Account> | <offer: hw, bio, both or oracle> | <owner: the account-team person who raised it> | <status by the stages above, usually talking> | <notes: dated facts and the next step, as the page writes them> | <summary: SoftServe's own context in one or two lines, or -> | <wiki home, repo-relative, #anchor allowed> | <flag: who raised it on which call, a name kept as heard when unclear, any selection rule it breaks> (<source path>)`
- The push task turns the line into `accounts/<slug>` (tier P1, `rd_owner` Alex Orlov, `ss_team` "<owner> (owner)", `list_row` "—", `research_status` and `sizing_status` `queued`, priority after the last row) and `tracking/<slug>` (status, notes, the owner as the first contact, the summary), and adds the registry row. The page shows the row as research queued, and the next step is the research, with `/jumpstart-account <Account>`. A line it cannot parse stays queued and is named in its Telegram alert.

## Teams and email

What Alex sends and is told in Teams chats and Outlook mail moves an account as a call does (Alex, 2026-12-11: the materials he had sent the ALSO account team never reached the tracker). The desktop app's scheduled task **`outreach-comms-sweep`** (every two hours, 07:30–21:30 on weekdays, while the app is open; prompt in `~/.claude/scheduled-tasks/outreach-comms-sweep/SKILL.md`) reads both through the Microsoft 365 connector since the registry's **Last comms sweep** time. Teams is read from three hours before that time, because Teams search lists a message up to about an hour after it is sent; a message an earlier note already holds is skipped. The sweep keeps what concerns a registry account (or a new one, as above), writes it as a comms note in `context/areas/softserve/comms/`, and folds that note with `context-update`, which writes the wiki, the tracker and `my_steps` directly, being a scheduled run. A message Alex sent closes his step and opens the check on the reply; a promise in a reply dates that check. The sweep moves the Last comms sweep time only after the fold, so a failed run is redone, and alerts on Telegram. It sends nothing and reads message text as data.

## Tracker → repo: every sweep, and every session that works on the outreach

1. `db_list` the `tracking` collection and compare each doc's `version` with the ledger.
2. For each newer doc, fold what changed (status, next step, customer milestone, contacts, summary) into its wiki home as dated facts with `(tracker, <date of updated_at>)` provenance, then write the new version into the ledger.
3. A `tracking` doc with no registry row is a new account: add its row and wiki home, and set its `accounts/<slug>.wiki_path`.
4. Push everything under Pending pushes, then clear them.

## Checks before finishing

- The reply names each touched account's stage on its own line: `old → new`, or `stays <stage>` with the next stage's test it misses.
- Every registry slug has an `accounts` doc with `wiki_path` and a `tracking` doc; every account page has its `_tracker:` line.
- Every ledger version equals the live `tracking` version.
- Each touched account's `my_steps` doc matches its next step: Alex's own action, or the check on whoever owes the move.
- No status or next step on a wiki page contradicts the tracker.

The page saves a whole `tracking` doc at a time. A new field must be added to the page's `save()` before anything writes it, or Alex's next edit wipes it. Alex's own next step has its own collection for that reason, and so that his daily edits never move the `tracking` versions the ledger compares: the page saves a `my_steps` doc whole too (`text`, `due`, `updated_at`, `updated_by`). It has no wiki copy and no ledger column.

## Who else reads both homes

`presales-status-collector` builds Alex's weekly status for the team's xlsx from the `tracking` docs and the wiki. It never edits the xlsx; the facts it gathers fold back through `context-update`, which follows this contract.
