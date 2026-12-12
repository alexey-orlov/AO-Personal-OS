# Client-facing document conventions

Rules for any client-facing offer, proposal, or delivered document, plus the
living-documents rule for updating anything already delivered. Pointed from root
`CLAUDE.md` — read BEFORE drafting a client document or touching an existing deliverable.

## Offers / proposals (2026-07-07)

- Write in third person ("the instructor" — never I/we/my). This holds for Alex's own offers
  and proposals, and for SoftServe material read by SoftServe people (seller mini-sites such as
  the Physical AI site, internal one-pagers, account pages). SoftServe copy a customer reads
  says "we" (SoftServe) and "you" (the customer), Ascend OS's voice (Alex, 2026-12-11;
  `softserve-ascend-os.md`).
- Keep Alex's internal strategic framings out of the document (e.g. "part-advisory" is
  an internal read, not client language).
- Don't echo the client's brief back verbatim — restate it in own words and add Alex's
  educated read of their underlying challenge (moderate inference, no invented
  specifics).
- De-AI the typography and vocabulary: no em-dashes (use ":" or "-" instead), no
  "↔"-style glyphs (write "<>"), no cutesy workshop names ("clinic"), say "customers"
  not "users" in B2B docs.
- Never include internal reference pricing/benchmarks (e.g. what another client paid) in
  a client document.
- **Summary altitude is read as the whole offering**: any figure in an at-a-glance
  strip, totals row, or headline stat is taken to describe the entire program, so never
  put a part's number there — a pilot subgroup's "5-10 people" reads as the program's
  total reach, and counting "demos" in format totals reads as many when one module holds
  one. Keep part-level numbers in the section that contextualizes them.
- In tables and diagrams, a row/label's annotation line is one short complete sentence
  that reads unambiguously on its own, not a keyword-fragment list; prefer
  industry-standard role/term names ("champions", "early adopters") over invented blends
  ("power adopters") (2026-07-14).
- Client-facing identity (2026-07-19): "Alex Orlov" + ao@alexorlov.co in headers,
  signatures, and footers of client documents (not "Oleksii"; no phone by default).

## Generated deliverables are living documents (2026-07-19)

