# jumpstart-account: decisions and the incidents behind them

Rationale lives here; the runtime cards hold only the rules. Never load this file at runtime.

## Where the skill comes from
- **The first 13 rows** (Nov 12-14, 2026), built in the session "Account research for AI Jumpstart in Physical AI". Alex's brief listed the columns: what the company does, R&D units and what they build per offer, buyer and champion roles, named people (empty when unsure), buying signals with links, definitions of bio and hardware work, team sizes by three methods.
- **The bulk two-pager session** "AI jumpstart sales one-pagers" (Nov 13-14). Its rules:
  - page 2 is drafted, fact-checked and edited by one agent per account, matched to the approved Genentech table;
  - Oracle bullets name platforms only;
  - links print as captions;
  - page 2 fills its sheet;
  - accounts the offer doesn't fit are skipped (Benchling).
- **Alex's later challenges**, each now a check:
  - a CEO quote is no trigger (Generac, Nov 13);
  - ALSO's signals came from the wrong team;
  - likely problems must end on money (ALSO, Horizon);
  - "former client" rested on one CRM flag (Brain Corp);
  - Horizon is not bio;
  - the fit blocks needed verifying (Horizon, Maximo);
  - entry price ~$75K for small teams;
  - the new rows needed the same checks (NextEra, BlackBerry, Nov 18).

## Incidents that shaped specific rules
- **Second pass on Oracle Yes:** NextEra's "we delivered Unifier" rested on one bare credential line. It was narrowed to "on our Oracle credentials list (scope to confirm)".
- **Stale hook:** NextEra's Teams-note hook was a Feb 2025 job ad. It was replaced by the Duane Arnold control-room upgrade.
- **"Hiring" vs "sought":** BlackBerry's two-pager said "hiring" when every dated ad had closed.
- **TI in the 2026 list:** BlackBerry's note listed TI among 2026 chips, but TI's newest QNX BSPs are from 2025.
- **Titles:** Justin Moon is SVP on LinkedIn and VP in QNX's releases, hence the neutral title on the page.
- **Misattributed remark:** the tracker credited a colleague's sim-to-real remark to the AM.
- **Account history beats a deck:** the 6 Nov hardware deck counted two of BlackBerry's three QNX opportunities and read them as legacy-code work. The account team's history (19 Nov) corrected it.
- **Scratchpad cleanup:** macOS emptied the scratchpad mid-project twice. It took the kit's `build.py` (Nov 17) and the research JSON (Nov 22), hence the durable kit in OneDrive and `research/<slug>/`.
- **Agents and python3:** agents may not run python3, which is not allow-listed. An unattended agent that hits a prompt hangs (CLAUDE.md, Subagents), so the main session extracts deck text for them.
- **Fresh review (Nov 22):**
  - the template must keep the unused offer half empty, as the reviewed rows do;
  - a new tracking doc is created with `set`;
  - the outreach list's Owner column is the R&D owner;
  - the hook rule's one home is the message-writing playbook.
