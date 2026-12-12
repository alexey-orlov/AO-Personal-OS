# AI & the PM craft

_status: live theme — how AI reshapes product management work, skills, workflows, and roles_
_slug: ai-and-the-pm-craft_
_updated: 2026-12-12 · 78 insights from 46 episodes_

## The throughline
PMs and full-stack designers gain leverage in the coding-agent era because the gap between "knowing what to build" and "shipping it" collapses. The skill shift is from raw implementation to defining what to build, evaluating quality, and designing where humans and agents collaborate — Shipper bets PMs who "ride the models" out-ship engineers, and an OpenAI PM uses Codex to drive prototypes to 70–80% completion and replace PRDs with runnable artifacts. The same craft scales up the org chart: Customer.io's VP of Product rebuilds a third of an all-hands deck in a morning, but only by treating Claude like an eager junior — rolling context in, forcing clarifying questions, blocking premature deliverables — and the leader's residual value collapses to two choices: *which sources* (recordings, docs, metrics) and *which target form* (deck, Notion page, one-pager). The model-selection beat also sharpens: Fable's "seasoned engineer" verbosity wrecks PRDs, so pair Mythos-class models with cheaper Opus/Sonnet by task type. Ambrosino (OpenAI Codex) sharpens the picture from the supply side: when dozens of people inside a company can stand up polished prototypes from the same idea, implementation is no longer the bottleneck — *curation* is: deciding which of ~90 explorations to keep, fold together, or refine. The same abundance makes design and taste distinctly non-automatable: aesthetic judgment, novelty, and system-level UI coherence lack the grading signals needed to train models to generalize, so models copy patterns (Linear-clone proliferation) but cannot generate the novelty or cross-component semantic reasoning that defines good design. The operational kit that recurs: hyper-literal prompts, screenshots-as-examples, prototypes-not-PRDs, a beginner's mindset, and the discipline to restrain the model until the foundations are set — the non-engineer/non-PM version of this same builder pattern now lives in [Vibe Coding & Non-Technical Builders](vibe-coding-and-non-technical-builders.md).

## Insights

### PMs and full-stack designers will be unusually valuable in near term
Shipper is 'super super bullish on PMs' and full-stack designers because models let them directly prototype, ship, and iterate without large engineering teams; he cites an internal PM who, after getting AI-pilled, ships faster than most engineers by pairing product sense with coding agents. The argument: the skills that matter shift from raw implementation to defining what to build, evaluating quality, and designing interactions where humans and agents collaborate — roles that thrive if people 'ride the models.'
— Lenny's Podcast · 2026-05-26 · guest: Dan Shipper · [▶ 1:08:39](https://www.youtube.com/watch?v=4D3hDmGhFhA&t=4119) · `pi-4D3hDmGhFhA-06`
related: theme → [AI agents & applications](ai-agents-and-applications.md) (coding-agent surfaces), theme → [Leadership, careers & teams](leadership-careers-and-teams.md) (role mix shift)

