---
name: usecase-video
description: Make a short narrated presales video (about two minutes, 1080p MP4 with subtitles) for one AI-agent use case SoftServe pitches to a client. It opens on a SoftServe title, shows the manual status quo over stock footage, then one animated flow of inputs → agent → outputs with a preview of each artifact. A simulated Claude Code session follows, where the request is typed, the files and tools the agent opens appear as cards, and its answer and report close it. It ends on before and after on the buyer's own measure and a SoftServe closing, with an AI voice-over and a quiet music bed. Built by the OneDrive video kit from one data file per use case. Use on /usecase-video <use case>, "make a video for the <use case> use case", "animate this use case", "demo video for <row> from the explainer", "same video for another use case", "видео по юзкейсу", "анимация юзкейса для пресейла".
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
- Synthetic demo data only, made consistent as a set. No customer mark on screen. The demo keeps its "Simulated session · synthetic data" tag, and the closing footnote says the voice is AI-generated (OpenAI's terms).
- Ask Alex before any download (each file's name, source page and size). Stock comes from Pexels or Pixabay only. Keep trimmed copies in the kit's `media/`.
- The voice reads the OpenAI key from Keychain (`OPENAI_API_KEY`); never ask for the key in chat. To store it, give him the `read -rs` line from the kit README.
- Look at every QA still, then run a fresh-context cold read (Opus) of the stills and the script before delivery; fix what it finds in place.
- Run commands one per Bash call. The kit's paths contain spaces and a comma, so quote them.
- After delivery, send the MP4 to Alex and fold the result into the offering's wiki page through `context-update`.
