# Vibe Coding & Non-Technical Builders

_status: live theme — how non-engineers and non-PMs use AI as a stepwise architect and engineer to independently design, build, and ship real production apps, automations, and hardware_
_slug: vibe-coding-and-non-technical-builders_
_updated: 2026-12-11 · 28 insights from 18 episodes_

## The throughline
Across hobbyists, consulting/ops staff, editorial teams, and makers, a repeatable pattern emerges: AI collapses the execution gap between "I have an idea" and "it's shipped" for people with no formal engineering background. Bryce ships a production iPhone app to the App Store using Claude in a three-tier workflow — plan mode for a stepwise checklist, Claude Code for snippets, and the terminal for execution — paired with hyper-literal prompting and a deliberate beginner's mindset. The same pattern generalizes past apps: Lovable's Elena Verna cites a student reaching $130k ARR in 30 days; Every's Head of Consulting delegates an overnight CRM build to Codex; an editorial team turns a vague feature idea into an engineer-actionable spec via deep research, then practices on personal side projects (build-your-own-CMS) before touching production code; and a maker wires a Raspberry Pi to a thermal printer using Cursor as a conversational design partner. The throughline is architectural, not just executional: AI supplies the technical judgment (what to build, in what order, with what stack) that these builders lack, while they supply the idea, the persistence to iterate, and — per Bryce's and the editorial team's shared instinct — the discipline to practice on low-stakes projects first.

## Insights

