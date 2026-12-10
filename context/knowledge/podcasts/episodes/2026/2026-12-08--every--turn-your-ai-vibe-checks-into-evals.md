# Every — Turn Your AI Vibe Checks Into Evals

_source: youtube · channel: Every · published: 2026-12-08_
_video: https://www.youtube.com/watch?v=WyVzilBvNuw_
_guests: —_
_captured: 2026-12-10 (Path A) · digest run 20261209T1302_

## Summary
A talk (speaker addressed as Mike, of Every) on turning the informal 'vibe checks' people do on AI outputs into cheap, repeatable evals. His argument: capture every spoken correction as a check, replay past uses of a skill against new skill versions or models, and let AI optimize the skill, while you watch for overfitting. The human's job then shifts to the 'outer loop', which means gathering real-world examples, diagnosing gaps, and calibrating the checks, because reality is the ultimate eval.

## Insights extracted (6)

- `pi-WyVzilBvNuw-01` — **Rerun the same real task on every model to get meaningful vibe checks** → theme [Eval design & agentic evaluation practice](../../themes/eval-design-and-practice.md)
  - detail: Rather than testing a model once and forgetting, he keeps a fixed list of tasks drawn from his actual work. One example is building a teaching deck from the Compound Engineering repo. Because he did the task himself, he remembers what was hard and what mattered, so judging outputs is fast. Over time this exposes trends: Grok surprised him by drawing its own custom SVG, and a task GPT 5.6 failed was solved by 6.1. Once a benchmark like this saturates, you need a more ambitious task.
  - anchor: "I have a list of tasks uh, that I run every single time" · t=186 · [▶ 3:06](https://www.youtube.com/watch?v=WyVzilBvNuw&t=186)
- `pi-WyVzilBvNuw-02` — **Vibes are an expensive scoring function; formalize them only when needed** → theme [Eval design & agentic evaluation practice](../../themes/eval-design-and-practice.md)
  - detail: Hand-tuned skills like Kieran's Compound Engineering work because an expert spends heavy time and tokens judging outputs, and most companies don't have a Kieran. He says you usually don't need formal evals while you're still building. They become worth it in three situations: when testing gets too time-consuming, when a skill change could cause regressions across a team, or when you must prove to management that a model or skill is worth its cost (for example, before switching to a cheaper open-source model). Of the three eval types (human, LLM-as-judge, code checks), most effort goes into moving human judgment onto LLM judges.
  - anchor: "not every company has a Kieran, right?" · t=427 · [▶ 7:07](https://www.youtube.com/watch?v=WyVzilBvNuw&t=427)
- `pi-WyVzilBvNuw-03` — **Every spoken correction should become a reusable check** → theme [Eval design & agentic evaluation practice](../../themes/eval-design-and-practice.md)
  - detail: It's far easier to say aloud what you like or dislike than to write a grading rubric. So he captures voice feedback, or interviews domain experts, and has AI turn the unstructured transcript into per-case checks. In his ASCII-art demo, the feedback "fill the body in with shading" becomes a check that the cat is lighter on its upper left and darker on its lower right. Past uses of the skill (owl, rocket, lighthouse, cat) form a dataset that each new skill version or model is replayed against. Version 7 passed 74% of checks, and only higher-scoring versions should ship. This matters because a skill file that reads well often isn't actually followed by the model.
  - anchor: "it's much easier to say what you like or say what you don't like" · t=722 · [▶ 12:02](https://www.youtube.com/watch?v=WyVzilBvNuw&t=722)
- `pi-WyVzilBvNuw-04` — **Optimizing against checks inevitably overfits, and fixing that is the human's job** → theme [Eval design & agentic evaluation practice](../../themes/eval-design-and-practice.md)
  - detail: After he complained that a cat was unrecognizable, the AI wrote a check requiring pointed ears, face, whiskers or tail. The optimizer then wrote 'cat sits facing front' into the skill. That broke the next request, a cat curled up asleep, whose face shouldn't show. The test isn't real life, just as a student who crams for an exam may not do well in the world. So the human's work moves to the outer loop. That means preserving traces (Claude and Codex keep a local JSON of the last 30 days), diagnosing gaps, researching fixes such as the McKinsey pyramid structure for write-ups, and revising both the examples and the checks themselves.
  - anchor: "optimizing often leads to overfitting" · t=1011 · [▶ 16:51](https://www.youtube.com/watch?v=WyVzilBvNuw&t=1011)
- `pi-WyVzilBvNuw-05` — **Break hard evals into stages to find the real bottleneck** → theme [Eval design & agentic evaluation practice](../../themes/eval-design-and-practice.md)
  - detail: When trying to clone CEO Dan Shipper's feedback, he first did an 'oracle run'. He gave AI all of Dan's Slack history and an effectively unlimited budget to check whether the answers were learnable at all. They were: Dan never contradicted himself. Next he ruled out retrieval as the problem. The true bottleneck turned out to be selection: across 400 attempts AI could predict Dan with 90-95% accuracy, but it couldn't tell which answer Dan would choose that day. The remaining 5%, such as knowing when to break rules or reframe a problem, becomes the most valuable human contribution.
  - anchor: "I'll do like kind of like an oracle run I call it" · t=1536 · [▶ 25:36](https://www.youtube.com/watch?v=WyVzilBvNuw&t=1536)
- `pi-WyVzilBvNuw-06` — **In-person alpha matters more as AI absorbs online work** → theme [Leadership, careers & teams](../../themes/leadership-careers-and-teams.md)
  - detail: He no longer writes prompts himself, because AI out-performs him at it. He sees fiddling with knobs like temperature as mostly unnecessary now; most failures come from missing or poorly retrieved context. He moved to the US partly on the thesis that anything online, AI can already do. In contrast, information people share in person, such as which models are working or how to improve prompts, is alpha that hasn't been published yet. That real-world input is what feeds the outer loop.
  - anchor: "being in person is more important, like being in conferences" · t=1410 · [▶ 23:30](https://www.youtube.com/watch?v=WyVzilBvNuw&t=1410)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
