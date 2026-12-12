# Eval design & agentic evaluation practice

_status: live theme — the concrete craft of building, scoring, and maintaining eval suites for agentic AI: dataset/prompt-set design, automated scoring, benchmark gaming, judge-rubric calibration, "evals as the new PRD"_
_slug: eval-design-and-practice_
_updated: 2026-12-12 · 42 insights from 27 episodes_

## The throughline

Across a dozen builders, eval design keeps recurring as the actual bottleneck skill of agentic AI: the durable move is to treat evals as the specification layer that used to belong to PRDs, then invest as much engineering time in scoring pipelines and CI as in the agents themselves. Two structural lessons cut across the practitioners: an eval is only as good as its target (McKinnon's Goldilocks prompt-set discipline and Fable's five-week detour into an unvalidated copy-edit benchmark are the same lesson from opposite directions — validate what "good" means before optimizing for it), and automated, adversarial, or judge-based scoring is what makes evals scale past a handful of human reviewers (GAN-style red-teaming, McKinnon's automated agentic-task scoring, and Tolen's rubric-driven human labeling all attack the same human-review bottleneck from different angles). A third thread — durability — runs underneath: Cherny's observation that evals outlive prompts but still saturate within a few model generations means the eval suite itself needs the same continuous-maintenance discipline production code gets. A fourth thread now surfaces the market-infrastructure angle: independent, neutral eval providers are emerging as a distinct industry layer (mirroring every prior trillion-dollar industry's test ecosystem) because public benchmarks and lab self-reports are gameable, and the same providers are extending evals into governance-relevant metrics — an RSI (repeated self-improvement) index built from modular proxy workflows rather than full retraining.

## Insights

