# fop-declaration: decisions and lessons

Rationale only; the runtime steps are in `SKILL.md`, the UI map in `cabinet.md`. Rewrite an entry
when it changes. No amounts here: income and tax figures stay in the cabinet and the chat.

## 2026-12-01: first run (Q3 2026), skill built by walking the path first

Alex asked for the declaration to be filled in the cabinet and not sent, for every missing input
to go through the question widget, and for a skill that makes the next run faster, more precise
and cheaper in tokens.

### What the run found
1. **The group-3 declaration is cumulative from 1 January.** Row 06 holds January to the end of
   the quarter; the quarter's tax is row 12 minus row 13 (the previous declaration's row 12), and
   the military levy row 23 minus row 24. Alex's figure was the quarter alone; asked with both
   outcomes side by side, he confirmed it. Hence the basis rule and `calc.py --basis both`.
2. **Alex's own tax figure matched neither reading.** It was exactly 6% of a larger base. The
   report therefore always sets his estimate against the declaration and names the base it
   implies, instead of trusting either number silently.
3. **The DPS prefill is right on rows 13/24, the KVEDs and the phone**, but leaves row 9 and the
   email empty and writes the address with the street's old name (Горького for Антоновича) and a
   postal code. The filed declarations used the new name, so the run matched them.
4. **Fields have no names.** Finding them by the row-code cell is stable and cheap (`f3.js`). A
   script focus followed by real typing and Tab triggers the auto-calculation; the form rounds
   half-up to kopecks, as `calc.py` does, and agreed with it to the kopeck.
5. **A filed declaration is a canvas-drawn PDF, and its API needs the session's bearer token.**
   Reading the token would be credential handling, so the skill reads the canvas with zoom.
6. **The run came after both deadlines** (filing 09.11.2026, payment 19.11.2026). The cabinet still
   creates a «звітна» for the period; `rules.md` holds what lateness costs.
7. **Where the first run's tokens went:** screenshots of the canvas and `find` calls on the list
   pages. On the happy path the helper replaces both: lists, period, creation dialog and editor are
   read as text, and the fill is one batch.

### Why draft only
Signing applies Alex's КЕП, an action only he can take, and a document sent to the tax authority
cannot be withdrawn.

### Left untested
«Заповнити на основі звіту» (copy the previous declaration). It may carry the previous rows 06–14
into the new period, which would then need clearing, while the DPS prefill already brings rows
13/24 and the KVEDs.
