# How I AI — This startup hit 90% Claude adoption. Here’s what it really cost.

_source: youtube · channel: How I AI · published: 2026-12-09_
_video: https://www.youtube.com/watch?v=keqwPfcIDgU_
_guests: Nicholas Mayhew (Metaview)_
_captured: 2026-12-11 (Path A) · digest run 20261210T1302_

## Summary
Nick (Nicholas Mayhew) of Metaview, which builds AI agents for recruiters, explains to host Claire on How I AI how the company drove AI adoption from under 20% to roughly 88% in a year. The throughline: give non-engineers coding agents and direct, natural-language access to data instead of dashboards, and build your own internal agents to learn how good agents work. Adoption comes first; cost optimization follows, and he predicts 2027 will be the year companies rein in frontier-model spend.

## Insights extracted (5)

- `pi-keqwPfcIDgU-01` — **Ops and finance staff, not engineers, should build your data stack** → theme [Vibe Coding & Non-Technical Builders](../../themes/vibe-coding-and-non-technical-builders.md)
  - detail: Metaview moved from a single master spreadsheet that only one SQL-savvy person dared touch into a database built almost entirely by the ops team and head of finance using Claude Code, with engineers only consulting and setting guardrails. Nick's argument is that people who've spent careers in spreadsheets already understand clean data and a single source of truth; they just use different terminology, and the model acts as translator. This avoids the lossy handoff where finance explains requirements to an engineer who then builds the wrong thing, and it surfaced ideas engineers missed, such as tracking LLM spend per employee across Claude, Codex and ChatGPT.
  - anchor: "it now lives in this huge database that was built almost entirely by non-engineers" · t=246 · [▶ 4:06](https://www.youtube.com/watch?v=keqwPfcIDgU&t=246)
- `pi-keqwPfcIDgU-02` — **Replace dashboards with a thin SQL MCP plus skill files** → theme [Agent engineering & production infra](../../themes/agent-engineering-patterns.md)
  - detail: Rather than a heavy semantic layer, Metaview's connector is simply an MCP that can run any SQL against the database, plus skill files that tell the agent where data lives so it doesn't relearn the schema each time. Following the 'bitter lesson,' they trust the agent to get better as models improve. The payoff is follow-up questions: asking for adoption by department returned 88% weekly usage, and a follow-up revealed that UK-based SDRs were heavy Claude Code users — something a static dashboard or spreadsheet couldn't answer.
  - anchor: "we just rate an MCP on top of this database that can run" · t=825 · [▶ 13:45](https://www.youtube.com/watch?v=keqwPfcIDgU&t=825)
- `pi-keqwPfcIDgU-03` — **Building your own coding agent teaches you how to build products** → theme [Agent delegation, loops & software factories](../../themes/agent-delegation-and-loops.md)
  - detail: Metaview's internal Slack-based coding agent, Rook, got near-immediate company-wide adoption because it lived in Slack (where Claude couldn't then be tagged) and ran in the cloud, unlike laptop-bound Claude Code. Nick has run 3,500+ sessions and merged 1,600 PRs through it, and it's now used for PDFs and analytics too. The bigger win: since Metaview sells agents to recruiters, the hard lessons from building a coding agent directly improved its customer products; buying off the shelf gives adoption but outsources that learning.
  - anchor: "we are built good agents because we learned how to build a coding agent" · t=1601 · [▶ 26:41](https://www.youtube.com/watch?v=keqwPfcIDgU&t=1601)
- `pi-keqwPfcIDgU-04` — **Drive adoption first, then optimize cost — not the reverse** → theme [Leadership, careers & teams](../../themes/leadership-careers-and-teams.md)
  - detail: Metaview's adoption jumped in October–November with the Opus 55 release, and the token bill followed (Nick once spent $6,000 in a day). He predicts 2027 will be the year of agent optimization: routing requests to cheaper models like Kimi or DeepSeek, deciding who picks models, and capping spend. But skipping straight to optimization is a mistake because people must first understand why AI is useful. Host Claire adds that Coinbase and Bending Spoons followed this curve, and that teams with 40-50% of spend on top models are often writing 'very expensive CSS' and emails.
  - anchor: "I think the 2027 will be the year of optimization of agents" · t=1857 · [▶ 30:57](https://www.youtube.com/watch?v=keqwPfcIDgU&t=1857)
- `pi-keqwPfcIDgU-05` — **Per-user usage data enables conversations, not just spend control** → theme [Leadership, careers & teams](../../themes/leadership-careers-and-teams.md)
  - detail: Metaview pulls Anthropic usage data via API into its database, breaking it down by person and by surface (chat, Cowork, Claude Code). Finance uses it to find the 'money pit,' since AI spend can be an incredible investment or incredibly wasteful. Claire argues the same view — a token leaderboard by function and individual — lets leaders learn from people getting leverage and help those who aren't putting compute to work.
  - anchor: "we're pulling this all from uh anthropic dashboard usage" · t=1018 · [▶ 16:58](https://www.youtube.com/watch?v=keqwPfcIDgU&t=1018)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
