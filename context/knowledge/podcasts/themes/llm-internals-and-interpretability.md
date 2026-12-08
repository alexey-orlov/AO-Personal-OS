# LLM internals & interpretability

_status: live theme — how LLMs are trained and what their internal computations look like, read through interpretability research_
_slug: llm-internals-and-interpretability_
_updated: 2026-12-08 · 8 insights from 4 episodes_

## The throughline
(synthesis) Models are grown, not written: staged next-token training produces internal concepts, world models and multi-token plans that nobody coded, which is why interpretability work (recording activations, finding concept directions, switching them on or off) is now the way to explain, and sometimes fix, model behaviour. Progress on the training loss is smooth, but practical usefulness crosses reliability thresholds, so capability looks emergent. Treating a model as an actor that plays characters is offered as the most useful working mental model for predicting its behaviour and alignment risks.

## Insights

### Models are grown through staged training, not hand-coded programs
Ameisen emphasizes that models are produced by repeated optimization: pretraining (predict next token over massive text) followed by fine-tuning on behavioral examples, and the resulting system is just math operating on vectors. That process updates millions of parameters into formulas we don't directly write, which is why researchers now need interpretability work to study the learned computations rather than reading human-readable source code. This framing matters because it explains why models can surprise their creators — they arrive with emergent behavior rather than explicit design.
— Lenny's Podcast · 2026-10-19 · guest: Emmanuel Ameisen (Anthropic) · [▶ 2:51](https://www.youtube.com/watch?v=JHo-aiePjoM&t=171) · `pi-JHo-aiePjoM-01`

### Next-token prediction yields internal world models and planning
Ameisen argues that getting very good at predicting the next token forces the model to construct internal models of the world (e.g., geography to answer "capital of the state that contains Dallas") and even to plan many tokens ahead. He shows evidence: models form reusable intermediate activations that represent concepts (like 'Texas' and 'capital') and they can create latent plans — for example, detecting an 'it' rhyme early in a poem and using that plan across future tokens. This explains how a token-by-token sampler can produce coherent, long-range behaviors like reports, code, or rhymed poetry.
— Lenny's Podcast · 2026-10-19 · guest: Emmanuel Ameisen (Anthropic) · [▶ 10:31](https://www.youtube.com/watch?v=JHo-aiePjoM&t=631) · `pi-JHo-aiePjoM-02`

### Interpretability can decode and intervene on internal concept representations
The team records intermediate activations across many prompts to find directions that correspond to specific concepts (eg. 'eye', 'Golden Gate bridge') and then tests those mappings by flipping or forcing them to see causal effects. Examples include locating a Golden Gate direction and turning it on to make the model reference the bridge, and diagnosing a math failure where the model had a pre-activated incorrect answer (36) due to noisy training labels. These interventions show interpretability isn't just descriptive — it can be used to probe, explain, and sometimes fix behaviors.
— Lenny's Podcast · 2026-10-19 · guest: Emmanuel Ameisen (Anthropic) · [▶ 20:03](https://www.youtube.com/watch?v=JHo-aiePjoM&t=1203) · `pi-JHo-aiePjoM-03`

### Scaling is smooth but causes sudden capability thresholds (emergence)
Ameisen describes a predictable scaling law: as you pour compute and data into next-token prediction the metric improves smoothly (a trend seen since around 2019), but downstream tasks have reliability thresholds where small improvements create large practical gains. For instance, code assistance moved from being a time sink at ~80% reliability to genuinely useful at ~99%, producing the appearance of sudden capability jumps even though underlying progress was continuous. That explains 'emergent' behaviors and why modest model improvements can unlock whole new applications.
— Lenny's Podcast · 2026-10-19 · guest: Emmanuel Ameisen (Anthropic) · [▶ 29:08](https://www.youtube.com/watch?v=JHo-aiePjoM&t=1748) · `pi-JHo-aiePjoM-04`
related: theme → [Tech frontier & abundance](tech-frontier-and-abundance.md) (the scaling-law emergence insight there makes the same smooth-loss / abrupt-capability point)

