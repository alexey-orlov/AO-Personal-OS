# Jumpstart outreach tracker: registry and sync ledger

Maps each AI Jumpstart outreach account to its tracker docs and its wiki home, and records the tracker version the wiki has folded. The contract that uses it: `.claude/references/jumpstart-outreach-tracker.md`.

- **Tracker:** [California Jumpstart Outreach](https://claude.ai/artifact/5spjsfxGjGhj9ynmkh67qe), a private claude.ai artifact. Collections `accounts` (research) and `tracking` (status, next step, contacts, account summary), one doc per slug; read and written with `ArtifactData`.
- **Last full sync:** 2026-11-27, both directions, all rows below.

## Accounts

In the tracker's priority order. "Folded" is the `tracking` version the wiki reflects.

| Slug | Account | Wiki home | Folded | On |
|---|---|---|---|---|
| semtech | Semtech | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 11 | 2026-12-01 |
| horizon-surgical-systems | Horizon Surgical Systems | [horizon-surgical-systems](../areas/softserve/horizon-surgical-systems.md) | 13 | 2026-12-01 |
| generac | Generac (with ecobee) | [generac](../areas/softserve/generac.md) | 14 | 2026-11-30 |
| blackberry | BlackBerry (QNX) | [blackberry](../areas/softserve/blackberry.md) | 12 | 2026-11-30 |
| nextera-energy | NextEra Energy | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 7 | 2026-11-23 |
| loreal-north-america | L'Oréal North America | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 5 | 2026-11-27 |
| also | ALSO (listed as Ride Also) | [also](../areas/softserve/also.md) | 17 | 2026-11-30 |
| maximo-robotics | Maximo Robotics | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 17 | 2026-12-01 |
| aes | AES (Maximo's parent) | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 2 | 2026-11-23 |
| lumentum | Lumentum | [jumpstart-science](../areas/softserve/jumpstart-science.md#active-threads) | 10 | 2026-11-30 |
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

- lumentum (2026-12-02, headless fold of the [12-02 alignment call](../areas/softserve/calls/jumpstart-pm/2026-12-02_081614_default_2026120207491526013368.md)): status talking → client (Ievgen agreed to raise the offer with the client's Head of IT, Dario, at their Thu 12-03 call, one-pager attached; re-judge on push); notes → "Alex sends Ievgen the latest one-pager before Thu 12-03; Ievgen asks Dario which teams exist (software/embedded, firmware, hardware, test), what is in-house vs partners, AI use and its owner, whom to talk to, and introduces Alex if interested; agree one duration (30 days vs 6+ weeks) before the pitch"; milestone_date 2026-12-03, milestone_note "Ievgen Golubiev raises the hardware Jumpstart with Dario (Head of IT) at their weekly, ~12:00; one-pager shared"; account_summary "~4 years of Atlassian Managed Services (Jira/Confluence tickets via ServiceNow) under Ievgen Golubiev; no reach into engineering; earlier upsells went nowhere"; contacts: keep Ievgen Golubiev (SoftServe, Atlassian delivery & presales).
- generac (2026-12-02, headless fold of the [12-02 call on ecobee's teams](../areas/softserve/calls/2026-12-02_084649_default_202612020833550CDD7E83.md)): status stays board (no client meeting with the offer agreed; re-judge on push, and fold in the outcome of Oksana's 12-02 review if the tracker has it); notes → "Alex reviews the project colleague's notes on ecobee's three teams and follows up with questions (in-house hardware/firmware/embedded team sizes, hardware outsourced or not); contact is ecobee's VP of Engineering, whom Oksana knows well; Oksana's OK on the tailored deck"; account_summary → "ecobee IoT platform project (ICS on AWS) kicked off, but MAP funding is doubtful: ecobee has no budget and no AWS usage for 1.5–2 years, AWS can't see the deal working, January start in doubt; ecobee's firmware team is short of engineers and AWS IoT skills".
