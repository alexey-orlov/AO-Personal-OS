---
name: usecase-video
description: Make a short narrated presales video (2:10 to 2:40, 1080p MP4 with subtitles) for one AI-agent use case of the Agentic Engineering Jumpstart for Physical Products. It opens on a SoftServe title (program as series, use case, a tag for the team whose work it is, robot photo), then a mosaic of the physical products the program serves with the deck's challenge the case answers, the status quo told for any maker, and a brief animated flow of inputs → agent → outputs. An explicit example follows, with a simulated session in a desktop agent app (drawn after the Claude Code desktop app, no vendor named) where the request is typed, the tools run and each file the agent opens shows in its pane, ending in a report. The estimated before and after leads into the close: the program on the deck's four-colour workflow with the case lit, then "Interested? Learn more", with an AI voice-over, a quiet music bed and video-native camera motion. Built by the OneDrive video kit from one data file per use case. Use on /usecase-video <use case>, "make a video for the <use case> use case", "animate this use case", "demo video for <row> from the explainer", "same video for another use case", "видео по юзкейсу", "анимация юзкейса для пресейла".
disable-model-invocation: false
user-invocable: true
---

# Use-case video

The kit holds the procedure, the rules and the builder, one home each. Read them before writing anything:

- Kit: OneDrive `Projects/Jumpstart for scientists/Current offerings/video-build/`.
  Local path: `~/Library/CloudStorage/OneDrive-SoftServe,Inc/Projects/Jumpstart for scientists/Current offerings/video-build/`.
  - `TAILORING.md`: the twelve steps and the rules. Follow it step by step.
  - `README.md`: how the builder works, the commands, the timing model, voice and music.
  - `PROVENANCE.md`: sources and licences. Add every new clip, track and figure to it.
  - `usecases/prototype-car-fault/spec.json`: the worked example to copy.
- Use cases: the R&D explainer's Agent use cases tab (`AI Jumpstart for Hardware & Embedded R&D/Explainer/`), evidence in `Explainer/research/agent-cases/`.
- Runtime: `~/.local/share/usecase-video/`, installed by the kit's `setup.sh`, never in OneDrive or this repo.
- Output: the offering's `Use-case videos/` folder (MP4 + SRT); work files and QA stills in `~/.local/share/usecase-video/work/<slug>/`.

Hard limits, whatever the use case:
- Build the scenario on the use case's own references: the companies' stories, product pages, articles and demo videos linked from its source row. Mirror what triggers the work, the data sources and formats, the questions engineers ask, and the output (TAILORING step 1).
- Realism is part of the value: every data source, the request, the hypotheses and the output look like the real thing, and a viewer who knows nothing about the domain can follow it (TAILORING, "Realism is part of the value").
- The video is about the viewer's problem: it opens on the deck's challenge in the deck's words, every line tells the viewer something new, and our program is named once, in the closing, as the frame for the ask (TAILORING, structure and step 3).
- Anything the deck also shows (the challenges, the four workflows) is drawn from the deck kit's own data, pictograms and colours at render time, never redrawn.
- No other company's name or case on screen or in the voice: a figure from the references becomes our estimate, labelled "Estimate", with its basis in `PROVENANCE.md`. The AI vendor and model aren't named either, since a client may run another.
- Synthetic demo data only, made consistent as a set. No customer mark on screen. The demo keeps its "Simulated session · synthetic data" tag, and the closing footnote says the voice is AI-generated (OpenAI's terms).
- Ask Alex before any download (each file's name, source page and size). Stock comes from Pexels or Pixabay only. Keep trimmed copies in the kit's `media/`.
- The voice reads the OpenAI key from Keychain (`OPENAI_API_KEY`); never ask for the key in chat. To store it, give him the `read -rs` line from the kit README.
- The render log's flicker check must read "none" before delivery.
- Look at every QA still, then run a fresh-context cold read (Opus) of the stills and the script before delivery; fix what it finds in place.
- Run commands one per Bash call. The kit's paths contain spaces and a comma, so quote them.
- After delivery, send the MP4 to Alex and fold the result into the offering's wiki page through `context-update`.
