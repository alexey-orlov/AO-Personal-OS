# 3 · Sales Navigator: team count and names

**How to run it**
- Yourself, in Claude in Chrome, one search at a time.
- Read-only: cards only.

**Search**
1. Open `https://www.linkedin.com/sales/search/people`.
2. Current company: the company plus every LinkedIn page its staff sit under.
3. Core count: a Boolean keyword query for the team the offer trains, plus a Function filter where it helps.
4. Zoom on "N results" for the count.

**Read the cards**
- `get_page_text` is empty on Sales Navigator, so use `javascript_tool` on each `ol li`'s innerText.
- Scroll in steps of five so all 25 cards render.
- Lead link: the card's first `a[href*="/sales/lead/"]`, cut at `?_ntb`.

**The LinkedIn estimate**
- Sample page 1 and a middle page. Under about 150 staff on LinkedIn, read every card instead: precision is then 1.0.
- Note each card's country, and count a card only when its current role is the target work.
- Value = count × precision × 0.93 × geo.
- Geo is the sample's weighted mean of: US 1.15, India 1.15, Europe 1.25, other countries including Canada 1.30, China 2.5.
- Write the arithmetic in the template's format (`size_*.methods.linkedin.arithmetic`).
- Combine the three estimates as `research-standards.md` says.
- No team: `applies: false`, with the LinkedIn evidence and the nearest group in the note.

**Names**
- Search leadership terms or a site name (`"Duane Arnold"`); check names on the web; spell them as the company's pages do ("Jarro").
- Where titles conflict, use neutral wording.
- Fill every person field. Confidence is high when a current card or the company's own page shows the person in that role, medium when the role is inferred or the card is unclear. Only high-confidence people go on the two-pager.

**Finish:** close the tab; `people_source` = `web + Sales Navigator`.
