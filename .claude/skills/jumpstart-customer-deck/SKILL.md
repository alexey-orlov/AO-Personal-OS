---
name: jumpstart-customer-deck
description: Build the customer-facing AI Jumpstart for Hardware & Embedded R&D deck tailored to one account (a cover co-branded with the customer's logo; two bold opening statements; "what we hear" situations, challenges and why AI chat isn't enough; "what it may mean for <customer>" with their product photos and two possible starting points; one challenge → solution → outcome slide per starting point, tagged as a hypothesis; a one-page overview of the four workflows and one colour-coded slide per workflow with the starting points washed; AI Jumpstart at a glance, how we build and run it, the weekly program template, program focus and two program focus examples; success stories tagged with the challenge they answer), or the general untailored version, from the live offering deck with the OneDrive build kit. Use on /jumpstart-customer-deck <company>, "make the hardware Jumpstart deck for <company>", "tailor the offering deck to <company>", "same deck as ALSO for <company>", "rebuild the general customer deck", "update the ALSO deck".
disable-model-invocation: false
user-invocable: true
---

# Jumpstart customer deck (hardware & embedded)

The procedure, the rules and the field reference live in the build kit, one home each. Read them before writing anything:

- Kit: OneDrive `Projects/Jumpstart for scientists/Current offerings/deck-build/customer-decks/`
  - `TAILORING.md`: the spine (the six challenges), the deck flow, where the facts come from, the rules, the steps. Follow it step by step.
  - `README.md`: how the builder works and how to run it.
  - `PROVENANCE.md`: sources; add the new customer's section to it.
  - `customers/also.json`: the worked example to copy.
  - `reviews/`: the designer's and the skeptical VP's briefs and the VP's persona-card template (TAILORING step 10); `scripts/`: the logo and photo helpers.
- Inputs: the offering deck and the "What we hear" draft in `Current offerings/AI Jumpstart for Hardware & Embedded R&D/`.
- Account facts: the account's research folder `Current offerings/one-pager-build/research/<slug>/` first: its `deck-inputs.md`, written by the `jumpstart-account` skill (its stage 10 hands over to this one), holds the products with image links, the team map by workflow, their nouns and the likely challenges, so research only what it lists as undone (an account without one: run that skill's `references/briefs-deck-inputs.md` first). Then the outreach tracker (`accounts/<slug>`, `tracking/<slug>`; https://claude.ai/artifact/5spjsfxGjGhj9ynmkh67qe, read with `ArtifactData`), the account's wiki page `context/areas/softserve/<slug>.md`, and the customer's own website for product names and photos.
- Output: `Current offerings/AI Jumpstart for Hardware & Embedded R&D/Customer decks/AI Jumpstart for Hardware & Embedded R&D - <Customer>.pptx`; the universal deck and the backup deck in `Customer decks/General/`.

Before building, read `.claude/references/slide-design.md` (rules 27, 33, 41, 43–62) and `.claude/references/client-documents.md`.

Hard limits, whatever the account notes say:
- Only public facts on slides; facts from the customer's internal documents or SoftServe's CRM may steer the picks and washes, never appear on a slide or in speaker notes. One exception: the customer's own systems and stack, named where a slide says what agents read or use, cleared by the account owner (`TAILORING.md`, Rules; Alex, 2026-12-03).
- No project code names, incidents, safety or security findings, deal values or prices; no people's names, and no guessed owner on any label ("Challenge", never "The CTO's challenge").
- Every reference after "What we hear" uses the six challenges' pictograms and names verbatim, never numbers, and in the challenges' one colour (orange), the customer's starting points included; no second taxonomy; one name per thing across the deck (a fresh reader's terminology pass before delivery; every second name found goes into `base.json` "glossary").
- One icon per concept: a session type, deliverable or program element that carries an icon takes it from `base.json` "concepts" on every slide that names it; add a concept there, never a one-off icon in a slide's data.
- Titles name the slide's topic in one line, readable by someone who opens the deck at that slide (the build flags HEAD); what it says goes in the line under it (`slide-design.md` rule 45).
- The build's checks are part of done: no FIT, ORPH, HEAD, WORDS, MISS, OVERVIEW, SYN or ICON line, no new slide over its word budget.
- Evidence on the opening statements is readable at a glance: a stark contrast from one survey's latest edition, captions in the source's plain words, checked at the source page; when a number reads hard, fix its caption before replacing it. The overview shows the same work in every row that has it (the build checks it), and its one-liners all say what agents do.
- Alex's saved copy of a delivered deck: diff it first; port additions and rewordings into the JSON; a removal of something he asked for (a starting-point slide) is a question for him, asked in the same turn, never adopted silently (`client-documents.md`, living documents).
- Every engineering team the buyer leads finds itself in the deck: team markers on the challenges (by the pain's mechanism in each team's work), starting points, examples and cases; no shared slide assumes boards (`slide-design.md` rule 62).
- Our read of the customer shows the reasoning, never the intelligence trail: the read slide shows the customer's likely priorities as rows (challenge, one plain sentence of our read, team tags), which are the starting points, named the customer's "potential focus areas" on every slide (Alex, 2026-11-26), the other challenges listed, and their flagship product as a hero (look and feel only); no hiring signals. Each workflow slide's line under the title says what agents do best there and where we'd start for the customer and why (`workflow.<key>.focus`).
- Customer decks go out with no hidden slides and no speaker notes, the notes pages themselves removed (`base.json` "hidden_slides": false, `speaker_notes: false`; the notes texts stay in the kit as its record). Backups live only in `Customer decks/General/AI Jumpstart for Hardware & Embedded R&D - Backup slides.pptx`, next to the universal deck, both written by the general build (Alex, 2026-11-27). Never replace a deck Alex has open in PowerPoint: stage it, ask him to save and close, diff his save, then swap.
- Product photos and the logo: ask before downloading (one ask per run, every account's files listed with page and size), only from the customer's own site; each photo shows what its slide talks about, never just any product of the customer's, and the designer's review lists every photo against its slide (`TAILORING.md`, step 10); crop photos with `prep_photos.py`, make the logo a white and a black transparent PNG; keep them in the kit next to the customer file; never use a competitor's branded product as a stand-in.
- Before delivery, two fresh-context reviews of the rendered PDF (Opus, deck only): a presentation designer and a skeptical VP of Engineering at the customer; apply what they find (Alex, 2026-11-25).
- Build in the scratchpad, never over a delivered deck Alex may have edited (read and diff it first; keep his file in `Customer decks/_previous/` before replacing it); the kit itself is edited only in OneDrive.
- After delivery, fold the result into the account's wiki page through `context-update`, and follow `.claude/references/jumpstart-outreach-tracker.md` if the tracker's next step changes.