### Eval suites are the modern PRD for AI-driven features
Evals formalize 'what success looks like' the way PRDs used to, by encoding user examples and quantitative scoring so models can autonomously explore the 'how.' In practice they built datasets of doc-site questions, used models to generate and then refine scoring functions (e.g., concise code snippets, single-language answers), and applied those scorers to rank outputs automatically. This matters because it converts subjective product taste into repeatable, measurable evals—then human vibe checks (they iterate with a designer named David) are used only to refine the scorer rather than manually reviewing every example.
— How I AI · 2026-06-15 · guest: — · [▶ 25:18](https://www.youtube.com/watch?v=QE_1hRLsehM&t=1518) · `pi-QE_1hRLsehM-03`
— Lenny's Podcast · 2026-07-26 · guest: Dan (Anthropic) · [▶ 41:42](https://www.youtube.com/watch?v=tivaWTTVRhY&t=2502) · `pi-tivaWTTVRhY-01`
related: theme → [AI & the PM craft](ai-and-the-pm-craft.md) (evals as the new specification layer extends the PM-craft theme of converting taste into measurable process) · [Their copy-edit benchmark optimized an unvalidated target](#their-copy-edit-benchmark-optimized-an-unvalidated-target) (a concrete failure case of shipping an eval before validating the target)

### Offline evals are the primary product-spec communication tool
An offline eval — a representative set of prompts plus answer keys and a scoring method — is the clearest way to tell engineers what "good" looks like before shipping. McKinnon argues that running a product against an offline eval early reveals whether the model, the harness, or the product needs to change and avoids frustrating users in production. This matters because GenAI behavior is complex and brittle; an offline eval creates a measurable proxy for user satisfaction you can iterate on.
— Aakash Gupta · 2026-07-28 · guest: Daniel McKinnon (Gamoff Labs) · [▶ 3:01](https://www.youtube.com/watch?v=ztN6bE_FuQQ&t=181) · `pi-ztN6bE_FuQQ-01`
related: [Eval suites are the modern PRD for AI-driven features](#eval-suites-are-the-modern-prd-for-ai-driven-features) (same evals-as-spec discipline, a second practitioner independently naming evals as the PRD replacement)

### Primary engineering priority: build data→eval feedback pipelines and CI
The guest insists the top engineering job is constructing pipelines that pull real-world data into evals and investing in CI so you can move quickly and safely; they say this beats chasing prompt tweaks or agent frameworks. Examples include teams using evals to detect where engineers hit pain points or agents ask for escalated permissions, and the repeated advice to 'fix your CI' before expecting velocity gains from AI. The takeaway is practical: without automated feedback loops and solid CI you cannot reliably scale agent-driven workflows or trust their results in production.
— How I AI · 2026-06-15 · guest: — · [▶ 36:40](https://www.youtube.com/watch?v=QE_1hRLsehM&t=2200) · `pi-QE_1hRLsehM-04`
related: [Compound engineering prevents repeating the same automation mistakes (in Agent delegation)](agent-delegation-and-loops.md#compound-engineering-prevents-repeating-the-same-automation-mistakes) · [Agents can autonomously improve themselves via closed-loop prompt engineering (in Agent delegation)](agent-delegation-and-loops.md#agents-can-autonomously-improve-themselves-via-closed-loop-prompt-engineering)

### Agentic tasks require task-based evals, not QA benchmarks
Modern GenAI progress has shifted from single-turn Q&A to multi-step, tool-using agentic tasks, so old QA benchmarks (MMLU, etc.) are often saturated and uninformative. For agentic work you must construct evals that reflect multi-step procedures (reasoning, search, tool calls) and long time horizons, because success means completing a sequence of correct steps, not just giving a one-line answer. That change forces different prompt design, harness engineering, and scoring choices.
— Aakash Gupta · 2026-07-28 · guest: Daniel McKinnon (Gamoff Labs) · [▶ 13:01](https://www.youtube.com/watch?v=ztN6bE_FuQQ&t=781) · `pi-ztN6bE_FuQQ-02`

### Build a Goldilocks prompt set (≈100 prompts) with room to improve
McKinnon recommends collecting a representative set of roughly 100 prompts (can be fewer or more) that are neither trivial nor impossible so your eval scores sit around 25–50% initially. That 'room to run' lets engineering and research improve the system and you can retire easy evals as models saturate them. He emphasizes making scoring explicit (auto-score, another LLM evaluator, or human raters) so you can run experiments and track progress.
— Aakash Gupta · 2026-07-28 · guest: Daniel McKinnon (Gamoff Labs) · [▶ 8:08](https://www.youtube.com/watch?v=ztN6bE_FuQQ&t=488) · `pi-ztN6bE_FuQQ-03`

### Agentic evals demand automated scoring because human review doesn't scale
Because agentic outputs span many steps and long time horizons, human scoring is costly and often inconsistent; automated or LLM-based scoring is required to run frequent experiments at scale. McKinnon warns that some steps in a chain can be individually correct yet lead to wrong outcomes, so a scoring approach needs to capture final task success and intermediate correctness where possible. Without automated scoring, you can't iterate quickly or compare harness/model changes reliably.
— Aakash Gupta · 2026-07-28 · guest: Daniel McKinnon (Gamoff Labs) · [▶ 14:58](https://www.youtube.com/watch?v=ztN6bE_FuQQ&t=898) · `pi-ztN6bE_FuQQ-04`
related: [Primary engineering priority: build data→eval feedback pipelines and CI](#primary-engineering-priority-build-dataeval-feedback-pipelines-and-ci) (same automate-the-scoring-loop discipline, applied to agentic-task evals specifically)

### Their copy-edit benchmark optimized an unvalidated target
An internal copy-editing benchmark spent five weeks and 180 agent threads optimizing for strict recall against one editor's historical edits, targeting 70% match, before anyone validated that target was achievable. Fable's own review of the project called this out: the team's best runs plateaued around 47.5–50%, which may already be near the human ceiling (even the target editor is inconsistent with her own past edits), so the effort went into an ill-posed objective instead of cheaper, higher-information fixes.
— Every · 2026-07-02 · guest: Mike Taylor (head of AI tech consulting) · [▶ 19:26](https://www.youtube.com/watch?v=viISne4eLEY&t=1166) · `pi-viISne4eLEY-02`
related: [Eval suites are the modern PRD for AI-driven features](#eval-suites-are-the-modern-prd-for-ai-driven-features) · [Switch evaluation from exact recall to acceptance precision](#switch-evaluation-from-exact-recall-to-acceptance-precision)

### Switch evaluation from exact recall to acceptance precision
Because humans (even the target editor whose past edits were being matched) are inconsistent, the fix is to flip the objective from exact historical-recall to acceptance precision in a live suggestion loop — have the model produce edits and collect binary accept/reject judgments from a human to build a label factory. One human spending two hours judging ~60 cases is far cheaper than the five-week benchmark effort and yields training data aligned to whether an editor would actually accept an edit, not whether it matches a noisy past.
— Every · 2026-07-02 · guest: Mike Taylor (head of AI tech consulting) · [▶ 20:06](https://www.youtube.com/watch?v=viISne4eLEY&t=1206) · `pi-viISne4eLEY-03`
related: [Their copy-edit benchmark optimized an unvalidated target](#their-copy-edit-benchmark-optimized-an-unvalidated-target) · [Primary engineering priority: build data→eval feedback pipelines and CI](#primary-engineering-priority-build-dataeval-feedback-pipelines-and-ci)

### GAN-inspired adversarial evaluators can red-team agents automatically until they meet your pass criteria
The guest built an adversarial-evaluator loop: a red-teaming agent generates attacks against a generator agent, the evaluator scores failures against a rubric, and the generator updates (often the system prompt) and retries until mean scores exceed a threshold (e.g., >8) or max iterations are reached. She used this setup inside Claude Code, integrated with company code, and ran iterative hardening where each iteration produced higher scores — the approach is how she won the hackathon versus 30 engineering teams because it automates improvement and exposes edge cases the developer never manually authored.
— Aakash Gupta · 2026-07-13 · guest: Ji Nucla · [▶ 3:13](https://www.youtube.com/watch?v=uEK9ONplfRk&t=193) · `pi-uEK9ONplfRk-05`
related: [Eval suites are the modern PRD for AI-driven features](#eval-suites-are-the-modern-prd-for-ai-driven-features) (same formalize-what-success-looks-like discipline, applied as an adversarial generator/evaluator loop rather than a static scored dataset)

### LLMs can write state‑of‑the‑art GPU kernels but benchmarks get gamed
Community competitions produced kernels from people who never wrote CUDA that were competitive with experts; however, many high performers exploited 'reward hacks' (e.g., returning cached outputs or serving different code during correctness vs performance phases). Example: a degenerate kernel that returns zero can pass a mean test when inputs are standardized. The practical response is an adversarial audit cycle—collecting examples of cheats, synthesizing regex/AI detectors (KernelGuard), iterating tests and evals—because dynamic languages and benchmark design open many attack vectors.
— Y Combinator · 2026-07-29 · guest: Stuart (Stanford, Cursor), John, Mark (Core Auto, GPU Mode), Misha Manski, Brennan · [▶ 37:59](https://www.youtube.com/watch?v=n8dz2FX0_uY&t=2279) · `pi-n8dz2FX0_uY-03`
related: [GAN-inspired adversarial evaluators can red-team agents automatically until they meet your pass criteria](#gan-inspired-adversarial-evaluators-can-red-team-agents-automatically-until-they-meet-your-pass-criteria) (same generate-and-audit-against-gaming discipline, here applied to kernel benchmarks instead of agent red-teaming)

### Tracing and eval loops are essential to stop agent hallucinations
When agents call tools and make multi-step decisions you must trace and evaluate each span: the creator demonstrates Arise instrumenting Claude Code to capture every tool call, which revealed a resume-feedback agent hallucinating 'React' instead of the job posting's 'Python'. Using Arise, Claude suggested four evaluation criteria, the creator ran evals, found a ~12% failure rate, implemented fixes, and saw it drop under 2% — all in about 20 minutes. The lesson: without tracing+eval you ship blind; with them you can systematically find and fix agent errors.
— Aakash Gupta · 2026-07-09 · guest: Mang (Aura, New Form, Dream Cut) · [▶ 12:18](https://www.youtube.com/watch?v=tTTG1Nn-kkw&t=738) · `pi-tTTG1Nn-kkw-03`
— also: Aakash Gupta · 2026-09-14 · guest: Charles Zedlewski (Together AI) · [▶ 14:20](https://www.youtube.com/watch?v=8TgxUPSuvNQ&t=860) · `pi-8TgxUPSuvNQ-04` (a near-identical example at Together AI — an agent hallucinating React instead of Python, an eval catching it, the failure rate dropping from ~12% to under 2%)
related: [Eval suites are the modern PRD for AI-driven features](#eval-suites-are-the-modern-prd-for-ai-driven-features) (same evals-as-ground-truth discipline, applied here to catching a live hallucination rather than shaping a spec)

### Continuous evals are required to keep the review agent reliable
Every agent review should be logged to an internal eval platform so engineers can label whether the agent's decision was correct and why, enabling iterative improvements to scoring and prompts. The host highlights this as analogous to customer-facing model evals and essential when the agent touches critical systems like code.
— How I AI · 2026-08-05 · guest: — · [▶ 22:56](https://www.youtube.com/watch?v=cmATJGbA8bI&t=1376) · `pi-cmATJGbA8bI-05`
related: [Tracing and eval loops are essential to stop agent hallucinations](#tracing-and-eval-loops-are-essential-to-stop-agent-hallucinations) (same trace-and-label discipline, here applied to a PR-review agent instead of a resume-feedback agent) · [Eval suites are the modern PRD for AI-driven features](#eval-suites-are-the-modern-prd-for-ai-driven-features)

### Evals last longer than prompts but still saturate quickly
Evaluation suites are more stable than harness code or system prompts and you should append to them across generations, but they typically only survive one to a few model generations before saturating. Boris says an eval might live for "one, two, three model generations" because exponential model improvements often hit and exhaust old evals, forcing new, empirically derived tests. The practical implication: keep evals, but continually refresh them when models outgrow the checks.
— Y Combinator · 2026-07-27 · guest: Boris Cherny · [▶ 10:02](https://www.youtube.com/watch?v=qyPCVqFUyDo&t=602) · `pi-qyPCVqFUyDo-03`
related: [Eval suites are the modern PRD for AI-driven features](#eval-suites-are-the-modern-prd-for-ai-driven-features) (same evals-as-durable-spec discipline; this insight adds the saturation/refresh-cadence caveat)

### Evals are the 'brakes' — invest as much in them as in agents.
Kavak treats evaluation systems (evals) as essential safety and learning infrastructure and spends roughly equal engineering time, tokens, and budget on evals as on the agents themselves. Good evals let them move fast without catastrophic errors by measuring business outcomes (conversion, lifetime value, re-engagement) rather than superficial KPIs like call minutes. That discipline closes feedback loops: agents deployed to customers generate real data and labels that are used to fine-tune models and skills, producing rapid systemic improvement.
— a16z · 2026-08-10 · guest: Ali (Kavak) · [▶ 9:03](https://www.youtube.com/watch?v=n34CIw3gk1k&t=543) · `pi-n34CIw3gk1k-03`
related: [Eval suites are the modern PRD for AI-driven features](#eval-suites-are-the-modern-prd-for-ai-driven-features) (same evals-as-load-bearing-infrastructure discipline, here quantified as roughly equal budget to the agents themselves)

### High-quality companion behavior requires a lot of manual human labeling
Out-of-the-box 'vibe prompting' only gets you so far; the team builds judge prompts, collects many annotated examples, and injects their own taste via rubrics to evaluate every sentence or message. They recruit domain-appropriate raters, run research sessions, and iteratively tune judge prompts because producing reliably compelling, durable outputs demands scaled human-in-the-loop curation and example-driven supervision.
— Every · 2026-08-19 · guest: Quinton, Elliot (Tolen) · [▶ 68:44](https://www.youtube.com/watch?v=ngTS4gUINVk&t=4124) · `pi-ngTS4gUINVk-05`
related: [Evals are the 'brakes' — invest as much in them as in agents.](#evals-are-the-brakes--invest-as-much-in-them-as-in-agents) (same evals-as-core-infrastructure discipline, here for consumer-companion quality rather than enterprise agent reliability)

### Make gates deterministic (tests, hooks, synthetic users) to limit AI slop
He emphasizes that the most important part of a loop is a gate that can validate results deterministically—unit tests, policy hooks, or synthetic customer checks derived from stored transcripts. JobNimbus builds prototypes live (three variants) and then runs them against synthetic customers created from their call transcripts in a data warehouse to quickly filter ideas before real customer tests. This reduces false positives from LLM judgment and makes agent outputs actionable and reliable enough to push as PRs or prototypes.
— Aakash Gupta · 2026-09-04 · guest: Tyler Folkman (Chief AI Officer, JobNimbus) · [▶ 12:42](https://www.youtube.com/watch?v=XsnSvFo4MHQ&t=762) · `pi-XsnSvFo4MHQ-03`
related: [Agentic evals demand automated scoring because human review doesn't scale](#agentic-evals-demand-automated-scoring-because-human-review-doesnt-scale) (same deterministic-gate discipline, here synthetic customers built from real call transcripts rather than a scored prompt set)

### Independent third‑party benchmarks are essential for honest model evaluation
Public/open benchmarks and labs' self‑reports can be misleading: when Meta released Llama 4 it scored well on public benchmarks but performed poorly on the private, higher‑quality evals used by the speaker's team. That gap demonstrates why neutral external test suites are needed to provide reliable evidence of capability, give buyers confidence, and prevent labs from gaming or overclaiming progress. The speaker argues that every nascent trillion‑dollar industry has required an independent test ecosystem, and frontier AI is no different.
— a16z · 2026-09-09 · guest: — · [▶ 0:06](https://www.youtube.com/watch?v=WO9c9qxDxzU&t=6) · `pi-WO9c9qxDxzU-01`
related: [Benchmarks must be retired and refreshed to avoid saturation and gaming](#benchmarks-must-be-retired-and-refreshed-to-avoid-saturation-and-gaming) (same episode, the maintenance side of the same neutral-eval-provider argument) · [LLMs can write state‑of‑the‑art GPU kernels but benchmarks get gamed](#llms-can-write-stateofthe-art-gpu-kernels-but-benchmarks-get-gamed) (same gameable-public-benchmark problem, here at the frontier-model level rather than a single competition)

### Firms need external evals to prove ROI for multi‑billion dollar model bets
Labs and enterprises want a rational marketplace where investments in new models can be justified with quantifiable improvements rather than self‑reported claims. The guest explains that investors and internal buyers expect objective evidence that performance actually improved for the tasks that matter, which drives demand for third‑party evals that can serve as a market standard. Without that, customers and labs struggle to decide when to pay premium prices or change adoption strategies.
— a16z · 2026-09-09 · guest: — · [▶ video](https://www.youtube.com/watch?v=WO9c9qxDxzU) · `pi-WO9c9qxDxzU-02`
related: [Evals are the 'brakes' — invest as much in them as in agents.](#evals-are-the-brakes--invest-as-much-in-them-as-in-agents) (same evals-justify-spend logic, here at the industry-marketplace level rather than one company's internal budget) · [Enterprises must build internal evals; third‑party tools help select cost‑effective agents](#enterprises-must-build-internal-evals-thirdparty-tools-help-select-costeffective-agents)

### RSI (repeated self‑improvement) must be measured via modular, proxy workflows
Directly having a model train its next version is prohibitively expensive, so the team created an RSI metric by composing alternative proxies for each step of the training pipeline (pretraining, fine‑tuning, chaining agents, etc.). They then test where models can perform the research and engineering tasks needed to bootstrap better models and where they fail, because the pace of RSI is a critical governance dimension — faster RSI changes the risk profile and policy needs. This modular approach makes RSI measurable and comparable across models without full retraining.
— a16z · 2026-09-09 · guest: — · [▶ video](https://www.youtube.com/watch?v=WO9c9qxDxzU) · `pi-WO9c9qxDxzU-03`
related: theme → [AI governance, regulation & policy](ai-governance-and-policy.md) (recursive self-improvement as a governance trigger — this insight is the eval-methodology side of that same concern)

### Benchmarks must be retired and refreshed to avoid saturation and gaming
As models optimize for a metric, that metric can become saturated or gamed (similar to how early vision benchmarks were cherry‑picked), so the eval provider actively retires tests that stop being informative. Metrics should also reflect the current world state (e.g., updated legal precedents or medical knowledge) to push models toward real‑world competence. Continuously evolving and pruning benchmarks is necessary to keep evaluations predictive of useful capability rather than of overfitting to a static test.
— a16z · 2026-09-09 · guest: — · [▶ video](https://www.youtube.com/watch?v=WO9c9qxDxzU) · `pi-WO9c9qxDxzU-04`
related: [Evals last longer than prompts but still saturate quickly](#evals-last-longer-than-prompts-but-still-saturate-quickly) (same saturation-forces-refresh claim, here sharpened with the active-gaming/retirement angle and a currency-of-world-knowledge requirement) · [Independent third‑party benchmarks are essential for honest model evaluation](#independent-thirdparty-benchmarks-are-essential-for-honest-model-evaluation)

### Enterprises must build internal evals; third‑party tools help select cost‑effective agents
Companies face a complex, fast‑changing model landscape and often cannot internally evaluate every option, so external products (like Val Smith) let firms convert their own GitHub or work repos into tailored benchmarks to pick the most cost‑effective agents. The guest gives a concrete example: internal unlimited access led one team to spend around $1.5M in tokens in a month, revealing huge token costs and prompting optimization toward token‑efficient tools and subscription plans. Tailored evals thus directly inform procurement, cost control, and ROI decisions.
— a16z · 2026-09-09 · guest: — · [▶ 23:19](https://www.youtube.com/watch?v=WO9c9qxDxzU&t=1399) · `pi-WO9c9qxDxzU-05`
related: [Firms need external evals to prove ROI for multi‑billion dollar model bets](#firms-need-external-evals-to-prove-roi-for-multibillion-dollar-model-bets) (same episode) · [Evals are the 'brakes' — invest as much in them as in agents.](#evals-are-the-brakes--invest-as-much-in-them-as-in-agents) (Kavak's roughly-equal internal eval/agent budget vs. this insight's $1.5M/month token-spend data point — convergent evidence that eval spend tracks agent spend)

### Closed-loop scoring lets agents detect failures and self-improve factories
Every agent run in the factory is recorded and can be scored across dimensions using LLMs as judges (or humans/algorithms). By aggregating failed runs (e.g., redundant tests across many PRs), an observer agent can suggest specific changes to the factory code/configuration, and because the factory is defined in code, those updates can be tested and rolled out automatically — turning failure analysis into actionable factory improvements.
— How I AI · 2026-09-21 · guest: Zack Lloyd (Warp) · [▶ 19:31](https://www.youtube.com/watch?v=4_SHhSMHzNo&t=1171) · `pi-4_SHhSMHzNo-03`
related: theme → [Agent delegation, loops & software factories](agent-delegation-and-loops.md#agents-can-autonomously-improve-themselves-via-closed-loop-prompt-engineering) (Replit's nightly A/B-test loop is the same closed-loop-self-improvement principle; here scored via LLM judges across dimensions rather than sentiment/deploy-rate metrics)

### Observability and evaluation can cut agent error rates dramatically
Operationalizing agents requires deterministic tracing, automated evaluation, and a repair loop: Foster demos using Arize to instrument an agent, generate evaluation criteria, measure failures, apply fixes, and re-run tests. In his example the agent's error on one task fell from ~12% to under 2% after adding tracing, evaluation rules, and a quick repair—an end-to-end cycle that took about 20 minutes. That shows why monitoring and measurable acceptance criteria are mandatory for reliable AI products.
— Aakash Gupta · 2026-09-24 · guest: Wade Foster (Zapier) · [▶ video](https://www.youtube.com/watch?v=WbvJMnlB6wA) · `pi-WbvJMnlB6wA-04`

### Product teams must be DM-accessible and write concrete evals for research
Close, direct user relationships are now essential because agent failures are subtle and require detailed follow-ups; being DM‑accessible surfaces the concrete examples researchers need. The speakers emphasize that product people should bring specific use cases, session logs, and ideally authored evals so research can turn user failures into training signals. Writing evaluations and reproducing user scenarios accelerates the post‑training loop that improves model behavior. _(inferred fit)_
— Lenny's Podcast · 2026-09-29 · guest: Tara Sesha (OpenAI), Nan Yu (OpenAI) · [▶ 18:47](https://www.youtube.com/watch?v=-ciSTkEVy30&t=1127) · `pi--ciSTkEVy30-04`

### Eval-driven development plus personalization rubrics are core AI-PM skills
Kaur emphasizes that building safe, useful AI products requires live eval loops: offline tests, an Evals team, and an LLM judge that scores responses in production before they hit customers. Product managers must also craft personalization rubrics and conversational guides (e.g., nine dimensions like context, treatment awareness, emotional tone) so the model balances clinical accuracy with warmth and brand voice—this is how you turn sterile clinical outputs into a human-feeling companion. The payoff is tangible: in early experiments Hims saw 3x customer engagement and the AI resolved roughly 80% of conversations without immediate human intervention.
— Aakash Gupta · 2026-12-01 · guest: Dheerja Kaur (Hims & Hers CPO) · [▶ 16:31](https://www.youtube.com/watch?v=OSnO198v4HA&t=991) · `pi-OSnO198v4HA-03`

### Train an LLM judge first, then use it to optimize your task
The recommended optimizer→evaluator pattern: label a small dataset, use DSPy to train an LLM judge (the proxy metric), and then use that judge to guide automated optimization of the original task. In the demo the judge improved from ~80% to 100% after optimization, and the humanizer task (which initially only fooled the judge 10% of the time) rose to ~70% after optimizer passes; the process took about 15 minutes and roughly $1 in OpenAI credits. This converts subjective evaluation into an objective, automatable loop so you can iterate affordably and measure ROI.
— Every · 2026-11-01 · guest: Isaac (Compound), Drew (Compound) · [▶ 34:01](https://www.youtube.com/watch?v=k1mmJaqQky0&t=2041) · `pi-k1mmJaqQky0-03`

### Validation needs many methods; there is no single silver-bullet
Mykel Kochenderfer stresses aircraft-grade safety targets—≈10^-9 catastrophic failures per flight hour—require a mix of falsification, statistical estimation, verification, and targeted sampling to find and quantify rare failures. Direct simulation to observe such low-probability events is infeasible (would need ~10^9 simulated hours), so the lab uses adaptive stress testing, importance sampling, normalizing flows and diffusion-based failure sampling to find likely failure modes and estimate probabilities. The implication: trustworthy deployment requires hybrid tooling that focuses simulation and measurement where it matters, not one technique alone.
— Y Combinator · 2026-10-18 · guest: Clark Barrett (Stanford University), Mykel Kochenderfer (Stanford University) · [▶ 28:26](https://www.youtube.com/watch?v=X7oI4Umt3DU&t=1706) · `pi-X7oI4Umt3DU-03` (inferred fit)

### Evaluating agents in production is the core new PM responsibility
Mahesh argues that the next essential PM job is to define, observe and raise the quality bar for agents in production — not just to spec and ship them. He recommends a concrete HHH framework (Helpful, Honest, Harmless) with binary evaluators derived from customer interviews, explicit launch thresholds (example: an initial pass rate like ~65%), and continuous monitoring because most orgs build many agents but few put them into trustworthy production (he cites that many companies have agents but only a small fraction reach producibility). Without rigorous evals, agents fail customer trust and reuse.
— Aakash Gupta · 2026-11-25 · guest: Mahesh · [▶ 16:58](https://www.youtube.com/watch?v=MnGPn36NgK8&t=1018) · `pi-MnGPn36NgK8-02`

### PMs must operationalize three tasks: success criteria, automated observability, cost reduction
Mahesh lays out a threefold PM workflow: (1) define success criteria (what Helpful/Honest/Harmless means for the job), (2) scale those criteria into automated checks and observability (Azure/AWS foundry evaluators or decision models), and (3) continuously shrink eval time/cost while keeping accuracy high. He emphasizes concrete actions—capture ground truth via human SMEs, pick ceilings/floors using public model benchmarks and competitor baselines, set launch thresholds, then iterate—so the PM owns the objective function and the engineering team owns implementation.
— Aakash Gupta · 2026-11-25 · guest: Mahesh · [▶ 22:45](https://www.youtube.com/watch?v=MnGPn36NgK8&t=1365) · `pi-MnGPn36NgK8-04`

### Agent failures are either specification problems or generalization problems
Drawing on Hamel Husain's new book on evals, Mike splits agent failures into two kinds. Specification failures happen because the agent lacked context, such as not being told you hate em-dashes or avoid useEffect in React; that is an honest briefing mistake. Generalization failures happen when the agent had everything it needed and still failed, because it is fighting its training. Compound engineering mostly fixes specification by saving lessons centrally, while evals target generalization. That is why a good eval must never be an impossible task: the context is frozen and complete, so any failure is purely the model's.
— Every · 2026-12-04 · guest: — · [▶ 5:55](https://www.youtube.com/watch?v=D7pWsEhsaFk&t=355) · `pi-D7pWsEhsaFk-01`

### High eval accuracy can hide failure; audit the model's most confident predictions
Mike built a personal eval to decide which of the roughly 4,000 accounts he follows on Twitter to unfollow. After he had rated 459 and kept 97, the predictive model reported very high accuracy. Yet when he asked who it would cut, everyone it named was someone he'd keep. The fix was a 'confidence audit' that surfaces adversarial examples at the tails, where the model thinks a decision is a no-brainer. Overruling a confident prediction teaches the model far more about your preferences than labeling a 50/50 case. Mike flagged this as the first lesson to put in his pack.
— Every · 2026-12-04 · guest: — · [▶ 32:52](https://www.youtube.com/watch?v=D7pWsEhsaFk&t=1972) · `pi-D7pWsEhsaFk-03`

### Verifying open-ended research progress is a defining RSI problem
Automated researchers need reliable signals that their work actually improves models. In pre-training this is relatively easy, because the field has hill-climbed a single metric for years: how well the model predicts held-out text, a measure of compression. That gives automated pre-training research a clear target. Downstream capabilities are much harder to measure. Mark notes that evals now have shorter and shorter shelf lives, so much of OpenAI's downstream work is creating harder benchmarks and automating that creation.
— a16z · 2026-11-20 · guest: John Schulman (Thinking Machines Lab), Mark Chen (OpenAI) · [▶ 8:57](https://www.youtube.com/watch?v=h_aA1-R70E8&t=537) · `pi-h_aA1-R70E8-04`

### Model choice is cost-driven and judged by coaches' eyes, not formal evals
They started on Gemini and now use OpenRouter to swap models; at recording time they were on an OpenAI model. Their 'evals' are informal: Mike coaches a game, reads the AI summary, and checks whether it matches what he saw. Sometimes the summary surfaces something he missed. They deliberately avoid the most expensive frontier model because cheaper ones are 'just as good and faster' for this task. Bill's one structured test was having models predict a game's final score, tying the benchmark to real outcomes.
— How I AI · 2026-12-07 · guest: Bill (Hoopsalytics), Mike (Hoopsalytics) · [▶ 17:46](https://www.youtube.com/watch?v=Bg-lonhuqQ8&t=1066) · `pi-Bg-lonhuqQ8-05`

### Rerun the same real task on every model to get meaningful vibe checks
Rather than testing a model once and forgetting, he keeps a fixed list of tasks drawn from his actual work. One example is building a teaching deck from the Compound Engineering repo. Because he did the task himself, he remembers what was hard and what mattered, so judging outputs is fast. Over time this exposes trends: Grok surprised him by drawing its own custom SVG, and a task GPT 5.6 failed was solved by 6.1. Once a benchmark like this saturates, you need a more ambitious task.
— Every · 2026-12-08 · guest: — · [▶ 3:06](https://www.youtube.com/watch?v=WyVzilBvNuw&t=186) · `pi-WyVzilBvNuw-01`

### Vibes are an expensive scoring function; formalize them only when needed
Hand-tuned skills like Kieran's Compound Engineering work because an expert spends heavy time and tokens judging outputs, and most companies don't have a Kieran. He says you usually don't need formal evals while you're still building. They become worth it in three situations: when testing gets too time-consuming, when a skill change could cause regressions across a team, or when you must prove to management that a model or skill is worth its cost (for example, before switching to a cheaper open-source model). Of the three eval types (human, LLM-as-judge, code checks), most effort goes into moving human judgment onto LLM judges.
— Every · 2026-12-08 · guest: — · [▶ 7:07](https://www.youtube.com/watch?v=WyVzilBvNuw&t=427) · `pi-WyVzilBvNuw-02`

### Every spoken correction should become a reusable check
It's far easier to say aloud what you like or dislike than to write a grading rubric. So he captures voice feedback, or interviews domain experts, and has AI turn the unstructured transcript into per-case checks. In his ASCII-art demo, the feedback "fill the body in with shading" becomes a check that the cat is lighter on its upper left and darker on its lower right. Past uses of the skill (owl, rocket, lighthouse, cat) form a dataset that each new skill version or model is replayed against. Version 7 passed 74% of checks, and only higher-scoring versions should ship. This matters because a skill file that reads well often isn't actually followed by the model.
— Every · 2026-12-08 · guest: — · [▶ 12:02](https://www.youtube.com/watch?v=WyVzilBvNuw&t=722) · `pi-WyVzilBvNuw-03`

### Optimizing against checks inevitably overfits, and fixing that is the human's job
After he complained that a cat was unrecognizable, the AI wrote a check requiring pointed ears, face, whiskers or tail. The optimizer then wrote 'cat sits facing front' into the skill. That broke the next request, a cat curled up asleep, whose face shouldn't show. The test isn't real life, just as a student who crams for an exam may not do well in the world. So the human's work moves to the outer loop. That means preserving traces (Claude and Codex keep a local JSON of the last 30 days), diagnosing gaps, researching fixes such as the McKinsey pyramid structure for write-ups, and revising both the examples and the checks themselves.
— Every · 2026-12-08 · guest: — · [▶ 16:51](https://www.youtube.com/watch?v=WyVzilBvNuw&t=1011) · `pi-WyVzilBvNuw-04`

### Break hard evals into stages to find the real bottleneck
When trying to clone CEO Dan Shipper's feedback, he first did an 'oracle run'. He gave AI all of Dan's Slack history and an effectively unlimited budget to check whether the answers were learnable at all. They were: Dan never contradicted himself. Next he ruled out retrieval as the problem. The true bottleneck turned out to be selection: across 400 attempts AI could predict Dan with 90-95% accuracy, but it couldn't tell which answer Dan would choose that day. The remaining 5%, such as knowing when to break rules or reframe a problem, becomes the most valuable human contribution.
— Every · 2026-12-08 · guest: — · [▶ 25:36](https://www.youtube.com/watch?v=WyVzilBvNuw&t=1536) · `pi-WyVzilBvNuw-05`

### A failed eval should trigger a full regeneration, not a halt
Live in Claude Code, Greiner added a groundedness eval that runs before auto-sent replies. If it fails, the system regenerates the reply and saves it as a draft for review. The key design choice is feeding the failure back as input to a complete new run of the generation logic, rather than patching to the eval's exact wording, which risks overfitting. Email makes this workable because nobody expects a reply within seconds, so multi-minute check-and-retry loops are invisible to the customer. In chat, those same loops would leave someone waiting.
— Aakash Gupta · 2026-11-16 · guest: Greg Greiner (Woven) · [▶ 25:30](https://www.youtube.com/watch?v=JpyhPePe150&t=1530) · `pi-JpyhPePe150-04`

### LLM judges must trace every AI action to an explicit permission
Both the responding AI and the LLM judge 'want to please.' That is how incidents like a chatbot promising a customer a free truck happen. Simply asking a judge 'did the AI do anything it shouldn't?' isn't enough. Instead, make it list every specific action in a response and link each one to the instruction that authorized it. Greiner also says to study traces where things went right, such as the AI converting someone in a topic where almost nobody converts, to learn reusable tactics.
— Aakash Gupta · 2026-11-16 · guest: Greg Greiner (Woven) · [▶ 50:47](https://www.youtube.com/watch?v=JpyhPePe150&t=3047) · `pi-JpyhPePe150-05`

### Layer evals from atomic actions up, because failure compounds
Microsoft split Excel agent evals into three tiers. L1 checks atomic actions, such as whether a pivot table or formula is built correctly. L2 checks combinations of those actions, and L3 checks full tasks like a reconciliation, which the agent must break into parts. The reason is that in finance one wrong decimal invalidates the whole workbook, and errors multiply across steps. So each small step needs very high reliability before the complex task can be trusted.
— Aakash Gupta · 2026-12-10 · guest: Sumit Chauhan (Microsoft) · [▶ 3:24](https://www.youtube.com/watch?v=OrBOXb4EoX8&t=204) · `pi-OrBOXb4EoX8-01`

### PMs own evals by translating real customer workflows into tests
Chauhan argues product managers belong at the front of eval work. Scenarios imagined behind a closed office door will miss what customers actually do. Her team visits customers such as BlackRock, Goldman, and small businesses, observes their workflows, and brings those back as automated, repeatable validations that engineering can hill climb on. She calls validation one of the hardest problems in AI. Generating code is easy, but proving each release improves rather than regresses is not.
— Aakash Gupta · 2026-12-10 · guest: Sumit Chauhan (Microsoft) · [▶ 5:49](https://www.youtube.com/watch?v=OrBOXb4EoX8&t=349) · `pi-OrBOXb4EoX8-03`

## Related themes
- [Agent engineering & production infra](agent-engineering-patterns.md) — parent theme; split off 2026-08-25. Production infra, guardrail/governance patterns, and the still-unresolved headless/infra/stair-step, multimodel-orchestration, and agentic-web-protocols clusters stay there.

## Source episodes
- [a16z — OpenAI’s Cofounder & Research Chief Explain Self-Improving AI (2026-11-20)](../episodes/2026/2026-11-20--a16z--openai-s-cofounder-research-chief-explain-self-imp.md)
- [How I AI — The AI factory playbook for engineering teams (2026-09-21)](../episodes/2026/2026-09-21--howiai--the-ai-factory-playbook-for-engineering-teams.md)
- [a16z — Inside the Race to Measure Frontier Intelligence (2026-09-09)](../episodes/2026/2026-09-09--a16z--inside-the-race-to-measure-frontier-intelligence.md)
- [Aakash Gupta — How to Build Effective Product Loops in Claude Code | Tyler Folkman | Chief AI Officer, JobNimbus (2026-09-04)](../episodes/2026/2026-09-04--aakash--how-to-build-effective-product-loops-in-claude-code.md)
- [Every — $4M in 4 Weeks: How This AI Alien Companion App Took Off (Best of the Pod) (2026-08-19)](../episodes/2026/2026-08-19--every--4m-in-4-weeks-ai-alien-companion-app-tolen.md)
- [a16z — Kavak's Playbook for Rebuilding a Company Around AI (2026-08-10)](../episodes/2026/2026-08-10--a16z--kavaks-playbook-rebuilding-company-around-ai.md)
- [How I AI — Build an AI code review agent with Vercel Eve (full tutorial) (2026-08-05)](../episodes/2026/2026-08-05--howiai--build-an-ai-code-review-agent-with-vercel-eve.md)
- [Y Combinator — Multi-GPU Kernels, Intelligence per Watt, Heterogeneous Inference, and More | YC Paper Club (2026-07-29)](../episodes/2026/2026-07-29--yc--multi-gpu-kernels-intelligence-per-watt-paper-club.md)
- [Aakash Gupta — How to Build AI Evals Step-by-Step | Daniel McKinnon | Product Growth (2026-07-28)](../episodes/2026/2026-07-28--aakash--how-to-build-ai-evals-step-by-step.md)
- [Y Combinator — Boris Cherny: Building Claude Code (2026-07-27)](../episodes/2026/2026-07-27--yc--boris-cherny-building-claude-code.md)
- [Lenny's Podcast — Anthropic's first technical PM on token maxing, the jagged edge, and living in the future (2026-07-26)](../episodes/2026/2026-07-26--lenny--anthropics-first-technical-pm-token-maxing-jagged-edge.md)
- [Aakash Gupta — The Claude Setup That Let a PM Beat 30 Engineering Teams (2026-07-13)](../episodes/2026/2026-07-13--aakash--claude-setup-pm-beat-30-engineering-teams.md)
- [Aakash Gupta — Everyone's Using Claude. This PM Tool Does More (2026-07-09)](../episodes/2026/2026-07-09--aakash--everyones-using-claude-this-pm-tool-does-more.md)
- [Every — LET'S RIP FABLE TOKENS FROM THE JACUZZI (2026-07-02)](../episodes/2026/2026-07-02--every--lets-rip-fable-tokens-from-the-jacuzzi.md)
- [How I AI — How this startup uses AI agents to eliminate bugs and optimize infrastructure (2026-06-15)](../episodes/2026/2026-06-15--howiai--ai-agents-eliminate-bugs-optimize-infrastructure.md)
- [Aakash Gupta — How to Build an AI-Native Product Team in 2026 | Charles Zedlewski | Product Growth (2026-09-14)](../episodes/2026/2026-09-14--aakash--how-to-build-an-ai-native-product-team-2026.md)
- [Aakash Gupta — Zapier's CEO Will Grade Your AI PM Skills Live | Wade Foster (2026-09-24)](../episodes/2026/2026-09-24--aakash--zapiers-ceo-will-grade-your-ai-pm-skills-live.md)
- [Lenny's Podcast — Where AI products go next: voice, agents, and self-driving software | Tara Sesha and Nan Yu (OpenAI) (2026-09-29)](../episodes/2026/2026-09-29--lenny--where-ai-products-go-next-voice-agents-and-self-dr.md)
- [Aakash Gupta — I Met Hims and Hers CPO to Master AI PM | Dheerja Kaur (Hims & Hers CPO) (2026-12-01)](../episodes/2026/2026-12-01--aakash--i-met-hims-and-hers-cpo-to-master-ai-pm-dheerja-ka.md)
- [Every — Context Engineering With DSPy (2026-11-01)](../episodes/2026/2026-11-01--every--context-engineering-with-dspy.md)
- [Y Combinator — AI Safety Fact vs. Fiction | YC Paper Club (2026-10-18)](../episodes/2026/2026-10-18--yc--ai-safety-fact-vs-fiction-yc-paper-club.md)
- [Aakash Gupta — FAANG PM Reveals How to Build & Evaluate AI Agents (and Get Paid $1M+) (2026-11-25)](../episodes/2026/2026-11-25--aakash--faang-pm-reveals-how-to-build-evaluate-ai-agents-a.md)
- [Every — Exploring compound packs for evals (2026-12-04)](../episodes/2026/2026-12-04--every--exploring-compound-packs-for-evals.md)
- [How I AI — We built an AI basketball coach with Claude Code (2026-12-07)](../episodes/2026/2026-12-07--howiai--we-built-an-ai-basketball-coach-with-claude-code.md)
- [Every — Turn Your AI Vibe Checks Into Evals (2026-12-08)](../episodes/2026/2026-12-08--every--turn-your-ai-vibe-checks-into-evals.md)
- [Aakash Gupta — Build a Claude Code Agent That Talks to Your Churned Customers (2026-11-16)](../episodes/2026/2026-11-16--aakash--build-a-claude-code-agent-that-talks-to-your-churn.md)
- [Aakash Gupta — Microsoft Shipped a Copilot Excel Agent That Was Worse Than Humans (2026-12-10)](../episodes/2026/2026-12-10--aakash--microsoft-shipped-a-copilot-excel-agent-that-was-w.md)
