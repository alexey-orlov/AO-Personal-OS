# Aakash Gupta — Seriously, Please Watch This Before You Declare n8n Dead

_source: youtube · channel: Aakash Gupta · published: 2026-12-02 (capture date; publish date not in the batch)_
_video: https://www.youtube.com/watch?v=PkoX6R5sn8Y_
_guests: Yan (n8n)_
_captured: 2026-12-02 (Path A) · digest run 20261202T0646-silent_

## Summary
This is an interview with Yan from n8n arguing that n8n remains highly relevant and distinct from new AI coding tools like Cloud Code. Yan explains n8n's focus on orchestration, auditable visual workflows, self-hosting, and enterprise reliability — and shows how those choices drive adoption, revenue growth, and real-world ROI. He also describes product and hiring philosophies that enabled sustainable scale and a developer-plus-community driven go-to-market.

## Insights extracted (4)

- `pi-PkoX6R5sn8Y-01` — **n8n is an orchestration and audibility layer, not a code generator** → theme [Agent engineering & production infra](../../themes/agent-engineering-patterns.md)
  - detail: Yan argues n8n should be thought of as a visual orchestration canvas that connects models, tools, and data while exposing exactly what ran, when, and why — unlike Cloud Code which generates large, opaque codebases. That matters because business-critical workflows need deterministic logic, human-in-the-loop approvals, and the ability for multiple people (technical and nontechnical) to inspect, debug, and re-run steps; otherwise a fast prototype becomes an uninspectable black box. He gives examples such as approval nodes, execution logs that show inputs/outputs, and the ability to hand workflows to teammates without a full rebuild.
  - anchor: "N and cloud code are very very different products" · t=207 · [▶ 3:27](https://www.youtube.com/watch?v=PkoX6R5sn8Y&t=207)

- `pi-PkoX6R5sn8Y-02` — **n8n has transformed AI interest into real enterprise growth** → theme [Growth, GTM & pricing](../../themes/growth-gtm-and-pricing.md)
  - detail: Yan reports striking growth metrics — revenues increased 10x year-over-year and the company is now 'way across 100 million' ARR while serving roughly 1.5 million active users and 1,200 enterprise customers. He says that this is driven not by hype but by customers using n8n for ROI-focused, mission-critical automation (examples: security orchestration, DevOps, onboarding/offboarding) where reliability and auditable results matter. The point is n8n isn't a niche hobby project: it’s being adopted at scale by enterprises that need predictable outcomes.
  - anchor: "we increased our revenues 10x over the last last year" · t=362 · [▶ 6:02](https://www.youtube.com/watch?v=PkoX6R5sn8Y&t=362)

- `pi-PkoX6R5sn8Y-03` — **AI is now core: most n8n workflows embed AI agents** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: Yan highlights that about 80% of n8n workflows now use AI agents, meaning AI shifted from optional add-on to the central automation building block for existing users. Crucially, this adoption came from existing tinkerers and customers embedding agents into production workflows, not just new signups — n8n made it easy to combine models, fallbacks, deterministic nodes, and human approvals. This model flexibility (switching models, fallbacks, routing) is a selling point because models change rapidly and teams want the ability to pick the right model for cost, latency, or capability.
  - anchor: "80% of workflows on NAN now use AI agents" · t=2609 · [▶ 43:29](https://www.youtube.com/watch?v=PkoX6R5sn8Y&t=2609)

- `pi-PkoX6R5sn8Y-04` — **Self-hosting plus tested tool nodes delivers enterprise reliability** → theme [Agent engineering & production infra](../../themes/agent-engineering-patterns.md)
  - detail: Yan emphasizes that n8n can run on a customer’s infrastructure and that many of their tools are centrally maintained, tested code nodes — so enterprises can keep data local, avoid external outages, and benefit from consistent tool behavior. Combined with platform features like retries, execution histories, and versioned workflows, this reduces operational fragility and makes audits, debugging, and reruns practical for compliance-sensitive use cases. He cites integrations with SAP and customers like Mercedes and model companies using n8n for security/compliance as evidence of enterprise suitability.
  - anchor: "you can literally like Nitn can run on your infrastructure" · t=1397 · [▶ 23:17](https://www.youtube.com/watch?v=PkoX6R5sn8Y&t=1397)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
