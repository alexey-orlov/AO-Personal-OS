# Jumpstart outreach tracker: registry and sync ledger

Maps each AI Jumpstart outreach account to its tracker docs and its wiki home, and records the tracker version the wiki has folded. The contract that uses it: `.claude/references/jumpstart-outreach-tracker.md`.

- **Tracker:** [California Jumpstart Outreach](https://claude.ai/artifact/FcEphALf6KFGgQqFXYzrPJ), a private claude.ai artifact (database slug `764b7dd1-4747-436e-8e52-80995e6aa209`). Collections `accounts` (research) and `tracking` (status, next step, contacts, account summary), one doc per slug; read and written with the claude-artifacts MCP database tools. It moved to this Claude account on 2026-12-08 with every record intact, and each doc's version restarted at 1 (earlier notes cite the old account's numbers).
- **Last full sync:** 2026-12-02, both directions, all rows below.
- **Last comms sweep:** 2026-12-11T21:20:00Z (Teams chats and Outlook mail read up to this time by `outreach-comms-sweep`; the 12-07 → 12-11 backlog was read by hand on 2026-12-11)

## Accounts

In the tracker's priority order. "Folded" is the `tracking` version the wiki reflects.

| Slug | Account | Wiki home | Folded | On |
|---|---|---|---|---|
| semtech | Semtech | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 4 | 2026-12-11 |
| horizon-surgical-systems | Horizon Surgical Systems | [horizon-surgical-systems](../areas/softserve/horizon-surgical-systems.md) | 2 | 2026-12-10 |
| generac | Generac (with ecobee) | [generac](../areas/softserve/generac.md) | 1 | 2026-12-08 |
| blackberry | BlackBerry (QNX) | [blackberry](../areas/softserve/blackberry.md) | 1 | 2026-12-08 |
| nextera-energy | NextEra Energy | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| loreal-north-america | L'Oréal North America | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-11 |
| also | ALSO (listed as Ride Also) | [also](../areas/softserve/also.md) | 4 | 2026-12-11 |
| maximo-robotics | Maximo Robotics | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 4 | 2026-12-11 |
| aes | AES (Maximo's parent) | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-11 |
| lumentum | Lumentum | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| hexagon-mining | Hexagon Mining | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| georgia-pacific | Georgia-Pacific | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-11 |
| shi-teoco | SHI / TEOCO | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-11 |
| oncor-electric | Oncor Electric | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| matternet | Matternet | [matternet](../areas/softserve/matternet.md) | 2 | 2026-12-10 |
| terra-firma | Terra Firma (likely Zohardi) | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-10 |
| allied-universal | Allied Universal | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| koh-young-america | Koh Young America | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 5 | 2026-12-11 |
| logitech | Logitech | [logitech](../areas/softserve/logitech.md) | 4 | 2026-12-10 |
| brain-corp | Brain Corp | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-10 |
| benchling | Benchling | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| genentech | Genentech | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-09 |
| amgen | Amgen | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-09 |
| intuitive-surgical | Intuitive Surgical | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-09 |
| masimo | Masimo | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| dexcom | Dexcom | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-09 |
| trimble | Trimble | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 4 | 2026-12-11 |
| briggs-stratton | Briggs & Stratton | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 6 | 2026-12-11 |
| vermeer | Vermeer | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 4 | 2026-12-11 |
| omterra | Omterra (formerly Siemens Energy) | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 4 | 2026-12-11 |
| honeywell | Honeywell | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 3 | 2026-12-10 |
| gallagher-kaiser | Gallagher-Kaiser | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 3 | 2026-12-10 |
| magic-leap | Magic Leap | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-10 |
| granite-construction | Granite Construction | [logitech](../areas/softserve/logitech.md) | 2 | 2026-12-11 |
| moss-associates | Moss & Associates | [oracle](../areas/softserve/oracle.md#open-loops) | 2 | 2026-12-11 |
| tbc-corp | TBC Corp | [oracle](../areas/softserve/oracle.md#open-loops) | 2 | 2026-12-11 |
| northrop-grumman | Northrop Grumman | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-11 |
| tetra-technologies | Tetra Technologies | [oracle](../areas/softserve/oracle.md#open-loops) | 1 | 2026-12-11 |

## Pending pushes

Tracker writes that failed, and new accounts raised on calls (`new-account:` lines, in the format of the contract's section "New accounts from calls and chats"). Headless runs cannot write the tracker, so they queue here, each line worded so it can be applied as is. The desktop app's scheduled task `outreach-tracker-push` pushes every line every 15 minutes and clears it: a slug line updates its row; a `new-account:` line creates the row, marked research queued, and adds it to the table above. An interactive session does the same before its own task. A line queued over an hour sets off a Telegram alert from the call pipeline.

- new-account: northrop-grumman | Northrop Grumman | hw | Olha Bilak | talking | 8.12 (Teams): Olha Bilak named the big account she takes over from January 2027: Northrop Grumman (heard as "North Stroke" on the 3.12 call: a new logo with a digital-twin project under way; she starts once Rob confirms). Next: research the account; ask Olha at the Wed 16.12 sync when to bring the offer in. | A new logo for SoftServe with a digital-twin project under way; Olha Bilak takes the account over from January 2027. | context/areas/softserve/jumpstart-science.md#active-threads | Raised by Olha Bilak in Teams on 2026-12-08 (heard as "North Stroke" on the 2026-12-03 call); not on the outreach list (context/areas/softserve/comms/2026-12-11_1320_teams-mail.md)
- northrop-grumman: My step: Ask Olha when to bring the offer to Northrop (due 2026-12-16)
- new-account: tetra-technologies | Tetra Technologies | oracle | Kenneth Gilley | client | 10.12 (mail and Teams): Alex wrote to Kenneth Gilley (the account's owner until January), Zach Crane (its contact from January) and Inna Abolikhina about the Oracle Cloud offers (Tetra runs Oracle, JD Edwards included; NVIDIA can fund proofs of concept). Kenneth then spoke with Enrique, Tetra's CIO, who is open to an agentic-SDLC talk in January (date not set); Kenneth introduces Zach in person next week and adds a CRM placeholder; Zach leads the scheduling. Next: Alex's call with Zach on Mon 14.12; research the account; Zach schedules the January talk with the CIO. | Kenneth Gilley owns the account until January 2027, then Zach Crane; a CRM placeholder for the Oracle opportunity is being added. | context/areas/softserve/oracle.md#open-loops | Raised by Alex for the Oracle offers (mail to Kenneth Gilley, 2026-12-10); not on the outreach list (context/areas/softserve/comms/2026-12-11_1320_teams-mail.md)
- tetra-technologies: My step: Call Zach Crane on Tetra (due 2026-12-14)