### Codex lets PMs build functional prototypes to ~70–80% themselves
Rather than only writing specs, the guest uses Codex to generate front-end code and realistic prototypes that reach about 70–80% completion; engineers then take the work the final mile. He points to using Bolt and GitHub-connected workflows so prototypes reuse real components and become the actual starting point for shipping rather than throwaway mockups. This matters because it drastically shortens iteration cycles, reduces designer/engineer blocker time, and changes the PM role toward 'builder + convener.'
— Aakash Gupta · 2026-06-04 · guest: Abby (OpenAI) · [▶ 4:55](https://www.youtube.com/watch?v=j1IOG8WoW1A&t=295) · `pi-j1IOG8WoW1A-01`

### Codex synthesizes many dashboards into a single, automated daily TLDR
Facing seven or eight disparate dashboards (DataBricks, Tableau, etc.), the PM built a single web app powered by Codex that pulls connectors, aggregates metrics, and produces a prioritized 'strengths and risks' TLDR updated every morning. The app reduced hours of manual data wrangling and made cross-country comparisons and peer benchmarking instantly actionable for the team. The non-obvious gain is not just aggregation but automated synthesis — the model surfaces what to focus on, which is not something standard dashboards provide.
— Aakash Gupta · 2026-06-04 · guest: Abby (OpenAI) · [▶ 6:19](https://www.youtube.com/watch?v=j1IOG8WoW1A&t=379) · `pi-j1IOG8WoW1A-02`

### Prototypes are replacing PRDs as the primary communication artifact
Instead of lengthy PRDs, the guest builds interactive prototypes with Codex and pairs them with short companion docs (an FAQ/spec) to answer key questions and guardrails. He argues the end output that drives alignment is the working product; the companion doc preserves metrics, success criteria and compliance needs while the prototype accelerates stakeholder understanding. This flips the traditional PM workflow by prioritizing visual, runnable artifacts over pages of prose when iterating and validating ideas.
— Aakash Gupta · 2026-06-04 · guest: Abby (OpenAI) · [▶ 15:14](https://www.youtube.com/watch?v=j1IOG8WoW1A&t=914) · `pi-j1IOG8WoW1A-03`

### Fable overthinks like a 'seasoned engineer,' producing unreadable specs
Anthropic positions Fable as working "like a seasoned engineer," which the reviewer found led to extremely thorough but dense and hard-to-parse outputs—long Markdown docs with deep internal references that make it difficult to zoom out. In practice that means Fable is great when exhaustive detail and correctness matter, but it's poor for readable PRDs or strategy where clarity and concision are more valuable. The non-obvious consequence: for many product tasks you should pair Fable with cheaper models (Opus/Sonnet) or use those for spec writing and reserve Fable for execution or automated review.
— How I AI · 2026-06-10 · guest: — · [▶ 4:16](https://www.youtube.com/watch?v=IREnr4I89Ho&t=256) · `pi-IREnr4I89Ho-03`
related: [Prototypes are replacing PRDs as the primary communication artifact](#prototypes-are-replacing-prds-as-the-primary-communication-artifact) (same shift, opposite reason — prototypes win because spec prose loses)

### AI can produce an all‑hands deck quickly if guided
Matthew rebuilt about a third of an all‑hands presentation in one morning by first inventorying raw materials (demo day Zoom recording, transcripts, strategy docs), asking Claude to extract timestamps/screenshots and pivot engineering content into the company's strategic themes, then feeding final slide screenshots back into Claude to write the talk track. He insists on order: shape the visuals first (show, don't tell), then generate the talk track last so the narrative complements the slides. The workflow demonstrates how leaders can compress tedious work while preserving narrative quality and audience fit.
— Aakash Gupta · 2026-06-11 · guest: Matthew (Customer.io) · [▶ 4:40](https://www.youtube.com/watch?v=yDeFGKaSoX8&t=280) · `pi-yDeFGKaSoX8-01`
related: [Codex synthesizes many dashboards into a single, automated daily TLDR](#codex-synthesizes-many-dashboards-into-a-single-automated-daily-tldr) (same pattern at the VP level)

### Treat AI like a junior employee that must be restrained
Claude often behaves like an eager junior: it will jump ahead (e.g., generate a full Word pricing doc or invent jargon) without clarifying context, producing costly rework and social mismatches. Matthew avoids this by iteratively rolling context into a session, forcing clarifying questions, and explicitly telling Claude not to generate the next deliverable until the foundations are set. That discipline reduces 'micro‑hallucinations' about process or tone and yields outputs that require less tearing down and rebuilding.
— Aakash Gupta · 2026-06-11 · guest: Matthew (Customer.io) · [▶ 15:28](https://www.youtube.com/watch?v=yDeFGKaSoX8&t=928) · `pi-yDeFGKaSoX8-02`
related: theme → [Vibe Coding & Non-Technical Builders](vibe-coding-and-non-technical-builders.md) (Bryce's hyper-literal prompts are the IC version; Matthew's "block the next deliverable" is the leader version — `pi-EJKwI4m0fZg-04`)

### Leaders' value is choosing sources and target story form
He argues AI has largely commoditized the translation task (turning docs into slides, transcripts into summaries), so the remaining high‑value work for leaders is selecting the right sources (which recordings, docs, metrics) and the right target form (slides, Notion page, one‑pager). Concrete examples: keeping animal‑nicknames out of the public deliverable because of audience baggage, and deciding whether a model should be applied academically or operationalized for the CEO. Getting inputs and outputs right prevents misalignment and ensures AI's transformations are useful.
— Aakash Gupta · 2026-06-11 · guest: Matthew (Customer.io) · [▶ 29:57](https://www.youtube.com/watch?v=yDeFGKaSoX8&t=1797) · `pi-yDeFGKaSoX8-03`
related: theme → [Leadership, careers & teams](leadership-careers-and-teams.md) (the tasks-vs-jobs lens — translation automates, judgment doesn't) · theme → [Product discovery & strategy](product-discovery-and-strategy.md) (input choice as the lever)

### Senior PMs can now build and ship end-to-end production features
With agentic dev tools (e.g., 'Devon'), PMs at Laurel ship full front-end + back-end features themselves — the transcript cites a 'temporary initiatives' feature developed end-to-end by a PM. LLM-based code assistants plus GitHub/Claude integration let PMs own the hardest parts of a feature (content, experience, business logic) while engineers focus on high-leverage architecture. That changes org design: smaller, more senior product teams ('captains') own outcomes rather than handing off work through rigid handoffs.
— Aakash Gupta · 2026-06-24 · guest: JZ (Laurel) · [▶ 24:18](https://www.youtube.com/watch?v=qsDX0PMKcaE&t=1458) · `pi-qsDX0PMKcaE-04`
related: [PMs and full-stack designers will be unusually valuable in near term](#pms-and-full-stack-designers-will-be-unusually-valuable-in-near-term) (Shipper's prediction; Laurel's experience is a live data point — senior PMs are already the 'captains' Shipper foresaw)

### Give your agent one clear metric or goal to optimize
They recommend defining a single objective (10K's phrasing was to "own the number") so the agent's recommendations and actions are goal-directed rather than scattered. Practically, that means feeding it the right data up front—marketing-sourced revenue, pipeline via Salesforce API, campaign and email metrics—so its suggestions prioritize measurable outcomes like pipeline conversion or ticket revenue. Keeping agents narrowly focused also motivates using multiple agents for different functions (marketing, CS, events) rather than one overloaded system.
— SaaStr AI · 2026-06-26 · guest: — · [▶ 8:30](https://www.youtube.com/watch?v=pi_tqHweR70&t=510) · `pi-pi_tqHweR70-02`
related: [Treat AI like a junior employee that must be restrained](#treat-ai-like-a-junior-employee-that-must-be-restrained) (Matthew blocks premature output; 10K's single-metric mandate shows why — without a clear goal the agent sprawls; narrow framing is the input-side enforcement)

### Implementation is cheap; curation and taste are the real bottlenecks
With powerful models available, many people inside companies can stand up polished prototypes quickly, so the costly part is no longer implementation but deciding which of dozens of experiments to keep, fold together, or refine. Ambrosino describes an environment with roughly "90 different explorations" for the same idea and says product work now centers on curation, framing, and deciding what to ship. That matters because companies that can't surface signal from noise will waste resources and ship incoherent experiences despite high output.
— Lenny's Podcast · 2026-06-28 · guest: Andrew Ambrosino (OpenAI) · [▶ 3:20](https://www.youtube.com/watch?v=P3KDebPTUrw&t=200) · `pi-P3KDebPTUrw-01`
related: [Leaders' value is choosing sources and target story form](#leaders-value-is-choosing-sources-and-target-story-form) (Matthew curates which sources and output forms; Ambrosino curates which of many experiments to ship — same curation bottleneck at different abstraction levels) · [Human judgment prevents 'AI slop' and remains essential](#human-judgment-prevents-ai-slop-and-remains-essential) (Foster's AI-slop warning is the same taste-is-non-automatable rule, framed as a PM-skill-rubric requirement)

### Design and taste remain hard to automate and still need humans
He explains that design is harder to grade than code because aesthetic judgment, cultural context, novelty, and abstractions that connect UI to code are difficult to specify as training signals. Models can reproduce patterns (e.g., many sites copying Linear), but design demands novelty and system-level thinking—deciding how components semantically relate across a product—which current models struggle to evaluate and generalize. Therefore human taste and systems judgment remain key differentiators for product outcomes.
— Lenny's Podcast · 2026-06-28 · guest: Andrew Ambrosino (OpenAI) · [▶ 12:53](https://www.youtube.com/watch?v=P3KDebPTUrw&t=773) · `pi-P3KDebPTUrw-03`
related: [PMs and full-stack designers will be unusually valuable in near term](#pms-and-full-stack-designers-will-be-unusually-valuable-in-near-term) (Shipper predicts taste/judgment roles win; Ambrosino explains *why* — design lacks the grading signal to be fully automated) · theme → [Leadership, careers & teams](leadership-careers-and-teams.md) (role specialization: why design depth must survive role collapse)

### Use LLMs as research assistants, not to write your prose (inferred fit)
A writer (Greg) uses AI to gather sources, summarize blog posts, extract all relevant links, and flag TKs, and he runs cultural-sensitivity checks (e.g., when writing about Nagasaki). He explicitly refuses to let the model generate his actual sentences because the emotional, messy labor of writing is where his craft and voice live. This approach shows a practical middle path: leverage AI to collapse research time and reduce error while retaining authorship and the creative labor that produces distinctive writing.
— Every · 2026-07-08 · guest: Greg · [▶ 14:51](https://www.youtube.com/watch?v=7ND0lQmLJlA&t=891) · `pi-7ND0lQmLJlA-01`
related: (inferred fit) [Design and taste remain hard to automate and still need humans](#design-and-taste-remain-hard-to-automate-and-still-need-humans) (same craft-preservation instinct outside the PM role — restrain the model, keep the human-judgment core)

### Designers keep their value because 'taste' resists automation
Mosseri insists designers remain crucial because they provide taste and distinct creative judgment that AI struggles to replicate; he expects many top designers to migrate into product staff roles but believes the craft itself will thrive. He points to the obvious AI 'vibes' in synthetic outputs — you can tell which tool made a piece — and warns that while many can now produce polished things quickly, authentic aesthetic judgment and product strategy will differentiate great work. That implies hiring and career paths should reward taste and cross‑disciplinary influence, not just mechanical production skills.
— Lenny's Podcast · 2026-07-09 · guest: Adam Mosseri (Instagram/Meta) · [▶ 8:39](https://www.youtube.com/watch?v=yQ_EWmtfWvQ&t=519) · `pi-yQ_EWmtfWvQ-02`
related: [Design and taste remain hard to automate and still need humans](#design-and-taste-remain-hard-to-automate-and-still-need-humans) (Ambrosino: design lacks a gradable training signal; Mosseri: taste is visible in the finished product as detectable AI "vibes" — same claim, complementary reasoning)

### Product managers must get technical and orchestrate agents to stay relevant
The speaker argues layoffs are revealing: non-technical PMs are most at risk while PMs who know AI tooling, models and orchestration survive and thrive. He explains 'technical' doesn't mean writing lines of code — it means understanding models, skills, and how to deploy fleets of agents, then applying human judgment to the final 8–10% of quality control. Evidence: he runs multiple products (Aura, New Form, Dream Cut), manages agents and a small team, and says AI removes bureaucracy so PMs' value shifts to strategy, vision and QA.
— Aakash Gupta · 2026-07-09 · guest: Mang (Aura, New Form, Dream Cut) · [▶ 1:06:29](https://www.youtube.com/watch?v=tTTG1Nn-kkw&t=3989) · `pi-tTTG1Nn-kkw-04`
related: [PMs and full-stack designers will be unusually valuable in near term](#pms-and-full-stack-designers-will-be-unusually-valuable-in-near-term) (Shipper's prediction; this is another live practitioner data point for the same "ride the models or fall behind" claim)

### A company knowledge base (layer 3) is the single biggest multiplier for Claude
The knowledge base is where institutional context — strategy docs, org charts, meeting transcripts and people profiles — lives, and it turns Claude from a generic chatbot into a context-aware assistant. The guest built a 'chief of staff' KB that ingests meeting transcripts (Granola/Google Meet), PRDs and Slack threads, stores structured MD files, and surfaced relationship signals (who's an ally) and sensitivity warnings; that contextual grounding produced actionable recommendations that simple chat couldn't. Treating the KB as the priority (and putting it behind a local MCP if you need privacy) transforms recurring automations and agents from brittle to useful.
— Aakash Gupta · 2026-07-13 · guest: Ji Nucla · [▶ 5:52](https://www.youtube.com/watch?v=uEK9ONplfRk&t=352) · `pi-uEK9ONplfRk-01`
related: [Codex synthesizes many dashboards into a single, automated daily TLDR](#codex-synthesizes-many-dashboards-into-a-single-automated-daily-tldr) (same context-grounding-as-multiplier claim, here framed as the KB layer rather than a single automation)

### A single digitized company knowledge store lets AI act like a junior PM
They built a knowledge graph in about five months that links products, teams, contacts, projects and funnel metrics; the team measures "product context coverage" (currently ~54%) and treats it as a KPI. At ~50% the agent can operate as a capable junior product manager (make backlog decisions); at ~70–90% they expect it to start assisting strategy-level decisions—so coverage is both a quality and delegation metric that directly maps to autonomy you can give the AI.
— Aakash Gupta · 2026-08-28 · guest: Mikail (CPO, previously Bolt and Yandex) · [▶ 3:26](https://www.youtube.com/watch?v=zocznD8Z-6k&t=206) · `pi-zocznD8Z-6k-01`
related: [A company knowledge base (layer 3) is the single biggest multiplier for Claude](#a-company-knowledge-base-layer-3-is-the-single-biggest-multiplier-for-claude) (same company-knowledge-graph-as-multiplier thesis, now with a concrete coverage-to-autonomy metric) · theme → [AI agents & applications](ai-agents-and-applications.md) (Laurel's company OS as GitHub-style skill files, the sibling implementation of this same digitized-context bet)

### The CPO must own the agentic operating system, not engineering or IT
Owning the agent lets the CPO iterate rules, imperatives and behavior quickly and ensures the agent impacts product decisions and business outcomes rather than becoming a slow engineering project. He argues this ownership speeds iteration and preserves product accountability—delegating ownership to an ops team costs speed and reduces organizational impact—so the CPO should treat the OS as a core product.
— Aakash Gupta · 2026-08-28 · guest: Mikail (CPO, previously Bolt and Yandex) · [▶ 21:27](https://www.youtube.com/watch?v=zocznD8Z-6k&t=1287) · `pi-zocznD8Z-6k-02`
related: [A single digitized company knowledge store lets AI act like a junior PM](#a-single-digitized-company-knowledge-store-lets-ai-act-like-a-junior-pm) (same episode — this is the org-ownership argument behind that knowledge-graph bet)

### Use the right Claude model: Haiku for volume, Sonnet for most PM work, Opus for edge-case reasoning
Haiku is the fast, low-cost model for high-volume tasks like document triage, tagging or generating many variants; Sonnet is the recommended default for about 90% of PM tasks (drafting PRDs, research synthesis, roadmaps) because it balances cost and quality; Opus is reserved for high-stakes, long-horizon reasoning but can get stuck or hallucinate more easily and is more expensive. The speaker describes switching between them in practice — saving tokens with Haiku for automations, using Sonnet for day-to-day synthesis, and only moving to Opus when deeper multi-step reasoning is required.
— Aakash Gupta · 2026-07-13 · guest: Ji Nucla · [▶ 7:17](https://www.youtube.com/watch?v=uEK9ONplfRk&t=437) · `pi-uEK9ONplfRk-02`

### Scheduled co-work automations can 10x–100x PM productivity by surfacing only what matters
Set up scheduled runs (morning brief, standup brief, end-of-day) that pull Calendar, Gmail, Drive, Jira and Slack via connectors and apply tight output rules (e.g., morning brief <400 words, never invent deadlines). The guest described a morning 'chief of staff' automation that lists top three priorities, relevant inbox items and Jira tickets so she arrives at standup already focused; automations run on a schedule or trigger (and note: desktop app must be on for scheduled runs). This offloads busywork, enforces aggressive filtering, and lets PMs focus on decision-making.
— Aakash Gupta · 2026-07-13 · guest: Ji Nucla · [▶ 16:38](https://www.youtube.com/watch?v=uEK9ONplfRk&t=998) · `pi-uEK9ONplfRk-03`
related: [Codex synthesizes many dashboards into a single, automated daily TLDR](#codex-synthesizes-many-dashboards-into-a-single-automated-daily-tldr) (same scheduled-automation-surfaces-what-matters pattern, generalized from one dashboard app to a full connector-driven morning brief) · theme → [Agent delegation, loops & software factories](agent-delegation-and-loops.md) (this is a PM-specific instance of the general "loop" pattern — trigger + tight success criteria)

### AI PM roles demand probabilistic thinking, data focus, and humility
Gal explains AI PMs face different constraints: solutions are probabilistic (not deterministic), "done" is tied to model accuracy and failure rates rather than a fixed spec, and data becomes part of the product itself. That increases uncertainty and the need for intellectual humility and comfort with ambiguity; his coaching advice is to be honest about gaps in formal AI experience while surfacing any hands-on ML/app work and genuine passion for the space.
— Aakash Gupta · 2026-07-16 · guest: Gal (iGotAnOffer; ex-Google PM) · [▶ 66:28](https://www.youtube.com/watch?v=Fso3Z-DCIkY&t=3988) · `pi-Fso3Z-DCIkY-04`
related: theme → [Leadership, careers & teams](leadership-careers-and-teams.md) (the Google PM interview loop this maps onto, `pi-Fso3Z-DCIkY-03`)

### AI risk-checks removed a key blocker and unlocked the experiment
The head of growth fed the implementation plan to Codex and asked whether it would break the site or leak too much paywalled content; Codex reported no critical issues. That rapid, automated sanity check replaced a long debate about safety and business risk, convincing skeptical stakeholders to let the team run the test. The non-obvious payoff is organizational: a fast, authoritative AI second opinion can resolve subjective disputes and move experiments forward.
— Every · 2026-07-17 · guest: — · [▶ 6:46](https://www.youtube.com/watch?v=u_3q5rMkAds&t=406) · `pi-u_3q5rMkAds-02`

### Persona-driven browser runs produce research-style product critiques
You can prompt Codex to impersonate specific user personas, let it use the app like that persona, and then produce a research-style critique covering friction, delights, and improvements. The host (crediting EJ Lawless) had the agent act as a product manager, an engineer, and a team leader; it exercised the chat/PRD flows and surfaced real handoff problems—like inability to reference one document from another—and UX issues such as slow, opaque loading states. This technique is useful because it simulates fresh eyes across roles and discovers structural breaks in workflows that developers and designers may be blind to.
— How I AI · 2026-07-22 · guest: — · [▶ 12:25](https://www.youtube.com/watch?v=lk63Sl-LRKE&t=745) · `pi-lk63Sl-LRKE-02`
related: [Use LLMs as research assistants, not to write your prose (inferred fit)](#use-llms-as-research-assistants-not-to-write-your-prose-inferred-fit) (same agent-as-research-instrument instinct, applied to product critique rather than writing)

### Product managers will shift to configuring intent, not writing features
When models can digest every sales call, support ticket, email and user trace, James argues the superhuman pattern-detection part of product discovery can be automated. The new role of PMs/CPOs becomes setting the product intent, rules and policies — the 'rule book' — and curating/validating model proposals, rather than being the primary source of feature ideas or PRs. That matters because it reframes hiring, org design and how companies capture customer context: humans guide vision and edge-cases while models handle scale detection and execution.
— Y Combinator · 2026-07-22 · guest: James (PostHog) · [▶ 4:34](https://www.youtube.com/watch?v=ALJQHSgCl2E&t=274) · `pi-ALJQHSgCl2E-03`
related: [Implementation is cheap; curation and taste are the real bottlenecks](#implementation-is-cheap-curation-and-taste-are-the-real-bottlenecks) (Ambrosino's curation bottleneck is the same shift — PM value moves from generating ideas to configuring and validating what the model proposes)

### Grounding via retrieval or tools is the practical cure for hallucination
When correctness matters, the speaker recommends grounding LLM answers by retrieving real content or calling authoritative tools rather than relying on the model's internal probabilities. Practically, the model emits a structured JSON tool call; your application executes the function (e.g., weather, search), returns results to the model, and the model composes a grounded answer — shown in demos that returned population and weather with sources. You should also measure faithfulness (does the answer trace to retrieved text) and retrieval quality as separate evals.
— Aakash Gupta · 2026-07-22 · guest: — · [▶ 36:04](https://www.youtube.com/watch?v=iBKrijO1PBQ&t=2164) · `pi-iBKrijO1PBQ-03`
related: theme → [Model reviews & benchmarks](model-reviews-and-benchmarks.md) (LLMs predict next tokens, not facts — the mechanism behind why grounding is necessary, `pi-iBKrijO1PBQ-01`)

### Route queries to different models to balance cost and quality
Not every query needs the biggest model: a lightweight classifier or embedding match can route trivial requests (e.g., "what is 2+2") to cheap models and reserve large models for complex reasoning. The video demos a router that selects GPT-4-mini for simple math and a larger model for harder tasks, then compares token counts and costs to show how per-call savings scale dramatically over millions of queries. Building an explicit router is a core PM-level trade-off between latency, accuracy, and cost.
— Aakash Gupta · 2026-07-22 · guest: — · [▶ 25:49](https://www.youtube.com/watch?v=iBKrijO1PBQ&t=1549) · `pi-iBKrijO1PBQ-05`
related: [Use the right Claude model: Haiku for volume, Sonnet for most PM work, Opus for edge-case reasoning](#use-the-right-claude-model-haiku-for-volume-sonnet-for-most-pm-work-opus-for-edge-case-reasoning) (same task-fit model-selection discipline — Ji Nucla's is a PM's manual practice, this is the underlying automated-router architecture)

### Memorized knowledge remains faster than asking an AI agent
Collison argues that retrieving knowledge from your own brain — "neuronal lookups" or cognitive L1 cache — is materially faster and allows many more mental 'round trips' than invoking an external model or agent. He notes that even given powerful models, companies like Stripe still place enormous premium on cognitive ability, and he personally prefers to write and reason himself rather than rely on model-generated prose. This matters because it implies AI will be an augmenting tool, not an immediate substitute for deep human expertise in many domains.
— Y Combinator · 2026-07-31 · guest: Patrick Collison (Stripe) · [▶ 2:46](https://www.youtube.com/watch?v=5d6y3poKwK4&t=166) · `pi-5d6y3poKwK4-01`
related: [Design and taste remain hard to automate and still need humans](#design-and-taste-remain-hard-to-automate-and-still-need-humans) (same human-judgment-resists-substitution instinct, here framed as raw cognitive speed rather than aesthetic taste)

### Token-spending is an input; experimentation is the real output
Spending lots of tokens only matters to the extent it enables rapid prototyping and discovery of new use cases; the PM reframes 'token maxing' as a means to accelerate experimentation. Anthropic's culture encouraged company-wide public experiments (a Slack channel, cloud.ai demos like the Golden Gate Bridge quirky feature) where small, repeated interactions produced emergent products and patterns that individual token-use alone wouldn't have revealed. The point: the strategic goal is communal, iterative discovery, not raw token consumption for its own sake.
— Lenny's Podcast · 2026-07-26 · guest: Dan (Anthropic) · [▶ 20:42](https://www.youtube.com/watch?v=tivaWTTVRhY&t=1242) · `pi-tivaWTTVRhY-02`
related: [PMs and managers must be hands-on; 'sweat the tokens' like pixels](#pms-and-managers-must-be-hands-on-sweat-the-tokens-like-pixels) (same episode's practical corollary — experimentation is the goal, hands-on token literacy is how managers stay able to guide it)

### PMs and managers must be hands-on; 'sweat the tokens' like pixels
Hiring and onboarding expectations haven't changed, but success now requires PMs and leaders to be deeply practical with the models: experimenting, reading transcripts, building evals, and shipping features themselves. The guest insists managers should still own workstreams and 'sweat the tokens as much as you sweat the pixels' so they retain the mental model needed to guide teams and make forward-compatible product decisions as models improve.
— Lenny's Podcast · 2026-07-26 · guest: Dan (Anthropic) · [▶ 42:52](https://www.youtube.com/watch?v=tivaWTTVRhY&t=2572) · `pi-tivaWTTVRhY-04`
related: [Token-spending is an input; experimentation is the real output](#token-spending-is-an-input-experimentation-is-the-real-output)

### Interviews now require live AI prototyping, not just product talk
The mock interview forces the candidate to speed-run product sense and then switch to live AI-powered prototyping inside a 28-minute window. He uses a flow: rapid user/problem segmentation → PRD → then parallel prompts across Claude Code, Magic Patterns, and Fable/Lovable to generate multiple UI concepts and HTML. The point: interviewers are evaluating a PM's ability to frame problems quickly and orchestrate models/tools to deliver tangible prototypes, not merely to narrate product strategy.
— Aakash Gupta · 2026-07-29 · guest: Akash (PM candidate) · [▶ 2:23](https://www.youtube.com/watch?v=iNFE_u5hw3U&t=143) · `pi-iNFE_u5hw3U-01`
related: [AI PM roles demand probabilistic thinking, data focus, and humility](#ai-pm-roles-demand-probabilistic-thinking-data-focus-and-humility) (a second practitioner data point on how AI PM interview loops are changing) · theme → [Agent harness engineering](agent-harness-engineering.md) (this episode's harness-building insight, `pi-iNFE_u5hw3U-02`)

### AI can do the middle 60% of prototyping; humans handle edges
The candidate explicitly frames the division of labor: humans should do the initial thinking and final refinement while AI handles the bulk of generation and iteration (the 'middle 60%'). He demonstrates this by writing the PRD, defining weak-connection criteria, then letting models generate five UI concepts and HTML drafts that he reviews and selects from. This matters because it reframes the PM skillset toward rapid problem definition, tooling choices, and judgment rather than hand-coding every detail.
— Aakash Gupta · 2026-07-29 · guest: Akash (PM candidate) · [▶ 4:16](https://www.youtube.com/watch?v=iNFE_u5hw3U&t=256) · `pi-iNFE_u5hw3U-03`
related: [Implementation is cheap; curation and taste are the real bottlenecks](#implementation-is-cheap-curation-and-taste-are-the-real-bottlenecks) (same human-does-the-edges-model-does-the-middle division of labor, here as an explicit interview-round framing)

### AI allows individual contributors to perform product-management tasks quickly
Tom says AI and modern data tools give ICs enormous leverage to pull cohorts, inspect logs, prototype, and estimate effort without a PM acting as a bottleneck. Tools like Hex and conversational models (he mentions Claude) let senior ICs validate hypotheses, forecast impacts, and query the codebase in minutes rather than weeks, which makes hands-on decision-making faster and lowers the need for many junior PMs. This isn't that AI created the idea, but it materially reduces the cost of enabling ICs to do PM-y work.
— Lenny's Podcast · 2026-08-02 · guest: Tom Verrilli (CPO of Whatnot) · [▶ 12:53](https://www.youtube.com/watch?v=ruvis-VWg2s&t=773) · `pi-ruvis-VWg2s-02`
related: theme → [Leadership, careers & teams](leadership-careers-and-teams.md) (Verrilli's structural critique of PM-as-default-layer, this insight's organizational counterpart, `pi-ruvis-VWg2s-01`)

### Engineers are accelerating with AI, and PMs are becoming the bottleneck
Developers who adopt AI tools move much faster, but product managers who don't speed up their product judgment and orchestration become the throughput constraint. The host demonstrates this by showing how Product Mind's skills automate business-level decisions so PMs can match engineering cadence without sacrificing testing, security, or architecture rigor. This matters because faster engineer output without aligned product judgment wastes time building things customers don't need.
— Aakash Gupta · 2026-08-07 · guest: Oji Udezue (3x CPO) · [▶ 3:15](https://www.youtube.com/watch?v=Eo26_4JcyNA&t=195) · `pi-Eo26_4JcyNA-01`
related: [Product managers must get technical and orchestrate agents to stay relevant](#product-managers-must-get-technical-and-orchestrate-agents-to-stay-relevant) (same speeding-up-or-fall-behind claim, here framed as a skills-driven scaffolding practice)

### Collapse PM, design, and engineering artifacts into one shared repo to keep context aligned
Instead of PMs in Notion, designers in Figma, and code in GitHub, the demo shows packaging market research, PRDs, claude MDs, prototypes, tests, and CI into the same Git repo so everyone accesses the same sources of truth. The benefit is shared, auditable context (including 'why' decisions captured by tools like Vibe Memo) and fewer one-off forks; organizations can centralize and govern the skill outputs so learnings spread rather than fragment. This is important for scaling AI-native workflows without losing governance or historical rationale.
— Aakash Gupta · 2026-08-07 · guest: Oji Udezue (3x CPO) · [▶ 54:51](https://www.youtube.com/watch?v=Eo26_4JcyNA&t=3291) · `pi-Eo26_4JcyNA-04`
related: [Senior PMs can now build and ship end-to-end production features](#senior-pms-can-now-build-and-ship-end-to-end-production-features) (Laurel's PM-owns-the-feature pattern generalized into a shared-repo governance discipline) · theme → [Agent harness engineering](agent-harness-engineering.md) (this episode's scaffolding-skill insights, `pi-Eo26_4JcyNA-02,03`)

### Customer discovery is enforced: the plan won't proceed without real recruitable targets
The customer-discovery skill generates a full week plan, interview scripts, a survey, a synthesis template, and time budget, but it refuses to advance unless you supply a confirmed list of recruitable target users. The demo explains the skill treats fewer than five real target contacts as a failure signal, because access to genuine customers is essential to validate hypotheses. That enforces PM fundamentals and prevents building based solely on model output or founder networks.
— Aakash Gupta · 2026-08-07 · guest: Oji Udezue (3x CPO) · [▶ 49:34](https://www.youtube.com/watch?v=Eo26_4JcyNA&t=2974) · `pi-Eo26_4JcyNA-05`

### AI-generated designs have repeatable 'tells' designers must remove
Models tend to produce recognizable, overused patterns — excessive bold weights, many font sizes, purple gradients, extra badges, and gratuitous cards — that make interfaces look "vibecoded" and erode trust, especially for sensitive products like finance. Practical fixes the guest recommends are behavioral guardrails (model instructions) plus manual edits: pull font weights down, constrain to three sizes, delete decorative widgets, and simplify contrast to regain credibility. These small edits consistently transform model output into more intentional, trustworthy interfaces.
— Y Combinator · 2026-08-07 · guest: Stephen (Paper) · [▶ 25:01](https://www.youtube.com/watch?v=P06RgnUKX_I&t=1501) · `pi-P06RgnUKX_I-03`
related: [Designers keep their value because 'taste' resists automation](#designers-keep-their-value-because-taste-resists-automation) (Mosseri's detectable AI "vibes" and Paper's "tells" name the same visible-signature phenomenon) · [Design and taste remain hard to automate and still need humans](#design-and-taste-remain-hard-to-automate-and-still-need-humans) (same non-automatable-taste thesis — this insight supplies the concrete checklist for correcting what taste catches)

### AI will collapse PM, UX, and engineering into a single product builder
Raghavan's core claim is that the linear handoff (PM → UX → engineer) is ending because AI tools let one person perform research, design, and coding tasks. He says startups already show this happening: a single 'product builder' can interview users, draft specs, spin prototypes and ship, which changes hiring ratios and team structure. The implication is product roles will shift from operational execution toward judgment and orchestration.
— Aakash Gupta · 2026-08-24 · guest: Srini Raghavan (Freshworks) · [▶ 3:03](https://www.youtube.com/watch?v=0qNZVlW8IR4&t=183) · `pi-0qNZVlW8IR4-01`
related: [Senior PMs can now build and ship end-to-end production features](#senior-pms-can-now-build-and-ship-end-to-end-production-features) (Laurel's PM-owns-the-feature pattern; Raghavan names the same collapse at the PM/UX/eng handoff level)

### An AI PDLC drafts most of the PRD and grounds it in real customer data
Freshworks built an AI Product Development Life Cycle that runs 12 specialized phases (idea through QA) and includes a 'PRD Genie' that drafts roughly 80% of a PRD in seconds. The system pulls quantitative usage metrics from a data lake covering 75,000 customers, runs competitor and customer-feedback analysis, even writes SQL to extract metrics, and then subjects the draft to a 'CPO check' agent for strategic alignment. That combination of speed plus data grounding is what allows safe, repeatable automation of traditionally manual PM tasks.
— Aakash Gupta · 2026-08-24 · guest: Srini Raghavan (Freshworks) · [▶ 8:02](https://www.youtube.com/watch?v=0qNZVlW8IR4&t=482) · `pi-0qNZVlW8IR4-02`
related: [AI will collapse PM, UX, and engineering into a single product builder](#ai-will-collapse-pm-ux-and-engineering-into-a-single-product-builder) (same episode — this is the concrete tool behind that role-collapse claim) · theme → [Vibe Coding & Non-Technical Builders](vibe-coding-and-non-technical-builders.md) (this episode's non-engineer-prototyping insight, `pi-0qNZVlW8IR4-03`)

### Pay for frontier models where upside is unbounded; cheap models for bounded tasks
For roles or decisions with unbounded economic upside — product decisions, sales closures, high-impact engineering — it's rational to use the highest-quality (frontier) models because even a small IQ gain can be worth large outcomes. Conversely, bounded, precision-focused tasks like finance or close-the-books favor lower-cost open or specialized models where accuracy and predictable unit economics matter more than creative leaps.
— a16z · 2026-08-26 · guest: — · [▶ 7:13](https://www.youtube.com/watch?v=zEZ0rQ8Ef-Y&t=433) · `pi-zEZ0rQ8Ef-Y-03`
— corroborated: Lenny's Podcast · 2026-09-06 · guest: Anish Acharya (a16z) · [▶ video](https://www.youtube.com/watch?v=LdIyXiq2DTY) · `pi-LdIyXiq2DTY-04`
related: [Use the right Claude model: Haiku for volume, Sonnet for most PM work, Opus for edge-case reasoning](#use-the-right-claude-model-haiku-for-volume-sonnet-for-most-pm-work-opus-for-edge-case-reasoning) (same task-fit model-selection principle, here framed as an upside-bounded-vs-unbounded rule rather than a per-tier task list)

### Build and ship small things constantly to learn AI product muscle
His concrete advice to product people is pragmatic: use AI as a tool and launch something tiny and real frequently — he suggests 'ship something once a week' — because building is the fastest way to learn model strengths, UX tradeoffs, and where loops break. He illustrates with a small Codex‑built Mother's Day slideshow that used his texts and photos; it wasn't a company but it taught the workflow and delivered delight. The habit of regular, low‑risk launches trains intuition about where to hand work to agents and where human insight is still required.
— Lenny's Podcast · 2026-09-06 · guest: Anish Acharya (a16z) · [▶ video](https://www.youtube.com/watch?v=LdIyXiq2DTY) · `pi-LdIyXiq2DTY-05`

### Top quant models are opaque but human intuition still provides an edge (inferred fit)
High-performing quant strategies rely on high-dimensional, nonlinear feature combinations that can be effectively predictive even if individual model decisions are hard for humans to parse. The speaker notes the dimensionality is "way past what a human mind can can understand," yet argues humans retain an edge in low-prior or novel situations and that machines amplify human-first principles rather than fully replace them. The takeaway: expect a hybrid where LLMs and neural models expand capabilities while human judgment remains crucial for fuzzier decisions.
— Every · 2026-08-26 · guest: — · [▶ 51:44](https://www.youtube.com/watch?v=IfL_OY-wRBM&t=3104) · `pi-IfL_OY-wRBM-05`
related: (inferred fit) [Memorized knowledge remains faster than asking an AI agent](#memorized-knowledge-remains-faster-than-asking-an-ai-agent) (same human-judgment-resists-substitution instinct, here in a quant-finance decision-making context)

### Design products for models two-to-three months ahead
With model capabilities improving rapidly, Tara says building for today's model or for a year out are both wrong; the practical cadence is about two to three months. Product teams must stay tightly coupled with research roadmaps — e.g., prioritize capabilities researchers are actively improving — and design product constructs that 'get out of the way' of near‑future models. The implication: ship quickly, iterate with live users, and align product choices to the pace of model progress to avoid being obsolete or premature.
— Lenny's Podcast · 2026-08-30 · guest: Tara Seshan (OpenAI product lead) · [▶ 27:21](https://www.youtube.com/watch?v=zMvBMfj4cSQ&t=1641) · `pi-zMvBMfj4cSQ-02`
related: [Knowledge work demands process transparency, not only outputs](#knowledge-work-demands-process-transparency-not-only-outputs) (same episode, the verification-side complement to this build-cadence discipline) · [PMs must test one sharp hypothesis rapidly](#pms-must-test-one-sharp-hypothesis-rapidly) (same episode, same fast-iteration philosophy applied to hypothesis testing rather than model-timing)

### Knowledge work demands process transparency, not only outputs
Unlike code, which can be validated with tests, knowledge work can't be trusted by inspecting only the final deck or memo; you need visibility into the model's reasoning, sources, and intermediate steps. Tara recommends product UX and tooling that expose in‑progress work, citations, chain‑of‑thought and inputs so humans can verify quality, especially for high‑stakes or regulated contexts. That distinction drives different product requirements for 'work mode' (Codex under the hood) versus chat: it's not just power, it's proof of work.
— Lenny's Podcast · 2026-08-30 · guest: Tara Seshan (OpenAI product lead) · [▶ 65:26](https://www.youtube.com/watch?v=zMvBMfj4cSQ&t=3926) · `pi-zMvBMfj4cSQ-03`
related: theme → [Agent harness engineering](agent-harness-engineering.md) (Freshworks' CPO-check review agents are the enforced-structure version of this same trust-through-verification instinct)

### PMs must test one sharp hypothesis rapidly
Seshan says the enduring core of product management is defining the single most important hypothesis and validating it empirically and fast, rather than writing long theoretical theses. At OpenAI this shows up as 'mocks not docs' and shipping early to learn, focusing teams on pointed experiments and quick user feedback loops. The practical effect is PM craft shifts from exhaustive planning to ruthless prioritization of the key risk to test next.
— Lenny's Podcast · 2026-08-30 · guest: Tara Seshan (OpenAI product lead) · [▶ 9:29](https://www.youtube.com/watch?v=zMvBMfj4cSQ&t=569) · `pi-zMvBMfj4cSQ-04`

### A well‑integrated agent can compress a week's PM overhead into a day
Bloom reports that after centralizing context and automating recurring flows with Claude + Co‑work he can complete in a single day what previously took him a full week. The system pulls from Notion, Slack, calendar, meeting transcripts and runs weekly and daily automations that surface priorities and action items, so the coordination work that used to fragment his time is handled by the agent. That frees him for deeper work (customer interviews, research) and is the crux of the productivity claim.
— How I AI · 2026-08-31 · guest: Daniel Bloom (Mio) · [▶ 22:56](https://www.youtube.com/watch?v=p2qmX6TM0kw&t=1376) · `pi-p2qmX6TM0kw-01`
related: theme → [Agent delegation, loops & software factories](agent-delegation-and-loops.md) (this episode's morning-brief/weekly-prep and self-improvement-loop insights, `pi-p2qmX6TM0kw-03,04`) · theme → [Agent harness engineering](agent-harness-engineering.md) (this episode's self-rewrite/deep-integration harness rule, `pi-p2qmX6TM0kw-02`)

### AI mastery is now a baseline expectation for PMs
Zapier has published and updated a four-tier rubric (Unacceptable, Capable, Adaptive, Transformational) that companies are using to evaluate product managers' AI skills. By 2026, basic uses of AI—summaries, drafts, research, simple PRDs—are considered table stakes; managers are expected to go beyond that to reusable specs, rapid prototyping, and extracting user insights at scale. That raises the hiring bar and changes what counts as acceptable PM output.
— Aakash Gupta · 2026-09-24 · guest: Wade Foster (Zapier) · [▶ video](https://www.youtube.com/watch?v=WbvJMnlB6wA) · `pi-WbvJMnlB6wA-01`

### Transformational PMs build agent-driven product factories
The highest tier means designing systems of agents that ingest customer signals, generate hypotheses, produce specs and prototypes, run tests, and either deploy or surface decisions for human gates. Foster shows a five-layer agent architecture and a nightly 'sifting swarm' that aggregates signals from Gong, Zendesk, Reddit and telemetry, then routes prioritized hypotheses into a build-evaluate-fix loop. He claims these pipelines can compress development from about ten days to two, turning product creation into a repeatable factory-like process.
— Aakash Gupta · 2026-09-24 · guest: Wade Foster (Zapier) · [▶ video](https://www.youtube.com/watch?v=WbvJMnlB6wA) · `pi-WbvJMnlB6wA-02`
related: theme → [Agent delegation, loops & software factories](agent-delegation-and-loops.md) (Zapier's nightly sifting-swarm-to-build-loop is the same software-factory pattern applied to product discovery)

### Human judgment prevents 'AI slop' and remains essential
Foster repeatedly warns that handing everything to AI yields mediocre, uninteresting results—what people call 'AI slop'—because models lack product taste and deep customer intuition. The differentiator is combining AI speed with a human's judgment about customer problems and product trade-offs; transparent signaling (e.g., marking how much review a draft had) is also crucial so collaborators know how polished a piece is. In short, AI amplifies, but human curation decides whether outputs are valuable.
— Aakash Gupta · 2026-09-24 · guest: Wade Foster (Zapier) · [▶ video](https://www.youtube.com/watch?v=WbvJMnlB6wA) · `pi-WbvJMnlB6wA-03`
related: [Implementation is cheap; curation and taste are the real bottlenecks](#implementation-is-cheap-curation-and-taste-are-the-real-bottlenecks) (Ambrosino's curation-is-the-bottleneck claim and Foster's AI-slop warning are the same taste-is-non-automatable rule from two different PMs)

### Use a strict iterative workflow: interview → outline → draft → edit (inferred fit)
Their 'compound/compound engineering' workflow breaks writing into discrete phases: brainstorming (they run an AI interview), planning (10% and 30% outlines), section-by-section drafting, then revision with human reviewers and specialized AI skills. The team uses reviewer-personas (Hitchcock, Sorkin, Vonnegut) and tools like Titan Draft and Kate Bench to enforce voice, tighten copy (10–15% cuts), and remove jargon. This modular pipeline prevents dumping large tasks on the model at once and surfaces structural issues early.
— Every · 2026-09-24 · guest: — · anchor: "نبدأ بالعصف الذهني، ثم نمر بمرحلة التخطيط" · [▶ video](https://www.youtube.com/watch?v=OQgO26GvAXM) · `pi-OQgO26GvAXM-03`
related: (inferred fit) [Treat the model as an interviewer, not the sole author](#treat-the-model-as-an-interviewer-not-the-sole-author-inferred-fit) (same episode, the companion technique)

### Treat the model as an interviewer, not the sole author (inferred fit)
Kate demonstrates prompting the model to conduct a question-by-question interview to elicit her ideas and tone, rather than asking it to invent a finished piece. That interview-first method gives outputs shaped by her thinking and makes it easier to guide the model through outline and draft stages. The approach preserves authorial control and reduces the risk that the model will overproduce generic, 'flattened' drafts.
— Every · 2026-09-24 · guest: — · anchor: "أجري مقابلة معي، سؤالًا تلو الآخر" · [▶ video](https://www.youtube.com/watch?v=OQgO26GvAXM) · `pi-OQgO26GvAXM-04`
related: (inferred fit) [Use LLMs as research assistants, not to write your prose (inferred fit)](#use-llms-as-research-assistants-not-to-write-your-prose-inferred-fit) (same craft-preservation instinct — interview the model, keep authorship)

### A PM's core value today is judgment, not project management
Stein argues that with modern tools much of coordination and execution can be automated or delegated, so the irreplaceable skill of a top PM is making high‑quality decisions — exercising taste and judgment. He stresses humility (many decisions will be wrong) but says practicing decision discipline produces the few product choices that determine success. This reframes hiring and development: evaluate a PM on decisive judgment rather than just execution ability.
— Lenny's Podcast · 2026-09-28 · guest: — · [▶ video](https://www.youtube.com/watch?v=sTgM_sbLMNg) · `pi-sTgM_sbLMNg-01`

### AI agents can scale user interviews and automated QA
Stein argues that text interview logs and qualitative feedback can be fed to AI agents to automatically surface jobs‑to‑be‑done and frequent failure modes, and that internal agent systems can detect and even self‑repair defects. He gives concrete examples: using user feedback about backpacks (e.g., 'ask about my child's height') to prioritize fixes, and an internal system ('مضاد الجاذبية') that runs agents to evaluate product responses across scenarios — turning manual QA and small‑sample research into repeatable, large‑scale loops.
— Lenny's Podcast · 2026-09-28 · guest: — · [▶ video](https://www.youtube.com/watch?v=sTgM_sbLMNg) · `pi-sTgM_sbLMNg-04`

### AI creates a new “builder” role that expands, not replaces, jobs
Yehoshua says the dominant narrative that roles will vanish has flipped: AI has enabled a real 'AI builder' role where individuals wear multiple hats (product, design, engineering). She points to startups that hire 'builders' and observes founders have always been multi‑hatters; at scale this trend shows up as PMs, designers, and engineers overlapping tasks rather than being eliminated. The consequence is organizations must deliberately design contribution models and training so builders accelerate work without creating chaos.
— Lenny's Podcast · 2026-09-28 · guest: — · [▶ video](https://www.youtube.com/watch?v=BtK4kFI1LNo) · `pi-BtK4kFI1LNo-01`

### The PM mission stays the same; AI and context change how it's done
Yehoshua emphasizes that a PM's core job—finding product‑market fit, building products customers love, and creating a business—hasn't changed, but the tools and context around that job have. Better AI models plus explicit organizational context (Atlassian's 'graph of teamwork') let PMs extract insight and act faster, but they must focus on what actually helps customers rather than following every new tool. Example: Atlassian's Rovo answered a CEO's question quickly, showing leaders now have immediate access to information but still need change management to ensure adoption.
— Lenny's Podcast · 2026-09-28 · guest: — · [▶ video](https://www.youtube.com/watch?v=BtK4kFI1LNo) · `pi-BtK4kFI1LNo-02`

### PMs writing code can be the fastest path to ship earlier
In Confluence, a PM who had never used a terminal contributed 26 PRs in one month after being given a safe, isolated repo and tooling; the team shipped Remix in 6 weeks and Confluence Slides in 8 weeks versus ~6 months previously. They combined PM coding with LLM‑assisted evals, automated design‑to‑code fixes (14 bugs fixed in an hour), and much faster test creation (half a day → 10 minutes), which materially tightened iteration loops. The lesson: temporary hands‑on work plus deliberate contribution rules can accelerate outcomes while keeping engineers focused on higher‑order tasks.
— Lenny's Podcast · 2026-09-28 · guest: — · [▶ 7:15](https://www.youtube.com/watch?v=BtK4kFI1LNo&t=435) · `pi-BtK4kFI1LNo-03`

### PMs should switch from building to directing as projects mature
The Robo Claw example shows a PM who initially coded to prototype and understand blockers, then deliberately stopped coding to focus on direction, priorities, and removing obstacles once the team scaled. That early hands‑on work improved his ability to unblock the team, and AI agents replaced routine tasks (he stopped writing weekly updates). The non‑obvious point: hands‑on is useful early, but highest impact for a PM is stepping into coordination and strategy at the right stage.
— Lenny's Podcast · 2026-09-28 · guest: — · [▶ video](https://www.youtube.com/watch?v=BtK4kFI1LNo) · `pi-BtK4kFI1LNo-04`

### Automating execution can sever the learning loop
He warns that automating repeatable tasks with AI risks disconnecting building (execution) from the learning that informs future product decisions. As an example, Linear uses 'Linear loop' to investigate errors via DataDog and Sentry and generate fixes that engineers only verify; this saves time but reduces the hands‑on problem exploration that trains judgment. If teams stop learning from the work they do, they risk losing their domain advantage over time.
— Lenny's Podcast · 2026-09-29 · guest: — · [▶ video](https://www.youtube.com/watch?v=Zn9NZ-r1-C4) · `pi-Zn9NZ-r1-C4-02`

### Automate routine tasks; reinvest time into customer learning
Saarinen recommends automating well‑known, low‑learning tasks and then deliberately using the freed time for customer-facing activities, exploration, and quality improvement. At Linear they centralize customer signals into a context repository, run daily AI summaries, assign agents to surface interesting items, and run rituals like 'Wednesday quality' and open 'feature reviews' so the whole team learns together. The payoff is amplified team judgment and better products, not just higher output.
— Lenny's Podcast · 2026-09-29 · guest: — · [▶ video](https://www.youtube.com/watch?v=Zn9NZ-r1-C4) · `pi-Zn9NZ-r1-C4-03`

### AI augments but does not replace the PM role
Panelists describe a concrete case where a PM lead stepped in and fixed communications, deliverables, and cross-team coordination that Claude alone did not provide; after that the IC engineer acknowledged the PM's value. The argument is that even with agent capabilities, organizations need someone to convene stakeholders, make trade-offs, and ensure follow-through — responsibilities models don't yet handle (scheduling, organizational authority, final decisions). This matters because teams that assume models remove the need for PMs risk gaps in alignment, safety reviews, and customer enablement.
— Lenny's Podcast · 2026-09-29 · guest: — · [▶ video](https://www.youtube.com/watch?v=sEXdyK6woKU) · `pi-sEXdyK6woKU-01`

### Product work now requires continuous re-learning every few months
Speakers emphasize that underlying models and capabilities evolve rapidly — the transcript notes that where technology used to change in 5–10 years, now it can change every two months — so product teams must repeatedly discard assumptions and re-test designs. As a result, old PM skills (e.g., agonizing over exact button placement) are less valuable than the ability to run fast experiments, tolerate uncertainty, and pivot when model behavior shifts. That changes hiring, expectations, and how teams prioritize stability versus exploration.
— Lenny's Podcast · 2026-09-29 · guest: — · [▶ video](https://www.youtube.com/watch?v=sEXdyK6woKU) · `pi-sEXdyK6woKU-02`

### Pause-and-revisit experiments: a disciplined evaluation strategy
Anthropic describes placing projects on hold as a valid tactic when models aren’t yet capable, then rerunning the same eval harness as models improve (they cite a jump when '3.7 computer use' models arrived). This practice preserves learnings, reduces wasted engineering cycles, and surfaces when a capability has genuinely become practical rather than chasing immature behavior. The non-obvious takeaway is that stopping work temporarily can be progress — it’s an organized way to wait for model capability improvements while keeping the experiment alive.
— Lenny's Podcast · 2026-09-29 · guest: — · [▶ video](https://www.youtube.com/watch?v=sEXdyK6woKU) · `pi-sEXdyK6woKU-04`

### Specs-in-Git and a Team OS accelerate iteration for AI products
Instead of long PRD cycles, Hims' teams check clinical protocols and specs into Git, auto-generate PRs and iterate rapidly—moving from spec to code in hours or minutes—while keeping planning and regulatory review where necessary. That code-centric workflow plus a shared context layer (single sources for experiments, monitoring, and decisions) reduces handoffs, keeps legal/clinical partners embedded, and speeds experimentation—though company-level planning still uses more traditional cadence. The approach treats clinical protocols as code, enabling repeatable, auditable changes important in regulated healthcare.
— Aakash Gupta · 2026-12-01 · guest: Dheerja Kaur (Hims & Hers CPO) · [▶ 22:05](https://www.youtube.com/watch?v=OSnO198v4HA&t=1325) · `pi-OSnO198v4HA-04`

### Top candidates use AI as a thought partner with a human-in-the-loop
Strong submissions constrain AI to proposal/suggestion roles and set hard rules and escalation paths so humans make final decisions, which limits hallucination risk and demonstrates production maturity. The incident-triage POC example showed a candidate who explicitly separated POC vs production needs, required AI suggestions to pass thresholds, included audit trails and compliance quotes, and kept humans as the final arbiters—this level of operational detail won shortlist attention.
— Aakash Gupta · 2026-11-01 · guest: Sumanth · [▶ 16:08](https://www.youtube.com/watch?v=Jz2cFhcohm0&t=968) · `pi-Jz2cFhcohm0-02`

### Evals and product economics determine whether AI features are viable
Many candidates stop after claiming accuracy gains; the hiring signal that separates good from elite is an explicit evaluation methodology and cost model (e.g., cost-per-request, telemetry, success metrics). The speaker emphasizes that 'that 20%'—the evals and economics—is often missed, and decks that include realistic eval plans and economics are far more likely to survive automated and human screening.
— Aakash Gupta · 2026-11-01 · guest: Sumanth · [▶ 19:52](https://www.youtube.com/watch?v=Jz2cFhcohm0&t=1192) · `pi-Jz2cFhcohm0-03`
related: theme → [Hiring & recruiting craft](hiring-and-recruiting-craft.md) (same episode's homework-selection advice)

### AI skills are already demanded in a large share of PM jobs
Ankut analyzed 12,500 real job descriptions and found that for more than 30% of PM openings employers explicitly ask for AI-related skills; companies value not just tool knowledge but AI judgment about what problems to solve. That demand translates to a measurable pay premium: AI/AI‑adjacent PM roles commonly pay 20%+ more than traditional PMs, with U.S. medians around $195k and senior/leader roles reported in ranges up to $250k–$560k (and top labs reaching 800k–900k). In India he cites starter offers ~12–16 LPA and senior total comp at leading firms that can approach high six figures in rupees, showing this is global, not just Silicon Valley, demand.
— Aakash Gupta · 2026-10-10 · guest: Ankut Shukla (Hello PM) · [▶ 3:57](https://www.youtube.com/watch?v=vTGNp7iqsLY&t=237) · `pi-vTGNp7iqsLY-01`

### The real hireable skill is choosing the right AI use case, not prompt tricks
Across the job descriptions Ankut found that the highest-value skill employers want is 'identifying the right use case for AI' — the product judgment that decides which problems should (and should not) be solved with AI. He argues the non-obvious ROI: engineering and prompt-work can be outsourced or handled by engineers, but companies pay a premium for PMs who can map business problems to AI possibilities, quantify expected ROI, and design workflows that actually deliver value.
— Aakash Gupta · 2026-10-10 · guest: Ankut Shukla (Hello PM) · [▶ 25:44](https://www.youtube.com/watch?v=vTGNp7iqsLY&t=1544) · `pi-vTGNp7iqsLY-02`

### Follow a practical tooling ladder: prompts → skills → connectors → production
Ankut lays out a five‑level model: level 0 = ad‑hoc prompting, level 1 = reusable prompts/custom GPTs or Google Gems, level 2 = skills + connectors (e.g., Gmail, Slack, Amplitude) for automation, level 3 = white‑coding/low‑code (Google AI Studio) and level 5 = full production with cursor/MCPS and cloud infra. The implication is tactical: prove use cases and ROI before investing in deep engineering; big ROI comes from packaging repeatable prompts into skills and wiring data/connectors, not chasing every new tool.
— Aakash Gupta · 2026-10-10 · guest: Ankut Shukla (Hello PM) · [▶ 26:53](https://www.youtube.com/watch?v=vTGNp7iqsLY&t=1613) · `pi-vTGNp7iqsLY-04`

### Mastering agent evals is a direct path to outsized AI PM compensation
The video ties the skillset to career upside: PMs who can identify agent opportunities, set rigorous evals, and scale them with decision models become highly valuable and command principal‑level pay at big tech. Mahesh gives compensation ranges for principal/senior AI PM roles (e.g., roughly $750k–$1.2M and upward into the $1.2M–$2M+ bands at higher levels) and argues that those who can deliver measurable ROI (reduced costs, reliable production agents) will capture much of that value. He prescribes a practical roadmap—learn harnesses, ship case studies, instrument eval pipelines, and build GTM/pricing—to reach those levels.
— Aakash Gupta · 2026-11-25 · guest: Mahesh · [▶ 123:28](https://www.youtube.com/watch?v=MnGPn36NgK8&t=7408) · `pi-MnGPn36NgK8-05`

### A PM's job is building a shared brain, not owning decisions
Mansour tells PMs to 'run away from your Jira backlog.' If you think one card matters more than another, it's because you hold context your team lacks, and your job is to transfer it so engineers and designers can decide for themselves. He names three context types to keep filling: customer, product/market, and business. One tactic is never doing customer interviews without engineers in the room. In 2010, an engineer watched Confluence customers mark tasks with red and green star icons and proposed in-document checkboxes, a concept that didn't yet exist on the web; a usage dashboard would only have suggested 'ship more icons.'
— Lenny's Podcast · 2026-11-24 · guest: Sherif Mansour (Atlassian) · [▶ 2:46](https://www.youtube.com/watch?v=hRtmV1mCBSE&t=166) · `pi-hRtmV1mCBSE-01`

### Cheap AI throughput makes PMs more needed, not less
Lenny's job-market data shows PM openings outpacing every other role, with only about 108 open user-research roles globally. Atlassian tested the 'everyone becomes an AI builder' thesis by forming squads with no PM or designer. The squads felt blazingly fast for a few weeks, but after about a month everyone drifted back to their traditional jobs. One participant explained: 'throughput's not our problem. Direction's our problem.' This led to Mansour's internal mantra, 'direct the ship, don't row it.' The exception is startups and zero-to-one projects, where everyone should build.
— Lenny's Podcast · 2026-11-24 · guest: Sherif Mansour (Atlassian) · [▶ 25:05](https://www.youtube.com/watch?v=hRtmV1mCBSE&t=1505) · `pi-hRtmV1mCBSE-02`
related: [Speed now beats deliberation because the real cost is not building](product-discovery-and-strategy.md#speed-now-beats-deliberation-because-the-real-cost-is-not-building) (Product discovery & strategy)

### AI amplifies strengths and weaknesses, so specialists still matter
Mansour cites the Balsamiq mockup era: everyone could suddenly make mockups, yet PMs turned out to be 'some of the worst solution designers in the world.' He sees the same pattern with AI prototyping. Each role's circle on the Venn diagram grows, but the circles don't overlap or compress, because you can only push AI as far as your own domain expertise. That is why he sees taste-driven 'artist' PMs trending up, one of three archetypes alongside scientists (hypothesis/A-B testing) and general managers (TAM, revenue). He believes design is underpriced right now, since experience becomes the differentiator when everyone has the same intelligence.
— Lenny's Podcast · 2026-11-24 · guest: Sherif Mansour (Atlassian) · [▶ 27:55](https://www.youtube.com/watch?v=hRtmV1mCBSE&t=1675) · `pi-hRtmV1mCBSE-03`
related: [When anyone can add features, products risk 'suburban sprawl'](#when-anyone-can-add-features-products-risk-suburban-sprawl) · [Taste, not code, is now the scarce input and the moat](moats-and-defensibility.md#taste-not-code-is-now-the-scarce-input-and-the-moat) (Moats & Defensibility in the AI Era)

### Cheap exploration turns pitches into demos and 'what if' into 'let's find out'
Shape Up used to be about carefully shaping a bet before committing six weeks to it. Now, when an employee has an idea, Fried tells them to spend two days building it so the team can review something real rather than an abstract pitch. He ties this back to 37signals' first book, Getting Real, which warned that pitches and sketches create 'illusions of agreement.' The ambition level has jumped too. 37signals is rebuilding its Hey email app as six native apps at once in about 10 weeks, which would previously have been done one platform at a time over a year or more.
— Every · 2026-12-04 · guest: Jason Fried (37signals / Basecamp) · [▶ 15:48](https://www.youtube.com/watch?v=8EVMh017XPk&t=948) · `pi-8EVMh017XPk-01`

### When anyone can add features, products risk 'suburban sprawl'
Support staff at Basecamp now submit their own PRs with Claude, fixing bugs customers report. Fried sees a downside: if everyone can throw things into the product, it loses its edges and coherence. He wants products to feel like tight city neighborhoods where everything is a minute away, not sprawling suburbs. That makes discernment, deciding what gets in and in what shape, the skill to sharpen most now that almost anything can be built.
— Every · 2026-12-04 · guest: Jason Fried (37signals / Basecamp) · [▶ 13:13](https://www.youtube.com/watch?v=8EVMh017XPk&t=793) · `pi-8EVMh017XPk-02`
related: [Taste, not code, is now the scarce input and the moat](moats-and-defensibility.md#taste-not-code-is-now-the-scarce-input-and-the-moat) (Moats & Defensibility in the AI Era) · [AI amplifies strengths and weaknesses, so specialists still matter](#ai-amplifies-strengths-and-weaknesses-so-specialists-still-matter)

### AI raises the bar on PM judgment, and Atlassian now interviews for it
Building used to limit you to prioritizing a few things. Now you can build almost anything, so you have to choose among potentially infinite options, which takes a much deeper understanding of the customer problem. AI capability should also be part of the definition of done, for example asking how a feature is exposed to MCP and agents, rather than bolted on afterward. Atlassian is piloting an 'AI fluency' interview that tests judgment, curiosity and how candidates help others work better with AI. Live AI exercises turned into awkward one-shot prompting under pressure. Talking through how a candidate's approach has evolved has worked better.
— Aakash Gupta · 2026-12-08 · guest: Avinash Zelenko (Atlassian) · [▶ 40:42](https://www.youtube.com/watch?v=k7bTg1mmwUA&t=2442) · `pi-k7bTg1mmwUA-06`

### Bottleneck shifts from execution to intent, alignment and taste
With execution abundant, failures come from poorly specified goals rather than poor execution. Defining KPIs for fuzzy areas like marketing becomes the hard work. On the Grockbot team, someone often already has a weekend PR for whatever is being discussed. Merging it all would create a 'Frankensteiny' product, so the real work is agreeing on vision. Their rule of thumb: routine bugs from thousands of daily feedback items get auto-fixed and shipped at 3am by an agent called Sandy. User-facing changes require extended dogfooding, and anything without clear internal product-market fit doesn't ship. Lauren points her factories at maintenance, not feature invention.
— Y Combinator · 2026-11-17 · guest: Lauren (Grockbot), Roman (Grockbot) · [▶ 39:28](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=2368) · `pi-y1-9yeYLJUo-05`
— also: Y Combinator · 2026-11-16 · guest: Lauren (Grokbot), Roman (Grokbot) · [▶ 39:28](https://www.youtube.com/watch?v=JpJUHOe8bDo&t=2368) · `pi-JpJUHOe8bDo-06` (corroboration; re-cut of the same YC Grokbot episode)

### With cheap prototyping, product taste is now the key PM skill
Engineers who go off for a few days ('let them cook') return with prototypes that redefine ideas. Alex Cornell's first working Muse prototype was built in days and fixed five minutes before a board meeting. Teams now debate concrete builds instead of abstract specs, without months of sunk cost. Only about four PMs built Muse, often joining only when zero-to-one work moved toward launch. Because AI makes it easy to ship slop, Sarantakos says the PM's main job is holding a high bar of taste and representing the customer.
— Lenny's Podcast · 2026-11-17 · guest: Mona Sarantakos (Meta) · [▶ 1:05:23](https://www.youtube.com/watch?v=WY0cdD4gNoQ&t=3923) · `pi-WY0cdD4gNoQ-07`

### Identifying the problem, not writing code, is now the bottleneck
Curtis argues that companies set up product and design orgs as an 'insurance cost.' They existed so that every hour an engineer spent at a keyboard would reliably produce impactful output. As the cost of implementation falls toward zero, that insurance matters less, and it makes sense to hand tools directly to the people who know the customer. In 15 months, Nursa cut more than $1M in non-headcount opex and reduced its reliance on third-party vendors by more than 80%.
— Every · 2026-11-16 · guest: Curtis (Nursa), Lauren (Lovable) · [▶ 14:12](https://www.youtube.com/watch?v=Q-IcEcSXN1I&t=852) · `pi-Q-IcEcSXN1I-02`

### AI lets a 1-PM, 3-5-engineer pod match a 25-engineer team
At Uber, Greiner found the typical 1 PM to 3-4 engineers ratio left PMs inventing process. His most productive stretch was supporting about 25 engineers, when there was no room for anything but shipping. AI now lets a small pod produce that 25-engineer output. The PM's job becomes keeping up, filling gaps in design and product marketing, and making sure fast-shipped features stay cohesive rather than a stream of customer requests. At his four-person startup, building is easy. The hard part is choosing what to build, so the team spends its time in recorded whiteboard debates that AI skills turn into PRDs and Linear tasks.
— Aakash Gupta · 2026-11-16 · guest: Greg Greiner (Woven) · [▶ 41:29](https://www.youtube.com/watch?v=JpyhPePe150&t=2489) · `pi-JpyhPePe150-06`

## Related themes
- [AI agents & applications](ai-agents-and-applications.md) — the surfaces PMs build in
- [Leadership, careers & teams](leadership-careers-and-teams.md) — how the manager/IC mix is shifting alongside
- [Product discovery & strategy](product-discovery-and-strategy.md) — feature differentiation is dead; moats sit elsewhere
- [Vibe Coding & Non-Technical Builders](vibe-coding-and-non-technical-builders.md) — child theme; split off 2026-08-25. The non-engineer/non-PM builder pattern (hobbyists, ops/consulting staff, editorial teams, makers) moved there; PM-specific AI craft stays here.

## Source episodes
- [Lenny's Podcast — What it takes to be a top PM today | Robby Stein (Google Search) (2026-09-28)](../episodes/2026/2026-09-28--lenny--what-it-takes-to-be-a-top-pm-today.md)
- [Lenny's Podcast — Roles aren't converging—they're expanding | Tamar Yehoshua (Atlassian CPO) (2026-09-28)](../episodes/2026/2026-09-28--lenny--roles-aren-t-converging-they-re-expanding.md)
- [Every — LIVE: How Professional Writers Write with AI | Write-along (2026-09-24)](../episodes/2026/2026-09-24--every--live-how-professional-writers-write-with-ai.md)
- [Lenny's Podcast — Why companies are becoming a series of loops | Anish Acharya (a16z) (2026-09-06)](../episodes/2026/2026-09-06--lenny--why-companies-are-becoming-a-series-of-loops.md)
- [How I AI — I built a Claude Cowork system that does a week of PM work in a day (2026-08-31)](../episodes/2026/2026-08-31--howiai--i-built-a-claude-cowork-system-that-does-a-week-of-pm-work-in-a-day.md)
- [Aakash Gupta — How to build a Company Operating System with Hermes and OpenClaw (2026-08-28)](../episodes/2026/2026-08-28--aakash--how-to-build-a-company-os-hermes-openclaw.md)
- [a16z — The State of AI: Models, Moats, and the Consumer Renaissance (2026-08-26)](../episodes/2026/2026-08-26--a16z--the-state-of-ai-models-moats-consumer-renaissance.md)
- [Every — Why This $10B Hedge Fund Made AI Training Mandatory (Best of the Pod) (2026-08-26)](../episodes/2026/2026-08-26--every--why-10b-hedge-fund-made-ai-training-mandatory.md)
- [Aakash Gupta — Product Managers will be replaced by Product Builders -$3.4B CPO, Srini Raghavan (Freshworks) (2026-08-24)](../episodes/2026/2026-08-24--aakash--product-managers-will-be-replaced-by-product-builders.md)
- [Y Combinator — How To Design In The Agent Era (2026-08-07)](../episodes/2026/2026-08-07--yc--how-to-design-in-the-agent-era.md)
- [Aakash Gupta — Use these skills to supercharge your claude code setup | Oji Udezue | 3x CPO (2026-08-07)](../episodes/2026/2026-08-07--aakash--use-these-skills-to-supercharge-claude-code.md)
- [Lenny's Podcast — This CPO regrets that product management exists | Tom Verrilli (CPO of Whatnot) (2026-08-02)](../episodes/2026/2026-08-02--lenny--this-cpo-regrets-that-product-management-exists.md)
- [Y Combinator — Patrick Collison: "What If You Succeed?" (2026-07-31)](../episodes/2026/2026-07-31--yc--patrick-collison-what-if-you-succeed.md)
- [Aakash Gupta — The New AI PM Interview Round Where You Build Live, Not Just Talk (2026-07-29)](../episodes/2026/2026-07-29--aakash--new-ai-pm-interview-round-build-live.md)
- [Lenny's Podcast — Anthropic's first technical PM on token maxing, the jagged edge, and living in the future (2026-07-26)](../episodes/2026/2026-07-26--lenny--anthropics-first-technical-pm-token-maxing-jagged-edge.md)
- [How I AI — I let Codex control my browser so I don't have to (2026-07-22)](../episodes/2026/2026-07-22--howiai--i-let-codex-control-my-browser-so-i-dont-have-to.md)
- [Y Combinator — Why Ambitious Startup Ideas Are Actually Easier To Sell (2026-07-22)](../episodes/2026/2026-07-22--yc--why-ambitious-startup-ideas-easier-to-sell.md)
- [Aakash Gupta — Prepare for this round before your next AI PM interview... (2026-07-22)](../episodes/2026/2026-07-22--aakash--prepare-for-your-next-ai-pm-interview-round.md)
- [Every — I Vibecoded This Feature Using Codex (2026-07-17)](../episodes/2026/2026-07-17--every--i-vibecoded-this-feature-using-codex.md)
- [Aakash Gupta — The Ex-Google PM Secret to Landing the Offer (2026-07-16)](../episodes/2026/2026-07-16--aakash--ex-google-pm-secret-landing-the-offer.md)
- [Lenny's Podcast — Adam Mosseri: AI is a tailwind for authenticity (2026-07-09)](../episodes/2026/2026-07-09--lenny--adam-mosseri-ai-tailwind-for-authenticity.md)
- [Every — How a Writer Uses AI Without Losing His Voice (2026-07-08)](../episodes/2026/2026-07-08--every--how-a-writer-uses-ai-without-losing-his-voice.md)
- [Lenny's Podcast — The AI paradox: More automation, more humans, more work (2026-05-26)](../episodes/2026/2026-05-26--lenny--ai-paradox-more-automation-more-humans.md)
- [Aakash Gupta — I Made an OpenAI PM Teach Me Codex For 67 Minutes (2026-06-04)](../episodes/2026/2026-06-04--aakash--openai-pm-teach-codex-67-min.md)
- [How I AI — Claude Fable 5 - is this Mythos model worth the wait? (2026-06-10)](../episodes/2026/2026-06-10--howiai--claude-fable-5-mythos-worth-the-wait.md)
- [Aakash Gupta — The Claude Workflow Nobody at the VP Level Is Showing You (Customer.io) (2026-06-11)](../episodes/2026/2026-06-11--aakash--claude-workflow-vp-level-customerio.md)
- [Aakash Gupta — The GitHub Repo That Runs Her $100M Startup (2026-06-24)](../episodes/2026/2026-06-24--aakash--the-github-repo-that-runs-her-100m-startup.md)
- [SaaStr AI — How to Build Your Own AI VP of Marketing Step-by-Step (2026-06-26)](../episodes/2026/2026-06-26--saastr--how-to-build-your-own-ai-vp-of-marketing.md)
- [Lenny's Podcast — OpenAI Codex lead on the new shape of product work | Andrew Ambrosino (2026-06-28)](../episodes/2026/2026-06-28--lenny--openai-codex-lead-on-the-new-shape-of-product-work.md)
- [Aakash Gupta — Everyone's Using Claude. This PM Tool Does More (2026-07-09)](../episodes/2026/2026-07-09--aakash--everyones-using-claude-this-pm-tool-does-more.md)
- [Aakash Gupta — The Claude Setup That Let a PM Beat 30 Engineering Teams (2026-07-13)](../episodes/2026/2026-07-13--aakash--claude-setup-pm-beat-30-engineering-teams.md)
- [Aakash Gupta — Zapier's CEO Will Grade Your AI PM Skills Live | Wade Foster (2026-09-24)](../episodes/2026/2026-09-24--aakash--zapiers-ceo-will-grade-your-ai-pm-skills-live.md)
- [Lenny's Podcast — Context is now the product: Product leadership when software can build itself | Karri Saarinen (2026-09-29)](../episodes/2026/2026-09-29--lenny--context-is-now-the-product-product-leadership-when.md)
- [Lenny's Podcast — Why Claude can’t be your PM (yet) | Anthropic CPO Panel (2026-09-29)](../episodes/2026/2026-09-29--lenny--why-claude-can-t-be-your-pm-yet-anthropic-cpo-pane.md)
- [Aakash Gupta — I Met Hims and Hers CPO to Master AI PM | Dheerja Kaur (Hims & Hers CPO) (2026-12-01)](../episodes/2026/2026-12-01--aakash--i-met-hims-and-hers-cpo-to-master-ai-pm-dheerja-ka.md)
- [Aakash Gupta — Masterclass: Interview Homework for PMs (2026-11-01)](../episodes/2026/2026-11-01--aakash--masterclass-interview-homework-for-pms.md)
- [Aakash Gupta — If This Video Doesn’t Make You a Product Builder, I’ll Delete My Channel (2026-12-02)](../episodes/2026/2026-10-10--aakash--if-this-video-doesn-t-make-you-a-product-builder-i.md)
- [Aakash Gupta — FAANG PM Reveals How to Build & Evaluate AI Agents (and Get Paid $1M+) (2026-11-25)](../episodes/2026/2026-11-25--aakash--faang-pm-reveals-how-to-build-evaluate-ai-agents-a.md)
- [Lenny's Podcast — The new rules of product management in the AI era | Sherif Mansour (Head of AI, Atlassian) (2026-11-24)](../episodes/2026/2026-11-24--lenny--the-new-rules-of-product-management-in-the-ai-era.md)
- [Every — Is the SaaSpocalypse Real? With Basecamp CEO Jason Fried (2026-12-04)](../episodes/2026/2026-12-04--every--is-the-saaspocalypse-real-with-basecamp-ceo-jason.md)
- [Aakash Gupta — I Agentified my Entire Customer Feedback Loop (2026-12-08)](../episodes/2026/2026-12-08--aakash--i-agentified-my-entire-customer-feedback-loop.md)
- [Lenny's Podcast — Meta’s Muse: How we launched the most successful consumer product this year | Mona Sarantakos (2026-11-17)](../episodes/2026/2026-11-17--lenny--metas-muse-how-we-launched-the-most-successful.md)
- [Y Combinator — The Rise Of AI Coworkers (2026-11-17)](../episodes/2026/2026-11-17--yc--the-rise-of-ai-coworkers.md)
- [Every — Your Next Software Builder Already Works for You (2026-11-16)](../episodes/2026/2026-11-16--every--your-next-software-builder-already-works-for-you.md)
- [Aakash Gupta — Build a Claude Code Agent That Talks to Your Churned Customers (2026-11-16)](../episodes/2026/2026-11-16--aakash--build-a-claude-code-agent-that-talks-to-your-churn.md)
- [Y Combinator — Grok Bot: What Changes When You Can Build AI Teammates (2026-11-16)](../episodes/2026/2026-11-16--yc--grok-bot-what-changes-when-you-can-build-ai-teamma.md)
