# Aakash Gupta — Microsoft Shipped a Copilot Excel Agent That Was Worse Than Humans

_source: youtube · channel: Aakash Gupta · published: 2026-12-10_
_video: https://www.youtube.com/watch?v=OrBOXb4EoX8_
_guests: Sumit Chauhan (Microsoft)_
_captured: 2026-12-12 (Path A) · digest run 20261211T1302_

## Summary
Host Akash interviews Sumit Chauhan of Microsoft Office about how Microsoft built and shipped the Copilot Excel agent. Her throughline is that layered evals, grounded in real customer workflows, let a team ship an imperfect agent early and then 'hill climb.' Business metrics like retention and thumbs-down rate, not benchmark parity with humans, decide when a product is ready. She also covers why PowerPoint lagged Excel, why Microsoft lets OpenAI and Anthropic build Office plugins, and her bet that most people won't write prompts.

## Insights extracted (6)

- `pi-OrBOXb4EoX8-01` — **Layer evals from atomic actions up, because failure compounds** → theme [Eval design & agentic evaluation practice](../../themes/eval-design-and-practice.md)
  - detail: Microsoft split Excel agent evals into three tiers. L1 checks atomic actions, such as whether a pivot table or formula is built correctly. L2 checks combinations of those actions, and L3 checks full tasks like a reconciliation, which the agent must break into parts. The reason is that in finance one wrong decimal invalidates the whole workbook, and errors multiply across steps. So each small step needs very high reliability before the complex task can be trusted.
  - anchor: "failure compounds, right? Like if you look at a reconciliation task" · t=204 · [▶ 3:24](https://www.youtube.com/watch?v=OrBOXb4EoX8&t=204)
- `pi-OrBOXb4EoX8-02` — **Ship when users refuse to give it up, not at human parity** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: At launch, the Copilot agent scored about 54% on Microsoft's Spreadsheet Bench, while humans scored around 71%. Chauhan's test for shipping was usefulness, not matching humans. She gave the agent to the person who handles GPU allocation for all of Microsoft and asked how he'd feel if it were taken away. He said it couldn't be taken away, and that told her the agent was ready. She also notes that benchmarks are only an indication and don't fully represent real-world use.
  - anchor: "If I took away Excel agent from you, how would you feel" · t=276 · [▶ 4:36](https://www.youtube.com/watch?v=OrBOXb4EoX8&t=276)
- `pi-OrBOXb4EoX8-03` — **PMs own evals by translating real customer workflows into tests** → theme [Eval design & agentic evaluation practice](../../themes/eval-design-and-practice.md)
  - detail: Chauhan argues product managers belong at the front of eval work. Scenarios imagined behind a closed office door will miss what customers actually do. Her team visits customers such as BlackRock, Goldman, and small businesses, observes their workflows, and brings those back as automated, repeatable validations that engineering can hill climb on. She calls validation one of the hardest problems in AI. Generating code is easy, but proving each release improves rather than regresses is not.
  - anchor: "I can sit in my closed door office and imagine all" · t=349 · [▶ 5:49](https://www.youtube.com/watch?v=OrBOXb4EoX8&t=349)
- `pi-OrBOXb4EoX8-04` — **Retention and thumbs-down rate are the real success metrics** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: Every week, Chauhan's teams report three things: usage growth, retention, and thumbs-down rate (TDR) on individual tasks. Excel agent's retention is above 60%, the highest of any product she has shipped at Microsoft, and strong early retention is rare. Its thumbs-down rate started around 30% and has fallen to single digits. Together these output metrics complement the L1–L3 accuracy evals.
  - anchor: "I have never shipped a product with the retention rate" · t=650 · [▶ 10:50](https://www.youtube.com/watch?v=OrBOXb4EoX8&t=650)
- `pi-OrBOXb4EoX8-05` — **Taste-based products like PowerPoint need tight customer loops** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: When Microsoft first published engagement numbers, Excel's lift was in the 60% range but PowerPoint's was only about 11%. Excel's outputs can be verified mathematically, while a 'good deck' is a matter of taste. The fix came from customers' consistent request that decks match their brand: tone, colors, fonts, and how the company tells its story. Microsoft worked in a tight month-long loop with a few customers, generalized the result into brand kit support, and combined image-generation and reasoning models. PowerPoint engagement is now in the same range as Excel's.
  - anchor: "Excel is a very mathematical product. You can verify input" · t=738 · [▶ 12:18](https://www.youtube.com/watch?v=OrBOXb4EoX8&t=738)
- `pi-OrBOXb4EoX8-06` — **Most people won't prompt, so AI should surface the work itself** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: Chauhan says Microsoft built the product ahead of the models in 2023, so it could launch the moment the models were good enough. Applying the same look-ahead now, she argues that power-user autopilots won't reach most people, because the vast majority are 'lazy' and won't write complex prompts. Her answer is a feature called Today for Outlook and Teams. It reasons across emails, messages, and tasks, shows a feed of the most important work, and does that work after you approve it. She calls it 'point and click for work.' Separately, Microsoft lets OpenAI and Anthropic build Office plugins, yet Copilot 'dwarfs' their usage.
  - anchor: "the vast majority of humans are lazy. You know, they" · t=993 · [▶ 16:33](https://www.youtube.com/watch?v=OrBOXb4EoX8&t=993)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
