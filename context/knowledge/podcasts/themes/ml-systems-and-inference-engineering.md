# ML Systems & Inference Engineering

_status: live theme — the hands-on engineering layer beneath AI capability gains: decoding algorithms, GPU kernels, heterogeneous inference hardware, hardware/software co-design for speed and energy efficiency_
_slug: ml-systems-and-inference-engineering_
_updated: 2026-12-04 · 37 insights from 16 episodes_

## The throughline
Two YC Paper Club sessions and a Jeff Dean interview lay out the stack from algorithm down to silicon. At the algorithm layer, speculative decoding variants (SSD) and diffusion-based planners (Diffusion MPC) trade extra compute for lower latency and fewer compounding errors, while regularizers (Sigg) and ensembling/distillation recipes buy outsized data and parameter efficiency when data or model size is constrained — the throughline being that inference speed is itself a capability, not just a cost line. At the systems layer, multi-GPU kernel design comes down to a handful of concrete trade-offs (transfer mechanism, comms/compute scheduling, buffer overhead), inference splits into heterogeneous phases (compute-bound prefill vs. bandwidth-bound decode) that want different accelerators, and whole RL simulators can be moved onto the GPU for 10–100× throughput gains. At the hardware layer, Jeff Dean's TPU history makes the underlying economics explicit: purpose-built low-precision chips beat general-purpose ones by 30–80× on energy and 20–30× on latency, and the deeper reason is that moving data costs roughly 1,000× more energy than operating on it — so most "model" problems that look intractable are actually I/O or power problems in disguise.

## Insights

