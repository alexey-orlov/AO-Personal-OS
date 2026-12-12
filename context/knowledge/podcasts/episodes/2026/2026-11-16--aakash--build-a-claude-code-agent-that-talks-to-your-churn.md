# Aakash Gupta — Build a Claude Code Agent That Talks to Your Churned Customers

_source: youtube · channel: Aakash Gupta · published: 2026-11-16_
_video: https://www.youtube.com/watch?v=JpyhPePe150_
_guests: Greg Greiner (Woven)_
_captured: 2026-12-12 (Path A) · digest run 20261210T1317-catchup_

## Summary
Greg Greiner, founder of the AI customer-conversation startup Woven, shows how PMs can use Claude Code, a Gmail MCP, and a customer data file to build an agent in about 30 minutes. The agent emails customers at drop-off points such as trial abandonment or churn, replies within minutes, and runs follow-up conversations. His argument is that these conversations at scale both generate richer insight than surveys and recover conversions, as long as guardrails and evals with self-correcting loops are in place. The episode closes with how AI changes PM work: smaller teams, less process, and more time debating what to build.

## Insights extracted (6)

- `pi-JpyhPePe150-01` — **Pairing objections with conversion data separates messaging fixes from product problems** → theme [Product discovery & strategy](../../themes/product-discovery-and-strategy.md)
  - detail: In an Ancestry.com example, people who abandoned a DNA-kit purchase were grouped by the concern they raised. Each group was then compared on whether they converted after the AI addressed that concern. Shipping and delivery questions converted well once answered, so the fix is simply clearer messaging. Subscription confusion stayed low-converting even after the AI responded, which flags a deeper product problem worth solving holistically. Frequency alone wouldn't reveal this difference.
  - anchor: "whether something is is a an issue or a hesitation or a concern" · t=264 · [▶ 4:24](https://www.youtube.com/watch?v=JpyhPePe150&t=264)
- `pi-JpyhPePe150-02` — **Email beats in-app chat for abandoned users, if replies come fast** → theme [Growth, GTM & pricing](../../themes/growth-gtm-and-pricing.md)
  - detail: Abandoned users are no longer in your app, and research-style chat inside the app risks distracting from the core task and hurting conversion. Plain, personal emails with one or two simple questions get 20-40% response rates; a fitness company saw about 35% on trial abandonment. That is far higher than engagement with an on-site AI chat. Woven also found that adding delays to replies makes reply and conversion rates drop precipitously, because people leave their inbox. Fast AI replies are what keep the thread alive.
  - anchor: "One, this abandoned audience, right? They're not in your app anymore." · t=764 · [▶ 12:44](https://www.youtube.com/watch?v=JpyhPePe150&t=764)
- `pi-JpyhPePe150-03` — **Offering incentives to non-converting trial users selects for persuadable customers** → theme [Growth, GTM & pricing](../../themes/growth-gtm-and-pricing.md)
  - detail: For trial users who didn't convert, Greiner suggests offering something like 20% off in exchange for feedback, since there is little to lose at that point. This massively raises reply rates. It also filters for people already on the fence, because no one replies for a discount on a product they'd never buy. You get a captive audience whose concerns you can address while delivering a promotion you'd likely have sent anyway.
  - anchor: "offer some form of incentive just for sharing insights" · t=1048 · [▶ 17:28](https://www.youtube.com/watch?v=JpyhPePe150&t=1048)
- `pi-JpyhPePe150-04` — **A failed eval should trigger a full regeneration, not a halt** → theme [Eval design & agentic evaluation practice](../../themes/eval-design-and-practice.md)
  - detail: Live in Claude Code, Greiner added a groundedness eval that runs before auto-sent replies. If it fails, the system regenerates the reply and saves it as a draft for review. The key design choice is feeding the failure back as input to a complete new run of the generation logic, rather than patching to the eval's exact wording, which risks overfitting. Email makes this workable because nobody expects a reply within seconds, so multi-minute check-and-retry loops are invisible to the customer. In chat, those same loops would leave someone waiting.
  - anchor: "we now want to want to add um an eval step after classification" · t=1530 · [▶ 25:30](https://www.youtube.com/watch?v=JpyhPePe150&t=1530)
- `pi-JpyhPePe150-05` — **LLM judges must trace every AI action to an explicit permission** → theme [Eval design & agentic evaluation practice](../../themes/eval-design-and-practice.md)
  - detail: Both the responding AI and the LLM judge 'want to please.' That is how incidents like a chatbot promising a customer a free truck happen. Simply asking a judge 'did the AI do anything it shouldn't?' isn't enough. Instead, make it list every specific action in a response and link each one to the instruction that authorized it. Greiner also says to study traces where things went right, such as the AI converting someone in a topic where almost nobody converts, to learn reusable tactics.
  - anchor: "tease apart every specific action that the AI has taken" · t=3047 · [▶ 50:47](https://www.youtube.com/watch?v=JpyhPePe150&t=3047)
- `pi-JpyhPePe150-06` — **AI lets a 1-PM, 3-5-engineer pod match a 25-engineer team** → theme [AI & the PM craft](../../themes/ai-and-the-pm-craft.md)
  - detail: At Uber, Greiner found the typical 1 PM to 3-4 engineers ratio left PMs inventing process. His most productive stretch was supporting about 25 engineers, when there was no room for anything but shipping. AI now lets a small pod produce that 25-engineer output. The PM's job becomes keeping up, filling gaps in design and product marketing, and making sure fast-shipped features stay cohesive rather than a stream of customer requests. At his four-person startup, building is easy. The hard part is choosing what to build, so the team spends its time in recorded whiteboard debates that AI skills turn into PRDs and Linear tasks.
  - anchor: "you can actually go back to that you know, Uber style ratio" · t=2489 · [▶ 41:29](https://www.youtube.com/watch?v=JpyhPePe150&t=2489)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
