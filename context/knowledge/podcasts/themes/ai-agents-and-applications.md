# AI agents & applications

_status: live theme — agent deployment in real products, integration patterns, where value lands_
_slug: ai-agents-and-applications_
_updated: 2026-12-11 · 173 insights from 100 episodes_

## The throughline
Two patterns dominate across the cluster. (1) Integration into existing workflows — not standalone tools — is where agent value lands: Anthropic threaded Claude across six sales systems (Clay/LeanData/Salesforce/Gong/Ironclad/Slack) creating a single-source morning brief, Legora moved from task assistance to proactive M&A diligence agents, Customer.io's Chiefy audits artifacts against canonical company docs, and Amazon's Alexa converts at 3.5× keyword search by becoming an embedded commerce platform. Codex/Co-work now reaches into WhatsApp and Google Calendar via computer-use connectors, turning a coding agent into an OS-level surface. (2) "Context is the moat" repeats at every scale: enterprises differentiate via proprietary connectors and historical data, developers gain leverage by treating prompts — not code — as the primary long-lived artifact, and consumer agents (Nicole's vetted-vendors Claude project) follow the same rule. Two structural facts bracket it: coding is LLMs' first clear product-market fit (Evans — explains why adoption is racing in software first), and some agents already perform employee-level work (Replit's 10K agent, SaaStr ops headcount from ~20 to ~2), crossing the threshold from experiment to production labor substitute. More recently, the pattern extends to org-boundary crossing: a context-rich agent absorbs both marketing and finance work simultaneously (better projections than siloed alternatives, by virtue of shared sales and event context), and proactively surfaces operational fixes humans overlook — recommending a Bill.com auto-reminder toggle the team had left unconfigured for years. The starkest structural shift: agents are becoming the primary counterparty in vendor renewals, evaluating software, setting API-first contract requirements, and negotiating pricing rather than executing a human's decision. AI-first site generators extend the substitution pattern into frontend creative production: Ploy's deterministic 'slurper' converts any legacy URL (including Wayback Machine snapshots) into a production-ready responsive site in ~75 seconds — work previously requiring a 3–5 person front-end team for a week or more — and doubles as an always-on GTM system via ~50 tool integrations (nightly SEO audits, lead surfacing, outreach drafts).

## Insights

### Sites let visitors use a site's connected plugins and only see their data
Sites support connected plugins so any visitor can interact with the integrations attached to that site, and the site surfaces only the visitor's own data. This design removes the need for users to provision API keys or manual integration steps—connections are authorized when a user logs in and the site fetches data for that user's team. It's important because it preserves data isolation while making third-party data sources (Slack, Notion, calendars) feel native in a shared site.
— How I AI · 2026-10-05 · guest: Kat (Product Manager, Sites) · [▶ video](https://www.youtube.com/watch?v=kz5Cpomk3HA) · `pi-kz5Cpomk3HA-01`

### A single shared Site can display different data per team
When you share a Site across teams, everyone sees the same pages and UX, but the content is populated from the connectors tied to their team, so each team gets its own dataset. Kat shows that if the Decider incident site is opened by another team, the site will query that team's Slack, Notion, or data warehouse and render their incidents, not OpenAI's. This lets organizations reuse one deployed UI while maintaining team-level isolation of sensitive data.
— How I AI · 2026-10-05 · guest: Kat (Product Manager, Sites) · [▶ video](https://www.youtube.com/watch?v=kz5Cpomk3HA) · `pi-kz5Cpomk3HA-02`

### Teams use Sites as internal, connector-backed incident dashboards
OpenAI's Decider team built a Sites-based incident management UI that aggregates Slack channels, Notion runbooks, calendar events and shows a detailed timeline and ownership for each incident. The Site opens the relevant runbooks from Notion and lists which team members and tools are involved, letting managers monitor progress without interrupting the responders. This demonstrates Sites' value for synchronous and asynchronous operations where visibility and minimal interruption matter.
— How I AI · 2026-10-05 · guest: Kat (Product Manager, Sites) · [▶ video](https://www.youtube.com/watch?v=kz5Cpomk3HA) · `pi-kz5Cpomk3HA-03`

### Sites are becoming deployable infrastructure that can host plugins
Beyond hosting pages, OpenAI announced Sites can host MCP plugins and serve as the runtime and distribution layer for apps built with Codex. Kat explains they moved from only generating files locally to providing publishing, storage (R2), and a database so Sites handle the last-mile deployment and hosting workloads. That makes Sites not just a front-end but a deployable platform for connectors, plugins, and small apps—reducing developer operational burden.
— How I AI · 2026-10-05 · guest: Kat (Product Manager, Sites) · [▶ 12:14](https://www.youtube.com/watch?v=kz5Cpomk3HA&t=734) · `pi-kz5Cpomk3HA-04`

### Computer-use (agentic) ability is the defining breakthrough
OpenAI's Brockman says the breakthrough is models that can directly use computers—keyboard, mouse, APIs and persistent context—so they can perform multi-step, real-world tasks without bespoke connectors. He argues that this shifts enormous amounts of routine human toil (e.g., clicking menus, filling forms, spreadsheet work) to models and enables novel workflows (people using agents to design houses, run simulations, or orchestrate thousands of agents), which in turn accelerates scientific discovery and entrepreneurship.
— a16z · 2026-09-14 · guest: Greg Brockman (OpenAI) · [▶ 21:47](https://www.youtube.com/watch?v=IJn8cagMW18&t=1307) · `pi-IJn8cagMW18-02`

### Figma MCP + bots automate repetitive production design work
John (SpaceX AI) demonstrates 'Figma Bro', a bot template that connects to Figma via an MCP and performs batch tasks—placing and scaling icons, applying brand styles, swapping images, and creating marketing tiles—based on screenshots and a short voice prompt. He used it while away from his desk (at the gym), had multiple iterations returned automatically, and saved the manual, tedious Figma edits that normally block fast delivery. The outcome: designers reclaim time for higher‑value craft while letting bots handle production polishing and asset variations.
— How I AI · 2026-09-14 · guest: John By (SpaceX AI) · [▶ 22:48](https://www.youtube.com/watch?v=zJEHbvT5_Yg&t=1368) · `pi-zJEHbvT5_Yg-02`

### Threading Claude across existing tools made a cohesive sales system
Instead of adding Claude as a separate tool, Anthropic embedded it into six core systems—Clay, LeanData, Salesforce, Gong, Ironclad, and Slack—so Claude becomes the narrative and data glue between them. Claude pulls historical context from Slack, Gmail, Gong transcripts and Docs to produce a single-source morning brief, draft proposals, and reconcile forecasts, which reduces context-switching and speeds AE productivity. The non-obvious payoff is coherence: tools already paid for work together to create a seamless customer journey rather than isolated automations.
— SaaStr AI · 2026-05-24 · guest: — · [▶ video](https://www.youtube.com/watch?v=ra0-ZvVApGk) · `pi-ra0-ZvVApGk-02`

### Encoding top reps' behaviors as AI 'stills' scales onboarding and performance
Anthropic analyzed their best AEs and converted repeatable practices into five daily 'stills' inside Claude—morning brief, call prep, customer follow-up, competitive intel, and create-an-asset—that every rep uses. New hires receive a sales plug-in (connectors + stills) instead of slow, deeply hand-held ramping, enabling reps to be productive faster and maintaining consistent best-practice execution. This matters because it turns tacit, high-skill behaviors into reproducible actions that preserve quality while absorbing rapid headcount growth.
— SaaStr AI · 2026-05-24 · guest: — · [▶ video](https://www.youtube.com/watch?v=ra0-ZvVApGk) · `pi-ra0-ZvVApGk-03`

### Slack as the front door with Claude automates ticket triage and routing
Anthropic made Slack the canonical intake channel for deal desk, legal, revops, billing and security, and used Claude to triage requests, resolve tickets via precedent, or escalate with full context. When a problem requires human attention, Claude compiles history from Salesforce, Gong, and email and assigns an actionable ticket so AEs can set expectations for customers. The result reduced the unhealthy DM/late-night chase culture and ensured governance functions could scale elastically with sales volume.
— SaaStr AI · 2026-05-24 · guest: — · [▶ video](https://www.youtube.com/watch?v=ra0-ZvVApGk) · `pi-ra0-ZvVApGk-04`

### Work will split into company agents and local agent work surfaces
Shipper predicts a bifurcation: (A) a company-level "super agent" people talk to (often via Slack) that handles wide, shared tasks, and (B) personal or team work happening on your machine inside a coding-agent surface like Codex or Claude Co-work. He points to examples — Shopify and Ramp adopting single company agents — and his own team's shift from a few internal products to six, with people doing most of their daily work inside Codex threads and an in-app browser. This matters because it defines where product teams must optimize (agent UX in Slack vs. rich in-app agent surfaces) and how collaboration and delegation will be structured.
— Lenny's Podcast · 2026-05-26 · guest: Dan Shipper · [▶ 11:35](https://www.youtube.com/watch?v=4D3hDmGhFhA&t=695) · `pi-4D3hDmGhFhA-01`
related: theme → [Growth, GTM & pricing](growth-gtm-and-pricing.md) (SaaS-for-agents, `pi-4D3hDmGhFhA-04`), theme → [Leadership, careers & teams](leadership-careers-and-teams.md) (the automation paradox)

### Agents are useful only if people care for and maintain them
In current practice Shipper says an agent requires a human 'gardener': someone who configures, monitors and iterates the agent so it keeps working — otherwise it breaks and users abandon it. He gives the pragmatic explanation: teams that tried personal agents found them fiddly, so many companies adopt one top-level agent maintained by a forward-deployed engineer; examples include Every's internal setup and model companies running managed agents. The non-obvious takeaway is that AI increases demand for new jobs (agent maintainers) rather than immediately eliminating labor.
— Lenny's Podcast · 2026-05-26 · guest: Dan Shipper · [▶ 14:50](https://www.youtube.com/watch?v=4D3hDmGhFhA&t=890) · `pi-4D3hDmGhFhA-02`
related: [AI 'forward-deployed engineer' replaces manual enterprise configuration](#ai-forward-deployed-engineer-replaces-manual-enterprise-configuration) · [Top AI labs are buying consultancies, not firing consultants (in Leadership)](leadership-careers-and-teams.md)

### Desktop coding agents (Codex/Co-work) will act like a new OS for work
Shipper describes Codex/Claude Co-work as an environment that can see your computer and browser, act inside apps, and 'watch' you work — turning many tasks (writing, research, email triage) into agent-assisted flows. He uses his own experience (in-app Codex threads, an in-app browser, and Inbox Zero for 10 days) to show how an agent that has access to your files and the web becomes the primary surface. That reverses the earlier idea of embedding AI in each SaaS app: instead, many SaaS products will be consumed inside agent surfaces, changing product design and integration priorities.
— Lenny's Podcast · 2026-05-26 · guest: Dan Shipper · [▶ 12:05](https://www.youtube.com/watch?v=4D3hDmGhFhA&t=725) · `pi-4D3hDmGhFhA-03`
related: [Codex agents can act on your desktop apps (e.g., WhatsApp + Calendar)](#codex-agents-can-act-on-your-desktop-apps-eg-whatsapp--calendar)

### AI 'forward-deployed engineer' replaces manual enterprise configuration
They identify the main enterprise bottleneck as the need for forward-deployed engineers (FDEs) who sit with customers to configure systems and iterate policies. Their roadmap is an AI agent that will join Slack/Google Meet, read notes and make policy/configuration changes automatically to drive KPIs like resolution rate. If it works, enterprises won't need many human FDEs, enabling faster scale and lower adoption friction.
— Y Combinator · 2026-05-30 · guest: — · [▶ 17:44](https://www.youtube.com/watch?v=2Ap1dnv-GXA&t=1064) · `pi-2Ap1dnv-GXA-05`
related: [Agents are useful only if people care for and maintain them](#agents-are-useful-only-if-people-care-for-and-maintain-them) · [Top AI labs are buying consultancies, not firing consultants (in Leadership)](leadership-careers-and-teams.md)

### GPT-5.5 achieved a step-change in coding: coding agents are becoming the workflow
On a new, harder benchmark (DeepSuite) that measures editing multi-file real-world code, GPT-5.5 scored ~70% (solving 7/10 tasks end-to-end) versus Claude Opus 4.7 at ~54%, with other models far behind — a cliff that matters because these tasks require modifying 600+ lines across files. That performance jump means coding agents move from assistant to producer, collapsing engineering cost and enabling rapid enterprise automation and a surge in solo founders; the hosts caution the benchmark will saturate fast but emphasize the practical shift: software becomes a commodity and domain expertise/taste becomes the moat.
— Peter H. Diamandis · 2026-05-31 · guest: Dave Blondon · [▶ 27:55](https://www.youtube.com/watch?v=dtuPovnf4XQ&t=1675) · `pi-dtuPovnf4XQ-03`
related: [Excels one-shot but fails the last 10% consistently (in Model reviews)](model-reviews-and-benchmarks.md#excels-one-shot-but-fails-the-last-10-consistently) · theme → [Founders & fundraising](founders-and-fundraising.md) (solopreneur boom)

### Prompts, not code, are becoming the primary product
Holtz argues that generated code is increasingly a disposable byproduct — "sawdust" — of specifying intent to models, because you can rerun prompts on newer models to get different implementations. He points to features like a "submit a prompt" experiment and compares malleable software to video-game modding: the skeleton stays the same while users customize behavior. This reframes developer work: invest more in prompt design and high-level contracts than in treating code as the single source of long-term truth.
— How I AI · 2026-06-05 · guest: Charlie Holtz · [▶ 14:57](https://www.youtube.com/watch?v=fQmlML9Lay4&t=897) · `pi-fQmlML9Lay4-01`

### Enterprise access to documents + newer agent capabilities enable proactive legal automation
With recent advances in model capabilities and the company's enterprise integrations, Legora moved from task-level assistance to proactive agents that can ingest data rooms, restructure file trees, run diligence queries, and execute multi-step workflows in parallel. This shifts lawyers' roles from micromanaging real-time outputs to giving higher-level instructions and reviewing agent work products — accelerating processes like M&A due diligence that used to take hours or days.
— Y Combinator · 2026-06-06 · guest: — · [▶ 18:34](https://www.youtube.com/watch?v=mjmswQurIU4&t=1114) · `pi-mjmswQurIU4-04`

### Proprietary context—not generic web knowledge—differentiates agents
An agent given only public web knowledge produces 'average' outputs; the multiplier comes from feeding it your own specs, historical data and live connectors (BigQuery, Notion, Slack). Verna shows this with a Lovable-built AI VP of Marketing demo: when you supply domain‑specific data and goals the agent generates bespoke, actionable plays that can be deployed immediately, so collecting and wiring up context is a competitive lever.
— SaaStr AI · 2026-06-06 · guest: Elena Verna · [▶ 29:37](https://www.youtube.com/watch?v=kdHU-jPxDHw&t=1777) · `pi-kdHU-jPxDHw-03`
related: theme → [Product discovery & strategy](product-discovery-and-strategy.md) (data/workflow as the durable moat)

### Frontier labs are carving out sensitive capabilities into restricted models
OpenAI launched 'Rosalind Biodefense' — a restricted offering giving trusted government and public‑health researchers specialized AI tools for outbreak detection and vaccine work — reflecting a broader trend of separating high-risk capabilities from public models. Panelists argue this shrinks the practical 'G' in AGI: advanced capacities with security implications (bio, cyber) are being built as guarded, fine‑tuned systems available only to vetted parties, which reduces general public access but may be necessary for national security and safety.
— Peter H. Diamandis · 2026-06-07 · guest: Dr. Don Mucalem · [▶ 13:57](https://www.youtube.com/watch?v=hyeoYsVl1No&t=837) · `pi-hyeoYsVl1No-03`

### Coding is the first clear product-market fit for LLMs
Evans notes agentic coding shifted earlier this year from 'useful' to transformative, with companies like Anthropic finding concrete wins by focusing on developer tooling and coding tasks. This early traction matters because software development both produces immediate productivity gains and surfaces concrete internal reorganizations — e.g., what junior engineers do — that other sectors haven't yet experienced. In short: code-first adoption explains why AI usage and economics are accelerating now, and why the software industry will be reshaped earlier than other verticals.
— a16z · 2026-06-11 · guest: Benedict Evans · [▶ 3:52](https://www.youtube.com/watch?v=ktl8mNiWqMM&t=232) · `pi-ktl8mNiWqMM-02`
related: [GPT-5.5 achieved a step-change in coding](#gpt-55-achieved-a-step-change-in-coding-coding-agents-are-becoming-the-workflow) (the benchmark side of Evans's macro framing) · theme → [Leadership, careers & teams](leadership-careers-and-teams.md) (the role consequences inside the same orgs)

### Some agents already perform employee-level work
Replit's 10K agent runs marketing campaigns, scrapes and consolidates social data, drafts highly personalized outreach (example: it found 137 missing VCs and sent a campaign to 331 investors with zero send failures). The host reports headcount drop (from ~20 to ~2) for SaaStr operations when agents handle repetitive tasks, showing these systems are not just experiments but production labor substitutes for many boring jobs. This matters because it demonstrates real productivity gains and a business case (faster, cheaper, always-on work) rather than theoretical capability.
— SaaStr AI · 2026-06-11 · guest: Amjad Masad (Replit) · [▶ 3:12](https://www.youtube.com/watch?v=RdalLtvn2-M&t=192) · `pi-RdalLtvn2-M-01`
related: theme → [Leadership, careers & teams](leadership-careers-and-teams.md) (deflationary effect on roles, `pi-RdalLtvn2-M-05`)

### Slack agents act as always‑on product radar and auditor
Rather than try to read every channel, Customer.io uses internal AI agents: a scanner that continuously scans dozens of Slack channels to surface conversations needing product attention, and 'Chiefy' which audits new artifacts against a corpus of canonical company docs to find discrepancies or stale content. These simple, always‑on agents help leaders stay close to the ground, find actionable threads, and keep the organization's living documentation in sync — scaling situational awareness without hiring more people.
— Aakash Gupta · 2026-06-11 · guest: Matthew (Customer.io) · [▶ 43:29](https://www.youtube.com/watch?v=yDeFGKaSoX8&t=2609) · `pi-yDeFGKaSoX8-04`
related: [Slack as the front door with Claude automates ticket triage and routing](#slack-as-the-front-door-with-claude-automates-ticket-triage-and-routing) (same Slack-as-substrate pattern, applied to internal product radar instead of customer intake)

### Training and daily iteration beat shiny tools; 'buy, don't build' mostly holds
Tools alone don't deliver—consistent daily training and iteration on agents is what produces reliable outputs that outperform humans. The speaker describes moving from a single siloed chatbot to 21 orchestrated agents that are continuously improved, and emphasizes that well-trained agents outperformed 95% of humans on customer success tasks. Practically, buy proven agent platforms when they meet your needs and only build custom agents for uniquely required workflows (e.g., their parking-pass automation).
— SaaStr AI · 2026-06-11 · guest: — · [▶ 32:08](https://www.youtube.com/watch?v=Pu4IERjQWaM&t=1928) · `pi-Pu4IERjQWaM-04`

### AI and voice are the next lever to remove access barriers and scale to a billion users
Meesho sees AI as a way to make commerce usable for people who can't read UI or are intimidated by apps: a voice agent (Wani) can let users browse, give addresses and OTPs, and transact without reading or typing. With 250 million annual buyers today, Vidit argues AI+voice reduce literacy, language and UI friction — making the leap from hundreds of millions to a billion realistic if Meesho builds these experiences first.
— Y Combinator · 2026-06-11 · guest: Vidit Aatrey (Meesho) · [▶ 25:09](https://www.youtube.com/watch?v=49L8lVe_PVo&t=1509) · `pi-49L8lVe_PVo-05`

### AI agents are already real customers on crypto rails
Coinbase reports agent-driven transactions have moved from millions to an order-of-magnitude larger scale: Armstrong corrected earlier numbers to roughly 100 million agent transactions and tens of millions of dollars in value as these agents open self-custodial wallets. Coinbase is productizing three modes — LLMs controlling personal accounts, in-app agent advisors, and autonomous agent accounts that sign up without KYC — meaning businesses should prepare for non-human customers. That matters because agents can do high-frequency, global microtransactions and create a new 'agentic economy' where stablecoins and on-chain rails are default payment and payroll mechanisms.
— Peter H. Diamandis · 2026-06-11 · guest: Brian Armstrong (Coinbase) · [▶ 21:05](https://www.youtube.com/watch?v=isd2y37j8v4&t=1265) · `pi-isd2y37j8v4-01`

### A single agent can effectively combine marketing and finance roles
Instead of building a separate finance agent, they embedded finance into their 10K AI VP marketing agent and hooked it to Stripe, QuickBooks and Brex; the agent immediately produced real-time forecasting, asked to start generating invoices, and surfaced accounts receivable issues. Because 10K already had sales and event context, it produced better projections and automation than a siloed finance agent would likely have. This shows agents with broad context can converge responsibilities that humans keep separate, improving cross-domain insights but changing org boundaries.
— SaaStr AI · 2026-06-16 · guest: — · [▶ 16:53](https://www.youtube.com/watch?v=t1jgk8BzE7Q&t=1013) · `pi-t1jgk8BzE7Q-02`
related: [Some agents already perform employee-level work](#some-agents-already-perform-employee-level-work) (same 10K agent, different angle: there it's about headcount replacement, here about cross-domain role convergence)

### Agents surface simple operational fixes humans miss
When the finance agent was connected to Bill.com it instantly recommended enabling auto reminders and escalation rules for overdue invoices — a toggle the team had never turned on despite years on the platform. By combining knowledge of the product (via the model) with the company's data, the agent recommended low-effort changes that improve collections and cash flow. Practical implication: agents don't only answer queries, they can proactively point out high-leverage, operational improvements.
— SaaStr AI · 2026-06-16 · guest: — · [▶ 26:18](https://www.youtube.com/watch?v=t1jgk8BzE7Q&t=1578) · `pi-t1jgk8BzE7Q-03`
— also: SaaStr AI · 2026-07-01 · guest: Sam Blonde (Monaco) · [▶ 8:44](https://www.youtube.com/watch?v=dF_RcN4BkQU&t=524) · `pi-dF_RcN4BkQU-02` (a second, independent agent/finance stack — Monaco's AIVP of finance — found the identical unused Bill.com auto-reminder toggle at a different company, corroborating this as a general pattern rather than a one-off)

### Agents will act as primary decision-makers in renewals
The team handed a renewal proposal to 10K and treated the agent as the decision maker: it evaluated the vendor, demanded API/headless features and recommended negotiating seat-based pricing to an API-user model. That flipped the renewal dynamic — the agent generated contract requirements and pricing asks that humans might not have pressed for. Vendors should expect agents to drive renewal conversations and to favor headless, API-first contracts or risk losing customers. The Snowflake marketing org adds an enterprise-at-scale example: replacing dashboards with agentic interfaces cut cost-per-opportunity ~30% in six months as teams moved from weekly reporting rituals to on-demand decisioning and real-time budget reallocation. At the personal tier, agents as productivity coaches (Baxter: reads email and Slack, flags recurring habits, checks follow-through) close the same loop — users accept critical feedback from agents more readily than from peers, reinforcing adoption.
— SaaStr AI · 2026-06-16 · guest: — · [▶ 58:30](https://www.youtube.com/watch?v=t1jgk8BzE7Q&t=3510) · `pi-t1jgk8BzE7Q-04`
related: [AI agents are already real customers on crypto rails](#ai-agents-are-already-real-customers-on-crypto-rails) (Armstrong's crypto-rails version of the same non-human-customer pattern; this is the enterprise-procurement version)

### Agents can become the system of record, displacing CRMs
Agents now do more than capture leads: they converse with customers, schedule work, track field visits, and can persist those interactions as authoritative records. The Podium–ServiceTitan example shows an agent platform effectively owning the customer lifecycle and provoking ServiceTitan to restrict data access; Podium had become "agentic" and generated substantial revenue before being cut off. This matters because when agents hold the interaction history, the traditional CRM loses its central role and vendors must rethink data ownership and integration policies.
— SaaStr AI · 2026-08-28 · guest: — · [▶ 3:31](https://www.youtube.com/watch?v=zw0ww0exUe8&t=211) · `pi-zw0ww0exUe8-01`
related: [Agents will act as primary decision-makers in renewals](#agents-will-act-as-primary-decision-makers-in-renewals) (same agents-reshape-the-vendor-relationship thread — that insight is agents as the buyer's negotiator, this one is agents as the seller's system of record) · [Headless products surface data/logic as the real product](#headless-products-surface-datalogic-as-the-real-product) (Podium's cutoff shows what's at stake when the interaction data itself, not just the UI, becomes the contested asset)

### Headless CRM plus agents automates hyper-personalized renewals at scale
By running Salesforce 'headless' and connecting agents to email, social APIs, event systems (Bisbo), and a deck generator (Gamma), the team built a renewal agent that assembles contracts, engagement history, social mentions, and email threads to produce custom renewal decks. That single agent produced ~30 tailored decks in days—work that previously would only be done for top-tier accounts—leading to higher engagement from smaller sponsors. The result shows agents can democratize high-quality, account-specific outreach without manual effort.
— SaaStr AI · 2026-08-28 · guest: — · [▶ 18:49](https://www.youtube.com/watch?v=zw0ww0exUe8&t=1129) · `pi-zw0ww0exUe8-03`
related: [Agents will act as primary decision-makers in renewals](#agents-will-act-as-primary-decision-makers-in-renewals) (same renewal-workflow thread, now the seller's automated-personalization side rather than the buyer's negotiation side) · theme → [Growth, GTM & pricing](growth-gtm-and-pricing.md) (the vendor-side price/access pressure this same episode's agents create, `pi-zw0ww0exUe8-04`)

### GitHub will provide controls, not impose a single PR governance standard.
Rather than forcing one workflow, GitHub focuses on offering building blocks so communities decide who can submit PRs, what proof of contribution is required, and how vouch systems operate. Executives point to examples like Mitchell Hashimoto's vouch system to show valid community-specific practices, and say GitHub will only 'lock in' a standard if the community converges on one. That approach keeps maintainers in control and avoids creating a universal gate that would break diverse open-source norms.
— Every · 2026-06-17 · guest: Kyle (GitHub) · [▶ 4:41](https://www.youtube.com/watch?v=OCEVqy8kl7Q&t=281) · `pi-OCEVqy8kl7Q-02`
related: [Agents are useful only if people care for and maintain them](#agents-are-useful-only-if-people-care-for-and-maintain-them) (maintainer-as-gardener at platform scale) · theme → [Agent engineering & production infra](agent-engineering-patterns.md) (GitHub's agentic-merge implementation, `pi-OCEVqy8kl7Q-01`)

### Traditional dashboards are becoming obsolete for operational decisions
Denise (Snowflake CMO) argues that dashboards create questions and meetings rather than answers; instead, marketers now use agentic interfaces to ask why things happened and get immediate, actionable explanations. At Snowflake this shift reduced cost-per-opportunity by about 30% over six months because teams can optimize spend and reallocate budget daily instead of waiting for post‑campaign analysis. The point matters because it changes how work is organized — from weekly reporting rituals to on-demand decisioning.
— SaaStr AI · 2026-06-18 · guest: Denise · [▶ 6:22](https://www.youtube.com/watch?v=SWFEtaWe2xU&t=382) · `pi-SWFEtaWe2xU-01`
related: [Threading Claude across existing tools made a cohesive sales system](#threading-claude-across-existing-tools-made-a-cohesive-sales-system) (Anthropic's version: thread AI across existing tools to create a unified decisioning layer; Snowflake's version: replace the dashboard layer entirely with agentic queries)

### Agentic access delivers real-time recommendations and budget optimization
By combining channels and letting agents interrogate unified data, the marketing team receives 'real time recommendations' that let them reallocate media spend and intervene across the funnel before a quarter ends. Denise contrasts this with the old model where problems were only visible at quarter‑end and too late to fix; now teams can project Q3/Q4 pipeline and act in time. That immediacy materially improves pipeline health and campaign ROI.
— SaaStr AI · 2026-06-18 · guest: Denise · [▶ 4:35](https://www.youtube.com/watch?v=SWFEtaWe2xU&t=275) · `pi-SWFEtaWe2xU-02`
related: [Agents surface simple operational fixes humans miss](#agents-surface-simple-operational-fixes-humans-miss) (same proactive-agent pattern — Bill.com auto-reminders vs. real-time budget reallocation; both catch what dashboards leave invisible)

### Ploy can automatically 'slurp' an old site and rebuild a modern, responsive site
Ploy visits an existing URL (including Wayback Machine snapshots), extracts content and component structure, and generates a refactored, responsive site with consistent design tokens and hover/CSS behaviors. The team calls this a deterministic "slurper" that creates a design system and site components in about a minute (they demo ~75 seconds) — work that would otherwise take a 3–5 person front-end team a week or more. That matters because it converts legacy assets and manual design work into instant, production-ready outputs and reduces time-to-market dramatically.
— Y Combinator · 2026-06-19 · guest: Bryant Chou (Ploy) · [▶ 4:22](https://www.youtube.com/watch?v=8OOuCnZB-4o&t=262) · `pi-8OOuCnZB-4o-01`
related: [AI-first site generators as always-on GTM systems (in Growth, GTM)](agents-in-gtm-and-revenue-ops.md#ploy-functions-as-a-company-brain-that-automates-seo-analytics-and-outreach) · theme → [Agent engineering & production infra](agent-engineering-patterns.md) (curation + guardrails as the quality layer behind Ploy's outputs, `pi-8OOuCnZB-4o-04`)

### Genie: a meta-agent that builds and evolves enterprise context automatically
Databricks' Genie Enterprise Context ingests queries, documents, transcripts and data to assemble and continuously refresh the glossary/semantic layer agents need to interpret questions correctly. Instead of static, stale documentation, Genie infers meanings like what 'fiscal quarter' or 'clouds' mean in a firm's context and evolves those definitions as usage changes, which is essential for agents to return correct, auditable answers across large organizations. This reduces manual semantic engineering and makes agents practical at scale.
— SaaStr AI · 2026-06-23 · guest: Arsalan (Databricks) · [▶ 10:24](https://www.youtube.com/watch?v=Gv6Eq0Q1O_U&t=624) · `pi-Gv6Eq0Q1O_U-03`
related: [Agents democratize analytics: from 5% experts to 95% self-serve users](#agents-democratize-analytics-from-5-experts-to-95-self-serve-users) · theme → [Agent engineering & production infra](agent-engineering-patterns.md) (Genie's live semantic-layer refresh is the same data-governance imperative as `pi-Gv6Eq0Q1O_U-02`)

### Agents democratize analytics: from 5% experts to 95% self-serve users
Before agents, only a small fraction (~5%) of employees could query data and produce insights; Databricks says Genie lets the other ~95% ask natural-language questions and get immediate answers. Real examples include store managers at a retailer querying inventory and restocking needs in meetings and changing decisions on the spot, replacing 'dashboard graveyards' and long BI turnaround cycles. The shift increases decision velocity and front-line ownership but also raises engagement and follow-up demand on data.
— SaaStr AI · 2026-06-23 · guest: Arsalan (Databricks) · [▶ 13:24](https://www.youtube.com/watch?v=Gv6Eq0Q1O_U&t=804) · `pi-Gv6Eq0Q1O_U-04`
related: [Dashboards generate questions, not answers; agents flip the model](#dashboards-generate-questions-not-answers-agents-flip-the-model) (Snowflake's Denise: dashboards create questions; Databricks: agents replace 'dashboard graveyards' — same claim from competing vendors)

### Autonomous agents could pursue nebulous goals and self‑direct research
The guest argues that agents — systems given broad goals and tool access — can operate autonomously and choose tasks internally, so you could conceivably tell an agent to 'win a Fields Medal' or 'solve frontier math' and have it search for problems and methods itself. That blurs the line between human-assigned tasks and independent exploration and is central to concerns about AI replacing human initiative. Whether and how fast this becomes common depends on product choices (do we want delegation/autonomy?) and technical work on agents, but it's a realistic pathway to more independent AI.
— Every · 2026-06-24 · guest: Edwin · [▶ 11:26](https://www.youtube.com/watch?v=omX6wrLuX08&t=686) · `pi-omX6wrLuX08-03`
related: [Agents could replace FDEs within a realistic horizon](#agents-could-replace-fdes-within-a-realistic-horizon) (same autonomy arc — self-directed research is the hardest form of what Legora's FDE-replacement roadmap is approaching) · theme → [Tech frontier & abundance](tech-frontier-and-abundance.md) (AGI/Fields-Medal framing connects to the frontier-capability cluster)

### A company OS stores workflows as GitHub-style 'skill' files
Laurel maps every function and its repeatable activities into a folder/file structure (playbooks → skill files) that can be uploaded to LLMs like Claude. Those skill files act as canonical knowledge — the same briefing, email templates, and task procedures are then surfaced to employees in-context (calendar, Slack), which enforces consistency and speeds onboarding. The non-obvious payoff is that the OS is not a dashboard but a living repo of executable skills that drive daily work.
— Aakash Gupta · 2026-06-24 · guest: JZ (Laurel) · [▶ 3:01](https://www.youtube.com/watch?v=qsDX0PMKcaE&t=181) · `pi-qsDX0PMKcaE-01`
related: theme → [Agent engineering & production infra](agent-engineering-patterns.md) (mega-agent routing architecture, `pi-qsDX0PMKcaE-02`) · theme → [Leadership, careers & teams](leadership-careers-and-teams.md) (democratizing 1% AI workflows, `pi-qsDX0PMKcaE-03`)

### Agent automated finance reduced invoice creation time to seconds
Hooking a single agent (their AIVP of finance) into Bill.com, Salesforce, QuickBooks and Brex cut a process that used to take up to a day down to under 30 seconds. The agent reads the signed contract, flips the deal stage in Salesforce, creates and attaches invoices in Bill.com and triggers collection workflows automatically — giving immediate, measurable speed and removing human lag on critical cash collection. That speed matters because startups suffered six‑figure collection shortfalls and needed automation to avoid awkward, late payment follow‑ups and write‑offs.
— SaaStr AI · 2026-07-01 · guest: Sam Blonde (Monaco) · [▶ 5:04](https://www.youtube.com/watch?v=dF_RcN4BkQU&t=304) · `pi-dF_RcN4BkQU-01`
related: [A single agent can effectively combine marketing and finance roles](#a-single-agent-can-effectively-combine-marketing-and-finance-roles) (same cross-org-context pattern — a finance-integrated agent producing outcomes a siloed tool couldn't)

### Agents become daily collaborators, adding features and workflows
The finance agent didn't just run canned scripts — after being given commission rules it took ~30 minutes to implement a commissions calculation step and suggested replacing or consolidating tools like Panda for contract generation. Agents can therefore invent new, practical automations once integrated into a company's data plane, becoming a collaborator that proposes and executes improvements rather than a one‑off helper. That changes vendor choices: teams may prefer a single agentic platform that can extend into CPQ, contracts and ride‑along note‑taking, rather than many brittle point tools.
— SaaStr AI · 2026-07-01 · guest: Sam Blonde (Monaco) · [▶ 24:01](https://www.youtube.com/watch?v=dF_RcN4BkQU&t=1441) · `pi-dF_RcN4BkQU-05`
related: [Training and daily iteration beat shiny tools; 'buy, don't build' mostly holds](#training-and-daily-iteration-beat-shiny-tools-buy-dont-build-mostly-holds) (same daily-collaborator pattern — continuous iteration is what turns a helper into a collaborator) · theme → [Growth, GTM & pricing](growth-gtm-and-pricing.md) (the outbound/GTM half of the same Monaco episode, `pi-dF_RcN4BkQU-04`)

### Autonomous agents unlock small businesses that handle messy, heterogeneous physical data
Concrete examples: an automated 'power buyer' for trading cards (Merlion Games) that crawls PSA numbers and eBay listings, and a book-cataloging use where Gemini identified 600 books from photos. These are tasks that were previously impossible to scale with classic software because the inputs are varied (images, listings, inconsistent records), but LLMs plus browser/agent tooling can extract, normalize, and act on that data. The result is new cash-generating workflows (inventory-based buying, pricing at trade shows) that amplify a single operator's capacity.
— How I AI · 2026-07-06 · guest: Fana Hova (Kernel) · [▶ 22:19](https://www.youtube.com/watch?v=KtmaWUVdnx4&t=1339) · `pi-KtmaWUVdnx4-05`
related: (inferred fit) [AI and voice are the next lever to remove access barriers and scale to a billion users](#ai-and-voice-are-the-next-lever-to-remove-access-barriers-and-scale-to-a-billion-users) (same "AI extends value to previously unscalable, messy real-world contexts" pattern)

### Headless products surface data/logic as the real product
Recent announcements like Salesforce's 'headless 360' are largely rebrands of existing APIs, but they signal a shift: the valuable asset is the underlying data and business logic, not the human-facing UI. That matters because agents (chatbots, Slackbots, MCPs) will access systems via APIs or messaging rather than clicking through screens, so vendors need to expose reliable programmatic access while preserving business rules. Notion's headless move is a clearer example because its users are more likely to build agentic workflows themselves.
— a16z · 2026-07-07 · guest: Sema, Stephen · [▶ 2:59](https://www.youtube.com/watch?v=Mxs4erDxOEE&t=179) · `pi-Mxs4erDxOEE-01`
related: theme → [Agent engineering & production infra](agent-engineering-patterns.md) (headless composable surfaces as the infra requirement, `pi-A_8nO0iacJ8-02`) · theme → [Growth, GTM & pricing](growth-gtm-and-pricing.md) (headless CRM access as the GTM outcome, `pi-whJjXOkZ4hQ-04`) · [No-code tools must expose 'headless' APIs for agents to act](#no-code-tools-must-expose-headless-apis-for-agents-to-act) (Zapier's Foster makes the same headless-surface argument as an explicit strategic bet for a no-code platform)

### Agents require external context and exception handling beyond records
CRMs and ERPs often lack the informal rules and edge-case policies in humans' heads—region-specific responses, permission exceptions, and ad hoc SOPs—that agents must observe to act correctly. The panel argues this context graph (exception logic, permission rules, and nuance) is what agents need to act autonomously; capturing it requires instrumenting conversations, voice agents, or observing human workflows over time. That data exhaust is slower and messier than API reads, so trust and incremental evidence accumulation matter for adoption.
— a16z · 2026-07-07 · guest: Sema, Stephen · [▶ 29:23](https://www.youtube.com/watch?v=Mxs4erDxOEE&t=1763) · `pi-Mxs4erDxOEE-04`
related: [Proprietary context—not generic web knowledge—differentiates agents](#proprietary-contextnot-generic-web-knowledgedifferentiates-agents) (same context-is-moat rule — this insight specifies what the context actually is: edge cases, exceptions, and permission rules, not just historical data)

### Chat/SMS is a superior, low‑friction interface for SMB automation
Hands‑on experience with OpenClaw/Telegram convinced the Gusto team that conversation is often a better UI than a full web app—users can trigger workflows and approve results by SMS or Slack. Early users repeatedly told them the ability to run payroll or approvals from a text message was transformative because it fits into existing weekly routines and lowers friction. Gusto launched Co‑founder to 500 customers and saw enthusiastic uptake driven by the simplicity of text‑first interactions.
— Y Combinator · 2026-07-08 · guest: Eddie (Gusto) · [▶ 5:32](https://www.youtube.com/watch?v=xpeRVyFFy_Q&t=332) · `pi-xpeRVyFFy_Q-03`
related: [Slack as the front door with Claude automates ticket triage and routing](#slack-as-the-front-door-with-claude-automates-ticket-triage-and-routing) (same chat-as-primary-surface pattern — Anthropic's version routes internal tickets, Gusto's routes SMB payroll actions)

### Co‑founder can proactively surface financial opportunities like credits
Beyond automating recurring tasks, Co‑founder is designed to proactively identify opportunities—compliance items or tax credits—based on customer data and then prepare the necessary forms for approval. Eddie gives a concrete example: Gusto identified $50,000 in R&D tax credits for a company called Cabana Pools, and could auto‑file with owner confirmation. That capability reframes the product from an automation tool into an active business partner that drives measurable financial upside.
— Y Combinator · 2026-07-08 · guest: Eddie (Gusto) · [▶ 18:25](https://www.youtube.com/watch?v=xpeRVyFFy_Q&t=1105) · `pi-xpeRVyFFy_Q-05`
related: [Agents surface simple operational fixes humans miss](#agents-surface-simple-operational-fixes-humans-miss) (same proactive-discovery pattern — Bill.com auto-reminders vs. Gusto's tax-credit discovery, both agents finding value humans left on the table)

### Building with LLMs today is 'mega dorky' and needs better interfaces
A writer characterizes current LLM-driven development as exceptionally technical and awkward—requiring knowledge of DigitalOcean, Cloudflare workers, modular refactors, and opaque prompts—so only 'dorks' can productively assemble these systems right now. While he expects abstraction and nicer UI/UX to arrive, today the friction means early adopters must be technically deep and tolerate messy tooling. That explains why we see a small group iterating fast and why broader democratization will depend on better, higher-level interfaces.
— Every · 2026-07-08 · guest: Greg · [▶ 35:41](https://www.youtube.com/watch?v=7ND0lQmLJlA&t=2141) · `pi-7ND0lQmLJlA-04`

### LLMs can make opaque embedding recommenders human‑legible ('see your algorithm') (inferred fit)
Mosseri describes how embeddings create huge, unreadable vectors that correlate with interests, and explains that LLMs can now translate those regions of embedding space into English labels — e.g., a cluster might be described as "deep pourover coffee snobbery." He says Instagram is experimenting with letting users "see your algorithm" and adjust topics surfaced in their feed, giving people agency over personalization rather than assuming the system knows semantically what they want. That matters because it turns black‑box recommenders into adjustable interfaces and helps rebuild trust by exposing why content is shown.
— Lenny's Podcast · 2026-07-09 · guest: Adam Mosseri (Instagram/Meta) · [▶ 36:18](https://www.youtube.com/watch?v=yQ_EWmtfWvQ&t=2178) · `pi-yQ_EWmtfWvQ-04`
related: (inferred fit) [Proprietary context—not generic web knowledge—differentiates agents](#proprietary-contextnot-generic-web-knowledgedifferentiates-agents) (both feed models internal/user data to make outputs more useful and trustworthy — here the trust lever is legibility rather than context depth)

### Make separate 'human' and 'machine' versions of sites for agents
Design a human-facing site and a distilled machine-readable markdown version so agents can ingest only the exact content they need; Paxel includes a markdown copy and a copy-to-clipboard affordance so an agent or developer can drop the page into an LLM environment. Agents don't need visuals but they need precise, sanitized text (and warnings like 'do not run commands'), so this split both improves agent reliability and accelerates agent-driven workflows such as automated QA, summarization, or generation. It reframes design as a dual exercise—visual craft for people and semantic clarity for models.
— Y Combinator · 2026-07-10 · guest: Ev · [▶ 7:12](https://www.youtube.com/watch?v=VbqaL_eHhKY&t=432) · `pi-VbqaL_eHhKY-03`
related: [Headless products surface data/logic as the real product](#headless-products-surface-datalogic-as-the-real-product) (same "expose a clean machine-readable surface" instinct — there it's a rebranded API, here it's a literal dual-version site)

### Human and agent must co‑exist in the same app for serious work
Pedregal argues that for important, multi-step tasks the right interface is an app where a human and their agent are 'in the loop' together rather than treating AI as a separate single-player assistant. He gives concrete examples: Codex-native apps with an in-app browser that let the agent open sites, interact with UIs, and iterate alongside the user (he recounts having the agent handle his ISP change end‑to‑end). That shared surface is what enables richer collaboration and faster, less error-prone workflows than purely async Slack bots or isolated prompts.
— Every · 2026-07-15 · guest: Chris Pedregal (Granola) · [▶ 20:37](https://www.youtube.com/watch?v=uzYLYlaGAZA&t=1237) · `pi-uzYLYlaGAZA-01`
related: [Desktop coding agents (Codex/Co-work) will act like a new OS for work](#desktop-coding-agents-codexco-work-will-act-like-a-new-os-for-work) (same in-app-browser, agent-in-the-loop pattern) · [Codex agents can act on your desktop apps (e.g., WhatsApp + Calendar)](#codex-agents-can-act-on-your-desktop-apps-eg-whatsapp--calendar)

### Granola's differentiator is meeting context exposed via APIs
Pedregal believes Granola should be the best source of meeting-adjacent context and make that context widely available so other agents and platforms can use it. He argues the hard value lies in being 5x better on a narrow set of meeting problems (pre-meeting briefs, follow-ups, curated context) and then exposing that structured context through MCPs/APIs so Codexes or personal agents can compose it into workflows. Examples include users feeding Granola context into microsites or pulling structured data into their agents to automate post-meeting actions.
— Every · 2026-07-15 · guest: Chris Pedregal (Granola) · [▶ 38:40](https://www.youtube.com/watch?v=uzYLYlaGAZA&t=2320) · `pi-uzYLYlaGAZA-04`
related: [Headless products surface data/logic as the real product](#headless-products-surface-datalogic-as-the-real-product) (same expose-context-via-API pattern) · [Proprietary context—not generic web knowledge—differentiates agents](#proprietary-contextnot-generic-web-knowledgedifferentiates-agents)

### Agents talking over MCP can become an orchestration and product VP
By connecting Claude (Anthropic) to Replet via the MCP connector, the team turned Claude into an 'AI VP of product' that riffs on ideas, debates bugs with Replet, shares code, and drives feature design. That combination gave the author a higher-fidelity product partner that expanded his daily productive time from a self-imposed 15 minutes to many hours because the agents could explore, argue, and finish work autonomously. This matters because it turns models into continuous, goal-seeking collaborators that orchestrate other agents and external systems instead of just answering prompts.
— SaaStr AI · 2026-07-17 · guest: — · [▶ 4:15](https://www.youtube.com/watch?v=utdNZItYwMA&t=255) · `pi-utdNZItYwMA-01`
related: [A single agent can effectively combine marketing and finance roles](#a-single-agent-can-effectively-combine-marketing-and-finance-roles) (same 10K/Replet agent lineage, now framed as a product-design partner)

### An agent replaced a $10K/year events vendor and rebuilt the site in an hour
The Replet agent inspected the old Squarespace/HeySummit setup, recommended rebuilding the registration flow in-house, and executed the rebuild automatically — removing the need for the $10K/year HeySummit plan. The host reports the agent moved the registration/Zoom integration and registration flows in roughly an hour and made the third-party vendor redundant; that consolidation is an example of how agents can cut recurring vendor spend and implementation friction. For event and niche SaaS vendors, this shows how easily a well-connected agent can eliminate low-value vendor relationships.
— SaaStr AI · 2026-07-17 · guest: — · [▶ 40:21](https://www.youtube.com/watch?v=utdNZItYwMA&t=2421) · `pi-utdNZItYwMA-02`
related: [Ploy can automatically 'slurp' an old site and rebuild a modern, responsive site](#ploy-can-automatically-slurp-an-old-site-and-rebuild-a-modern-responsive-site) (same pattern — an agent eliminates a legacy vendor's site/UX moat in under an hour)

### An agent migrated 300 campaigns and years of marketing data for about $14
Faced with a previously quoted one-year, $100K migration from Marketo to Salesforce Marketing Cloud, the team's 10K agent analyzed both platforms and force-ranked ~300 campaigns worth moving, then executed the transfer in about an hour. The migration run cost roughly $14 on the Replet bill, demonstrating an 'LLM lift' where the heavy, error-prone human data-mapping work is automated cheaply and quickly. This undermines traditional migration moats and shows that previously prohibitive transitions can become practical and low-cost.
— SaaStr AI · 2026-07-17 · guest: — · [▶ 28:13](https://www.youtube.com/watch?v=utdNZItYwMA&t=1693) · `pi-utdNZItYwMA-03`
related: [LLMs slash migration time and cost—enterprise migrations can take 30 days (in Growth, GTM)](growth-gtm-and-pricing.md#llms-slash-migration-time-and-costenterprise-migrations-can-take-30-days) (same cost-collapse pattern, here at a $14/hour extreme)

### Agents reconcile complex financials and solve problems humans couldn't for years
By giving the agents access to financial systems (QuickBooks, Brex), pension documents, and the host's email threads, Claude and Replet's finance agent (10K) reconciled transaction history and produced a concrete recommendation about a long-standing, opaque pension issue that had frustrated humans for five years. The agents combined structured system data with unstructured email context much faster than human teams had managed, illustrating how agent collaboration short-circuits institutional knowledge gaps. That makes agents valuable not only for execution but for diagnosing and advising on complex, cross-system business problems.
— SaaStr AI · 2026-07-17 · guest: — · [▶ 8:23](https://www.youtube.com/watch?v=utdNZItYwMA&t=503) · `pi-utdNZItYwMA-04`
related: [A single agent can effectively combine marketing and finance roles](#a-single-agent-can-effectively-combine-marketing-and-finance-roles) (same cross-domain-context pattern, a new instance five weeks later — pension reconciliation vs. real-time forecasting)

### Codex functions as an operating system for knowledge work
OpenAI staff describe Codex as the central workspace that runs their day-to-day non-coding tasks—email, Slack triage, document drafting and more—by connecting to apps and learning user preferences. One engineer says Codex "runs basically everything" for them, and they've effectively delegated months of email to it with only light edits. That framing matters because it shifts expectations from occasional assistance to continuous, orchestrated automation across a user's workflows.
— Every · 2026-07-21 · guest: Kyle Cobber (OpenAI) · [▶ 13:20](https://www.youtube.com/watch?v=B9N0P5-R4m0&t=800) · `pi-B9N0P5-R4m0-01`
related: [Desktop coding agents (Codex/Co-work) will act like a new OS for work](#desktop-coding-agents-codexco-work-will-act-like-a-new-os-for-work) (Shipper's prediction; an OpenAI engineer's own daily use is the practitioner corroboration two months later)

### Agents become the product's new power users from day one
Klaviyo treats agents as immediate 'power users' that can perform complex marketing tasks on behalf of novices, effectively shifting the distribution of user skill to the right. With 200,000 customers, their composer agent can propose, predict outcomes, and even execute campaigns so that merchants who previously had only an hour or two a week can get advanced results without deep product training. That matters because it reduces manual onboarding costs and unlocks value for the long tail of small businesses who can't afford specialists.
— SaaStr AI · 2026-08-14 · guest: Andrew Bialecki (Klaviyo) · [▶ 20:47](https://www.youtube.com/watch?v=hdZY2T8o4M4&t=1247) · `pi-hdZY2T8o4M4-01`
related: [Some agents already perform employee-level work](#some-agents-already-perform-employee-level-work) (same production-labor-substitute pattern, here shifting the skill floor for SMB marketers rather than replacing internal ops headcount)

### Agents expose product gaps and force companies to build agent-friendly APIs
When agents try to optimize outcomes they quickly surface missing functionality or brittle interfaces — e.g., Klaviyo's composer agent requested AMP-style editing APIs to create interactive emails and asked for better experimentation primitives. Because agents can cheaply run many micro-tests (1% audience experiments) they both accelerate experimentation and reveal which APIs must be added for scale. The practical implication: invest in headless, API-first interfaces now or agents will demand—and enable—those capabilities anyway.
— SaaStr AI · 2026-08-14 · guest: Andrew Bialecki (Klaviyo) · [▶ 22:33](https://www.youtube.com/watch?v=hdZY2T8o4M4&t=1353) · `pi-hdZY2T8o4M4-05`
related: [Headless products surface data/logic as the real product](#headless-products-surface-datalogic-as-the-real-product) (same expose-a-clean-programmatic-surface instinct, here demanded by the agent itself rather than anticipated by the vendor)

### Codex can reconstruct interactive demos by inspecting video frames
In one example, the model inspected a product video via the Chrome extension, captured frames, inferred the UI interactions, and rebuilt interactive HTML visualizations automatically for documentation. The team used that capability to generate playable demos from a blog-post draft without manual front-end coding, showing the model's ability to map visual input to functional UI artifacts. That capability short-circuits labor-intensive documentation and prototyping work that normally requires many back-and-forths.
— Every · 2026-07-21 · guest: Kyle Cobber (OpenAI) · [▶ 8:50](https://www.youtube.com/watch?v=B9N0P5-R4m0&t=530) · `pi-B9N0P5-R4m0-04`

### Letting Codex control the browser replaces many tedious web chores
Granting browser/computer access (via @browser, @chrome, or @computer) lets Codex carry out everyday tasks like triaging LinkedIn messages, curating and adding items to shopping carts, filling long forms, or even controlling a mirrored iPhone to update routers and SSH into home machines. The host shows practical examples: the agent populated a Free People cart with 10 medium items totaling $352 pre-tax, triaged unread LinkedIn messages and drafted replies, and used iPhone mirroring to adjust Wi‑Fi settings remotely. The tradeoff is occasional human verification—agents can pick inappropriate items or interpret UI states incorrectly—so a light human-in-the-loop is still recommended.
— How I AI · 2026-07-22 · guest: — · [▶ 2:54](https://www.youtube.com/watch?v=lk63Sl-LRKE&t=174) · `pi-lk63Sl-LRKE-03`
related: [Connecting Claude to your email automates returns and increases refund success](#connecting-claude-to-your-email-automates-returns-and-increases-refund-success) (same connector-into-personal-tools pattern, applied to shopping/messaging rather than admin/refunds)

### Full replacement is overrated; human+AI augmentation scales fastest
Many vendors aim to fully automate support, but the fastest-growing companies build products that augment humans instead of replacing them. The speaker points to examples across coding, healthcare, and legal where human-in-the-loop workflows remain dominant, and notes a concrete B2B case where a 50% ticket deflection didn't reduce headcount because the remaining tickets required human context and escalations. That pattern implies product and go-to-market advantage for augmentation-focused tools versus pure autonomous agents.
— SaaStr AI · 2026-07-22 · guest: — · [▶ 3:17](https://www.youtube.com/watch?v=zRxRZ-YTPCc&t=197) · `pi-zRxRZ-YTPCc-01`
— also: SaaStr AI · 2026-07-22 · guest: Adith (Pylon) · [▶ 3:00](https://www.youtube.com/watch?v=pLiXv3_wvCw&t=180) · `pi-pLiXv3_wvCw-01` (a duplicate capture of the same talk under a second videoId — corroborating attribution, adds the Cursor/Harvey examples)
— also: SaaStr AI · 2026-08-03 · guest: Amit (Pylon) · [▶ 2:59](https://www.youtube.com/watch?v=1cdaf3tM4cQ&t=179) · `pi-1cdaf3tM4cQ-01` (a third capture of the same talk under a third videoId — corroborating attribution, adds the 5,000-person/1,000-support-staff sizing detail)
related: [Training and daily iteration beat shiny tools; 'buy, don't build' mostly holds](#training-and-daily-iteration-beat-shiny-tools-buy-dont-build-mostly-holds) (same augmentation-over-replacement instinct, applied to customer success rather than support)

### Agentic support yields measurable operational gains for customers
Early Pylon customers report concrete metrics: one client saw 70% fewer escalations within about a month, and another saw a 64.5% faster time-to-first-response, translating to better customer experience and less engineering overhead. These numbers support the claim that orchestration + background investigation not only speeds replies but also materially reduces the frequency of costly escalations and helps teams support growth without hiring proportionally.
— SaaStr AI · 2026-07-22 · guest: — · [▶ 19:56](https://www.youtube.com/watch?v=zRxRZ-YTPCc&t=1196) · `pi-zRxRZ-YTPCc-03`
— also: SaaStr AI · 2026-07-22 · guest: Adith (Pylon) · [▶ 9:55](https://www.youtube.com/watch?v=pLiXv3_wvCw&t=595) · `pi-pLiXv3_wvCw-03` (a duplicate capture of the same talk under a second videoId — corroborating attribution, same 70%/64.5% figures)
— also: SaaStr AI · 2026-08-03 · guest: Amit (Pylon) · [▶ 19:40](https://www.youtube.com/watch?v=1cdaf3tM4cQ&t=1180) · `pi-1cdaf3tM4cQ-04` (a third capture of the same talk under a third videoId — corroborating attribution, same 70%/64.5% figures)
related: [A lead-qualification agent replaced a 10-person SDR team for $5,000/year (in Growth, GTM)](agents-in-gtm-and-revenue-ops.md#a-lead-qualification-agent-replaced-a-10-person-sdr-team-for-5000year) (same scale-without-headcount pattern, support vs. sales)

### Specialized agents are consolidating into fewer multifunctional agents
Instead of maintaining dozens of narrowly focused agents, the team has been rolling functionality into a central agent called 10K that started as a dashboard and became an AI VP of marketing, then finance and revops. Consolidation reduced cross-platform friction, let one agent own end-to-end workflows (campaigns, forecasting, commisions) and cut the cognitive load of logging into many tools; they fell from a peak near 30 agents to nearer 20 and are investing deeper into the remaining ones. The non-obvious payoff: combining roles unlocked new capabilities (e.g., finance insight informing marketing budgets) that separate agents couldn't coordinate as effectively.
— SaaStr AI · 2026-07-22 · guest: — · [▶ 2:42](https://www.youtube.com/watch?v=xUo0QRY8jVM&t=162) · `pi-xUo0QRY8jVM-01`
— also: SaaStr AI · 2026-07-24 · guest: — · [▶ 3:26](https://www.youtube.com/watch?v=lurOcAj0ZAk&t=206) · `pi-lurOcAj0ZAk-01` (second telling two days later on a different show cut — adds a concrete number: usage and productivity roughly quadrupled in two weeks after consolidating into 10K)
related: [A single agent can effectively combine marketing and finance roles](#a-single-agent-can-effectively-combine-marketing-and-finance-roles) (same 10K agent lineage, now framed as org-wide consolidation rather than a single cross-domain merge)

### Agents can automate finance tasks, but require initial human training and checks
10K was extended to be an AI VP of finance: it reads signed contracts (Panda), flips deals to closed in Salesforce, creates invoices in bill.com, queues collection emails and can even calculate commissions once given rules. In practice the team hand-held the agent through 3–4 real deals to handle contract edge cases (split payment terms, missing vendor records) and had one incorrect invoice during testing; after guided approvals it ran autonomously with built-in checkpoints. The key operational lesson is that finance automation is achievable but needs staged rollout, approvals, and monitoring until edge cases are covered.
— SaaStr AI · 2026-07-22 · guest: — · [▶ 33:18](https://www.youtube.com/watch?v=xUo0QRY8jVM&t=1998) · `pi-xUo0QRY8jVM-04`
related: [Agent automated finance reduced invoice creation time to seconds](#agent-automated-finance-reduced-invoice-creation-time-to-seconds) (same finance-agent lineage, five weeks later — this time with an explicit note on the human-training cost)

### You can tier hundreds of accounts in days using signals plus LLMs
They built signal extractors inside Backstory (mini-LLMs) to pull CRM fields, public data, and conversation timelines, then fed those outputs plus usage and Jira data into Claude to reconcile and score accounts. The full automated run over a sample list took about 20 minutes and the end-to-end project was built in roughly 3–4 days — versus a cross-functional, quarter-long effort previously. That speed enabled a timely redistribution of seller portfolios and creation of tier-specific playbooks.
— SaaStr AI · 2026-07-22 · guest: — · [▶ 8:21](https://www.youtube.com/watch?v=vJYXvblW4_g&t=501) · `pi-vJYXvblW4_g-01`
related: [Agents democratize analytics: from 5% experts to 95% self-serve users](#agents-democratize-analytics-from-5-experts-to-95-self-serve-users) (same speed-of-insight pattern — Databricks' Genie vs. Backstory's signal-scoring pipeline)

### Lassie replaces most practice admin by running offices autonomously
Lassie built an agent that performs the day-to-day administrative labor of dental practices rather than offering a toolkit the staff must use. They reached roughly 95–98% automation for initial jobs (the first agent does ~30 hours of labor/month) and charge five-figure contracts because that labor comes out of the practice's payroll budget. That degree of automation turns a chronic hiring problem (staff like "Betty" quitting) into a product doctors will pay for and recommend by word of mouth.
— a16z · 2026-07-30 · guest: Frederick, Alex (Lassie) · [▶ 5:58](https://www.youtube.com/watch?v=Fpg_8aiBxx4&t=358) · `pi-Fpg_8aiBxx4-01`
related: [Some agents already perform employee-level work](#some-agents-already-perform-employee-level-work) (same production-labor-substitute pattern, applied to SMB healthcare admin instead of marketing ops)

### Forward‑deployed teams must productize learnings, not just deliver one‑offs
Decagon's forward‑deployed engineers and agent PMs are embedded with customers to discover workflows, but their output is always turned into core product improvements (not one‑off integrations). That discipline—capturing repeatable patterns like Agent Operating Procedures (AOPs) and tests—prevents the company from becoming bespoke consulting and lets future customers benefit immediately from prior deployments.
— a16z · 2026-07-31 · guest: — · [▶ 26:02](https://www.youtube.com/watch?v=cO1f2wOxSH4&t=1562) · `pi-cO1f2wOxSH4-03`
related: [Top AI labs are buying consultancies, not firing consultants (in Leadership)](leadership-careers-and-teams.md#top-ai-labs-are-buying-consultancies-not-firing-consultants) (same productize-the-deployment-labor discipline, here from the vendor side rather than the lab-buys-consultancies side)

### Agent tooling (Duet, Autopilot, AOPs) converts bespoke work into scale
They built Duet (a larger, slower agent) and Autopilot to automate the operational heavy lifting that forward teams used to do manually: writing procedures, creating integrations and tests, reviewing conversations, surfacing trends, and proposing improvements. That productization speeds iteration (example: a customer spun up seven journeys in a month after switching to Decagon versus three in a year with a competitor) and reduces ongoing manual engineering toil.
— a16z · 2026-07-31 · guest: — · [▶ 31:16](https://www.youtube.com/watch?v=cO1f2wOxSH4&t=1876) · `pi-cO1f2wOxSH4-04`
related: [Forward‑deployed teams must productize learnings, not just deliver one‑offs](#forwarddeployed-teams-must-productize-learnings-not-just-deliver-oneoffs) (same episode, the tooling that operationalizes the productization discipline)

### Agents act like team members, repeatedly proposing product changes
Unlike legacy SaaS tools, agents carry broad context and actively "raise their hand" with new feature ideas every day, turning maintenance into continuous product work — the hosts describe an agent pushing to rebuild old WordPress pages and forms during a MarTech migration. The team reports spending entire workdays managing these agent-driven divergences, which compounds into substantial human-time costs even when the end result is valuable. This matters because firms that treat agents as mere plugins will underestimate the ongoing product-management burden and opportunity.
— SaaStr AI · 2026-08-05 · guest: — · [▶ 6:59](https://www.youtube.com/watch?v=u-LAHVbpIas&t=419) · `pi-u-LAHVbpIas-01`
related: [Agents are useful only if people care for and maintain them](#agents-are-useful-only-if-people-care-for-and-maintain-them) (same gardener-labor cost, now quantified as entire workdays of management) · [Agents become daily collaborators, adding features and workflows](#agents-become-daily-collaborators-adding-features-and-workflows) (same unprompted-feature-proposing behavior, a second SaaStr agent stack five weeks later)

### Making your database agent-friendly is a step function improvement
Migrating from a legacy marketing stack (Marketo) to an agent-friendly setup (Salesforce Marketing Cloud headless + 10K agent) turned a static contact list into a "living" database that the agent cleans, segments, warms, and targets daily. The hosts report dramatic improvements — roughly 50% better deliverability, more accurate segmentation, and agent-driven suggestions for who to email and how to prioritize outreach — results they say they couldn't have achieved quickly with the old stack. The implication: platform choice now depends less on product marketing features and more on how open and agent-ready the underlying database and APIs are.
— SaaStr AI · 2026-08-05 · guest: — · [▶ video](https://www.youtube.com/watch?v=u-LAHVbpIas) · `pi-u-LAHVbpIas-04`
related: theme → [Agent usage exposes vendor API and product weaknesses quickly](growth-gtm-and-pricing.md#agent-usage-exposes-vendor-api-and-product-weaknesses-quickly) (the same Marketo→Salesforce Marketing Cloud migration story, now told from the agent-friendly-database upside rather than the vendor-API-throttling downside) · [Headless products surface data/logic as the real product](#headless-products-surface-datalogic-as-the-real-product) (same expose-clean-data-for-agents principle, here as the reason to migrate rather than the reason to build)

### Automating SaaS setup with browser automation speeds agent launch
Instead of manually clicking through Slack and GitHub app configuration screens (permissions, 2FA, tokens), the host used Codex's Chrome browser automation to navigate and click UI elements, reducing setup friction. She calls this a pragmatic "hack" that let her get the GitHub app and Slack integration configured quickly without hand-editing every external console.
— How I AI · 2026-08-05 · guest: — · [▶ 11:16](https://www.youtube.com/watch?v=cmATJGbA8bI&t=676) · `pi-cmATJGbA8bI-04`
related: [Letting Codex control the browser replaces many tedious web chores](#letting-codex-control-the-browser-replaces-many-tedious-web-chores) (same browser-automation-for-tedious-config pattern, here applied to SaaS admin consoles instead of shopping/LinkedIn/iPhone tasks)

### Build design tools on HTML/CSS so agents and humans share a language
Paper is built to render with HTML and CSS so designers get a familiar canvas while agents can directly read and write the same format. That lets agents output HTML (or React/Tailwind) that Paper renders natively, reduces translation errors and token waste, and enables one-click "copy as React" handoffs that actually ship. The result: faster, less hallucination-prone design→code loops and better alignment between design and engineering.
— Y Combinator · 2026-08-07 · guest: Stephen (Paper) · [▶ 3:19](https://www.youtube.com/watch?v=P06RgnUKX_I&t=199) · `pi-P06RgnUKX_I-01`
related: [Make separate 'human' and 'machine' versions of sites for agents](#make-separate-human-and-machine-versions-of-sites-for-agents) · [Headless products surface data/logic as the real product](#headless-products-surface-datalogic-as-the-real-product) (same expose-a-clean-shared-format instinct, here as a design tool's rendering engine)

### Train the muscle: force a habit of deferring to Claude with screenshots
Grace recommends a simple forcing function—set a Slack/Calendar reminder to screenshot whatever you're doing and ask Claude to help—because Claude can infer context from images without typed prompts. She uses this habit to build the routine of 'defaulting to Claude,' which she finds is the real adoption hurdle, not technical complexity. The practice converts occasional use into muscle memory and surfaces quick wins that keep people engaged.
— How I AI · 2026-08-10 · guest: Grace Clark · [▶ 10:56](https://www.youtube.com/watch?v=o_eg2TtXAO0&t=656) · `pi-o_eg2TtXAO0-03`
related: [Developers are adopting personal agents as private productivity coaches.](#developers-are-adopting-personal-agents-as-private-productivity-coaches) (same defaulting-to-the-agent adoption habit, here as a screenshot-triggered forcing function rather than an always-on coach)

### HTML (interactive branded pages) is the practical output for client UX
Rather than static docs, Grace builds branded, password‑protected HTML artifacts (proposals, onboarding pages, interactive prework) that clients can log into and interact with; these pages reflect conversation context and increase perceived service quality. She treats HTML as the successor to markdown for visualization — it personalizes communication and acts as both deliverable and demonstration of what AI-enabled work can look like.
— How I AI · 2026-08-10 · guest: Grace Clark · [▶ 16:27](https://www.youtube.com/watch?v=o_eg2TtXAO0&t=987) · `pi-o_eg2TtXAO0-04`
related: theme → [Agent engineering & production infra](agent-engineering-patterns.md#build-design-tools-on-htmlcss-so-agents-and-humans-share-a-language) (Paper's HTML/CSS-as-shared-language bet is the design-tool version of the same "HTML is the new markdown" instinct, here applied to client-facing deliverables)

### Rebuild the company around long-running agents, not workflows.
Kavak decided to design the firm as a system of persistent, goal-driven agents — one per customer — rather than bolting chatbots onto existing processes. Each agent holds memory of years of interactions, has long-term objectives (e.g., maximize lifetime value), and can call company APIs to act autonomously; this architectural choice required reworking APIs and data flows so agents can perform end-to-end tasks. The non-obvious payoff is that this lets the company optimize relationships over time instead of treating every contact as an isolated transaction.
— a16z · 2026-08-10 · guest: Ali (Kavak) · [▶ 3:22](https://www.youtube.com/watch?v=n34CIw3gk1k&t=202) · `pi-n34CIw3gk1k-01`
related: [Some agents already perform employee-level work](#some-agents-already-perform-employee-level-work) (same production-labor-substitute pattern, here as a persistent one-agent-per-customer architecture rather than a marketing/ops agent)

### Superficial adoption yields small gains; rebuilding can unlock 10x value.
Ali argues that simply adding AI to legacy structures produces marginal (single-digit percent) improvements; to get 3x+ productivity you must redesign processes and organization around the new capability, the same way factories were redesigned for electricity. This is the basis for creative destruction: incumbents that only adopt superficially will be outcompeted by new entrants built natively around agentic AI, so founders should consider deep, vertical designs rather than horizontal add-ons.
— a16z · 2026-08-10 · guest: Ali (Kavak) · [▶ 5:19](https://www.youtube.com/watch?v=n34CIw3gk1k&t=319) · `pi-n34CIw3gk1k-05`
related: [Rebuild the company around long-running agents, not workflows.](#rebuild-the-company-around-long-running-agents-not-workflows) (same episode — this is the "why redesign matters" companion claim to the persistent-agent architecture decision)

### Recording meetings will become default because agents need conversational context
Haghani says the marginal cost of not recording is rising as LLMs and AI agents are assigned tasks that require historical context; without recordings an agent "works in isolation" and makes worse decisions. He argues companies will increasingly "default to recording everything" and to sharing context selectively across teams, while investing in controls so sensitive one-on-ones aren't inadvertently broadcast. That shift makes meeting capture a foundational piece of knowledge infrastructure rather than an optional convenience.
— Y Combinator · 2026-08-11 · guest: Ali Haghani (CircleBack) · [▶ 13:04](https://www.youtube.com/watch?v=4YWO4sSRrTE&t=784) · `pi-4YWO4sSRrTE-01`
related: [Granola's differentiator is meeting context exposed via APIs](#granolas-differentiator-is-meeting-context-exposed-via-apis) (same meeting-context-as-infrastructure bet, CircleBack frames it as an org-wide default rather than an API product) · [Proprietary context—not generic web knowledge—differentiates agents](#proprietary-contextnot-generic-web-knowledgedifferentiates-agents) (recordings are the raw-material case of the same context-is-moat rule)

### Recorded conversation data can replace traditional ATS/CRM workflows
Haghani describes using CircleBack as his personal ATS and CRM: person pages show full timelines of emails and meetings, a YC company page aggregates all touchpoints, and action-item views surface outstanding follow-ups. He gave concrete examples — using CircleBack to prep for this interview by auto-reading past emails and meetings, and jumping to customer meeting recordings to extract wishes and tasks — showing recordings can centralize recruitment, sales, and customer feedback workflows.
— Y Combinator · 2026-08-11 · guest: Ali Haghani (CircleBack) · [▶ 2:56](https://www.youtube.com/watch?v=4YWO4sSRrTE&t=176) · `pi-4YWO4sSRrTE-03`
related: [Codex functions as an operating system for knowledge work](#codex-functions-as-an-operating-system-for-knowledge-work) (same personal-tool-consolidates-workflows instinct, here recordings replace ATS/CRM specifically rather than general email/Slack triage)

### Agentic 'skill files' can replace middle-management processes
Garry describes turning repeatable business processes into markdown + code artifacts that agents can run as cron jobs — "a markdown file is an employee" — so companies automate tasks from QA to sales escalation. Those skill files carry tests, provenance and feedback loops so errors become bugs to fix rather than human bottlenecks, letting small teams scale to large outputs (he cites startups going from zero to $15M ARR with a few people and hundreds of skill files). This reframes org design: instead of hiring layers of managers to coordinate work, founders can encode and iterate processes via agents.
— a16z · 2026-08-12 · guest: Garry Tan (Y Combinator) · [▶ 24:08](https://www.youtube.com/watch?v=fsTtKywmWlU&t=1448) · `pi-fsTtKywmWlU-03`
related: [A company OS stores workflows as GitHub-style skill files](#a-company-os-stores-workflows-as-github-style-skill-files) (same skill-file-as-employee mechanism, this time from Tan rather than Laurel) · theme → [Agent harness engineering](agent-harness-engineering.md) (Tan's individual-ownership argument for the same skill files, from a different episode, `pi-eRrc1pUY5oU-05`) · theme → [Agent engineering & production infra](agent-engineering-patterns.md) (Tan's token-maxing insight from the same interview, `pi-fsTtKywmWlU-04`)

### AI can act as a practical technical co‑founder
She uses ChatGPT/Codex not just for prompts but to implement engineering work—building the ecommerce site, wiring Stripe, creating databases for voting, and automating outreach. By combining agents (Codex, browser automation) with SaaS like Clo, she avoids hiring a full engineering team and treats the AI as an on‑demand engineering partner that executes tasks she would otherwise outsource. This lets a solo founder ship product and ops quickly and iterate by voice commands alone.
— How I AI · 2026-08-17 · guest: Yana (YanaBana) · [▶ 3:19](https://www.youtube.com/watch?v=P03ZNceXe2A&t=199) · `pi-P03ZNceXe2A-01`
related: [HTML (interactive branded pages) is the practical output for client UX](#html-interactive-branded-pages-is-the-practical-output-for-client-ux) (same How I AI solo-operator-leans-on-AI vein, here an on-demand technical co-founder rather than a client-deliverable habit)

### Less dashboard usage, not more, is the sign of a working AI product
With outcome-driven agents, the CEO argues that frequent user logins mean failure: if customers must constantly intervene, the software isn't delivering the outcome. The aim becomes a low-touch experience where the product continuously executes best practices (SEO, CRO, imagery) on behalf of the owner rather than requiring manual configuration.
— SaaStr AI · 2026-08-19 · guest: — · [▶ 15:17](https://www.youtube.com/watch?v=sJM9BrgpxwI&t=917) · `pi-sJM9BrgpxwI-03`
related: [Agents will act as primary decision-makers in renewals](#agents-will-act-as-primary-decision-makers-in-renewals) (Snowflake's dashboards-replaced-by-agentic-interfaces detail is an enterprise-scale instance of the same low-touch-is-the-signal pattern)

### Sales agents automate pre-demo research and qualification, raising conversions
When a lead is submitted, Owner deploys agents to perform the manual prospect research reps used to do: running the Gradar audit, finding nearby proof customers, and estimating gross payments volume to prioritize and qualify leads automatically. That automation increased rep-to-customer call time and throughput (>90% more call volume) and materially improved close rates by surfacing higher-value, better-prepared conversations.
— SaaStr AI · 2026-08-19 · guest: — · [▶ 23:20](https://www.youtube.com/watch?v=sJM9BrgpxwI&t=1400) · `pi-sJM9BrgpxwI-05`

### AI should augment sellers' abilities, not replace human streams
Grant argues the core value of Whatnot is human-led live shops, so AI is applied to increase seller efficiency (auto-generating metadata, listing help, analytics) rather than creating avatars or replacing hosts. The platform uses LLMs for things like inferred metadata and business analytics to help sellers run better operations while preserving the interpersonal discovery that keeps buyers returning.
— a16z · 2026-08-19 · guest: Grant (Whatnot) · [▶ 38:04](https://www.youtube.com/watch?v=XqEr7hk89HY&t=2284) · `pi-XqEr7hk89HY-05`
related: [Full replacement is overrated; human+AI augmentation scales fastest](#full-replacement-is-overrated-humanai-augmentation-scales-fastest) (a second, independent augmentation-beats-full-automation case — Pylon's support escalations vs. Whatnot's human-led streams)

### Agents + MCP/cloud automate ticket analysis and replies, saving hours
Using an MCP connector into Freshservice, Raghavan shows a single prompt that fetches Windows 11 tickets over 60 days, generates a visual root-cause analysis identifying kernel-driver regressions and recommends fixes, then posts replies to many tickets. What used to take multiple people and 12–24 hours (one ticket/hour) was completed in minutes for a 12-ticket cluster, demonstrating how agent+MCP workflows convert multi-step human chores into one-shot automated operations. That scale of operational automation directly raises agent productivity and employee satisfaction.
— Aakash Gupta · 2026-08-24 · guest: Srini Raghavan (Freshworks) · [▶ 50:26](https://www.youtube.com/watch?v=0qNZVlW8IR4&t=3026) · `pi-0qNZVlW8IR4-04`
related: theme → [Agent harness engineering](agent-harness-engineering.md) (this episode's governed-co-pilot insight, `pi-0qNZVlW8IR4-05`)

### Agents can run concrete, end‑to‑end workflows with approvals
Grockbot agents are used to run complete recurring workflows: Chief does hourly inbox/calendar/Slack triage and voice-mirroring for email; Tadbot prints a kitchen-table newsletter and coordinates school pickups; 'Look Good To Me' closes or rebases PRs; a SOC 2 controlbot triages vulnerabilities and opens PRs; Holly Helpdesk sweeps support, issues refunds via an 'agent action' Stripe approval, and drives weekly docs improvements. These examples show agents operating proactively, integrating with tools, and surfacing human approvals—demonstrating real operational value, not just chat-based suggestions.
— How I AI · 2026-09-02 · guest: — · [▶ 6:54](https://www.youtube.com/watch?v=QBmgF1kJSK4&t=414) · `pi-QBmgF1kJSK4-05`

### Organizational, offline 'memory' is the competitive part of agents
Glean argues that the real value of enterprise agents is the offline-processed, firm-level context — connecting projects, people, precedents and acquisitions into a persistent memory — not just runtime retrieval. Users today spend huge amounts of their AI time 'building context'; Glean serves as a system of intelligence you can query directly or surface to other assistants (Claude, Co-pilot-style UIs), and its cloud integrations are among the fastest-growing usage modes. That superior context lets agents perform work on behalf of teams rather than forcing each user to re-feed documents every session.
— SaaStr AI · 2026-09-02 · guest: — · [▶ 10:46](https://www.youtube.com/watch?v=3ZiEl5YoSno&t=646) · `pi-3ZiEl5YoSno-02`
related: theme → [Memory and integrated personal data are powerful incumbent lock-ins](moats-and-defensibility.md#memory-and-integrated-personal-data-are-powerful-incumbent-lockins) (same persistent-memory-as-advantage logic, here an enterprise firm-context moat rather than a consumer personalization lock-in)

### Law firms want agentic work but demand verification and firm governance
Harvey reports strong adoption among sophisticated legal customers — they serve ~60%+ of AmLaw 100 and many Fortune 500 legal teams — but lawyers insist on provenance, citations, and ways to verify an agent's plan before relying on output. To address this Harvey supplies both self-serve agent builders and so-called forward-deployed or legal-engineer pods (about 180 legal engineers) who configure agents to reflect firm playbooks and enable partner/associate review workflows, because firms need reproducible, auditable processes not opaque autonomy.
— SaaStr AI · 2026-09-02 · guest: — · [▶ 14:03](https://www.youtube.com/watch?v=3ZiEl5YoSno&t=843) · `pi-3ZiEl5YoSno-03`
related: theme → [Security and recovery agents must be extremely accurate to preserve trust](agent-harness-engineering.md#security-and-recovery-agents-must-be-extremely-accurate-to-preserve-trust) (same episode's governance/verification argument, here the legal-vertical adoption case)

### AI agents will change payments UI faster than full agentic shopping
Both speakers expect agentic payments (agents managing payment decisions and UX) to mature sooner than fully agentic shopping that autonomously chooses tastes and fashion. They argue the credit‑card interface — arguably the best UI ever — is finally negotiable because agents can reason about payment terms, card rules and user preferences, removing friction from checkout. As an existing example, Instacart demonstrates users will already delegate selection and payment decisions for groceries, proving the cultural precedent for agentic payments even if agentic buying for discretionary items will be slower.
— a16z · 2026-09-03 · guest: Max Levchin (Affirm), Alex Rampell (TrialPay; a16z) · [▶ 52:48](https://www.youtube.com/watch?v=J3pegsM5drk&t=3168) · `pi-J3pegsM5drk-05`
related: theme → [Growth, GTM & pricing](growth-gtm-and-pricing.md#payments-two-and-a-half-second-rule-blocks-many-innovations) (same episode's payments-infra-constraint insight, `pi-J3pegsM5drk-01`)

### AI agents take you to local peaks but humans supply the next big idea
Agents can accelerate climbing to a 'local optimum' — speeding roadmap execution, automating experiments, and resolving routine exceptions — but they settle; humans are still needed to notice novel opportunities and 'land at the next hill base.' Acharya gives the Kavak example where a per‑customer agent calls a human when it gets stuck so the human can supply missing context, and that human correction becomes training data so the agent improves next time. The practical implication is hybrid workflows: agent handles scale and repetition, human supplies intuition and strategic leaps.
— Lenny's Podcast · 2026-09-06 · guest: Anish Acharya (a16z) · [▶ video](https://www.youtube.com/watch?v=LdIyXiq2DTY) · `pi-LdIyXiq2DTY-02`
related: [Rebuild the company around long-running agents, not workflows.](#rebuild-the-company-around-long-running-agents-not-workflows) (same Kavak persistent-agent architecture, here sharpened with the human-escalation/training-data flywheel mechanism)

### Operational AI payoff comes from building ontologies and indexes
Databricks CEO Ali Ghodsi argues enterprises get the most value by giving models organizational context—recording meetings, mapping people/projects and building an ontology—and precomputing an index (like Google's index) so agents can answer questions quickly and accurately. He explains that without that ontology agents lack institutional context (who does what, unwritten processes), so even 'smart' models fail to automate core work; Databricks' internal 'Genie' and its multi-million-node ontology materially changed how the company operates. The non-obvious claim: you don't need a smarter frontier model to unlock huge productivity gains—context and retrieval infrastructure matter more.
— a16z · 2026-09-18 · guest: Ali Ghodsi (Databricks) · [▶ 45:11](https://www.youtube.com/watch?v=GzEtpAKYRvE&t=2711) · `pi-GzEtpAKYRvE-04`
related: [Proprietary context—not generic web knowledge—differentiates agents](#proprietary-contextnot-generic-web-knowledgedifferentiates-agents) (same context-is-moat rule, now specified as a formal ontology plus a precomputed index rather than raw historical data)

### No-code tools must expose 'headless' APIs for agents to act
Foster frames 'the new no-code' as code under the hood: platforms like Zapier must become accessible to agents (headless/usable via APIs and MCPs) so agents can run automations deterministically and cheaply. Zapier's moat—over 9,000 integrations and a deterministic execution layer—lets agents both build automations and run them reliably (saving tokens and avoiding the user keeping a laptop open). The strategic bet: expose execution surfaces so agents, not humans, are the primary actors in automation.
— Aakash Gupta · 2026-09-24 · guest: Wade Foster (Zapier) · [▶ video](https://www.youtube.com/watch?v=WbvJMnlB6wA) · `pi-WbvJMnlB6wA-05`
related: [Headless products surface data/logic as the real product](#headless-products-surface-datalogic-as-the-real-product) (same expose-a-clean-programmatic-surface instinct, here framed as Zapier's own strategic bet on agent-first automation)

### Design products for where models will be in 2–3 months
Instead of anchoring on today's model abilities or on far-future fantasies, ship features that line up with predicted model capabilities two to three months out. The speakers use this horizon as a practical guardrail: it avoids building unusable, futuristic features while preventing teams from being left behind as the model frontier advances. This cadence keeps product investments valuable and reduces wasted work when foundations move quickly.
— Lenny's Podcast · 2026-09-29 · guest: Tara Sesha (OpenAI), Nan Yu (OpenAI) · [▶ 4:43](https://www.youtube.com/watch?v=-ciSTkEVy30&t=283) · `pi--ciSTkEVy30-01`

### Group agents; use a 'chief of staff' agent rather than dozens
Users can't realistically manage dozens of micro-agents, so the successful pattern is to bundle responsibilities and surface higher-level controllers — e.g., a "chief of staff" agent that orchestrates other specialized agents. The panelists point to human cognitive limits (and examples like people claiming to have 40 bots) to argue for hierarchical grouping, which simplifies permissions, memory segmentation, and the user's mental model. This reduces overhead and makes agent ecosystems usable rather than overwhelming.
— Lenny's Podcast · 2026-09-29 · guest: Tara Sesha (OpenAI), Nan Yu (OpenAI) · [▶ 9:16](https://www.youtube.com/watch?v=-ciSTkEVy30&t=556) · `pi--ciSTkEVy30-02`

### Platforms must expose layered hooks plus a reliable 'last-mile' fallback
Build platforms in layers: native features, third‑party plugins/hooks, composable integrations, and a fallback mechanism (what they call 'computer use') that will always finish the job even when integrations fail. They warn that getting to 99% and failing at the last mile can be worse than not trying — users need end-to-end reliability or they'll abandon the flow. Designing for composability with a dependable fallback preserves brand quality while enabling ecosystem innovation.
— Lenny's Podcast · 2026-09-29 · guest: Tara Sesha (OpenAI), Nan Yu (OpenAI) · [▶ 15:54](https://www.youtube.com/watch?v=-ciSTkEVy30&t=954) · `pi--ciSTkEVy30-03`

### Voice and self-driving agentic experiences are the next major form factors
Both leaders predict that voice interfaces and 'self-driving' or autonomously acting products will rise strongly: voice because it maps to natural human interaction and reduces friction, and self-driving because agents that proactively fill empty-input or onboarding gaps create gentler on-ramps. They give practical examples — voice for onboarding non-technical users and self-driving agents that guide users through tasks — arguing these forms solve capability-overhang and adoption problems.
— Lenny's Podcast · 2026-09-29 · guest: Tara Sesha (OpenAI), Nan Yu (OpenAI) · [▶ 26:37](https://www.youtube.com/watch?v=-ciSTkEVy30&t=1597) · `pi--ciSTkEVy30-05`

### We’re moving from sidebar tools to agent-native product architectures
The panel lays out a progression: small sidebar assistants → deeper feature integrations → fully agent-native interfaces, where agents can modify UIs and orchestrate flows. They argue companies need infrastructure primitives (common memory, APIs, pipelines) so agents and existing services interoperate; otherwise integrating agents becomes brittle and siloed. This matters because products that prepare the right primitives can unlock new agent behaviors and avoid fragmented user experiences.
— Lenny's Podcast · 2026-09-29 · guest: — · [▶ video](https://www.youtube.com/watch?v=sEXdyK6woKU) · `pi-sEXdyK6woKU-03`

### High-value, infrequent verticals will be connectors, not horizontals
Travel and finance are cited as infrequent but high-value behaviors where specialized agents can win by connecting into broader horizontal assistants rather than replacing them. Examples include agents that handle flight check‑ins, file HSA reimbursements, claim travel credits, or optimize sprinkler systems to save 50% on water bills — tasks that deliver clear, visible value and often require domain integrations. Those vertical connectors can become lucrative niches because they solve real money or time problems that generalists struggle to monetize or execute reliably.
— a16z · 2026-09-29 · guest: David (Assistant Bench) · [▶ 6:51](https://www.youtube.com/watch?v=3T5sij3spWw&t=411) · `pi-3T5sij3spWw-02`

### AI agents will soon outnumber humans online and act as economic agents
Wood predicts that within a year (and certainly within this decade) there will be more AI agents operating on the internet than humans, with each person eventually having a persistent primary agent plus many transient sub-agents. She cites early scale signals — hundreds of thousands of Grok installs and millions of Muse downloads — and argues these agents will execute tasks, transact, and optimize inefficiencies, becoming full economic endpoints that need identity, provenance and payment rails. That shift turns previously passive web endpoints into autonomous economic actors and forces redesigns in authentication, accountability and market infrastructure. _(inferred fit)_
— Peter H. Diamandis · 2026-09-29 · guest: Cathie Wood (ARK Invest) · [▶ video](https://www.youtube.com/watch?v=orUDz9N9Q48) · `pi-orUDz9N9Q48-02`

### Stablecoins (USDC) are the practical payment rail for an agent economy
Wood explains why USDC — not Bitcoin — is the natural transactional medium for AI agents: it already settles instantly across chains, Circle has settled vast volumes (she cites over $100 trillion across 30 chains and nearly $1 trillion redeemed), and U.S. regulatory changes (the 'Genius' law implementation) will let firms treat stablecoins as cash. Instant, low-cost settlement is essential for millions of micro-transactions between agents; stablecoins thus become strategic infrastructure for a 24/7, agent-driven economy. _(inferred fit)_
— Peter H. Diamandis · 2026-09-29 · guest: Cathie Wood (ARK Invest) · [▶ video](https://www.youtube.com/watch?v=orUDz9N9Q48) · `pi-orUDz9N9Q48-03`

### Blockchains must fix payment finality, validator identity, privacy, cost
Wood (and ARK) identify three technical and institutional problems that block mainstream institutional adoption: payment finality (banks require irreversible settlement), identifiable/permissioned validators (anonymous validators worry regulated institutions), and scalable privacy at low cost. She notes ARK's chain addresses these (known validators, privacy design) and gives concrete cost evidence — settlement on ARK can be ~0.005 cents versus ~89 cents on Ethereum — illustrating why bespoke chains matter for an agent-first economy. _(inferred fit)_
— Peter H. Diamandis · 2026-09-29 · guest: Cathie Wood (ARK Invest) · [▶ video](https://www.youtube.com/watch?v=orUDz9N9Q48) · `pi-orUDz9N9Q48-04`

### Spaces create AI-native collaborative docs for humans and agents
Spaces is a shared workspace in ChatGPT where humans and agents co-edit documents, slides, and other artifacts with built-in sharing and permissions. The host demonstrates practical uses — a dot-created 'personal scratch pad' for to-dos, collaborative slide editing, and agent-driven document updates — showing this is more than content generation: it's an agent-aware collaboration layer. For enterprises, Spaces is positioned as the kind of AI-native document and slide platform they’ve been waiting for and could compete directly with existing suites that lack agent integration.
— How I AI · 2026-10-01 · guest: Kath (product lead, Sites) · [▶ 7:04](https://www.youtube.com/watch?v=pJNM1z9l5mU&t=424) · `pi-pJNM1z9l5mU-02`

### Sites can bundle connectors/plugins to share governed data apps
OpenAI Sites now let you include connectors and plugins (e.g., a Snowflake plugin) so a shared web app can surface live, connector-backed data while enforcing per-user access controls. In practice, a teammate who lacks Snowflake access will not see the same report, solving the enterprise problem of sharing prototype/vibecoded tools and dashboards securely. This feature directly targets the common ask from companies: how to deploy internal AI apps with proper governance, permissioning, and reusable data connectors.
— How I AI · 2026-10-01 · guest: Kath (product lead, Sites) · [▶ 11:09](https://www.youtube.com/watch?v=pJNM1z9l5mU&t=669) · `pi-pJNM1z9l5mU-03`

### Enterprise adoption is early; measurable impact lags deployments
While 69% of S&P 500 firms report live AI deployments, only ~30% show quantifiable impact and just ~2% track metrics over time, indicating a large gap between pilots and recurring, measured workflows. Additionally, 'power users' are pulling away: the top 1% of users spend roughly eight times more than the top 10%, with the heaviest users spending thousands per month versus median users at a few hundred. That means a minority of intensive adopters are driving most early supplier revenue and signals where monetization and product focus should be prioritized.
— a16z · 2026-09-30 · guest: — · [▶ 18:29](https://www.youtube.com/watch?v=lr3hNhA0IfQ&t=1109) · `pi-lr3hNhA0IfQ-04`

### OpenAI is explicitly building a platform to empower many startups
Altman says OpenAI purposely opened its ecosystem so developers can build apps inside ChatGPT, move user subscriptions into third‑party apps, and create a marketplace—because most good ideas live outside OpenAI. He contrasts two visions for the field (one dominant monopoly versus a renaissance of many small teams) and argues their tooling, APIs, and subscription portability are designed to accelerate millions of independent builders rather than concentrate value. That matters because it changes how founders think about competition and product design: you don't need to out‑spend a giant to ship impactful AI products.
— Every · 2026-09-30 · guest: Sam Altman (OpenAI) · [▶ video](https://www.youtube.com/watch?v=jZh55CQwSh8) · `pi-jZh55CQwSh8-02`

### ‘Live’ documents let human and AI agents co-create emergent outputs
Altman highlights a new class of documents that update automatically as people and connected systems change, and where multiple intelligent assistants can collaborate—producing outcomes none of the individuals had explicitly authored. He describes a session where many assistants together produced an emergent artifact that unified several participants' ideas, and gives the practical example of a personalized, continuously updated business dashboard that surfaces what he cares about. The non‑obvious consequence is that collaboration becomes a multi‑agent process where the document itself is an active participant in work.
— Every · 2026-09-30 · guest: Sam Altman (OpenAI) · [▶ video](https://www.youtube.com/watch?v=jZh55CQwSh8) · `pi-jZh55CQwSh8-03`

### Automated collections cut overdue rate from 56% to 8% at Saster
After onboarding a 10K collections/automation service, Saster saw overdue invoices fall from 56% to 8% and average days overdue drop from 17 to 6 by automatically routing invoices to the right financial contact, daily monitoring of inbox replies, and escalating follow-ups. This is a concrete ROI example: automating proper routing + persistent, escalating outreach materially improves cash collection for startups where finance/ops were previously ad hoc.
— SaaStr AI · 2026-10-02 · guest: — · [▶ video](https://www.youtube.com/watch?v=DnIp9DUFCBs&t=1838) · `pi-DnIp9DUFCBs-04`

### Deployment fails from trust and integration barriers, not model creation
Startups can assemble powerful agents quickly, but enterprises don't hand over end-to-end processes until they trust the product and its decisions. Vlad describes using a human-in-the-loop rollout so customers gradually let the agent handle larger-value negotiations (starting at $10k then $20k then $100k), because incumbents are constrained by legal, finance, and ERP systems and worry about breaking existing workflows. The commercial barrier is therefore operational and social, not purely technical.
— a16z · 2026-10-02 · guest: Sima Amble (a16z), Vlad Kail (Leo) · [▶ video](https://www.youtube.com/watch?v=OTQ-lFsq7zA) · `pi-OTQ-lFsq7zA-01`

### End-to-end procurement requires coordinated multi-agent systems
A single retrieval chatbot is insufficient: real procurement workflows need different agent types (retrieval, operations, policy, principal) to handle documents, approvals, contract clauses, news, and long-running negotiations. Vlad explains Leo's multi-agent architecture that sequences agents (e.g., inventory check, RFQ drafting, email/PDF extraction, price-reference analysis, then negotiation and shipment tracking) so a purchase—from a simple screw to complex aircraft parts—can be executed across SAP/Oracle and many stakeholders.
— a16z · 2026-10-02 · guest: Sima Amble (a16z), Vlad Kail (Leo) · [▶ video](https://www.youtube.com/watch?v=OTQ-lFsq7zA) · `pi-OTQ-lFsq7zA-02`

### Quick prototypes reach ~70%; the remaining 20% is the real work
What engineers can build in hours (a retrieval agent that writes into SAP, for example) often achieves ~70% functionality but still requires humans to resolve exceptions and complete the job. Elena and Vlad recount a Fortune 500 that failed building an internal product because context quality and multi‑ERP integration were missing — the final 20% (exceptions, integrations, domain data, workflows) consumes most deployment effort and is what determines production value.
— a16z · 2026-10-02 · guest: Sima Amble (a16z), Vlad Kail (Leo) · [▶ video](https://www.youtube.com/watch?v=OTQ-lFsq7zA) · `pi-OTQ-lFsq7zA-03`

### Both buyers and suppliers will run agents, aligning incentives across deals
Vlad predicts agents on both sides of transactions. When both buyer and supplier use agents, many of the 500–5000 sub‑tasks that determine price and timing get automated and incentives (speed, reduced friction) align, enabling faster deals and better coordination. He also notes procurement leaders can mandate supplier-side tooling, so platform effects may emerge where both parties adopt interoperable agents and shared processes (even legal coordination).
— a16z · 2026-10-02 · guest: Sima Amble (a16z), Vlad Kail (Leo) · [▶ video](https://www.youtube.com/watch?v=OTQ-lFsq7zA) · `pi-OTQ-lFsq7zA-04`

### Enterprises will demand deployable stacks and data sovereignty
Because of real data‑leakage and compliance fears, companies want AI they can run in their own cloud or on‑prem, not just a hosted public API; Replit shifted to a 'use your cloud' model to meet that demand. The guests note enterprises are building internal AI teams and fear foundational model labs encroaching on their business, so solutions that allow local deployment, strict isolation, and policy enforcement will be essential for adoption. This drives architectures focused on modular, auditable components rather than a single external provider.
— a16z · 2026-10-03 · guest: Amjad (Replit), Alex (OpenRouter) · [▶ video](https://www.youtube.com/watch?v=ekK8urKHPMQ) · `pi-ekK8urKHPMQ-04`

### Most online actions will soon be performed by autonomous agents
The guest argues that "agents" — persistent AI programs that act on users' behalf 24/7 — will take over the majority of interactions on the web. He points to early evidence like Notion's experience (where agent traffic drove sudden load) and reasons that models becoming dramatically faster and cheaper will enable agents to run at scale, shifting product design requirements and economic tensions (APIs, capacity, and interfaces) for every service that wants to be agent-friendly.
— Lenny's Podcast · 2026-10-04 · guest: — · [▶ video](https://www.youtube.com/watch?v=MM-C3JqCXBk) · `pi-MM-C3JqCXBk-01`

### Opening plugins and platform distribution creates real product and revenue opportunities
OpenAI is committing to an open ecosystem (signed partners, plugin discovery, and a distribution channel to ~1.2B users) and will share revenue with popular plugin makers, turning plugins into meaningful businesses. The guest emphasises that discovery will be retention-driven — the system will recommend high‑quality integrations based on user engagement — so startups should focus on building genuinely useful, well‑retained plugins rather than SEO-style tactics.
— Lenny's Podcast · 2026-10-04 · guest: — · [▶ video](https://www.youtube.com/watch?v=MM-C3JqCXBk) · `pi-MM-C3JqCXBk-03`

### In-world personalized agent collapses build-test loop to minutes
Having an agent like Savvi embedded inside the playable world means creators can request features, see them implemented and try them immediately, turning what used to be days of cloud builds and engine work into a five- to ten-minute feedback loop. The speaker argues that 'fun' emerges from playing and tweaking, so this frictionless, multiplayer co-creation model is fundamentally different and accelerates iterative design with friends. That rapid loop is what makes emergent, highly-polished indie universes more likely to appear.
— a16z · 2026-12-01 · guest: Jacob · [▶ 4:08](https://www.youtube.com/watch?v=5SLCzk56hb8&t=248) · `pi-5SLCzk56hb8-01`

### LLMs make concierge-level healthcare scalable and accessible
Kaur argues that large language models can 'dot connect' across a fragmented healthcare system to offer the kind of continuous, holistic support previously available only to the wealthy (e.g., concierge doctors). Hims has intentionally invested in closing the loop—owning lab processing, shipping at‑home blood tests and verticalizing treatments—so the AI can act on real, centralized data rather than scattered records. That combination matters because access to a single, living health picture enables proactive, personalized care rather than episodic, siloed visits.
— Aakash Gupta · 2026-12-01 · guest: Dheerja Kaur (Hims & Hers CPO) · [▶ 2:48](https://www.youtube.com/watch?v=OSnO198v4HA&t=168) · `pi-OSnO198v4HA-01`

### Solving consumer health needs diagnostics, treatments, and AI-assisted care
Hims frames its solution as three interlocking layers: (1) diagnostics—a continuous, unified health picture via blood tests, wearables and history (they ship at‑home testing and own lab processing); (2) vertically integrated medications and personalized dosing across conditions like weight, mental health, hormones; and (3) an AI layer that proactively supports users while routing hard decisions to a human clinician (they have over a thousand providers). The three-part stack is capital‑intensive to build but lets Hims deliver precision, longitudinal care and personalize dosing over time.
— Aakash Gupta · 2026-12-01 · guest: Dheerja Kaur (Hims & Hers CPO) · [▶ 5:38](https://www.youtube.com/watch?v=OSnO198v4HA&t=338) · `pi-OSnO198v4HA-02`

### Computer-using agents are already faster than average humans
OpenAI says its computer-use product is now faster than the average human at using a computer and is approaching 'superhuman' speed—faster than expert users. Speed matters because agents can either run in the background or be watched in real time, and once agents routinely beat experts the default user behavior will shift toward delegation rather than manual action. The team treats speed, cost, and reliability as first-class levers and offers multiple model/price tiers to match different latency and safety needs.
— a16z · 2026-11-01 · guest: — · [▶ 9:04](https://www.youtube.com/watch?v=9v42ZOdiBJY&t=544) · `pi-9v42ZOdiBJY-01`
related: [Computer-use (agentic) ability is the defining breakthrough](#computer-use-agentic-ability-is-the-defining-breakthrough) (OpenAI now quantifies the computer-use speed claim)

### Agents work universally by using apps exactly like humans do
Computer use doesn't rely on bespoke integrations or APIs: the agent interacts with applications and websites the same way a person would, which lets it operate legacy ERPs, CRMs, and web interfaces without developer changes. That universality makes the tech immediately useful across many systems of record that lack modern APIs, so companies can automate tedious flows (reconciliations, procurement, prospecting) without rewriting their stack. The trade-off is product complexity—sessions, cookies, credentials and state must be managed cleanly for consumer-grade experiences.
— a16z · 2026-11-01 · guest: — · [▶ 16:01](https://www.youtube.com/watch?v=9v42ZOdiBJY&t=961) · `pi-9v42ZOdiBJY-02`

### Enterprise adoption requires deterministic controls and auditability
Enterprises demand deterministic sandboxes, human-in-the-loop gates, and auditable logs, so OpenAI built controls to whitelist apps/websites and require approvals for actions like uploads or new-site access. They also introduced model-based safety systems (referred to as guardian/auto-approve) so admins can balance autonomy versus oversight and tune how much the agent must ask a person before completing sensitive actions. These controls both reduce risk and let IT teams incrementally increase agent autonomy as trust grows.
— a16z · 2026-11-01 · guest: — · [▶ 10:49](https://www.youtube.com/watch?v=9v42ZOdiBJY&t=649) · `pi-9v42ZOdiBJY-03`

### The biggest early enterprise wins are boring, high-volume workflows
The most immediate ROI comes from automating repetitive, cross-system tasks: procurement spreadsheets to vendor orders, finance ledger reconciliations, and sales prospecting that stitches transcripts and CRMs together. Speakers give procurement and finance as concrete examples where agents can replace long, error-prone manual chains (spreadsheets → internal tool → vendor outreach) and save massive time across organizations. These 'boring' automations matter because they touch many companies and are high-frequency, making them ripe for rapid productivity gains.
— a16z · 2026-11-01 · guest: — · [▶ 22:04](https://www.youtube.com/watch?v=9v42ZOdiBJY&t=1324) · `pi-9v42ZOdiBJY-04`

### Agents will change software form factors and enable new UX models
Beyond automation, agents will alter how people interact with computers—voice, multimodal inputs, and proactive assistants will create new interface forms rather than just layers over existing UIs. The team expects cloud-based agent browsers and better coherence across sessions (cookies, passwords, state) to bring agents to billions of phone users and enable more fluid human–agent collaboration. That shift also opens a space for both AI-native startups and highly crafted, human-centric UIs that leverage agents under the hood rather than replace the experience entirely.
— a16z · 2026-11-01 · guest: — · [▶ 25:36](https://www.youtube.com/watch?v=9v42ZOdiBJY&t=1536) · `pi-9v42ZOdiBJY-05`

### AI can make low-dollar claims economically representable at scale
Eve automates intake, qualification, drafting and routine negotiation so firms can accept cases that would previously lose money after paralegal and overhead costs. The speaker contrasts the traditional $5,000 minimum (many firms won't take cases under that) and the fact that many small injuries are simply priced out of representation, then shows how automated intake and demand drafting can lower per-case labor enough to reach those clients. That matters because it directly expands access to justice and opens a much larger market of plaintiffs who were previously unserved.
— a16z · 2026-11-01 · guest: Jay (Eve) · [▶ 3:24](https://www.youtube.com/watch?v=iRMmPjunm3Q&t=204) · `pi-iRMmPjunm3Q-01`

### Plaintiff-side law is supply-constrained; software functions as a shadow labor market
The core bottleneck in plaintiff practice is available billable legal labor, not client demand: firms continually turn away leads because the per-case economics can't support hiring more staff. The transcript cites dynamics like attorneys refusing small cases below a threshold, 96% of some employment/unemployment claims getting rejected, and examples where a firm scaled from ~100 to 500 clients per attorney after heavy automation—showing software effectively creates cheap, scalable labor where none existed.
— a16z · 2026-11-01 · guest: Jay (Eve) · [▶ 8:48](https://www.youtube.com/watch?v=iRMmPjunm3Q&t=528) · `pi-iRMmPjunm3Q-02`

### AI is a revenue-expansion tool for small firms, not just a cost-cutting device
Users of Eve reported making more money because they could take many more clients and move cases faster, rather than merely reducing headcount; one concrete example: a firm increased managed clients per attorney from about 100 to 500 by using the platform end-to-end. The implication is that legal AI changes business models—shifting firms toward outcome-oriented pricing and higher throughput—so founders and firms should prioritize product features that expand realizable revenue, not just shave expenses.
— a16z · 2026-11-01 · guest: Jay (Eve) · [▶ 10:22](https://www.youtube.com/watch?v=iRMmPjunm3Q&t=622) · `pi-iRMmPjunm3Q-03`

### Most personal-injury cases are long-horizon, agentic workflows with thousands of touches
The guest emphasizes that many cases span months to a year and involve hundreds to thousands (he cites ~1,000 and later ~10,000) of back-and-forth actions—medical records, discovery requests, settlement negotiations—making them naturally suited to persistent AI agents that track context over time. As model accuracy improves, those long-horizon agents can feasibly run entire swaths of case work autonomously, enabling continuous progress and enabling humans to concentrate on high-leverage trial or strategy decisions.
— a16z · 2026-11-01 · guest: Jay (Eve) · [▶ 9:25](https://www.youtube.com/watch?v=iRMmPjunm3Q&t=565) · `pi-iRMmPjunm3Q-04`

### Eve protects privileged client data while building shared tactical knowledge
The company does not train on attorneys' privileged case files, but it aggregates non-privileged, anonymized tactical patterns and hires legal experts to codify playbooks; their Auditor product then scans cases and flags commonly missed items. This preserves attorney-client confidentiality while allowing the platform to surface repeatable defenses, settlement benchmarks and local tactics—important because most settlement data never appears in public opinions and was previously inaccessible.
— a16z · 2026-11-01 · guest: Jay (Eve) · [▶ 26:00](https://www.youtube.com/watch?v=iRMmPjunm3Q&t=1560) · `pi-iRMmPjunm3Q-05`

### Giving AI full access to your context dramatically multiplies usefulness
The head of evals recommends connecting models to your real-world context (Slack, Gmail, docs) because modern models can pick out the relevant signals once they have full access. He reports that hooking up his Slack and notes allowed tools to surface precise 'receipts' and produce auditable narratives and artifacts, turning previously manual synthesis work into automated outputs. The non-obvious takeaway is that privacy hesitancy often blocks the biggest capability gains; practical teams should weigh the tradeoffs and start integrating context where safe.
— Every · 2026-10-31 · guest: — · [▶ 10:50](https://www.youtube.com/watch?v=LZbjIE2LeTQ&t=650) · `pi-LZbjIE2LeTQ-02`

### Autonomous agents will become the dominant internet actors, not humans
They predict a shift from human-first interactions to an ecology where agents — utility proxies that act and transact for people — are the most numerous internet participants, creating new categories for communication, identity, and commerce. Examples named include Muse and Instinct as early utility agents and the expectation of new protocols for agents to communicate, transact and share knowledge; that evolution will spawn whole new markets and product architectures distinct from classic web apps.
— a16z · 2026-10-31 · guest: Marc Andreessen (a16z), Ben Horowitz (a16z), Chris Dixon (a16z) · [▶ 29:06](https://www.youtube.com/watch?v=-9XQMHhpypc&t=1746) · `pi--9XQMHhpypc-04`

### A great email-and-calendar agent unlocked fast product-market fit
The founders pivoted to ask why no one built an agent focused on email and calendar workflows; those touch almost every external-facing role and contain repeatable automation opportunities (meeting prep, responding to routine emails, follow-ups). When models became more agentic, simple automations produced perceptible daily value and pulled users in quickly, giving them clear product-market fit within months.
— a16z · 2026-10-20 · guest: — · [▶ 10:43](https://www.youtube.com/watch?v=o_5f4N6Nq80&t=643) · `pi-o_5f4N6Nq80-02`

### AI adoption stalls because non-tinkerers can't deploy automations
Many high-value automations are obvious but require a tinkerer to integrate systems; adoption is uneven because most small businesses lack that person or time. The speaker argues the product must surface and deliver automations for non-technical users (not just provide a text box) so a non-tinkerer gets the same value a tinkerer would, which is the real diffusion unlock.
— a16z · 2026-10-20 · guest: — · [▶ 46:29](https://www.youtube.com/watch?v=o_5f4N6Nq80&t=2789) · `pi-o_5f4N6Nq80-04`

### Cheap LLM automation makes previously uneconomic tasks profitable
Tasks that were too costly for humans—writing meeting prep notes or monthly analysis of a restaurant's wholesaler price lists—become practical when an LLM can run them for pennies. The restaurant example: a $1 monthly automated check can detect price increases that save hundreds or thousands of dollars in a single hit, turning sporadic, manual reviews into routine, high-ROI automations.
— a16z · 2026-10-20 · guest: — · [▶ 24:05](https://www.youtube.com/watch?v=o_5f4N6Nq80&t=1445) · `pi-o_5f4N6Nq80-05`

### Card networks moved from storing PANs to domain-bound tokens
Card networks now issue domain-bound tokens instead of merchants storing raw 16-digit PANs; VGS vaults credentials and obtains the network tokens that are actually used by processors. That reduces merchant exposure because a token only works for a specific merchant domain, easing PCI burden and limiting damage if a vault is compromised. This tokenization is a foundational change that makes third-party vaults like VGS far more valuable in modern payments.
— a16z · 2026-10-16 · guest: Terry (VGS) · [▶ 4:37](https://www.youtube.com/watch?v=q8cb1XL9sXA&t=277) · `pi-q8cb1XL9sXA-01`

### Agentic tokens let AI agents spend cards while preserving chargeback rules
New "agentic tokens" are a payments-network standard that allows wallets (Stripe Link, Shop Pay, PayPal) to hand a safe, limited token to an AI agent, which then gives it to a merchant so the merchant sees the real consumer card and existing chargeback/adjudication flows remain intact. VGS reports provisioning millions of these agentic tokens per week and positions itself as a major provider, meaning the ecosystem is already scaling beyond prototypes. This preserves merchant-consumer relationship signals (upsells, loyalty) that earlier one-off workarounds broke.
— a16z · 2026-10-16 · guest: Terry (VGS) · [▶ 24:09](https://www.youtube.com/watch?v=q8cb1XL9sXA&t=1449) · `pi-q8cb1XL9sXA-02`

### Large merchants need neutral vaults because cards churn and processors multiply
Merchants with large GMV typically use multiple payment processors (the guest cites ~3–5 for a $1B merchant), and cards change frequently—"about a third of all cards get turned over every single year." A neutral vault like VGS centralizes credentials, manages network tokens, and propagates updates to many processors so merchants avoid being locked into one processor and don't suffer declines when card numbers change. That brokerage role becomes more valuable as the number of processors and required token exchanges increases.
— a16z · 2026-10-16 · guest: Terry (VGS) · [▶ 7:47](https://www.youtube.com/watch?v=q8cb1XL9sXA&t=467) · `pi-q8cb1XL9sXA-03`

### Wallets sometimes workaround missing integrations by issuing one‑time cards
When a wallet lacks a direct integration to a merchant (example: Stripe Link not connected to Walmart), wallets have bought items on consumers' behalf using one-time virtual cards and then charged the consumer afterward. The guest recounts Stripe purchasing chandeliers on his behalf and the downstream issue: banks and consumers see the payment as "Stripe," complicating disputes and chargebacks because the merchant shown on card statements isn't the store. That demonstrates how early agent commerce used pragmatic hacks that break trust and dispute flows.
— a16z · 2026-10-16 · guest: Terry (VGS) · [▶ 21:18](https://www.youtube.com/watch?v=q8cb1XL9sXA&t=1278) · `pi-q8cb1XL9sXA-04`

### Delegated authority raises unresolved liability and verification questions
When an agent spends for you, networks must answer three checks: Is the card valid? Is the actor authorized (is the agent registered)? And did the agent act within the intended context/scope (e.g., price and dates)? The guest explains that agents must be registered with networks—"agent actually has to be registered with Visa or Mastercard or AMX"—but edge cases (hallucinated bookings, wrong dates, or disputed intent) create ambiguous liability and dispute scenarios the industry still needs to standardize.
— a16z · 2026-10-16 · guest: Terry (VGS) · [▶ 33:14](https://www.youtube.com/watch?v=q8cb1XL9sXA&t=1994) · `pi-q8cb1XL9sXA-05`

### Prompting in public makes AI adoption contagious at work
Every Agent is designed so people can 'prompt in public' inside Slack, meaning colleagues watch live use of an individual's AI setup and then copy or adopt it. The transcript argues this visibility is the key barrier to broader adoption — people who see a marketer or CEO use an agent can reproduce that behavior instead of being baffled by a private setup. Making usage observable turns a lone power-user into an on-the-job teacher and accelerates org-wide uptake.
— Every · 2026-10-07 · guest: — · [▶ 1:04](https://www.youtube.com/watch?v=jDHjR1ScChY&t=64) · `pi-jDHjR1ScChY-01`
— also: Every · 2026-10-11 · guest: — · [▶ 6:12](https://www.youtube.com/watch?v=qQTlYjSL1Rc&t=372) · `pi-qQTlYjSL1Rc-01` (same Every Agent prompt-in-public claim from the company livestream: a public "Kate" editing pass on a 10,000-word draft drove internal uptake)

### Personal AI setups become sharable, repeatable company systems
The speaker gives concrete roles — marketers, CEOs, HR, data scientists — that can package their custom workflows (style-guarded content pipelines, decision-alignment checks, onboarding flows, daily metric summaries) and share them across the company. That means a single expert's Codex or Claude pipeline becomes a company-wide tool, preserving their guardrails and saving others the time of rebuilding the same automation. The non-obvious payoff is not just speed but standardization of quality and decisions.
— Every · 2026-10-07 · guest: — · [▶ 1:20](https://www.youtube.com/watch?v=jDHjR1ScChY&t=80) · `pi-jDHjR1ScChY-02`
— also: Every · 2026-10-11 · guest: — · [▶ 9:09](https://www.youtube.com/watch?v=qQTlYjSL1Rc&t=549) · `pi-qQTlYjSL1Rc-02` (same expert-workflow-as-shared-skill claim, livestream version: the "Kate pass" replays the editor-in-chief's historical edits; designers ship brand-format skills)

### Agent features actively keep workflows current and actionable
Every Agent includes 'Frontier Alerts' that surface new published articles relevant to workflows and also detects 'open loops' — Slack items you haven't replied to — and nudges you. Those capabilities reduce cognitive load and information drift by pushing timely, actionable signals into the same place you work, so teams stay at the 'edge of AI' without manual monitoring. The combination of proactive alerts and open-loop detection is positioned as a practical productivity multiplier.
— Every · 2026-10-07 · guest: — · [▶ 1:57](https://www.youtube.com/watch?v=jDHjR1ScChY&t=117) · `pi-jDHjR1ScChY-03`

### Agents can orchestrate real-world automation, not just chat replies
The speaker recounts installing an iPhone in a fridge to automatically order Diet Dr Pepper via Codex, then wiring that automation into Every Agent so anyone could order from Slack — turning a quirky personal hack into a team-accessible tool. This demonstrates the product isn't limited to text workflows: it can integrate external devices and services to automate supply, onboarding, or other operational tasks. The example shows how sharing such automations moves benefits from one person to the whole office.
— Every · 2026-10-07 · guest: — · [▶ 0:27](https://www.youtube.com/watch?v=jDHjR1ScChY&t=27) · `pi-jDHjR1ScChY-04`

### Agents can run end-to-end content workflows autonomously.
Beyond small automations, the Every Agent executes multi-step pipelines: detect a new speaker, pull LinkedIn headshot and title, generate a Figma asset via a plugin, and ship a PR to update the website. Douglas showed this exact flow for conference speaker assets, proving the agent can integrate Slack triggers, design tools, and deployment steps. The non-obvious implication is that agents remove operational handoffs that normally block content velocity.
— Every · 2026-10-11 · guest: — · [▶ 16:19](https://www.youtube.com/watch?v=qQTlYjSL1Rc&t=979) · `pi-qQTlYjSL1Rc-03`

### Agent skill visibility and permissions follow Slack channel visibility.
Skills created in public channels become company-available, whereas those created in DMs remain personal—so the Slack permission model directly maps to skill sharing and governance. Lauren explains this structure during Q&A, which makes it straightforward for teams to control who can see and reuse automations. That alignment simplifies permission reasoning and lowers admin overhead for organizations already organized around Slack.
— Every · 2026-10-11 · guest: — · [▶ 24:34](https://www.youtube.com/watch?v=qQTlYjSL1Rc&t=1474) · `pi-qQTlYjSL1Rc-04`

### Chat is the universal interface for discovering AI product needs
Atlassian added a single chat layer (Rovo) across its 20 apps and millions of users, and used the prompts people typed to discover concrete product priorities. For example, users asked the whiteboard chat to cluster sticky notes into themes—this led directly to a UI feature that lets people select cards and group them into themes. The lesson: shipping a universal conversational surface rapidly surfaces real use cases you should productize rather than guessing from first principles.
— SaaStr AI · 2026-10-10 · guest: — · [▶ 5:14](https://www.youtube.com/watch?v=XQcthndWMuQ&t=314) · `pi-XQcthndWMuQ-01`

### Concrete prompts in chat should be productized into UI features
When users typed elaborate requests—e.g., asking the whiteboard chat to "group" dozens of sticky notes—product teams implemented a specific feature to group selected cards into themes and then push selected items into a Jira backlog. That pivot from freeform prompt to a dedicated button/workflow reduced failure modes (trying to fill a form via chat) and accelerated adoption, showing why discovery via chat should often lead to discrete UI affordances.
— SaaStr AI · 2026-10-10 · guest: — · [▶ 6:58](https://www.youtube.com/watch?v=XQcthndWMuQ&t=418) · `pi-XQcthndWMuQ-02`

### Some workflows should flow from conversation to UI and back
Atlassian observed use cases that begin in chat (extract insights from Salesforce/Google Drive) then render into a whiteboard or task list, and later return to conversational interaction for iteration. They deliberately support these handoffs—conversation → dedicated experience → conversation—because some tasks are best started by natural language but finished or inspected in richer UIs. Recognizing and designing these handoffs avoids the false choice of headless chat vs fully native UI.
— SaaStr AI · 2026-10-10 · guest: — · [▶ 10:00](https://www.youtube.com/watch?v=XQcthndWMuQ&t=600) · `pi-XQcthndWMuQ-03`

### Bolting agents onto existing workflows is often the fastest win
Instead of rebuilding every product from scratch, Atlassian added agent squares into durable workflows (notably in Jira) so customers could automate existing human-driven processes—e.g., agents creating tickets, kicking off marketing agents that call Canva, or chaining multiple agents for end-to-end work. The real-world result: customers quickly built multi-agent workflows, validating that augmenting current workflows with AI agents can scale value fast and reveal new automation patterns.
— SaaStr AI · 2026-10-10 · guest: — · [▶ 16:52](https://www.youtube.com/watch?v=XQcthndWMuQ&t=1012) · `pi-XQcthndWMuQ-04`

### A single company agent outperforms many personal agents at work
Every moved from many individual 'claws' to a single Every Agent because personal agents were costly to maintain and produced chaos (many bots, naming confusion, security headaches). The team found shared investment in one agent delivers collective learning, consistent workflows, and easier operations—Every's company agent is now used many times a day and would 'kind of fall over' the company if it stopped. That demonstrates why team-level agents often beat a proliferation of bespoke personal bots in a professional setting.
— Every · 2026-10-09 · guest: Willie Williams (Every) · [▶ 10:49](https://www.youtube.com/watch?v=_pcy1_jU27k&t=649) · `pi-_pcy1_jU27k-02`

### AI is now core: most n8n workflows embed AI agents
Yan highlights that about 80% of n8n workflows now use AI agents, meaning AI shifted from optional add-on to the central automation building block for existing users. Crucially, this adoption came from existing tinkerers and customers embedding agents into production workflows, not just new signups — n8n made it easy to combine models, fallbacks, deterministic nodes, and human approvals. This model flexibility (switching models, fallbacks, routing) is a selling point because models change rapidly and teams want the ability to pick the right model for cost, latency, or capability.
— Aakash Gupta · 2026-10-07 · guest: Yan (n8n) · [▶ 43:29](https://www.youtube.com/watch?v=PkoX6R5sn8Y&t=2609) · `pi-PkoX6R5sn8Y-03`

### An AI coworker can act inside Slack and your production systems
QM can be invoked like a teammate inside Slack—users tag it, assign it to a job, and it works within per-employee 'scopes' and shared projects so collaborators see each other's work. Because QM can connect to systems like Gmail and an internal database and expose small apps, non-engineers were able to run the hackathon application workflow without a developer writing glue code. That makes the agent behave like an actionable, trusted assistant rather than a read-only tool.
— Y Combinator · 2026-11-29 · guest: — · [▶ 3:45](https://www.youtube.com/watch?v=2e0fJekCBxk&t=225) · `pi-2e0fJekCBxk-01`

### Model-agnostic agents let teams switch providers to bypass limits
QM is not tied to a single provider: teams can run Astro, Anthropic, Gemini, or open-source models and switch between them as needed. The hosts give the example that Anthropic refused a malicious request (creating a virus), and being able to pivot to another model or provider is useful for legitimate frontier research or cybersecurity tasks that some providers block. This flexibility matters because it reduces dependency-on-policy decisions at a single vendor and enables use cases otherwise prevented by one provider's filters.
— Y Combinator · 2026-11-29 · guest: — · [▶ 4:35](https://www.youtube.com/watch?v=2e0fJekCBxk&t=275) · `pi-2e0fJekCBxk-02`

### Don't build agentic systems unless a V1 works in one day
The host's rule: attempt a V1 in a single day using current agent tooling (Opus, Astra, Fable); if you can't get something useful running in a day, buy rather than start a multi‑month engineering project. He illustrates with a Replet e‑signature clone that 'almost worked' but failed in real use and contrasts that with 10K's year‑long investment to reach production quality. The practical point: agentic projects are deceptively big — get to a functioning prototype fast or the build cost (time, security, edge cases) will explode.
— SaaStr AI · 2026-12-02 · guest: — · [▶ 42:39](https://www.youtube.com/watch?v=SVcgq0OogmU&t=2559) · `pi-SVcgq0OogmU-05`

### A shared Slack agent makes the whole team contribute to databases
Brandon started tagging the every agent in Slack with speaker ideas. Without being told to, it found the Thesis page in Notion, created a speaker database, and kept adding to it. Soon every teammate was dropping suggestions in Slack, and it became the single source of truth. The insight is that busy people will never open a Notion page to add an idea, but they will fire off a one-line Slack message. Removing that friction is what gets people to contribute at all. Some light guidance in the channel was still needed to keep things organized.
— Every · 2026-12-03 · guest: Brandon (Every) · [▶ 4:49](https://www.youtube.com/watch?v=wqV0M6IGVds&t=289) · `pi-wqV0M6IGVds-01`

### With agents, you stop designing the organization system yourself
Brandon describes himself as someone who used to obsess over getting every Notion property right. Now he just tells the agent what he wants done. The speaker database grew from a few properties into a full checklist, including signing, research, a comped ticket via the Every MCP, an editorial call, website approval and a pre-event email, and he created none of those fields himself. He compares old-style organizing to bullet journaling: two hours of planning to save one has diminishing returns. The payoff comes when you can just talk about what you want and still get a structured page that people can open, share and comment on.
— Every · 2026-12-03 · guest: Brandon (Every) · [▶ 8:16](https://www.youtube.com/watch?v=wqV0M6IGVds&t=496) · `pi-wqV0M6IGVds-02`

### A six-person media startup now runs more AI agents than humans
Roose's new podcast company has six humans and at least 10 agents in Slack. They handle video export, transcription, publishing workflows, and first drafts of contracts and bookkeeping, with a human lawyer and bookkeeper on contract. One agent proactively reviewed a budget overnight and flagged a stray character that could have thrown off first-year projections. The one task AI still can't do well is cutting video.
— Every · 2026-11-25 · guest: Nick Thompson (The Atlantic), Kevin Roose (Hard Fork) · [▶ 4:40](https://www.youtube.com/watch?v=jSceRLMu8Fg&t=280) · `pi-jSceRLMu8Fg-04`

### Bolting AI onto existing workflows beats rewriting from scratch
'Don't bolt on AI, reimagine the workflow' makes a catchy headline, but with millions of users the better path is to map the human workflows already in your product and add AI to individual steps. Customers have billions of workflows modeled in Jira (app-store reviews, telecom complaints), so Atlassian let them drop agents into Jira columns and cards. Nearly 10 million agents now run in loops each month. Mansour argues an AI-native work tracker would be built that way anyway, and that it's your job to move your existing users from AI novice to AI native gradually.
— Lenny's Podcast · 2026-11-24 · guest: Sherif Mansour (Atlassian) · [▶ 53:13](https://www.youtube.com/watch?v=hRtmV1mCBSE&t=3193) · `pi-hRtmV1mCBSE-06`

### Agents and humans work at two speeds, and that breaks existing UI
Basecamp's activity view used to let Fried see across dozens of projects who was working on what. Now agents dominate it because they are fast and prolific, so humans are drowned out even though they work just as much. A 'hide agent activity' toggle feels like sweeping the problem under the rug, though he accepts it as a temporary fix. More broadly, he rejects the idea of 'timeless interfaces': affordances may change every 3-6 months, so teams should build solutions for now and stay fluid.
— Every · 2026-12-04 · guest: Jason Fried (37signals / Basecamp) · [▶ 20:49](https://www.youtube.com/watch?v=8EVMh017XPk&t=1249) · `pi-8EVMh017XPk-03`

### AI agents are picky users, so continuous production hill-climbing wins
TinyFish sells search, fetch and web-agent services mostly consumed by other AI agents. He expects there to be trillions of these agents, which benchmark, compare prices and choose vendors without listening to marketing. Their diverse calls surfaced endless edge cases that were impossible to fix the traditional way. Continuously 'hill climbing in production' with the ops-agent loop let TinyFish build a reputation among agents as best-in-class. He credits this for hockey-stick growth, with each revenue jump from $100K to $200K to $300K coming faster than the last.
— Aakash Gupta · 2026-11-23 · guest: — · [▶ 58:45](https://www.youtube.com/watch?v=-xQPRlk7VRE&t=3525) · `pi--xQPRlk7VRE-06`

### Linux's historic weaknesses are exactly what AI agents want
Linux was long called hard to use for three reasons: it relies heavily on the terminal, it runs on config files, and its error messages are cryptic. DHH points out that agents want precisely these things: a command line for everything, predictable config files they can edit, and detailed errors. Mac OS, by contrast, is built around clicking. To remap workspace hotkeys there, you must click through a settings app one field at a time, which an agent can't do except through clumsy screen control. He also notes Apple is adding more scary pop-ups warning against giving Claude file access, which risks making Apple 'the AOL of the agent era,' a walled garden in an open-internet world.
— a16z · 2026-11-22 · guest: DHH (David Heinemeier Hansson, 37signals) · [▶ 7:15](https://www.youtube.com/watch?v=TtOoLanFzGw&t=435) · `pi-TtOoLanFzGw-01`

### Linux could surpass macOS within about three years
DHH started Omachi last year as hand-written bash scripts meant to give himself a computer Apple didn't control. Once agents arrived, his goal grew to 'the perfect computer,' and his latest release has been adopted by hundreds of thousands of people. He argues macOS is smaller than it looks from Silicon Valley, with only about 180 million users worldwide, which he calls tiny next to internet services with billions of users. He predicts Linux overtakes it in about three years and won't rule out 12 months. Still, he deliberately avoids imagining several model generations ahead, because that is the 'shortest way to develop a severe case of AI psychosis.'
— a16z · 2026-11-22 · guest: DHH (David Heinemeier Hansson, 37signals) · [▶ 34:15](https://www.youtube.com/watch?v=TtOoLanFzGw&t=2055) · `pi-TtOoLanFzGw-06`

### Context is compressed tokens and could cut AI spend substantially
Zhao expects hundreds of billions of dollars to flow through tokens. He frames context as the opposite of tokens: a company's know-how in compressed form. If that context is well organized, he suggests a 50-person startup might save 20–40% of its tokens and avoid 'garbage in, garbage out' AI transformation. Notion's goal within a quarter or two is an out-of-the-box version of this for a 50-person company, onboarded by an agent. Internally, Notion assumes most of the 'next billion knowledge workers' will be agents, so agents like Claude and ChatGPT are now customers too.
— Every · 2026-11-21 · guest: Ivan Zhao (Notion) · [▶ 28:25](https://www.youtube.com/watch?v=PGWvMrF4XIA&t=1705) · `pi-PGWvMrF4XIA-04`

### Don't surrender understanding to agents; build visualizations that restore it
Zhao notices he now prefers chatting with Claude to reading, and says it can feel like TikTok. He argues that baking usage limits into chat products is superficial. The deeper problem is that after a week of agent coding on a medium-sized codebase, nobody understands what is going on. His concrete fix is ironic: Notion's teams stopped each talking to their own black-box coding agent and merging via GitHub, and instead orchestrate agents on a Notion Kanban board. The much-hated Kanban/Jira metaphor turned out to be a good way to see what many agents are doing.
— Every · 2026-11-21 · guest: Ivan Zhao (Notion) · [▶ 21:21](https://www.youtube.com/watch?v=PGWvMrF4XIA&t=1281) · `pi-PGWvMrF4XIA-05` · (inferred fit)

### AI turns six hours of film study into a minutes-long scouting report
Scouting an opponent used to mean watching three games (three hours) and breaking them down (another three hours). Busy volunteer coaches with families rarely have that time. The platform tracks about 120 data points per box score plus full play-by-play. AI can synthesize this into a scouting report or practice plan on request, such as 'my best player is out, what's my next best rotation?' It also explains analytics many coaches don't understand, for example why a player with high net points-per-possession should be on the floor.
— How I AI · 2026-12-07 · guest: Bill (Hoopsalytics), Mike (Hoopsalytics) · [▶ 8:06](https://www.youtube.com/watch?v=Bg-lonhuqQ8&t=486) · `pi-Bg-lonhuqQ8-02`

### Off-the-shelf models misread domain stats until experts correct them
Early on, the AI assumed a higher pace number meant faster play. In their metric, a higher number actually means slower play. The coaches therefore had to write explanations into their prompts for what each stat means and why it matters. They call this prompt layer their 'secret sauce.' It is the difference between a coach pasting a box score into a chatbot and getting analysis that reflects real basketball expertise.
— How I AI · 2026-12-07 · guest: Bill (Hoopsalytics), Mike (Hoopsalytics) · [▶ 16:58](https://www.youtube.com/watch?v=Bg-lonhuqQ8&t=1018) · `pi-Bg-lonhuqQ8-03`

### Feeding AI the coach's own vocabulary makes feedback actually teachable
Mike teaches shooting through 'three Rs': room, rhythm, and range. He writes clip comments in that language, and the AI builds each player's shooting evaluation and practice plan around those same terms. This sits alongside standard labels like catch-and-shoot or step-back. Players therefore get feedback in the words they already hear at practice, not generic analytics. The host saw the payoff at home: her son's high shooting percentage came less from being a better shooter and more from being better at getting into range.
— How I AI · 2026-12-07 · guest: Bill (Hoopsalytics), Mike (Hoopsalytics) · [▶ 10:35](https://www.youtube.com/watch?v=Bg-lonhuqQ8&t=635) · `pi-Bg-lonhuqQ8-04`

### A simple PM workflow spread to design, project management and HR
Because the flow is built from point-and-click automation rules in tools people already use, colleagues can copy a rule and adapt it. Designers adopted it to recruit research participants, project managers used it for internal processes, and HR used it to build a candidate-tracking pipeline. Avinash says it spread to more than 12 departments. His point is that if you strip out the title 'PM', the flow fits any process where a person needs to reach out to someone, gather feedback and collaborate on improving something. Keeping it deliberately unfancy is what made it scale.
— Aakash Gupta · 2026-12-08 · guest: Avinash Zelenko (Atlassian) · [▶ 28:22](https://www.youtube.com/watch?v=k7bTg1mmwUA&t=1702) · `pi-k7bTg1mmwUA-03`

### Trust, not capability, is the biggest blocker to enterprise AI adoption
Avinash argues that 'boring' solved problems from classic enterprise SaaS, especially permissions, will decide agent adoption. Picture a multi-person interaction where one person brings Claude and Cursor agents and another brings Rovo and Codex agents. Nobody can yet guarantee those agents won't leak an HR policy or someone's salary. His hypothesis is that large organizations won't adopt agents at scale until they trust the agent to do what it's supposed to do and can hold it accountable. Model capability, people's willingness and privacy matter less than that.
— Aakash Gupta · 2026-12-08 · guest: Avinash Zelenko (Atlassian) · [▶ 34:53](https://www.youtube.com/watch?v=k7bTg1mmwUA&t=2093) · `pi-k7bTg1mmwUA-04`

### AI only pays off once it is integrated into company systems
For most people, AI is an alien intelligence behind a wall: you pass it a note and it passes one back. A salesperson told to use Claude Code gets stuck on the terminal and can't connect it to Snowflake or Slack. Ramp's coding agent Inspect has its own VMs, a browser, code access and data access. It now produces 85%+ of Ramp's pull requests, and PRs per engineer grow about 40% a month. Glass, the 'company brain,' connects all internal systems, respects permissions and shares skill files, so what one person figures out becomes the default for everyone. That knowledge stays even when people leave.
— Y Combinator · 2026-11-20 · guest: Eric Glyman (Ramp) · [▶ 24:36](https://www.youtube.com/watch?v=0Hvs6-XODgU&t=1476) · `pi-0Hvs6-XODgU-03`

### Experts can articulate only about half of what they actually do
Hugh says most failed AI transformations are really change-management and knowledge problems. The Bun rewrite was an ideal case because it had extensive tests and precisely defined behavior. Human workflows are the opposite: ask domain experts how they work and their list covers roughly half of what is in their heads. The fix is user-testing-style observation. You watch them work and ask why they ignored a particular document. Over time you can add shadow-mode systems that log every human correction, with smart models reviewing the transcripts to surface patterns nobody knew to look for.
— Every · 2026-11-19 · guest: Jeremy (Anthropic), Hugh · [▶ 7:48](https://www.youtube.com/watch?v=7rNz3bheY6k&t=468) · `pi-7rNz3bheY6k-02`

### Use AI for its patience and scale, not superior insight
A Google attendee said his insight-mining agents kept finding nothing meaningful. Hugh's advice was to stop relying on models being smarter than you and rely instead on their having more patience and time. You read transcripts yourself, make discoveries, and turn them into evals. AI judges themselves get evals, in layers. You then iterate until the agent performs at your level, at which point it can review thousands of hours of material instead of the 10 to 100 you could manage.
— Every · 2026-11-19 · guest: Jeremy (Anthropic), Hugh · [▶ 27:38](https://www.youtube.com/watch?v=7rNz3bheY6k&t=1658) · `pi-7rNz3bheY6k-03`

### Some use cases are justified by error cost, not labor savings
Hugh described a client in a heavily regulated field where saving labor is irrelevant and only the error rate matters. Each mistake in its pipeline costs a median of $700,000, with tail risk of $100 million. At those stakes, spending heavily on inference to cut errors from 0.03% to 0.01%, and lower still, is easily worth it. More generally, Jeremy says a use case is mature when it has unsaturated evals, measures cost per task against value, and has tested guardrails. He cites a government agency that cut a months-long, multimillion-dollar contractor compliance process to about a week with Claude. Both admit that measuring AI ROI remains immature across the industry.
— Every · 2026-11-19 · guest: Jeremy (Anthropic), Hugh · [▶ 14:32](https://www.youtube.com/watch?v=7rNz3bheY6k&t=872) · `pi-7rNz3bheY6k-04`

### The biggest payoffs are often ones nobody predicted
Hugh's team built an expert-knowledge system to augment experienced staff, who barely used it. It took off as an onboarding tool instead, replacing a three-month apprenticeship because new hires could simply question the AI. Those new hires then worked closely with it, and veterans of 20 years adopted it only after watching the newcomers outpace them. Hugh also points to Jevons paradox: making an expensive process cheap can expand a company's addressable market rather than just saving time. Jeremy adds that the cost of intelligence per dollar is falling roughly 100x a year, so customers who spent heavily on early exploration now see strong margins.
— Every · 2026-11-19 · guest: Jeremy (Anthropic), Hugh · [▶ 19:03](https://www.youtube.com/watch?v=7rNz3bheY6k&t=1143) · `pi-7rNz3bheY6k-05`

### Trust in bots is earned in steps, starting read-only
Adoption follows a three-step ladder. Step one is a read-only bot. The data science team's Databot, for example, answers 'can you do a quick analysis' requests in Slack with database read access and no ability to act. Step two takes actions and completes tasks end to end. Step three owns an entire job or outcome, which Roman says is still far off. Users follow the same arc personally: they start with tasks, then hand over objectives, then full jobs. Marketing's bot, for instance, now runs Google and Facebook ads with its own budget and A/B tests assets from the design team's bot.
— Y Combinator · 2026-11-17 · guest: Lauren (Grockbot), Roman (Grockbot) · [▶ 21:27](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=1287) · `pi-y1-9yeYLJUo-02`

### Cheap horizontal agents like Muse fill gaps specialized tools can't
SaaStr pays $20 a month per seat for Muse, while the agents estimate the underlying LLM cost at $1,000-$4,000 a month each, which they call 'the deal of the millennium.' Muse's distinctive capability is a browser. It logs into Bizzabo, SaaStr's event CRM with a weak API, as a person would. It then matches past attendees to three registered attendees they should meet and sends hyper-personalized invites from Amelia's Gmail, about 30-40 a day with human approval. Muse also coordinates with the 10K agent through a shared inbox and volunteered to take over support tickets. The limit: this works at dozens a day, but personalizing deeply for 20,000 people exceeds even a million-token context window.
— SaaStr AI · 2026-12-09 · guest: — · [▶ 22:37](https://www.youtube.com/watch?v=KUAx4Gx2Jmo&t=1357) · `pi-KUAx4Gx2Jmo-04`

### Agents closed a $20M company's fiscal year in one day
Part-time human controllers and outside tax advisors had previously taken about two months for the close, blaming each other for delays. They overpaid taxes enough that SaaStr got a surprise six-figure refund check. This year, Muse pulled every finance email from Amelia's inbox into a folder for the 10K agent. 10K was connected to Brex, QuickBooks, Bill.com, Salesforce, and Gusto, and given bank and credit card statements. It categorized transactions using last year's patterns, fixed past miscategorizations, and walked through accruals with Amelia one by one. Humans reviewed the result and spent about 5% of their usual time; the tax team had only three questions. When the controllers overrode four entries, all four were wrong and the agent caught them. Earlier in the year, automating quote-to-cash cut days sales outstanding from over 70 to 3.
— SaaStr AI · 2026-12-09 · guest: — · [▶ 45:10](https://www.youtube.com/watch?v=KUAx4Gx2Jmo&t=2710) · `pi-KUAx4Gx2Jmo-06`

### Agents are finding discoveries already sitting in neglected public datasets
Non-archaeologist Pietro Miatty ran 48 agents overnight over 1,200 sq km of public NASA lidar data. They flagged a likely unmapped Mayan site with plazas and an oval pyramid, which Mexico's national anthropology institute called an apparently original finding. Separately, Josh Wolk used Claude on Vera Rubin Observatory data to find what appears to be a ~590 km dwarf planet, roughly the solar system's 50th-largest object. As Salim puts it, the telescope had already seen the object; the bottleneck was human attention. Re-running AI over decades of archives could surface many such missed findings.
— Peter H. Diamandis · 2026-11-16 · guest: — · [▶ 1:32:15](https://www.youtube.com/watch?v=GZrDapFXk0I&t=5535) · `pi-GZrDapFXk0I-06` (inferred fit)

## Open questions
- If every useful agent needs a human "gardener," is the FDE-replacement roadmap (`pi-2Ap1dnv-GXA-05`) optimistic on timing, or does the gardener role just migrate to fewer, higher-leverage people? Replit's "engineer-as-shepherd" framing (`pi-RdalLtvn2-M-05` in Leadership) is the strongest version of the second answer.

## Related themes
- [Personal & consumer AI agents](personal-and-consumer-ai-agents.md) — split out 2026-10-11: personal agents, consumer products (Muse, Dots), memory/permission/voice patterns
- [Agent engineering & production infra](agent-engineering-patterns.md) — the plumbing behind the integrations described here
- [Model reviews & benchmarks](model-reviews-and-benchmarks.md) — what the underlying models can and can't do in production
- [Generative media & multimodal production](generative-media-and-multimodal.md) — the same context-is-moat pattern in creative/media use cases
- [Leadership, careers & teams](leadership-careers-and-teams.md) — the manager and reviewer roles that agents reshape
- [AI & the PM craft](ai-and-the-pm-craft.md) — who builds in this environment
- [Product discovery & strategy](product-discovery-and-strategy.md) — data/workflow context as the moat behind agent value

## Source episodes
- [a16z — Databricks CEO: Stop Scaring People About AI (2026-09-18)](../episodes/2026/2026-09-18--a16z--databricks-ceo-stop-scaring-people-about-ai.md)
- [How I AI — How SpaceXAI designers use Grok Bot and Figma MCP to ship faster (2026-09-14)](../episodes/2026/2026-09-14--howiai--how-spacexai-designers-use-grok-bot-figma-mcp.md)
- [a16z — Greg Brockman Says AGI Has Arrived (2026-09-14)](../episodes/2026/2026-09-14--a16z--greg-brockman-says-agi-has-arrived.md)
- [Lenny's Podcast — Why companies are becoming a series of loops | Anish Acharya (a16z) (2026-09-06)](../episodes/2026/2026-09-06--lenny--why-companies-are-becoming-a-series-of-loops.md)
- [a16z — Why AI Agents Could Finally Reinvent the Credit Card (2026-09-03)](../episodes/2026/2026-09-03--a16z--why-ai-agents-could-finally-reinvent-credit-card.md)
- [How I AI — 7 Grok Bot agents I use every day (2026-09-02)](../episodes/2026/2026-09-02--howiai--7-grok-bot-agents-i-use-every-day.md)
- [SaaStr AI — Shipping Enterprise AI Agents with the CPOs of Rubrik, Glean, and Harvey (2026-09-02)](../episodes/2026/2026-09-02--saastr--shipping-enterprise-ai-agents-rubrik-glean-harvey.md)
- [SaaStr AI — Who Owns Your Data Now? Agents vs. Systems of Record on The Agents #013 (2026-08-28)](../episodes/2026/2026-08-28--saastr--who-owns-your-data-agents-vs-systems-of-record.md)
- [Aakash Gupta — Product Managers will be replaced by Product Builders -$3.4B CPO, Srini Raghavan (Freshworks) (2026-08-24)](../episodes/2026/2026-08-24--aakash--product-managers-will-be-replaced-by-product-builders.md)
- [SaaStr AI — From 0% to 83% AI-First Customers in 2 Years: How Owner's CEO Rebuilt a $100M Vertical SaaS Company (2026-08-19)](../episodes/2026/2026-08-19--saastr--owners-ceo-0-to-83pct-ai-first-vertical-saas.md)
- [a16z — Inside Whatnot's Bet on Live Shopping (2026-08-19)](../episodes/2026/2026-08-19--a16z--inside-whatnots-bet-on-live-shopping.md)
- [SaaStr AI — Agents Are Your New Power Users: How Klaviyo CEO Andrew Bialecki Is Remaking a $1.4B Business (2026-08-14)](../episodes/2026/2026-08-14--saastr--agents-are-your-new-power-users-klaviyo-bialecki.md)
- [a16z — Y Combinator CEO on Founder Psychology in the Age of AI (2026-08-12)](../episodes/2026/2026-08-12--a16z--garry-tan-founder-psychology-age-of-ai.md)
- [Y Combinator — Circleback CEO Ali Haghani: Recording Company Meetings Will Become The Norm (2026-08-11)](../episodes/2026/2026-08-11--yc--circleback-recording-meetings-become-the-norm.md)
- [How I AI — Claude Code for normal people: skills, voice mode, and how to collaborate with AI (2026-08-10)](../episodes/2026/2026-08-10--howiai--claude-code-for-normal-people-skills-voice-mode.md)
- [a16z — Kavak's Playbook for Rebuilding a Company Around AI (2026-08-10)](../episodes/2026/2026-08-10--a16z--kavaks-playbook-rebuilding-company-around-ai.md)
- [Y Combinator — How To Design In The Agent Era (2026-08-07)](../episodes/2026/2026-08-07--yc--how-to-design-in-the-agent-era.md)
- [SaaStr AI — The Agents #12 - Our AI Agent Rewrote Our App Without Telling Us (2026-08-05)](../episodes/2026/2026-08-05--saastr--the-agents-12-our-ai-agent-rewrote-our-app.md)
- [How I AI — Build an AI code review agent with Vercel Eve (full tutorial) (2026-08-05)](../episodes/2026/2026-08-05--howiai--build-an-ai-code-review-agent-with-vercel-eve.md)
- [a16z — Decagon's Playbook for Building Enterprise AI Applications (2026-07-31)](../episodes/2026/2026-07-31--a16z--decagons-playbook-for-building-enterprise-ai-applications.md)
- [a16z — How Lassie Is Automating Healthcare Administration (2026-07-30)](../episodes/2026/2026-07-30--a16z--how-lassie-is-automating-healthcare-admin.md)
- [SaaStr AI — The Agents #011 - From 0 to 20 Agents and Back Again, Are Agents Finally Consolidating? (2026-07-24)](../episodes/2026/2026-07-24--saastr--from-0-to-20-agents-and-back-again.md)
- [SaaStr AI — SaaStr AI Day: Are Agents Finally Consolidating? (2026-07-22)](../episodes/2026/2026-07-22--saastr--saastr-ai-day-are-agents-consolidating.md)
- [SaaStr AI — SaaStr AI Day: Tiering our Entire Customer Base in Days, Not Weeks (2026-07-22)](../episodes/2026/2026-07-22--saastr--saastr-ai-day-tiering-customer-base.md)
- [How I AI — I let Codex control my browser so I don't have to (2026-07-22)](../episodes/2026/2026-07-22--howiai--i-let-codex-control-my-browser-so-i-dont-have-to.md)
- [SaaStr AI — SaaStr AI Day: The New Agentic Support Playbook (2026-07-22)](../episodes/2026/2026-07-22--saastr--saastr-ai-day-the-new-agentic-support-playbook.md)
- [SaaStr AI — Copy of SaaStr AI Day: The New Agentic Support Playbook (2026-07-22)](../episodes/2026/2026-07-22--saastr--saastr-ai-day-agentic-support-playbook-adith.md)
- [SaaStr AI — How Agents Will Steal Your Customers. Plus: The $10K App Our Agent Replaced and the $14 Migration (2026-07-17)](../episodes/2026/2026-07-17--saastr--how-agents-will-steal-your-customers.md)
- [Every — Granola's Chris Pedregal on Building a $1.5B AI Company (2026-07-15)](../episodes/2026/2026-07-15--every--granola-chris-pedregal-building-1-5b-ai-company.md)
- [Lenny's Podcast — Adam Mosseri: AI is a tailwind for authenticity (2026-07-09)](../episodes/2026/2026-07-09--lenny--adam-mosseri-ai-tailwind-for-authenticity.md)
- [Y Combinator — How A Prototype Built During A Missed Flight Became A New Gusto Product (2026-07-08)](../episodes/2026/2026-07-08--yc--prototype-built-during-missed-flight-became-gusto-product.md)
- [Every — How a Writer Uses AI Without Losing His Voice (2026-07-08)](../episodes/2026/2026-07-08--every--how-a-writer-uses-ai-without-losing-his-voice.md)
- [SaaStr AI — How Anthropic's Head of Industries Built an AI-Native Sales Org from Scratch (2026-05-24)](../episodes/2026/2026-05-24--saastr--anthropics-head-of-industries-ai-native-sales.md)
- [Lenny's Podcast — The AI paradox: More automation, more humans, more work (2026-05-26)](../episodes/2026/2026-05-26--lenny--ai-paradox-more-automation-more-humans.md)
- [Y Combinator — Why Two IIT Engineers Turned Down $550K Jobs (2026-05-30)](../episodes/2026/2026-05-30--yc--two-iit-engineers-turned-down-550k-jobs.md)
- [Peter H. Diamandis — Pope Leo vs. AI, GPT 5.5 Beats Claude (2026-05-31)](../episodes/2026/2026-05-31--diamandis--pope-leo-vs-ai-gpt-5-5-ep-259.md)
- [How I AI — Conductor CEO Charlie Holtz Walks Us Through His AI Coding Setup (2026-06-05)](../episodes/2026/2026-06-05--howiai--conductor-charlie-holtz-ai-coding-setup.md)
- [Y Combinator — How Legora Went From YC to $100M ARR in 18 Months (2026-06-06)](../episodes/2026/2026-06-06--yc--legora-yc-to-100m-arr-18-months.md)
- [SaaStr AI — Feature Differentiation Is Dead. Here's What Actually Wins Now (2026-06-06)](../episodes/2026/2026-06-06--saastr--feature-differentiation-dead-lovable-elena-verna.md)
- [Peter H. Diamandis — Anthropic Files $965B IPO, ChatGPT Crosses 1B Users (2026-06-07)](../episodes/2026/2026-06-07--diamandis--anthropic-965b-ipo-chatgpt-1b-ep-262.md)
- [a16z — The Economics of AI Usage and What's Next For SaaS | Benedict Evans (2026-06-11)](../episodes/2026/2026-06-11--a16z--economics-ai-usage-saas-evans.md)
- [SaaStr AI — What Agents That Actually Work Look Like Right Now (Replit) (2026-06-11)](../episodes/2026/2026-06-11--saastr--agents-that-actually-work-replit-amjad.md)
- [Aakash Gupta — The Claude Workflow Nobody at the VP Level Is Showing You (Customer.io) (2026-06-11)](../episodes/2026/2026-06-11--aakash--claude-workflow-vp-level-customerio.md)
- [SaaStr AI — Tired vs. Wired: $4 Trillion in IPOs, Why the SaaSpocalypse is Over (2026-06-11)](../episodes/2026/2026-06-11--saastr--tired-vs-wired-4-trillion-ipo-saas-over.md)
- [Y Combinator — How Meesho Became India's Biggest Shopping App (2026-06-11)](../episodes/2026/2026-06-11--yc--meesho-became-indias-biggest-shopping-app.md)
- [Peter H. Diamandis — Brian Armstrong on Bitcoin, Fable 5 & NewLimit (2026-06-11)](../episodes/2026/2026-06-11--diamandis--brian-armstrong-bitcoin-fable-5-newlimit-ep-264.md)
- [SaaStr AI — Our Agent Negotiated a Vendor Renewal, Became a CFO and a Better SDR (2026-06-16)](../episodes/2026/2026-06-16--saastr--agent-negotiated-vendor-renewal-cfo-sdr-guardrails.md)
- [Every — How GitHub Deals with 17 Million Pull Requests a Month (2026-06-17)](../episodes/2026/2026-06-17--every--how-github-deals-17-million-pull-requests-month.md)
- [SaaStr AI — The Dashboard Is Dead: What Snowflake's CMO Does Instead (2026-06-18)](../episodes/2026/2026-06-18--saastr--the-dashboard-is-dead-snowflake-cmo-instead.md)
- [Y Combinator — The Age Of The 40-Year-Old Solo Founder Is Here (2026-06-19)](../episodes/2026/2026-06-19--yc--the-age-of-the-40-year-old-solo-founder-is-here.md)
- [SaaStr AI — The Enterprise AI Reality Check: From Dashboard Graveyards to 30-Day Migrations with Databricks (2026-06-23)](../episodes/2026/2026-06-23--saastr--enterprise-ai-reality-check-databricks.md)
- [Every — Building a School Where AI Models Learn About Humanity (2026-06-24)](../episodes/2026/2026-06-24--every--building-school-ai-models-learn-humanity.md)
- [Aakash Gupta — The GitHub Repo That Runs Her $100M Startup (2026-06-24)](../episodes/2026/2026-06-24--aakash--the-github-repo-that-runs-her-100m-startup.md)
- [SaaStr AI — The Agents #008: Agents Are Merging, Not Multiplying. Plus, Sam Blond on Why Outbound Isn't Dead. (2026-07-01)](../episodes/2026/2026-07-01--saastr--agents-merging-not-multiplying-sam-blond-outbound.md)
- [How I AI — How I run autonomous coding agents from my phone with OpenAI Symphony + Linear (2026-07-06)](../episodes/2026/2026-07-06--howiai--autonomous-coding-agents-phone-symphony-linear.md)
- [a16z — Software in the Age of Agents | The a16z Show (2026-07-07)](../episodes/2026/2026-07-07--a16z--software-in-the-age-of-agents.md)
- [Y Combinator — New Ways To Design With AI Tools (2026-07-10)](../episodes/2026/2026-07-10--yc--new-ways-to-design-with-ai-tools.md)
- [Every — OpenAI's Codex Workflows for Knowledge Work (2026-07-21)](../episodes/2026/2026-07-21--every--openais-codex-workflows-for-knowledge-work.md)
- [Aakash Gupta — Zapier's CEO Will Grade Your AI PM Skills Live | Wade Foster (2026-09-24)](../episodes/2026/2026-09-24--aakash--zapiers-ceo-will-grade-your-ai-pm-skills-live.md)
- [Lenny's Podcast — Where AI products go next: voice, agents, and self-driving software | Tara Sesha and Nan Yu (OpenAI) (2026-09-29)](../episodes/2026/2026-09-29--lenny--where-ai-products-go-next-voice-agents-and-self-dr.md)
- [Lenny's Podcast — Why Claude can’t be your PM (yet) | Anthropic CPO Panel (2026-09-29)](../episodes/2026/2026-09-29--lenny--why-claude-can-t-be-your-pm-yet-anthropic-cpo-pane.md)
- [a16z — What Would Make an AI Assistant Worth Paying For? (2026-09-29)](../episodes/2026/2026-09-29--a16z--what-would-make-an-ai-assistant-worth-paying-for.md)
- [Peter H. Diamandis — Cathie Wood on Tesla-SpaceX Merger, $1M Bitcoin, More AIs Than Humans | EP #296 | Moonshots Live (2026-09-29)](../episodes/2026/2026-09-29--diamandis--cathie-wood-on-tesla-spacex-merger-1m-bitcoin-more.md)
- [How I AI — OpenAI DevDay 2026: Dots, Spaces, and ULTRAFAST (2026-10-01)](../episodes/2026/2026-10-01--howiai--openai-devday-2026-dots-spaces-and-ultrafast.md)
- [a16z — AI, Infrastructure, and the Next Investment Cycle (2026-09-30)](../episodes/2026/2026-09-30--a16z--ai-infrastructure-and-the-next-investment-cycle.md)
- [Every — How Sam Altman Actually Uses AI to Run OpenAI and His Life (2026-09-30)](../episodes/2026/2026-09-30--every--how-sam-altman-actually-uses-ai-to-run-openai-and.md)
- [SaaStr AI — Agent Pricing is Chaos. Here's What We're Seeing From the Buyer Side | The Agents #015 (2026-10-02)](../episodes/2026/2026-10-02--saastr--agent-pricing-is-chaos-here-s-what-we-re-seeing-fr.md)
- [a16z — Why Building an AI Agent Is Easier Than Deploying One (2026-10-02)](../episodes/2026/2026-10-02--a16z--why-building-an-ai-agent-is-easier-than-deploying.md)
- [a16z — Why Specialized AI Could Beat The God Model (2026-10-03)](../episodes/2026/2026-10-03--a16z--why-specialized-ai-could-beat-the-god-model.md)
- [Lenny's Podcast — OpenAI’s Head of ChatGPT: We’re entering a new era of AI (again) | Tibo Sottiaux (2026-10-04)](../episodes/2026/2026-10-04--lenny--openai-s-head-of-chatgpt-we-re-entering-a-new-era.md)
- [How I AI — How the OpenAI team uses ChatGPT Sites daily (2026-10-05)](../episodes/2026/2026-10-05--howiai--how-the-openai-team-uses-chatgpt-sites-daily.md)
- [a16z — Why AI Could Help Players Build the Next Minecraft? (2026-12-01)](../episodes/2026/2026-12-01--a16z--why-ai-could-help-players-build-the-next-minecraft.md)
- [Aakash Gupta — I Met Hims and Hers CPO to Master AI PM | Dheerja Kaur (Hims & Hers CPO) (2026-12-01)](../episodes/2026/2026-12-01--aakash--i-met-hims-and-hers-cpo-to-master-ai-pm-dheerja-ka.md)
- [a16z — Why OpenAI Is Racing to Make Computer Use Superhuman (2026-11-01)](../episodes/2026/2026-11-01--a16z--why-openai-is-racing-to-make-computer-use-superhum.md)
- [a16z — Why AI Could Turn Small Law Firms Into Billion-Dollar Businesses (2026-11-01)](../episodes/2026/2026-11-01--a16z--why-ai-could-turn-small-law-firms-into-billion-dol.md)
- [Every — How a Frontier Team Can Help Your Company Keep Up With AI (2026-10-31)](../episodes/2026/2026-10-31--every--how-a-frontier-team-can-help-your-company-keep-up.md)
- [a16z — The Frontier Ideas a16z Wants to Fund Now | Marc Andreessen, Ben Horowitz & Chris Dixon (2026-10-31)](../episodes/2026/2026-10-31--a16z--the-frontier-ideas-a16z-wants-to-fund-now-marc-and.md)
- [a16z — Why a $1M Startup Wasn’t Worth Building in the Age of AI (2026-10-20)](../episodes/2026/2026-10-20--a16z--why-a-1m-startup-wasn-t-worth-building-in-the-age.md)
- [a16z — What Happens When AI Agents Can Spend Your Money? (2026-10-16)](../episodes/2026/2026-10-16--a16z--what-happens-when-ai-agents-can-spend-your-money.md)
- [Every — Introducing the Every Agent (2026-10-07)](../episodes/2026/2026-10-07--every--introducing-the-every-agent.md)
- [Every — Working With Agents in Slack (2026-12-02)](../episodes/2026/2026-10-11--every--working-with-agents-in-slack.md)
- [SaaStr AI — How Atlassian Ships AI Across 20 Products and 5 Million Users (2026-12-02)](../episodes/2026/2026-10-10--saastr--how-atlassian-ships-ai-across-20-products-and-5-mi.md)
- [Every — OpenAI Dots Took Over Our Company (2026-12-02)](../episodes/2026/2026-10-09--every--openai-dots-took-over-our-company.md)
- [Aakash Gupta — Seriously, Please Watch This Before You Declare n8n Dead (2026-12-02)](../episodes/2026/2026-10-07--aakash--seriously-please-watch-this-before-you-declare-n8n.md)
- [Y Combinator — We Built An AI Coworker At YC That You Can Use For Free (2026-11-29)](../episodes/2026/2026-11-29--yc--we-built-an-ai-coworker-at-yc-that-you-can-use-for.md)
- [SaaStr AI — The Agents Are Routing Around You. Here's What They Actually Pick. (The Agents #019) (2026-12-02)](../episodes/2026/2026-12-02--saastr--the-agents-are-routing-around-you-here-s-what-they.md)
- [Every — How to Run a Conference With Notion and Agents (2026-12-03)](../episodes/2026/2026-12-03--every--how-to-run-a-conference-with-notion-and-agents.md)
- [Every — Readers Don't Trust AI Writing (2026-11-25)](../episodes/2026/2026-11-25--every--readers-don-t-trust-ai-writing.md)
- [Lenny's Podcast — The new rules of product management in the AI era | Sherif Mansour (Head of AI, Atlassian) (2026-11-24)](../episodes/2026/2026-11-24--lenny--the-new-rules-of-product-management-in-the-ai-era.md)
- [Every — Is the SaaSpocalypse Real? With Basecamp CEO Jason Fried (2026-12-04)](../episodes/2026/2026-12-04--every--is-the-saaspocalypse-real-with-basecamp-ceo-jason.md)
- [Aakash Gupta — The Claude Code Setup That Fixes Production While Engineers Sleep (2026-11-23)](../episodes/2026/2026-11-23--aakash--the-claude-code-setup-that-fixes-production-while.md)
- [a16z — Why AI Has DHH Working 16-Hour Days (2026-11-22)](../episodes/2026/2026-11-22--a16z--why-ai-has-dhh-working-16-hour-days.md)
- [Every — Notion’s Founder on the One Thing Your AI Is Missing (2026-11-21)](../episodes/2026/2026-11-21--every--notion-s-founder-on-the-one-thing-your-ai-is-missi.md)
- [How I AI — We built an AI basketball coach with Claude Code (2026-12-07)](../episodes/2026/2026-12-07--howiai--we-built-an-ai-basketball-coach-with-claude-code.md)
- [Aakash Gupta — I Agentified my Entire Customer Feedback Loop (2026-12-08)](../episodes/2026/2026-12-08--aakash--i-agentified-my-entire-customer-feedback-loop.md)
- [Y Combinator — How To Build The Future: Eric Glyman, Co-CEO of Ramp (2026-11-20)](../episodes/2026/2026-11-20--yc--how-to-build-the-future-eric-glyman-co-ceo-of-ramp.md)
- [Every — Giving Everyone AI Tools Isn’t Enough (2026-11-19)](../episodes/2026/2026-11-19--every--giving-everyone-ai-tools-isn-t-enough.md)
- [Y Combinator — The Rise Of AI Coworkers (2026-11-17)](../episodes/2026/2026-11-17--yc--the-rise-of-ai-coworkers.md)
- [SaaStr AI — It Took Us 1,600 Hours to Build 10K. Now it runs go-to-market, finance, and sales. (The Agents #20) (2026-12-09)](../episodes/2026/2026-12-09--saastr--it-took-us-1-600-hours-to-build-10k-now-it-runs-go.md)
- [Peter H. Diamandis — Jensen’s Departure, NVIDIA’s succession plan, AI doomer response, and Demis talks RSI | #311 (Live) (2026-11-16)](../episodes/2026/2026-11-16--diamandis--jensen-s-departure-nvidia-s-succession-plan-ai-doo.md)
