# Jumpstart outreach tracker: registry and sync ledger

Maps each AI Jumpstart outreach account to its tracker docs and its wiki home, and records the tracker version the wiki has folded. The contract that uses it: `.claude/references/jumpstart-outreach-tracker.md`.

- **Tracker:** [California Jumpstart Outreach](https://claude.ai/artifact/5spjsfxGjGhj9ynmkh67qe), a private claude.ai artifact. Collections `accounts` (research) and `tracking` (status, next step, contacts, account summary), one doc per slug; read and written with `ArtifactData`.
- **Last full sync:** 2026-12-02, both directions, all rows below.

## Accounts

In the tracker's priority order. "Folded" is the `tracking` version the wiki reflects.

| Slug | Account | Wiki home | Folded | On |
|---|---|---|---|---|
| semtech | Semtech | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 11 | 2026-12-01 |
| horizon-surgical-systems | Horizon Surgical Systems | [horizon-surgical-systems](../areas/softserve/horizon-surgical-systems.md) | 13 | 2026-12-01 |
| generac | Generac (with ecobee) | [generac](../areas/softserve/generac.md) | 15 | 2026-12-02 |
| blackberry | BlackBerry (QNX) | [blackberry](../areas/softserve/blackberry.md) | 12 | 2026-11-30 |
| nextera-energy | NextEra Energy | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 7 | 2026-11-23 |
| loreal-north-america | L'Oréal North America | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 5 | 2026-11-27 |
| also | ALSO (listed as Ride Also) | [also](../areas/softserve/also.md) | 17 | 2026-11-30 |
| maximo-robotics | Maximo Robotics | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 21 | 2026-12-03 |
| aes | AES (Maximo's parent) | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-11-23 |
| lumentum | Lumentum | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 11 | 2026-12-02 |
| hexagon-mining | Hexagon Mining | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 5 | 2026-11-30 |
| georgia-pacific | Georgia-Pacific | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 7 | 2026-11-30 |
| shi-teoco | SHI / TEOCO | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 4 | 2026-11-26 |
| oncor-electric | Oncor Electric | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 4 | 2026-11-26 |
| matternet | Matternet | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-11-30 |
| terra-firma | Terra Firma (likely Zohardi) | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-11-30 |
| allied-universal | Allied Universal | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-01 |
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

- generac (2026-12-02, [call](../areas/softserve/calls/jumpstart-pm/2026-12-02_102739_default_20261202102402298B13DE.md)): notes → the tailored deck was reviewed with Oksana 12-02; next, Alex sends her a draft ecobee email to take the account beyond IoT; the Thu 12-03 follow-up sets the January firmware tasks. Status stays `board` (no client meeting with the offer agreed, so `client` isn't met).
- semtech (2026-12-03, [call](../areas/softserve/calls/jumpstart-pm/2026-12-03_082336_default_20261203081023FD614FC2.md)): notes → way in through the Cloud Director SoftServe serves (likely Alex Reznik, inferred) for software-side enablement, after Olha checks with delivery on the amendments and tool use; Alex sends a sharper one-pager by 12-04 (tailored + generic versions); Olha starts a cold email campaign and raises the offer at her Semtech procurement meeting (~12-17). Re-judge status: `board` → `client` if the procurement meeting with the offer on its agenda counts as an agreed client meeting; milestone_date 2026-12-17 (approximate), milestone_note "Olha Bilak raises the offer at her meeting with Semtech procurement; date approximate". Plus (2026-12-03, chat): the tailored client-facing one-pager is made (OneDrive `AI Jumpstart for Hardware & Embedded R&D/Customer one-pagers/Agentic Engineering Jumpstart for Physical Products - SoftServe one-pager for Semtech.pdf`, the deck's four focus areas; its AirLink cloud row reaches the client only after delivery's OK, as for the deck); next, Alex reviews it and sends it to Olha with the generic page for her campaign. A push of all four lines on 2026-12-03 was refused by the session's auto-mode check, so they wait for a run Alex allows.
- allied-universal (2026-12-03, same call): notes → CTO off limits (account side, "until March"); pitch on post-acquisition tool sprawl + the bracelet, 2027 sale/IPO as a hook; Alex sends a sharper one-pager and a custom bracelet video by 12-04; Olha sends robots research, checks the screening systems, runs the email campaign. Re-judge status: `talking` → `board` (Olha asked for client materials to take to the client).
- blackberry (2026-12-02, the generac line's call): notes → the tailored QNX deck was reviewed with Oksana 12-02; next, Alex sends her a draft QNX email, then the deck goes to Andy Gryc. Re-judge status: Oksana asked for client-facing material (the draft email) to take to QNX, which meets `board`; set it if the doc is below.
