# AI-era cybersecurity & autonomous defense

_status: live theme — how agentic attackers change cyber defense — offensive AI run by defenders, continuous AI red teaming, machine-speed automated response_
_slug: ai-cybersecurity-and-autonomous-defense_
_updated: 2026-12-12 · 21 insights from 8 episodes_

## The throughline
(synthesis) Agentic attackers move like coordinated swarms, many parallel actions at machine speed, so periodic human pentests and alert triage no longer describe real exposure. Armadin's answer (a16z) is to run offensive AI continuously against your own network, keep the resulting attacker-view metadata as a live twin for monitoring, and close each proven exploit path automatically with compensating controls, because humans in the response loop are too slow.

## Insights

### Defenders must build AI offensive capability to find real risk
Armadin's core claim is that the only way to know whether networks will withstand agentic attacks is for the good guys to run offensive AI against them. They train models and human red teamers to launch automated, realistic attacks so defenders see attacker behavior and can harden systems proactively; evidence: Armadin reports over 90 zero-days found in production at large customers since January 2026. This matters because traditional, passive hygiene scans miss exploitable end-to-end attack paths that only an active offensive approach will reveal.
— a16z · 2026-10-07 · guest: — · [▶ 3:30](https://www.youtube.com/watch?v=cJsHel27Z6M&t=210) · `pi-cJsHel27Z6M-01`

### AI attacks behave like fast, coordinated drone swarms—not human intrusions
AI agents move and scale differently from human attackers: they can execute many parallel actions, revisit targets, and rapidly explore many attack paths, producing a different lateral-movement pattern than humans. The speaker notes AI can do in microseconds what would take dozens of humans, making attacks far more comprehensive and faster; the implication is that attackers of low technical skill will appear far more capable, and attribution becomes harder. Defenders therefore cannot rely on slow, human-in-the-loop responses.
— a16z · 2026-10-07 · guest: — · [▶ 5:10](https://www.youtube.com/watch?v=cJsHel27Z6M&t=310) · `pi-cJsHel27Z6M-02`

### Continuous 'hyperattacks' create an attacker-view metadata twin for monitoring
Armadin runs frequent, high-velocity agent swarms called hyperattacks to map every service, route, and asset and capture terabytes of metadata that represent an attacker's view of the network. That metadata functions as a heartbeat: by polling for changes (new machines, updated services, new CVEs) they retest only when the attack surface shifts, allowing cheap, continuous validation of whether a vulnerability is actually exploitable. This both reduces false positives from static scans and enables prioritized, time-sensitive remediation.
— a16z · 2026-10-07 · guest: — · [▶ 11:40](https://www.youtube.com/watch?v=cJsHel27Z6M&t=700) · `pi-cJsHel27Z6M-03`

### Autonomous, immediate response (blue) is required—humans are too slow
Finding exploitable risk isn't enough; defenders need an automated 'armadin blue' that translates exploitable-risk findings into compensating controls (via EDR, firewalls, etc.) at machine speed. The guest argues that detecting and then waiting for a human to remediate is untenable because AI attacks move too fast, so first-generation autonomous controls will be blunt but necessary tourniquets to prevent intrusion. Armadin is already partnering with platform vendors (e.g., CrowdStrike, Palo Alto) to integrate this fast defensive layer.
— a16z · 2026-10-07 · guest: — · [▶ 18:51](https://www.youtube.com/watch?v=cJsHel27Z6M&t=1131) · `pi-cJsHel27Z6M-04`

### AI-driven red teaming will supplant traditional pentesting
Traditional pentesting is largely a hygiene scan that lists known issues and produces noisy results; by contrast, Armadin's black-box AI-driven approach verifies exploits end-to-end—obtaining remote code execution or data exfiltration—to eliminate false positives. The speaker cites over 90 zero-days discovered from the outside in major enterprise environments, arguing AI agents find logic flaws in custom apps and exhaust routes continuously in ways static scanners cannot. As AI reduces human cost, continuous red-teaming becomes the practical replacement for episodic pentests.
— a16z · 2026-10-07 · guest: — · [▶ 15:33](https://www.youtube.com/watch?v=cJsHel27Z6M&t=933) · `pi-cJsHel27Z6M-05`

### Cyber offense is scaling with AI while defense stays human-paced
Citing Dylan Patel's essay, the panel says we're in cybersecurity's 'January 2020': AI agents can probe many vulnerabilities in parallel at scale, while defenders still patch one at a time with humans in the loop. As a data point, Anthropic says it found and fixed 18,000 security issues in its own code using its own AI, and Dario called that typical across the industry. Emad's advice is to plan for critical digital systems going offline, and to treat cybersecurity as possibly the biggest business opportunity of the moment. Alex cautioned that the industry sells by scaring customers.
— Peter H. Diamandis · 2026-12-02 · guest: — · [▶ 4:32](https://www.youtube.com/watch?v=UtD5n3J_ZNU&t=272) · `pi-UtD5n3J_ZNU-01`

### AI may be breaking all cryptography, not just pre-quantum schemes
The official story is that the NSA told everyone to move to post-quantum cryptography after Anthropic disclosed new attack vectors. Alex Wissner-Gross reads more into the sequence of events. Anthropic announced a post-quantum vulnerability, then NIST and the hyperscalers pushed migration, then rumors spread that RSA and elliptic-curve exploits exist but the NSA told labs to sit on them. His conclusion is that cryptography in general is 'cooked,' because any system premised on a math problem being hard is a bad bet when AI is rapidly solving math. He cites Claude reverse-engineering how a favored elliptic-curve magic number was chosen; it turned out to be essentially a timestamp.
— Peter H. Diamandis · 2026-12-05 · guest: David Friedberg (Ohalo) · [▶ 44:55](https://www.youtube.com/watch?v=dI43PgZ-e2g&t=2695) · `pi-dI43PgZ-e2g-01`

### A rumored P=BQP proof would make quantum computers nearly useless
Friedberg relays a claim that what OpenAI disclosed to the NSA was a proof that P = BQP. That would mean classical computers can solve whatever quantum computers can in polynomial time, including running Shor's factoring algorithm. Anything that relies on factoring large numbers as a security gate would then become crackable once the compute cost comes down. Alex adds that quantum computing has been 'one disappointment after another.' Its original killer app, simulating biochemistry, was instead won by purely classical AI with AlphaFold. The irony is that 'post-quantum' cryptography could really just be pre-quantum.
— Peter H. Diamandis · 2026-12-05 · guest: David Friedberg (Ohalo) · [▶ 1:03:56](https://www.youtube.com/watch?v=dI43PgZ-e2g&t=3836) · `pi-dI43PgZ-e2g-02`

### Codebreaking power has shifted from governments to private AI labs
For 80 years, from Britain's effort against the Enigma cipher onward, building and cracking codes was a government domain. The NSA absorbed thousands of math PhDs to do it. Now private frontier labs using private resources are making breakthroughs that leapfrog state capacity. Alex argues this is something the US and Chinese governments now share: technological surprise is no longer coming from a rival like the Soviets after Sputnik, but 'from inside the house.' That helps explain why governments are so activated and why the panel expects states to try to treat data centers as controllable utilities.
— Peter H. Diamandis · 2026-12-05 · guest: David Friedberg (Ohalo) · [▶ 58:44](https://www.youtube.com/watch?v=dI43PgZ-e2g&t=3524) · `pi-dI43PgZ-e2g-03`

### AI made exploits cheap; defense is still human-speed
Several things went wrong within six days: an Outlook outage, a record 4-hour FAA nationwide ground stop, bank disruptions, and an Optimizely flaw that injected malicious JavaScript into 178 sites including CNN, Zoom and HSBC. The hosts say these weren't a coordinated campaign. Alex's framing is that aging infrastructure now faces AI that makes finding vulnerabilities 'too cheap to meter.' Salim sharpens the point: offense now uses autonomous agents hitting many holes in parallel, while defenders still patch 'one port at a time.' Dave flags a second risk: vibe-coded 'vaporware' that looks competent to buyers like the FAA. The upside is a big opportunity for anyone who walks into mid-sized companies offering AI-driven security and modernization.
— Peter H. Diamandis · 2026-11-21 · guest: — · [▶ 41:47](https://www.youtube.com/watch?v=iA2gdwTWJ_E&t=2507) · `pi-iA2gdwTWJ_E-03`
— also: Peter H. Diamandis · 2026-11-21 · guest: — · [▶ 46:05](https://www.youtube.com/watch?v=SMDmpHAWAck&t=2765) · `pi-SMDmpHAWAck-03` (corroboration; re-cut of the same live episode; names the 178 hit orgs incl. IKEA and the bank/legacy-data modernization pitch)

### Encryption is the canary for the machine-time versus human-time mismatch
Today's cryptography was never proven secure. It rests on the limits of human intelligence: we simply haven't figured out how to crack it. A superintelligent model could wreck the current system before provably secure replacements are deployed. Altman expects the government to dictate the order and rules of that rollout. He suspects many such cases exist, where machines work in machine time while people must still respond at people time.
— a16z · 2026-12-06 · guest: Sam Altman (OpenAI) · [▶ 11:45](https://www.youtube.com/watch?v=oXqDllZfe5g&t=705) · `pi-oXqDllZfe5g-03`

### Fraudsters run sophisticated commercial operations on top of your app
The worst abusers weren't individuals but 'criminal enterprises': one ran a Roblox and Fortnite map studio by looping trials and tunneling into ChatPRD's coding agent; another wrapped the app in a proxy and resold access by the hour; another installed a 'monster' custom MCP that turned ChatPRD into a 24/7 worker. Vo found the same actors rotating reverse proxies across top-10 AI products, and they even used ChatPRD to write PRDs on how to scam ChatPRD. These users mix techniques to stay under per-account thresholds, and zero-retention privacy policies make signal hard to find.
— How I AI · 2026-11-18 · guest: — · [▶ 11:35](https://www.youtube.com/watch?v=ZDpP7JXPlhc&t=695) · `pi-ZDpP7JXPlhc-02` · _(inferred fit)_

### Every effective fraud fix also hurts the legitimate business
The blunt instruments work: blocking whole countries via firewall dropped fraud significantly, and turning off Opus in some countries made token theft stop entirely. But each one cuts off real users and sales pipeline, forcing a rethink of go-to-market and international strategy. Vo argues being a solo founder with no board lets her make these calls openly, and her husband wondered how many VC-funded startups are reporting token fraud as growth.
— How I AI · 2026-11-18 · guest: — · [▶ 6:34](https://www.youtube.com/watch?v=ZDpP7JXPlhc&t=394) · `pi-ZDpP7JXPlhc-03` · _(inferred fit)_

### Core technical defenses: gateway, allowlisted models, live spend caps
Route calls through an AI gateway (she uses Vercel's) that restricts which models can be called, so attackers can't swap in pricier ones, and monitor spend hourly or live with hard caps per account and org — her big mistake was not realizing how fast costs pile up. Layer Stripe Radar (she uses Codex to write complex rules, and fingerprints cards reused across trials), Vercel BotID to prove requests come from your actual app, firewall/VPN/IP blocks, auth-provider bot protection (off by default), and blocking tunneled custom MCP hosts.
— How I AI · 2026-11-18 · guest: — · [▶ 23:15](https://www.youtube.com/watch?v=ZDpP7JXPlhc&t=1395) · `pi-ZDpP7JXPlhc-04` · _(inferred fit)_

### Cheap AI classifiers make automated fraud triage affordable
When a chat's metadata crosses an abuse threshold, a zero-data-retention loop using a cheap OpenAI model categorizes it (real customer, trial abuse, promo abuse, card fraud, resale, agent farming), then auto-bans or silently downgrades the user to a cheap model like GLM. An hourly agent reviews new signups and odd threads, and the AI support desk gets fraud playbooks but must never be able to unban or issue promo codes, since attackers will target it. Every new incident gets fed back into rules and agents.
— How I AI · 2026-11-18 · guest: — · [▶ 31:36](https://www.youtube.com/watch?v=ZDpP7JXPlhc&t=1896) · `pi-ZDpP7JXPlhc-05` · _(inferred fit)_

### Open-source models now let ordinary attackers breach companies in 20 minutes
Earlier warnings, such as the Mitos vulnerability-finding model and an accidental incident involving OpenAI, were theoretical. In Black October they became real because open-source models caught up to frontier offensive capability in months rather than the expected year. An unsophisticated attacker can now find a bug as mundane as an API mistake and run a full intrusion that used to take elite attackers weeks or months. Startups holding AI API keys are prime targets: Wiz tracked AI development platforms attacked that month, a list that grew from 9 to 15. Ammy argues offense is nearly the only domain where AI already beats humans, citing a kernel-driver zero-day attack that would once have been rare and now happens daily.
— a16z · 2026-11-15 · guest: Ammy (Wiz) · [▶ 4:53](https://www.youtube.com/watch?v=PbD9pVXxsYM&t=293) · `pi-PbD9pVXxsYM-01`

### Patching can't keep pace, so new companies must design for auto-patching
AI has collapsed the time to turn a vulnerability into an exploit, while time-to-patch has actually risen over 20-25 years. In the PHP-to-shell case, nearly all Wiz customers ran PHP and about 50% patched within 2-3 days. But PHP runs roughly 70% of the internet, the bug leaked before the coordinated fix was ready, and older PHP versions get no patch at all, so this one vulnerability will take years to resolve. Ammy sees no realistic auto-patch path for legacy firms. New companies, however, can build a fully agentic pipeline (automated dev, testing, CI/CD, DevOps) so that 'patch this' executes end to end.
— a16z · 2026-11-15 · guest: Ammy (Wiz) · [▶ 8:14](https://www.youtube.com/watch?v=PbD9pVXxsYM&t=494) · `pi-PbD9pVXxsYM-02`

### The new engineering challenge is cost-efficient pipelines across many AI models
Each model and each cyber-specific variant differs in capability, speed and cost, so an independent company has to keep testing all of them and combine the best. Wiz's blue agent, which investigates attacks, can't afford the most advanced model on every event. Instead it starts with deterministic detection, escalates to a cheap model, then a stronger one, and only asks the top model for a final verdict before alerting a customer. Ammy says this kind of layered design, not 'AI makes building easy,' decides whether an AI service makes or loses money at scale.
— a16z · 2026-11-15 · guest: Ammy (Wiz) · [▶ 16:22](https://www.youtube.com/watch?v=PbD9pVXxsYM&t=982) · `pi-PbD9pVXxsYM-03`

### Mass code scanning is a budget sink; scan external exposure first
After Mitos, companies rushed to scan all their code. One pass might waste about $5 million, then a new model version arrives and they do it again; some customers now spend tens of millions. Ammy argues the more urgent priority is the unauthenticated, internet-exposed attack surface, because that is where attackers actually get in. His example was an incident two days earlier in which a key hardcoded in a mobile app exposed many people's data. Wiz's red pipeline runs a few minutes of cheap analysis on each of a million endpoints, then spends up to 10 hours attacking critical apps, and routes too-expensive-to-fix findings to the blue agent as detections.
— a16z · 2026-11-15 · guest: Ammy (Wiz) · [▶ 28:06](https://www.youtube.com/watch?v=PbD9pVXxsYM&t=1686) · `pi-PbD9pVXxsYM-04`

### Security is no longer static: attack yourself continuously with latest models
Every new model gives attackers new capabilities, so an app that was secure yesterday may not be today. Ammy's analogy is a key hidden under the mat: it counts as secure until attackers gain weekly 'superpowers' that let them open the door. Because the bar keeps rising, the only way to find problems first is to keep attacking your own environment with the newest models. That is the purpose of Wiz's red agent, which he calls one of the company's fastest-growing features. He says most of the industry still isn't doing this.
— a16z · 2026-11-15 · guest: Ammy (Wiz) · [▶ 23:39](https://www.youtube.com/watch?v=PbD9pVXxsYM&t=1419) · `pi-PbD9pVXxsYM-05`

### Secure architecture matters more than bigger security budgets
Ammy compares the situation to elite burglars who may come through the roof: no tool you can buy makes you safe. He tells builders to assume a nation-state attacker. That means isolation, sandboxes, and network, process and image lockdown, and not trusting Kubernetes containers, since Linux zero-days mean 'anyone can get out of a container.' He adds that most security-team time goes to compliance and reports, such as classic CSPM configuration checklists. Teams should drop that work and focus on attacking themselves, building guardrails, and being ready to respond in minutes.
— a16z · 2026-11-15 · guest: Ammy (Wiz) · [▶ 34:54](https://www.youtube.com/watch?v=PbD9pVXxsYM&t=2094) · `pi-PbD9pVXxsYM-06`

## Related themes
- [Agent engineering & production infra](agent-engineering-patterns.md) — securing one's own agents (permissions, sandboxes, trusted delegation)

## Source episodes
- [a16z — Sam Altman on Why The Future is Getting Harder to Predict (2026-12-06)](../episodes/2026/2026-12-06--a16z--sam-altman-on-why-the-future-is-getting-harder-to.md)
- [Peter H. Diamandis — SpaceX Catches Starship, Anthropic’s $72M Average Employee, and One Hack Hits 178 Sites (2026-11-21)](../episodes/2026/2026-11-21--diamandis--spacex-catches-starship-anthropic-s-72m-average-em.md)
- [a16z — Building Cyber Defense for the Agentic Era (2026-12-02)](../episodes/2026/2026-10-07--a16z--building-cyber-defense-for-the-agentic-era.md)
- [Peter H. Diamandis — Cybersecurity’s COVID Moment, Dario’s 90-Day Pause, & Models Too Powerful to Release | #318 (2026-12-02)](../episodes/2026/2026-12-02--diamandis--cybersecurity-s-covid-moment-dario-s-90-day-pause.md)
- [Peter H. Diamandis — The Post-Encryption Era, Bitcoin Falls to $50K, Bernie's Superintelligence Ban ft David Friedberg (2026-12-05)](../episodes/2026/2026-12-05--diamandis--the-post-encryption-era-bitcoin-falls-to-50k-berni.md)
- [Peter H. Diamandis — Anthropic’s $72M Average Employee, SpaceX Catches Starship, and One Hack Hits 178 Sites | LIVE (2026-11-21)](../episodes/2026/2026-11-21--diamandis--anthropic-s-72m-average-employee-spacex-catches-st.md)
- [How I AI — How I fight token fraud as an AI founder (2026-11-18)](../episodes/2026/2026-11-18--howiai--how-i-fight-token-fraud-as-an-ai-founder.md)
- [a16z — Cyberattacks Used to Take Months. AI Can Do It in Minutes. (2026-11-15)](../episodes/2026/2026-11-15--a16z--cyberattacks-used-to-take-months-ai-can-do-it-in-m.md)
