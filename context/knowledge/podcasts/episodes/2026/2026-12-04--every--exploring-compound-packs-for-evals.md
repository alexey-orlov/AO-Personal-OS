# Every — Exploring compound packs for evals

_source: youtube · channel: Every · published: 2026-12-04_
_video: https://www.youtube.com/watch?v=D7pWsEhsaFk_
_guests: —_
_captured: 2026-12-05 (Path A) · digest run 20261204T1302_

## Summary
Kieran and Mike Taylor of Every's Frontier team work out a live design for 'compound packs': versioned folders of atomic knowledge that skills load on demand, kept separate from the skills themselves. Their argument is that skills should hold stable workflows, while packs hold expert knowledge that changes, can be personalized, and can compound over time. Using Mike's eval expertise as the test case, they work through where packs live, how to signal confidence, how to keep contributing frictionless, and how to tell whether packs actually fire. They also touch on 'compound stacks', updatable boilerplates such as a standard eval setup.

## Insights extracted (6)

- `pi-D7pWsEhsaFk-01` — **Agent failures are either specification problems or generalization problems** → theme [Eval design & agentic evaluation practice](../../themes/eval-design-and-practice.md)
  - detail: Drawing on Hamel Husain's new book on evals, Mike splits agent failures into two kinds. Specification failures happen because the agent lacked context, such as not being told you hate em-dashes or avoid useEffect in React; that is an honest briefing mistake. Generalization failures happen when the agent had everything it needed and still failed, because it is fighting its training. Compound engineering mostly fixes specification by saving lessons centrally, while evals target generalization. That is why a good eval must never be an impossible task: the context is frozen and complete, so any failure is purely the model's.
  - anchor: "One is specification uh and then the other is generalization." · t=355 · [▶ 5:55](https://www.youtube.com/watch?v=D7pWsEhsaFk&t=355)

- `pi-D7pWsEhsaFk-02` — **Skills should hold workflows; packs should inject swappable knowledge** → theme [Agent harness engineering](../../themes/agent-harness-engineering.md)
  - detail: In Mike's consulting project to automate PowerPoint, the work ballooned to 30-plus skills, but only four steps ever ran: plan, research, implement, review. Those steps never changed. What went wrong was missing client knowledge, or knowledge the agent had but didn't apply. If Kieran needs a different brand style guide and edits Mike's skill, Mike's next update wipes out his changes. The fix is for the skill to say 'look in the packs folder,' so each user's own pack gets loaded. That means fewer skill updates, safe personalization, and a hook for self-improving knowledge. Packs are versioned and checked into Git.
  - anchor: "say I have a PowerPoint skill and the PowerPoint skill is" · t=918 · [▶ 15:18](https://www.youtube.com/watch?v=D7pWsEhsaFk&t=918)

- `pi-D7pWsEhsaFk-03` — **High eval accuracy can hide failure; audit the model's most confident predictions** → theme [Eval design & agentic evaluation practice](../../themes/eval-design-and-practice.md)
  - detail: Mike built a personal eval to decide which of the roughly 4,000 accounts he follows on Twitter to unfollow. After he had rated 459 and kept 97, the predictive model reported very high accuracy. Yet when he asked who it would cut, everyone it named was someone he'd keep. The fix was a 'confidence audit' that surfaces adversarial examples at the tails, where the model thinks a decision is a no-brainer. Overruling a confident prediction teaches the model far more about your preferences than labeling a 50/50 case. Mike flagged this as the first lesson to put in his pack.
  - anchor: "you need some adversarial examples where um it thinks" · t=1972 · [▶ 32:52](https://www.youtube.com/watch?v=D7pWsEhsaFk&t=1972)

- `pi-D7pWsEhsaFk-04` — **Packs should carry hunches, labeled by confidence, not only proven truths** → theme [Agent harness engineering](../../themes/agent-harness-engineering.md)
  - detail: Kieran first proposed pushing hard on whether a lesson is true. Mike pushed back with Rory Sutherland of Ogilvy, who asks behavioral scientists for unproven hypotheses because those spark good ideas. They landed on a split. Each pack entry is an atomic 'hot take' whose front matter records status or signal strength (weak, medium, strong), plus author and last updated. The consuming orchestrator decides how strictly to follow it, since one team may want rigorous proof and another may happily take Mike's ideas as a second opinion. In practice, trust maps mostly to the author's reputation, much as people trust compound engineering because they trust Kieran.
  - anchor: "care a lot less about it being true or not actually" · t=2178 · [▶ 36:18](https://www.youtube.com/watch?v=D7pWsEhsaFk&t=2178)

- `pi-D7pWsEhsaFk-05` — **Knowledge capture must be frictionless and never blocking** → theme [Agent harness engineering](../../themes/agent-harness-engineering.md)
  - detail: Mike wants to 'sell his sawdust': share byproducts of his daily work by telling his agent 'save this idea as a pack' at the end of a session, through an MCP rather than Git. He has hundreds of half-dead repos and works session by session. He said the agent should never ask questions before saving. Validation gates feel sensible but drastically reduce how often people contribute. His example was Every's benchmarking product, Checks, which rejected his Gemini run for not using its runner, so he force-merged. An optional, non-performative question after saving is acceptable. He also wants circles of trust, so insights from private model testing don't leak company-wide.
  - anchor: "they said you should sell your sawdust" · t=2680 · [▶ 44:40](https://www.youtube.com/watch?v=D7pWsEhsaFk&t=2680)

- `pi-D7pWsEhsaFk-06` — **The biggest risk for packs is lessons that silently never fire** → theme [Agent harness engineering](../../themes/agent-harness-engineering.md)
  - detail: Mike has the O'Reilly MCP installed and likes the idea of book lessons surfacing while he codes, but he can't tell whether it has ever loaded in a conversation. So both of them want a usage dashboard showing which sessions each pack appeared in and how often. It should serve the author, to see impact, and the user, to see provenance. Mike also wants every borrowed idea attributed, such as 'this came from Kieran's pack,' so he can decide whether to ignore it.
  - anchor: "that's the biggest failure mode of something like Pax" · t=3199 · [▶ 53:19](https://www.youtube.com/watch?v=D7pWsEhsaFk&t=3199)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
