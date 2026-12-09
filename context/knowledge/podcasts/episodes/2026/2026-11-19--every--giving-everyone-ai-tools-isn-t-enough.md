# Every — Giving Everyone AI Tools Isn’t Enough

_source: youtube · channel: Every · published: 2026-11-19_
_video: https://www.youtube.com/watch?v=7rNz3bheY6k_
_guests: Jeremy (Anthropic), Hugh_
_captured: 2026-12-09 (Path A) · digest run 20261208T1317-catchup_

## Summary
A panel with an Anthropic applied-AI lead (Jeremy) and an AI-transformation engineer (Hugh) on why handing employees AI tools rarely transforms a company. Their throughline is that real ROI comes from reimagining whole processes rather than speeding up existing ones. Getting there depends on extracting the tacit knowledge in people's heads, measuring value with real evals, and driving adoption through concrete demonstrations and enjoyable products rather than top-down mandates.

## Insights extracted (6)

- `pi-7rNz3bheY6k-01` — **Full-scale rewrites of production systems are no longer a forbidden bet** → theme [Agent delegation, loops & software factories](../../themes/agent-delegation-and-loops.md)
  - detail: Software engineering has long held that you should never fully rewrite a production system, because such projects usually fail catastrophically. Jeremy says AI has broken that rule. Bun, the JavaScript runtime behind Claude Code, rewrote its 1-million-line codebase in Rust autonomously in about a week, plus a few weeks of verification; a team would have needed over a year. Anthropic also rewrote its first-party API in Rust using engineers who don't know Rust. His point is that the common failure is a lack of ambition: companies slot AI into today's workflow when they could hand it ownership of an entire system.
  - anchor: "traditional wisdom in software engineering is that you should never" · t=325 · [▶ 5:25](https://www.youtube.com/watch?v=7rNz3bheY6k&t=325)

- `pi-7rNz3bheY6k-02` — **Experts can articulate only about half of what they actually do** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: Hugh says most failed AI transformations are really change-management and knowledge problems. The Bun rewrite was an ideal case because it had extensive tests and precisely defined behavior. Human workflows are the opposite: ask domain experts how they work and their list covers roughly half of what is in their heads. The fix is user-testing-style observation. You watch them work and ask why they ignored a particular document. Over time you can add shadow-mode systems that log every human correction, with smart models reviewing the transcripts to surface patterns nobody knew to look for.
  - anchor: "There's so much implicit knowledge um in a human workflow" · t=468 · [▶ 7:48](https://www.youtube.com/watch?v=7rNz3bheY6k&t=468)

- `pi-7rNz3bheY6k-03` — **Use AI for its patience and scale, not superior insight** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: A Google attendee said his insight-mining agents kept finding nothing meaningful. Hugh's advice was to stop relying on models being smarter than you and rely instead on their having more patience and time. You read transcripts yourself, make discoveries, and turn them into evals. AI judges themselves get evals, in layers. You then iterate until the agent performs at your level, at which point it can review thousands of hours of material instead of the 10 to 100 you could manage.
  - anchor: "it's much easier if you aren't relying on the models being smarter than you" · t=1658 · [▶ 27:38](https://www.youtube.com/watch?v=7rNz3bheY6k&t=1658)

- `pi-7rNz3bheY6k-04` — **Some use cases are justified by error cost, not labor savings** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: Hugh described a client in a heavily regulated field where saving labor is irrelevant and only the error rate matters. Each mistake in its pipeline costs a median of $700,000, with tail risk of $100 million. At those stakes, spending heavily on inference to cut errors from 0.03% to 0.01%, and lower still, is easily worth it. More generally, Jeremy says a use case is mature when it has unsaturated evals, measures cost per task against value, and has tested guardrails. He cites a government agency that cut a months-long, multimillion-dollar contractor compliance process to about a week with Claude. Both admit that measuring AI ROI remains immature across the industry.
  - anchor: "the human labor that we're trying to save doesn't matter at all" · t=872 · [▶ 14:32](https://www.youtube.com/watch?v=7rNz3bheY6k&t=872)

- `pi-7rNz3bheY6k-05` — **The biggest payoffs are often ones nobody predicted** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: Hugh's team built an expert-knowledge system to augment experienced staff, who barely used it. It took off as an onboarding tool instead, replacing a three-month apprenticeship because new hires could simply question the AI. Those new hires then worked closely with it, and veterans of 20 years adopted it only after watching the newcomers outpace them. Hugh also points to Jevons paradox: making an expensive process cheap can expand a company's addressable market rather than just saving time. Jeremy adds that the cost of intelligence per dollar is falling roughly 100x a year, so customers who spent heavily on early exploration now see strong margins.
  - anchor: "they had like a threemonth apprenticeship process" · t=1143 · [▶ 19:03](https://www.youtube.com/watch?v=7rNz3bheY6k&t=1143)

- `pi-7rNz3bheY6k-06` — **Adoption spreads through fun products and concrete demos, not mandates** → theme [Leadership, careers & teams](../../themes/leadership-careers-and-teams.md)
  - detail: Pfizer and Royal Caribbean attendees asked how to manage change when the end state is unknown. Hugh argues against top-down mandates. AI usually automates the parts of a job people dislike, so a well-made, even gamified product, where reviewers fix prefilled work and earn points, drives adoption through use. Jeremy adds that a small group of early adopters with generous token budgets should produce concrete demos, which then spread grassroots. Getting people to rethink their work requires showing them an ambitious success in their own domain, such as collapsing a painful 12-step pharma process.
  - anchor: "I think a lot of the products that we can offer, we can actually gify" · t=1410 · [▶ 23:30](https://www.youtube.com/watch?v=7rNz3bheY6k&t=1410)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
