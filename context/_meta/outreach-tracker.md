# Jumpstart outreach tracker: registry and sync ledger

Maps each AI Jumpstart outreach account to its tracker docs and its wiki home, and records the tracker version the wiki has folded. The contract that uses it: `.claude/references/jumpstart-outreach-tracker.md`.

- **Tracker:** [California Jumpstart Outreach](https://claude.ai/artifact/FcEphALf6KFGgQqFXYzrPJ), a private claude.ai artifact (database slug `764b7dd1-4747-436e-8e52-80995e6aa209`). Collections `accounts` (research) and `tracking` (status, next step, contacts, account summary), one doc per slug; read and written with the claude-artifacts MCP database tools. It moved to this Claude account on 2026-12-08 with every record intact, and each doc's version restarted at 1 (earlier notes cite the old account's numbers).
- **Last full sync:** 2026-12-02, both directions, all rows below.
- **Last comms sweep:** 2026-12-11T21:45:00Z (Teams chats and Outlook mail read up to this time by `outreach-comms-sweep`; the 12-07 → 12-11 backlog was read by hand on 2026-12-11)

## Accounts

In the tracker's priority order. "Folded" is the `tracking` version the wiki reflects.

| Slug | Account | Wiki home | Folded | On |
|---|---|---|---|---|
| semtech | Semtech | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| horizon-surgical-systems | Horizon Surgical Systems | [horizon-surgical-systems](../areas/softserve/horizon-surgical-systems.md) | 2 | 2026-12-10 |
| generac | Generac (with ecobee) | [generac](../areas/softserve/generac.md) | 1 | 2026-12-08 |
| blackberry | BlackBerry (QNX) | [blackberry](../areas/softserve/blackberry.md) | 1 | 2026-12-08 |
| nextera-energy | NextEra Energy | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| loreal-north-america | L'Oréal North America | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-11 |
| also | ALSO (listed as Ride Also) | [also](../areas/softserve/also.md) | 1 | 2026-12-08 |
| maximo-robotics | Maximo Robotics | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| aes | AES (Maximo's parent) | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| lumentum | Lumentum | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| hexagon-mining | Hexagon Mining | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| georgia-pacific | Georgia-Pacific | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-11 |
| shi-teoco | SHI / TEOCO | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-11 |
| oncor-electric | Oncor Electric | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| matternet | Matternet | [matternet](../areas/softserve/matternet.md) | 2 | 2026-12-10 |
| terra-firma | Terra Firma (likely Zohardi) | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-10 |
| allied-universal | Allied Universal | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| koh-young-america | Koh Young America | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-10 |
| logitech | Logitech | [logitech](../areas/softserve/logitech.md) | 4 | 2026-12-10 |
| brain-corp | Brain Corp | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-10 |
| benchling | Benchling | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| genentech | Genentech | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-09 |
| amgen | Amgen | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-09 |
| intuitive-surgical | Intuitive Surgical | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-09 |
| masimo | Masimo | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| dexcom | Dexcom | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-09 |
| trimble | Trimble | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 3 | 2026-12-10 |
| briggs-stratton | Briggs & Stratton | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 4 | 2026-12-10 |
| vermeer | Vermeer | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 3 | 2026-12-10 |
| omterra | Omterra (formerly Siemens Energy) | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 3 | 2026-12-10 |
| honeywell | Honeywell | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 3 | 2026-12-10 |
| gallagher-kaiser | Gallagher-Kaiser | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 3 | 2026-12-10 |
| magic-leap | Magic Leap | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-10 |

## Pending pushes

Tracker writes that failed, and new accounts raised on calls (`new-account:` lines, in the format of the contract's section "New accounts from calls and chats"). Headless runs cannot write the tracker, so they queue here, each line worded so it can be applied as is. The desktop app's scheduled task `outreach-tracker-push` pushes every line every 15 minutes and clears it: a slug line updates its row; a `new-account:` line creates the row, marked research queued, and adds it to the table above. An interactive session does the same before its own task. A line queued over an hour sets off a Telegram alert from the call pipeline.

- new-account: granite-construction | Granite Construction | oracle | Chris Chandler | talking | 10.12: raised by Chris Chandler on his catch-up call for the Oracle offers, with our two Saudi Binladin Group proofs of concept on Primavera data as the reference; whether Granite runs Oracle or Primavera is not confirmed. 11.12: its Oracle one-pager is final (three cases, each with a short film) in OneDrive Projects/Oracle/Customers/Granite Construction, held until Chris confirms. Next: Chris checks Oracle and Primavera use with his Granite contacts. | Chris Chandler's account (CSM Carla Thore, DO Oleksandr Ovadenko, per the outreach list); the relationship is not yet checked in the CRM. | context/areas/softserve/logitech.md | On the outreach list only as an Oracle AI Packs row (row 86); raised by Chris Chandler (owner) on the 10.12 call. (`context/areas/softserve/calls/2026-12-10_123249_default_2026121012052951A223D0.md`)
- new-account: moss-associates | Moss & Associates | oracle | Rob Duckworth | talking | 11.12: raised by Rob Duckworth on his accounts call for the Oracle offers: the NVIDIA-funded proof-of-concept route on Oracle Cloud, with our two Saudi Binladin Group proofs of concept as the reference; Moss runs Oracle-based internal systems (ERP, planning), cloud or on-premises unknown, and Rob sees a fit for construction cost forecasting. Next: Rob and Alex reach the delivery director, Diyan Dimov, and the CSL, Wojciech Justkowiak; a catch-up with Rob the week of 14.12. | Existing client with an active MSA (staffing work running); two 2026 estimating-platform deals tied to Procore, Oracle and Fabric closed without a win. | context/areas/softserve/oracle.md#open-loops | On the outreach list only as an Oracle AI Packs row (row 88); raised by Rob Duckworth (AE) on the 11.12 call; HQ Fort Lauderdale, Florida, outside California. (`context/areas/softserve/calls/jumpstart-pm/2026-12-11_112527_default_20261211111044A9FB62BA.md`)
- new-account: tbc-corp | TBC Corp | oracle | Rob Duckworth | talking | 11.12: raised by Rob Duckworth on his accounts call for the Oracle offers: a privately held tire distributor moving to Oracle Fusion, not fully live; a forecasting angle possible later. Next: Rob gets an update on the Fusion implementation from colleagues on site the week of 14.12. | Existing client (last revenue Dec 2025, no active MSA; CSL Wojciech Justkowiak, DO Manuel Ferraresi); SoftServe is trying to sell Apigee API work there and came late to the Oracle implementation. | context/areas/softserve/oracle.md#open-loops | Not on the outreach list; raised by Rob Duckworth on the 11.12 call; HQ Palm Beach Gardens, Florida, outside California. (`context/areas/softserve/calls/jumpstart-pm/2026-12-11_112527_default_20261211111044A9FB62BA.md`)