Alex edits them directly in Word after delivery (restyling — e.g. the SoftServe amber
template, renaming, content changes). Before matching, updating, or basing new work on
ANY existing deliverable, READ the current file from disk — never work from the
generating script or the conversation's memory of it, and never regenerate over a
hand-edited file (the script is stale the moment he edits; port his edits first or build
inside the edited file's shell). Diff geometry as well as text: a moved shape is an edit
too. Never replace a file he has open in PowerPoint, Word or Excel (ask the running app
for its open documents first): his next save overwrites the new file with his open copy
(2026-11-27: his ALSO deck, open since the morning, replaced a delivered rebuild at 12:34
with its hidden slides back). Stage the new file, ask him to save and close, diff his
save, then swap.

A change found only by diffing his file is evidence, not an instruction. Port the edits
that add or reword; but when one removes something he explicitly asked for earlier (a
deleted slide, a dropped section), keep the content (hidden or set aside, not destroyed)
and ask him in the same turn, as the turn's question, whether the removal was meant
(2026-11-25: his saved ALSO deck lacked one of the two starting-point slides he had asked
for; I hid it and mentioned it in passing, and he asked why it was gone).

## Marketing copy: persona first, scaffolding last (2026-09-16)

From Alex's review of the Oracle mini-site home page: the copy "overemphasized the
counts and the scaffolding, not the essence" and used internal vocabulary
("workflow patterns", "packaged") as if it were customer language.

- **A problem statement is tangible** (2026-09-22, Alex on a pack's problem line *"Commercial
  teams work out what a development means for their accounts by hand…"*: "kind of waterish").
  It names a role and a situation that person would describe in their own words, with the
  nouns on their desk — *"Account managers can't keep up with all the market signals, internal
  insights and updates happening in their accounts"* — never categories standing in for them
  ("a development", "second order", "the offer"). Test: could that person say the sentence
  about their own week, without it blaming their team? Name where the knowledge sits and why it
  doesn't reach the decision (*"lessons from past jobs sit in closeout reports that rarely reach the
  next bid"*), never that they work by guesswork (*"bids are priced on experience"* would insult a
  mature estimating team; cold read of the Granite one-pager, 2026-12-11). The solution line passes the same test from the other side — what
  they do afterwards, not the machinery. And readable with zero context (2026-09-22, Alex on a
  candidate table whose problem cells read *"the call turns on two millimetres nobody
  measured"*: "hard to comprehend out of context"): a reader outside the company with no
  briefing — for a pack, the Oracle or SoftServe seller who will pitch it and has never worked in
  the industry — can restate it: name the business in the sentence, use literal words, introduce
  everything you refer to, no cleverness or ellipsis; if the pain is obvious only to insiders, one
  clause first says it exists and why it hurts (Alex, 2026-09-22: "the Oracle rep should know the
  issue first — many won't have that in their mental model"). The check is a mechanism, not a
  self-read: before any client page or deck goes out, a fresh-context reviewer that holds only the
  rendered file (the PDF, never the copy file or the brief) lists every word, label, mark, number
  and logo it cannot place; each is fixed in place within the page's budget, and the ones left
  are written down with their reason (Alex, 2026-11-27, on the hardware customer one-pager,
  delivered after three design rounds and no cold read: "Remember the no-prior-context rule,
  check for it"; the first cold read found 25 gaps, among them an undefined "agentic", an
  unlabelled icon key and grey logos read as redaction marks).
- **A problem and its solution go one "so what" further, to the money** (2026-10-01, Alex on
  the Plan vs actual pair, whose problem ended on "schedules, costs and contracts don't link" and
  whose solution ended on "confirmed causes become the next bid's lessons": "it's 1 'so what'
  away from real business value. Make sure problem makes the business problem clear, and
  solution maps to the change in that business problem and ROI"). Ask *so what?* of the pain
  until the answer is something the buyer's business measures (margin, revenue, cost, cash,
  penalties, risk, capacity) and end the problem there, with the pain kept as its cause. The
  solution then says how that same measure changes and what the business gets back for the
  effort; a line that ends on an activity is still one *so what* short. Name the measure and its
  direction when no figure is cleared. It holds for any problem/solution pair: a pack brief, a
  deck, a one-pager, a listing's plates and industry cases. Homes in the work repos: the
  packaging plugin's `story` card (check 6) and the mini-site's START-HERE §4.
- **Metrics are business metrics, never proof criteria** (2026-09-23, Alex on a sales one-pager
  whose tiles read *"Reviewer agreement ↑ · Confidence calibrated · Coverage ↑"*): a metric on a
  sales artifact is something the buyer's business already tracks or would put in a quarterly
  review, in money, time, volume, risk or quality terms, moved directly by using the solution —
  "time from damage report to booked job", "cost per claim", "planning cycle time". Technical
  acceptance criteria (agreement, precision, coverage, latency), vanity counts (signals processed,
  users onboarded) and vague gains ("better decisions", "visibility") never stand as the metric;
  when the engagement only defined technical criteria, derive the business metrics they serve,
  mark them as modelled or "results to follow", and put them to Alex as a proposal. Each metric is
  specific yet clear to a reader outside the industry, with the industry term in brackets if needed,
  and has a buyer-side owner who would sign off on it. "Outcome, not output" means the efficiency
  (or, less often, quality) of the work itself at the level the function already measures: cycle
  time, turnaround, resources per result, time to productivity ("days from a lab run to a checked
  result", "experiments needed to reach the target"). It never means a rare or lagging downstream
  count the client neither logs nor could attribute within the engagement ("rework forced by a
  late find", "failures traced to an unchecked change"); one metric per unit, the one typical for
  that function (2026-10-20, Alex red-teaming the Science Jumpstart's per-bucket metrics). Time
  only the stretch the solution changes, never a span that includes work it leaves alone (a
  physical test, a certification wait), and say that boundary in the value proposition too; when
  the solution makes each unit cheaper, time the decision instead of counting units, because
  teams then run more, not fewer (2026-10-20, Alex: "accelerating the lab process, but not
  physical test process"). A delivered-case block speaks about the
  customer's problem and what changed for them, never the engagement's mechanics (weeks, phases,
  source counts, contract status), and never a note to its reviewer (2026-09-29, Alex on the
  mini-site's case cards: "no justifications for reviewer and unnecessary disclaimers"): no
  measurement protocol, sign-off terms or legal hedge (*"illustrative, not contractual"*). The status
  word (Proven / Forecast / Estimated) is the disclaimer; a caveat that must stay is said as a fact in
  the figure's own line (*"simulated on the customer's own history"*), and a case with no result yet
  states the customer's problem in the present tense rather than claiming a change.
- **A program or offering one-pager leads with its named principles** (2026-10-20, Alex on the
  Science Jumpstart delivery page: "highlighted boldly and named clearly … the later content should
  speak to those principles"): open with a numbered band of the program's few principles, a bold
  name and one line each, in place of a prose bottom line; then name the later sections and grid
  rows after the principle they put to work, so the page reads principles first, mechanics second.
  Adding the band must not lengthen the page: cut elsewhere and count the words.
- **A program's metrics are examples until the presales workshop, and each one is either provable
  inside the program's weeks or reported after it** (2026-10-23, Alex: "metrics are too precise …
  add a footnote that these are examples, decided upon a presales workshop"; Arek: some cycles, like
  a result leading to the next run decision, take longer than six weeks). Before promising an
  outcome metric, check that enough of its cycles complete inside the engagement window; a
  result-to-decision cycle, a sign-off chain or onboarding a new hire usually does not. What does
  not fit is proved in the program with a tracer task (a recurring task timed at a week-1 baseline,
  retested in the final week, with a quality check on its output) and reported after the program
  from the client's own records (months 3 and 6). Adoption is one program-level measure (weekly
  users), never one per use case. Label the set as examples the client agrees at the presales
  workshop.
- **A metric is shown, not explained, and its chart matches its number at a glance** (2026-09-29,
  Alex on the mini-site's Outcomes & ROI rail: "too wordy, and too boring … no footnotes and
  explanations of how you built metrics"; then on its charts: "hard to understand from graphics
  … it should not puzzle the reader", "matching between number and the visual is absolutely
  unclear"): each metric is a title, its owner, one line, the headline figure and the plainest
  comparison a dashboard has: rows named Today and After, each a bar from one zero line with its
  value printed at its end, **the value the headline names printed on its bar, in bold**. Never a
  paragraph, and never a chart the reader must decode (a tick on a track, a floating band on an
  unlabeled axis, dots matched to a legend by colour). A share of a whole is a meter, a count in
  ten is ten dots, a single number with nothing to compare stays a number. It is honest through its own frame: a measured result, a "from X"
  baseline, or a potential range, plus the one-word kind chip, never a footnote, a method note, an
  apology or a pointer to another page. A range rests on a source you could name (the pack's own
  figure, or a public benchmark whose page was read), recorded in the provenance, not printed. The
  headline figure is the baseline or the range, never a bare target word (*"Hours"*, *"Minutes"*)
  that reads as a promise, and every chart mark carries the printed label it stands for.
- **An unnamed customer stays unidentifiable in combination, not only by name** (2026-09-29, Alex
  on the Repair-or-replace pack, whose value tile read *"about £460"*, a UK industry average,
  beside vehicle glass and "several markets", a mix that points toward the UK-based market leader):
  removing the name and logo is not enough when the industry, the scope and a figure together narrow
  the field to one company. Before shipping an anonymised case, check the combination: a currency,
  country, date or volume that matches the customer's home market, next to its industry and reach, is
  a pointer. State per-unit values from a neutral or the audience's market (US figures for this
  practice), never the source customer's home market, and drop rather than convert the source
  model's own figures.
- **A result shown as proof is our own case, named, or our estimate, unnamed; never another
  company's case** (2026-12-02, Alex on the use-case video, whose result read "Reported by Nissan"
  and whose demo app showed a Claude model chip: "we can't mention Nissan, it's not our case … say
  it's an estimated improvement"; "don't name Claude, a client may have something else"). A figure
  taken from another company's public story keeps its number but becomes our estimate, with the
  Estimate kind chip and no company named on screen or in a voice-over; its basis goes in the
  provenance. The AI model or agent tool behind a demo goes unnamed as well, in copy, voice and the
  UI chrome (model chips, logos, product names), since the client may run another. A platform the
  offering is built on and sells, like Oracle or NVIDIA in the packs, stays named on its tech chips.
- **Proof and partner status claim nothing a partner or a customer would have to confirm**
  (2026-12-11, Alex on the Oracle one-pagers: "Oracle's flagship partner for AI solutions" became
  "A leading Oracle partner for AI solutions"; the Riyadh Air and Bosch logos went, and the SBG and
  DHL results joined them, by industry). A partner line uses no tier word the partner grants
  (flagship, preferred, premier) unless the partner has said it in writing, and it is said once, in
  the page's text (there, the heading of the facts block), never as a badge under the logo with the
  same phrase repeated beside it (Alex, same day). A row of results is one form for every item (a
  pictogram, the kind of company, the topic, before → after, one line) with no customer name or
  logo, so cleared and uncleared results stand as peers. Its label says where the result was
  achieved ("National airline", "Global home appliance maker"), never the bare industry ("Airline",
  "Home appliances"), which reads as a target we see in that industry, not as work done at such a
  company (Alex, same day). A credentials block of
  top-tier client logos is a different thing (the rule below). Only an unmeasured figure is marked,
  by one word or sign (the one-pagers: "estimated"; the Physical AI site: "≈"), and nothing on the
  page says done or not done (proven, pilot, POC, under way, delivered for); the Oracle mini-site's
  kind chips stay on that site until Alex aligns it.
- **A "Why us" block is built from the claims it must prove, never from a format** (2026-12-04, Alex
  on the QNX customers proposal, whose Why SoftServe set 11,000 people, a 400 ms latency and a
  <24-hour fault replay as four equal hero figures over an orphan row of three logos: "unclear what
  the logos refer to … the BlackBerry reference is a secondary item … '<24 hours' on a par with
  '400 ms' and '11,000 people'"). It leads with the credential that matters most to this reader (for
  a BlackBerry business, SoftServe's own BlackBerry work), groups the evidence under the claim each
  piece proves (we build this kind of system; the program works), and keeps parallel items the same
  kind and form (client or industry, what we did, one result). Big type goes only to the one to three
  numbers this reader cares about; company scale stays a quiet line. A logo sits only beside the
  result it belongs to, labelled with what it was (a Jumpstart, for software teams); a row of client
  logos is only for truly top-tier clients, under a label that says what SoftServe did for them,
  never a few names set apart from their results, and top clients show as logos, never as a text
  list, with the partners' logos in their own labelled group (Alex, same day: "I only agree with
  customers if those are logos … don't forget partnerships logos"). Every logo needs public proof of
  the relationship; the Jumpstart deck kit's `deck-build/clearance.md` holds the cleared set.
  The same root as asking for a job, not a layout: a brief that prescribes "four columns of big
  numbers" gets unlike things set as equals.
- **An illustrative product moment explains itself without words** (2026-12-04, Alex on the same
  page's "agent session" card, which showed a compiler command and terse status lines: "you can see
  the agent does something, that's all; the rest is a set of letters"). Like the use-case videos: a
  person's request in plain words, the agent's steps as plain-language outcomes with a visible status,
  and the finish where a person approves, so the value reads in three seconds. Never a terminal
  transcript, code or flags the reader has to decode; a technical term stays only where the reader
  needs it, and the moment is labelled as an illustration.
- **A one-liner sells the business value, never the implementation** (2026-09-29, Alex on the
  Oracle mini-site, whose product and category one-liners described the machinery: *"from one
  governed gold layer"*, *"with NVIDIA cuOpt"*, *"a confidence score and a citation"*: "focus not
  on the aspects of the tech implementation, but on the very specific business value"). A product's
  or a category's one-line description, its hero eyebrow and a pack's one-liner lead with what the
  buyer's business gets (time, money, risk or capacity, in terms its owner already tracks) for a
  named role and object of work. The only "how" is what changes in that person's work, in plain
  words; platform, vendor, engine, model and data-architecture names belong on the tech chips and
  the technology section. Specific means a figure the evidence proves (a forecast is never stated as
  fact) or a concrete before → after in the person's week, never "insights" or "visibility". The root
  cause was the template: a spec that asks for "what it does" or "a how clause" invites the mechanism,
  so specify "what the buyer gets", and where a site has a checker, fail the implementation vocabulary
  there. The line also must not repeat, word for word, the bullets or eyebrow printed beside it.
- **Structure before copy — a page is an argument, not an inventory** (2026-09-16, from
  Alex's review of the Services page: "very poorly structured, too long, no grand
  narrative"). Before choosing components, settle audience → positioning (what this page
  offers that its sibling pages don't) → three or four messages, each answering a reader
  problem → one screen per message, with a length target set up front ("a couple of
  screens"). A block that carries no message is cut or moved to the page that owns the
  detail; a page that repeats a sibling page's steps under different names is a structure
  bug, not a copy one.
- **A pitch answers the obvious objection before it offers anything** (2026-11-25, Alex on the ALSO deck: after "what the
  business wants" and "what makes it hard", a slide on why the tool everyone already has, here a chat with AI, does not solve it
  yet). Give the real reasons a thoughtful buyer would raise, in their words, each answered by a part of the offer named exactly
  as the program slides name it; no strawmen. An objection to what we propose for this customer, such as whether their regulator
  allows it, comes right after that proposal (their starting points) and before the program: earlier, the reader does not yet know
  what is being asked about (Alex, 2026-12-01, moving Horizon's compliance block after "What it may mean for Horizon").
- **Label content by what it is, never by whose job we guess it is** (2026-11-25, Alex: "don't put titles like 'The Head of
  Firmware's challenge', it's just their company/team challenge"). A customer-facing panel is "Challenge", "Solution",
  "Outcome"; a guessed owner or buyer reads as us sizing up their org chart.
- **A read of the customer shows the reasoning, never the intelligence trail** (2026-11-26, Alex on the ALSO read slide:
  "remove hiring signals at all - not worth showing the customer explicitly that we base our assumptions based on their job
  postings"). Say what we see (their products, platform, launches: facts they would agree with) and what it likely means for
  them; where the read comes from (job ads, LinkedIn, people's profiles, their internal documents) goes in the notes and the
  provenance file, never on the page. Anything else said about them is a fact that holds by design or is public, or is marked
  as an inference ("likely"); never state as fact that something fails or hurts at the customer (a cold reader, as their VP,
  pushed back on "apps break on real vehicles" and "new boards take weeks to bring up" as unsourced claims about them).
- **Headings are display lines, not sentences** (2026-09-16, Alex on the Services H1 *"From
  Oracle's platforms to agents in production."*: "too long of a heading"). Uppercase display
  type multiplies length, so budget from the rendered size before writing: an H1 is two to
  four words (≤ ~24 characters a line, two lines at most), an H2 five words or fewer (≤ ~30
  characters), and the argument moves into the lead. **New SoftServe work sets Azurio
  display headlines in Title Case and short Replica headlines in ALL CAPS** (Ascend OS, Alex
  2026-12-11; the two mini-sites were built in sentence case and keep it). Budget from the
  rendered size: measured on the Oracle mini-site's hero, an Azurio H1 holds ~15 characters
  a line at 96px in a 700px column, a product name ~22 at 64px and an H2 ~30; an ALL CAPS
  Replica headline holds fewer, so measure it rather than reuse these numbers.
  Record: `~/Documents/GitHub/Oracle-Solutions-Site/docs/SS26-THEME.md` §6. Check the phone break too: no line
  left holding a lone short word.
- **Every lead is the promise, not the procedure, and no line answers a reviewer** (2026-09-24,
  Alex on the Oracle mini-site replacing a hero lead that walked through *"a fixed-scope Jumpstart
  … taken to production in your tenancy"* with *"leading enterprise AI practice, accelerated
  delivery methodology combined with the power of Oracle data & cloud … accelerate their
  time-to-value with AI"*; 2026-09-29, on the catalog page's lead *"Every product runs in your own
  Oracle tenancy and starts with a Jumpstart on your data — at a fixed price where one is
  published, otherwise scoped per engagement. Filter by the Oracle platform…"*: "looks like a
  justification to reviewer, not a marketing copy"). A hero's or a page's lead says, in one or two
  sentences, what the company brings and what the reader gets. Conditions (a price's terms, the
  hosting, how a stage starts), the method and how to use the page belong to the section or control
  that owns them, or nowhere. The failure mode is patching: each review note answered by swapping
  the flagged phrase for a more defensible restatement of the same disclosure, until the lead is a
  list of disclosures (that catalog lead went count → census → conditional in three passes). Fix a
  flagged phrase by rewriting its sentence from the reader's seat. Where a site has a checker, assert
  the promise (its key phrase, or a business-value noun) in each lead and forbid the procedure,
  pricing-condition and page-mechanics words there.
- **A section heading says what it offers and what the reader gets, in plain words** (2026-09-25,
  Alex, twice in one day, undoing a polish that had traded his literal drafts for clever facets:
  *"Kick off your AI adoption."* → *"…with accelerator apps"*, restoring the noun that names the
  offer, which had been cut because the eyebrow said *Products*; *"The method behind the speed."* →
  *"Service delivery that accelerates time to value"*, restoring the benefit, which had been cut to
  avoid repeating the hero's promise). Polishing an owner's heading keeps its meaning, its key verbs,
  the noun that names the offer and the benefit, even when that repeats the promise; it fixes only
  slips (a doubled word, the house hyphenation) and cuts only a heading that merely lists what the
  elements under it already name. An eyebrow is micro-type and does not carry the message. Where
  the repetition then breaks a count rule (a claim in more than two places, a word three times on a
  screen), keep the heading and flag the rule, with the lightest fix elsewhere. A heading names
  its subject in its own words: never a pronoun or pointer ("it", "this", "these") whose
  referent sits elsewhere, above all when the heading moves from a deck, where the slides before
  it gave the referent, to a page read cold (2026-12-04, Alex on the tailored one-pagers' *"What
  it may mean for Horizon"*: "it's unclear what 'it' is"). On a page tailored to one company, tailor
  the content and keep the headline, the section headings and any diagram of the client's systems
  general: the co-brand already says whom the page is for, a heading bent around the name reads
  badly (same day: *"Likely challenges at Horizon"* went back to the general page's *"Where
  engineering weeks go"*), and a headline or diagram built on our read of their systems makes the
  whole page wrong when the read is (2026-12-11, Alex on the Granite Oracle one-pager, whose
  headline, lead and diagram rested on JD Edwards while Granite may run Primavera: one broad
  headline led by value, and a diagram naming every common product so each reader finds theirs).
  A heading states the value, never a sequence (not *"Where AI on Oracle could start"*), and a
  heading over cases says they are examples of a wider set (*"Examples of How Your Work Could
  Change"*, after *"Where AI agents pay off"* read as the full list: "всего лишь яркие примеры, но
  может быть и другое"). Cases listed without a picture carry the same mark as the main ones (there,
  numbered tiles 01 to 09 under "More examples"), or they read as a footnote, not as cases. A closing
  band says what the reader gets and how to start small (the packages with their "from" durations)
  and ends on what we commit to ("prove ROI early, then accelerate delivery"), never on "first this,
  then that" or a caveat (Alex, same day).
- **On an executive page a case is one sentence, and every line is one the reader needs**
  (2026-12-11, Alex on the Oracle one-pagers: challenge plus solution on each card was "too much to
  read", and the platform line "Runs on" was "not that critical"). One sentence, at most two lines:
  what the agents do, in the buyer's nouns ("supplier invoices", not "the contract"), then what it
  does to the money, in the terms of the measure beside it. Promise only what agents do alone: they
  show, check and flag; people dispute, recover and act (a CFO cold read caught "invalid deductions
  are recovered" and "managers act within days"). A fact the buyer decides nothing on, such as the
  layer a case runs on, stays in the data. A card says each thing once: a title over an outcome that
  repeats it ("Find where margin goes" above "Margin by product and retailer") loses the title, and
  the one line left is short enough to want to read ("не нужно и то, и другое"); its field labels are
  words the reader knows ("Data sources", not "Reads"). The headline over such cards names the money
  outcomes the buyer is measured on, as wide as everything the offer could do for that reader
  ("More Revenue, Margin and Cash From the Oracle Data You Already Own" replaced "Keep more margin…",
  one case's measure), never an activity ("faster answers") and never a figure the page can't prove
  (Alex, same evening).
- **Peers differ at a glance, not only by their titles, and a film card reads as a video**
  (2026-12-11, Alex on the same pages: three film previews cut from one series template "look pretty
  much the same"; then, with a brand fill per film, still "непонятно, что это видео … как рисованный
  какой-то текст", with small details that vanish in a PDF). When peer pictures come from one
  template (posters, thumbnails, screens), give each item a picture of its own, the same on every
  page it appears on, and check that no two peers on one page share it. A film's card on a printed
  page is a photograph of the film's world with a play mark and its length, never a drawn screen
  whose text nobody can read at that size. Test: cover the titles; can the reader still tell the
  items apart, and tell that they are videos?
- **A film or page that carries one case for many accounts frames it as one example and closes on
  the breadth** (2026-12-11, Alex on the Oracle use-case films: the plant-margin film went into its case
  "right away", which "shortens the scope and the impact"). Its first seconds name the general
  problem in the buyer's words (the data is everywhere, putting it together takes weeks, so losses
  show up too late), then the case comes in as "one example", and the close shows what else the same
  kind of work covers, as the offering's own site draws it. A change to the set's positioning or proof
  reaches every piece of the set in the same pass: the one-pagers dropped "flagship" and the customer
  logos that morning, and the films kept both until Alex watched one.
- **A picture carries its item's own idea, one picture per idea** (2026-09-25, Alex on the Oracle
  mini-site's category tiles, which set a product screenshot as a window on a chrome photograph:
  *"I don't like current mix of screenshots with backgrounds; purely SoftServe's abstract
  backgrounds will lack category relevance (each of the categories should have the image
  relevant to it)"*). At tile or card size a UI screenshot cannot be read, and a decorative
  background says nothing about the job, so the composite is two pictures and no idea. Draw each
  item's own job simply, as its typical flow, in the brand's own illustration language (on the
  site: softserveinc.com's Offers-tile line, one thin line gathering into a spark), and keep the
  set one family: one weight, one motif, one crop. Test: would a reader who covers the title name
  the job from the picture? Where a site has a checker, hold every picture to the family's rules.
- **A label earns its words** (2026-09-23, Alex on the Oracle mini-site: cut the *By industry*
  heading from the Use cases tab, and *"with filters"* from *See all products, with
  filters*). A heading over controls that already name what they hold is a third label for
  one thing: a tab bar saying *Use cases* over a row of industry tabs needs nothing between
  them. A link names where it goes, never the mechanics of the page it opens (*with
  filters*, *searchable*, *interactive*). Before shipping a heading or a link, ask what the
  reader learns from it that the elements around it don't already say. If nothing, cut it,
  and where a site has a checker, assert it there. The same test holds for every line of copy
  or narration: a list of categories the picture already shows, or a remark that the work is
  complex, tells the reader nothing; open on the problem they recognise, in the words our deck
  already uses for it (Alex, 2026-12-02, on a use-case video that opened by naming product
  categories "like in a textbook").
- Name the readers before drafting (for the Oracle site: an Oracle rep opening the page
  live on a call, and an enterprise buyer on Oracle), and write every headline and lead
  from their seat: the job it does and the outcome, in their words. A count, a taxonomy
  name or a packaging term ("seven products", "three workflow patterns", "packaged",
  "scoped") is a headline only when the number itself is the reader's information (a
  price split, a duration); otherwise it goes into body text or nowhere.
- Internal vocabulary stays internal: taxonomy labels, operating-model words ("pods",
  "packaged offering", "accelerator pack"), delivery jargon. The test for every
  sentence: would the rep say it out loud on the call? Concrete jobs ("read your
  contracts, plan your field workforce") beat category labels every time.
- Before delivering, count word frequency per screen or section and across the piece:
  no content word three times on one screen except proper nouns, one word for one
  thing across the piece (not "products" here and "solutions" there), and no claim
  repeated in more than two places. Peers set side by side (cards, tiles, figures in
  one grid) also never open on the same words or share a sentence pattern: *"Hours,
  not quarters"* beside *"Hours, not weeks"* reads as a template even though no word
  appears three times (Alex, 2026-09-23). Give each peer its own claim shape — a
  turnaround, a coverage, a number — and, where a site has a checker, assert it there.
- **A message read outside the product stands alone** (2026-09-23, Alex on the sales-kit
  email's opener *"Thanks for requesting it."*: "make sure that email text reads well
  outside this session and website context"). An email, a notification or a forwarded link
  is read cold, in an inbox, possibly days later, by someone who may not remember the form
  or never saw the site. Its first sentence says who is writing and what the message is.
  Nothing points back at context the reader must supply ("it", "your request", "the site",
  "the team") before the text has named it in full. An internal notice explains the form and
  the site to a colleague who has never opened either. Review a message the way it arrives:
  render it, and read From, Subject, preview line and body top to bottom. Hand that rendering,
  not the copy fields, to a fresh-context reviewer. Copy written field by field against a
  schema passes every field check and still fails this read.
- **On a partner-facing page, our own team is named with its owner** (2026-09-29, Alex on the
  Oracle mini-site's form confirmation *"Someone from the Oracle practice will reply"*: name it
  *"SoftServe's Oracle dedicated practice"* to disambiguate). Where the page, the product or the
  reader carries a partner's brand (a site named after Oracle, an Oracle seller reading it),
  *the Oracle practice* or *the Oracle team* reads as the partner's own people, and *the
  practice* alone names nobody. Every line that says who acts (replies, delivers, builds) names
  the owner first, in the owner's chosen form. Sweep the whole copy for the short forms, not
  only the flagged line, and make the checker fail them where the build has one.
- **A form does its job or says it can't; it never hands the visitor a mechanism**
  (2026-09-24, Alex on the mini-site's fallback that opened his mail app: "WTF is client? it
  just had to send message in the background, and communicate it as 10000 websites do").
  A form on anything we ship posts in the background and confirms the outcome in the words
  sites use (*Thanks, your request is in*, *Check your inbox*). It never opens a mail app or
  asks the visitor to finish the job by hand, never shows a success mark for something that
  did not happen, and never promises a result (*we'll email you*) on a copy that cannot deliver
  it. Where a copy cannot send (a preview host that blocks requests), it says so under the form
  before anyone types, and names the address to write to. Make it work where the user will
  try it: their own browser, the link they were given. A setup that works only in the agent's
  own tab is not working, whatever caveat came with it. Enforce it in the build's checker.
- **Every link a client sees opens for a stranger** (2026-12-04, Horizon's one-pager: the three
  video links Alex copied from Teams opened only for SoftServe accounts and sent a customer to
  SoftServe's Microsoft sign-in). OneDrive links shared from Teams open for SoftServe accounts
  only, since Teams can't share with anyone (Alex, 2026-12-04), so a customer needs a public
  destination such as YouTube; links copied from Teams also carry `xsdata`, `sdata` and `ovuser`,
  which hold the sender's address, so strip them. Check each link signed out (no cookies, every
  redirect followed) before delivery, and make the build fail on a login page. A link whose
  destination may move (a film headed from OneDrive to YouTube) goes through a short link whose
  destination can be edited (Alex's Short.io; free Bitly can't edit and shows an ad page first).
- The checks above are the Fable part; the counting, the persona read-through and the
  before/after record can be delegated to an Opus critic, as long as the rewrite itself
  stays with the session that owns the messaging.
