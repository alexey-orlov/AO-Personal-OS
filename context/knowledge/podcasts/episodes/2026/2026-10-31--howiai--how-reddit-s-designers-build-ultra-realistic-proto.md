# How I AI — How Reddit’s designers build ultra-realistic prototypes with Figma + Cursor

_source: youtube · channel: How I AI · published: 2026-10-31_
_video: https://www.youtube.com/watch?v=zF-J3rMbzZw_
_guests: Blair (Reddit)_
_captured: 2026-12-02 (Path A) · digest run 20261202T0607-silent_

## Summary
Reddit built an internal prototyping harness (Reddit Proto) that combines a design-system-backed scaffold, live production data, and Cursor-powered code generation to produce high-fidelity, deployable prototypes from Figma. The system lowers technical barriers for designers, makes prototypes feel real to leadership, and creates a mapped pipeline (MCP) that translates design tokens and components into production-shaped code and PRs to speed validation and alignment.

## Insights extracted (4)

- `pi-zF-J3rMbzZw-01` — **Prototypes render live production data, not just mocked JSON** → theme [Vibe Coding & Non-Technical Builders](../../themes/vibe-coding-and-non-technical-builders.md)
  - detail: Reddit Proto lets designers log in and render signed-in Reddit data inside prototypes so interactions (like search typeahead) show real results. That flow feeds results through ranking (an LLM in their example) and surfaces authentic, personalized behavior, which prevents leadership from dismissing mock examples as irrelevant and speeds meaningful validation of features. The practical effect is fewer false rejections and much faster iteration compared with static mocked datasets.
  - anchor: "you can then use signed in data and so" · t=356 · [▶ 5:56](https://www.youtube.com/watch?v=zF-J3rMbzZw&t=356)

- `pi-zF-J3rMbzZw-02` — **Designers can scaffold working apps without Git or local setup** → theme [Vibe Coding & Non-Technical Builders](../../themes/vibe-coding-and-non-technical-builders.md)
  - detail: The team built a desktop 'launchpad' that scaffolds a new project—cloning repos, creating a vibe-coded starting point, and wiring the design system—so designers and PMs can start working without knowing branches or running local environments. The scaffold also exposes configurable feature toggles, device and persona views, and deploys prototypes to internal infra (Kubernetes/internal Vercel), lowering friction and enabling broader, faster prototyping across the org. This reduces setup delays and democratizes prototyping to non-engineers.
  - anchor: "I don't have to think about like am I cloning the repo" · t=271 · [▶ 4:31](https://www.youtube.com/watch?v=zF-J3rMbzZw&t=271)

- `pi-zF-J3rMbzZw-03` — **Prototype annotations convert to specific repo code edits** → theme [Vibe Coding & Non-Technical Builders](../../themes/vibe-coding-and-non-technical-builders.md)
  - detail: When a designer annotates a surface in the live prototype, that annotation can be sent to Cursor which writes files and applies targeted edits at the identified component location in the repo. The system uses the annotation plus component/context to generate narrowly scoped changes (e.g., add real type-aheads, change typography) with minimal training, turning feedback into executable code and dramatically shortening the feedback-to-build loop. They demonstrated this by annotating search behavior and having Cursor 'vibe code' the feature on the spot.
  - anchor: "And then I sent that to Cursor and it vibe coded it" · t=397 · [▶ 6:37](https://www.youtube.com/watch?v=zF-J3rMbzZw&t=397)

- `pi-zF-J3rMbzZw-04` — **A mapped MCP translates Figma tokens to production-ready code** → theme [Vibe Coding & Non-Technical Builders](../../themes/vibe-coding-and-non-technical-builders.md)
  - detail: Reddit built an MCP (mapping/control plane) that connects Figma tokens/components to their production counterparts across platforms and repos, incorporating CI and engineer feedback into the map. By traversing that map the system constrains LLM/code generation to known tokens and components, producing code that aligns closely with prod (written to a sibling repo and submitted as draft PRs). This reduces hallucination, makes prototype code reliable, and creates a clearer path from prototype to production.
  - anchor: "we read prod and we mapped the two" · t=1105 · [▶ 18:25](https://www.youtube.com/watch?v=zF-J3rMbzZw&t=1105)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
