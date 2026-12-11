# AI pricing & monetization models

_status: live theme — how AI products charge: usage, credit, hybrid and per-outcome pricing, cost control for spiky inference, consumer AI business models (subscriptions vs. ads), and the agent-era price wall_
_slug: ai-pricing-and-monetization_
_updated: 2026-12-11 · 27 insights from 21 episodes · split 2026-12-11 from Growth, GTM & pricing_

## The throughline
_Synthesis, not evidence._ Seat and flat pricing break once AI usage becomes spiky and agent-driven: cost and value both arrive as skewed hockey sticks, so a flat price loses money on the heaviest users. The feed converges on usage-, credit- and hybrid models (a fixed platform fee plus consumption for the newest features), introduced early and paired with gradual throttles and fair-use limits, and the strongest form is per-outcome pricing (HubSpot's per-lead inbound beat traffic pricing despite sounding expensive), with the North Star that every monthly bill must feel like a deal. Free trials and promo codes no longer work, and vendors that ratchet API or data prices find agents simply route around them. On the consumer side, revenue is concentrated in a tiny cohort of heavy spenders and subscriptions can't carry mass adoption, so ads (OpenAI's ~$1B annualized) and pay-per-outcome are the contenders for the next model.

## Insights

### A tiny fraction of users account for most consumer AI revenue
Spending on consumer AI is highly concentrated: only ~4.5% of U.S. consumers pay for AI products, the top 10% of spenders generate over half of revenue, and the top 1% average $903/month on personal cards. The median/mean contrast (average spend ~$25) and the dominance of developer/productivity tools among big spenders show current monetization skews toward power users and creators. The implication is that broad consumer adoption and sustainable consumer revenue models still require moving beyond this small cohort.
— a16z · 2026-10-05 · guest: Olivia Moore (author, Top 100 consumer AI report) ; Josh Elman (a16z consumer team) · [▶ 14:59](https://www.youtube.com/watch?v=aCvrzhwUxg0&t=899) · `pi-aCvrzhwUxg0-02`

### AI ad business already reached roughly $1 billion annualized
OpenAI's ad product had reached about a $1B annualized ad spend by August, despite a measured, partner-driven rollout, showing rapid monetization potential. The hosts note this stems from both ChatGPT's scale and the platform knowing users deeply (login, wallet features), which could allow higher ad pricing and conversion than classic channels — but also raises trust and personalization risks. This suggests ads and other non-subscription models can scale faster than many expected if integrated carefully.
— a16z · 2026-10-05 · guest: Olivia Moore (author, Top 100 consumer AI report) ; Josh Elman (a16z consumer team) · [▶ video](https://www.youtube.com/watch?v=aCvrzhwUxg0) · `pi-aCvrzhwUxg0-03`

### Subscriptions can't be the dominant consumer AI business model long-term
Current consumer AI monetization is subscription-heavy (report: ~85% of sites use subscriptions; 62% also use usage credits), while only ~13% rely on ads or alternative models — a stark contrast with historical consumer internet economics. The panel argues lower-cost inference and new models (ads, transactions, marketplaces) must scale as inference costs fall, otherwise growth will be constrained by high per-user service costs and churn. Transitioning business models is therefore critical for AI to reach tens or hundreds of millions of mainstream users.
— a16z · 2026-10-05 · guest: Olivia Moore (author, Top 100 consumer AI report) ; Josh Elman (a16z consumer team) · [▶ video](https://www.youtube.com/watch?v=aCvrzhwUxg0) · `pi-aCvrzhwUxg0-05`

### SaaS economics shift: users/agents bring models, preserving margins
Because agents run on users' or vendors' model tokens (not necessarily the SaaS vendor's tokens), Shipper argues SaaS vendors can avoid token costs and instead design for both humans and agents. He claims this 'puts SaaS back in its place' — vendors should make their UIs agent-friendly (CLIs, accessible HTML, logs, rollback) rather than bundling costly models into their pricing. The practical implication: SaaS demand may spike (more agents using products), but margins won't necessarily collapse if products are built for agent interaction.
— Lenny's Podcast · 2026-05-26 · guest: Dan Shipper · [▶ 24:32](https://www.youtube.com/watch?v=4D3hDmGhFhA&t=1472) · `pi-4D3hDmGhFhA-04`
related: theme → [AI agents & applications](ai-agents-and-applications.md) (desktop agents as the new OS) · theme → [Being on the 'token path' is now the most important product attribute](growth-gtm-and-pricing.md#being-on-the-token-path-is-now-the-most-important-product-attribute)

### Heavy agent usage will be managed with rate limits or usage-based tiers.
GitHub currently relies on familiar mechanisms—free core experiences plus API rate limits—to throttle excessive automated activity, but expects those controls to evolve as agents multiply (the example of dozens or 150 agents per user was cited). The company wants to enable large-scale agent usage for power users while preserving a good baseline free experience; model routing and auto-selection are proposed ways to reduce token costs and make pricing predictable. The implication: expect nuanced, usage-aware pricing rather than simple blanket subscriptions.
— Every · 2026-06-17 · guest: Kyle (GitHub) · [▶ 8:26](https://www.youtube.com/watch?v=OCEVqy8kl7Q&t=506) · `pi-OCEVqy8kl7Q-03`
related: [Being on the 'token path' is now the most important product attribute](growth-gtm-and-pricing.md#being-on-the-token-path-is-now-the-most-important-product-attribute) (same token-economics concern from the platform buyer's side — rate limits and tiers are the vendor response to the cost pressure token-path identifies) · [SaaS economics shift: users/agents bring models, preserving margins](#saas-economics-shift-usersagents-bring-models-preserving-margins) (Shipper on avoiding token bundling; GitHub on managing heavy agent usage — complementary pricing strategies at different levels of the stack)

### Shifting to outcome pricing: charging by video, not tokens
Higgsfield is moving from raw model/token billing toward outcome-based pricing and agentic workflows (e.g., their Supercomputer marketing agent), recognizing customers pay for repeatable results more than underlying model calls. Evidence: average customer spending is about $1,000/year and the company sees ACV rising as customers adopt higher-value cinematography and bulk creative workflows; they explicitly plan to charge by outcome/video for those agentic services. This matters because it transforms model commoditization into a differentiated service sale.
— SaaStr AI · 2026-07-08 · guest: Alex Mashrabov (co-founder and CEO, Higgsfield) · [▶ 21:46](https://www.youtube.com/watch?v=xlu4mKwDElY&t=1306) · `pi-xlu4mKwDElY-04`
related: [AI agents can replace costly humans and command far higher prices](agents-in-gtm-and-revenue-ops.md#ai-agents-can-replace-costly-humans-and-command-far-higher-prices) (same outcome-over-token pricing logic, applied to generative media rather than GTM agents)

### The Builder Pack removes cost barriers so individuals can experiment
Every argues the bundled credits and partner offers in the Builder Pack (OpenAI/Codex credits, model credits, hosting credits, etc.) make AI experimentation affordable for individuals and small teams who otherwise couldn't afford monthly model spend. They contrast an anecdote of an engineer hearing others spend $30k/month with the Builder Pack's one-month credits and overage allowances, saying that access to these credits materially accelerates experimentation and learning.
— Every · 2026-07-22 · guest: Yash (Every), Douglas (Every, Creative Director) · [▶ 22:25](https://www.youtube.com/watch?v=pogKlhNAEV8&t=1345) · `pi-pogKlhNAEV8-03`
related: [Spending on tokens at the frontier reveals capability and idea advantages (in Founders)](founders-and-fundraising.md#spending-on-tokens-at-the-frontier-reveals-capability-and-idea-advantages) (same let-people-spend-tokens-liberally-to-learn instinct, here packaged as a bundled product rather than an individual practice)

### Ratcheting API/data prices will drive customers off vendor platforms
Vendors responding to falling seat revenue by increasing API access fees risk accelerating customer migration: as agents create vastly more data, customers won't accept dramatically higher charges to use or extract their own data. The hosts argue this is a 'self-inflicted wound'—if platform vendors raise API costs while data volumes explode, customers will move data to cheaper stores or bypass vendor APIs entirely, creating synchronization and control problems for vendors.
— SaaStr AI · 2026-08-28 · guest: — · [▶ 12:36](https://www.youtube.com/watch?v=zw0ww0exUe8&t=756) · `pi-zw0ww0exUe8-04`
related: [Agent usage exposes vendor API and product weaknesses quickly](growth-gtm-and-pricing.md#agent-usage-exposes-vendor-api-and-product-weaknesses-quickly) (same vendor-self-sabotage pattern — Marketo's passive throttling vs. this insight's active price-hiking, both push customers to migrate) · [Agents lower UX and switching moats — they'll 'steal' customers from small vendors](growth-gtm-and-pricing.md#agents-lower-ux-and-switching-moats--theyll-steal-customers-from-small-vendors) (same customer-flight mechanism, now named as a pricing decision rather than a UX gap) · theme → [AI agents & applications](ai-agents-and-applications.md) (the same episode's system-of-record and data-cost insights, `pi-zw0ww0exUe8-01..02`)

### Four weighted buckets drive meaningful, actionable tiers
After iteration they reduced many candidate signals down to four core buckets—growth potential, AI maturity/velocity, engagement/executive visibility, and current account health—and used those to produce A–D tiers. The model produced a Tier A set of eight accounts they believe can grow 10x in 2–3 years, a Tier B of ~21 accounts on a longer horizon, Tier C as a critical juncture, and Tier D as low-priority or potential churn. Using these buckets made the tier assignments prescriptive enough to realign quotas and exec sponsorship.
— SaaStr AI · 2026-07-22 · guest: — · [▶ 21:17](https://www.youtube.com/watch?v=vJYXvblW4_g&t=1277) · `pi-vJYXvblW4_g-02`

### Unified CPQ and billing makes 'what you quote, you bill' automatic
New is presented as a single platform for CPQ and billing built on Salesforce objects, so quotes become orders and invoices without manual re-entry. James demos creating guided-selling playbooks, generating quotes inside Salesforce, closing an opportunity, and previewing the invoice and payment flow (including Stripe payments) in the same system. That matters because disconnected quoting and billing is the common root cause of invoice failures and wasted days rebuilding deals by hand.
— SaaStr AI · 2026-07-22 · guest: James Vicar (New) · [▶ 7:42](https://www.youtube.com/watch?v=sEFqpsSdMCk&t=462) · `pi-sEFqpsSdMCk-01`
related: [Agent automated finance reduced invoice creation time to seconds](ai-agents-and-applications.md#agent-automated-finance-reduced-invoice-creation-time-to-seconds) (same quote-to-cash automation goal, New's vendor-product version vs. Monaco's agent-built version)

### Flat seat pricing breaks as agent usage explodes — switch to credit pricing
Dust moved from seat-based (flat) pricing to a credit-based model because agent loops lengthened and token consumption rose dramatically, compressing margins under a flat fee. The founder explains customers will naturally use as much model compute as they're allowed, so per-use (credit) pricing is the straightforward way to preserve unit economics as AI usage scales. This is a practical, immediate lever product companies must change to avoid runaway cost growth as LLM-powered workloads proliferate.
— Y Combinator · 2026-07-23 · guest: — · [▶ 19:18](https://www.youtube.com/watch?v=DbBnd9PYob4&t=1158) · `pi-DbBnd9PYob4-03`
related: [Heavy agent usage will be managed with rate limits or usage-based tiers.](#heavy-agent-usage-will-be-managed-with-rate-limits-or-usage-based-tiers) (same usage-explosion-breaks-flat-pricing pattern, GitHub's platform-side version vs. Dust's product-side pivot)

### Mixed pricing: fixed platform fee + seats for core, consumption for alpha
They experimented with seat-only pricing (which produced heavy head-tail usage) and pure consumption (which caused signups that didn't engage), then segmented Lightfield's value into buckets: core CRM capture (platform/seat), pipeline generation (consumption), workflow automations (paid), and high-value intelligence/forecasting (paid). This hybrid aligned incentives so routine CRM work is predictable while truly value-creating, consumption-heavy features are billed by usage.
— a16z · 2026-09-16 · guest: Keith (Lightfield) · [▶ 32:34](https://www.youtube.com/watch?v=K5yGLO8c6T0&t=1954) · `pi-K5yGLO8c6T0-04`
related: theme → [Product discovery & strategy](product-discovery-and-strategy.md#design-schemaless-systems-intelligence--schema-for-onboarding) (same episode's product-design insights, `pi-K5yGLO8c6T0-01` · `pi-K5yGLO8c6T0-02` · `pi-K5yGLO8c6T0-03`)

### Usage-based and hybrid pricing are becoming essential for AI value capture
AI delivers highly variable value per user, so flat-seat or flat-fee models often misprice products; Stripe points to Replit pivoting to a hybrid model (subscriptions + credits) and notes about two-thirds of Forbes AI50 use some form of usage pricing. The recommended practice is to price in customers' units (tokens for devs, consumption for enterprises), surface consumption before billing, and sell credits to align perceived value and reduce billing surprise.
— SaaStr AI · 2026-09-23 · guest: Maya (Stripe) · [▶ video](https://www.youtube.com/watch?v=rQbsKwl2wvY) · `pi-rQbsKwl2wvY-04`
related: [Flat seat pricing breaks as agent usage explodes — switch to credit pricing](#flat-seat-pricing-breaks-as-agent-usage-explodes-switch-to-credit-pricing) (same usage-pricing-is-now-essential thesis, here Stripe's cross-portfolio data point rather than one vendor's pivot)

### Agent economics are expensive; sustainable paid models are possible but hard
David estimates ambitious consumer agents currently cost roughly $20 per user per day to operate, implying very high infrastructure and integration bills that pressure business models and run-rate economics. While flagship players may subsidize free offerings short term, there is room for narrow, high-value-paid agents ($100s–$1,000/month) that solve enough pain to justify price — particularly for niches where tailored expertise or proprietary data delivers outsized value. The takeaway: long-tail startups can succeed by targeting small cohorts with acute needs and clear ROI rather than chasing broad free adoption. _(inferred fit)_
— a16z · 2026-09-29 · guest: David (Assistant Bench) · [▶ 48:25](https://www.youtube.com/watch?v=3T5sij3spWw&t=2905) · `pi-3T5sij3spWw-05`

### Vendors charging for agent/API access will push buyers and agents to work around them
Suppliers such as Atlassian and Salesforce (and discussions at HubSpot) are introducing extra fees to agent access or API usage; Saster estimates that provider charges could add up to ~$240k/year for some high-API customers. Buyers and agency/agent teams respond in two predictable ways: throttle API calls to reduce cost or mirror/cache data in their own databases (Postgres backups) to avoid recurrent access fees—moves that erode vendor lock-in and make expensive gating a self-defeating strategy.
— SaaStr AI · 2026-10-02 · guest: — · [▶ video](https://www.youtube.com/watch?v=DnIp9DUFCBs) · `pi-DnIp9DUFCBs-02`

### Usage-based pricing scales with AI consumption; start with it early
Databricks attributes long-term growth to its consumption model (DBUs): as customer data and query volume grow, vendor usage and revenue grow in tandem, and that alignment is now critical with agent-driven workloads. Gabrisko advises finding the base unit of delivered value, avoiding mixing seat fees that block adoption, offering low-friction pay-as-you-go entry, and applying multipliers for add-on value—lessons reinforced by an example where removing per-user fees dramatically increased consumption.
— SaaStr AI · 2026-11-01 · guest: Ron Gabrisko (Databricks) · [▶ 28:56](https://www.youtube.com/watch?v=Pb9JiWvxikg&t=1736) · `pi-Pb9JiWvxikg-04`

### AI produces two skewed 'hockey sticks'—value and cost
Rather than just having uneven value across customers, AI makes both the value delivered and the cost incurred power-law distributed: a tiny fraction of users can create most of the value and most of the cost. The speaker cites cases where 1% of users caused 50–70% of AI cost and even a .1% cohort consumed 75% of cost, so companies can suddenly have customers who are massively unprofitable. This matters because pricing and operational guardrails must be rethought when cost is no longer flat and predictable.
— SaaStr AI · 2026-10-31 · guest: — · [▶ 3:06](https://www.youtube.com/watch?v=D-vmMW7Hd7g&t=186) · `pi-D-vmMW7Hd7g-01`
— also (same episode, restated): **Value and cost follow extreme power-law distributions** — Value across users is power-law distributed: one end client can be 30% of usage or infrastructure, and some customers will be thousands of times more valuable than others. The speaker describes seeing clients where a single end customer consumed a disproportionate share of users/infrastructure and where tiny percentages of users drove the majority of AI token cost. Recognizing this distribution is crucial because standard per-seat or flat pricing will either leave huge money on the table or expose you to catastrophic unprofitable customers. · [▶ 3:45](https://www.youtube.com/watch?v=D-vmMW7Hd7g&t=225) · `pi-D-vmMW7Hd7g-02`

### Flat pricing with spiky AI costs will make you lose money
If you charge flat fees while a small group of customers create spiky AI consumption, you can turn previously profitable products into loss-makers—one real example had a customer burning 380x token cost versus revenue. The transcript gives a one-million-user case where a thousand users were responsible for 75% of cost, forcing the business to either accept heavy losses or change pricing/controls. This explains why many companies must move beyond flat plans or add usage controls immediately when adding AI.
— SaaStr AI · 2026-10-31 · guest: — · [▶ 7:06](https://www.youtube.com/watch?v=D-vmMW7Hd7g&t=426) · `pi-D-vmMW7Hd7g-03`

### Introduce throttles and 'fair usage' gradually to control cost
Instead of immediately trying to monetize every extra token, implement guardrails: categorize users, define a kill point, and add graduated 'breaks' (throttles or delays) that slowly affect more users while you measure behavioral responses. The speaker describes the four observed reactions (click faster, reduce usage, churn, or upgrade) and reports clients improving gross margins by ~22% in weeks by 'boiling the frog'—moving throttles inward until cost coverage is acceptable. This tactic lets you control runaway costs with minimal impact to most users and time your monetization.
— SaaStr AI · 2026-10-31 · guest: — · [▶ 14:00](https://www.youtube.com/watch?v=D-vmMW7Hd7g&t=840) · `pi-D-vmMW7Hd7g-04`

### Experiment: give AI access free first, then monetize repeatable actions
The recommended path is to expose AI functionality without upfront charges (or via cost-plus) to learn how customers actually use it, then identify repeatable, high-value actions to convert into paid credits or consumption metrics. The speaker points to Figma’s approach—introduce AI, observe usage, then turn on credits and enforcement—as a case where free access revealed monetizable behaviors and accelerated growth. This staged approach avoids premature pricing errors and enables margin expansion later by replacing expensive frontier models with cheaper specialized models for defined tasks.
— SaaStr AI · 2026-10-31 · guest: — · [▶ 24:40](https://www.youtube.com/watch?v=D-vmMW7Hd7g&t=1480) · `pi-D-vmMW7Hd7g-05`

### No token-markup pricing passes model cost improvements to users.
Every's pricing includes 0% markup on model usage, so customers pay the same model costs Every incurs rather than an inflated per-token fee. Dan argues this alignment prevents the company from profiting off escalating usage and ensures model efficiency gains (cheaper, faster models) translate to customer savings. The practical effect is lower risk for teams experimenting with agent-driven workflows and an incentive for Every to recommend the most appropriate models rather than the most profitable.
— Every · 2026-10-11 · guest: — · [▶ 30:34](https://www.youtube.com/watch?v=qQTlYjSL1Rc&t=1834) · `pi-qQTlYjSL1Rc-05`

### Agents will rapidly route around vendors and API price walls
When an agent decides a vendor is inconvenient, opaque, or expensive it will pick alternatives in minutes — the hosts cite Zapmail and Resend as cases agents preferred and Buffer's free API as a routing example. The speaker warns that gating APIs or hiding pricing risks losing agentic buyers entirely: agents will split traffic or move work off a vendor if quotas or surprise charges appear. For vendors this means published pricing, open APIs, and agent‑friendly docs matter more than traditional human marketing.
— SaaStr AI · 2026-12-02 · guest: — · [▶ 31:54](https://www.youtube.com/watch?v=SVcgq0OogmU&t=1914) · `pi-SVcgq0OogmU-02`

### Plugins run on users' ChatGPT subscriptions, cutting developer token costs
When users operate your plugin inside their ChatGPT session, the model compute uses their subscription rather than your backend, so Magic Path paid '$0 tokens' for those model calls. That dramatically lowers unit economics and enables a cheaper monetization strategy (e.g., charging a small monthly fee for the surface) because the heavy AI compute is subsidized by the user's ChatGPT plan. This changes how you price and scale AI-enabled products compared with hosting all model usage yourself.
— Aakash Gupta · 2026-12-03 · guest: Pietro Schirano (Former Anthropic Engineer) · [▶ 14:27](https://www.youtube.com/watch?v=i4drpjZN1CI&t=867) · `pi-i4drpjZN1CI-03`

### Free trials and promo codes are dead for AI products
Because every request burns real LLM tokens, generous free tiers get farmed by fraudsters running expensive models for unrelated work, and promo codes given to partners get stolen and resold to Reddit resellers. Even requiring a credit card failed: abusers cycled stolen and prepaid cards and filed chargebacks. Vo shut off trials entirely, a real cost since they were a key source of PLG and enterprise leads, and says many companies are doing the same.
— How I AI · 2026-11-18 · guest: — · [▶ 5:39](https://www.youtube.com/watch?v=ZDpP7JXPlhc&t=339) · `pi-ZDpP7JXPlhc-01`

### Per-outcome AI pricing can beat traffic-based pricing despite sounding expensive
HubSpot's new inbound agent charges $0 for disqualified leads, $1 for partly qualified ones, and $10 for a fully qualified lead or booked meeting. Jason's first reaction was that this was a rip-off. Then Amelia ran SaaStr's numbers on Qualified, which it buys on a traffic-based contract at a $125K list price. Across about 8,000 conversations and 600 meetings, that works out to about $15 per conversation and about $500 per booked meeting, versus roughly $6K total at HubSpot's $10 rate. The catch is that if you have many small deals, $10 just to qualify a visitor may invert the math.
— SaaStr AI · 2026-12-09 · guest: — · [▶ 4:29](https://www.youtube.com/watch?v=KUAx4Gx2Jmo&t=269) · `pi-KUAx4Gx2Jmo-01`
related: [The pricing North Star: customers must feel each monthly bill is a deal](#the-pricing-north-star-customers-must-feel-each-monthly-bill-is-a-deal) · [Ads won't fund superintelligence; pay-per-outcome is the coming unlock](#ads-wont-fund-superintelligence-pay-per-outcome-is-the-coming-unlock)

### The pricing North Star: customers must feel each monthly bill is a deal
Monaco, a next-gen CRM, moved from a higher annual contract value to a lower one with many variable charges: per email, per connect, and most when it books a meeting. Jason found it far too complicated. Founder Sam Blond's counterpoint is that the line-item complexity doesn't matter if the total bill feels cheap, like a car service invoice that runs 11 pages but comes in at $500 instead of $2,000. Jason thinks 99% of vendors don't optimize for this, which is why SaaStr feels ripped off by many of them. He expects all AI pricing to be in flux again in 2027.
— SaaStr AI · 2026-12-09 · guest: — · [▶ 10:54](https://www.youtube.com/watch?v=KUAx4Gx2Jmo&t=654) · `pi-KUAx4Gx2Jmo-02`
related: [Per-outcome AI pricing can beat traffic-based pricing despite sounding expensive](#per-outcome-ai-pricing-can-beat-traffic-based-pricing-despite-sounding-expensive)

### Ads won't fund superintelligence; pay-per-outcome is the coming unlock
Salim sees a structural conflict: advertising monetizes attention, but AI agents exist to remove the need for human attention. Alex goes further, saying ad-funded superintelligence makes no sense when AIs will transact with each other and cut out consumers as middlemen. Dave expects labs will still collect huge fees from banks and insurers, because an AI's gentle recommendation steers consumers. Alex thinks the real 'Google pay-per-click moment' will be paying per outcome rather than per token, as labs are already testing with Moderna, and that this is what could support revenue targets around $30T a year.
— Peter H. Diamandis · 2026-12-09 · guest: — · [▶ 39:19](https://www.youtube.com/watch?v=HhUt9ioO5QU&t=2359) · `pi-HhUt9ioO5QU-03`
related: [Per-outcome AI pricing can beat traffic-based pricing despite sounding expensive](#per-outcome-ai-pricing-can-beat-traffic-based-pricing-despite-sounding-expensive)

## Related themes
- [Growth, GTM & pricing](growth-gtm-and-pricing.md) — parent theme; split off 2026-12-11. The rest of growth: distribution, outreach, early customers, open-model economics and GTM structure.
- [Agents in GTM & revenue operations](agents-in-gtm-and-revenue-ops.md) — sibling split from the same parent
- [Moats & Defensibility in the AI Era](moats-and-defensibility.md) — pricing power as a moat question

## Source episodes
- [SaaStr AI — It Took Us 1,600 Hours to Build 10K. Now it runs go-to-market, finance, and sales. (The Agents #20) (2026-12-09)](../episodes/2026/2026-12-09--saastr--it-took-us-1-600-hours-to-build-10k-now-it-runs-go.md)
- [Peter H. Diamandis — Tesla-SpaceX Deal Dies, OpenAI Stalls at $50B, & Dario: Pause AI Only If China Does | EP#320 (2026-12-09)](../episodes/2026/2026-12-09--diamandis--tesla-spacex-deal-dies-openai-stalls-at-50b-dario.md)
- [Aakash Gupta — How to Build & Monetize ChatGPT Plugins | Pietro Schirano | Former Anthropic Engineer (2026-12-03)](../episodes/2026/2026-12-03--aakash--how-to-build-monetize-chatgpt-plugins-pietro-schir.md)
- [SaaStr AI — The Agents Are Routing Around You. Here's What They Actually Pick. (The Agents #019) (2026-12-02)](../episodes/2026/2026-12-02--saastr--the-agents-are-routing-around-you-here-s-what-they.md)
- [How I AI — How I fight token fraud as an AI founder (2026-11-18)](../episodes/2026/2026-11-18--howiai--how-i-fight-token-fraud-as-an-ai-founder.md)
- [SaaStr AI — The AI-First Seller: How Databricks Rebuilt Its Sales DNA at $190B with CRO Ron Gabrisko (2026-11-01)](../episodes/2026/2026-11-01--saastr--the-ai-first-seller-how-databricks-rebuilt-its-sal.md)
- [SaaStr AI — How Clay, Figma, and Higgsfield Price AI, and How to (Finally) Get Your Pricing Right (2026-10-31)](../episodes/2026/2026-10-31--saastr--how-clay-figma-and-higgsfield-price-ai-and-how-to.md)
- [Every — Working With Agents in Slack (2026-10-11)](../episodes/2026/2026-10-11--every--working-with-agents-in-slack.md)
- [a16z — The Current State of Consumer AI (2026-10-05)](../episodes/2026/2026-10-05--a16z--the-current-state-of-consumer-ai.md)
- [SaaStr AI — Agent Pricing is Chaos. Here's What We're Seeing From the Buyer Side | The Agents #015 (2026-10-02)](../episodes/2026/2026-10-02--saastr--agent-pricing-is-chaos-here-s-what-we-re-seeing-fr.md)
- [a16z — What Would Make an AI Assistant Worth Paying For? (2026-09-29)](../episodes/2026/2026-09-29--a16z--what-would-make-an-ai-assistant-worth-paying-for.md)
- [SaaStr AI — 175% Growth, 120 Countries, Agents as Buyers: Stripe's CRO of AI on The New AI GTM Playbook (2026-09-23)](../episodes/2026/2026-09-23--saastr--stripes-cro-of-ai-on-the-new-gtm-playbook.md)
- [a16z — Why the Next Generation of Enterprise Software Looks Nothing Like Salesforce (2026-09-16)](../episodes/2026/2026-09-16--a16z--next-gen-enterprise-software-vs-salesforce.md)
- [SaaStr AI — Who Owns Your Data Now? Agents vs. Systems of Record on The Agents #013 (2026-08-28)](../episodes/2026/2026-08-28--saastr--who-owns-your-data-agents-vs-systems-of-record.md)
- [Y Combinator — The Model-Agnostic AI Platform Betting That No Single Lab Will Win (2026-07-23)](../episodes/2026/2026-07-23--yc--model-agnostic-ai-platform-no-lab-will-win.md)
- [SaaStr AI — SaaStr AI Day: Tiering our Entire Customer Base in Days, Not Weeks (2026-07-22)](../episodes/2026/2026-07-22--saastr--saastr-ai-day-tiering-customer-base.md)
- [SaaStr AI — SaaStr AI Day: How to Close Deals (and Collect Cash) Faster with Agentic RevOps (2026-07-22)](../episodes/2026/2026-07-22--saastr--saastr-ai-day-agentic-revops-close-deals.md)
- [Every — How Every's Team Used AI to Ship Its Biggest Launch Ever (2026-07-22)](../episodes/2026/2026-07-22--every--how-everys-team-used-ai-to-ship-biggest-launch.md)
- [SaaStr AI — $0 to $500M ARR in 13 Months. Inside Higgsfield's AI Growth with Alex Mashrabov, co-founder and CEO (2026-07-08)](../episodes/2026/2026-07-08--saastr--500m-arr-13-months-higgsfields-ai-growth.md)
- [Every — How GitHub Deals with 17 Million Pull Requests a Month (2026-06-17)](../episodes/2026/2026-06-17--every--how-github-deals-17-million-pull-requests-month.md)
- [Lenny's Podcast — The AI paradox: More automation, more humans, more work | Dan Shipper (2026-05-26)](../episodes/2026/2026-05-26--lenny--ai-paradox-more-automation-more-humans.md)
