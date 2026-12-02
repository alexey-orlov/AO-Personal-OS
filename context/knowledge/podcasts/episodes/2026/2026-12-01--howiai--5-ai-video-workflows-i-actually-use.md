# How I AI — 5 AI video workflows I actually use

_source: youtube · channel: How I AI · published: 2026-12-01_
_video: https://www.youtube.com/watch?v=7DID1W1d7Pc_
_guests: —_
_captured: 2026-12-02 (Path A) · digest run 20261202T0519-catchup_

## Summary
The presenter demonstrates five practical AI-driven video workflows she uses to turn existing content, product updates, and writing into high-quality short and long-form videos. The throughline is that modern multimodal models and toolchains (Gemini 4 Neon, Opus, Claude, Hyperframe, Fable, ElevenLabs, etc.) can automate editing, animation, voice, and retouching end-to-end, drastically lowering the time and skill required to publish polished video at scale.

## Insights extracted (4)

- `pi-7DID1W1d7Pc-01` — **Multimodal models can auto-edit long-form into punchy vertical shorts** → theme [Generative media & multimodal production](../../themes/generative-media-and-multimodal.md)
  - detail: She routinely records long-form podcast episodes and sends the raw audio/video to a multimodal model (migrating from Astro -> Opus -> Gemini 4 Neon) which reads the transcript and waveform, finds the 'funny hooks', and assembles punch-in vertical shorts with timing, zooms, bleeps and overlays. The process is largely one-shot prompting in tools like Antigravity and Riverside integrations, and it replaces manual CapCut-style editing so creators can produce high-leverage Shorts/TikToks with far less labor. That matters because distribution alpha on short-form platforms is large and this workflow cuts friction for founder- or employee-led video.
  - anchor: "cutting it into a funny vertical short" · t=168 · [▶ 2:48](https://www.youtube.com/watch?v=7DID1W1d7Pc&t=168)

- `pi-7DID1W1d7Pc-02` — **You can auto-generate branded product launch videos from repo data** → theme [Generative media & multimodal production](../../themes/generative-media-and-multimodal.md)
  - detail: At ChartHop she built a skill that reads the changelog and repo, identifies features worth highlighting, generates real-looking screenshots from actual components, and auto-assembles a product video: Claude drafts lyrics, Suno produces punk-pop tracks, and Hyperframe times animations to the music. The system runs end-to-end (she only picks between song options) and produces a newsletter-ready video that matches brand styling, saving the manual work of storyboarding, screenshots, and timing. This shows that code + changelog can be a direct source of polished marketing assets.
  - anchor: "it looks at past editions, it looks at our change log" · t=721 · [▶ 12:01](https://www.youtube.com/watch?v=7DID1W1d7Pc&t=721)

- `pi-7DID1W1d7Pc-03` — **Blog posts can be converted into weekly animated 'pixel' podcasts** → theme [Generative media & multimodal production](../../themes/generative-media-and-multimodal.md)
  - detail: She created a pipeline that turns Zach's hand-written blog posts into animated episodes: bookmarks feed a Grok bot, Claude creates scripts, voices are cloned with ElevenLabs, Fable animates branded 'invader bots', and Hyperframe assembles scenes and thumbnails in Figma. The end-to-end flow (about 30 minutes per piece) publishes to YouTube/Spotify and also auto-extracts section shorts, enabling a small team to scale a multi-episode, highly-branded video podcast from existing writing. The result is repeatable, on-brand content that increases reach without multiplying production headcount.
  - anchor: "I built a skill that can essentially take this blog post" · t=1224 · [▶ 20:24](https://www.youtube.com/watch?v=7DID1W1d7Pc&t=1224)

- `pi-7DID1W1d7Pc-04` — **Face-specific retouching and custom beauty filters are now practical** → theme [Generative media & multimodal production](../../themes/generative-media-and-multimodal.md)
  - detail: She experimented with Fable/Astra to build a personal beauty-retouch pipeline that finds a target face, builds a skin mask, smooths tone, and applies stable edits across frames — even isolating edits to a single person's face in multi-person footage. She used it to remove a mascara smudge and to experiment with eyebrow/skin 'bench' comparisons; the edits avoid expensive re-shoots and let creators apply bespoke, per-person fixes or stylized filters. This is significant because it enables micro-edits and personalized filters at scale, changing when you'd opt to re-record versus post-edit.
  - anchor: "it finds a face, builds a skin mask" · t=1689 · [▶ 28:09](https://www.youtube.com/watch?v=7DID1W1d7Pc&t=1689)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