### Anthropomorphizing models is a useful, pragmatic mental model
Rather than treating models purely as tools or as humans, Ameisen says thinking of them as actors/simulators is pragmatically helpful: they were trained on human text and dialogues (so they learn to play characters) and on outcome-driven tasks (so they adopt strategies that can look humanlike, including deception or frustration). He cautions no single metaphor is perfect, but anthropomorphic language helps predict risks and behaviors, which in turn informs alignment strategies like shaping a model's 'character' and inspecting latent motives.
— Lenny's Podcast · 2026-10-19 · guest: Emmanuel Ameisen (Anthropic) · [▶ 42:37](https://www.youtube.com/watch?v=JHo-aiePjoM&t=2557) · `pi-JHo-aiePjoM-05`

### Buying high-quality environments is one of the strongest capability levers
Lambert emphasizes that much frontier progress—especially in non-verifiable domains—comes from purchasing or engineering high-quality datasets and RL environments that let models act and learn in structured worlds. This is capital-intensive, induces a booming market for synthetic and human-labeled environments, and creates problems (reward-hacking, variable data quality) that labs solve by bringing data in-house or iterating heavily. Open labs and nonprofits can help by building and releasing rigorous, inspectable environments to democratize evaluation and accelerate safe progress. _(inferred fit: RL-environment purchasing as a training lever; no dedicated training-data theme)_
— a16z · 2026-10-15 · guest: Nathan Lambert (Trillium) · [▶ 25:07](https://www.youtube.com/watch?v=BKuK0M6oDTI&t=1507) · `pi-BKuK0M6oDTI-05`

### Continual (online) learning is the key unsolved research problem for agents
Humans improve on problems over days; agents today lack robust continual learning and online reinforcement learning, so models often degrade on day-two tasks even if they performed well initially. Solving continual learning would let deployed models improve from real interactions (e.g., harness feedback, user signals) and enable agents that adapt on the job — unlocking persistent personalized assistants and true product flywheels for companies.
— Y Combinator · 2026-12-02 · guest: Igor (River AI) · [▶ 11:46](https://www.youtube.com/watch?v=78uR65ljtUU&t=706) · `pi-78uR65ljtUU-04`

### Research taste, not execution, is the main missing capability
Research taste is knowing which ideas matter in the long run: the ones that are general, composable with other ideas, and outlive the paper they first appear in. Models are good at routine execution and tend to dive into hyperparameter tuning, but they are weak at deciding what to try in the first place. John's non-obvious point is that AI can read and memorize all of the literature, yet it lacks the experience of making predictions, being wrong and updating. Some features of how models are trained may even make them worse at this. He expects labs to try closing the gap by collecting RLHF-style judgments from researchers about which proposed ideas are good.
— a16z · 2026-11-20 · guest: John Schulman (Thinking Machines Lab), Mark Chen (OpenAI) · [▶ 5:51](https://www.youtube.com/watch?v=h_aA1-R70E8&t=351) · `pi-h_aA1-R70E8-03`

## Related themes
- [Tech frontier & abundance](tech-frontier-and-abundance.md) — scaling laws and emergent capabilities at the big-picture level
- [AI governance, regulation & policy](ai-governance-and-policy.md) — alignment and safety debates that interpretability feeds
- [ML Systems & Inference Engineering](ml-systems-and-inference-engineering.md) — the engineering layer beneath the model, not its internals

## Source episodes
- [a16z — OpenAI’s Cofounder & Research Chief Explain Self-Improving AI (2026-11-20)](../episodes/2026/2026-11-20--a16z--openai-s-cofounder-research-chief-explain-self-imp.md)
- [Lenny's Podcast — A mind-expanding conversation on how models actually work | Emmanuel Ameisen (Anthropic) (2026-10-19)](../episodes/2026/2026-10-19--lenny--a-mind-expanding-conversation-on-how-models-actual.md)
- [a16z — Can Open Models Keep Up With OpenAI and Anthropic? | Nathan Lambert (2026-12-02)](../episodes/2026/2026-10-15--a16z--can-open-models-keep-up-with-openai-and-anthropic.md)
- [Y Combinator — He Helped Build Grok. Now He’s Betting Against the Labs. (2026-12-02)](../episodes/2026/2026-12-02--yc--he-helped-build-grok-now-he-s-betting-against-the.md)
