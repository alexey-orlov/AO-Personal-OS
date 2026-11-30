# CRM quote improvements

_status: part 2 held 2026-11-30 (inferred from the recording stamp) and stopped at currency change, section 2.3 of Lena's follow-up document half done; Alex schedules the next session and sends part 3_
_updated: 2026-11-30_

> ⛔ Internal-only (GigaCloud). See [README](README.md).

## Snapshot

- Sales' complaint list about CRM quotes, walked item by item in working sessions with Lyubomir (COO, speaks for sales), Yaroslav (CRM analyst, builds the fixes) and Edik (Product Lead). Lena keeps the requirements follow-up document and records decisions in it. [part 1](calls/other/2026-11-30_110953_default_20261118100840Quotes20part1.md) · [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
- Commercial offers are still built by hand from an Excel export, so no price validity can be guaranteed until offers are generated from the system (a task further down the list). [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
- Today every price has an expiry date, but it sits in a column far to the right of the quote; presales add validity to the offer by hand, if at all, and a year-old quote can still be sold at old prices. [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
- Stock: only end-of-sale equipment counts as stock; equipment bought in 2026 is new and sells at the current price (a spring rule for 12 AMD nodes, now applied more widely). Stock data sits in the CRM (Hardware Equipment, reservation status) but Delivery no longer maintains it. [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)

## Active threads

- **Done or agreed (part 1, 11-18):** sellers see other people's and deal-linked quotes; quotes carry over from lead to deal; monthly and annual items go in separate quotes (sellers trained to use two quotes, not 20); a markup field and a client-visible discount beside today's real discount (+30 % then −10 % → +17 %), discount approval aware of the markup; quotes ↔ contracts many-to-many, the back office splits and the manager confirms. Products with no monthly option are never sold monthly. [part 1](calls/other/2026-11-30_110953_default_20261118100840Quotes20part1.md)
- **Component order (2.2.2, part 2):** a new priority field on the component group, shown as a quote column and saved as the default sort for all users (CPU, then RAM, then disks on top); a user's own re-sort sticks. Yaroslav doubts a linked object's column can be the default sort. [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
- **Quantity estimation (2.2.3):** a minor fix for Yaroslav, no design step. [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
- **Fixed and historical prices (2.3.2–2.3.3):** three cases mixed in the document — a price frozen for a client (2.3.2), a price as of a past date, a stock price.
  - Per-client freeze (~10 cases): Alex's "prices fixed" quote flag vs Yaroslav's client price register; Billing discounts a whole service, so Lyubomir proposes growth inside a service keeps its discount and a new service gets current prices. Unresolved. [part 1](calls/other/2026-11-30_110953_default_20261118100840Quotes20part1.md)
  - Backdated prices: Alex argued against them — they would make selling before signature official (Procurement orders before the contract, delivery takes 2 months, the price expires). Per-component historical prices are needed only inside 2.3.2; whole-quote history exists today. [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
  - Renewing a client without a freeze needs renewal prices, which don't exist yet → margin direction 4 on [pricing-unit-economics](pricing-unit-economics.md).
- **Price validity:** Alex: show the quote's earliest price expiry as a large coloured tile, Delivery adds a 7–15-day buffer to supplier validity, and a quote can't reach its final state while any price has expired. Lyubomir: a fixed 7-day validity on the commercial offer, renewed with "actualize" (Alex: worse for products and licences valid longer). Either needs Delivery and finance to agree who updates prices and carries the risk. [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
- **Stock prices (agreed flow):** a "use stock prices" button → pick components and quantities → approval per component (a checkbox table only approvers edit, as Alex sees it; not on the standard visual designer) → the stock price is pulled into the quote. V1 all-from-stock or all-from-order per component; splitting later. No date. [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
- **Currency change:** presales want to switch a quote UAH → EUR (a client paying from a Polish entity); components without a price in the target currency break it, since actualize rewrites lines. Lyubomir: copy the quote and check for zeros. Unresolved; next session. [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
- Small fixes (part 1): show a price before a quantity is entered; quote name/comment waits for the sellers. [part 1](calls/other/2026-11-30_110953_default_20261118100840Quotes20part1.md)

## People

- Lyubomir Doroshenko — COO; speaks for sales; wants a fixed 7-day offer validity; takes price ownership to Delivery and finance.
- Yaroslav — CRM analyst; builds the fixes.
- Edik (Eduard Kuznietsov) — Product Lead.
- Lena — keeps the requirements follow-up document; works through the session recordings and comments it.
- Goncharuk — raised the "price agreed before the quote" case; what he meant is unclear.

## Decisions

- 2026-11-30 — Quote components sort by a priority field on the component group; 2.2.3 is a minor fix; stock prices go through per-component approval, all-or-nothing in v1; the stock definition (end-of-sale only) stays. [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
- 2026-11-18 — Monthly and annual items in separate quotes; markup and client-visible discount fields on Alex's design, today's discount stays the real one. [part 1](calls/other/2026-11-30_110953_default_20261118100840Quotes20part1.md)

## Open loops

- Mine — schedule the next session (from currency change, 2.3.4/2.3.5) and send part 3. [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
- Mine — share the two meeting recordings with Lena's team once she pings on Slack. [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
- Theirs — Lena: record the priority-field decision and the expired-price control (final state only if all prices are valid then, or on the linked contract's date); comment the document from the remaining recordings. [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
- Theirs — Yaroslav: make 2.2.3 work; write up how each agreed item is built. [part 1](calls/other/2026-11-30_110953_default_20261118100840Quotes20part1.md)
- Theirs — Lyubomir: agree price-update ownership and the validity-buffer risk with Delivery and finance (inferred); find out from sales what gets price-fixed. [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
- Open — owner for the "earliest expiry shown prominently" task; ask Goncharuk what his case meant; validity when components expire on different dates.

## Activity

- 2026-11-30 — [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md) — component sort by group priority, stock-price approval flow, backdated prices rejected in favour of visible expiry and an expired-price block; stopped at currency change.
- 2026-11-18 — [part 1](calls/other/2026-11-30_110953_default_20261118100840Quotes20part1.md) — complaint list reviewed: monthly/annual split, markup + client-visible discount, per-client fixed prices open.