### Codex + Sites enable end-to-end app building from intent to deployment
Codex understands developer intent and can generate a complete Site that uses connectors (Notion, Slack, Snowflake) when asked, and Sites handle publishing and hosting, so the workflow goes from a natural-language request to a live app. Kat describes Codex asking follow-ups, wiring connectors automatically, and then Sites taking care of deployment and storage, which shortens prototype-to-production cycles. The non-obvious gain is reducing the manual glue work (file uploads, hosting, connector wiring) that usually slows internal tooling.
— How I AI · 2026-10-05 · guest: Kat (Product Manager, Sites) · [▶ 6:48](https://www.youtube.com/watch?v=kz5Cpomk3HA&t=408) · `pi-kz5Cpomk3HA-06`

### Non‑engineers can build end‑to‑end web features via Grokbot
A SpaceX AI designer used Grokbot to create a personal "check‑in" pipeline that takes a photo or place name, queries Google Places for coordinates, processes and stylizes the image (perspective correction, people removal, 3D clay miniature render), and publishes the result to her website — all without an initial spec, Figma file, or manual deployment. Grokbot connected the building blocks (APIs, image generators, structured data) and iterated interactively, proving designers can ship integrated systems without building the infra first. This matters because it collapses months of coordination into a conversational, test‑and‑refine loop, so ideas actually reach users instead of staying as stalled concepts.
— How I AI · 2026-09-14 · guest: Pong (SpaceX AI) · [▶ 7:59](https://www.youtube.com/watch?v=zJEHbvT5_Yg&t=479) · `pi-zJEHbvT5_Yg-01`
related: [No-code AI tools let non-coders design hardware-integrated products (inferred fit)](#no-code-ai-tools-let-non-coders-design-hardware-integrated-products-inferred-fit) (same conversational-AI-as-technical-partner pattern, here a web pipeline instead of physical hardware)

### A non-technical person can build and ship a production iPhone app today
Bryce, who describes herself as non-technical, built an app called Daily Hundreds starting in October and published it to the App Store a few months later. She used Replit for the product MVP, moved hosting to Railway, and spent concentrated time (25–30 hours over a weekend plus iterative sessions) guided by LLMs to resolve packaging and App Store requirements, ultimately succeeding on the second submission. This shows that modern stacks and AI copilots collapse much of the traditional execution gap between idea and production.
— How I AI · 2026-06-02 · guest: Bryce · [▶ 4:39](https://www.youtube.com/watch?v=EJKwI4m0fZg&t=279) · `pi-EJKwI4m0fZg-01`
related: [Vibe coding democratizes product creation and accelerates shipping](#vibe-coding-democratizes-product-creation-and-accelerates-shipping)

### LLMs can act as a stepwise technical architect + engineer for non-developers
Bryce used Claude (plan mode) to get a clear step-by-step migration and App Store checklist, then used Claude Code to generate code snippets and instructions, and finally executed commands in the terminal when needed. That three-tier workflow (plan → code generation → terminal execution) let her translate App Store reviewer feedback (e.g., Sign in with Apple, account deletion, parental controls) into concrete fixes without hiring an engineer, demonstrating how LLMs can replace parts of the technical PM/engineering loop.
— How I AI · 2026-06-02 · guest: Bryce · [▶ 34:02](https://www.youtube.com/watch?v=EJKwI4m0fZg&t=2042) · `pi-EJKwI4m0fZg-03`

### Concrete prompting tactics and a 'beginner's mindset' are operational advantages
She emphasizes being hyper-literal in prompts (e.g., 'hands behind head, both knees above hips, feet forward in tabletop') and using screenshots as examples, plus a willingness to restart prompts rather than copy-paste. Pairing that literal iteration with patience and a beginner's mindset—saying 'I don't know' and letting the model guide you—reduced dead-ends and sped progress, a practical playbook for non-technical builders using generative tools.
— How I AI · 2026-06-02 · guest: Bryce · [▶ 6:51](https://www.youtube.com/watch?v=EJKwI4m0fZg&t=411) · `pi-EJKwI4m0fZg-04`

### Vibe coding democratizes product creation and accelerates shipping
Low-code/AI tooling lets non‑technical builders and small teams validate and ship products rapidly—Verna cites a student who built an AI study buddy and reached $130,000 ARR in 30 days. Internally, Lovable operates flat, ships multiple times per day, prioritizes product engineering, and treats freemium as marketing; that combination enables outsized output with a small headcount (they reported ~$400M ARR with under 200 people).
— SaaStr AI · 2026-06-06 · guest: Elena Verna · [▶ 14:56](https://www.youtube.com/watch?v=kdHU-jPxDHw&t=896) · `pi-kdHU-jPxDHw-04`
related: [A non-technical person can build and ship a production iPhone app today](#a-non-technical-person-can-build-and-ship-a-production-iphone-app-today)

### Codex lets non‑engineers build production automation rapidly
Using Codex (with terminal and browser in chat and powerful models), the guest moved from hesitance to shipping apps and automations without deep engineering skills—examples include a customized email triage app and a family care portal. Concretely, she gave Codex the goal of setting up their CRM across hundreds of conversations and woke up six hours later to a populated CRM—work that would have taken weeks manually.
— Every · 2026-07-01 · guest: Natalya (Head of Consulting, Every) · [▶ 11:43](https://www.youtube.com/watch?v=IiGt2_-NmbI&t=703) · `pi-IiGt2_-NmbI-03`
related: theme → [AI & the PM craft](ai-and-the-pm-craft.md) (same overnight-delegation-to-a-non-engineer pattern, applied to ops/CRM setup rather than a product feature — Senior PMs can now build and ship end-to-end production features) · [A non-technical person can build and ship a production iPhone app today](#a-non-technical-person-can-build-and-ship-a-production-iphone-app-today)

### AI can produce a ship-ready technical plan from a non-engineer idea
A team member used ChatGPT to do deep research on gift links, their effectiveness, implementation steps, and tracking metrics, then circulated that single comprehensive report to stakeholders. That output turned a vague request into a concrete, engineer-actionable proposal—so the idea could be evaluated on engineering and business grounds instead of dying as a suggestion. This matters because it collapses the gap between idea and spec, letting product-adjacent people meaningfully contribute features without owning deep engineering knowledge.
— Every · 2026-07-17 · guest: — · [▶ 2:49](https://www.youtube.com/watch?v=u_3q5rMkAds&t=169) · `pi-u_3q5rMkAds-01`
related: [Codex lets non‑engineers build production automation rapidly](#codex-lets-nonengineers-build-production-automation-rapidly) (same non-engineer-spec pattern, a second Every episode two weeks later — deep-research-to-spec instead of overnight CRM automation)

### Building personal projects (a CMS) builds confidence to ship at work
The speakers recommend editorial people prototype personal projects—example: 'build your own CMS'—so they learn to push PRs and use models safely before touching the company site. Practicing on private projects reduces fear of breaking production and makes non-engineers more comfortable contributing code or specs in a real job context. This practical route accelerates adoption of AI-assisted workflows by increasing team fluency and psychological safety.
— Every · 2026-07-17 · guest: — · [▶ 11:38](https://www.youtube.com/watch?v=u_3q5rMkAds&t=698) · `pi-u_3q5rMkAds-05`
related: [A non-technical person can build and ship a production iPhone app today](#a-non-technical-person-can-build-and-ship-a-production-iphone-app-today) (same practice-on-a-personal-project-first discipline)

### No-code AI tools let non-coders design hardware-integrated products (inferred fit)
A maker used Cursor as a conversational design and implementation partner—dumping her project idea into it, brainstorming questions, and getting a shopping list and implementation plan—then wired a Raspberry Pi to a mini thermal receipt printer to accept web messages (maddiedeere.com/message). The evidence is concrete: she built a public message form that logs to a Convex database and prints instantly on her desk, showing that modern LLM-driven tools can turn high-level ideas into end-to-end physical prototypes without deep formal coding skills. That matters because it changes who can invent interactive hardware experiences: not just professional firmware engineers but curious makers.
— How I AI · 2026-07-27 · guest: MaddieDReese (maker) · [▶ 7:08](https://www.youtube.com/watch?v=KCGKb3huDsY&t=428) · `pi-KCGKb3huDsY-01`
related: [Codex lets non‑engineers build production automation rapidly](#codex-lets-nonengineers-build-production-automation-rapidly) (same non-engineer-plus-conversational-AI pattern, here applied to physical hardware instead of software automation)

### No-code IDEs + model selection + Figma let non-engineers prototype and ship
Raghavan demonstrates using Cursor (a no-code IDE that lets you choose models and connect to Figma) so non-technical PMs can generate scaffolding, prototypes and even code from PRDs. He shows a workflow where the PRD is pasted into Figma Make to build screens from a corporate design system, then iterated with human judgment; combined with model selection, this significantly compresses the time from idea to visual prototype. Freshworks reports this shift is a major enabler of faster releases and different team compositions.
— Aakash Gupta · 2026-08-24 · guest: Srini Raghavan (Freshworks) · [▶ 10:10](https://www.youtube.com/watch?v=0qNZVlW8IR4&t=610) · `pi-0qNZVlW8IR4-03`
related: theme → [AI & the PM craft](ai-and-the-pm-craft.md) (this episode's PM/UX/eng-collapse and PRD Genie insights, `pi-0qNZVlW8IR4-01,02`)

### AI is turning domain experts into software 'builders'
Paul observes a surge of non-software-engineer builders who can now build full applications because models handle much of the coding and builders know the domain problem. Signups and retention metrics improved together this year (activation and conversion rising along with sign-ups), and he gives examples—from a fintech founder building personal finance tools to domain experts creating niche apps—that would previously have required convincing an engineer to join them. The implication: the addressable market for developer platforms and databases expands dramatically beyond traditional devs to include domain specialists and prosumers.
— Y Combinator · 2026-11-01 · guest: Paul (Supabase) · [▶ 4:49](https://www.youtube.com/watch?v=vl7HiMdGfjo&t=289) · `pi-vl7HiMdGfjo-03`

### Non-engineers can now build production-grade tools without full engineering teams
Several members describe building substantial internal apps — a tabless browser with model agent panes, a usage dashboard, and orchestrators that break projects into agentic tasks — without traditional engineering support. Ariel says she now has the ability to create tracking capabilities herself rather than waiting on engineers; Jack and Kieran built custom tools (word processors, video editors) to fit personal workflows. The implication is that as model capabilities improve, operators and product people can directly ship useful systems, accelerating iteration and adoption.
— Every · 2026-10-31 · guest: — · [▶ 17:22](https://www.youtube.com/watch?v=LZbjIE2LeTQ&t=1042) · `pi-LZbjIE2LeTQ-04`

### Democratize design so non-designers can produce finished assets
Magic Patterns is positioned to let people outside design teams (ops, sales, go‑to‑market) create postcards, loading indicators and prototypes without exporting work or outsourcing to Figma experts. The CEO demonstrates making event postcards from images and notes and notes that someone who "didn't know how to use Figma would have to outsource" similar work before. That matters because lowering the skills barrier speeds internal workflows and reduces handoffs.
— Y Combinator · 2026-10-31 · guest: — · [▶ 13:57](https://www.youtube.com/watch?v=2tZT2-pS_pI&t=837) · `pi-2tZT2-pS_pI-03`

### Prototypes render live production data, not just mocked JSON
Reddit Proto lets designers log in and render signed-in Reddit data inside prototypes so interactions (like search typeahead) show real results. That flow feeds results through ranking (an LLM in their example) and surfaces authentic, personalized behavior, which prevents leadership from dismissing mock examples as irrelevant and speeds meaningful validation of features. The practical effect is fewer false rejections and much faster iteration compared with static mocked datasets.
— How I AI · 2026-10-31 · guest: Blair (Reddit) · [▶ 5:56](https://www.youtube.com/watch?v=zF-J3rMbzZw&t=356) · `pi-zF-J3rMbzZw-01`

### Designers can scaffold working apps without Git or local setup
The team built a desktop 'launchpad' that scaffolds a new project—cloning repos, creating a vibe-coded starting point, and wiring the design system—so designers and PMs can start working without knowing branches or running local environments. The scaffold also exposes configurable feature toggles, device and persona views, and deploys prototypes to internal infra (Kubernetes/internal Vercel), lowering friction and enabling broader, faster prototyping across the org. This reduces setup delays and democratizes prototyping to non-engineers.
— How I AI · 2026-10-31 · guest: Blair (Reddit) · [▶ 4:31](https://www.youtube.com/watch?v=zF-J3rMbzZw&t=271) · `pi-zF-J3rMbzZw-02`

### Prototype annotations convert to specific repo code edits
When a designer annotates a surface in the live prototype, that annotation can be sent to Cursor which writes files and applies targeted edits at the identified component location in the repo. The system uses the annotation plus component/context to generate narrowly scoped changes (e.g., add real type-aheads, change typography) with minimal training, turning feedback into executable code and dramatically shortening the feedback-to-build loop. They demonstrated this by annotating search behavior and having Cursor 'vibe code' the feature on the spot.
— How I AI · 2026-10-31 · guest: Blair (Reddit) · [▶ 6:37](https://www.youtube.com/watch?v=zF-J3rMbzZw&t=397) · `pi-zF-J3rMbzZw-03`

### A mapped MCP translates Figma tokens to production-ready code
Reddit built an MCP (mapping/control plane) that connects Figma tokens/components to their production counterparts across platforms and repos, incorporating CI and engineer feedback into the map. By traversing that map the system constrains LLM/code generation to known tokens and components, producing code that aligns closely with prod (written to a sibling repo and submitted as draft PRs). This reduces hallucination, makes prototype code reliable, and creates a clearer path from prototype to production.
— How I AI · 2026-10-31 · guest: Blair (Reddit) · [▶ 18:25](https://www.youtube.com/watch?v=zF-J3rMbzZw&t=1105) · `pi-zF-J3rMbzZw-04`

### AI accelerates prototyping dramatically but the last 10–20% still matters
Ankut demonstrates this with a build: using Claude/Cloud Code he drafted specs, iterated slices overnight, and deployed a production email platform (Postbox) with the model doing roughly 80% of the heavy lifting while he handled the final fixes and security/ops work. The payoff is speed and cost control (he reduced reliance on a third‑party email platform and cut infrastructure cost estimates from an initial $420 down to ~$110 by optimizing the stack), but he stresses that human attention to the final 10–20% of edge cases, testing, and hardening is critical for production readiness.
— Aakash Gupta · 2026-10-10 · guest: Ankut Shukla (Hello PM) · [▶ 49:54](https://www.youtube.com/watch?v=vTGNp7iqsLY&t=2994) · `pi-vTGNp7iqsLY-03`

### AI coding revives computing's original vision, which the app era froze
Early computing pioneers imagined software as a medium everyone would read and write, the way we all learn to write prose. In the late 70s and early 80s, the Jobs/Gates generation instead froze computing into applications, creating a hard split between the people who make software and the people who use it. Zhao says that split only broke with the Claude Code era about two years ago, when ordinary people could start making their own software. Notion was founded to bring that power to non-coders, using composable blocks that let people build software without writing code.
— Every · 2026-11-21 · guest: Ivan Zhao (Notion) · [▶ 3:19](https://www.youtube.com/watch?v=PGWvMrF4XIA&t=199) · `pi-PGWvMrF4XIA-01`

### Just because you can vibe code something doesn't mean you should
Zhao separates software into three buckets. The first is tools you want to modify, which people should absolutely be free to vibe code. The second is things you just want done well by experts: you wouldn't vibe code a chair, a door, or a bridge, and he puts Notion's newly rebuilt calendar app here. The third is security-critical enterprise software, which is costly to maintain against vulnerabilities, so he recommends letting a vendor run it. He openly admits this view matches Notion's business model of serving teams and offering crafted products, which he likens to choosing a good restaurant over cooking.
— Every · 2026-11-21 · guest: Ivan Zhao (Notion) · [▶ 6:38](https://www.youtube.com/watch?v=PGWvMrF4XIA&t=398) · `pi-PGWvMrF4XIA-02`

### Vibe coding gives people clay; the industry needs Lego bricks
Clay is fine-grained but collapses in untrained hands, while Lego has inherent structure that makes tall towers achievable. Coding agents hand people raw JavaScript, which is clay, but most makers lack the expertise to structure it well. Zhao thinks the industry is converging on 'the LEGOs of vibe coding,' where permissions, syncing, and collaboration come pre-built and users express only their business logic. Notion's version opens its UI pattern library to agents, letting them build freer interfaces that still read Notion databases and respect Notion's permission system.
— Every · 2026-11-21 · guest: Ivan Zhao (Notion) · [▶ 24:16](https://www.youtube.com/watch?v=PGWvMrF4XIA&t=1456) · `pi-PGWvMrF4XIA-06`

### Claude Code made a legacy PHP/MySQL product easy to extend
Hoopsalytics was originally hand-built on MySQL and PHP. Because that infrastructure already existed, Claude Code could read the codebase and learn the team's conventions. Bill can now 'vibe code' requests like 'add this statistic to this report' in plain language. The non-obvious point is that an older, established codebase is a strong use case for AI coding, not a weak one. Bill still describes it as a back-and-forth collaboration rather than full hands-off automation.
— How I AI · 2026-12-07 · guest: Bill (Hoopsalytics), Mike (Hoopsalytics) · [▶ 3:26](https://www.youtube.com/watch?v=Bg-lonhuqQ8&t=206) · `pi-Bg-lonhuqQ8-01`

### A nine-year-old's best prompt idea: teammates learning from each other
Henry pastes his team's stats into Claude, saves the output as a PDF, and turns it into a Gamma presentation he prints for his coach. The most distinctive part came from him, not Claude: a section pairing players by what they can teach each other. An early version said 'shoot more like Henry,' which his mom steered toward peer-to-peer framing. Coach Bill said he'd steal the idea for his own practice. It illustrates a theme of the episode: AI output gets far more useful when a human reshapes it for a specific audience.
— How I AI · 2026-12-07 · guest: Bill (Hoopsalytics), Mike (Hoopsalytics) · [▶ 29:30](https://www.youtube.com/watch?v=Bg-lonhuqQ8&t=1770) · `pi-Bg-lonhuqQ8-06`

### Non-engineers now ship code, similar to Toyota's kaizen
In Q2, non-engineers created 7,000 pull requests at Ramp, mostly from the customer experience team. Two years earlier the number was essentially zero. A bug that used to travel through ticket, PM, designer and engineer over months, or die marked 'P3 won't fix,' can now be fixed the same day by the person who heard the complaint. Ramp went from one or two major releases a year to one every month. Growth is now more than 25% faster than a year ago at over $2B in revenue.
— Y Combinator · 2026-11-20 · guest: Eric Glyman (Ramp) · [▶ 44:52](https://www.youtube.com/watch?v=0Hvs6-XODgU&t=2692) · `pi-0Hvs6-XODgU-04`
related: theme → [AI agents & applications](ai-agents-and-applications.md) (Ramp: AI pays off only once integrated into company systems, same episode)

### Ops and finance staff, not engineers, should build your data stack
Metaview moved from a single master spreadsheet that only one SQL-savvy person dared touch into a database built almost entirely by the ops team and head of finance using Claude Code, with engineers only consulting and setting guardrails. Nick's argument is that people who've spent careers in spreadsheets already understand clean data and a single source of truth; they just use different terminology, and the model acts as translator. This avoids the lossy handoff where finance explains requirements to an engineer who then builds the wrong thing, and it surfaced ideas engineers missed, such as tracking LLM spend per employee across Claude, Codex and ChatGPT.
— How I AI · 2026-12-09 · guest: Nicholas Mayhew (Metaview) · [▶ 4:06](https://www.youtube.com/watch?v=keqwPfcIDgU&t=246) · `pi-keqwPfcIDgU-01`
related: [Non-engineers with domain context are now building production-grade internal tools](#non-engineers-with-domain-context-are-now-building-production-grade-internal-tools)

### Non-engineers with domain context are now building production-grade internal tools
At Nursa, a CPA built a commissions tool that pulls from the CRM. A retired parole officer who had never coded built a nurse-credentialing app. Credentialing matters because Nursa must verify nurses less than 24 hours before a shift. Curtis admits nothing in the parole officer's build 'would make a back-end engineer proud,' but it kicked off a solution that is now live and used company-wide. His argument is that in this era the competitive advantages are speed and context, and the people with the context often aren't engineers.
— Every · 2026-11-16 · guest: Curtis (Nursa), Lauren (Lovable) · [▶ 10:26](https://www.youtube.com/watch?v=Q-IcEcSXN1I&t=626) · `pi-Q-IcEcSXN1I-01`
related: [Ops and finance staff, not engineers, should build your data stack](#ops-and-finance-staff-not-engineers-should-build-your-data-stack)

### Lots of throwaway apps is the path to good ones
Across more than 70 million projects on Lovable, users build an average of 4.7 disposable apps before producing something load-bearing that ships to production. Lauren and the host frame this volume as reps: quantity is how people learn the tools. Lovable pairs that freedom with a governance layer that surfaces duplicate efforts and lets teams promote the best ideas into hardened production apps. Curtis names the real risk as unstructured decentralization, for example a shared design system fragmenting when everyone ships to it.
— Every · 2026-11-16 · guest: Curtis (Nursa), Lauren (Lovable) · [▶ 22:48](https://www.youtube.com/watch?v=Q-IcEcSXN1I&t=1368) · `pi-Q-IcEcSXN1I-03`

## Related themes
- [AI & the PM craft](ai-and-the-pm-craft.md) — parent theme; split off 2026-08-25. PM-specific AI craft (prototyping, model selection, curation, org-level workflow) stays there; this page isolates the non-engineer/non-PM builder pattern.

## Source episodes
- [Aakash Gupta — Product Managers will be replaced by Product Builders -$3.4B CPO, Srini Raghavan (Freshworks) (2026-08-24)](../episodes/2026/2026-08-24--aakash--product-managers-will-be-replaced-by-product-builders.md)
- [How I AI — She vibe coded an iPhone app and launched it to the App Store (2026-06-02)](../episodes/2026/2026-06-02--howiai--vibe-coded-iphone-app-app-store.md)
- [SaaStr AI — Feature Differentiation Is Dead. Here's What Actually Wins Now (2026-06-06)](../episodes/2026/2026-06-06--saastr--feature-differentiation-dead-lovable-elena-verna.md)
- [Every — How Every's Head of Consulting Uses Codex Every Day (2026-07-01)](../episodes/2026/2026-07-01--every--everys-head-of-consulting-uses-codex-every-day.md)
- [Every — I Vibecoded This Feature Using Codex (2026-07-17)](../episodes/2026/2026-07-17--every--i-vibecoded-this-feature-using-codex.md)
- [How I AI — How this "non-coder" used Cursor to add AI to retro hardware (2026-07-27)](../episodes/2026/2026-07-27--howiai--non-coder-cursor-ai-retro-hardware.md)
- [How I AI — How SpaceXAI designers use Grok Bot and Figma MCP to ship faster (2026-09-14)](../episodes/2026/2026-09-14--howiai--how-spacexai-designers-use-grok-bot-figma-mcp.md)
- [How I AI — How the OpenAI team uses ChatGPT Sites daily (2026-10-05)](../episodes/2026/2026-10-05--howiai--how-the-openai-team-uses-chatgpt-sites-daily.md)
- [Y Combinator — Why Everyone Is About To Have Their Own Database (2026-11-01)](../episodes/2026/2026-11-01--yc--why-everyone-is-about-to-have-their-own-database.md)
- [Every — How a Frontier Team Can Help Your Company Keep Up With AI (2026-10-31)](../episodes/2026/2026-10-31--every--how-a-frontier-team-can-help-your-company-keep-up.md)
- [Y Combinator — Magic Patterns CEO Reviews Startup Websites (2026-10-31)](../episodes/2026/2026-10-31--yc--magic-patterns-ceo-reviews-startup-websites.md)
- [How I AI — How Reddit’s designers build ultra-realistic prototypes with Figma + Cursor (2026-10-31)](../episodes/2026/2026-10-31--howiai--how-reddit-s-designers-build-ultra-realistic-proto.md)
- [Aakash Gupta — If This Video Doesn’t Make You a Product Builder, I’ll Delete My Channel (2026-12-02)](../episodes/2026/2026-10-10--aakash--if-this-video-doesn-t-make-you-a-product-builder-i.md)
- [Every — Notion’s Founder on the One Thing Your AI Is Missing (2026-11-21)](../episodes/2026/2026-11-21--every--notion-s-founder-on-the-one-thing-your-ai-is-missi.md)
- [How I AI — We built an AI basketball coach with Claude Code (2026-12-07)](../episodes/2026/2026-12-07--howiai--we-built-an-ai-basketball-coach-with-claude-code.md)
- [Y Combinator — How To Build The Future: Eric Glyman, Co-CEO of Ramp (2026-11-20)](../episodes/2026/2026-11-20--yc--how-to-build-the-future-eric-glyman-co-ceo-of-ramp.md)
- [How I AI — This startup hit 90% Claude adoption. Here’s what it really cost. (2026-12-09)](../episodes/2026/2026-12-09--howiai--this-startup-hit-90-claude-adoption-here-s-what-it.md)
- [Every — Your Next Software Builder Already Works for You (2026-11-16)](../episodes/2026/2026-11-16--every--your-next-software-builder-already-works-for-you.md)
