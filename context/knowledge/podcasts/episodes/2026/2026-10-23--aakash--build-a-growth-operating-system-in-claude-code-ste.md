# Aakash Gupta — Build a Growth Operating System in Claude Code, Step by Step

_source: youtube · channel: Aakash Gupta · published: 2026-10-23_
_video: https://www.youtube.com/watch?v=FTbkpiKWLKw_
_guests: —_
_captured: 2026-12-02 (Path A) · digest run 20261202T0616-silent_

## Summary
A growth lead demos a practical 'growth operating system' built in Claude Code: a GitHub-packaged set of agent skills, tool connectors, and weekly routines that keep AI focused on company goals. The throughline is pragmatic — connect APIs/CLIs, codify experiment discipline, and use multi-agent critiques to scale decision quality — while accepting that truly autonomous agents remain overhyped. The speaker shows concrete skills (SEO audit, PRD, retros, multi-agent refine) and integration patterns that let non-engineers run rigorous growth work with agents.

## Insights extracted (5)

- `pi-FTbkpiKWLKw-01` — **You can run a growth operating system inside Claude Code** → theme [Agents in GTM & revenue operations](../../themes/agents-in-gtm-and-revenue-ops.md)
  - detail: The speaker packaged his workflow as a GitHub repo called Growth Agents that contains reusable skills (daily standup, weekly retro, PRD, SEO audit), recommended tools, and cron-like routines. The repo interviews you about goals, reads your project folder, and customizes a set of scheduled checks and experiment folders so agents always act against a stated mission. That matters because it converts ad-hoc agent use into a reliable, repeatable OS that prevents distraction and documents learning.
  - anchor: "I've packaged this up as a GitHub repo." · t=325 · [▶ 5:25](https://www.youtube.com/watch?v=FTbkpiKWLKw&t=325)

- `pi-FTbkpiKWLKw-02` — **Fully autonomous agents that run companies are overhyped** → theme [Agent delegation, loops & software factories](../../themes/agent-delegation-and-loops.md)
  - detail: Agents today are best thought of as on-demand workers or scheduled routines that need human oversight, not independent teams that 'print money.' In practice the speaker uses scheduled tasks (SEO Sunday audit), short jobs that run for hours, and human-in-the-loop reviews; he warns that claims of agents running entire businesses unsupervised are mostly fantasy or token-burning hype. The distinction matters for expectations and design: build supervised loops and schedules, not hands-off fantasies.
  - anchor: "Overhyped in that I reckon like" · t=1928 · [▶ 32:08](https://www.youtube.com/watch?v=FTbkpiKWLKw&t=1928)

- `pi-FTbkpiKWLKw-03` — **Adversarial multi-agent reviews find what single agents miss** → theme [Agent delegation, loops & software factories](../../themes/agent-delegation-and-loops.md)
  - detail: The speaker uses a 'multi-agent refine' skill that spawns several sub-agents with different lenses (technical correctness, simplicity, missing items) to critique PRDs, OKRs and plans. Those sub-agents surface stale docs, hedged metrics, and blind spots; the master agent synthesizes fixes and prioritizes P0/P1 issues, which accelerates planning quality. He also recommends using cheaper sub-agent providers (Sonnet/Opus) to avoid hitting limits during large reviews.
  - anchor: "I'll run this skill that basically spawns sub-agents." · t=2376 · [▶ 39:36](https://www.youtube.com/watch?v=FTbkpiKWLKw&t=2376)

- `pi-FTbkpiKWLKw-04` — **Use AI to enforce experiment rigor and close learning loops** → theme [Agents in GTM & revenue operations](../../themes/agents-in-gtm-and-revenue-ops.md)
  - detail: The system includes templates and rules for experiments—hypothesis, baseline metrics, confounders, stop criteria—and weekly/monthly retros that pull concrete data from Stripe, PostHog, Attio, etc. Agents remind you when experiments are stale, force documentation of outcomes, and prevent the common startup mistake of leaving experiments open and undocumented. That discipline converts ephemeral tests into an institutional learning backlog that actually improves future experiments.
  - anchor: "I've set up a bunch of rules around like how to run growth experiments." · t=1055 · [▶ 17:35](https://www.youtube.com/watch?v=FTbkpiKWLKw&t=1055)

- `pi-FTbkpiKWLKw-05` — **Give agents API/CLI access to your stack — that's the multiplier** → theme [Agents in GTM & revenue operations](../../themes/agents-in-gtm-and-revenue-ops.md)
  - detail: He deliberately only uses tools with solid APIs/CLIs so agents can read/write context across systems (PostHog, Stripe, Attio, Apollo, Kit, DataForSEO, Firecrawl). With those connections agents can run scheduled audits, enrich leads, create Slack alerts, and auto-generate telemetry audits without an engineer; e.g., a prompt produced a daily Slack feed of non-buying, enriched leads by combining Kit, Apollo and Attio. The practical takeaway: connecting your tools is the high-leverage, non-glamorous step that makes agentic workflows useful.
  - anchor: "work with tools that have like good APIs or good CLIs" · t=346 · [▶ 5:46](https://www.youtube.com/watch?v=FTbkpiKWLKw&t=346)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
