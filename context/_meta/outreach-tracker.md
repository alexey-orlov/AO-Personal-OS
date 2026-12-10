# Jumpstart outreach tracker: registry and sync ledger

Maps each AI Jumpstart outreach account to its tracker docs and its wiki home, and records the tracker version the wiki has folded. The contract that uses it: `.claude/references/jumpstart-outreach-tracker.md`.

- **Tracker:** [California Jumpstart Outreach](https://claude.ai/artifact/FcEphALf6KFGgQqFXYzrPJ), a private claude.ai artifact (database slug `764b7dd1-4747-436e-8e52-80995e6aa209`). Collections `accounts` (research) and `tracking` (status, next step, contacts, account summary), one doc per slug; read and written with the claude-artifacts MCP database tools. It moved to this Claude account on 2026-12-08 with every record intact, and each doc's version restarted at 1 (earlier notes cite the old account's numbers).
- **Last full sync:** 2026-12-02, both directions, all rows below.

## Accounts

In the tracker's priority order. "Folded" is the `tracking` version the wiki reflects.

| Slug | Account | Wiki home | Folded | On |
|---|---|---|---|---|
| semtech | Semtech | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| horizon-surgical-systems | Horizon Surgical Systems | [horizon-surgical-systems](../areas/softserve/horizon-surgical-systems.md) | 1 | 2026-12-08 |
| generac | Generac (with ecobee) | [generac](../areas/softserve/generac.md) | 1 | 2026-12-08 |
| blackberry | BlackBerry (QNX) | [blackberry](../areas/softserve/blackberry.md) | 1 | 2026-12-08 |
| nextera-energy | NextEra Energy | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| loreal-north-america | L'Oréal North America | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| also | ALSO (listed as Ride Also) | [also](../areas/softserve/also.md) | 1 | 2026-12-08 |
| maximo-robotics | Maximo Robotics | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| aes | AES (Maximo's parent) | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| lumentum | Lumentum | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| hexagon-mining | Hexagon Mining | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| georgia-pacific | Georgia-Pacific | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| shi-teoco | SHI / TEOCO | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| oncor-electric | Oncor Electric | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| matternet | Matternet | [matternet](../areas/softserve/matternet.md) | 1 | 2026-12-08 |
| terra-firma | Terra Firma (likely Zohardi) | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| allied-universal | Allied Universal | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| koh-young-america | Koh Young America | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| logitech | Logitech | [logitech](../areas/softserve/logitech.md) | 1 | 2026-12-08 |
| brain-corp | Brain Corp | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| benchling | Benchling | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| genentech | Genentech | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-09 |
| amgen | Amgen | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-09 |
| intuitive-surgical | Intuitive Surgical | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-09 |
| masimo | Masimo | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-08 |
| dexcom | Dexcom | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-09 |
| trimble | Trimble | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 3 | 2026-12-10 |
| briggs-stratton | Briggs & Stratton | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 4 | 2026-12-10 |
| vermeer | Vermeer | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 3 | 2026-12-10 |
| omterra | Omterra (formerly Siemens Energy) | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-12-10 |
| honeywell | Honeywell | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-10 |
| gallagher-kaiser | Gallagher-Kaiser | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-10 |
| magic-leap | Magic Leap | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 1 | 2026-12-10 |

## Pending pushes

Tracker writes that failed, and new account names heard on calls (`new-account:` lines). Headless runs cannot write the tracker, so they queue here, each line worded so it can be applied as is. The desktop app's scheduled task `outreach-tracker-push` pushes slug lines every 15 minutes and clears them (an interactive session does the same before its own task); `new-account:` lines stay for Alex. A line queued over an hour sets off a Telegram alert from the call pipeline.

- `logitech` (queued 2026-12-10 from `context/areas/softserve/calls/2026-12-10_123249_default_2026121012052951A223D0.md`): `tracking/logitech.status` `talking` → `board` (the account owner, Chris Chandler, agreed to take the hardware/firmware Jumpstart to Logitech, only the timing is open; no client meeting agreed, so not `client`; if the live status is already further, keep it). Set `tracking/logitech.notes` to: "Two plays agreed with Chris Chandler on 12-10: the hardware/firmware Jumpstart in R&D and an Oracle AIDP offer into enterprise IT. Next: send Chris a one-pager for each (12-10/11), then a 30-minute meeting with the delivery leads, Oleg Khomyk and Irina, in the week of 12-14 (to be confirmed); after it, agree with Chris when to pitch the hardware/firmware offer, so that it does not land while the first program's results are pending. Chris takes the Oracle messaging to his boss Hugh and on to Logitech's CTO, likely after the holidays. Open: who owns firmware and hardware at Logitech." (keep any point Alex wrote there that still holds). Set `tracking/logitech.account_summary` to: "SoftServe works in Logitech's R&D software engineering group, with no involvement in enterprise IT. An agentic SDLC POC, done as a SoftServe investment and run with Logitech's own pod in India, is in its assess phase, measured over about two months; Logitech viewed SoftServe's part very favorably. Little agentic AI work so far in hardware and firmware. Enterprise IT is heavily on Oracle." (if a summary exists, merge, don't replace). No milestone (the 12-10 call was internal). Set `accounts/logitech.wiki_path` to `context/areas/softserve/logitech.md`. After the push, set the registry row's Folded version and date.
- new-account: Granite Construction (`context/areas/softserve/calls/2026-12-10_123249_default_2026121012052951A223D0.md`) — Chris Chandler's account, raised on the 12-10 call for the Oracle offers, not a Jumpstart: SoftServe's two Saudi Binladin Group POC-stage projects on Primavera data as the reference; its Oracle or Primavera use is unconfirmed (Chris checks with his contacts). Wiki home for now: `context/areas/softserve/logitech.md`.


