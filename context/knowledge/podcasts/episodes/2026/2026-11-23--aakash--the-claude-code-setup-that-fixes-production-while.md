# Aakash Gupta — The Claude Code Setup That Fixes Production While Engineers Sleep

_source: youtube · channel: Aakash Gupta · published: 2026-11-23_
_video: https://www.youtube.com/watch?v=-xQPRlk7VRE_
_guests: —_
_captured: 2026-12-06 (Path A) · digest run 20261205T1317-catchup_

## Summary
An engineer at TinyFish, a web-infrastructure company for AI agents, walks through his Claude Code workflow: design and planning, AI code review, CI/CD, and an experimental 'ops agent' that monitors production and ships fixes on its own. His argument is that agent-assisted coding is becoming a commodity. The real differentiator over the next six months is building the machinery that lets agents safely review, deploy, operate and improve software in production. He adds that companies that wait for this to arrive off the shelf will fall badly behind.

## Insights extracted (6)

- `pi--xQPRlk7VRE-01` — **AI reviewers can auto-merge low-risk PRs, removing the human bottleneck** → theme [Agent harness engineering](../../themes/agent-harness-engineering.md)
  - detail: Once agents produce tens of thousands of lines of code, human code review becomes the constraint. This is true even at TinyFish, whose ex-Meta engineers take review seriously. They let CodeRabbit act as a full reviewer: it requests changes, the coding agent responds, and the two iterate until both are satisfied. Low-risk PRs are then auto-approved and merged, while anything high-risk gets a tagged human engineer. The non-obvious part is the 'constitution', an org-wide knowledge base of coding conventions and review strictness. It keeps the reviewer from spiraling into endless nitpicks that burn tokens, and a senior engineer owns and iterates on it.
  - anchor: "the human the human reviewer becomes the bottleneck" · t=621 · [▶ 10:21](https://www.youtube.com/watch?v=-xQPRlk7VRE&t=621)

- `pi--xQPRlk7VRE-02` — **Frontload heavy design docs so agents can build for 20+ hours** → theme [Agent delegation, loops & software factories](../../themes/agent-delegation-and-loops.md)
  - detail: Instead of babysitting agents that ask questions every half hour, which causes 'AI fatigue' as you cycle through a dozen sessions, he spends human time up front. He brainstorms by voice, asks the agent to challenge his ideas and research competitors, then layers a PRD, an engineering plan and an implementation plan. He has the agent list the 10–15 decisions that need his attention and decide the low-risk ones itself. His reasoning is that agents drift when they make assumptions about things that weren't discussed or documented. Thorough docs let one agent run for hours or days while he designs the next feature in parallel.
  - anchor: "tend to frontload a lot of the designs and considerations" · t=1307 · [▶ 21:47](https://www.youtube.com/watch?v=-xQPRlk7VRE&t=1307)

- `pi--xQPRlk7VRE-03` — **An ops agent should watch production telemetry and fix long-tail bugs** → theme [Agent engineering & production infra](../../themes/agent-engineering-patterns.md)
  - detail: TinyFish built its own observability stack of logs (a verbose replay of what happened), metrics (numbers like CPU, latency and request counts) and traces (how a request flows across microservices). An agent continuously reads all three. Traditionally, rare, hard-to-reproduce errors sit in a Sentry backlog and never get fixed, so systems quietly degrade. In one live example, the agent noticed that hitting an LLM's max-token limit returned a server error when it should have been a client error. It opened a Linear ticket like an engineer would, wrote the fix, got CodeRabbit approval and auto-deployed to staging, all without a human.
  - anchor: "we really believe AI agents are better ones to consume this huge amount of data" · t=1775 · [▶ 29:35](https://www.youtube.com/watch?v=-xQPRlk7VRE&t=1775)

- `pi--xQPRlk7VRE-04` — **Agents make 1% partial rollouts affordable for every change** → theme [Agent engineering & production infra](../../themes/agent-engineering-patterns.md)
  - detail: He argues every change, even a critical fix, should go out as a partial rollout or A/B test. For example, ship to 1% of users and watch for an hour for regressions, as the last defense against catastrophe. Historically this was unrealistic for teams of hundreds of engineers, because a human had to watch the rollout stats and make the call. Now an agent can do that judgment, which is why he claims agent-run operations can be safer and more efficient than human ones.
  - anchor: "you should always do this uh partial roll out always" · t=2282 · [▶ 38:02](https://www.youtube.com/watch?v=-xQPRlk7VRE&t=2282)

- `pi--xQPRlk7VRE-05` — **Speed now beats deliberation because the real cost is not building** → theme [Product discovery & strategy](../../themes/product-discovery-and-strategy.md)
  - detail: He pushes back on the Marty Cagan-style emphasis on 'build the right thing'. That approach existed because building was expensive: about six months to lock a PRD with every director's sign-off, then three to six more for engineering design. With building nearly free, the best feedback comes from real users rather than a room of PMs. Fast doesn't mean slop, because the hard part is production-grade quality. He frames the real risk of waiting not as one missed product but as failing to build an organizational 'muscle' that will be very hard to catch up on within six to twelve months. His own scar tissue: TinyFish spent too long debating risks and should have started earlier.
  - anchor: "building fast uh does not mean shipping slop" · t=2620 · [▶ 43:40](https://www.youtube.com/watch?v=-xQPRlk7VRE&t=2620)

- `pi--xQPRlk7VRE-06` — **AI agents are picky users, so continuous production hill-climbing wins** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: TinyFish sells search, fetch and web-agent services mostly consumed by other AI agents. He expects there to be trillions of these agents, which benchmark, compare prices and choose vendors without listening to marketing. Their diverse calls surfaced endless edge cases that were impossible to fix the traditional way. Continuously 'hill climbing in production' with the ops-agent loop let TinyFish build a reputation among agents as best-in-class. He credits this for hockey-stick growth, with each revenue jump from $100K to $200K to $300K coming faster than the last.
  - anchor: "we really should consider agents as the new type of users" · t=3525 · [▶ 58:45](https://www.youtube.com/watch?v=-xQPRlk7VRE&t=3525)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
