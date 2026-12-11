# Jumpstart outreach tracker: registry and sync ledger

Maps each AI Jumpstart outreach account to its tracker docs and its wiki home, and records the tracker version the wiki has folded. The contract that uses it: `.claude/references/jumpstart-outreach-tracker.md`.

- **Tracker:** [California Jumpstart Outreach](https://claude.ai/artifact/FcEphALf6KFGgQqFXYzrPJ), a private claude.ai artifact (database slug `764b7dd1-4747-436e-8e52-80995e6aa209`). Collections `accounts` (research) and `tracking` (status, next step, contacts, account summary), one doc per slug; read and written with the claude-artifacts MCP database tools. It moved to this Claude account on 2026-12-08 with every record intact, and each doc's version restarted at 1 (earlier notes cite the old account's numbers).
- **Last full sync:** 2026-12-02, both directions, all rows below.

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

Tracker writes that failed, and new account names heard on calls (`new-account:` lines). Headless runs cannot write the tracker, so they queue here, each line worded so it can be applied as is. The desktop app's scheduled task `outreach-tracker-push` pushes slug lines every 15 minutes and clears them (an interactive session does the same before its own task); `new-account:` lines stay for Alex. A line queued over an hour sets off a Telegram alert from the call pipeline.

- new-account: Granite Construction (`context/areas/softserve/calls/2026-12-10_123249_default_2026121012052951A223D0.md`) — Chris Chandler's account, raised on the 12-10 call for the Oracle offers, not a Jumpstart: SoftServe's two Saudi Binladin Group POC-stage projects on Primavera data as the reference; its Oracle or Primavera use is unconfirmed (Chris checks with his contacts). Its Oracle one-pager (three cases, each with a short video; redesigned 2026-12-11 so nothing on it assumes Oracle or Primavera) is final in SoftServe OneDrive `Projects/Oracle/Customers/Granite Construction/` and held until Chris confirms (chat, 2026-12-10 and 2026-12-11). Wiki home for now: `context/areas/softserve/logitech.md`.
- new-account: Moss & Associates (`context/areas/softserve/calls/jumpstart-pm/2026-12-11_112527_default_20261211111044A9FB62BA.md`) — Rob Duckworth's construction account, raised on the 12-11 call for the Oracle offers, not a Jumpstart: the NVIDIA-funded Oracle POC route with SoftServe's two Saudi Binladin Group POCs as the reference; it runs Oracle-based internal systems (ERP, planning; listed on Fusion PPM in the 12-08 US Oracle screen), cloud or on-premises unknown. Next: Rob and Alex reach its delivery director, Dion, and its CSL, Wojtek; a catch-up the week of 12-14. Wiki home: `context/areas/softserve/oracle.md`.
- new-account: TBC Corp (`context/areas/softserve/calls/jumpstart-pm/2026-12-11_112527_default_20261211111044A9FB62BA.md`) — Rob Duckworth's prospect, raised on the 12-11 call for the Oracle offers, not a Jumpstart: a privately held tire distributor migrating to Oracle Fusion (not fully implemented); SoftServe is trying to sell Apigee API work there; a possible manufacturing-forecasting angle later. Alex researches it; Rob gets an update from colleagues on site the week of 12-14. Wiki home: `context/areas/softserve/oracle.md`.


