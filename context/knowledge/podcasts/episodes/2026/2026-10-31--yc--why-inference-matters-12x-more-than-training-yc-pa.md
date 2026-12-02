# Y Combinator — Why Inference Matters 12x More Than Training | YC Paper Club

_source: youtube · channel: Y Combinator · published: 2026-10-31_
_video: https://www.youtube.com/watch?v=mHNKuH-9OxU_
_guests: Dan Fu (Together AI), Jeff (Ollama), Joe (Luminal), Leon Shaw (SG Lang / ReadyStart)_
_captured: 2026-12-02 (Path A) · digest run 20261202T0607-silent_

## Summary
A set of practitioners explain why inference engineering — not just model training — determines cost, throughput, and product viability for large models. The panel walks through where tokens flow inside an inference stack (routing, tokenization, prefill, decode, token streaming), quantification of bottlenecks, and concrete levers (KV caching, kernels/compilers, parallelism, quantization, and routing across providers). They argue that small systems and software innovations can multiply effective token throughput and profit margins far more than additional training compute. Finally, they cover how to measure and guard quality when open models are deployed across many inference providers.

## Insights extracted (5)

- `pi-mHNKuH-9OxU-01` — **Serving-side inference improvements can produce enormous margins** → theme [ML Systems & Inference Engineering](../../themes/ml-systems-and-inference-engineering.md)
  - detail: Operational and software innovations on the inference path — caching, specialized kernels, compiler optimizations and cluster-level routing — can change unit economics dramatically. The speakers point to real-world examples (DeepSeek) where inference-focused engineering drove very high margins because it multiplies tokens produced per GPU hour without retraining models. That matters because it makes previously-expensive open models commercially viable and can outsize gains from further training.
  - anchor: "Deep Seek's margins are 80% and it's" · t=191 · [▶ 3:11](https://www.youtube.com/watch?v=mHNKuH-9OxU&t=191)

- `pi-mHNKuH-9OxU-02` — **Autoregressive decode is the dominant throughput bottleneck** → theme [ML Systems & Inference Engineering](../../themes/ml-systems-and-inference-engineering.md)
  - detail: Prefill (processing the prompt) can hit millions of tokens/second with cache hits, but decode — generating tokens step-by-step — is much slower because it is memory-bound and reloads weights per step. The talk gives concrete numbers: prefill throughput (with cache hits) up to ~1.5 million tokens/sec vs decode ~14,000 tokens/sec, and time-to-first-token in the hundreds of ms, so most chip/architectural innovation targets accelerating decode. Understanding this separation is essential to prioritize optimizations that actually raise tokens-per-GPU-hour.
  - anchor: "throughput for decode versus prefill 1.5 million to 14,000." · t=377 · [▶ 6:17](https://www.youtube.com/watch?v=mHNKuH-9OxU&t=377)

- `pi-mHNKuH-9OxU-03` — **Long-lived KV caches are a cheap, massive multiplier of throughput** → theme [ML Systems & Inference Engineering](../../themes/ml-systems-and-inference-engineering.md)
  - detail: Keeping per-user key-value (KV) caches hot dramatically reduces repeated prefill work: Together reports ~96% input-cache hit rates by retaining KV state for 72 hours across petabytes of usage. High hit rates turn prefill operations from costly repeated forward passes into cheap cache lookups, so retention policy and cache architecture (LRU, Redis/SSD tiers) directly convert into large throughput and cost savings. This is especially impactful for agent-style or multi-turn traffic patterns where context reuse is common.
  - anchor: "they retain it for 72 hours, which is" · t=404 · [▶ 6:44](https://www.youtube.com/watch?v=mHNKuH-9OxU&t=404)

- `pi-mHNKuH-9OxU-04` — **Compilers that search on real hardware beat analytic cost models** → theme [ML Systems & Inference Engineering](../../themes/ml-systems-and-inference-engineering.md)
  - detail: Luminal’s equality-saturation compiler approach builds a large space of equivalent kernel implementations and then evaluates candidates on the target hardware instead of relying solely on a static cost model. The panelists argue the pragmatic best cost model is empirical measurement: run profiling passes on real GPUs/ASICs and use that feedback to guide kernel selection and fusion. That makes compiler-driven kernel search (even if expensive at compile time) a direct path to measurable tokens-per-hour improvements across heterogeneous backends.
  - anchor: "the best cost model is no cost model and" · t=4706 · [▶ 1:18:26](https://www.youtube.com/watch?v=mHNKuH-9OxU&t=4706)

- `pi-mHNKuH-9OxU-05` — **Quality and behavior vary more across inference providers than models** → theme [ML Systems & Inference Engineering](../../themes/ml-systems-and-inference-engineering.md)
  - detail: Open-model deployments differ substantially by provider because of divergent quantization recipes, kernels, routing, tool‑call handling and hardware choices; the speakers note the gap between the worst and best provider for the same model can exceed the closed-vs-open model gap. For builders that route across providers, cheap, continuous checks (distribution comparisons, next-token log‑probs, targeted evals and tool‑call verifiers) are needed to detect silent regressions and avoid compounding errors in long agent workflows. Monitoring and bespoke eval suites are necessary because public benchmarks are too expensive and easy-to-game.
  - anchor: "the gap between the worst provider for a model" · t=2898 · [▶ 48:18](https://www.youtube.com/watch?v=mHNKuH-9OxU&t=2898)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
