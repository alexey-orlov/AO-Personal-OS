# a16z — What Happens When AI Agents Can Spend Your Money?

_source: youtube · channel: a16z · published: 2026-10-16_
_video: https://www.youtube.com/watch?v=q8cb1XL9sXA_
_guests: Terry (VGS)_
_captured: 2026-12-02 (Path A) · digest run 20261202T0626-silent_

## Summary
A conversation with a VGS executive about how payment vaults, network tokenization, and new "agentic" standards are enabling AI agents to make purchases on users' behalf. The video explains how VGS sits at the center of this shift—vaulting credentials, brokering tokens across processors, and scaling the new agent-wallet integrations—while highlighting the technical workarounds, trust challenges, and unresolved liability questions that follow.

## Insights extracted (5)

- `pi-q8cb1XL9sXA-01` — **Card networks moved from storing PANs to domain-bound tokens** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: Card networks now issue domain-bound tokens instead of merchants storing raw 16-digit PANs; VGS vaults credentials and obtains the network tokens that are actually used by processors. That reduces merchant exposure because a token only works for a specific merchant domain, easing PCI burden and limiting damage if a vault is compromised. This tokenization is a foundational change that makes third-party vaults like VGS far more valuable in modern payments.
  - anchor: "the card networks have also introduced a form of tokenization" · t=277 · [▶ 4:37](https://www.youtube.com/watch?v=q8cb1XL9sXA&t=277)

- `pi-q8cb1XL9sXA-02` — **Agentic tokens let AI agents spend cards while preserving chargeback rules** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: New "agentic tokens" are a payments-network standard that allows wallets (Stripe Link, Shop Pay, PayPal) to hand a safe, limited token to an AI agent, which then gives it to a merchant so the merchant sees the real consumer card and existing chargeback/adjudication flows remain intact. VGS reports provisioning millions of these agentic tokens per week and positions itself as a major provider, meaning the ecosystem is already scaling beyond prototypes. This preserves merchant-consumer relationship signals (upsells, loyalty) that earlier one-off workarounds broke.
  - anchor: "Agentic tokens that will allow a wallet" · t=1449 · [▶ 24:09](https://www.youtube.com/watch?v=q8cb1XL9sXA&t=1449)

- `pi-q8cb1XL9sXA-03` — **Large merchants need neutral vaults because cards churn and processors multiply** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: Merchants with large GMV typically use multiple payment processors (the guest cites ~3–5 for a $1B merchant), and cards change frequently—"about a third of all cards get turned over every single year." A neutral vault like VGS centralizes credentials, manages network tokens, and propagates updates to many processors so merchants avoid being locked into one processor and don't suffer declines when card numbers change. That brokerage role becomes more valuable as the number of processors and required token exchanges increases.
  - anchor: "about a third of all cards get turned over every single year" · t=467 · [▶ 7:47](https://www.youtube.com/watch?v=q8cb1XL9sXA&t=467)

- `pi-q8cb1XL9sXA-04` — **Wallets sometimes workaround missing integrations by issuing one‑time cards** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: When a wallet lacks a direct integration to a merchant (example: Stripe Link not connected to Walmart), wallets have bought items on consumers' behalf using one-time virtual cards and then charged the consumer afterward. The guest recounts Stripe purchasing chandeliers on his behalf and the downstream issue: banks and consumers see the payment as "Stripe," complicating disputes and chargebacks because the merchant shown on card statements isn't the store. That demonstrates how early agent commerce used pragmatic hacks that break trust and dispute flows.
  - anchor: "They purchased the chandeliers on my behalf" · t=1278 · [▶ 21:18](https://www.youtube.com/watch?v=q8cb1XL9sXA&t=1278)

- `pi-q8cb1XL9sXA-05` — **Delegated authority raises unresolved liability and verification questions** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: When an agent spends for you, networks must answer three checks: Is the card valid? Is the actor authorized (is the agent registered)? And did the agent act within the intended context/scope (e.g., price and dates)? The guest explains that agents must be registered with networks—"agent actually has to be registered with Visa or Mastercard or AMX"—but edge cases (hallucinated bookings, wrong dates, or disputed intent) create ambiguous liability and dispute scenarios the industry still needs to standardize.
  - anchor: "agent actually has to be registered with Visa or Mastercard or AMX" · t=1994 · [▶ 33:14](https://www.youtube.com/watch?v=q8cb1XL9sXA&t=1994)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
