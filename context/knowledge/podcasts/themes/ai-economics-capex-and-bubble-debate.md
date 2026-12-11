# AI economics: capex, financing & the bubble debate

_status: live theme — the money side of the AI buildout: hyperscaler capex, compute financing and neoclouds, Jevons-paradox token demand, lab revenue, and whether AI is a bubble or a GDP-scale shift_
_slug: ai-economics-capex-and-bubble-debate_
_updated: 2026-12-11 · 31 insights from 21 episodes · split 2026-12-11 from Tech frontier & abundance_

## The throughline
_Synthesis, not evidence._ The feed splits on whether the AI buildout is a bubble. The bull case: this is a supply-constrained cycle, not a demand bubble, since compute demand doubles faster than capacity can be built, token prices fall while usage explodes (Jevons paradox), deployments often pay back inside a year, and GPUs and HBM have become financeable, revenue-generating assets with NVIDIA acting as chip supplier and financier at once. The bear case: Western buildout rests on a fragile $1.6–1.7T financing stack, overlevered neoclouds face failures, hyperscaler capex already dwarfs past infrastructure booms while depressing free cash flow, and lab revenue forecasts assume productivity gains nobody can name. A middle line (Every's VC vs. hedge fund debate) calls it an unevenly distributed bubble, and economists add that whatever AI automates shrinks as a share of GDP and runaway growth needs increasing returns to ideas the data doesn't yet show; Ramp's spend data hints the Jevons effect may already be breaking.

## Insights

### The current cycle is supply-constrained, not a classic demand-driven bubble
Rather than excess supply, the ecosystem lacks compute, memory, data center capacity, and power — the speakers expect data-center capacity shortages to persist into late 2028–2029 and believe this scarcity reduces immediate bubble risk. That constraint affects who can scale model training/inference and bolsters incumbents with access to capacity, while also making infrastructure and chip supply critical investment areas. A major algorithmic breakthrough that drastically reduces token consumption could reverse this dynamic, but absent that, limited supply shapes which firms can capitalize on AI demand.
— a16z · 2026-05-30 · guest: — · [▶ 24:09](https://www.youtube.com/watch?v=AiM9mZCmVPY&t=1449) · `pi-AiM9mZCmVPY-05`
related: theme → [Founders & fundraising](founders-and-fundraising.md) (incumbents with capacity)

### As token prices plunged, usage exploded — Jevons paradox on steroids
Since late 2024 token prices fell roughly 75% (from about $2 per million tokens to $0.50), yet consumption rose to ~25 trillion tokens/month, showing that cheaper cognition drives far more demand rather than savings. The hosts link this to historical Jevons paradox patterns (compute, bandwidth, sequencing): when intelligence is cheap, people apply it everywhere, accelerating democratization and new classes of applications (robotics, personalized services). This matters because marginal cost declines will expand markets in unpredictable ways, undermining models that assume cost will limit uptake.
— Peter H. Diamandis · 2026-05-31 · guest: Dave Blondon · [▶ 38:08](https://www.youtube.com/watch?v=dtuPovnf4XQ&t=2288) · `pi-dtuPovnf4XQ-04`
related: theme → [Growth, GTM & pricing](growth-gtm-and-pricing.md) (token path as product attribute)

### Current token pricing and capacity distortions are transitory like mobile-data
Evans compares today's supply/demand crunch and surprise bills for heavy model usage to the early mobile-data era, when networks lacked capacity, pricing models changed, and huge capex followed to rebalance supply. He cites the mobile outcome: traffic grew massively while telco margins stayed low (mobile networks now have roughly $1T revenue and spend ~$200B/year on capex), and warns AI will see a surge of capex (estimates from the low hundreds of billions up to trillions) before a new equilibrium. The implication: high token prices and chaotic usage patterns will normalize as capacity, efficiency, edge, and open-source models evolve.
— a16z · 2026-06-11 · guest: Benedict Evans · [▶ 10:40](https://www.youtube.com/watch?v=ktl8mNiWqMM&t=640) · `pi-ktl8mNiWqMM-03`
related: [As token prices plunged, usage exploded — Jevons paradox on steroids](#as-token-prices-plunged-usage-exploded--jevons-paradox-on-steroids) (Evans's mobile-data analogy is the supply-side mechanism behind the demand-side Jevons story) · [The current cycle is supply-constrained, not a classic demand-driven bubble](#the-current-cycle-is-supply-constrained-not-a-classic-demand-driven-bubble) · theme → [Growth, GTM & pricing](growth-gtm-and-pricing.md) (token-path GTM, `pi-AiM9mZCmVPY-04`)

### AI compute demand doubles faster than infrastructure can be built
Epic AI data cited on the show: since Colossus One came online, the record single-data-center compute has doubled roughly every seven months and global AI compute capacity is expanding about 3.3x per year. The bottleneck now is not chips or money but electrical infrastructure—speakers noted 2.5–3 year lead times for transformers—meaning scaling compute faces long, physical supply-chain lead times that will shape where and how large AI training and inference facilities can be built.
— Peter H. Diamandis · 2026-06-18 · guest: Alex, Dave, Salim · [▶ 1:14:26](https://www.youtube.com/watch?v=BX9ofqxmeYw&t=4466) · `pi-BX9ofqxmeYw-05`
related: [The current cycle is supply-constrained, not a classic demand-driven bubble](#the-current-cycle-is-supply-constrained-not-a-classic-demand-driven-bubble) (supply-constraint thesis + new specifics: doubling cadence every 7 months + electrical infra as the named physical bottleneck) · [SpaceX is pivoting into hyperscaler infrastructure by renting vast GPU capacity](tech-frontier-and-abundance.md#spacex-is-pivoting-into-hyperscaler-infrastructure-by-renting-vast-gpu-capacity) (SpaceX's orbital compute is one response to the same physical lead-time constraint)

### Nvidia is packaging GPUs so investors treat compute like securities
Nvidia struck memoranda with Apollo, BlackRock, Blackstone, Brookfield and KKR to enable >$500B of third‑party capital to fund customers' AI infrastructure, effectively creating investable compute-backed financing vehicles. The idea: institutional money finances GPU clusters that keep earning compute revenue while hardware depreciates in 3–5 year cycles, turning racks into financial assets and accelerating data‑center buildout. That unlocks scale but creates systemic risks (stranded‑asset scenarios if new architectures displace GPUs) and will require hedging markets and governance akin to other asset classes.
— Peter H. Diamandis · 2026-08-13 · guest: Emad Mostaque · [▶ 52:00](https://www.youtube.com/watch?v=uoGnH0REG7A&t=3120) · `pi-uoGnH0REG7A-03`
related: [AI compute demand doubles faster than infrastructure can be built](#ai-compute-demand-doubles-faster-than-infrastructure-can-be-built) (same compute-as-scarce-financial-asset thread — that insight is the supply-constraint data, this is the financialization mechanism now built on top of it) · [SpaceX is pivoting into hyperscaler infrastructure by renting vast GPU capacity](tech-frontier-and-abundance.md#spacex-is-pivoting-into-hyperscaler-infrastructure-by-renting-vast-gpu-capacity) (same GPUs-as-investable-infrastructure logic, here institutional financing rather than a single hyperscaler deal)

### Western compute buildout risks a fragile $1.6–$1.7T AI financing bubble
Graylin warns the US market has enormous off‑balance‑sheet and securitized exposure to AI compute — citing roughly $1.6–$1.7 trillion of off‑book leverage tied to hyperscaler/compute expansion and massive market valuations concentrated in a few players. He argues that if expected revenue streams and premium cloud demand falter (because open‑source and edge alternatives diffuse), the overbuild could trigger a sharp financial correction with broad economic effects.
— Peter H. Diamandis · 2026-08-18 · guest: Alvin Graylin (Stanford HAI) · [▶ 132:30](https://www.youtube.com/watch?v=Slle5_AxBzs&t=7950) · `pi-Slle5_AxBzs-05`
related: [Nvidia is packaging GPUs so investors treat compute like securities](#nvidia-is-packaging-gpus-so-investors-treat-compute-like-securities) (same off-balance-sheet financialization dynamic — Nvidia's >$500B deal is the mechanism, Graylin's $1.6–1.7T figure is the aggregate systemic-risk estimate)

### AI shifts innovation constraints from engineering to capital
They claim modern large-model projects are less engineering-limited and more capital-limited: with enough money you can rent huge GPU fleets and tokens to produce capabilities formerly requiring big engineering orgs or data centers. Evidence in the discussion includes startups raising enormous sums (OpenAI, Anthropic) and the idea that '20 people with a billion dollars' can achieve things previously impossible for small teams, altering venture economics and competitive dynamics with incumbents. The result: access to capital and compute becomes a primary determinant of who can build powerful systems, not just engineering skill.
— a16z · 2026-08-25 · guest: — · [▶ 42:06](https://www.youtube.com/watch?v=GHPB1MwlKU0&t=2526) · `pi-GHPB1MwlKU0-03`
related: theme → [Founders & fundraising](founders-and-fundraising.md) (AI lets a single experienced founder 'clone' their judgment and ship far more — the founder-side version of the same capital-over-headcount shift)

### Compute is supply-constrained while demand looks effectively infinite
Several market indicators show unusually tight supply of inference capacity — not just cutting-edge chips but mid-tier GPUs — while usage and willingness to pay are surging. The speaker points to rising per-hour prices for B200-class GPUs as atypical (these resources usually deflate in price), arguing that this divergence signals constrained supply meeting extremely high demand and is a core reason to be optimistic about AI's economic trajectory.
— a16z · 2026-08-26 · guest: — · [▶ 3:50](https://www.youtube.com/watch?v=zEZ0rQ8Ef-Y&t=230) · `pi-zEZ0rQ8Ef-Y-01`
— also: a16z · 2026-09-10 · guest: DG, Ron, DJ, Jen · [▶ 46:46](https://www.youtube.com/watch?v=bsdJd2VeLvg&t=2806) · `pi-bsdJd2VeLvg-05` (a VC power-law panel makes the same demand-is-infinite/supply-is-the-constraint case, naming power, permitting/transmission, data-center architecture and chip capacity as the binding non-software investment themes)
related: [The current cycle is supply-constrained, not a classic demand-driven bubble](#the-current-cycle-is-supply-constrained-not-a-classic-demand-driven-bubble) (same supply-constraint thesis, here the B200-pricing angle)

### Hyperscalers are spending at trillion‑dollar scale on compute
Leading cloud providers have dramatically increased capital spending and are seeing demand across frontier labs, AI native companies and enterprise customers — a visible signal that demand is real and persistent. The panel cites capex rising from roughly $700B this year toward a collective ~$1T next year, and notes GPUs and memory are already selling at premiums and being resold, which demonstrates demand outpacing supply. That spending cadence validates a multiyear procurement boom that underpins long lead times for infrastructure.
— a16z · 2026-08-28 · guest: — · [▶ 4:50](https://www.youtube.com/watch?v=Zx1Ec8LWFeM&t=290) · `pi-Zx1Ec8LWFeM-01`
related: [The current cycle is supply-constrained, not a classic demand-driven bubble](#the-current-cycle-is-supply-constrained-not-a-classic-demand-driven-bubble) (same supply-constraint thesis, now with a concrete ~$700B→$1T capex trajectory) · [Compute is supply-constrained while demand looks effectively infinite](#compute-is-supply-constrained-while-demand-looks-effectively-infinite) (same B200-pricing-premium evidence, corroborated from a second a16z episode)

### AI improves by consuming more AI — token demand compounds indefinitely
Modern scaling (chain‑of‑thought, RL, agents) increases tokens per task by orders of magnitude, and many progress paths use more inference rather than less engineering, so compute consumption grows compositely. The panel frames this as an autocatalytic effect: better models enable more and heavier AI use (including AI building AI), which raises token consumption and sustains demand for more infrastructure. That explains why demand is not expected to plateau soon and why supply must be built for decades, not quarters.
— a16z · 2026-08-28 · guest: — · [▶ 15:38](https://www.youtube.com/watch?v=Zx1Ec8LWFeM&t=938) · `pi-Zx1Ec8LWFeM-04`
related: [As token prices plunged, usage exploded — Jevons paradox on steroids](#as-token-prices-plunged-usage-exploded--jevons-paradox-on-steroids) (same Jevons-compounding-demand thesis, here framed as AI-consumes-AI rather than price-elasticity)

### Someone has to fund the infrastructure rebuild
Given the scale of the bottlenecks, the video stresses that private and public capital must pay to rebuild and expand the necessary infrastructure; "somebody's got to fund it." That funding need covers new data centers, chip manufacturing, power upgrades, and supply-chain fixes, and it requires patient, large-scale investment rather than short-term VC bets. Framing it this way justifies funds (like the Machine Age Fund) that target long-cycle, capital-intensive projects enabling AI at scale.
— a16z · 2026-08-30 · guest: — · [▶ 0:49](https://www.youtube.com/watch?v=1bmsSH9dmgQ&t=49) · `pi-1bmsSH9dmgQ-05`
related: [Nvidia is packaging GPUs so investors treat compute like securities](#nvidia-is-packaging-gpus-so-investors-treat-compute-like-securities) (same infrastructure-needs-patient-capital thesis, that insight is the concrete financing mechanism) · [Western compute buildout risks a fragile $1.6–$1.7T AI financing bubble](#western-compute-buildout-risks-a-fragile-16-17t-ai-financing-bubble) (the risk side of the same funding-scale argument)

### Frontier labs can materially change their revenue by reallocating compute
A concrete example: if a lab with 10 gigs of power runs eight gigs on inference it can monetize roughly $480B/year under the transcript's conservative assumptions, but shifting allocation to training (8 gigs training, 2 inference) would drop that annualized revenue to about $120B. That means a lab's public revenues and cash flow are partly under its control — via checkpoint releases, pricing, and the split between training and inference — which makes valuation and investor expectations much more volatile and strategic.
— a16z · 2026-08-31 · guest: — · [▶ 5:54](https://www.youtube.com/watch?v=FGC4ofTcg2k&t=354) · `pi-FGC4ofTcg2k-02`

### Compute deployments often pay back inside a year and are highly financable
Speakers give examples like Nebius (9–10 month paybacks) and SpaceX clusters with even faster economics, and note private capital firms (Blackstone, KKR, Apollo) are actively financing GPU/TPU builds. Fast paybacks plus extended useful lives make large capex financable at low cost of capital, enabling companies to scale compute rapidly despite apparent upfront cost — a dynamic that accelerates buildouts even in a constrained supply environment.
— a16z · 2026-08-31 · guest: — · [▶ 11:57](https://www.youtube.com/watch?v=FGC4ofTcg2k&t=717) · `pi-FGC4ofTcg2k-03`
related: [Nvidia is packaging GPUs so investors treat compute like securities](#nvidia-is-packaging-gpus-so-investors-treat-compute-like-securities) (same patient-capital-finances-compute thesis, here with concrete sub-year payback periods rather than the securitization mechanism)

### Open-source models still consume the same compute — they aren't a free escape
The transcript stresses that creating open‑source tokens uses roughly the same compute as closed frontier tokens, so open models do not magically eliminate hardware demand; they shift who captures margins. It also notes licensing nuances (e.g., the 'Kimmy' license takes a 30% revenue share on open weights) and that some open variants are actually less token-efficient, so open source helps diffusion and competition but does not remove the underlying supply constraint.
— a16z · 2026-08-31 · guest: — · [▶ 32:16](https://www.youtube.com/watch?v=FGC4ofTcg2k&t=1936) · `pi-FGC4ofTcg2k-04`

### Nvidia (and Jensen Huang) are central because they combine chips, supply and financing
Nvidia is described as at the center of the stack: multiple chip families, control over system supply chains, land/power deals and standardized financing structures (RVGs) that make large data center builds bankable. That vertical+horizontal position — plus large portions of capacity allocations — gives Nvidia pricing power and ecosystem leverage, so plugging into Nvidia's stack is presented as the pragmatic move for other hardware or accelerator players.
— a16z · 2026-08-31 · guest: — · [▶ 8:48](https://www.youtube.com/watch?v=FGC4ofTcg2k&t=528) · `pi-FGC4ofTcg2k-05`
related: [Nvidia is packaging GPUs so investors treat compute like securities](#nvidia-is-packaging-gpus-so-investors-treat-compute-like-securities) (same Nvidia-as-financing-linchpin thesis, this insight broadens it to the full chips+supply+financing stack)

### GPUs and HBM have become strategic, revenue-generating assets
Speakers note three-year-old H100 GPUs rose in rental price (22% month over month to $3.28/hr) and describe GPUs as "fungible, durable, revenue generating assets," while high-bandwidth memory (HBM) scarcity is reshaping data-center design. Chinese labs and model authors are also innovating algorithmically to reduce HBM dependence (e.g., routing lookups to SSD/DDR or engram caches), which radically affects capex, fab priorities and where compute bottlenecks will be. For entrepreneurs and CIOs this means planning for constrained compute supply, new hardware investment strategies, and opportunities in memory-efficient model designs and alternative inference stacks.
— Peter H. Diamandis · 2026-09-11 · guest: Immad Wak, Dave Blondon, Salem Ismael, Alex, Emod · [▶ 2:22](https://www.youtube.com/watch?v=AxzcWOxzkiw&t=142) · `pi-AxzcWOxzkiw-04`
related: [Nvidia is packaging GPUs so investors treat compute like securities](#nvidia-is-packaging-gpus-so-investors-treat-compute-like-securities) (same compute-financing/Nvidia-centrality candidate seam — this insight adds rising GPU rental prices and HBM scarcity as a fifth data point)

### Hyperscalers are investing massively, compressing supply and depressing free cash flow
Alphabet, Amazon, Meta, Microsoft and Oracle are sharply accelerating capex: the group’s spend is cited at ~$780 billion in 2026 (up from $416B in 2025) with expectations above $1 trillion annually by 2027. Those platforms are reinvesting large portions of near‑term operating cash flow into chips, data centers, power and construction, which depresses free cash flow now but creates long‑lived assets and a J‑curve where consensus forecasts expect recovery and substantial growth from 2028 onward. The result is persistent supply shortages across the data‑center supply chain and attractive order books for vendors in semiconductors, power and construction.
— a16z · 2026-09-30 · guest: — · [▶ 06:41](https://www.youtube.com/watch?v=lr3hNhA0IfQ&t=401) · `pi-lr3hNhA0IfQ-01`

### AI demand is a 'model buster' expanding compute needs
New usage patterns — agents, parallel and long‑running tasks, and autonomous background workflows — push compute demand far beyond earlier forecasts, prompting successive upward revisions to hyperscaler capex. Anecdotes include companies pausing paid subscriptions because capacity was saturated and spot GPU pricing that values any additional GPU brought online, indicating that demand is outstripping supply and justifying aggressive buildouts. That dynamic explains why earlier 'ceilings' on spending became near‑term realities.
— a16z · 2026-09-30 · guest: — · [▶ 08:54](https://www.youtube.com/watch?v=lr3hNhA0IfQ&t=534) · `pi-lr3hNhA0IfQ-02`

### Anthropic's revenue surge underpins an unprecedented IPO raise
Anthropic reported $16.3 billion in revenue in H1 2026—more than 14× last year's number and making Q2 its first operating profit near $1 billion. Management is proposing a $100B raise at a $1.5–$2T valuation; the company also shows dramatic compute efficiency gains (revenue grew ~29× while compute costs grew ~6×). This scale and profitability explain why market players are treating Anthropic as a fundamentally different, cash-generating AI platform rather than a typical early-stage AI startup.
— Peter H. Diamandis · 2026-11-01 · guest: Alex Wheezner Gross, Dave Blondon, Sel Ismael, Immad Mustach (Stability AI) · [▶ 13:32](https://www.youtube.com/watch?v=WXELsIk4o0g&t=812) · `pi-WXELsIk4o0g-01`

### Overlevered ‘neoclouds’ face mass failures; integrated firms will win
The industry has built roughly $500B in direct data-center debt (and much more including SPVs); CoreWeave’s reported leverage and similar deals triggered a sell-off and warnings from figures like Elon Musk. Lenders are reportedly closing doors to pure-play neoclouds without diversified revenue while SpaceX raised $40B (supported by Starlink and launch revenues) and sells compute to large customers—giving it the cash flows and credit to outcompete marginal players. The likely outcome is substantial consolidation and ‘guppy-level death’ among smaller, highly leveraged infra providers.
— Peter H. Diamandis · 2026-11-01 · guest: Alex Wheezner Gross, Dave Blondon, Sel Ismael, Immad Mustach (Stability AI) · [▶ 17:07](https://www.youtube.com/watch?v=WXELsIk4o0g&t=1027) · `pi-WXELsIk4o0g-03`

### Amazon is spending ~$220B capex to meet AI-driven cloud demand
Jassy says AWS expects to spend about $220 billion in capex in 2026 to keep up with surging AI and cloud demand. He explains why the cash cycle matters: data centers must be funded roughly two years before they can host servers (30-year asset life), while servers and networking are purchased only months ahead; that timing creates near-term free-cash-flow headwinds even if revenue follows later. The scale is unprecedented—AWS AI revenue hit roughly $25B run rate in three years—so capacity lead times and regional constraints (power, cooling, permitting) are central to strategic planning.
— a16z · 2026-10-31 · guest: Andy Jassy (Amazon) · [▶ 13:32](https://www.youtube.com/watch?v=-YMMRQ1qscI&t=812) · `pi--YMMRQ1qscI-01`

### AI demand is barbelled — labs and productivity apps dominate now
Jassy characterizes current AI demand as a 'barbell': on one end are AI labs and large-model training jobs that consume massive amounts of compute, and on the other are enterprise workloads using AI for cost avoidance and productivity (customer service automation, fraud detection). The middle—current production inference workloads—will likely become the largest absolute segment as inference costs fall and enterprises adopt AI pervasively over the next five to seven years. This framing explains why Amazon must balance capacity for insatiable training customers and for broad enterprise inference.
— a16z · 2026-10-31 · guest: Andy Jassy (Amazon) · [▶ 21:38](https://www.youtube.com/watch?v=-YMMRQ1qscI&t=1298) · `pi--YMMRQ1qscI-03`

### AI spending has no natural ceiling, so Wall Street now steers history
Unlike the Apollo program, which had a bounded budget set by Congress, there's no upper limit on how much you can usefully spend on the next, bigger neural net. In practice, how large the next frontier model gets now depends on IPO outcomes. Whether Anthropic raises $50B or $100B determines its GPU purchases, which determine the next model's size: a 'Wall Street meets Dario' decision rather than a deliberate societal one. An added irony is that the resulting model will likely reveal a 10x cheaper way to have built it, but you only get that lesson by making the expensive investment first.
— Peter H. Diamandis · 2026-11-23 · guest: Steve Jurvetson (Future Ventures) · [▶ 29:53](https://www.youtube.com/watch?v=_7FICfOHTV8&t=1793) · `pi-_7FICfOHTV8-03`

### AI abundance is deflationary, but governments will tax and spend instead
Elon Musk argues that superintelligence plus robotics is the only way out of a $2T annual deficit, with interest now exceeding defense spending. Friedberg agrees in principle but is pessimistic about how it plays out. He counts roughly $20-30T of unaccounted future spending needs, including student debt and $7-10T of unfunded retirement liabilities, so he expects politicians to tax automation rather than let free-market deflation occur. He cites Bill Gates calling for automation taxes on the same day unemployment claims hit a roughly 60-year low. Salim and Emad argue the monetary system can't handle exponential deflation and needs an entirely new basis. Emad predicts debt jubilees within 5-10 years.
— Peter H. Diamandis · 2026-12-05 · guest: David Friedberg (Ohalo) · [▶ 21:33](https://www.youtube.com/watch?v=dI43PgZ-e2g&t=1293) · `pi-dI43PgZ-e2g-05`

### Near-frontier models now cost tens of millions, not billions, to train
Emad estimates from training FLOPs that Amazon's new 1.2-trillion-parameter open-weight model, Ergo, cost only about $40 million to train. He says the field missed this 'massive head fake.' Alex finds the model itself uncompetitive and sees it mainly as a way to sell Amazon's Trainium chips. Dave Blundin draws the larger implication: if a near-frontier model costs $40-50M, banks and biotechs could build specialist models on their own proprietary data. That sets up a foot race between Musk's view that specialists win and Anthropic's view that generalists keep improving fast enough to beat them. Emad frames Amazon as targeting the roughly 30% of GDP needing competent AI, leaving Anthropic chasing the roughly 4% that is R&D.
— Peter H. Diamandis · 2026-12-05 · guest: David Friedberg (Ohalo) · [▶ 1:39:34](https://www.youtube.com/watch?v=dI43PgZ-e2g&t=5974) · `pi-dI43PgZ-e2g-06`

### Ramp's data suggests Jevons paradox broke for AI recently
Historically, each price cut in intelligence increased usage by more than enough to offset it, as happened with railroads and telecom. Glyman says that over the last two months this stopped happening in Ramp's spend data. His explanation is that many tasks, accounting for example, need roughly 120-IQ capability, and going to 150 adds little. In his view this supports a future of many specialized firms rather than one lab capturing all value. Very cheap intelligence will make new kinds of businesses possible.
— Y Combinator · 2026-11-20 · guest: Eric Glyman (Ramp) · [▶ 42:11](https://www.youtube.com/watch?v=0Hvs6-XODgU&t=2531) · `pi-0Hvs6-XODgU-05`
related: [As token prices plunged, usage exploded — Jevons paradox on steroids](#as-token-prices-plunged-usage-exploded--jevons-paradox-on-steroids) (contradicts it: Ramp's spend data says the Jevons rebound stopped in the last two months)

### Extreme AI lab revenue forecasts require productivity gains nobody can name
Cowen asked Bay Area people pushing huge revenue projections for Anthropic and OpenAI which other sectors would grow fast enough to pay for that spending, and none of them had an answer. Imas adds that the rest of the economy can only keep paying more for AI if AI makes those businesses more productive, and there is little evidence of that yet. Meanwhile, frontier labs are now in fierce price competition. Ramp's spending data shows token usage rising exponentially while revenue stays flat, so heavy usage does not automatically become lab revenue. Cowen trusts normal-looking market data, such as interest rates and stock prices, over insider enthusiasm.
— a16z · 2026-11-18 · guest: Tyler Cowen (George Mason University), Alex Imas (University of Chicago) · [▶ 7:12](https://www.youtube.com/watch?v=g_67TmQ8lGY&t=432) · `pi-g_67TmQ8lGY-01`

### Runaway growth requires increasing returns to ideas, which current data rejects
Imas cites a growth-theory paper by Ben Jones, Chad Jones and coauthors showing that singularity-style growth needs knife-edge conditions. The key one is that each breakthrough must make the next breakthrough cheaper, so that returns to ideas increase rather than diminish. That idea-production parameter can be estimated: above one means double-digit growth, below one means ordinary single-digit growth. Estimates using current AI data, including the METR report, come out decidedly below one, because labs need ever more resources to get each increment of intelligence. A full recursive self-improvement loop is what would have to change that. Cowen adds that every real case of very high growth has a special cause: Guyana's 40% oil-driven year, or rebounds after recessions, wars and pandemics.
— a16z · 2026-11-18 · guest: Tyler Cowen (George Mason University), Alex Imas (University of Chicago) · [▶ 11:37](https://www.youtube.com/watch?v=g_67TmQ8lGY&t=697) · `pi-g_67TmQ8lGY-02`

### Whatever AI automates shrinks as a share of GDP
Once something is automated, its price falls, so it becomes a smaller part of measured GDP and contributes less to growth. Imas notes that 200 years of data on consumer preferences supports this pattern. Under broad automation, economic value shifts toward the bottlenecks, meaning the slowest-improving sectors end up dominating GDP. Cowen points to where those bottlenecks sit: perhaps 40% of the US economy is in slow, inertial sectors such as government, nonprofits, healthcare and education. His examples are an IRS that still uses fax machines and dreadful education-technology software.
— a16z · 2026-11-18 · guest: Tyler Cowen (George Mason University), Alex Imas (University of Chicago) · [▶ 16:07](https://www.youtube.com/watch?v=g_67TmQ8lGY&t=967) · `pi-g_67TmQ8lGY-03`

### AI is a bubble, but an unevenly distributed one
Will agreed with another large-fund CEO who said we are 'almost certainly in a bubble,' but stressed that the froth is concentrated rather than uniform. As a mathematician running marked-to-market public assets, he thinks in distributions of outcomes, not the binary 'this will happen' claims common in venture. His point is that you can be right about the technology and still lose money if you misjudge what is already priced in or get the timing wrong. The real work is separating what's real from what isn't.
— Every · 2026-12-09 · guest: Will (Walleye), Lauren (Sequoia) · [▶ 4:50](https://www.youtube.com/watch?v=qnMXWDf4_lQ&t=290) · `pi-qnMXWDf4_lQ-01`

### AI capex dwarfs past infrastructure booms, with returns still unclear
Will notes the US is projected to spend about 3.5% of GDP on the AI buildout over five years. By his account that is more than the internet, highways, electricity or canals, and more than most of them combined. So far, returns mostly flow to hardware makers and owners of compute. Compute is resold through layers of renters, inflating cost about five to six times by the end user. That is lucrative, but it is an open question whether it adds to society's total factor productivity, which is why public markets are 'schizophrenic.'
— Every · 2026-12-09 · guest: Will (Walleye), Lauren (Sequoia) · [▶ 21:43](https://www.youtube.com/watch?v=qnMXWDf4_lQ&t=1303) · `pi-qnMXWDf4_lQ-04`

## Related themes
- [Tech frontier & abundance](tech-frontier-and-abundance.md) — parent theme; split off 2026-12-11. Frontier capabilities, AGI timelines, space and energy, and the physical buildout stay there.
- [AI compute supply chain: chips, memory, networking & capacity](ai-compute-supply-chain.md) — the physical supply side of the same buildout
- [Moats & Defensibility in the AI Era](moats-and-defensibility.md) — where value accrues if models commoditize

## Source episodes
- [Every — Is AI Overvalued? A VC and a Hedge Fund CEO Weigh In (2026-12-09)](../episodes/2026/2026-12-09--every--is-ai-overvalued-a-vc-and-a-hedge-fund-ceo-weigh-i.md)
- [Peter H. Diamandis — The Post-Encryption Era, Bitcoin Falls to $50K, Bernie's Superintelligence Ban ft David Friedberg (2026-12-05)](../episodes/2026/2026-12-05--diamandis--the-post-encryption-era-bitcoin-falls-to-50k-berni.md)
- [Peter H. Diamandis — Steve Jurvetson: IPO-ing the Singularity, SpaceX Bet VCs Rejected, & Voyager’s 1 Light Day | EP #314 (2026-11-23)](../episodes/2026/2026-11-23--diamandis--steve-jurvetson-ipo-ing-the-singularity-spacex-bet.md)
- [Y Combinator — How To Build The Future: Eric Glyman, Co-CEO of Ramp (2026-11-20)](../episodes/2026/2026-11-20--yc--how-to-build-the-future-eric-glyman-co-ceo-of-ramp.md)
- [a16z — What History Tells Us About the AI Revolution | Tyler Cowen & Alex Imas (2026-11-18)](../episodes/2026/2026-11-18--a16z--what-history-tells-us-about-the-ai-revolution.md)
- [Peter H. Diamandis — Anthropic’s $2T IPO, Elon Predicts Neocloud Death, and China’s Kimi Catches Up | #306 (2026-11-01)](../episodes/2026/2026-11-01--diamandis--anthropic-s-2t-ipo-elon-predicts-neocloud-death-an.md)
- [a16z — Amazon CEO Andy Jassy on the $220 Billion AI Buildout (2026-10-31)](../episodes/2026/2026-10-31--a16z--amazon-ceo-andy-jassy-on-the-220-billion-ai-buildo.md)
- [a16z — AI, Infrastructure, and the Next Investment Cycle (2026-09-30)](../episodes/2026/2026-09-30--a16z--ai-infrastructure-and-the-next-investment-cycle.md)
- [Peter H. Diamandis — Three Lab Warnings in Five Days, Researcher Flags "Gambling with Our Lives," and Labs Race (2026-09-11)](../episodes/2026/2026-09-11--diamandis--three-lab-warnings-five-days-gambling-lives.md)
- [a16z — How AI Is Rewriting the Power Law of Venture Capital (2026-09-10)](../episodes/2026/2026-09-10--a16z--ai-is-rewriting-the-power-law-of-venture-capital.md)
- [a16z — Why AI Demand Is Outrunning Compute Supply (2026-08-31)](../episodes/2026/2026-08-31--a16z--why-ai-demand-is-outrunning-compute-supply.md)
- [a16z — $1,100,000,000. The Machine Age Fund (2026-08-30)](../episodes/2026/2026-08-30--a16z--machine-age-fund.md)
- [a16z — Why Top Founders Are Racing Into AI Infrastructure (2026-08-28)](../episodes/2026/2026-08-28--a16z--top-founders-racing-into-ai-infrastructure.md)
- [a16z — The State of AI: Models, Moats, and the Consumer Renaissance (2026-08-26)](../episodes/2026/2026-08-26--a16z--the-state-of-ai-models-moats-consumer-renaissance.md)
- [a16z — The Evolution of Computers (2026-08-25)](../episodes/2026/2026-08-25--a16z--the-evolution-of-computers.md)
- [Peter H. Diamandis — China's Endgame: ASI Timelines, US-China Relations, and the $1.7T AI Bubble With Alvin Graylin | 281 (2026-08-18)](../episodes/2026/2026-08-18--diamandis--chinas-endgame-asi-timelines-ai-bubble.md)
- [Peter H. Diamandis — Bernie Demands the Labs Stop, Wall Street Turns GPUs Into Bonds, Grok 4.7 Takes #1 ft. Emad Mostaque (2026-08-13)](../episodes/2026/2026-08-13--diamandis--bernie-demands-labs-stop-grok-47-emad-mostaque.md)
- [Peter H. Diamandis — SpaceX IPOs at $2.89T Market Cap, US Govt Suspends Fable & Mythos 5, Altman Delays OpenAI's IPO |265 (2026-06-18)](../episodes/2026/2026-06-18--diamandis--spacex-ipo-289t-us-govt-suspends-fable-mythos.md)
- [a16z — The Economics of AI Usage and What's Next For SaaS | Benedict Evans on a16z (2026-06-11)](../episodes/2026/2026-06-11--a16z--economics-ai-usage-saas-evans.md)
- [Peter H. Diamandis — Pope Leo vs. AI, GPT 5.5 Beats Claude, and Sam Altman Walks Back Job Apocalypse | EP #259 (2026-05-31)](../episodes/2026/2026-05-31--diamandis--pope-leo-vs-ai-gpt-5-5-ep-259.md)
- [a16z — The Rule for Picking AI Winners | The a16z Show (2026-05-30)](../episodes/2026/2026-05-30--a16z--the-rule-for-picking-ai-winners.md)
