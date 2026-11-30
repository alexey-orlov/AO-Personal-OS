# Horizon Surgical Systems: the hardware Jumpstart pursuit

_status: a former R&D client (a MedTech team extension, mainly on the desktop application, ended early July 2026 after Horizon's financial cuts) whose AE, Denay Wilking, said yes to the AI Jumpstart for Hardware & Embedded R&D. The way in is a low-pressure educational session with Wiz Yoo, VP Software Engineering. On 2026-11-30 Alex drafted the short message for Denay's note to Wiz and built a deck tailored to Horizon, with a slide on how AI-assisted work fits FDA design controls; both wait on Alex sending them to Denay and her OK._
_updated: 2026-11-30_
_tracker: [California Jumpstart Outreach](https://claude.ai/artifact/5spjsfxGjGhj9ynmkh67qe), doc `horizon-surgical-systems`: the live status, next step, contacts and account summary · registry and sync ledger: [outreach-tracker](../../_meta/outreach-tracker.md)_

## Snapshot

- **The company.** Horizon Surgical Systems (Malibu and Santa Monica, CA; a UCLA spin-out of 2021; about 55–75 people) builds Polaris, an investigational robotic platform for cataract surgery: arms with interchangeable microsurgical tools on a cart, a surgeon's cockpit in the operating room with a 3D monitor and hand controls, OCT and digital-microscope imaging, and machine-learning anatomy recognition. First-in-human cases ran abroad in late 2025; Horizon is working with the FDA to start US trials, and the robot was redesigned between October 2025 and June 2026 (a second arm, a smaller footprint). Its device class and FDA path are not public, and it does not claim remote surgery: the AE's "surgeon thousands of miles away" matches a Horizon advisor's remark about a future stage. (research, 2026-11-30)
- **SoftServe's history.** SoftServe's engineers worked mainly on the desktop application; little is known of the device-side teams. AI tools were kept out of that work because Horizon did not know how to justify them to the FDA, and SoftServe R&D had told Horizon that agentic AI could not help hardware or firmware, a line the new offer has to walk back ([call](calls/jumpstart-pm/2026-11-30_093929_default_2026113009020461AC161B.md)).
- **The buyer's org.** Wiz Hyoenmu Yoo, VP Software Engineering, is the one contact everything at Horizon goes through first, a likely champion rather than the decision-maker (Denay, [call](calls/jumpstart-pm/2026-11-30_093929_default_2026113009020461AC161B.md)). Software V&V reports to him (a 2026 job ad, which also asks to turn manual test cases into automated testing); the desktop app, the application and cloud back end and build and CI likely do too (inferred). Robot embedded and robotics software sit in a separate "Robotics and Image-Guidance" department whose reporting line is not public; hardware (Hai Bui), imaging (Hafeez Dhalla) and AI (a director) sit elsewhere. Horizon's LinkedIn page shows about 10 people in software, 4 in testing and V&V, 11 in AI and data and 12 in hardware. Wiz is a 2nd-degree LinkedIn connection of Alex's through a mutual contact named Bohdan, and one Horizon software engineer is listed as Alex's ex-coworker. (research, 2026-11-30; OneDrive `deck-build/customer-decks/drafts/2026-11-30 horizon/research/`)
- **The FDA answer** (the buyer's first question, per Olena). No FDA rule allows or forbids AI coding tools: design controls (the QMSR, in force since 2026-02-02; IEC 62304; FDA's premarket software guidance) are tool-neutral and judge the process and its evidence. Named people review and sign every change; the tools are named in the software plan, versioned and validated for their intended use in proportion to risk. FDA's only direct word so far is an April 2026 warning letter to a drug maker that accepts AI "as an aid in document creation" with its output reviewed. Start with the least exposed work (docs of existing code, log reading, trace checks, test drafts an engineer signs), and send no patient data to cloud tools. (`research/fda-ai-answer.md`, 2026-11-30)

## Active threads

- **The first session with Wiz** ([call](calls/jumpstart-pm/2026-11-30_093929_default_2026113009020461AC161B.md)): 30–45 minutes, educational and discovery, not a pitch: which typical pains apply, why chat-only AI is not enough, their firmware and hardware process mapped to workflows, then the program and what it leaves behind. Alex's short message for Denay's note to Wiz is drafted in two versions, with and without an FDA line; its first sentence ("over the last few months, AI agents have started to work for firmware and device teams too") carries the walk-back. Next: Alex sends it to Denay, who requests the meeting. (chat, 2026-11-30; draft in `drafts/2026-11-30 horizon/owner-notes.md`)
- **The tailored deck** (chat, 2026-11-30): the customer version of the hardware Jumpstart deck, built from the OneDrive kit (`customers/horizon.json`; 30 slides; `Customer decks/AI Jumpstart for Hardware & Embedded R&D - Horizon.pptx` and `.pdf`). Three potential focus areas, in order: manual tests slow releases (V&V and app engineers: the tests each change needs, protocols scripted and traced to requirements, before formal V&V), apps break on real robots (the surgeon's app tested against the robot, all in Wiz's teams) and code few understand (a live map of the robot software, which pilots in the robotics department). Agents write no code in the pilots, and tests come from requirements. A new slide, "Inside your design controls", sits right after "Why AI chat isn't enough" (agents draft, an approval gate per step, named people sign; tools in the software plan, no patient data, lowest-risk work first): the kit's new optional `regulated` slide type, which any buyer under design controls can switch on. The hero is the current two-arm robot; logo and images come from Horizon's own site, with Alex's OK. A simulated skeptical VP of Software (fresh context) would take the workshop and bring his quality head; his fixes and a designer's are applied, and his open questions (tool validation for a non-deterministic model, who runs formal verification, what goes into the design history file, which safety class first, a precedent through an FDA submission or audit, what changed since R&D's "no") are the meeting's prep list (OneDrive `drafts/2026-11-30 horizon/reviews/`). It needs Denay's OK before it goes out.
- **Context from the former team:** Olena checks the tech stack with former team members, and whether Alex can talk to the former developers; she warned not to expect mature answers ([call](calls/jumpstart-pm/2026-11-30_093929_default_2026113009020461AC161B.md)).
- **Denay's other hardware accounts:** Matternet (drone delivery, lost; testing took too long and offshore work was hard; contact Alex Norman), Terra Firma (drones, stalled for reasons outside this offer), and Brain Corp, the existing customer with software projects (contact Jordi Solanas, its VP Platform Engineering), whose client partner Denay will introduce; the drone accounts were researched on 11-30 → [jumpstart-science](jumpstart-science.md#active-threads) (tracker, 2026-11-30) ([call](calls/jumpstart-pm/2026-11-30_093929_default_2026113009020461AC161B.md)).

## People

- Denay Wilking — SoftServe AE for Horizon, Matternet and Terra Firma, and formerly Brain Corp; said yes on 2026-11-22.
- Olena Silina — delivery director, led the former Horizon team; Natalia Bondarenko — delivery (on the 11-30 invite, silent); Stepan Vasylchenko — CSM.
- At Horizon: Wiz Hyoenmu Yoo (VP Software Engineering), Jacob Rosen (co-founder and CTO), Hai Bui (VP Hardware Engineering), Hafeez Dhalla (VP Imaging), Pooria Kashani (Chief Product Officer).

## Decisions

- 2026-11-30 — Horizon's deck gets an "Inside your design controls" slide after "Why AI chat isn't enough", as a reusable kit slide type (Alex, chat, 2026-11-30).
- 2026-11-30 — Horizon's logo and four images from horizonsurgicalsystems.com are used in its deck (Alex, chat, 2026-11-30).
- 2026-11-30 — The first conversation is educational and discovery, not a sales pitch ([call](calls/jumpstart-pm/2026-11-30_093929_default_2026113009020461AC161B.md)).

## Open loops

Mine:
- Send Denay the message for Wiz (drafted 2026-11-30) and the deck for her OK on the focus areas.
- Turn the FDA research and the simulated VP's open questions into talking points for the session with Wiz.
- Take the Brain Corp intro through Denay (Matternet and Terra Firma: → jumpstart-science).

Theirs:
- Denay — the meeting request to Wiz; her OK on the deck before it goes out.
- Olena — the tech stack from former team members; a call with the former developers, if appropriate.

## Activity

- 2026-11-30 — Message, deck and research (chat, 2026-11-30) — the message for Denay's note to Wiz drafted; a tailored deck with an FDA design-controls slide built; Wiz's org and the FDA answer researched; account page created.
- 2026-11-30 — [Call with Denay and Olena](calls/jumpstart-pm/2026-11-30_093929_default_2026113009020461AC161B.md) — FDA compliance is the main risk; an educational session with Wiz comes first, requested by Denay from Alex's short message.
- 2026-11-22 — The AE said yes (Alex, 2026-11-22).
