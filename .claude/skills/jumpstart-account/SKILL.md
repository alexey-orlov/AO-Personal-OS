---
name: jumpstart-account
description: The entry point for a new AI Jumpstart outreach account, end to end. Adds it to the outreach tracker (the "California Jumpstart Outreach" artifact), researched the way the reviewed rows were: what the company and its R&D build, buying signals graded S/M/W and checked at their sources, Oracle and Edge AI Kit fit with an independent second pass, team size by three methods, named people from Sales Navigator, and the deck inputs (team map by workflow, their nouns, product pages). Then it writes the full tracker row, drafts the Teams note to the account's owner (or, for an account the account team brought, the message they forward to the customer), builds the internal account one-pager for sellers when the run needs one (the account facts, the use cases picked and why, the R&D overview; sellers get it beside the tailored customer one-pager, which carries the offer), and hands over to jumpstart-customer-deck for the tailored customer deck. Also re-checks an existing row against the same gate. Use on /jumpstart-account <company>, "add <company> to the outreach table", "research <company> for the Jumpstart", "same for <company>", "do the full pipeline for <company>", "new accounts from <AE>", "research the accounts <AE> shared", "make the account one-pager for <company>", "make a two-pager for <company>", "internal and external one-pagers for <company>", "re-check the new rows", "do the same checks for <company>".
disable-model-invocation: false
user-invocable: true
---

# Jumpstart account: research, tracker row, note, one-pagers, deck

One account in. What comes out depends on the run (`references/00-runs.md`, read it first):
- always a complete row in the outreach tracker;
- a Teams note: a first contact to the account's owner, or the message the account team forwards to the customer;
- for accounts from the outreach list, two pages in OneDrive that sellers get together: the tailored customer one-pager, which carries the offer, and the internal account one-pager (stages 6–7);
- a tailored customer deck, through `jumpstart-customer-deck` (stage 10).

The row passes the same gate the reviewed rows passed before it is marked `done`. Rationale and incidents are in `decisions.md`; don't load it at runtime.

## Homes (one per thing)

| What | Home |
|---|---|
| Research: company, units, signals, people, sizes, Oracle, Edge AI, Teams note | tracker `accounts/<slug>`, https://claude.ai/artifact/FcEphALf6KFGgQqFXYzrPJ (`db_get` / `db_write`) |
| Status, next step, contacts, account summary; the wiki side | tracker `tracking/<slug>`, per `.claude/references/jumpstart-outreach-tracker.md` |
| Bio and hardware definitions, personas, where signals come from, the Oracle and Edge AI column rules | the tracker page's fold "What counts as bio or hardware…" (`read_artifact`). It wins over any summary here. |
| Research rules: signal rubric, second pass, sizing, Sales Navigator, the new-row gate | `.claude/references/research-standards.md` |
| Teams note: structure, hook rule, Alex's EN and UA forms | the `message-writing` skill, playbook "Chat first contact" |
| Account one-pager build kit, its rules and sources | OneDrive `Projects/Jumpstart for scientists/Current offerings/one-pager-build/` (`README.md`, `PROVENANCE.md`) |
| Tailored customer one-pager: tailoring rules, builder, its videos | the same kit's `brief/` (`DESIGN.md`, `build_brief.py`); videos through the `usecase-video` skill |
| Finished one-pagers | OneDrive `Current offerings/AI Jumpstart for <offer>/Accounts/<Account>/` |
| Research worth reusing, `deck-inputs.md` included | `one-pager-build/research/<slug>/`, since the scratchpad is temporary |
| Tailored customer deck: procedure, builder, reviewer briefs | OneDrive `Current offerings/deck-build/customer-decks/` (`TAILORING.md`), run by the `jumpstart-customer-deck` skill |

Client deal values, revenue and CRM notes stay out of this repo, except as wiki history under the tracker contract.

## Stages

Load only the card for the stage you are on:

0. Runs, the plan for this request: `references/00-runs.md`
1. Intake: `references/01-intake.md`
2. Research fan-out: `references/02-research.md`, with `briefs-common.md`, `briefs-research.md` and `briefs-deck-inputs.md`
3. Sales Navigator, team count and names: `references/03-sales-navigator.md`
4. Verify, the gate: `references/04-verify.md`, with `briefs-common.md` and `briefs-verify.md`
5. Write the tracker row: `references/05-tracker.md`, filling `templates/account-doc.json` and `templates/tracking-doc.json`
6. Account one-pager content: `references/06-account-page-content.md`, filling `templates/account-page.json`, with `briefs-account-page.md`
7. Account one-pager build and filing: `references/07-account-page-build.md`
8. Teams note: `references/08-teams-note.md`
9. Check and report: `scripts/check_account.py`, then `references/09-report.md`
10. Tailored customer deck: `references/10-deck-handover.md`, then the `jumpstart-customer-deck` skill

**Re-check mode** ("re-check the new rows", "same checks for <account>"): run C in `00-runs.md`.

**Agents**
- One account: one agent per research dimension; a small company, two (card 00).
- Several accounts: one agent per account at each stage, all launched in one message.
- At most about eight web agents at once.

## Always

- **Subagents:** run them on Opus, with only Read, Grep, WebSearch and WebFetch: no Bash, so no permission prompt can hang them. Deck or PDF text an agent needs, extract it yourself into the scratchpad first. Agents never write the tracker or the kit.
- **Read before editing:** re-read the current tracker doc, account file or PDF before changing it. Alex and other sessions edit them.
- **Sent notes stay sent:** never rewrite a Teams note the account has already had.
- **Sales Navigator is read-only:** search-result cards only.
- **Facts and inferences:** every fact carries its date and link, and every inference says "(inferred)". A failed page load is "unreachable", never evidence against a claim.
- **Web queries:** never put SoftServe's name or any internal detail in one.
- **Editing this skill:** keep cards at 300 words or fewer (`python3 .claude/skills/jumpstart-account/scripts/budget.py`). Put rationale in `decisions.md`.
