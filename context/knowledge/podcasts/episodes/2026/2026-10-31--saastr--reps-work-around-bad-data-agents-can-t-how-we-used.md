# SaaStr AI — Reps Work Around Bad Data. Agents Can't. How We Used Data Science

_source: youtube · channel: SaaStr AI · published: 2026-10-31_
_video: https://www.youtube.com/watch?v=iSZ_uTpziEw_
_guests: Anthony (Sambal), Amelia_
_captured: 2026-12-02 (Path A) · digest run 20261202T0557-silent_

## Summary
The talk argues that modern AI agents make precise, fresh data essential because agents lack the human judgment reps use to compensate for bad records. The presenters show how aggregating public signals into granular, daily-refreshed account and contact scoring unlocks better outreach, inbound triage, territory planning, and marketing orchestration.

## Insights extracted (4)

- `pi-iSZ_uTpziEw-01` — **Precision in GTM targeting requires both granularity and accuracy** → theme [Agents in GTM & revenue operations](../../themes/agents-in-gtm-and-revenue-ops.md)
  - detail: Precision isn't just about more fields — it has two components: granularity (deep, per-team and per-project signals) and accuracy/freshness (low error rates so downstream agents don't amplify mistakes). The speakers demonstrate that a single job posting can reveal team names, migration projects, specific tech (Cosmo DB, Cassandra, Docker, Kubernetes) and likely project leads, and that aggregating every public signal produces a rich account map. This matters because agents acting on noisy data will execute at scale on bad signals, whereas high-precision data gives reliable entry points for reps and automated flows.
  - anchor: "Precision really has two components to it. One is granularity." · t=264 · [▶ 4:24](https://www.youtube.com/watch?v=iSZ_uTpziEw&t=264)

- `pi-iSZ_uTpziEw-02` — **Public signals (job posts, filings, blogs) let you infer actionable account detail** → theme [Agents in GTM & revenue operations](../../themes/agents-in-gtm-and-revenue-ops.md)
  - detail: Collecting and linking job posts, earnings transcripts, blog posts and podcasts lets you infer what teams do, current projects, tech stack, and likely decision-makers — from one Walmart job post the team inferred a catalog engineering team, a platform migration, NoSQL components, and containerization. That kind of inference gives reps concrete entry points and context for outreach (who to contact, what problem to reference) rather than blind technographic tags. It converts scattered public data into specific, timely reasons to engage an account.
  - anchor: "Um now, look how much we learn from this job post" · t=283 · [▶ 4:43](https://www.youtube.com/watch?v=iSZ_uTpziEw&t=283)

- `pi-iSZ_uTpziEw-03` — **Compound errors can collapse usable accuracy to a third or worse** → theme [Agents in GTM & revenue operations](../../themes/agents-in-gtm-and-revenue-ops.md)
  - detail: If company-to-people linking, job-function classification, freshness and level detection each have ~80% accuracy, their errors multiply and can leave you with about 33% effective accuracy across the chain. The presenters aim for far higher per-dimension accuracy (toward 95% end-to-end) because small errors compound, and agents operating on that data will blindly act on incorrect contacts. They illustrate the risk with a real example: enrichment vendors returning the wrong email for a new 'Sam' at Anthropic — a human would reject the implausible result, but an agent would send to it.
  - anchor: "you only have 33% accurate data" · t=518 · [▶ 8:38](https://www.youtube.com/watch?v=iSZ_uTpziEw&t=518)

- `pi-iSZ_uTpziEw-04` — **Daily-refreshing account scores plus contact scores are high-leverage primitives** → theme [Agents in GTM & revenue operations](../../themes/agents-in-gtm-and-revenue-ops.md)
  - detail: Rather than static seasonal scores, the team recommends granular, daily-updated account scoring (size, growth, concentration) and a parallel contact-scoring layer that ranks people by relevance. In their product demo OpenAI is scored across size (team fingerprints), growth (sales headcount +395%, marketing +269%) and concentration (only 5.4% sales headcount), and contact scoring surfaces the top people for reps and marketers. These primitives drive practical outcomes — inbound triage, targeted event invites or ads, territory planning (Knox found 700 previously-missed accounts and doubled its enterprise AE team), and clearer rep entry paths.
  - anchor: "very granular daily refreshing account scoring and the other" · t=582 · [▶ 9:42](https://www.youtube.com/watch?v=iSZ_uTpziEw&t=582)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
