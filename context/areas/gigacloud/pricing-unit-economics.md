# Pricing & unit economics — component cost allocation

_status: the first part is done — allocation framework implemented in Юніт.xlsx, steps 1–5 computed for all five buckets, results deck v23 (43 slides, 10-09: OpenStack and Licenses cost more than their current average check, +32 % and +15 %, professional services 111× the check); next steps run in 8 directions by owner (Юніт (5) «Next steps»): 1, 2, 4, 5 in progress, 3 yearly from 01.04.2027, 6–8 not started (2026-11-25); a new minimum-price formula (direct costs × four indirect-cost coefficients × a minimum-profitability %, replacing «min margin») is being worked out, not final, recalculation and Finance figures due by Wed 12-09 (2026-12-07)_
_updated: 2026-12-07_

## Snapshot

- Goal: attribute every expense to components so component prices deliver predictable per-component margins; end state is a repriced catalog with floor/target governance. (chat, 2026-08-27)
- Catalog model: 96 products (containers) / 463 priced components; a sale is a case-by-case component set within a product. Three component economic types (CFO cost sheet): infra GM 20–50 %, license resell 2–5 %, prof services 20–30 %. (chat, 2026-08-27)
- **Implemented framework (current truth, Юніт.xlsx):** a 5-level tree — Budget (ФОТ / не-ФОТ) → expense types (COGS Direct / Indirect · CAC · General) → 5 allocation buckets (Public Cloud (low) · Public Cloud (high) · Private Infra · Licenses · Our services) → 82 products (3 / 7 / 11 / 54 / 7) → components (13 / 52 / 147 / 202 / 13). Direct COGS never goes top-down: it is priced per unit from supplier prices or internal rates. (chat, 2026-09-26)
- **Step 1 (budget → types):** whole department to one type (per the «Allocation methods» tab) or an expert split with the department head; employee provisioning follows the ФОТ split; ФОТ of the mobilised → General; direct COGS (Delivery hardware/DC/colocation/power/IPs/channels/leasing; СТП hours on Cloud Admin Services) is excluded. (chat, 2026-09-26)
- **Step 2 (types → buckets), five methods:** Expert · Task-tracker · By ФОТ % · Sales data (Inbound: the team's CAC splits by the sellers' effort share, effort = deal-months 2026 (plan × cycle) ÷ an expert intensity of parallel deals per rep) · By Direct margin (General ₴17,9 M split by each bucket's share of direct margin: low 1,72 M / high 7,17 M / Private 8,90 M / Licenses 0,13 M / Our services 2 080 ₴). Every method hands step 4 a bucket share. (chat, 2026-09-26/-28)
- **Step 4 rule — by Direct COGS, never by price:** Indirect COGS and General per unit = bucket pool ÷ Σ(Direct COGS × units at year-end × 12) × the component's Direct COGS, with year-end units = units × (1 + growth) × (1 − churn); CAC = pool ÷ (Σ Direct COGS of new sales × 12 × lifetime / 12) — new sales only, over the customer lifetime. Worked, Public Cloud (high) vCPU 1 GHz: Direct COGS 80,25 ₴/mo → Indirect COGS 5,61 + CAC 29,81 + General 20,85 ₴/mo. This replaces the approach doc's price-proportional spread and makes concrete Alex's 08-28 COGS-weight bridge. (chat, 2026-09-26)
- **Two decks** (UA, GigaCloud template; live files on Alex's MacBook Air in `~/Desktop/GigaCloud/`, hand-edited — living-documents rule; handoff: [docs/margin-deck/HANDOFF.md](docs/margin-deck/HANDOFF.md)):
  - **Plan deck v5** (13 slides, 08-27 → 09-26): goal, output-table schema, price stack, 6 principles, 4 attribution models **A1/A2/B/C/D** — ⚠ this lettering is canonical when Alex says «модель B/C/D» and matches neither the Margin.xlsx block labels nor the A–G classes of [pricing-cost-allocation-approach.md](pricing-cost-allocation-approach.md). (chat, 2026-08-27/-28)
  - **Results deck v23** (43 slides, 10-09, with a «Next steps» block: per-bucket decisions, discount policy unchanged for now, allocation-quality plan by department, action plan; Alex's hand-edited file is the live copy; results first, then «Методологія»): intro incl. «margin per component, not per deal» (seller hours, support incidents, partner commissions vs one component price); results — budget by type and by bucket (CAC incl. Sales ФОТ), cost per 1 UAH of Direct COGS + FTE per bucket (COGS 57,4 / CAC 59,0 FTE = 201 positions − 84,6 FTE in General; CAC for licenses 4,5, services 8,7), product margins on three slides with key-insight panels: infrastructure (OpenStack costs 130 % of its 3 369 ₴ check, VMware 57 % of 20 991 ₴, Private Cloud on VMware 79 % of 805 127 ₴), licenses (118 % of 6 586 ₴) and professional services (costs 10,85 M ₴ = 111× the 97 808 ₴ check, CAC 194 ₴ per 1 ₴ of Direct COGS — shown on an absolute scale), action plan; methodology — steps 1–5 with worked examples from tab (k) (Public Cloud (low): HDD 200 IOPS, vRAM Linux, Additional IP — rows 58/61/59). Not committed (employee names, mobilisation status). (chat, 2026-09-26 → 10-08)
- Reasoning reference: [pricing-cost-allocation-approach.md](pricing-cost-allocation-approach.md) (v5 recommendation, 2026-08-27) — floor = economic minimum at quote time, target price = loaded cost ÷ (1 − shares − profit %); мінімальна прибутковість = % від фактичної ціни продажу, approvers CFO + CEO + CBDO. ⚠ Its floor (COGS + per-event charges) is being superseded by the multiplicative minimum price under discussion since 2026-12-07 (Active threads).

## Active threads

- **Minimum price and sales margin — formula redesign** (two-person call, 2026-12-07; speakers unnamed in the note; the recording was filed under a SoftServe stand-up it doesn't contain). [call](calls/other/2026-12-07_083352_default_20261207082702D5E610BF.md)
  - Min price = direct costs × the bucket's four indirect-cost coefficients (its system settings: indirect, costs without photo, costs with photo, general) × a minimum-profitability %. The minimum is a break-even floor, not target profitability, and the minimum-profitability % replaces today's «min margin»; it sits at 1 for now as a placeholder, a further +5 % is open.
  - Sales margin stays expected price − min price; only the minimum's calculation changes. The ~36 % historical margin is what happened, not a target, so it is not the basis.
  - Speaker B's proposal: a policy constant for expected profitability (20 % as an example) beside the minimum one, so the recommended price = minimum + 20 %, with per-component overrides where the market bears less (e.g. +7 %). Pricing below the minimum needs an explicit flag, which recalculates the bucket's other components and their margins.
  - Open: expected margin per component or per bucket (Speaker B leans bucket), and which applies to a new component. Ties to target profitability (direction 5) below.
  - Next: Speaker A redoes the numbers and gets Finance's figures by Wed 12-09, then writes a spec (ТЗ) for a "fresh-head" review with Speaker B. Owner: Speaker A (who is unclear).
- **Allocation → margins.** Steps 1–5 are computed for all five buckets (Юніт 08.10); the results refresh waits for Eduard's corrected workbook (open loop). Owner: Mine. (chat, 2026-10-09)
- **Next steps by owner** (Юніт (5), sheet «Next steps», which replaces the 10-16 Miro roadmap; statuses from Alex, 2026-11-25). The model and initial data are done; the CPO now mostly coordinates the COO, CFO and Country Director. On the product-committee deck as «Маржинальність: хто за що відповідає».
  0. Base margin calculation, the project's first part — CPO + Product Lead (Alex, Eduard): the full-cost model and the real margin of every component; results 26.09. Done; row 0 on the committee deck (Alex, 2026-11-25).
  1. Calculation fixes — Product Lead (Eduard): exact salaries instead of department averages, Direct COGS of licenses (done) and of Our services, leasing in Direct COGS, rebates in license revenue, expert estimates, a data legend; due 15.11 / 31.12. In progress (weekly 25.11 also: sales pay split into base and bonus, R&D demo-stand payback; GM in CRM next). The team's Q3 task «Проєкт маржинальності (продовження)» is at 40 %.
  2. Allocation model for FY2027 — CPO + COO (Lyubomir Doroshenko): the target method (budget or actuals 2026) and the tracking it needs in the departments (Delivery and Support tickets tied to products, Presales and Sales in the CRM, Marketing campaigns tied to product groups). In progress.
  3. Yearly profitability recalculation inside FY planning — COO + department heads: inputs (customers, sales plan, CLT, churn) and allocation data; next iteration on actuals, 01.04.2027.
  4. Renewal and historical prices — CPO: a renewal price = costs fixed at the first purchase (CAC; Direct COGS of private hardware) + variable ones; a one-off decision for private clouds sold before margins were calculated; automation. In progress. The CRM quotes need it too: renewing a client without a price freeze can't re-price hardware bought earlier at today's catalogue price, and no renewal price exists in the CRM yet ([crm-quotes](crm-quotes.md), 2026-11-30).
  5. Target profitability — CFO: per bucket (licenses may sit lower because of rebates), shareholders' expectations (due 15.11), what a product must cover. In progress.
  6. Business efficiency from unit economics — COO: payroll, allocation, automation and purchasing with each department; CAC and Indirect COGS of Public Cloud (low) and Licenses; Our services as a separate business unit. Not started.
  7. FY2027 pricing — Product Lead: margin data in the CRM, product repricing, a possible Public Cloud (low) price rise with its new version. Not started.
  8. FY2027 bonus system — Country Director (Illia Saponenko): how the partner channel counts, a sales plan by margin. Not started.

  (chat, 2026-11-25)
- **FY planning with unit economics** (Alex's e-mail to the CFO; chat, 2026-11-25): company strategy (CEO + C-level) → sales plan (Sales) → department budgets → **new:** unit-economics recalculation by product group (Operations) → **new:** target profitability updated (Finance) → market price analysis (Product + Marketing) → **new:** prices, pricing and discount policies approved (Product) → bonus scheme (Sales).
- **Results presentation.** Deck ready for the plan's «Презентація результатів» milestone (30 Sep — board decision on minimum profitability). Owner: Mine. (chat, 2026-09-26)

## People

- CFO (unnamed) — owns the cost-center structure; approves the allocation logic and, with CEO + CBDO, the minimum profitability; owns target profitability (direction 5). (chat, 2026-08-27 / 2026-11-25)
- Lyubomir Doroshenko — COO; directions 2 (with the CPO), 3 and 6. Illia Saponenko — Country Director; direction 8. Eduard Kuznietsov — Product Lead; directions 1 and 7. (chat, 2026-11-25)

## Decisions
- 2026-10-09 — Next steps by bucket: Public Cloud (high) and Private Infra unchanged for now; Public Cloud (low) — CAC / Indirect COGS optimisation + possible price rise with the new product version; Licenses — the same + rebates; Our services — a separate business unit with dedicated staff. Discount policy not revised for now (high/Private margins only slightly above the 30 % / 20 % policy). Next allocation pass on actuals, not the FY2026 budget (April 2027, inferred year). (chat)
- 2026-10-08 — Step 2, method 4 (Sales data) reworked: each sales team's payroll (Inbound, Outbound, Growth, Enterprise; 32,7 M) is split across buckets in proportion to deals × relative effort per deal (expert: low 1, high 2, Private 8, Licenses 1, Services 2); cloud deals from the 2026 sales plan, licenses/services deals expert-estimated. Step 4 has one CAC formula for the whole pool (CAC w/o Sales ФОТ + Sales ФОТ). (chat)

  - Why the plan dependence is fine (Alex): the plan enters both the step-2 share and the step-4 denominator (new sales). A small Licenses share is therefore spread over few new units, and per-unit CAC does not depend on how much of a bucket the plan expects.
  - This holds only if step 4's new sales come from the same plan.
  - Replaces the 09-27 per-deal / allocation-to-customer design. Lesson: before agreeing that a dependence in one step distorts unit costs, trace it to the end of the chain, where it may cancel.
- 2026-09-26 — Results deck rulings: names, teams and roles shown, no ФОТ sums; step-3 product counts follow the tree (11 / 54) over the tab (13 / 52); «Allocation methods» is the authority for "whole department → one type"; the glossary uses 82 products (brief said 89); the tree is rebuilt as native shapes, fully as drawn. (chat)
- 2026-09-26 — Step 4 spreads bucket costs by Direct COGS (₴ of cost per 1 ₴ of Direct COGS), never by price; CAC only over new sales × customer lifetime. (chat)
- 2026-08-28 — Product/group → component by the component's COGS weight, not price share (Alex overruled the price-share recommendation: prices are being redesigned, COGS is price-independent). (chat)
- 2026-08-27 — One approach: causal-level allocation + margin-stack recovery; legacy customers stay in every denominator; license resell exempt from overhead and acquisition spreads. (chat)

## Open loops

- Speaker A (unnamed) — minimum-price redesign: recalculate on the new formula and get Finance's figures by Wed 2026-12-09; draft the spec (ТЗ); then a joint review to finalise. Open: the markup over the minimum, the expected-profitability constant, per-component vs per-bucket expected margin, how a below-minimum override recalculates the bucket. [call](calls/other/2026-12-07_083352_default_20261207082702D5E610BF.md)
- Mine — **Eduard's fixes are not in the 09.10 workbook** (partner payouts still split to Licenses / Our services; Our services sales = existing + new and CAC base × lifetime/12 with lifetime 1 → +10 994 %; his stated result is +764 %, my replication of the described fixes gives +873 %). Refresh the results slides (10–14, and the CAC / components examples) once his file arrives. (chat, 2026-10-09)
- Theirs (Alex) — «0. Source data (Budget - ФОТ)» column D holds one average (1 592 022) for all 39 SALES UA positions, so the 20 positions outside the four sales teams enter CAC (w/o Sales ФОТ) at 31,8 M instead of their 28,9 M (column H); SALES UA in the model = 64,5 M vs 61,5 M by H. (chat, 2026-10-08)
- Theirs (Alex) — method-4 deals differ from the 2026 plan in two cells: Outbound low 12 (plan 4), Enterprise low 0 (plan 1). (chat, 2026-10-08)
- Fixed in Юніт 08.10 tab (k): annual CAC/General pools, the high bucket's CAC pool (no longer ÷ lifetime) and the «Our services» average check (SUMPRODUCT). (chat, 2026-10-08)
- Mine — step-5 / Data open items (chat, 2026-09-27):
  - VAT basis of «Component» prices: E-Cloud labels them «with VAT».
  - Direct COGS is not in the budget file. The Data slides assume ФОТ = СТП's Our-services share (833 тис. ₴) and не-ФОТ = Q2 P&L direct lines × 4 (334,8 M ₴), split by MRR × (1 − direct margin). Both are yellow on the slides; replace them with the Capacity / FY2026 direct-cost budget.
  - «ФОТ» G206 = SUM(G4:G198) − 47 000 000 has no explanation. The Data slides use the full 300,5 M.
  - Exploitation's IP-address and DC-services lines sit in Indirect COGS although the rules make them Direct.
- Mine — step 4 for Public Cloud (low), Private Infra, Licenses, Our services; then step 5 margins.
- Mine — Inbound intensities on the Sales-data slide are placeholders (15 / 8 / 3 / 15 / 5 for low / high / Private / Licenses / Our services); the slide shows an effort share of 33 / 61 / 0 / 4 / 2 %.
  - Set the intensities with the Inbound team lead, then do the same for the other sales teams.
  - Carry them into «Таблиця сейлів», which still splits by deal-months without intensity (47 / 46 / 0 / 6 / 1 %).
  - Make step 4's new sales come from the same sales plan; the tab uses 7 % growth.

  (chat, 2026-09-28)
- Mine — reconcile the workbook: «Allocation methods» vs raw «ФОТ» (Preselling TAMs carry 60–70 % COGS, 4 Sales UA roles carry General) and «1-2 не-ФОТ» (Security, Billing mixed); «3.Products by buckets» 13 / 52 vs the tree's 11 / 54 (both Relational DB add-ons); «УГОДИ» has no Services plan (slide 15 uses 23 ≈ the typed 5 deal-months in «Таблиця сейлів» ÷ cycle 0,22); customer lifetime Public Cloud on VMware 44 (step-4 tab) vs 48 months (SysSettings); Product-dept ФОТ sums in «1-2. Allocation-ФОТ» vs the raw tab. (chat, 2026-09-26)
- Mine — plan deck: explicit «цільова прибутковість» column on the output-table slide (asked 2026-09-26, unanswered); redo the Model C example on COGS weights (standing offer). (chat, 2026-09-26)
- Mine — the August data fixes (593 vs 463 component reconciliation, Cubbit MRR anomaly, 187 zero-price rows, "new MRR" semantics) and the 8 required inputs from the [approach doc](pricing-cost-allocation-approach.md#required-inputs-to-compute-the-rate-card) — status not re-checked since 08-27.

## Activity
- 2026-12-07 — [min-price formula call](calls/other/2026-12-07_083352_default_20261207082702D5E610BF.md) — minimum price = direct costs × four indirect-cost coefficients × minimum profitability, replacing min margin; expected-profitability constant proposed; not final.
- 2026-11-25 — next steps by owner (8 directions, Юніт (5) «Next steps») with Alex's statuses, and the FY-planning sequence from his e-mail to the CFO, both shown on the product-committee deck. (chat)
- 2026-10-09 — v23 (43 slides): «Next steps» block; results refresh on hold until Eduard's corrected workbook.
- 2026-10-08 — v22: direct margins corrected in «1-3» (low 78 %, high 63 %, Private 52 %, Licenses 13 %, Services 44 %) → General redistributed (high −17 M, Private +17 M); 8 slides refreshed.
- 2026-10-08 — v17 (40 slides) from Юніт 08.10 tab (k): intro «per component», cost-per-1-UAH + FTE slide, licenses and services results with insights, method 4 rewritten, one CAC flow in step 4.
- 2026-10-06 — v16 from Юніт 06.10: data slides 8–9, method 5, step-4/5 examples and the products slide refreshed; the overflow above the current price/check is now drawn on one scale.
- 2026-10-01 — v15: products slide with Private Infra added and Public Cloud refreshed from Alex's updated workbook; the step-4/5 example slides still show the 09-30 low-bucket pools.
- 2026-09-30 — v14: bucket-margin slide redrawn as clean columns + legend-table after Alex's «too much text» note.
- 2026-09-30 — results deck v13 (35 slides) from Юніт_UPD: step-4/5 examples moved to Public Cloud (low), bucket-level margin slide, action plan.

- 2026-09-28 — results deck v12 (34 slides), built in Alex's latest file.
  - The Sales-data slide is back to deal-months, plus the intensity and effort rows.
  - The allocation-to-customer pair is dropped.
  - The CAC slides and the step-5 table are back to his own single-CAC versions.
  - The step-4 overview is trimmed to four rows. (chat)
