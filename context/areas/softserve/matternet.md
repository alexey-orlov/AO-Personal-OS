# Matternet: the hardware Jumpstart pursuit

_status: Denay Wilking's lost drone-delivery account (SoftServe's earlier work there ended when testing took too long with an offshore third party). On 2026-12-04 the tailored deck was reworked around three focus areas from a case review on the 12-01 process map, each followed by a generic use-case video, and a customer one-pager was built. The deck, the one-pager and the forward note for the COO wait on Alex sending them to Denay for her OK, and the page's video links on the films going public._
_updated: 2026-12-04_
_tracker: [California Jumpstart Outreach](https://claude.ai/artifact/5spjsfxGjGhj9ynmkh67qe), doc `matternet`: the live status, next step, contacts and account summary · registry and sync ledger: [outreach-tracker](../../_meta/outreach-tracker.md)_

## Snapshot

- **The company** (public): Matternet, Inc. (Mountain View, CA) designs, certifies, builds and operates autonomous delivery drones for hospitals, labs, food and retail. The FAA type-certified M2 flies in the US, the UK and Switzerland; the M3 drone, Dock and Portal, unveiled 2026-09-28, target commercial service in 2H 2027; a cloud platform (Mission Control) runs the fleet. About 31 employees (SEC 8-K, 2026-03), about 20 in engineering. Listed by reverse merger in May 2026; the Aug 2026 10-Q carries going-concern doubt and the 2026-12-10 stockholder meeting votes on a reverse split for a Nasdaq listing (all keep off slides). (research, 2026-11-30 and 2026-12-04)
- **How they build and test**: [Matternet R&D Loop](https://claude.ai/artifact/GHU1bcfwebuywuLJL6HSHU) (2026-12-01; source in OneDrive `Outreach/Account discovery/`, research in `one-pager-build/research/matternet/`): each change climbs simulation, the bench, HIL rigs and flight test; certification adds an FAA-agreed flight campaign; the autopilot is their own branch of ArduPilot. The 12-04 refresh (`refresh-2026-12-04.md`): M2's branch is upstream Copter 4.0.5 plus 268 commits and M3's is upstream 4.7.2 plus 6, so none of M2's flight changes is carried over yet; M3's nightly simulation run failed on 12-02 and 12-04 with no new code (flaky, inferred); 8 of the latest 20 commits in their release-automation repo come from an account named "claude" (an AI coding agent already in use, inferred). Testers are hired in-house now (a Software Test Engineer ad of 2026-11-23 requires AI-assisted development). Part 108's final rule is not published.
- **The buyer's org**: the door is the COO, Alexander (Alex) Norman-Elvenich, Denay's contact; the engineering decision sits with Karl Wouters (VP Research and Development) and Aaron Blasdel (Director of Software, new about 2026-10, likely from open-source robotics and ROS, inferred identity) (Sales Navigator, 2026-11-30; refresh, 2026-12-04).
- **SoftServe's history**: the account was lost when testing took too long and working with an offshore third party was hard ([call](calls/jumpstart-pm/2026-11-30_093929_default_2026113009020461AC161B.md)); what was delivered is not known. So every piece frames the program as Matternet's own engineers getting faster, never as outside testing.

## Active threads

- **The tailored deck** (chat, 2026-12-04): rebuilt from `deck-build/customer-decks/customers/matternet.json` (34 slides; OneDrive `Customer decks/AI Jumpstart for Hardware & Embedded R&D - Matternet.pptx/.pdf`, the 11-30 version in `Customer decks/_previous/`). Three potential focus areas, in order: 1 Code few understand, carry M2's autopilot changes onto M3 (agents sort and test; people carry changes over); 2 Manual tests slow releases, simulation tests on each change; 3 Escalations eat the roadmap, turn field faults into simulation tests. Apps break on real devices moved to the other challenges. Each focus area is followed by its video. The aviation compliance block sits after the starting points and takes the certification lead's corrections: under 14 CFR 21.150 every quality-system change is open to FAA review, with notice when one may affect inspection, conformity or airworthiness; M2's criteria neither allow nor forbid AI agents, and M3's standard is not yet named; the author of record is the procedure's choice; model versions are pinned. "Software in the loop" replaces "Hardware in the loop", since an autopilot team reads HIL as its rigs; weeks 4–6 need no rig time.
- **The case review that set them** (OneDrive `deck-build/customer-decks/reviews/matternet/cases-2026-12-04/`: a simulated VP R&D, certification lead and SoftServe tech lead): all three put the carry-over first and simulation tests second, since testing first reads as the outside testing Matternet once paid for. The VP refused cloud-and-drones and the tech lead dropped it. The certification lead blocked the field-fault case as first drafted, so it runs on its conditions: logs the team already holds in its own account, a harmless go-around, the engineer confirms the cause and writes the problem report, and a fix is "checked", never "replayed".
- **Three generic use-case videos** (OneDrive `Use-case videos/Matternet/`, small copies beside; video kit `usecases/drone-*`; no Matternet name or mark, synthetic data): "Sort and test autopilot changes to carry over" (Firmware, 2:18; estimate 100 → 40 engineer hours to sort and test a subsystem's changes), "Test each autopilot change in simulation" (Verification, 2:26; 20 → 6 hours per failsafe change) and "Turn a field fault into a simulation test" (Embedded apps, 2:24; 40 → 12 hours per escalation). Each script was reviewed on text by the VP R&D and tech-lead lenses plus a certification lens across all three, then cold-read on its stills; video 1 was retitled after the page reviews, since its first title read as the agent porting flight code.
- **The customer one-pager** (chat, 2026-12-04): OneDrive `Customer one-pagers/Agentic Engineering Jumpstart for Physical Products - SoftServe one-pager for Matternet.pdf/.html` (copy `one-pager-build/brief/matternet-brief.json`, 420 of 420 words): the three focus areas, each with a video card. A cold reader, a simulated COO, the VP R&D, a designer and a deck check reviewed it. The COO would forward it ("Not another outside test shop: they coach our own engineers on the M3 carry-over and simulation tests. Worth 90 minutes?"); the VP would book the workshop and bring the Director of Software, the staff embedded engineer, the systems lead and the reliability lead. All five caught "agents write no flight code" against video 1's first title; the card now reads "People approve; agents start outside flight code". Its video links (Short.io: `agentic-jumpstart.s.gy/autopilot-carryover`, `/sim-tests-per-change`, `/field-fault-sim-test`) don't exist yet; it goes out only when `--check-links` prints LINKS OK.
- **The forward note** for Denay's message to the COO (made 11-30, tracker `accounts/matternet`) still leads with testing alone and could name the carry-over.
- **Questions that decide the workshop** (the 12-04 reviews): which SoftServe people would see Matternet's code and flight logs, from where, and whether anything leaves its AWS account (the VP's deciding question; U.S. export rules); whether the carry-over owners can give six weeks, and when M3's flight tests need the carried-over branch; which simulator sits behind the autopilot's simulation interface and whether it runs on both branches; which agent outputs Matternet would count toward D&R.110(a) under its means of compliance; where requirements live and whether they export; whether the software tester is on board by week 4.

## People

- Denay Wilking — SoftServe AE (US West) for Matternet, Horizon and Terra Firma → [horizon-surgical-systems](horizon-surgical-systems.md).
- At Matternet: Alexander Norman-Elvenich (COO), Karl Wouters (VP Research and Development), Aaron Blasdel (Director of Software, new), Andreas Raptopoulos (founder and CEO).

## Decisions

- 2026-12-04 — Focus areas in the order the case review set: the M2 → M3 carry-over, simulation tests on each change, field faults turned into simulation tests; cloud and drones moved to the other challenges (chat, 2026-12-04).
- 2026-12-04 — Three Pexels aerials downloaded for the videos (Alex, chat, 2026-12-04).
- 2026-12-04 — The videos follow the generic scheme (no Matternet name or mark), as Horizon's did on Alex's call of 2026-12-03 (chat, 2026-12-04).
- 2026-11-30 — Deck and note built on public facts only; the account's history steers the picks and never appears (chat, 2026-11-30).

## Open loops

Mine:
- Make the one-pager's video links live: create the three Short.io links, point them at public copies of the films (YouTube unlisted, or "Anyone" links), then rerun `--check-links` until LINKS OK (2026-12-04).
- Send Denay the deck, the one-pager and the forward note for her OK; consider naming the carry-over in the forward note.
- Ask Denay what SoftServe delivered before and why it ended.
- Decide whether the video kit's "Escalations eat the roadmap" intro, first used by video 3, keeps factory robots as its "in the field" tile (a series change; chat, 2026-12-04).

Theirs:
- Denay — her OK, then the ask to the COO for a 30–45 minute session with the VP R&D and the Director of Software.

## Activity

- 2026-12-04 — Deck, videos and one-pager (chat, 2026-12-04) — context evaluated and refreshed; focus areas re-picked in a three-lens case review; three generic videos made and reviewed; deck rebuilt (34 slides) and one-pager built, both reviewed by six lenses; tracker v3.
- 2026-12-01 — [Matternet R&D Loop](https://claude.ai/artifact/GHU1bcfwebuywuLJL6HSHU) — how Matternet builds, tests and certifies, team by team, with the deck's challenges as they show there.
- 2026-11-30 — Research, forward note and deck (chat, 2026-11-30) — account researched; the forward note for Denay and a 31-slide deck with an FAA compliance block.
- 2026-11-30 — [Call with Denay and Olena](calls/jumpstart-pm/2026-11-30_093929_default_2026113009020461AC161B.md) — Matternet named as a lost drone account: testing took too long with an offshore third party.
