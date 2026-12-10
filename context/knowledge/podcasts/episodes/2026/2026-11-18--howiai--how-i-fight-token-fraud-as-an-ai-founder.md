# How I AI — How I fight token fraud as an AI founder

_source: youtube · channel: How I AI · published: 2026-11-18_
_video: https://www.youtube.com/watch?v=ZDpP7JXPlhc_
_guests: —_
_captured: 2026-12-10 (Path A) · digest run 20261209T1317-catchup_

## Summary
Claire Vo, bootstrapped solo founder of ChatPRD, explains how 'token fraud' (people abusing free trials, promo codes, proxies and custom MCPs to consume her LLM compute) has cost her tens of thousands of dollars and made her rethink running the business. She catalogs the abuse patterns she's seen, the painful business tradeoffs required to stop them, and the technical and AI-agent defenses she now runs. Her throughline: if you sell AI, you sell compute, so every $0 door will be exploited and you must start from distrust.

## Insights extracted (5)

- `pi-ZDpP7JXPlhc-01` — **Free trials and promo codes are dead for AI products** → theme [Growth, GTM & pricing](../../themes/growth-gtm-and-pricing.md)
  - detail: Because every request burns real LLM tokens, generous free tiers get farmed by fraudsters running expensive models for unrelated work, and promo codes given to partners get stolen and resold to Reddit resellers. Even requiring a credit card failed: abusers cycled stolen and prepaid cards and filed chargebacks. Vo shut off trials entirely, a real cost since they were a key source of PLG and enterprise leads, and says many companies are doing the same.
  - anchor: "So first is free tier or trial tier farming." · t=339 · [▶ 5:39](https://www.youtube.com/watch?v=ZDpP7JXPlhc&t=339)
- `pi-ZDpP7JXPlhc-02` — **Fraudsters run sophisticated commercial operations on top of your app** → theme [AI-era cybersecurity & autonomous defense](../../themes/ai-cybersecurity-and-autonomous-defense.md)
  - detail: The worst abusers weren't individuals but 'criminal enterprises': one ran a Roblox and Fortnite map studio by looping trials and tunneling into ChatPRD's coding agent; another wrapped the app in a proxy and resold access by the hour; another installed a 'monster' custom MCP that turned ChatPRD into a 24/7 worker. Vo found the same actors rotating reverse proxies across top-10 AI products, and they even used ChatPRD to write PRDs on how to scam ChatPRD. These users mix techniques to stay under per-account thresholds, and zero-retention privacy policies make signal hard to find.
  - anchor: "I am funding a international Roblox and Fortnite map studio" · t=695 · [▶ 11:35](https://www.youtube.com/watch?v=ZDpP7JXPlhc&t=695)
- `pi-ZDpP7JXPlhc-03` — **Every effective fraud fix also hurts the legitimate business** → theme [AI-era cybersecurity & autonomous defense](../../themes/ai-cybersecurity-and-autonomous-defense.md)
  - detail: The blunt instruments work: blocking whole countries via firewall dropped fraud significantly, and turning off Opus in some countries made token theft stop entirely. But each one cuts off real users and sales pipeline, forcing a rethink of go-to-market and international strategy. Vo argues being a solo founder with no board lets her make these calls openly, and her husband wondered how many VC-funded startups are reporting token fraud as growth.
  - anchor: "every time I do something that protects us from fraud" · t=394 · [▶ 6:34](https://www.youtube.com/watch?v=ZDpP7JXPlhc&t=394)
- `pi-ZDpP7JXPlhc-04` — **Core technical defenses: gateway, allowlisted models, live spend caps** → theme [AI-era cybersecurity & autonomous defense](../../themes/ai-cybersecurity-and-autonomous-defense.md)
  - detail: Route calls through an AI gateway (she uses Vercel's) that restricts which models can be called, so attackers can't swap in pricier ones, and monitor spend hourly or live with hard caps per account and org — her big mistake was not realizing how fast costs pile up. Layer Stripe Radar (she uses Codex to write complex rules, and fingerprints cards reused across trials), Vercel BotID to prove requests come from your actual app, firewall/VPN/IP blocks, auth-provider bot protection (off by default), and blocking tunneled custom MCP hosts.
  - anchor: "you need an AI gateway and controls on spend" · t=1395 · [▶ 23:15](https://www.youtube.com/watch?v=ZDpP7JXPlhc&t=1395)
- `pi-ZDpP7JXPlhc-05` — **Cheap AI classifiers make automated fraud triage affordable** → theme [AI-era cybersecurity & autonomous defense](../../themes/ai-cybersecurity-and-autonomous-defense.md)
  - detail: When a chat's metadata crosses an abuse threshold, a zero-data-retention loop using a cheap OpenAI model categorizes it (real customer, trial abuse, promo abuse, card fraud, resale, agent farming), then auto-bans or silently downgrades the user to a cheap model like GLM. An hourly agent reviews new signups and odd threads, and the AI support desk gets fraud playbooks but must never be able to unban or issue promo codes, since attackers will target it. Every new incident gets fed back into rules and agents.
  - anchor: "we run a ZDR Jev loop on it and categorize it" · t=1896 · [▶ 31:36](https://www.youtube.com/watch?v=ZDpP7JXPlhc&t=1896)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
