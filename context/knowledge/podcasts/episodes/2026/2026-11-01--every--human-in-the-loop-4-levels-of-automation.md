# Every — Human in the loop - 4 levels of automation

_source: youtube · channel: Every · published: 2026-11-01_
_video: https://www.youtube.com/watch?v=89GDesx-hTw_
_guests: —_
_captured: 2026-12-02 (Path A) · digest run 20261202T0547-silent_

## Summary
The host builds an interactive 'work autonomy' board with an LLM agent to classify ten common business tasks across four automation levels: human (no AI), human-in-the-loop, orchestrate (delegate to agents), and automate (fully autonomous). His central argument is that many execution tasks — coding, QA, debugging, admin, marketing — are migrating toward orchestration and full automation, while high-trust, creative, and people-facing work like strategy, product ideation, and coordination should remain human or human-in-the-loop. He stresses the practical ordering: you must automate monitoring/QA and verification before safely automating code generation, and you should intentionally choose where humans stay involved.

## Insights extracted (5)

- `pi-89GDesx-hTw-01` — **Work fits into four concrete automation levels** → theme [Agent delegation, loops & software factories](../../themes/agent-delegation-and-loops.md)
  - detail: The speaker defines a four-level taxonomy for work: (1) human (no AI), (2) human-in-the-loop (iterative collaboration), (3) orchestrate (you delegate tasks and trigger agents), and (4) automate (agents also choose when to run). He builds the taxonomy into an interactive board and uses it to classify ten business work types, arguing the framework helps decide when human attention is necessary versus wasteful. The value is operational: it turns an abstract debate about AI into a decision-making tool for product and org design.
  - anchor: "One is human no AI. Second is human in the loop" · t=503 · [▶ 8:23](https://www.youtube.com/watch?v=89GDesx-hTw&t=503)

- `pi-89GDesx-hTw-02` — **Coding, building, and QA are moving toward full automation** → theme [Agent delegation, loops & software factories](../../themes/agent-delegation-and-loops.md)
  - detail: He places implementation work — coding, prototyping, code review, and QA — into the 'automate' bucket, arguing modern agent workflows (LFG, compound engineering) can generate, test, and patch code end-to-end. He reasons that once models and toolchains can reliably run tests, fix stack traces, and deploy, the bulk of engineering execution can be automated or orchestrated by agents. This matters because it changes the role of engineers from typing code to designing verification, safety, and higher-level product direction.
  - anchor: "coding and building automate. Okay. Just implementation prototyping." · t=1742 · [▶ 29:02](https://www.youtube.com/watch?v=89GDesx-hTw&t=1742)

- `pi-89GDesx-hTw-03` — **Orchestrate differs from automate: humans seed and decide** → theme [Agent delegation, loops & software factories](../../themes/agent-delegation-and-loops.md)
  - detail: Orchestration means a human kicks off and delegates a defined flow to agents (e.g., 'resolve this customer support issue'), while automation lets agents both decide and execute when tasks run. He emphasizes keeping humans as decision-makers for seeds and priorities to avoid uncontrolled, ungrounded agent-generated work. The practical consequence is to design systems where agents take responsibility for execution but humans retain control over goals, constraints, and verification.
  - anchor: "the third category is orchestrate which means you delegate" · t=763 · [▶ 12:43](https://www.youtube.com/watch?v=89GDesx-hTw&t=763)

- `pi-89GDesx-hTw-04` — **Human relationships and strategic creativity should remain human-led** → theme [Agent delegation, loops & software factories](../../themes/agent-delegation-and-loops.md)
  - detail: For strategy, product/system design, and coordination (PM, hiring, coaching), he argues humans should remain engaged because these tasks require creativity, judgement, and human-to-human trust. Even when specs, tickets, and operational tasks are automated, the 'human operations' side — conversations, one-on-ones, leadership decisions — still benefits from human presence. The implication is to automate transactional work while protecting the human spaces where trust and nuance matter.
  - anchor: "humans talking to humans is something we need still" · t=2266 · [▶ 37:46](https://www.youtube.com/watch?v=89GDesx-hTw&t=2266)

- `pi-89GDesx-hTw-05` — **Automating debugging and verification is a prerequisite to automating coding** → theme [Agent delegation, loops & software factories](../../themes/agent-delegation-and-loops.md)
  - detail: He insists that reliable monitoring, debugging, and autonomous fixes must be in place before you trust agents to generate and deploy code: otherwise automation is unsafe. He gives the logic that automatic code creation requires automatic detection and rollback/fix loops so production problems are addressed quickly and safely. That ordering affects product roadmaps: prioritize automated QA, alerts, and remediation before moving to fully autonomous engineering runs.
  - anchor: "Debugging maintenance is automate and that is important" · t=1831 · [▶ 30:31](https://www.youtube.com/watch?v=89GDesx-hTw&t=1831)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