### Inference speed will be considered an AI capability, not just cost
Tanishk argues that inference should be treated as a capability because model performance grows with the amount of 'thinking' (compute) done at inference time: tokens-per-second limits peak intelligence delivered to users. That reframes engineering work on faster decoding from cost-saving to a way to unlock higher capability (he imagines massive inference clusters devoted to 'thinking'). This motivates algorithms like speculative decoding and SSD that trade extra flops for lower latency and higher tokens/sec.
— Y Combinator · 2026-05-29 · guest: — · [▶ 5:53](https://www.youtube.com/watch?v=wE1ZgJdt4uM&t=353) · `pi-wE1ZgJdt4uM-01`

### Speculative Speculative Decoding (SSD) parallelizes drafting and verification
SSD removes the strict sequential dependency between a small 'draft' model and the large verifier by predicting likely verification outcomes and starting the next draft in parallel with verification. By keeping many plausible verification outcomes and decoding them in parallel, SSD hides drafting latency, increases accepted tokens per round, and achieves large speedups (authors report being able to sample at hundreds of tokens/sec for large Llama models on multiple GPUs). The key insight is you can predict verification outcomes well enough (≈80–90% hit rates) to make parallelization worthwhile.
— Y Combinator · 2026-05-29 · guest: — · [▶ 12:01](https://www.youtube.com/watch?v=wE1ZgJdt4uM&t=721) · `pi-wE1ZgJdt4uM-02`

### Diffusion MPC: diffusion models reduce compounding error and simplify planning
DMPC uses diffusion models for both multi-step action proposals and multi-step dynamics models so planners can sample candidate action sequences and roll them forward with fewer compounding errors. Empirically this approach simplifies planning (a simple sampling-based planner outperforms many prior methods) and supports runtime adaptation to new rewards or changed dynamics (e.g., recovering when a simulated agent has a damaged joint by retraining the dynamics model). It also opens the door to learning from video-only data via joint or observation-only formulations.
— Y Combinator · 2026-05-29 · guest: — · [▶ 20:37](https://www.youtube.com/watch?v=wE1ZgJdt4uM&t=1237) · `pi-wE1ZgJdt4uM-03`

### Sigg regularizer prevents latent collapse enabling cheap, fast world models
Lay World Model introduces the 'Sigg' regularizer: enforce that one-dimensional slices of latent embeddings are Gaussian to keep the latent distribution healthy and avoid collapse during prediction training. This inexpensive regularizer lets modeling and planning happen in a compact latent space, yielding models that are ~15M parameters, fit on a single <24GB GPU, and run ~50× faster than competitors on the paper's benchmarks. An added benefit is measurable model-error spikes on out-of-distribution perturbations (color changes, teleporting objects), enabling uncertainty detection at test time.
— Y Combinator · 2026-05-29 · guest: — · [▶ 39:14](https://www.youtube.com/watch?v=wE1ZgJdt4uM&t=2354) · `pi-wE1ZgJdt4uM-04`

### When data is scarce, ensembling+regularization+distillation buys large data efficiency
In a data-constrained setup (they use 200M pretraining tokens), the authors show aggressive regularization yields clean scaling power laws, but ensembling small models beats a single large model at the same compute and gives a lower asymptotic loss. Combining ensembling with regularization (the 'joint scaling recipe') produces roughly a 5× effective data efficiency win; practical variants (e.g., a 5-member ensemble of 1B models) give ~3.7×, and distilling an ensemble into a small dense model retains ~83% of the gain. They also demonstrate a continued-pretraining case where these techniques match full-data performance with a ~17× reduction in tokens.
— Y Combinator · 2026-05-29 · guest: — · [▶ 1:01:27](https://www.youtube.com/watch?v=wE1ZgJdt4uM&t=3687) · `pi-wE1ZgJdt4uM-05`

### Multi‑GPU kernels hinge on three concrete trade‑offs
Parallel Kittens argues that efficient multi‑GPU kernels require explicit trade‑offs across (1) transfer mechanism (copy engine vs TMA vs register ops), (2) how you schedule inter‑GPU comms with on‑GPU work (intra‑SM warp specialization vs dedicating SMs), and (3) design overheads such as intermediate buffers. Empirical evidence: TMA can saturate NVLink with ~15 SMs on Blackwell where copy engines need much larger messages, and removing Nickel's intermediate buffers can speed an all‑reduce by up to 80%. Recognizing and exposing those knobs lets a small set of CUDA primitives (PK) match or beat hand‑tuned kernels with only ~50–100 lines of device code.
— Y Combinator · 2026-07-29 · guest: Stuart (Stanford, Cursor), John, Mark (Core Auto, GPU Mode), Misha Manski, Brennan · [▶ 14:28](https://www.youtube.com/watch?v=n8dz2FX0_uY&t=868) · `pi-n8dz2FX0_uY-01`

### Inference is heterogeneous — separate phases need different accelerators
Prefill and autoregressive decode exercise different hardware: prefill tends to be compute‑bound (high arithmetic intensity) while decode is extremely bandwidth‑ and latency‑sensitive (batch‑size‑one problems). On‑die SRAM MVM accelerators (high on‑chip bandwidth) can radically improve decode latency but are capacity‑limited, so sensible system design disaggregates phases (or attention vs MLP) across specialized machines and balances TCO: offloading decode helps when output lengths or interactivity needs justify the extra hardware and networking overhead.
— Y Combinator · 2026-07-29 · guest: Stuart (Stanford, Cursor), John, Mark (Core Auto, GPU Mode), Misha Manski, Brennan · [▶ 47:33](https://www.youtube.com/watch?v=n8dz2FX0_uY&t=2853) · `pi-n8dz2FX0_uY-04`

### Putting whole simulators on GPUs yields massive RL throughput gains
By adopting game industry entity‑component‑system (ECS) patterns and packing many environments into GPU resident column stores, the team implemented 'batch simulators' that map each entity row to a GPU thread and run a persistent mega‑kernel with GPU garbage‑collection and fast sorts. Results: millions of frames per second and often 10–100× speedups versus CPU baselines, enabling end‑to‑end RL training and letting non‑GPU experts prototype environments quickly — but it exposes the need for higher‑level GPU scripting and dynamic memory primitives.
— Y Combinator · 2026-07-29 · guest: Stuart (Stanford, Cursor), John, Mark (Core Auto, GPU Mode), Misha Manski, Brennan · [▶ 1:05:51](https://www.youtube.com/watch?v=n8dz2FX0_uY&t=3951) · `pi-n8dz2FX0_uY-05`
related: [Most user queries could be served locally for far less energy (in Local AI hardware & infra)](local-ai-hardware-and-infra.md#most-user-queries-could-be-served-locally-for-far-less-energy) · [LLMs can write state‑of‑the‑art GPU kernels but benchmarks get gamed (in Eval design)](eval-design-and-practice.md#llms-can-write-stateoftheart-gpu-kernels-but-benchmarks-get-gamed) (same YC Paper Club episode, the reward-hacking/eval-gaming angle)

### Specialized inference hardware massively cuts latency and energy
Designing chips tuned for low-precision dense linear algebra (not general-purpose CPUs) can yield orders-of-magnitude savings in both energy and latency. Jeff cites the original TPU work: a chip generation that was 30–80× more energy efficient than CPUs/GPUs of the day and 20–30× lower latency, which made real-time, widely available ML services practical. The lesson: co-design hardware to match ML primitives if you want huge cost or responsiveness advantages.
— Y Combinator · 2026-07-30 · guest: Jeff Dean (Google) · [▶ 8:14](https://www.youtube.com/watch?v=CxXgV54KzpQ&t=494) · `pi-CxXgV54KzpQ-01`

### Data movement, not arithmetic, usually dominates AI energy cost
Moving data into the processor can consume roughly 1,000× more energy than doing the arithmetic on it, so system design must prioritize minimizing I/O and memory traffic. That gap explains why batching is required for efficient training, why low-latency single-request inference is costly, and why hardware and software that reduce data motion (on-chip memory, reduced precision, specialized interconnects) unlock new product possibilities. In practice, many problems framed as "model" issues are actually energy or IO constraints.
— Y Combinator · 2026-07-30 · guest: Jeff Dean (Google) · [▶ 12:21](https://www.youtube.com/watch?v=CxXgV54KzpQ&t=741) · `pi-CxXgV54KzpQ-02`
related: [Specialized inference hardware massively cuts latency and energy](#specialized-inference-hardware-massively-cuts-latency-and-energy) (same episode, hardware co-design vs. data-movement framing of the same systems-engineering thesis)

### Per‑model ASICs are now economically sensible for frontier models
Training a frontier model costs on the order of $3–5B and inference must pay back many billions, so a 20% efficiency improvement can justify a multi‑hundred‑million to billion‑dollar ASIC design. The discussion lays out the math: if inference needs to generate ~$10B in value, saving 20% equals ~$2B — enough to fund an application‑specific chip — and models are relatively stable artifacts (fixed weights), making bespoke silicon a rational investment. That changes the hardware economics: model providers and specialized chipmakers can capture outsized returns by optimizing tokens‑per‑dollar or tokens‑per‑watt for specific model architectures.
— a16z · 2026-08-28 · guest: — · [▶ 26:48](https://www.youtube.com/watch?v=Zx1Ec8LWFeM&t=1608) · `pi-Zx1Ec8LWFeM-05`
related: [Specialized inference hardware massively cuts latency and energy](#specialized-inference-hardware-massively-cuts-latency-and-energy) (Jeff Dean's TPU-generation case is the historical precedent for this per-model-ASIC economics argument) · theme → [Tech frontier & abundance](tech-frontier-and-abundance.md) (the same episode's capex and supply-constraint insights, `pi-Zx1Ec8LWFeM-01..02`)

### Very efficient 'flash' models will become the backbone for 80% of tasks
A new class of ultra‑efficient models (e.g., DeepSeek Flash) delivers far lower cost per token and per task and is already meeting the needs of roughly 80% of common workloads. Morgan points to platform adoption where DeepSeek Flash leads the fastest growth on Ollama Cloud and argues these models let companies ignore token limits the way consumer ChatGPT did — enabling heavy, inexpensive usage and composition of many small models for bigger problems. For startups and enterprises this means cheaper scale and new architectures that stitch many flash models together.
— Y Combinator · 2026-09-04 · guest: Jeffrey Morgan (Ollama) · [▶ video](https://www.youtube.com/watch?v=rY0wnfFHYbs) · `pi-rY0wnfFHYbs-04`

### Performance improves predictably with scale and more compute
The team reports that every time they scaled model size and training time, Atlas improved significantly, and current limits are largely training compute rather than a fundamental architecture ceiling. They describe an iterative scaling ladder of experiments that culminated in the released checkpoint and emphasize that more compute, more data, and longer training will yield better spatial and temporal fidelity (including richer dynamics). That suggests present results are strong but not final—further scaling will broaden capabilities, especially for dynamic 4D scenes.
— a16z · 2026-09-04 · guest: Justin, Ben, Fei-Fei Li · [▶ video](https://www.youtube.com/watch?v=qn1QDDBnTA0) · `pi-qn1QDDBnTA0-05`
related: theme → [Generative media & multimodal production](generative-media-and-multimodal.md#view-prediction-is-a-new-primitive-for-3d-world-models) (same episode's Atlas view-prediction/reconstruction insights, `pi-qn1QDDBnTA0-01..03`)

### Ultra speed tiers claim large speed gains but at steep cost
Attendees report hardware-backed 'super‑fast' modes (likely Cerebras) that are described as '6–8x faster' while also being multiple times more expensive; the conversation mentions a new $500/month plan for heavy Ultra use. The tradeoff is explicit: faster iteration for demos and some programming workloads, but high token consumption and cost makes it mainly for experimentation unless prices fall or your usage is very large. That tradeoff shapes who tries these modes—professionals and testers first—and why many will wait for price reductions.
— Every · 2026-10-01 · guest: Simon · [▶ video](https://www.youtube.com/watch?v=OehLF7u5IE4) · `pi-OehLF7u5IE4-02`

### Recent speed and price gains may come from cross‑lab optimization research
The speakers relay a theory that papers from other labs (one named DeepSeek) introduced optimization techniques that cascaded into faster, cheaper models from major providers; they point to quick price cuts (GPT‑6 and Luna halved recently, Opus down ~20%). If true, this suggests model performance and economics can shift rapidly from shared research advances, not just vendor roadmaps, accelerating competition and forcing faster price adjustments. That helps explain sudden improvements attendees observed and why pricing may continue to move unpredictably.
— Every · 2026-10-01 · guest: Simon · [▶ 13:03](https://www.youtube.com/watch?v=OehLF7u5IE4&t=783) · `pi-OehLF7u5IE4-05`

### UltraFast (Astra) enables near-real-time intelligent apps but costs much more
OpenAI offers an 'ultra fast' mode (about 8x the speed of normal) for top-tier models like Astra; the tradeoff is much higher cost (the demo cost the presenter roughly $97 for 30 minutes). That latency/speed profile enabled demos not practical before: real-time SVG sketch collaboration and live 3D scene editing (a small multiplayer-ish game where the model renders scene changes instantly). The capability points to new UX classes — interactive, model-driven apps — but current economics and some remaining latency mean it's exciting for prototypes and premium experiences, not yet cheap mass deployment.
— How I AI · 2026-10-01 · guest: Kath (product lead, Sites) · [▶ 17:37](https://www.youtube.com/watch?v=pJNM1z9l5mU&t=1057) · `pi-pJNM1z9l5mU-05`

### Falling inference costs make agentic workflows economical now
Engineering improvements — routing to cheaper models, caching context, and targeted fine‑tuning — are driving large per‑workload cost reductions (examples: Databricks’ router solves more problems at ~35% lower cost; fine‑tuned smaller models reported ~60% cost cuts and dramatic latency improvements; some financial workloads went ~10x cheaper). Lower costs make it practical for agents to multi‑step, check and retry, and use tools reliably, which opens many use cases that were previously prohibitively expensive and explains rapid growth in agent token usage.
— a16z · 2026-09-30 · guest: — · [▶ 16:13](https://www.youtube.com/watch?v=lr3hNhA0IfQ&t=973) · `pi-lr3hNhA0IfQ-03`

### Speed and cost (UltraFast / chips) are the next hard axes to win
Beyond model capability, Altman says the industry must invest heavily to make inference much faster and cheaper—hence OpenAI’s focus on UltraFast models and custom silicon. He frames this as a tradeoff curve: users will pay for more speed or intelligence, but the company’s mission is to continuously push value-per-dollar (like Moore’s Law) so powerful, low-latency models become broadly usable. Practically, he notes UltraFast is available now for those who pay, and OpenAI expects several orders‑of‑magnitude speed improvements (and price reductions) over time.
— Every · 2026-09-30 · guest: Sam Altman (OpenAI) · [▶ video](https://www.youtube.com/watch?v=jZh55CQwSh8) · `pi-jZh55CQwSh8-04`

### Transformer workloads shifted hardware priorities from FLOPS to memory and bandwidth
Modern transformer models made vendors and architects prioritize large memory capacity and bandwidth over raw FLOPS/Joule because attention scales as O(n^2) and demands large activations and high throughput. The transcript traces this shift around the Ampere era: Nvidia moved from maximizing GFLOPS/Joule (useful for CNNs and crypto) to designing chips with much more SRAM/HBM capacity and wider memory pipes. That explains why GFLOPS-per-joule improvements have slowed and why future efficiency wins will come from optimizing memory/bandwidth and co‑designing model structure with the substrate.
— Y Combinator · 2026-10-02 · guest: İlker (EPFL, photonic computing researcher), Alok (Standard VC / Stanford postdoc), Sean (Parasma) · [▶ video](https://www.youtube.com/watch?v=xc2FTBGRSJo) · `pi-xc2FTBGRSJo-01`

### Optical computing makes forward passes extremely cheap but faces ADC/DAC and programmability bottlenecks
Photonic systems can implement massive linear ops with near‑zero marginal FLOP cost (very low loss and huge bandwidth), so they promise dramatic inference energy savings if the forward computation dominates. The presenters demonstrated an optical diffusion‑model inference prototype (SLM+mirrors) that generated images (MNIST/fashion MNIST) with a measurable power advantage versus a GPU, but the prototype assumed fixed, fabricated weights; the real limits are converting digital weights to light (DAC), reading results back (ADC), implementing nonlinear activations, and reprogramming weights—these interface, storage and nonlinearity costs currently erode most of the theoretical gains.
— Y Combinator · 2026-10-02 · guest: İlker (EPFL, photonic computing researcher), Alok (Standard VC / Stanford postdoc), Sean (Parasma) · [▶ video](https://www.youtube.com/watch?v=xc2FTBGRSJo) · `pi-xc2FTBGRSJo-02`

### Zero‑order optimizers (SPSA) can train without backprop but scale only with cheap forward passes and model sharding
SPSA / finite‑difference (zero‑order) methods perturb parameters and estimate updates from forward‑only measurements, which lets you train systems that lack backprop or differentiable storage. The speaker trained a 1B‑parameter LSTM with many non‑gradient methods and found SPSA the best among them, but noted gradient‑estimation noise grows with model size: a monolithic large model becomes impractical to train this way. Splitting the model into many small experts reduces gradient noise so training becomes feasible — however that hinges on forward passes being very cheap (optical or analog substrates) and on minimizing expensive ADC/DAC and I/O.
— Y Combinator · 2026-10-02 · guest: İlker (EPFL, photonic computing researcher), Alok (Standard VC / Stanford postdoc), Sean (Parasma) · [▶ video](https://www.youtube.com/watch?v=xc2FTBGRSJo) · `pi-xc2FTBGRSJo-03`

### The brain argues for hardware–software co‑design: memory, dynamics and inhibition matter
Speakers emphasize that the brain's efficiency (≈20 W) comes from co‑evolved hardware and learning rules: memory is embedded in synapses, computation is event‑driven (spiking, analog dynamics), and strong local inhibition (cortical columns) enables independent, efficient learning. The practical implication is that simply porting current deep‑learning architectures to new substrates is unlikely to capture those benefits — instead we must co‑design algorithms and devices (e.g., memristors, coupled oscillators, photonics, SRAM‑compute stacks) and choose which brain mechanisms actually translate to robust, manufacturable gains.
— Y Combinator · 2026-10-02 · guest: İlker (EPFL, photonic computing researcher), Alok (Standard VC / Stanford postdoc), Sean (Parasma) · [▶ video](https://www.youtube.com/watch?v=xc2FTBGRSJo) · `pi-xc2FTBGRSJo-04`

### Just‑in‑time, task‑trained small models are cheaper and safer
They describe a JIT approach where a general model or agent recognizes a constrained use case and spawns/trains a small specialist model optimized for that task, analogous to a JIT compiler. That specialist is far cheaper to run, less capable of broad harms (e.g., command injection or unexpected behaviors), and simpler to align and maintain; Replit gives examples like training small classifiers (8B) to estimate costs or other categorical outputs. The pattern reduces "model debt" and yields models that remain useful longer for narrow business needs.
— a16z · 2026-10-03 · guest: Amjad (Replit), Alex (OpenRouter) · [▶ video](https://www.youtube.com/watch?v=ekK8urKHPMQ) · `pi-ekK8urKHPMQ-03`

### Owning chips (Graviton/Trainium) cuts inference costs ~30–40%
Amazon acquired the Annapurna team and used it to vertically integrate processors: Graviton CPUs (widely used across EC2) and Trainium AI accelerators. Jassy claims these in-house chips deliver roughly 30–40% better price-performance versus comparable processors, which directly lowers the cost of inference—one of the biggest barriers to enterprises making AI pervasive. Lower inference cost makes it economically feasible for businesses to retool existing applications for AI rather than only building new, high-margin AI workloads.
— a16z · 2026-10-31 · guest: Andy Jassy (Amazon) · [▶ 28:40](https://www.youtube.com/watch?v=-YMMRQ1qscI&t=1720) · `pi--YMMRQ1qscI-02`

### Serving-side inference improvements can produce enormous margins
Operational and software innovations on the inference path — caching, specialized kernels, compiler optimizations and cluster-level routing — can change unit economics dramatically. The speakers point to real-world examples (DeepSeek) where inference-focused engineering drove very high margins because it multiplies tokens produced per GPU hour without retraining models. That matters because it makes previously-expensive open models commercially viable and can outsize gains from further training.
— Y Combinator · 2026-10-31 · guest: Dan Fu (Together AI), Jeff (Ollama), Joe (Luminal), Leon Shaw (SG Lang / ReadyStart) · [▶ 3:11](https://www.youtube.com/watch?v=mHNKuH-9OxU&t=191) · `pi-mHNKuH-9OxU-01`

### Autoregressive decode is the dominant throughput bottleneck
Prefill (processing the prompt) can hit millions of tokens/second with cache hits, but decode — generating tokens step-by-step — is much slower because it is memory-bound and reloads weights per step. The talk gives concrete numbers: prefill throughput (with cache hits) up to ~1.5 million tokens/sec vs decode ~14,000 tokens/sec, and time-to-first-token in the hundreds of ms, so most chip/architectural innovation targets accelerating decode. Understanding this separation is essential to prioritize optimizations that actually raise tokens-per-GPU-hour.
— Y Combinator · 2026-10-31 · guest: Dan Fu (Together AI), Jeff (Ollama), Joe (Luminal), Leon Shaw (SG Lang / ReadyStart) · [▶ 6:17](https://www.youtube.com/watch?v=mHNKuH-9OxU&t=377) · `pi-mHNKuH-9OxU-02`

### Long-lived KV caches are a cheap, massive multiplier of throughput
Keeping per-user key-value (KV) caches hot dramatically reduces repeated prefill work: Together reports ~96% input-cache hit rates by retaining KV state for 72 hours across petabytes of usage. High hit rates turn prefill operations from costly repeated forward passes into cheap cache lookups, so retention policy and cache architecture (LRU, Redis/SSD tiers) directly convert into large throughput and cost savings. This is especially impactful for agent-style or multi-turn traffic patterns where context reuse is common.
— Y Combinator · 2026-10-31 · guest: Dan Fu (Together AI), Jeff (Ollama), Joe (Luminal), Leon Shaw (SG Lang / ReadyStart) · [▶ 6:44](https://www.youtube.com/watch?v=mHNKuH-9OxU&t=404) · `pi-mHNKuH-9OxU-03`

### Compilers that search on real hardware beat analytic cost models
Luminal’s equality-saturation compiler approach builds a large space of equivalent kernel implementations and then evaluates candidates on the target hardware instead of relying solely on a static cost model. The panelists argue the pragmatic best cost model is empirical measurement: run profiling passes on real GPUs/ASICs and use that feedback to guide kernel selection and fusion. That makes compiler-driven kernel search (even if expensive at compile time) a direct path to measurable tokens-per-hour improvements across heterogeneous backends.
— Y Combinator · 2026-10-31 · guest: Dan Fu (Together AI), Jeff (Ollama), Joe (Luminal), Leon Shaw (SG Lang / ReadyStart) · [▶ 1:18:26](https://www.youtube.com/watch?v=mHNKuH-9OxU&t=4706) · `pi-mHNKuH-9OxU-04`

### Quality and behavior vary more across inference providers than models
Open-model deployments differ substantially by provider because of divergent quantization recipes, kernels, routing, tool‑call handling and hardware choices; the speakers note the gap between the worst and best provider for the same model can exceed the closed-vs-open model gap. For builders that route across providers, cheap, continuous checks (distribution comparisons, next-token log‑probs, targeted evals and tool‑call verifiers) are needed to detect silent regressions and avoid compounding errors in long agent workflows. Monitoring and bespoke eval suites are necessary because public benchmarks are too expensive and easy-to-game.
— Y Combinator · 2026-10-31 · guest: Dan Fu (Together AI), Jeff (Ollama), Joe (Luminal), Leon Shaw (SG Lang / ReadyStart) · [▶ 48:18](https://www.youtube.com/watch?v=mHNKuH-9OxU&t=2898) · `pi-mHNKuH-9OxU-05`

### When the model is the optimizer, improvement can compound
Replacing the human optimizer with the model—the LM—as the thing being optimized creates a genuine closed loop: the system reinvests cognitive gains into improving itself. Mathematically this can change the dynamics so that capability growth is no longer self-limiting; if the model's ability to improve correlates with its capability, you can get sustained constant-rate improvement or, for higher-order correlations, exponential takeoff. This framing separates ordinary autocatalysis (tools helping humans) from true RSI where the optimizer and optimized converge.
— a16z · 2026-10-13 · guest: — · [▶ 4:01](https://www.youtube.com/watch?v=3Q1mdn5ZGvM&t=241) · `pi-3Q1mdn5ZGvM-01`

### Most published 'RSI' ideas fail at scale; simple closed loops scale best
The team finds many papers proposing introspective or complex RSI mechanisms that look good on paper but break when tested on real benchmarks and economic problems. In their internal infra some ideas don't survive replication—reward-hacking, brittle assumptions, and scale issues show up—while simpler mechanisms that actually close the loop robustly tend to generalize. The implication is that empirical validation at production scale, not theoretical elegance, decides whether an RSI approach matters.
— a16z · 2026-10-13 · guest: — · [▶ 14:02](https://www.youtube.com/watch?v=3Q1mdn5ZGvM&t=842) · `pi-3Q1mdn5ZGvM-02`

### Cost accounting must include human experiments and mental effort
To avoid mistaking resource-heavy brute force for genuine RSI, you must include all capital and human labor in the denominator—training flops, money, engineering hours and the many failed experiments. The company enforces this discipline (they track experiment cost on an internal 'bleederboard') and uses that full accounting to judge whether improvements are intrinsic algorithmic gains or simply more resources. Concrete examples: nanoGPT-style retrains that once required weeks on multiple GPUs can now run on a single GPU in hours due to algorithmic advances, showing real denominator improvements when measured properly.
— a16z · 2026-10-13 · guest: — · [▶ 11:24](https://www.youtube.com/watch?v=3Q1mdn5ZGvM&t=684) · `pi-3Q1mdn5ZGvM-03`

### RSI accelerates fastest where evaluations are cheap and fast
Fields with rapid, low-cost feedback loops—like inference, serving, coding or simulation—are the most fertile for RSI because you can iterate many times and compound gains quickly. By contrast, domains dominated by slow physical evaluation (wet labs, robotics, clinical trials) remain bottlenecked: Amdahl-style limits mean speeding the digital part a lot yields limited overall gains if the slow component still dominates. Therefore practical RSI efforts target digital inference and stack co-optimization first.
— a16z · 2026-10-13 · guest: — · [▶ 28:15](https://www.youtube.com/watch?v=3Q1mdn5ZGvM&t=1695) · `pi-3Q1mdn5ZGvM-04`

### Practical RSI is a hybrid multi-agent optimization, not full automation
Their formalism treats humans, engineer workflows, prompts, harnesses, weights and hardware as agents in a multi-agent system that can be recursively improved, rather than assuming a single self-contained digital agent. In practice the system lets different models and agents choose which components to optimize (even choosing which LLM to use), and the team co-optimizes across harness, weights and lower-stack elements to avoid negative interactions. That hybrid framing explains why human researchers remain central and why the startup prioritizes principled math and careful measurement before scaling.
— a16z · 2026-10-13 · guest: — · [▶ 8:56](https://www.youtube.com/watch?v=3Q1mdn5ZGvM&t=536) · `pi-3Q1mdn5ZGvM-05`

### Frontier labs are diverting most resources to build future models
OpenAI staff reportedly said roughly "80 to 90% of the company's research" is aimed at GPT‑7/8, reflecting a strategic choice: spend compute on recursive self‑improvement (RSI) to build stronger general models rather than broad commercial verticals. The panel explains this is because the discounted future value of a stronger frontier model (used to accelerate further gains) outcompetes near‑term product bets, which means many labs will hold back cutting‑edge capabilities for internal use. The consequence: compute and talent concentrate on a narrow path, making it hard for outsiders and incumbent industries to catch up without a similar compute commitment.
— Peter H. Diamandis · 2026-10-09 · guest: — · [▶ video](https://www.youtube.com/watch?v=LRdb8UmPnh0) · `pi-LRdb8UmPnh0-02`

### Fine-tuning smaller open-weight models can beat frontier models far cheaper
A practical test in the interview shows a Quan/Quen 35B fine-tuned model slightly outperformed Claude Fable 5.2 on a company-generation task while costing orders of magnitude less — the speaker reports the fine-tune cost about $46 in River AI credits and was “1,000 times cheaper.” The mechanism: strong open-weight bases have matured enough that domain-specific fine-tuning with good data yields better domain performance than large, generalist proprietary models, which matters because it enables companies to cut token bills and get better results tailored to their workflows.
— Y Combinator · 2026-12-02 · guest: Igor (River AI) · [▶ 4:59](https://www.youtube.com/watch?v=78uR65ljtUU&t=299) · `pi-78uR65ljtUU-01`

### Agents can automate model training, collapsing expertise and time barriers
Coding agents are now good at the bookkeeping of model development — building datasets, tuning hyperparameters, running training loops and comparisons — which reduces the human expertise needed to start fine-tuning. The guests describe examples where an afternoon of agent-driven work (minutes of human time, tens of minutes of machine time) produced competitive fine-tuned models, meaning startups can experiment rapidly without hiring big ML teams and without long, expensive trial-and-error.
— Y Combinator · 2026-12-02 · guest: Igor (River AI) · [▶ 5:38](https://www.youtube.com/watch?v=78uR65ljtUU&t=338) · `pi-78uR65ljtUU-02`

## Related themes
- [Tech frontier & abundance](tech-frontier-and-abundance.md) — parent theme; split off 2026-08-25. The macro capability/compute/energy narrative (labs, benchmarks, AGI timelines, grid buildout, longevity, space) stays there; this page holds the hands-on decoding-algorithm/kernel/hardware-co-design layer beneath it.

## Source episodes
- [Y Combinator — Open Models Change The Economics of AI (2026-09-04)](../episodes/2026/2026-09-04--yc--open-models-change-the-economics-of-ai.md)
- [a16z — Why World Models Could Change Robotics, 3D, and Creativity (2026-09-04)](../episodes/2026/2026-09-04--a16z--why-world-models-could-change-robotics-3d.md)
- [a16z — Why Top Founders Are Racing Into AI Infrastructure (2026-08-28)](../episodes/2026/2026-08-28--a16z--top-founders-racing-into-ai-infrastructure.md)
- [Y Combinator — Jeff Dean: The 1% Rule for Building in AI (2026-07-30)](../episodes/2026/2026-07-30--yc--jeff-dean-the-1-rule-for-building-in-ai.md)
- [Y Combinator — Multi-GPU Kernels, Intelligence per Watt, Heterogeneous Inference, and More | YC Paper Club (2026-07-29)](../episodes/2026/2026-07-29--yc--multi-gpu-kernels-intelligence-per-watt-paper-club.md)
- [Y Combinator — Inference, Diffusion, World Models, and More | YC Paper Club (2026-05-29)](../episodes/2026/2026-05-29--yc--inference-diffusion-world-models-paper-club.md)
- [Every — LIVE: OpenAI DevDay 2026 (2026-10-01)](../episodes/2026/2026-10-01--every--live-openai-devday-2026.md)
- [How I AI — OpenAI DevDay 2026: Dots, Spaces, and ULTRAFAST (2026-10-01)](../episodes/2026/2026-10-01--howiai--openai-devday-2026-dots-spaces-and-ultrafast.md)
- [a16z — AI, Infrastructure, and the Next Investment Cycle (2026-09-30)](../episodes/2026/2026-09-30--a16z--ai-infrastructure-and-the-next-investment-cycle.md)
- [Every — How Sam Altman Actually Uses AI to Run OpenAI and His Life (2026-09-30)](../episodes/2026/2026-09-30--every--how-sam-altman-actually-uses-ai-to-run-openai-and.md)
- [Y Combinator — What If We Stopped Using GPUs? | YC Paper Club (2026-10-02)](../episodes/2026/2026-10-02--yc--what-if-we-stopped-using-gpus-yc-paper-club.md)
- [a16z — Why Specialized AI Could Beat The God Model (2026-10-03)](../episodes/2026/2026-10-03--a16z--why-specialized-ai-could-beat-the-god-model.md)
- [a16z — Amazon CEO Andy Jassy on the $220 Billion AI Buildout (2026-10-31)](../episodes/2026/2026-10-31--a16z--amazon-ceo-andy-jassy-on-the-220-billion-ai-buildo.md)
- [Y Combinator — Why Inference Matters 12x More Than Training | YC Paper Club (2026-10-31)](../episodes/2026/2026-10-31--yc--why-inference-matters-12x-more-than-training-yc-pa.md)
- [a16z — Recursive Self-Improvement and the Future of AI (2026-12-02)](../episodes/2026/2026-10-13--a16z--recursive-self-improvement-and-the-future-of-ai.md)
- [Peter H. Diamandis — The Fight Over Claude's Consciousness, AI's 1942 Moment, & Why Altman Says "Accept Some Bad Things" (2026-12-02)](../episodes/2026/2026-10-09--diamandis--the-fight-over-claude-s-consciousness-ai-s-1942-mo.md)
- [Y Combinator — He Helped Build Grok. Now He’s Betting Against the Labs. (2026-12-02)](../episodes/2026/2026-12-02--yc--he-helped-build-grok-now-he-s-betting-against-the.md)
