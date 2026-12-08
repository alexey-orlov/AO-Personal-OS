# Jumpstart outreach tracker: registry and sync ledger

Maps each AI Jumpstart outreach account to its tracker docs and its wiki home, and records the tracker version the wiki has folded. The contract that uses it: `.claude/references/jumpstart-outreach-tracker.md`.

- **Tracker:** [California Jumpstart Outreach](https://claude.ai/artifact/5spjsfxGjGhj9ynmkh67qe), a private claude.ai artifact. Collections `accounts` (research) and `tracking` (status, next step, contacts, account summary), one doc per slug; read and written with `ArtifactData`.
- **Last full sync:** 2026-12-02, both directions, all rows below.

## Accounts

In the tracker's priority order. "Folded" is the `tracking` version the wiki reflects.

| Slug | Account | Wiki home | Folded | On |
|---|---|---|---|---|
| semtech | Semtech | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 18 | 2026-12-07 |
| horizon-surgical-systems | Horizon Surgical Systems | [horizon-surgical-systems](../areas/softserve/horizon-surgical-systems.md) | 19 | 2026-12-07 |
| generac | Generac (with ecobee) | [generac](../areas/softserve/generac.md) | 22 | 2026-12-07 |
| blackberry | BlackBerry (QNX) | [blackberry](../areas/softserve/blackberry.md) | 18 | 2026-12-07 |
| nextera-energy | NextEra Energy | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 7 | 2026-11-23 |
| loreal-north-america | L'Oréal North America | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 15 | 2026-12-07 |
| also | ALSO (listed as Ride Also) | [also](../areas/softserve/also.md) | 21 | 2026-12-07 |
| maximo-robotics | Maximo Robotics | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 23 | 2026-12-04 |
| aes | AES (Maximo's parent) | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-11-23 |
| lumentum | Lumentum | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 18 | 2026-12-07 |
| hexagon-mining | Hexagon Mining | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 6 | 2026-12-04 |
| georgia-pacific | Georgia-Pacific | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 9 | 2026-12-04 |
| shi-teoco | SHI / TEOCO | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 5 | 2026-12-04 |
| oncor-electric | Oncor Electric | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 4 | 2026-11-26 |
| matternet | Matternet | [matternet](../areas/softserve/matternet.md) | 6 | 2026-12-07 |
| terra-firma | Terra Firma (likely Zohardi) | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 4 | 2026-12-07 |
| allied-universal | Allied Universal | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 9 | 2026-12-07 |
| koh-young-america | Koh Young America | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 5 | 2026-12-07 |
| logitech | Logitech | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-07 |
| brain-corp | Brain Corp | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 6 | 2026-12-04 |
| benchling | Benchling | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 4 | 2026-12-04 |
| genentech | Genentech | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 4 | 2026-12-04 |
| amgen | Amgen | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 4 | 2026-12-04 |
| intuitive-surgical | Intuitive Surgical | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 4 | 2026-12-04 |
| masimo | Masimo | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 3 | 2026-12-04 |
| dexcom | Dexcom | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 4 | 2026-12-04 |

## Pending pushes

Tracker writes that failed, and new account names heard on calls (`new-account:` lines). Headless runs cannot write the tracker, so they queue here, each line worded so it can be applied as is. The desktop app's scheduled task `outreach-tracker-push` pushes slug lines every 15 minutes and clears them (an interactive session does the same before its own task); `new-account:` lines stay for Alex. A line queued over an hour sets off a Telegram alert from the call pipeline.

- `also` (from the 12-07 Kelly meeting call, `context/areas/softserve/calls/jumpstart-pm/2026-12-07_183257_sales-call_20261207160205B42135CA.md`): status stays `next` (Kelly asked for an estimate; `won` needs a signed contract). Rewrite `notes`, keeping any point Alex wrote that still holds, to: "12-07: Kelly picked the AI Jumpstart on test automation for one pilot team of 6–7 engineers on one project and asked for pricing and scope before any scoping workshop; budget decides (she'd rather train her own team than pay for more engineers). Next: Alex sends more detailed Jumpstart slides and the price; confirm whether 'Hill testing' means HIL rigs or human-in-the-loop test writing; the ~1.5 h use-case workshop only if she approves. Account team sends the deck and the NASDAQ training case. Manufacturing: Kelly takes it to ALSO's factory team." Set `updated_at` (the next step changed). Milestone: none set; clear `milestone_date` / `milestone_note` if they still hold the 12-07 meeting.
