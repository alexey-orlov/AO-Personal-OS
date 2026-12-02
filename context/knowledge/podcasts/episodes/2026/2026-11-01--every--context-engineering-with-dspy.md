# Every — Context Engineering With DSPy

_source: youtube · channel: Every · published: 2026-11-01_
_video: https://www.youtube.com/watch?v=k1mmJaqQky0_
_guests: Isaac (Compound), Drew (Compound)_
_captured: 2026-12-02 (Path A) · digest run 20261202T0537-silent_

## Summary
A deep demonstration of using the open-source DSPy library to build reliable, maintainable AI workflows by separating task signatures from model implementations and by automating optimization. The hosts show concrete patterns — typed signatures, structured inputs/outputs, an optimizer→evaluator loop, and RLM/DSP Flex decompositions — with real examples and numbers to prove the approach works in production-style settings.

## Insights extracted (4)

- `pi-k1mmJaqQky0-01` — **Signatures decouple task spec from model implementation** → theme [Agent engineering & production infra](../../themes/agent-engineering-patterns.md)
  - detail: DSPy forces you to define a typed signature (docstring + input/output fields) that expresses the task independent of any model. That lets you swap models (GPT-3.5 → GPT-4 → Gemini, etc.) and keep the same program: Mike describes two-year-old DSPy programs that still work after only changing the model string. The practical payoff is avoiding brittle prompt text that breaks when models change, turning prompts into long-lived infrastructure.
  - anchor: "the task definition stays the same. It's the implementation underneath that changes" · t=459 · [▶ 7:39](https://www.youtube.com/watch?v=k1mmJaqQky0&t=459)

- `pi-k1mmJaqQky0-02` — **Structured inputs/outputs remove parsing glue and boost reliability** → theme [Agent engineering & production infra](../../themes/agent-engineering-patterns.md)
  - detail: Because DSPy signatures use typed fields (and can accept Pydantic-style schemas), the model is constrained to return parsable, validated outputs rather than ad-hoc text. Examples include using a giant Pydantic schema for geospatial data or 5,000 persona surveys where the model returned valid structured responses in one shot, eliminating retry/parsing code. That reduces engineering overhead and dramatically increases confidence in production data pipelines.
  - anchor: "DSPI is built in a way to have structured inputs and outputs" · t=1290 · [▶ 21:30](https://www.youtube.com/watch?v=k1mmJaqQky0&t=1290)

- `pi-k1mmJaqQky0-03` — **Train an LLM judge first, then use it to optimize your task** → theme [Eval design & agentic evaluation practice](../../themes/eval-design-and-practice.md)
  - detail: The recommended optimizer→evaluator pattern: label a small dataset, use DSPy to train an LLM judge (the proxy metric), and then use that judge to guide automated optimization of the original task. In the demo the judge improved from ~80% to 100% after optimization, and the humanizer task (which initially only fooled the judge 10% of the time) rose to ~70% after optimizer passes; the process took about 15 minutes and roughly $1 in OpenAI credits. This converts subjective evaluation into an objective, automatable loop so you can iterate affordably and measure ROI.
  - anchor: "it's a it's called an optimizer evaluator pattern" · t=2041 · [▶ 34:01](https://www.youtube.com/watch?v=k1mmJaqQky0&t=2041)

- `pi-k1mmJaqQky0-04` — **RLMs and DSP Flex decompose long, tool-heavy tasks like code** → theme [Agent engineering & production infra](../../themes/agent-engineering-patterns.md)
  - detail: RLMs are an inference-time strategy that let the model act like code: spawn subagents, loop over inputs, call tools, and combine results — which is ideal for long-context or symbolic manipulation tasks. DSP Flex builds on that by letting optimizers explore many decompositions and inference strategies, then promoting repeated, high-value functions into deterministic tools, so workflows become both flexible and production-ready. That approach handles very long-horizon tasks and lets you iteratively harden the pieces that matter.
  - anchor: "RLMs are an inference time strategy that's very flexible" · t=3749 · [▶ 1:02:29](https://www.youtube.com/watch?v=k1mmJaqQky0&t=3749)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
