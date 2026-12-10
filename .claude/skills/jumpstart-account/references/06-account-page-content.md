# 6 · Account one-pager content

**The file**
- Fill `templates/account-page.json` into OneDrive `one-pager-build/accounts/<slug>.json`; an existing file keeps Alex's edits.

**Rows, in order**
1. `Account`: "<Name> · <kind of company>, <HQ city>"; any merger a seller must know.
2. `SoftServe history`, when SoftServe already knows the account (client, former client, prospect with live deals; the check fails without it when the account summary is set): current engagement first, then past work, then who on our side is in touch, from card 01's sources, no deal values. The page must not read as cold outreach; rows 5–6 treat this history as the route in, never the pitch (Alex, 2026-12-10).
3. `Est. R&D headcount`: "~N <who is counted>, of <total> staff", N the tracker estimate. No team: "No firmware team; nearest: ~N …".
4. `What their R&D builds` (hw) or `What they research` (bio): concrete nouns.
5. `Likely problem`: a named role and their situation, ending on stage 4's business cost, then "(inferred)".
6. `Use cases picked`: the customer one-pager's use cases in its names, each with its teams; after a colon, the public evidence the work exists there (`accounts/trimble.json`).
7. `Need signals`: the one or two strongest current signals, each "(Mon YYYY)"; omit it when no S or M signal is a real hook.

**Other R&D solutions** (only where the tracker verdict is Yes)
- `Oracle solutions`: the Oracle platforms the account runs, never a use case; caption "Oracle mini-site".
- `Edge AI Kit`: the tracker's dated one-liner, not starting with the kit's name. Caption "Edge AI Kit deck", url from `accounts/_other_rows.json`.

**Champions**
- Two or three "Name, short title", titles of six words or fewer; high-confidence people only, champions first.
- `champions_note` is required: the build crashes without it.

**Price**
- Essential `"from ~$75K"` (`deal_prices`, printed as "Entry price") for a team of about ten or fewer.

**Style**
- Plain words, no em dashes, dates like "Mar 2026", numbers exactly as in the tracker; about 22 words a row.

**Pipeline** (`briefs-account-page.md`), one account per agent
- Draft → fact-check in a fresh agent → plain-language edit. You read it last.
