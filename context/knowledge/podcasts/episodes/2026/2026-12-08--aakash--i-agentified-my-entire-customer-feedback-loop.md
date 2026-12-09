# Aakash Gupta — I Agentified my Entire Customer Feedback Loop

_source: youtube · channel: Aakash Gupta · published: 2026-12-08_
_video: https://www.youtube.com/watch?v=k7bTg1mmwUA_
_guests: Avinash Zelenko (Atlassian)_
_captured: 2026-12-09 (Path A) · digest run 20261208T1302_

## Summary
Atlassian PM Avinash Zelenko demos how he automated almost everything around customer conversations except the conversation itself. Two simple automation rules turn in-product feedback into booked calls and auto-shared insights. His throughline is that deterministic automation should handle the repeatable 'boring' work, with an agent dropped in only for fuzzy reasoning, so the PM can focus on presence, relationships and judgment. He also argues that trust, not capability, is what blocks enterprise AI adoption, and that the PM role now demands more judgment, not less.

## Insights extracted (6)

- `pi-k7bTg1mmwUA-01` — **Auto-replying to feedback with your calendar link fills your week with customers** → theme [Product discovery & strategy](../../themes/product-discovery-and-strategy.md)
  - detail: When anyone outside Atlassian files feedback in a product feedback collector (a Jira project), an automation sends them a warm, human-sounding email from Avinash with an open link to his calendar. Customers expect feedback to vanish into an abyss, so a PM personally inviting them to talk is delightful. The result is about three or four self-scheduled calls a day with zero manual outreach, which he calls ROI-negative when done by hand. You control volume by how many hours you open on your calendar: widen it when you need input, narrow it when you're busy.
  - anchor: "I'm basically sending them a follow-up email from me" · t=412 · [▶ 6:52](https://www.youtube.com/watch?v=k7bTg1mmwUA&t=412)

- `pi-k7bTg1mmwUA-02` — **Wrap deterministic workflows around an agent that handles only fuzzy work** → theme [Agent harness engineering](../../themes/agent-harness-engineering.md)
  - detail: Loom auto-records every call and writes a private Confluence meeting-notes page. A second rule waits for the page, confirms it came from Loom, adds a delay so the call can finish, then hands it to a 'transcript insights reporter' agent with a structured prompt and an example output. The agent's response is passed as a variable into a Slack post to an open channel of 218+ people across departments. Atlassian's teamwork graph tags the relevant owners, so cross-functional threads and bug triage start the moment the call ends. A scheduled agent also summarizes feedback themes every two days, which kept six to eight teams in the 'Modernize' program aligned on customer sentiment.
  - anchor: "the mixture between deterministic logic uh and then throwing in an agent" · t=997 · [▶ 16:37](https://www.youtube.com/watch?v=k7bTg1mmwUA&t=997)

- `pi-k7bTg1mmwUA-03` — **A simple PM workflow spread to design, project management and HR** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: Because the flow is built from point-and-click automation rules in tools people already use, colleagues can copy a rule and adapt it. Designers adopted it to recruit research participants, project managers used it for internal processes, and HR used it to build a candidate-tracking pipeline. Avinash says it spread to more than 12 departments. His point is that if you strip out the title 'PM', the flow fits any process where a person needs to reach out to someone, gather feedback and collaborate on improving something. Keeping it deliberately unfancy is what made it scale.
  - anchor: "That's where we got people from design doing this to recruit customers" · t=1702 · [▶ 28:22](https://www.youtube.com/watch?v=k7bTg1mmwUA&t=1702)

- `pi-k7bTg1mmwUA-04` — **Trust, not capability, is the biggest blocker to enterprise AI adoption** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: Avinash argues that 'boring' solved problems from classic enterprise SaaS, especially permissions, will decide agent adoption. Picture a multi-person interaction where one person brings Claude and Cursor agents and another brings Rovo and Codex agents. Nobody can yet guarantee those agents won't leak an HR policy or someone's salary. His hypothesis is that large organizations won't adopt agents at scale until they trust the agent to do what it's supposed to do and can hold it accountable. Model capability, people's willingness and privacy matter less than that.
  - anchor: "the single biggest inhibitor of adopting AI and agents at scale" · t=2093 · [▶ 34:53](https://www.youtube.com/watch?v=k7bTg1mmwUA&t=2093)

- `pi-k7bTg1mmwUA-05` — **Enforce content hygiene when agents write, not by cleaning up afterward** → theme [Agent engineering & production infra](../../themes/agent-engineering-patterns.md)
  - detail: Agents like Claude and Codex read company wikis over MCP and treat whatever they find as a source of truth. Stale, duplicated or orphaned docs therefore turn directly into bad recommendations. The old approach is to chase cleanup after the fact with labeling, staleness and deduplication agents. Atlassian's newer approach is 'space instructions', an agents.md-style file for each Confluence space. It is generated and kept up to date from the teamwork graph, and it covers the team, timelines, templates and decision protocols. Any agent writing into the space must follow it, so content stays uniform without nagging people to update pages.
  - anchor: "So I actually call it frontloading content hygiene." · t=2247 · [▶ 37:27](https://www.youtube.com/watch?v=k7bTg1mmwUA&t=2247)

- `pi-k7bTg1mmwUA-06` — **AI raises the bar on PM judgment, and Atlassian now interviews for it** → theme [AI & the PM craft](../../themes/ai-and-the-pm-craft.md)
  - detail: Building used to limit you to prioritizing a few things. Now you can build almost anything, so you have to choose among potentially infinite options, which takes a much deeper understanding of the customer problem. AI capability should also be part of the definition of done, for example asking how a feature is exposed to MCP and agents, rather than bolted on afterward. Atlassian is piloting an 'AI fluency' interview that tests judgment, curiosity and how candidates help others work better with AI. Live AI exercises turned into awkward one-shot prompting under pressure. Talking through how a candidate's approach has evolved has worked better.
  - anchor: "I think PMs level of judgment and level of really really going deep" · t=2442 · [▶ 40:42](https://www.youtube.com/watch?v=k7bTg1mmwUA&t=2442)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
