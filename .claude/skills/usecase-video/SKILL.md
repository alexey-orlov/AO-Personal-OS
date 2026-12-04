---
name: usecase-video
description: Make a short narrated presales video (2:10 to 2:40, 1080p MP4 with subtitles) for one AI-agent use case of the Agentic Engineering Jumpstart for Physical Products, as one more episode of the series. Every video shares the same intro, lead-ins and outro from the kit's series template. It opens on a SoftServe title (program as series, use case, a tag for the team whose work it is, robot photo), then a mosaic of physical products with the deck's challenge the case answers, the status quo told for any maker, and a brief animated flow of inputs → agent → outputs. An explicit example follows, with a simulated session in a desktop agent app (drawn after the Claude Code desktop app, no vendor named) where the request is typed, the tools run and each file the agent opens shows in its pane, ending in a report. The estimated before and after leads into the close: the program on the deck's four-colour workflow with the case lit, then "Interested? Learn more". AI voice-over, a quiet music bed, video-native camera motion. Built by the OneDrive video kit: a case is one data file. Use on /usecase-video <use case>, "make a video for the <use case> use case", "animate this use case", "demo video for <row> from the explainer", "same video for another use case", "next video in the series", "видео по юзкейсу", "анимация юзкейса для пресейла".
disable-model-invocation: false
user-invocable: true
---

# Use-case video

The kit holds the procedure, the rules and the builder, one home each. Kit: OneDrive
`Projects/Jumpstart for scientists/Current offerings/video-build/` (local:
`~/Library/CloudStorage/OneDrive-SoftServe,Inc/Projects/Jumpstart for scientists/Current offerings/video-build/`).

Load as you go, not up front:
1. `TAILORING.md`, the entry card: what the series fixes, what a case gives, the loop.
2. Then one step card at a time, `steps/1-brief.md` to `steps/5-build.md`, each when you reach its step.
3. A review brief in `reviews/` when a step sends one (`domain-review.md` at step 3,
   `cold-read.md` at step 5).
4. `README.md` only for builder questions; `DECISIONS.md` only when a rule's reason matters.

The worked example to copy is `usecases/prototype-car-fault/` (its `spec.json` is the case file).
Use cases come from the R&D explainer's Agent use cases tab (`AI Jumpstart for Hardware &
Embedded R&D/Explainer/`). The runtime lives in `~/.local/share/usecase-video/` (installed by
the kit's `setup.sh`), never in OneDrive or this repo. Videos go to the offering's
`Use-case videos/<folder>/`: the account whose deck a video is made for (`Maximo/`, `Semtech/`), or
`Universal/`, set by the case's `folder` field (Alex, 2026-12-03).

Hard limits, whatever the use case:
- Spend as `TAILORING.md` sets it: judgment at high effort, the rest lower, never max, with
  `effort` set in every `Agent` call; the domain review runs on text before any voice.
- The series template (`series/physical-products/series.json`) is the same for every video: the
  intro, the lead-ins, the closing and its lines, the voice and the music. Never edit it for one
  case; only on Alex's word, and then the earlier videos are re-rendered.
- `render.mjs` runs `check.mjs` first and stops on its errors. Fix the case file; never pass
  `--no-check` for a delivery.
- Build the scenario on the use case's own references (step 1). Realism is part of the value
  (step 3).
- No other company's name or case, and no AI vendor, model or tool, on screen or in the voice. A
  figure from the references becomes our estimate.
- Synthetic demo data only, consistent as a set, and no customer mark on screen.
- Ask Alex once per video, before any download, giving each file's name, source page and size.
  Stock comes from Pexels or Pixabay only. That is the only question unless the brief leaves a
  real choice.
- The voice reads the OpenAI key from Keychain (`OPENAI_API_KEY`); never ask for the key in chat.
- Before delivery: look at the case's stills, run the cold read (`reviews/cold-read.md`, case
  scenes only), and check that the flicker check reads "none".
- Run commands one per Bash call, with the kit's paths quoted, and run the full render in the
  background.
- After delivery, send the small copy to Alex and fold the result into the offering's wiki page
  through `context-update`.
