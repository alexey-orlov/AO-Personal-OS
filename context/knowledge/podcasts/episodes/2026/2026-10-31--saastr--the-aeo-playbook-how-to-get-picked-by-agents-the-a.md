# SaaStr AI — The AEO Playbook: How to Get Picked by Agents | The Agents #17

_source: youtube · channel: SaaStr AI · published: 2026-10-31_
_video: https://www.youtube.com/watch?v=n08SkoyEZ8k_
_guests: —_
_captured: 2026-12-02 (Path A) · digest run 20261202T0607-silent_

## Summary
The hosts demonstrate how SaaStr built an agent-led go-to-market stack (their 10K agent) and a centralized “Prospector” surface to manage inbound, outbound, renewals and support. Central argument: wire agents into first‑party systems, centralize interactions, and publish factual signals so external agents will recommend you — that combination improves response times, follow-ups, and conversion. They also show practical tactics (competitor tracking, scheduled scrapes via Muse, AEO site fixes) and recommend stairstepping tool adoption.

## Insights extracted (5)

- `pi-n08SkoyEZ8k-01` — **Centralize GTM through a single agent queue to close more leads** → theme [Agents in GTM & revenue operations](../../themes/agents-in-gtm-and-revenue-ops.md)
  - detail: SaaStr built a Prospector surface that aggregates inbound, outbound, renewals and support into one queue for their 10K agent so humans and agents act from the same view. Hooking even a few systems (CRM, marketing inbox, calendar) lets the agent research accounts, generate personalized prospectuses and send hyper‑personalized emails; they cite a demo lead (Base 44) that booked a meeting within 10 minutes after going through this flow. Centralization reduces things falling through the cracks across many outbound tools and enables consistent, measurable follow‑up.
  - anchor: "is what I call the prospector tool" · t=290 · [▶ 4:50](https://www.youtube.com/watch?v=n08SkoyEZ8k&t=290)

- `pi-n08SkoyEZ8k-02` — **Agents relentlessly pursue explicit goals and improve with use** → theme [Agents in GTM & revenue operations](../../themes/agents-in-gtm-and-revenue-ops.md)
  - detail: Give an agent a specific endpoint (book a meeting, route to human, close case) and it will keep following up until that outcome is reached, running timers and reminders across threads automatically. SaaStr describes how outbound replies are pulled into Prospector, timers start, follow‑ups are suggested and the agent tracks when to nudge again — behavior humans forget. Over time the agent learns touchpoint cadence and patterns, increasing efficiency and reducing dropped leads.
  - anchor: "the agent will just keep going until" · t=480 · [▶ 8:00](https://www.youtube.com/watch?v=n08SkoyEZ8k&t=480)

- `pi-n08SkoyEZ8k-03` — **First-party data makes agents dramatically better than third‑party signals** → theme [Agents in GTM & revenue operations](../../themes/agents-in-gtm-and-revenue-ops.md)
  - detail: Many agents initially rely on third‑party scrapes; SaaStr found combining deep first‑party context (historical customer relationships, renewal metrics, internal records) makes agent outreach far more relevant. They contrast off‑the‑shelf outbound emails (mediocre but better than humans) with emails built from internal telemetry that cite ROI, past sponsor performance and renewal stats — those agent drafts convert better. The practical takeaway: pipe your CRM, billing and event data into agents to shift outreach from generic to account‑specific.
  - anchor: "a lot of agents today, especially for outbound, only use third-party signals" · t=601 · [▶ 10:01](https://www.youtube.com/watch?v=n08SkoyEZ8k&t=601)

- `pi-n08SkoyEZ8k-04` — **Use Muse‑style agents for persistent scraping, cron jobs and automation** → theme [Agents in GTM & revenue operations](../../themes/agents-in-gtm-and-revenue-ops.md)
  - detail: Tools like Muse (their example) combine an embedded browser, scheduled tasks (cron) and a VM to run continuous data collection or competitor tracking overnight without engineering effort. SaaStr fed Muse all customers and asked it to find competitors and recurring patterns; Muse returned daily updates and automated actions (clip extraction, AB tests) — tasks that are awkward to orchestrate with Claude/ChatGPT alone. For repetitive web reading, competitor monitoring and autonomous marketing tasks, these persistent agents are highly practical.
  - anchor: "You get a browser that'll run and you get Cron" · t=2144 · [▶ 35:44](https://www.youtube.com/watch?v=n08SkoyEZ8k&t=2144)

- `pi-n08SkoyEZ8k-05` — **Agents surface facts — publish factual, agent‑readable signals for AEO** → theme [Agents in GTM & revenue operations](../../themes/agents-in-gtm-and-revenue-ops.md)
  - detail: Agents prioritize verifiable facts (pricing pages, logo lists, renewal ratios, domain data) over marketing copy; SaaStr’s Muse audit recommended creating crawler‑accessible docs (robots.txt, LLMs.txt) and standardizing public facts so agents can verify and recommend you. Examples: public pricing or repeat‑logo counts become machine‑verifiable evidence, whereas testimonials or design flourishes do not. If you want agents to choose your product, convert subjective marketing into machine‑readable facts and continuously test agent responses across multiple LMs.
  - anchor: "Brands are a proxy for quality for both humans and agents" · t=2711 · [▶ 45:11](https://www.youtube.com/watch?v=n08SkoyEZ8k&t=2711)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
