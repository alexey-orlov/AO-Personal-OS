# 1 · Intake

**Find the account in the outreach list**
- Source: the team's newest xlsx in OneDrive `Projects/Jumpstart for scientists/Outreach/`.
- Map the columns:
  - Owner → `rd_owner`, as written (the R&D owner);
  - CSL/Delivery → `ss_team`, verbatim, e.g. "Rob Duckworth (owner) · DO: Pavlo Chukhna";
  - Relevant service → `list_service`, verbatim;
  - the row's number → `list_row`: file line minus one, for the header.
- Off the list: `list_row` "—", `rd_owner` Alex, `ss_team` the owner he names, a `flag` saying so.

**Choose the slug**
- Lowercase, with hyphens.
- Check `context/_meta/outreach-tracker.md` and the tracker first: never a second row.

**Check the selection rules** (the page fold)
- California headquarters, or the US headquarters of a foreign company.
- Tiers: P1 is Alex's, P2 is open, P3 is a colleague's.
- An exception gets a `flag` saying why.

**SoftServe's history before the web** (a warm account's pages never read as cold outreach)
- In order: the CRM 3-year export (OneDrive `Projects/Oracle/US account screen 2026-12/_working/_data/crm3y.xlsx`, sheets "Accounts" and "All Deals", subsidiaries too) and `inputs/crm-na-accounts-*.json` beside it; the outreach xlsx's Evidence tab; Teams and SharePoint search; decks in `Current offerings/`; the wiki. Alex's word outranks all.
- It goes to `<scratch>/<slug>/decks.txt` for the agents (no deal values), `internal`, the account summary and the page's `SoftServe history` row (card 06).

**Choose the offer**
- One Jumpstart (Biological, or Hardware & Embedded R&D), by what the account's R&D does (the page fold's definitions); stage 4 second-passes it. "Both" only with evidence for both.
- Raised for the Oracle offers: `oracle`, run D (`00-oracle.md`).
- Weak fit: say so plainly. No fit: skip the account and tell Alex why.

**Exemplars:** rows `nextera-energy` and `blackberry` for the rules; `genentech.json` for a bio page's tone.

**Tell Alex in one line, then carry on:** slug, owner, offer, tier, any rule broken.
