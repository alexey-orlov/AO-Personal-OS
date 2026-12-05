# Every — How to Run a Conference With Notion and Agents

_source: youtube · channel: Every · published: 2026-12-03_
_video: https://www.youtube.com/watch?v=wqV0M6IGVds_
_guests: Brandon (Every)_
_captured: 2026-12-05 (Path A) · digest run 20261204T1302_

## Summary
Brandon from Every explains how a team of about four ran the Thesis conference using AI agents: Every's shared Slack-based 'every agent', Codex for his own work, and Notion as the shared context layer. His central argument is that agents remove the overhead of organizing, so everyone on the team can contribute, while Notion gives humans and agents one readable source of truth. His biggest regret was keeping too much of the work locally in Codex, where teammates and other models could not reach it.

## Insights extracted (6)

- `pi-wqV0M6IGVds-01` — **A shared Slack agent makes the whole team contribute to databases** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: Brandon started tagging the every agent in Slack with speaker ideas. Without being told to, it found the Thesis page in Notion, created a speaker database, and kept adding to it. Soon every teammate was dropping suggestions in Slack, and it became the single source of truth. The insight is that busy people will never open a Notion page to add an idea, but they will fire off a one-line Slack message. Removing that friction is what gets people to contribute at all. Some light guidance in the channel was still needed to keep things organized.
  - anchor: "we realized the organizational burden of me telling a team member" · t=289 · [▶ 4:49](https://www.youtube.com/watch?v=wqV0M6IGVds&t=289)

- `pi-wqV0M6IGVds-02` — **With agents, you stop designing the organization system yourself** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: Brandon describes himself as someone who used to obsess over getting every Notion property right. Now he just tells the agent what he wants done. The speaker database grew from a few properties into a full checklist, including signing, research, a comped ticket via the Every MCP, an editorial call, website approval and a pre-event email, and he created none of those fields himself. He compares old-style organizing to bullet journaling: two hours of planning to save one has diminishing returns. The payoff comes when you can just talk about what you want and still get a structured page that people can open, share and comment on.
  - anchor: "when you work with notion using an AI, you no longer need" · t=496 · [▶ 8:16](https://www.youtube.com/watch?v=wqV0M6IGVds&t=496)

- `pi-wqV0M6IGVds-03` — **Build skills by doing the job slowly, then distilling it** → theme [Agent harness engineering](../../themes/agent-harness-engineering.md)
  - detail: Rather than designing a skill upfront, which tends to produce over-engineered workflows, Brandon does the task once with the agent, slowly, correcting its many mistakes. Then he says: 'look back through this chat and tell me all the lessons learned.' The agent writes the mistake-free version of the process, he reviews it, and has the agent turn it into a skill. That is how 'sign them' and 'new speaker alert' became one-line triggers any teammate could run. He trusted the agent with high-stakes actions like emailing speakers because current models reliably obey explicit rules, such as an all-caps 'do not send this email without my approval.'
  - anchor: "you do it once with the agent really really slowly" · t=706 · [▶ 11:46](https://www.youtube.com/watch?v=wqV0M6IGVds&t=706)

- `pi-wqV0M6IGVds-04` — **Do the thinking yourself; AI is the doer** → theme [Agent delegation, loops & software factories](../../themes/agent-delegation-and-loops.md)
  - detail: To structure the conference, Brandon took a five-minute walk recording a voice note in the Monologue app laying out his vision. He then told Codex to find the note and build an organizational system in Notion. About 20 minutes later he had linked databases and a detailed run of show, refined through some back-and-forth. He warns that a vague prompt like 'organize the conference' sends the agent off doing 'crazy stuff.' Afterward he had Codex write an explanation of the system and posted it in Slack tagging the every agent, so the shared agent could answer teammates' questions, like what room and time a talk was in.
  - anchor: "like you can't offload your thinking to AI." · t=914 · [▶ 15:14](https://www.youtube.com/watch?v=wqV0M6IGVds&t=914)

- `pi-wqV0M6IGVds-05` — **Agents let a tiny team replace paid event software** → theme [Moats & Defensibility in the AI Era](../../themes/moats-and-defensibility.md)
  - detail: Every built its own ticketing and payment processing, synced attendee profiles from its CMS into Notion on automation, and skipped an event platform entirely. Brandon, who is not an engineer, shipped fixes by forwarding bug-report emails to the agent and telling it to 'ship a PR.' A Figma integration copied one title slide into every session slide and produced social assets. He estimates the work would have taken about 15 people and says he burned two billion tokens in a week. AI still struggled with brand and vibe, and physical production was handled by the events firm Lightbox.
  - anchor: "Tickets we did ourselves, payment processing ourselves." · t=1215 · [▶ 20:15](https://www.youtube.com/watch?v=wqV0M6IGVds&t=1215)

- `pi-wqV0M6IGVds-06` — **Keeping context in one local tool was the biggest mistake** → theme [Agent harness engineering](../../themes/agent-harness-engineering.md)
  - detail: Brandon ran his own workflows in Codex threads, and that context was out of reach for his teammates. It also locked him in: when Anthropic released strong new models mid-project, he couldn't easily switch. The skills built inside the every agent were similarly unavailable to teammates working in Codex or Claude Code. The fix he wishes he had used is saving skills, lessons learned and memories in Notion as a shared markdown layer that any agent can read. Notion's 'Notion-pilling your agents' prompt aims to make that a one-time instruction, though Brandon expects you'll have to keep reinforcing it for now.
  - anchor: "I really got stuck in codeex, which is a bummer because" · t=1391 · [▶ 23:11](https://www.youtube.com/watch?v=wqV0M6IGVds&t=1391)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
