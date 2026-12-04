# Jumpstart outreach tracker: registry and sync ledger

Maps each AI Jumpstart outreach account to its tracker docs and its wiki home, and records the tracker version the wiki has folded. The contract that uses it: `.claude/references/jumpstart-outreach-tracker.md`.

- **Tracker:** [California Jumpstart Outreach](https://claude.ai/artifact/5spjsfxGjGhj9ynmkh67qe), a private claude.ai artifact. Collections `accounts` (research) and `tracking` (status, next step, contacts, account summary), one doc per slug; read and written with `ArtifactData`.
- **Last full sync:** 2026-12-02, both directions, all rows below.

## Accounts

In the tracker's priority order. "Folded" is the `tracking` version the wiki reflects.

| Slug | Account | Wiki home | Folded | On |
|---|---|---|---|---|
| semtech | Semtech | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 14 | 2026-12-03 |
| horizon-surgical-systems | Horizon Surgical Systems | [horizon-surgical-systems](../areas/softserve/horizon-surgical-systems.md) | 14 | 2026-12-03 |
| generac | Generac (with ecobee) | [generac](../areas/softserve/generac.md) | 16 | 2026-12-03 |
| blackberry | BlackBerry (QNX) | [blackberry](../areas/softserve/blackberry.md) | 13 | 2026-12-03 |
| nextera-energy | NextEra Energy | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 7 | 2026-11-23 |
| loreal-north-america | L'Oréal North America | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 5 | 2026-11-27 |
| also | ALSO (listed as Ride Also) | [also](../areas/softserve/also.md) | 19 | 2026-12-03 |
| maximo-robotics | Maximo Robotics | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 21 | 2026-12-03 |
| aes | AES (Maximo's parent) | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-11-23 |
| lumentum | Lumentum | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 11 | 2026-12-02 |
| hexagon-mining | Hexagon Mining | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 5 | 2026-11-30 |
| georgia-pacific | Georgia-Pacific | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 7 | 2026-11-30 |
| shi-teoco | SHI / TEOCO | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 4 | 2026-11-26 |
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

Wiki changes made by a run that could not write the tracker. The next run with `ArtifactData` pushes them and clears the line.

- maximo-robotics (2026-12-04, from the [12-04 follow-up call](../areas/softserve/calls/jumpstart-pm/2026-12-04_063145_sales-call_20261204060243703917F1.md)): status stays `client` (no client request for a workshop yet). `notes` → the engineers (Lukasz Czyz, Tomasz Pietkun) find the offer realistic; gaps: new-feature work and the Blender ↔ Isaac Sim asset prep; robot-side data reachable only while a robot is online; Alex reworks the proposal with Mykola and Roksolana 12-04; next, a deeper-dive with the client to pick the use cases, hoped for the week of 12-07 (not booked). `milestone_date` / `milestone_note`: that deeper-dive, week of 12-07, approximate.
- loreal-north-america (2026-12-04, from the [12-04 call with Rob Duckworth](../areas/softserve/calls/jumpstart-pm/2026-12-04_091706_sales-call_20261204085632643F58B4.md)): status `reached-out` → `board` (Rob agreed to take the offer to the client and asked for materials). `notes` → Rob takes it to the Americas CIO, Cesar, ASAP, nothing expected before January, close in 2027; no R&D buyer yet; Alex sends the updated one-pager and use-case videos (tailored where possible) Mon/Tue 12-07/08, looks up the EMEA contract and account exec, books a follow-up the week of 12-07; Rob checks for active EMEA paper. `account_summary` → no US contract; SoftServe has a large engagement with L'Oréal's EMEA/France digital marketing team (AI content and video); Rob's NA talks, via AWS ProServe, are about lab robotics and a digital twin. `contacts`: none new on SoftServe's side. No milestone (no client meeting set).
- georgia-pacific (2026-12-04, same call): status `not-started` → `talking` (raised with its owner, Rob; inferred). `notes` → Alex reviews it and brings Rob something short and concrete at their follow-up the week of 12-07; open: what AI work was underway, who would sponsor.
- shi-teoco (2026-12-04, same call): status stays `parked` (no fit discussion yet; `talking` needs one). `notes` → owner Rob Duckworth validates the SHI opportunities in the CRM the week of 12-07; Alex owes him something short and concrete before their next catch-up.
