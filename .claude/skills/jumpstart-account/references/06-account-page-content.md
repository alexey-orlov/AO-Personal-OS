# 6 · Account one-pager content

**The file:** fill `templates/account-page.json` into OneDrive `one-pager-build/accounts/<slug>.json`; an existing file keeps Alex's edits.

**Rows, in order**
1. `Account`: "<Name> · <kind of company>, <HQ city>"; any merger a seller must know.
2. `SoftServe history`, when SoftServe knows the account (client, former client, prospect with live deals): current engagement, past work, our people in touch; card 01's sources, no deal values. Rows 5–6 use it as the route in, never the pitch, so the page never reads cold (Alex, 2026-12-10).
3. `Est. R&D headcount`: "~N <who is counted>, of <total> staff", N the tracker estimate. No team: "No firmware team; nearest: ~N …".
4. `What their R&D builds` (hw) or `What they research` (bio): concrete nouns.
5. `Likely problem`: a named role and their situation, ending on stage 4's business cost, then "(inferred)".
6. `Use cases picked`: the customer one-pager's use cases in its names, each with its teams; after a colon, public evidence the work exists there (`accounts/trimble.json`).
7. `Need signals`: the one or two strongest current signals, each "(Mon YYYY)"; omitted when no S or M signal is a real hook.

**Other R&D solutions** (tracker verdict Yes only)
- `Oracle solutions`: the Oracle platforms the account runs, never a use case; caption "Oracle mini-site".
- `Edge AI Kit`: the tracker's dated one-liner, not starting with the kit's name; caption "Edge AI Kit deck", url from `accounts/_other_rows.json`.

**Champions:** two or three "Name, short title" (six words or fewer), high confidence only, champions first; `champions_note` is required (the build crashes without it).

**Price:** a team of about ten or fewer gets `deal_prices` Essential `"from ~$75K"` ("Entry price").

**Style:** plain words, no em dashes, dates like "Mar 2026", the tracker's numbers; about 22 words a row.

**Pipeline** (`briefs-account-page.md`), one account per agent: draft → fact-check in a fresh agent → plain-language edit. You read it last.
