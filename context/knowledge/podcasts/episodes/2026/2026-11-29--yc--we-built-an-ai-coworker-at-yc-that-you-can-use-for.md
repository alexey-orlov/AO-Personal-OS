# Y Combinator — We Built An AI Coworker At YC That You Can Use For Free

_source: youtube · channel: Y Combinator · published: 2026-11-29_
_video: https://www.youtube.com/watch?v=2e0fJekCBxk_
_guests: —_
_captured: 2026-12-03 (Path A) · digest run 20261202T1318-catchup_

## Summary
The video demos QM, an open-source AI 'coworker' built at YC that integrates into Slack and internal systems, lets teams pick which model to run, and gives agents explicit goals and compute budgets. The throughline is that model-agnostic agents plus per-user scopes and enforced work budgets unlock real productivity for technical and non-technical staff, but they still need high-level human guidance to avoid short-term, brittle fixes.

## Insights extracted (4)

- `pi-2e0fJekCBxk-01` — **An AI coworker can act inside Slack and your production systems** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: QM can be invoked like a teammate inside Slack—users tag it, assign it to a job, and it works within per-employee 'scopes' and shared projects so collaborators see each other's work. Because QM can connect to systems like Gmail and an internal database and expose small apps, non-engineers were able to run the hackathon application workflow without a developer writing glue code. That makes the agent behave like an actionable, trusted assistant rather than a read-only tool.
  - anchor: "QM, can you take a look for us?" · t=225 · [▶ 3:45](https://www.youtube.com/watch?v=2e0fJekCBxk&t=225)

- `pi-2e0fJekCBxk-02` — **Model-agnostic agents let teams switch providers to bypass limits** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: QM is not tied to a single provider: teams can run Astro, Anthropic, Gemini, or open-source models and switch between them as needed. The hosts give the example that Anthropic refused a malicious request (creating a virus), and being able to pivot to another model or provider is useful for legitimate frontier research or cybersecurity tasks that some providers block. This flexibility matters because it reduces dependency-on-policy decisions at a single vendor and enables use cases otherwise prevented by one provider's filters.
  - anchor: "it's not tied to any of the any of the big labs" · t=275 · [▶ 4:35](https://www.youtube.com/watch?v=2e0fJekCBxk&t=275)

- `pi-2e0fJekCBxk-03` — **Enforcing a time/compute budget produces much deeper agent work** → theme [Agent delegation, loops & software factories](../../themes/agent-delegation-and-loops.md)
  - detail: QM supports explicit 'goals' and a grind/budget setting that forces an agent to spend a minimum amount of thinking/compute on a task; the team showed that asking an agent to spend at least 30 minutes produced a 700-line diff versus a 180-line diff without the budget. The larger output isn’t automatically correct—human review is still required—but the budgeted run explored many more avenues and demonstrates a practical way to 'token‑max' for higher-value outputs. For organizations, that means paying more for compute can yield disproportionate leverage if you then optimize for cheaper runtimes later.
  - anchor: "you should just spend like at least 30 minutes thinking about it" · t=346 · [▶ 5:46](https://www.youtube.com/watch?v=2e0fJekCBxk&t=346)

- `pi-2e0fJekCBxk-04` — **Agents create short-term band-aid fixes without long-term context** → theme [Agent harness engineering](../../themes/agent-harness-engineering.md)
  - detail: Because agents are typically trained to solve discrete evals, they tend to optimize immediate fixes and ignore long-lived architecture consequences, producing code that can break months later. The team combats this with a 'master spec'—a high-level vision and system context that orients agents to the product's longer-term goals—and by keeping humans in the loop as managers who set priorities and review system-level decisions. This highlights that agent orchestration changes engineering work: more systems-level guidance and oversight, less pure low-level coding.
  - anchor: "agents will go and try to do like the exact thing" · t=599 · [▶ 9:59](https://www.youtube.com/watch?v=2e0fJekCBxk&t=599)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