- **Careers redirects (L'Oréal, Nov 22):** every careers.loreal.com job page renders the careers homepage to a fetcher, even for open ads, so the research agents first read a redirect as "closed". The verify brief now says a redirect proves nothing and dates a closure from a dated copy (an aggregator).
- **Alex's own note (L'Oréal, Nov 22):** Alex wrote and sent the L'Oréal note himself, in four bubbles, and the checker's three-bubble rule would have forced a rewrite of a sent note. `teams_note.author: "alex"` marks his notes and the checker skips the playbook checks for them. The page labels three slots (Hi, Pitch, 2-pager), so his extra middle bubbles join `msgs[1]` rather than shifting the labels. It is an explicit field rather than a phrase in `note` (CLAUDE.md: one explicit source per state).
- **Audience of the bio offer (L'Oréal, Nov 22):** page 1 said "pharma, biotech and diagnostics companies", which a beauty company does not fit. Alex: "make sure the definition of audience covers such companies as loreal and other which involve chemistry science (think of proper naming). That's shared comment for any biotech offer." The audience is now "life science & chemistry" (pharma, biotech, diagnostics, beauty, consumer health, specialty chemicals) in `bio.json` and the tracker page's fold, and card 07 checks that page 1 covers each account's industry. The overlap with the Scientists offer ("chemicals, materials and energy") is open.
- **L'Oréal's Edge AI line (Nov 22):** Alex: "remove edge ai kit reference, it's not relevant" (a weak fit: ModiFace phone apps and a 2027 styler). The tracker verdict became no, with the evidence kept.
- **Weak Edge AI fits come off (Nov 22):** after L'Oréal, Alex chose "Yes, weak fits off" for every two-pager. Weak means the AI is a partner's or runs on devices the account buys or doesn't make, lives only in a phone app, or is a plan with no clear owner. Such a fit gets verdict no with the evidence kept, so the page's Edge AI line follows the verdict alone. Applied to NextEra (bought devices), Semtech (a partner's codec), BlackBerry (QNX beside others' AI) and ALSO (plan only). The checker fails a Yes whose one-liner opens "Weak", "Partner" or "Plan only".
- **Confidence of names (Nov 22):** the reviewed rows label names seen only in Sales Navigator as high (Genentech's Karin Briner, BlackBerry's Shahed Bhuiyan), except BlackBerry's Jordan Edgecombe (medium, 'no public source'). Card 03 now states the rule the majority follows: a current card shows the role, so the name is high.
- **First runs of the new checker on the reviewed rows (Nov 22):**
  - BlackBerry's page names Jordan Edgecombe as a champion, though the tracker gives him medium confidence;
  - Generac's Edge AI evidence keeps a Jan 2021 SmartCamera item that is older than five years, although its Nov 2026 item makes the same point.
  - Alex had both fixed the same day: Edgecombe relabelled high; the 2021 item dropped, the "on the device" detection marked inferred (the current page claims on-device processing and person detection without linking them), and a caveat cut off at "Generac proper…" completed from the row's own evidence.

## Choices
- **Page 1 is one of two Jumpstarts only.** Alex, Nov 18: "we consider only between 2 kinds of jumpstarts".
- **The checker's FAILs are hard rules; its WARNs are judgment calls,** each needing a line in the report.

## The run map and the deck hand-over (2026-11-30)
- **Why:** Alex brought two drone accounts from a call with Denay Wilking (Matternet, "Terra Firma") and asked for "everything" except the two-pager, plus tailored decks, and for the skill to know what "everything" means next time without instructions. The skill ended at the Teams note; the deck skill started from a finished row; nothing chained them, and nothing covered an account the account team brings.
- **Card 00 (runs):** A from the list, B from the account team, C re-check. Run B skips the two-pager (Alex: "we just don't need the salesperson outreach one pager"; it briefs a seller who hasn't heard the pitch, and the AE already has) and writes a forward note: the message the AE sends the customer. Denay asked for exactly that for Horizon: "just help me write a message, what it is we're seeing at other customers... and same goes for these other customers" (call, 2026-11-30).
- **Identity from the contact's card:** the call note said the company of Denay's "middle" profile (Jordi Solanas) was unknown; one Sales Navigator search showed Brain Corp's VP Platform Engineering, a row since Nov 12. "Terra Firma" matched two different companies (a Santa Barbara drone startup and an Austin construction-robotics firm), hence the `flag` plus one question to the account team.
- **Deck inputs in stage 2:** the four Nov 26 decks each needed a second research brief per account (the kit's drafts folder) for the team map by workflow, their nouns and product photos. The company agent now writes `deck-inputs.md` in the same pass.
- **Small companies:** Matternet has 64 people on LinkedIn, so every card was read; sampling two pages would have missed the newest hires, which were the signal.
- **Kit housekeeping:** the reviewer briefs, the persona-card template and the logo helpers moved from `drafts/2026-11-26 customer reads/` into the kit (`reviews/`, `scripts/`), copied rather than moved so a running session's paths keep working.
- **Checker:** `teams_note.kind` ("first-contact" or "forward"), an explicit field per CLAUDE.md's one-source-per-state rule; a forward note skips the two-pager caption check and must say who sends what in `note`.

## A search cap per agent (2026-12-01)
- **Why:** on Koh Young America, five research agents spent the turn's shared limit of 200 web searches, so the signals agent stopped short and the four verify agents could only open known pages; the gaps (firmware ads, the X-ray system's FDA status, the San Diego lab's head) waited for Alex's next message ("if you didn't finish researching something, finish it"). The second pass capped each agent at about 25 searches and finished all four topics plus their check within one turn.
- **briefs-common.md:** every brief now caps an agent at about 20 searches.

## The forward note's arc (2026-12-01)
- **Why:** the message Denay Wilking sends Wiz Yoo at Horizon took five rounds. Named AI projects in place of the Jumpstart's challenges were "very general"; an opener on the market's pains read as cold outreach. Alex then wrote his own: our tech customers' result first (Payworks), then device makers and the three challenges the Horizon deck leads with, then ideas for Horizon, his view and a 45-minute ask. My drafts had also swapped one of the deck's challenges for a generic one (escalations).
- **Card 08:** Run B's `msgs[1]` lists that arc in place of "what we see across similar customers", the line that produced the cold opener.

## The angle starts from the team map (2026-12-04)
- **Why:** Koh Young America's angle was "Software optimization for target hardware" for the San Diego AI vision lab: picked because that lab is the only US R&D the AE can reach and our three performance-remediation SOWs were likely with it (inferred), although the lab is not a hardware team and the team map put firmware (unknown) and machine software (Korea, Hanoi) elsewhere. Alex: speeding up code we wrote for them "does not sound like a good offering", and asked which firmware, hardware and embedded teams we actually understand.
- **Card 02:** the angle picks the team from `deck-inputs.md` by fit, not reach, then the module; past work there is the route in, never the pitch.

## The account one-pager replaces the two-pager (2026-12-10)
- **Why:** Alex, in the Omterra session: "let the internal 2 pager from now on to be one-pager, containing just the account details (make sure it has one-liner explanation of what likely cases/problems we picked and why + R&D overview. No need to have the first page with offering details as we will share the customer facing doc with sellers as well". First built on Trimble.
- **Builder:** `build3.py --account-only` prints the account page alone (sections 1 and 2); the two-page mode stays for Alex's word. The file is named "Account one-pager - internal - <Account>", because "Sales one-pager - internal" already names the generic offer page in `General/` (CLAUDE.md: one name never covers two things). A small team's `deal_prices` prints as an "Entry price" row, since the offer page that carried it is gone. `pypdf` is optional now: the page count falls back to `pdfinfo`, so the exit code works.
- **The new row:** "Use cases picked", in Alex's words ("what likely cases/problems we picked and why"): the customer one-pager's use cases with their teams, then why after a colon. The checker fails a page without it and warns when the reason is missing. The customer page comes first in run A because this row names its use cases.
- **Renames:** cards 06 and 07, the page brief and the template carry "account page" names; the checker takes `--account-page` and still accepts `--two-pager`; the tracker page's third Teams-note slot reads "Files" (it read "2-pager").
- **Dropped:** card 07's check that page 1's "Who it's for" covers the account's industry: there is no page 1, and the customer one-pager is tailored to the account.

## The customer page's own card, and warm accounts (2026-12-10)
- **Why:** Alex's one-pager comments sat in four parallel sessions, and he asked for them to become the default so "make me a one-pager" applies them next time. Trimble (2026-12-10): "Trimble has both software / embedded / hardware teams … how much our customer-facing one pager speaks to their potential focus"; its first page spoke only to receiver firmware and boards. Magic Leap (same day): "надо понять у клиента software, hardware, firmware, embedded … customer facing one-pager должен speak to the core of what they do"; and, as an existing R&D client, "чтобы internal one-pager не звучал как холодный". Trimble, Briggs & Stratton, Vermeer (2026-12-09): "If they just have one or two teams … don't add them as columns in the list of the typical pains"; videos "as usually", use cases "general enough because we know very little. But have solid opinion on what should be the best cases". Omterra (2026-12-10): "Create videos according to our default process".
- **Card 05a:** the customer page had no card; its rules lived only in the kit's `brief/DESIGN.md`, which a run read late or not at all. The card holds the four rules (stack first, real-team columns, two or three focus areas with an opinion, videos by default) and points to DESIGN for the rest. DESIGN's "Use-case videos (optional…)" now reads as the default, and its real-team rule covers every account, not only QNX.
- **Row `SoftServe history`:** right after `Account` (agreed with the Magic Leap session), filled from card 01's internal sources (the CRM export, the outreach list's Evidence tab, Teams and SharePoint), never deal values. The checker fails an account page without the row when the tracker's `account_summary` is set, so a warm account's page can't read as cold outreach.

## Run D for the Oracle offers, and rows from calls (2026-12-11)
- **Why:** Alex, after Rob Duckworth's 12-11 call: "even though we have discussed the Moss and Associates account, it was not added to my outreach list … make sure next time account shows up there, it's been added to my tracker. If the context of the meeting says that I'm gonna work with the account, or it's account worth considering". The headless fold had queued Moss & Associates and TBC Corp as `new-account:` lines, but the contract and the push task left such lines for Alex, so the only trace was a generic "tracker lags" alert; and the tracker and this skill knew only the hardware and bio offers, so an Oracle-only account had no home.
- **Mechanism:** the contract's section "New accounts from calls and chats" defines the nine-field `new-account:` line; the push task `outreach-tracker-push` creates the `accounts` and `tracking` docs (research queued) and the registry row; `context-update` queues the line for any offer when Alex will work on the account or is asked to look at it. First run: Granite Construction, Moss & Associates and TBC Corp, 12-11.
- **Run D (card `00-oracle.md`, briefs in `briefs-oracle.md`):** offer `oracle`, research side `ora`; three agents per account (company and buyers, signals, Oracle first pass), the second pass as in card 04, Sales Navigator for names only, no size, no deck inputs. The tracker page gained the `ora` columns, an ORACLE chip and an Oracle filter; `check_account.py` takes the offer and `--held note` while Alex holds the materials. Materials only on Alex's word: on 12-11 he asked for the research alone.
- **Footprint file:** the Oracle first pass writes `research-oracle-footprint.md`; the session rewrites it to the second pass's verdicts before filing it in `Projects/Oracle/Customers/<Account>/_working files/`, since the materials are built from it.

## A fit brief before the customer page on a weak fit (2026-12-11)
- **Why:** Alex, on Gallagher-Kaiser (a paint-shop builder whose only coders are its sister company's PLC engineers): "they are not that great of a fit for this offer, so we need to be very cautious in articulating that offer so that we don't end up with something far-fetched. That maybe requires another prep step before creating a one-pager." The 12-10 page, built straight from the research, had kept a challenge its facts review had called unsupported ("Escalations eat the roadmap") and wording that implied agents push code to controllers.
- **Mechanism:** card 5a: on a weak or adjacent fit, `research/<slug>/fit-brief.md` lists each claim the page may make with its evidence, what stays off, and the way in with its risk; the page claims nothing outside it, and a reviewer briefed as a skeptical buyer, told the fit is weak and allowed only to reword, reads the rendered page. First use: `research/gallagher-kaiser/fit-brief.md` and `brief/review-gallagher-kaiser-overclaim.md` in the one-pager kit.

## One customer page per account (2026-12-11)
- **Why:** Alex, on Logitech's two unit pages of 12-10, which carried no films: "why don't we have clips in Logitech PDF? … why do we have two Jumpstart PDFs for Logitech? Does it make any sense?"; offered one page or two, he chose one page with clips. The run had split the page because reviewers playing each unit's engineering lead read a combined page as half theirs, and had left the films until the delivery leads cleared the focus areas.
- **Mechanism:** card 5a: one page per account, even with several business units. The hero lead and each challenge's read name every unit's products ("from mice to meeting rooms"), and the films, one per focus area, cover the units between them. First use: `brief/logitech-brief.json` (three generic films: a mouse's driver port, a video bar's release checks, a headset's noise reduction); the unit pages are kept in the account's `_working files/previous/`.
- **Not a rule yet:** whether a warm account's films wait for its delivery lead's clearance. Logitech's were made first, being generic and naming no customer; Alex has not said it holds everywhere.
