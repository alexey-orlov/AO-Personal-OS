# Lenny's Podcast — Inside tech’s fastest-growing role: Why everyone is hiring forward deployed engineers

_source: youtube · channel: Lenny's Podcast · published: 2026-12-06_
_video: https://www.youtube.com/watch?v=Xa6rrKzNTIg_
_guests: Jack (Serval)_
_captured: 2026-12-08 (Path A) · digest run 20261207T1302_

## Summary
Lenny interviews Jack, one of the first forward deployed engineers at Serval, an AI IT/enterprise-service startup competing with ServiceNow. Forward deployed engineering is the fastest-growing tech role, up 400% in a year to about 1,500 open roles. Jack argues the role exists because AI makes building cheap: the bottleneck is now knowing what to build. FDEs cut out the 'telephone game' between customer and engineer. He explains how Serval organizes deployment teams with no traditional PMs, and how it avoids becoming a feature factory. He also says the hardest skill to hire for is product sense, not engineering.

## Insights extracted (7)

- `pi-Xa6rrKzNTIg-01` — **FDEs exist to kill the customer-to-engineer game of telephone** → theme [Leadership, careers & teams](../../themes/leadership-careers-and-teams.md)
  - detail: Traditionally, a request travels from customer to account executive to sales engineer to PM to engineering manager to engineer. Along the way, good features get silently dropped ('product will never build this'), and the ones that survive drift from what was actually asked. That means engineers either work on lower-priority items or build the wrong thing, sometimes on a $10M deal. An FDE owns the whole loop, from discovery through build and deploy. This matters most now, when engineering hours are the scarcest resource and AI lets you build fast enough that communication lag is the real bottleneck.
  - anchor: "it's possible that actual strong features get dropped by the account executive" · t=554 · [▶ 9:14](https://www.youtube.com/watch?v=Xa6rrKzNTIg&t=554)

- `pi-Xa6rrKzNTIg-02` — **AI's capability-adoption gap mirrors ServiceNow's cloud opportunity** → theme [Moats & Defensibility in the AI Era](../../themes/moats-and-defensibility.md)
  - detail: Jack, echoing Sequoia's Pat Grady, argues the gap between what technology can do and what Fortune 100 companies actually run is the widest ever. Their core SaaS has essentially no real AI penetration. ServiceNow won by riding the on-prem-to-cloud shift that legacy incumbents couldn't adapt to. Today's incumbents, built pre-AI, can't simply 'tack on' AI either. That creates huge latent demand, and companies are racing to capture it by putting builders directly in front of customers.
  - anchor: "ServiceNow's move and capture of the market was the migration to cloud" · t=757 · [▶ 12:37](https://www.youtube.com/watch?v=Xa6rrKzNTIg&t=757)

- `pi-Xa6rrKzNTIg-03` — **Knowing the data model lets FDEs steer requests toward elegant solutions** → theme [Product discovery & strategy](../../themes/product-discovery-and-strategy.md)
  - detail: Jack compares product building to digging a train tunnel from both sides of a mountain: the customer's request on one side, engineering on the other. An FDE who understands the underlying data models can bend both toward the same point. Customers usually arrive with a solution, often a copy of how their legacy ticketing system worked, rather than a problem. The FDE reframes the request into something the product nearly supports already, which shrinks the search space. Sales engineers can't do this, and they often lock customers into infeasible solutions over weeks of conversation.
  - anchor: "when you're building a tunnel, like the BART system here in the Bay Area" · t=904 · [▶ 15:04](https://www.youtube.com/watch?v=Xa6rrKzNTIg&t=904)

- `pi-Xa6rrKzNTIg-04` — **Serval runs deployment under the CTO with no traditional PMs** → theme [Leadership, careers & teams](../../themes/leadership-careers-and-teams.md)
  - detail: Deployment sits in engineering and has three roles: deployment strategists (DS), deployed software engineers (DSWE), and deployed success engineers. Deployment strategists are PM types who own the customer relationship during pilots. Deployed software engineers get pulled in when there are product gaps. Deployed success engineers handle post-sale customers. Core engineering is organized into pods of engineers plus shared designers, with no product org at all. Jack says the DS isn't a relabeled PM: traditional PMs were shielded from customers behind two filtering layers (AE and SE), while a DS gets raw, continuous customer signal. The deployment team is about 40 of roughly 200 employees, and mid-market DSs each run around 30 pilots at once.
  - anchor: "So deployment exists under our CTO." · t=1254 · [▶ 20:54](https://www.youtube.com/watch?v=Xa6rrKzNTIg&t=1254)

- `pi-Xa6rrKzNTIg-05` — **Avoid a feature factory by matching rigor to depth of change** → theme [Product discovery & strategy](../../themes/product-discovery-and-strategy.md)
  - detail: With engineers at many customers shipping features, the risk is a bloated product. Serval's answer starts with a very high talent bar and constant in-person communication, which Jack likens to a gossip protocol. The core mechanism is triage by depth. 'Oh duh' fixes, like a missing filter, get built by the FDE on the call or within hours. Anything touching core data models, auth, or workflow execution goes to the owning pod lead. Saying no only works with strong customer goodwill: if Serval refuses, the request often escalates and gets dropped by the customer's own leadership. The founders' consistent vision, unchanged since a text-message thread over three years ago, anchors those calls.
  - anchor: "This goes back to the depth of the cycle it might take to build a feature." · t=4608 · [▶ 1:16:48](https://www.youtube.com/watch?v=Xa6rrKzNTIg&t=4608)

- `pi-Xa6rrKzNTIg-06` — **Product sense, not engineering or sales, is the hardest FDE trait** → theme [Leadership, careers & teams](../../themes/leadership-careers-and-teams.md)
  - detail: Jack evaluates candidates on three axes: communication, product sense, and engineering. Product sense is the rarest, and especially rare is 'universal' product sense that transfers across verticals, which you can only judge from past work. Communication isn't closing deals; Jack steps out whenever pricing comes up. Still, he argues every customer interaction is effectively selling. Because what matters is the overall 'magnitude of the vector,' a spike in one axis can offset weakness in another. That makes the role a natural landing spot for engineer–PM hybrids, and Lenny notes it's a twist: as building gets easier, deciding what to build becomes the hard part.
  - anchor: "the product that product axis is quite difficult" · t=3978 · [▶ 1:06:18](https://www.youtube.com/watch?v=Xa6rrKzNTIg&t=3978)

- `pi-Xa6rrKzNTIg-07` — **Pilots with two-day feature turnaround turn customers into co-designers** → theme [Enterprise Sales Strategy & Playbook](../../themes/enterprise-sales-playbook.md)
  - detail: Serval sells against entrenched systems of record, so it proves value through four-week pilots or week-long on-site hackathons on dedicated instances. During a pilot, a customer might request something on Monday. The FDE spins up a coding agent mid-call, and by Wednesday shows a 'reverse demo' where the customer clicks through the shipped feature. Customers feel heard and co-own the product rather than seeing Serval as a vendor that ignores them. Many of Serval's best features come from these requests.
  - anchor: "then we do a reverse demo where they get they get to click through" · t=2579 · [▶ 42:59](https://www.youtube.com/watch?v=Xa6rrKzNTIg&t=2579)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
