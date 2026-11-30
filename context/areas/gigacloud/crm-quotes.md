# CRM quote improvements (Квоти 2.0)

_status: backlog sheet v4 (2026-11-30) from Lena's requirements doc, the 11-18 and 11-30 walkthroughs and Alex's «Quotes 2.0» tab — 7 epics, 16 point fixes, 10 to discuss, 6 closed, stable ids Q-01…Q-39; part 3 of the walkthrough starts at 2.3.4_
_updated: 2026-11-30_
_source files: Google Drive `_GigaCloud/Calls` — the two recordings, their transcripts, the requirements doc, the backlog sheet ([registry](../../_meta/external-sources.md))_

> ⛔ Internal-only (GigaCloud). See [README](README.md).

## Snapshot

- «Квоти і ціни 2.0» is one of Alex's four part-time projects: the COO owns the CRM operating model, the CPO the pricing architecture and price rules ([product-team-structure](product-team-structure.md)). This page tracks the quote side: sales' complaint list, collected by Operations into the doc «Доопрацювання функціоналу квот і продуктового каталогу» v1.0 (13.11.2026, 24 requirements, each with a status from a meeting with sales) and walked item by item with Lyubomir (COO), Yaroslav (CRM analyst) and Edik (Product Lead). [part 1](calls/other/2026-11-30_110953_default_20261118100840Quotes20part1.md) · [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
- **Backlog sheet** «Квоти 2.0 — беклог доопрацювань CRM» ([open](https://docs.google.com/spreadsheets/d/1XGAka7wtCUNR8_kW1Kn0b1AFRrXiycfb7B9rvKUjYos/edit)): an executive tab (a row per task: title and one-line task, why, status, the call that discussed it, owner, questions and dependencies, source; legend of statuses, people and terms on top), a «Реалізація» tab with the four implementation columns of Alex's own «Quotes 2.0» tab (catalogue change · how the price is created · how it gets into the quote · sales-margin question; blank where no source says), and «Джерела» mapping every doc requirement and every case of Alex's tab to its rows. Ids are stable (Q-NN), never renumbered when a row changes section. The main tab was rewritten for a cold reader after a fresh-context review. Alex's rule: an epic is a new price type, a whole new workflow or a big new object model; a point fix brings no new price types or calculation methods; unresolved items are listed as they are, never completed by invention. Generated from a data file: [kit](docs/quotes-2.0-backlog/HANDOFF.md). (chat, 2026-11-30)
- Object and process names follow the simplified [Creatio catalogue model](docs/crm-catalogue-model/README.md): Quotes · Products in quote · Components in quote · Component price items · Component group · Compatible products · Billing products / components; price helpers, the daily current-price switch, revisions → «Send to billing».
- Offers (КП) are still assembled by hand from the Excel export, so no price validity can be guaranteed until offers come from the quote. Every price has an Effective to date, but it sits far right in the components list. [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
- Stock: per Edik, only end-of-sale equipment counts as stock and equipment bought in 2026 sells as new at current prices; Alex and Lyubomir questioned it and the rule was left as is. Stock data sits in the CRM (Hardware Equipment) but Delivery no longer maintains it. [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)

## Active threads

- **Epics** (Q-01–Q-07):
  - Q-01 fixed account prices — requirement agreed (doc «В роботі»; not started on 11-18); on 11-30 only sold components get fixed. The mechanism is not chosen: Alex's tab — an upgrade quote names the original as its parent and reuses the parent's fixed prices (sales margin will be low: adapt the bonus scheme?); Yaroslav — component prices tied to the account. Open: who approves, fixed and non-fixed in separate quotes (Alex's compromise, sales to agree, Yaroslav against), several contracts (the doc: the user picks one), Billing's discount covering a whole service. [part 1](calls/other/2026-11-30_110953_default_20261118100840Quotes20part1.md)
  - Q-02 stock prices — a «take from stock» button → approval per component → the stock price; v1 all-or-nothing per component; priority unclear. Q-03 renewal prices — Alex's tab: on a renewal quote linked to the original, a Renewal price per Standard / Quote-only component price, old hardware price plus current other parameters, not for government versions → margin direction 4 on [pricing-unit-economics](pricing-unit-economics.md). [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
  - Q-04 quote ↔ contract many-to-many — the contracts team (ВОК) splits a quote's products into contracts, the manager confirms. [part 1](calls/other/2026-11-30_110953_default_20261118100840Quotes20part1.md)
  - Not discussed on the calls: Q-05 offer generated from the quote by product template (doc 2.4.4); Q-06 a component missing in HostBill — the support engineer sends a request to the product manager instead of cancelling, the provisioning request pauses and resumes (doc 4, agreed); Q-07 synchronous CRM ↔ HostBill changes (doc 3.3).
- **Point fixes.** Agreed: markup and client-visible discount beside the real discount (11-18); a component's price shown before a quantity is entered (minor fix left to Yaroslav; its current behaviour was never checked); a priority field on the component group as the default sort (11-30); monthly and annual in separate quotes, plus a billing-model filter to estimate (11-18). Voiced without objection: the same product twice, each with its own DC; an «earliest Effective to» tile on the quote. Proposals: expired prices removed from unsigned quotes, with an action that restores current ones (Alex's tab; on 11-30 a final-state block; Lyubomir: sales never raised it); from Alex's tab, components offered only in the chosen data centre, components withdrawn after the original quote kept in renewal and upgrade quotes when allowed, and price-on-request and custom-component requests straight from the quote.
- **To discuss (Q-24–Q-33):** price validity and who updates prices and carries the risk (Alex: supplier validity +7–15 days, the offer shows the earliest end date; Lyubomir: always «7 days»); upsell of the same hardware at a higher price; quote calculation history; currency change (a copy with zeros, Lyubomir, vs change in place, the doc; Yaroslav objected); a quote name; renewals on withdrawn products (Alex's tab gives no mechanism); one offer across several quotes; export columns; text fields for presale and TAM; licence structure vs vendor price lists.
- **Closed:** quote visibility for all users and lead → deal carry-over work; standalone licences already go into one quote under any base product (the 20-quote case is billing cycles plus UX); column freeze rejected; monthly sale of annual-only licences rejected (Alex; Lyubomir: it happens); «price on a date» and extra rights replaced by Q-01–Q-03, the expiry date on the quote and offers from the system.

## People

- Lyubomir Doroshenko — COO; speaks for sales; wants a fixed 7-day offer validity; takes price ownership to Delivery and finance.
- Yaroslav — CRM analyst; builds the fixes; his side writes up how each agreed item is built.
- Edik (Eduard Kuznietsov) — Product Lead.
- Lena — business-process lead (inferred); keeps the requirements doc and processes the recordings with her team.
- Goncharuk — sales; raised the «price agreed before the quote» case (doc 2.3.3); on 11-30 nobody knew what he meant.

## Decisions

- 2026-11-30 — Backlog rule (Alex): epic = new price type, workflow or big object model; point fix = no new price types or calculation methods; unresolved items listed, not invented. (chat)
- 2026-11-30 — Components sort by a priority field on the component group; 2.2.3 is a minor fix; stock prices go through per-component approval, all-or-nothing in v1; only sold components get fixed; backdated prices out, visible expiry instead. [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
- 2026-11-18 — Monthly and annual items in separate quotes, sellers trained; markup and client-visible discount fields on Alex's design, today's discount stays the real one; quotes ↔ contracts many-to-many. [part 1](calls/other/2026-11-30_110953_default_20261118100840Quotes20part1.md)

## Open loops

- Mine — decide whether the quote-area tasks in the «Ongoing tasks» tab of «Product automation tasks.xlsx» (the CRM tracker with Jira links) join the backlog; only the «Quotes 2.0» tab was merged. (chat, 2026-11-30)
- Mine — schedule part 3 (from 2.3.4: currency, history, export, offers, catalogue, HostBill) and share both recordings with Lena's team. [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md)
- Theirs — Lena: record the 11-30 decisions and comments in the doc. Yaroslav: write up how each agreed item is built; check 2.2.3 and whether access to leads, deals, accounts, contacts and comments already works. Lyubomir: agree price-update ownership and the validity buffer with Delivery and finance (inferred); confirm with sales what gets fixed and the separate-quotes compromise.
- Open — ask Goncharuk which case doc 2.3.3 meant; quote validity when components expire on different dates.

## Activity

- 2026-11-30 — [backlog v4](docs/quotes-2.0-backlog/HANDOFF.md) — Alex's «Quotes 2.0» tab merged (3 duplicates, 4 new rows, 1 replaced mechanism), a «Реалізація» tab with his four implementation columns, stable Q-ids, an executive rewrite after a cold-read review. (chat)
- 2026-11-30 — [backlog kit](docs/quotes-2.0-backlog/HANDOFF.md) — sheet built from the doc and both calls, each row checked against the transcripts by a fresh-context reviewer; Creatio catalogue model saved to [docs](docs/crm-catalogue-model/README.md). (chat)
- 2026-11-30 — [part 2](calls/other/2026-11-30_111153_default_20261130170748Quotes20part2.md) — component sort by group priority, stock-price approval flow, backdated prices argued against in favour of visible expiry, an expired-price block proposed; stopped at currency change.
- 2026-11-18 — [part 1](calls/other/2026-11-30_110953_default_20261118100840Quotes20part1.md) — complaint list reviewed: monthly/annual split, markup + client-visible discount, quote ↔ contract many-to-many, per-client fixed prices open.
