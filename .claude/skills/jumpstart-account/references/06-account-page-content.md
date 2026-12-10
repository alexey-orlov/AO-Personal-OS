# 6 · Account one-pager content

Sellers get two pages: the tailored customer one-pager, which carries the offer, and this internal page, which carries the account only (Alex, 2026-12-10).

**The file**
- Fill `templates/account-page.json` into OneDrive `one-pager-build/accounts/<slug>.json`.
- An existing file: read it first and keep Alex's edits.

**Rows, in this order**
1. `Account`: "<Name> · <kind of company>, <HQ city>". Add the SoftServe relationship only as the record proves it, and any merger a seller must know.
2. `Est. R&D headcount`: "~N <who is counted>, of <total> staff". N is the tracker estimate. With no team: "No firmware team; nearest: ~N …".
3. `What their R&D builds` (hw) or `What they research` (bio): concrete nouns.
4. `Likely problem`: a named role and their situation, ending on stage 4's cost to the business, then "(inferred)".
5. `Use cases picked`: the use cases the customer one-pager leads with, in its names, each with the teams it serves; then why, in the same line: the public evidence that this work exists there (`accounts/trimble.json`). Make the customer one-pager first.
6. `Need signals`: the one or two strongest current tracker signals, each "(Mon YYYY)", in the tracker's words. Omit the row when no S or M signal is a real hook.

**Other R&D solutions** (only where the tracker verdict is Yes)
- `Oracle solutions`: the Oracle platforms the account runs, never a use case. Caption "Oracle mini-site", url `https://oracle-softservedev-practice.web.app/`.
- `Edge AI Kit`: the tracker's dated one-liner, not starting with the kit's name. Caption "Edge AI Kit deck", url from `accounts/_other_rows.json`.

**Champions**
- Two or three "Name, short title", titles of six words or fewer; high-confidence people only, champions first.
- `champions_note` is required: the build crashes without it.

**Price**
- A team of about ten or fewer: `deal_prices` `{"Essential": "from ~$75K"}`. The build prints it as an "Entry price" row.

**Style**
- Plain words, no em dashes, dates like "Mar 2026", numbers exactly as in the tracker; about 22 words a row.

**Pipeline** (`briefs-account-page.md`), one account per agent
- Draft → fact-check in a fresh agent → plain-language edit. You read it last.
