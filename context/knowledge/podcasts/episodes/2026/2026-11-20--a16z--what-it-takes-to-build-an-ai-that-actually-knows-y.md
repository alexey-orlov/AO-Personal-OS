# a16z — What It Takes to Build an AI That Actually Knows You

_source: youtube · channel: a16z · published: 2026-11-20_
_video: https://www.youtube.com/watch?v=kBJe4H_WobA_
_guests: Ken (First Person Labs)_
_captured: 2026-12-09 (Path A) · digest run 20261208T1317-catchup_

## Summary
Ken, founder of First Person Labs, explains 'Second': a single trusted agent that continuously watches your computer's raw activity stream, builds a model of who you are, and serves that context to your other AI agents. His central argument is that the next form of personal AI is ambient and proactive rather than prompt-driven. To get there, three problems have to be solved: extracting meaning from the data your computer already generates, making that data provably private, and bringing the cost of 24/7 inference down.

## Insights extracted (6)

- `pi-kBJe4H_WobA-01` — **Your computer already holds a rich, untapped record of your life** → theme [Personal & consumer AI agents](../../themes/personal-and-consumer-ai-agents.md)
  - detail: Apple, Microsoft and Linux already expose a continuous stream of OS events: app switches, pauses on websites, typing patterns, Wi-Fi state. Second runs agents over this raw stream around the clock and builds understanding in layers. Typing in one app becomes 'sending a message', and switching between a browser and a code editor becomes 'doing research'. Ken argues people badly underestimate how much context already sits there unused. Connectors to Slack or WhatsApp mainly speed up learning; they are not the core data source.
  - anchor: "there's like an end infinite end infinite stream of events" · t=296 · [▶ 4:56](https://www.youtube.com/watch?v=kBJe4H_WobA&t=296)

- `pi-kBJe4H_WobA-02` — **The real value is reflective, unprompted help, not reactive notifications** → theme [Personal & consumer AI agents](../../themes/personal-and-consumer-ai-agents.md)
  - detail: Ken separates 'reactive' productivity (an email arrived, so ping the user), which is easy, from 'reflective' productivity, which connects dots across many events over months: your stated goals, current priorities, to-do items and preferences. A host described the payoff. While he was planning an event, Second, without being asked, kept tracking a 20% chance of rain and updated him on whether to rent a tent. Ken's view is that having to ask is the biggest bottleneck today, and that you shouldn't have to ask a superintelligence.
  - anchor: "But what's harder is what I call reflective ones" · t=443 · [▶ 7:23](https://www.youtube.com/watch?v=kBJe4H_WobA&t=443)

- `pi-kBJe4H_WobA-03` — **You'll have many specialized agents but only one trusted 'second'** → theme [Personal & consumer AI agents](../../themes/personal-and-consumer-ai-agents.md)
  - detail: Ken thinks today's pile of overlapping personal agents is transitional, because agents will specialize the way people do. A shopping agent, for example, will be good at Amazon because it has that data. One agent, though, should exist specifically to guard your data and act in your interest: a single consistent vault of your life's context that other agents query. He compares it to Alfred buying Batman's cheeseburger, stating the preference without revealing who it's for. Temporary sub-agents can spin up and disappear, but the value comes from that one persistent store.
  - anchor: "the fact that we have many personal agents is probably transitory" · t=563 · [▶ 9:23](https://www.youtube.com/watch?v=kBJe4H_WobA&t=563)

- `pi-kBJe4H_WobA-04` — **Confidential inference offers proof of privacy, unlike zero-data-retention promises** → theme [Personal & consumer AI agents](../../themes/personal-and-consumer-ai-agents.md)
  - detail: Ken notes that AI comes down to data plus inference, so privacy means controlling what inference touches your data. Zero data retention is a policy promise, legally backed but still 'I give you my word.' Confidential computing on Nvidia GPUs lets you cryptographically attest that only the model runs inside and nobody can see in, so you trust the hardware rather than the operator. Second's storage follows the same idea. Data is either kept local, or encrypted locally like iCloud and password managers and decrypted only inside an attested confidential container. He says OpenAI has recently begun offering confidential inference too.
  - anchor: "this kind of idea called confidential inference is getting like traction" · t=764 · [▶ 12:44](https://www.youtube.com/watch?v=kBJe4H_WobA&t=764)

- `pi-kBJe4H_WobA-05` — **Always-on personal AI is expensive now but getting cheaper fast** → theme [Personal & consumer AI agents](../../themes/personal-and-consumer-ai-agents.md)
  - detail: Ken's rough math: 10 agents running 24/7 at 60 tokens per second costs about $1,000 per day at Opus pricing, versus about $60 per day on a DeepSeek flash model. That's why the early market is busy professionals. Token prices have already fallen more than 50% since the company started. Costs can also be cut by using a mix of models. Cheap ones label moment-to-moment events, and expensive ones infer things like 'what's Joel's goal this week' only occasionally. Users can trade some understanding for cost by doing less pre-analysis up front, but answering from raw logs takes roughly 10 times longer at query time.
  - anchor: "let's say at 60 tokens per second and let's say you run 10" · t=1113 · [▶ 18:33](https://www.youtube.com/watch?v=kBJe4H_WobA&t=1113)

- `pi-kBJe4H_WobA-06` — **Second is personal infrastructure: APIs of you for others to build on** → theme [Personal & consumer AI agents](../../themes/personal-and-consumer-ai-agents.md)
  - detail: Instead of building a polished interface, First Person Labs deliberately cut its product surfaces back to texting and an API after its interface work proved hard. Second exposes APIs for what you did 10 minutes ago, your priorities for next week, your reminders, and a wiki of people in your life. Ken likens this to the Altair 8800, which did nothing useful until someone invented the spreadsheet. In one early example, a designer friend's personal app already knew his preferred button placement and colors, so it took far fewer iterations to build.
  - anchor: "you start producing these like APIs out of out of you" · t=1472 · [▶ 24:32](https://www.youtube.com/watch?v=kBJe4H_WobA&t=1472)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
