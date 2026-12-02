# How I AI — Claude Code for creators: AI editing is here

_source: youtube · channel: How I AI · published: 2026-10-20_
_video: https://www.youtube.com/watch?v=UF08V1XIUmw_
_guests: Brooke J. Lacey_
_captured: 2026-12-02 (Path A) · digest run 20261202T0616-silent_

## Summary
Brooke J. Lacey demonstrates a Claude Code-based pipeline that automates short-form video editing end-to-end while running on local files. The throughline: combine existing command-line tools (FFmpeg, Whisper), face tracking, and an edit-as-text cut-list to reproduce creator-specific jump-cut timing, captions, and asset placement, then leverage your TikTok corpus and comment threads to generate new scripts and ad variants quickly.

## Insights extracted (5)

- `pi-UF08V1XIUmw-01` — **You can fully automate TikTok-ready edits locally with off-the-shelf tools** → theme [Generative media & multimodal production](../../themes/generative-media-and-multimodal.md)
  - detail: Lacey's Claude Code workflow runs on files that stay on her Mac and orchestrates FFmpeg, Whisper, Python and local scripts to produce vertical, captioned, jump-cut edits without uploading footage to an external editor. The pipeline does silence detection, word-level timing, face-tracking and renders final assets all from the machine's files, which matters because it preserves privacy, lowers friction, and lets a single command produce multiple aspect ratios and durations.
  - anchor: "FFmpeg, Whisper, Python, like it didn't upload the video" · t=457 · [▶ 7:37](https://www.youtube.com/watch?v=UF08V1XIUmw&t=457)

- `pi-UF08V1XIUmw-02` — **The edit itself is a text TSV 'cut list' that makes edits reproducible and variant-ready** → theme [Generative media & multimodal production](../../themes/generative-media-and-multimodal.md)
  - detail: Claude produces a TSV where each row is a start/end, shot size and label — Lacey calls it 'the whole edit' — and that text file is the project. Because the edit is encoded as text, the same source tape can be re-rendered into 15s/30s/60s and landscape/vertical variants programmatically, which converts manual timeline fiddling into auditable, repeatable commands.
  - anchor: "That file is the whole edit. So, the edit" · t=793 · [▶ 13:13](https://www.youtube.com/watch?v=UF08V1XIUmw&t=793)

- `pi-UF08V1XIUmw-03` — **Precise comedic jump cuts require combining silence detection, Whisper timing, and face tracking** → theme [Generative media & multimodal production](../../themes/generative-media-and-multimodal.md)
  - detail: Claude uses silence detection to find speaking regions, then sharpens cut points with Whisper’s word-level timings and ties each cut to per-frame face tracking to choose wide/mid/close crops. That combination finds the split-second endpoints of words and the exact facial expression beats that make a joke land — the core technical difference between a bland clip and a viral short.
  - anchor: "Word timing from Whisper sharpens each edge" · t=722 · [▶ 12:02](https://www.youtube.com/watch?v=UF08V1XIUmw&t=722)

- `pi-UF08V1XIUmw-04` — **Downloading your TikTok corpus + scraping comments lets Claude learn your style and generate new hooks** → theme [Generative media & multimodal production](../../themes/generative-media-and-multimodal.md)
  - detail: Lacey downloads her TikTok videos into Google Drive and has Claude read those files plus the logged-in TikTok comment threads to learn her cadence, recurring jokes, and which moments resonated. With that paired data Claude can both propose new content ideas derived from comments and produce scripts that match her timing and voice, turning passive engagement into a fed training signal for future short-form content.
  - anchor: "Here are all my Tik Tok videos in a Google Drive" · t=1231 · [▶ 20:31](https://www.youtube.com/watch?v=UF08V1XIUmw&t=1231)

- `pi-UF08V1XIUmw-05` — **Captions, cards and app-screen overlays are placed contextually and held word-by-word for readability** → theme [Generative media & multimodal production](../../themes/generative-media-and-multimodal.md)
  - detail: The system renders captions 'one word at a time' and holds each word until the next arrives, auto-generates cards placed on the real empty wall beside the subject, and inserts app screenshots at cut points that mention the app. Those small, deliberate UI/UX choices (word-hold captions, card sizing to wall space, context-aware screens) materially improve clarity and viewer comprehension — especially on mobile where timing and legibility determine engagement.
  - anchor: "captions one word at a time" · t=874 · [▶ 14:34](https://www.youtube.com/watch?v=UF08V1XIUmw&t=874)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
