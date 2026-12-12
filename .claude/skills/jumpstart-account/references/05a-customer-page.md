# 5a · Customer one-pager

**When:** Run A, before the account one-pager, whose `Use cases picked` row names this page's use cases. The kit is `one-pager-build/brief/`: read `DESIGN.md` ("Tailoring a version for one customer") before writing, and build with `build_brief.py`.

**Their stack first** (Alex, 2026-12-09/10, Trimble and Magic Leap). From `deck-inputs.md`'s team map, note which of cloud & apps, embedded apps, firmware and hardware the account really has, with evidence. The page speaks to the core of what they make across those teams, never one team's niche (Trimble's first page spoke only to receiver firmware).
- Columns are their real teams: a team they don't have is never a column (Alex, 2026-12-09). Two or three teams keep the matrix with those columns; one team, or work outside the four, takes the tiles layout (`qnx-brief.json`).
- The hero lead names their real teams and products.

**Weak fit: a fit brief first** (Alex, 2026-12-11, Gallagher-Kaiser). When the research grades the fit weak or adjacent, write `research/<slug>/fit-brief.md` before the page: the bottom line, each claim the page may make with its evidence, what stays off, the way in and its risk. The page claims nothing outside it, and one reviewer reads it as a skeptical buyer told the fit is weak, rewording only.

**Focus areas:** two or three, general enough for what little we know, with a firm opinion: the cases most likely to prove a result there, ordered by evidence. Other rows follow DESIGN's "full row or none".

**Videos by default** (Alex, 2026-12-09/10): one per focus area, through the `usecase-video` skill. Reuse a library film only when its example scene is the account's world; otherwise make a new case in `video-build/usecases/`, general enough for any maker of that product.

**Warm accounts:** SoftServe's history never appears on this page. A focus area on a team SoftServe already serves waits for the delivery lead's clearance.

**Exemplar:** copy the newest delivered brief of the same shape (matrix or tiles), never a blank file.

**Reviews:** DESIGN step 6, each a fresh agent holding only the rendered page and its inputs; fix every finding in place.

**Filing:** DESIGN step 7. The page goes to a customer only after `--check-links` prints `LINKS OK`.
