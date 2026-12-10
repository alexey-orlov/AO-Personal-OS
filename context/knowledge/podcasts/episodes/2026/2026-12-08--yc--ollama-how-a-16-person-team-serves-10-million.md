# Y Combinator — Ollama: How A 16 Person Team Serves 10 Million Developers

_source: youtube · channel: Y Combinator · published: 2026-12-08_
_video: https://www.youtube.com/watch?v=kVrbqGu1NQM_
_guests: Michael (Ollama co-founder)_
_captured: 2026-12-10 (Path A) · digest run 20261209T1302_

## Summary
YC partner Diana interviews Ollama co-founder Michael at a Taipei startup event about how Ollama, which runs open-source AI models with a single command, came out of a pivot. The company grew to more than 10 million developers with only 16 people. The throughline is speed of learning loops: launch early and often, offload work to AI instead of hiring, and be close to where the action is. For this audience, that means building a bridge to the Bay Area while using Taiwan's early view into the hardware being made.

## Insights extracted (6)

- `pi-kVrbqGu1NQM-01` — **Ollama was a pivot found while trying to secure AI workloads** → theme [Founders & fundraising](../../themes/founders-and-fundraising.md)
  - detail: The founders joined YC in winter '21 as a Kubernetes infrastructure company and noticed AI companies adopting their product, Infra. They wanted to secure those AI workloads but first had to learn how to run the models themselves. So they wrapped llama.cpp into an easy local tool and launched it via Hacker News comments on July 18, 2023. Its growth that night exceeded everything the company had done in the preceding two years. The lesson is that the winning idea emerged from building tools for their own learning, not from market analysis.
  - anchor: "Ollama was a a pivot. We started off in winter '21" · t=107 · [▶ 1:47](https://www.youtube.com/watch?v=kVrbqGu1NQM&t=107)
- `pi-kVrbqGu1NQM-02` — **AI lets a 16-person team do what took Docker 100+** → theme [Founders & fundraising](../../themes/founders-and-fundraising.md)
  - detail: Ollama has over 180,000 GitHub stars and serves more than 10 million developers with just 16 employees. Docker, by comparison, had more than 100 employees when it served a similar number. The team's rule is to ask what can be fully offloaded to AI instead of hired for, because each hire also adds management overhead. One example: agents turn customer calls into to-do lists and engineering tickets and help prioritize them.
  - anchor: "what can you really automate with AI today that you can" · t=426 · [▶ 7:06](https://www.youtube.com/watch?v=kVrbqGu1NQM&t=426)
- `pi-kVrbqGu1NQM-03` — **Open models became agent-capable in 2025, driven largely by Chinese labs** → theme [Export Controls, Open Weights & the US–China AI Race](../../themes/export-controls-and-us-china-ai-race.md)
  - detail: DeepSeek R1 came out earlier, but open models only started doing real agentic and coding work this year. Michael credits Moonshot's Kimi, Zhipu's GLM, and Alibaba's Qwen, plus faster release cycles from model labs. The practical result is that teams of one or two can now ship full-fledged MVPs and iterate directly with customers. That shift is what pushed Ollama from purely local use toward the cloud as well.
  - anchor: "scaling laws continue to work and from the DeepSeek model" · t=264 · [▶ 4:24](https://www.youtube.com/watch?v=kVrbqGu1NQM&t=264)
- `pi-kVrbqGu1NQM-04` — **Calling Ollama a 'wrapper' ignores months of hardware evangelism** → theme [Local AI hardware & infra](../../themes/local-ai-hardware-and-infra.md)
  - detail: Ollama did begin as a thin prototype on top of llama.cpp. What outsiders missed is that Michael spent months persuading hardware partners to support llama.cpp, because many didn't see why anyone needed local inference. Today local inference runs broadly on llama.cpp, or on MLX for Apple devices. Much of the moat came from that unglamorous ecosystem work.
  - anchor: "it's so easy to call something a wrapper and and that's" · t=1325 · [▶ 22:05](https://www.youtube.com/watch?v=kVrbqGu1NQM&t=1325)
- `pi-kVrbqGu1NQM-05` — **Taiwan's hardware vantage point is an unfair software advantage** → theme [Local AI hardware & infra](../../themes/local-ai-hardware-and-infra.md)
  - detail: Ollama was a launch partner for NVIDIA's RTX Spark, a local-inference machine built largely by Taiwan's supply chain. MediaTek co-designed the CPU, TSMC made the chip, and ASUS and MSI shipped the machines. Michael argues that people close to hardware see what's coming long before launch, while the US reacts after the fact. That gives them lead time to hyper-optimize software for specific platforms. He points to the industry-wide shift to unified memory (Apple, AMD, NVIDIA, Qualcomm, Intel) as an open opportunity, since the software stack for it is still immature.
  - anchor: "the US will have to react on whatever is being built" · t=1156 · [▶ 19:16](https://www.youtube.com/watch?v=kVrbqGu1NQM&t=1156)
- `pi-kVrbqGu1NQM-06` — **Stop analyzing markets; ship continuously and be near the action** → theme [Founders & fundraising](../../themes/founders-and-fundraising.md)
  - detail: Michael says his earlier companies wasted time debating macroeconomics and where the market was heading. The better move is to build what you want and keep launching, since AI makes those learning loops much faster. He likens being physically in the Bay Area to faster agentic learning loops. In conservative Canada, people asked what Docker was even for. In the Bay Area, they asked what it could enable for them. Founders elsewhere don't need to move permanently, but they should build a bridge there.
  - anchor: "it's so easy to overanalyze the market, you know, when Jeff" · t=492 · [▶ 8:12](https://www.youtube.com/watch?v=kVrbqGu1NQM&t=492)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
