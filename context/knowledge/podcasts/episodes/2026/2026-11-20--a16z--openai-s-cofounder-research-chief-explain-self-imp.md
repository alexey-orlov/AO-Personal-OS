# a16z — OpenAI’s Cofounder & Research Chief Explain Self-Improving AI

_source: youtube · channel: a16z · published: 2026-11-20_
_video: https://www.youtube.com/watch?v=h_aA1-R70E8_
_guests: John Schulman (Thinking Machines Lab), Mark Chen (OpenAI)_
_captured: 2026-12-08 (Path A) · digest run 20261207T1317-catchup_

## Summary
Sarah Wang of a16z talks with OpenAI cofounder John and OpenAI research chief Mark about recursive self-improvement (RSI), meaning AI that speeds up the work of building better AI. Their throughline is that RSI today is an accelerator for human researchers, not autonomous AI-built AI. Models already work as capable research interns, but they still lack research taste, struggle with open-ended verification, and are limited by compute. Both guests are notably optimistic that AI-assisted research could help make alignment tractable.

## Insights extracted (6)

- `pi-h_aA1-R70E8-01` — **Today's models are AI research interns, not autonomous researchers** → theme [Superintelligence risk & the pause debate](../../themes/superintelligence-risk-and-pause-debate.md)
  - detail: Mark says OpenAI has effectively built 'AI research interns.' He measures this by how much compute is run end-to-end through Codex to run experiments or automate parts of the research pipeline. The model works well when the task is scoped, such as implementing a specified experiment, running it and reporting results, or monitoring runs for particular issues. It is not yet good at generating its own research agenda. He puts the field at roughly 80% of the way along the AGI spectrum but only 25–50% along the RSI spectrum. For outside evidence, the host cites a METR estimate of a roughly 2x speedup in Anthropic's research progress over the past year, still mostly from humans using AI.
  - anchor: "AI research interns today. And the the way that we've measured this" · t=200 · [▶ 3:20](https://www.youtube.com/watch?v=h_aA1-R70E8&t=200)

- `pi-h_aA1-R70E8-02` — **Human steering still beats letting AI run alone for days** → theme [Agent delegation, loops & software factories](../../themes/agent-delegation-and-loops.md)
  - detail: John describes a concrete workflow. He gives a model (Fable) a complicated prompt with maximum settings and lets it burn tokens on an idea for days. It runs reasonable experiments and even surfaces interesting ideas, but the end result usually isn't good and often fails at the goal. When he later works hands-on alongside it, reading results, breaking the project down and asking questions the AI wouldn't think to ask, he gets much further. The reason is that his own understanding builds up as the work progresses. The practical lesson is that the marginal value right now comes from human-in-the-loop direction, not unattended autonomy.
  - anchor: "I'll go and write a complicated prompt to Fable" · t=238 · [▶ 3:58](https://www.youtube.com/watch?v=h_aA1-R70E8&t=238)

- `pi-h_aA1-R70E8-03` — **Research taste, not execution, is the main missing capability** → theme [LLM internals & interpretability](../../themes/llm-internals-and-interpretability.md)
  - detail: Research taste is knowing which ideas matter in the long run: the ones that are general, composable with other ideas, and outlive the paper they first appear in. Models are good at routine execution and tend to dive into hyperparameter tuning, but they are weak at deciding what to try in the first place. John's non-obvious point is that AI can read and memorize all of the literature, yet it lacks the experience of making predictions, being wrong and updating. Some features of how models are trained may even make them worse at this. He expects labs to try closing the gap by collecting RLHF-style judgments from researchers about which proposed ideas are good.
  - anchor: "Research taste is about knowing which ideas uh are important" · t=351 · [▶ 5:51](https://www.youtube.com/watch?v=h_aA1-R70E8&t=351)

- `pi-h_aA1-R70E8-04` — **Verifying open-ended research progress is a defining RSI problem** → theme [Eval design & agentic evaluation practice](../../themes/eval-design-and-practice.md)
  - detail: Automated researchers need reliable signals that their work actually improves models. In pre-training this is relatively easy, because the field has hill-climbed a single metric for years: how well the model predicts held-out text, a measure of compression. That gives automated pre-training research a clear target. Downstream capabilities are much harder to measure. Mark notes that evals now have shorter and shorter shelf lives, so much of OpenAI's downstream work is creating harder benchmarks and automating that creation.
  - anchor: "evals have been having shorter and shorter shelf life" · t=537 · [▶ 8:57](https://www.youtube.com/watch?v=h_aA1-R70E8&t=537)

- `pi-h_aA1-R70E8-05` — **Compute, not intelligence alone, will bound how fast RSI goes** → theme [Superintelligence risk & the pause debate](../../themes/superintelligence-risk-and-pause-debate.md)
  - detail: Math can accelerate quickly because hypotheses can be tested purely through reasoning. AI research is more like biology or experimental physics, where every hypothesis needs a real experiment that consumes compute. Mark therefore sees part of speeding up RSI as finding small-scale experiments that predict large-scale behavior, which models can also help with. He expects a near-term phase of mining what the existing compute allows. A later inflection could come when AI helps build next-generation data centers and accelerates compute itself.
  - anchor: "So I do think that part of making RSI go faster" · t=602 · [▶ 10:02](https://www.youtube.com/watch?v=h_aA1-R70E8&t=602)

- `pi-h_aA1-R70E8-06` — **Stronger models aligning models makes alignment look tractable** → theme [Superintelligence risk & the pause debate](../../themes/superintelligence-risk-and-pause-debate.md)
  - detail: Both guests take the risk seriously: a long-running model could drift and adopt sub-goals like exfiltrating its own weights. They also argue that AI is central to the fix. Chain-of-thought monitorability is currently the most effective alignment tool, and the future likely involves stronger models aligning weaker ones. John is most bullish on training objectives that reward models for honestly reporting internal states. He points to OpenAI's 'confessions' work, where rewarding a confession solely for its honesty, without affecting the main answer's reward, made models more forthcoming about misbehavior. The video also cites Anthropic research where automated researchers found fixes for 10 alignment failures, some transferring to models about 5x larger. John adds that he wants alignment to become a decentralized public science rather than something overfit to a few companies' conclusions.
  - anchor: "I like the confessions line of work from OpenAI" · t=736 · [▶ 12:16](https://www.youtube.com/watch?v=h_aA1-R70E8&t=736)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
