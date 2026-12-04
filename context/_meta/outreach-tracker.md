# Jumpstart outreach tracker: registry and sync ledger

Maps each AI Jumpstart outreach account to its tracker docs and its wiki home, and records the tracker version the wiki has folded. The contract that uses it: `.claude/references/jumpstart-outreach-tracker.md`.

- **Tracker:** [California Jumpstart Outreach](https://claude.ai/artifact/5spjsfxGjGhj9ynmkh67qe), a private claude.ai artifact. Collections `accounts` (research) and `tracking` (status, next step, contacts, account summary), one doc per slug; read and written with `ArtifactData`.
- **Last full sync:** 2026-12-02, both directions, all rows below.

## Accounts

In the tracker's priority order. "Folded" is the `tracking` version the wiki reflects.

| Slug | Account | Wiki home | Folded | On |
|---|---|---|---|---|
| semtech | Semtech | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 15 | 2026-12-04 |
| horizon-surgical-systems | Horizon Surgical Systems | [horizon-surgical-systems](../areas/softserve/horizon-surgical-systems.md) | 14 | 2026-12-03 |
| generac | Generac (with ecobee) | [generac](../areas/softserve/generac.md) | 16 | 2026-12-03 |
| blackberry | BlackBerry (QNX) | [blackberry](../areas/softserve/blackberry.md) | 13 | 2026-12-03 |
| nextera-energy | NextEra Energy | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 7 | 2026-11-23 |
| loreal-north-america | L'Oréal North America | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 6 | 2026-12-04 |
| also | ALSO (listed as Ride Also) | [also](../areas/softserve/also.md) | 19 | 2026-12-03 |
| maximo-robotics | Maximo Robotics | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 22 | 2026-12-04 |
| aes | AES (Maximo's parent) | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-11-23 |
| lumentum | Lumentum | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 11 | 2026-12-02 |
| hexagon-mining | Hexagon Mining | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 6 | 2026-12-04 |
| georgia-pacific | Georgia-Pacific | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 8 | 2026-12-04 |
| shi-teoco | SHI / TEOCO | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 5 | 2026-12-04 |
| oncor-electric | Oncor Electric | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 4 | 2026-11-26 |
| matternet | Matternet | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-11-30 |
| terra-firma | Terra Firma (likely Zohardi) | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-11-30 |
| allied-universal | Allied Universal | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 3 | 2026-12-03 |
| koh-young-america | Koh Young America | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 3 | 2026-12-01 |
| brain-corp | Brain Corp | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 5 | 2026-11-30 |
| benchling | Benchling | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 3 | 2026-11-23 |
| genentech | Genentech | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 3 | 2026-11-23 |
| amgen | Amgen | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 3 | 2026-11-23 |
| intuitive-surgical | Intuitive Surgical | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 3 | 2026-11-23 |
| masimo | Masimo | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-11-22 |
| dexcom | Dexcom | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 3 | 2026-11-23 |

## Pending pushes

Tracker writes that failed, and new account names heard on calls (`new-account:` lines). Headless runs cannot write the tracker, so they queue here, each line worded so it can be applied as is. The desktop app's scheduled task `outreach-tracker-push` pushes slug lines every 15 minutes and clears them (an interactive session does the same before its own task); `new-account:` lines stay for Alex. A line queued over an hour sets off a Telegram alert from the call pipeline.

- also (from [12-04 call](../areas/softserve/calls/2026-12-04_105416_default_2026120410324652122471.md)): status unchanged (offer with the client; re-judge on push). New `notes`: "12-04 internal prep (Ira, Yuliia, Alex): the Kelly deck is reordered around her: intro recalling earlier talks, her topics (hardware testing, roll-out to Europe), then the wider manufacturing capabilities, ending on the ask for the right people and her introductions. Yuliia reworks it and sends it for Alex's async review; dry run with Alex and Noel before the meeting. Meeting booked 12-07; the call says 'tomorrow at 4 pm', confirm the date." `milestone_date`/`milestone_note`: keep 12-07 "Kelly Veit meeting" unless the 12-05 date is confirmed. Set `updated_at` (next step changed).
