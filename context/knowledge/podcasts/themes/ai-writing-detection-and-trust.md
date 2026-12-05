# AI writing: detection, trust & slop

_status: live theme — how AI-written text is detected, how readers react to it, and what counts as slop_
_slug: ai-writing-detection-and-trust_
_updated: 2026-12-05 · 9 insights from 2 episodes_

## The throughline
(synthesis) AI text is still detectable, and getting more so: Pangram (a16z) argues detection only becomes usable near a one-in-10,000 false-positive rate, needs training on every genre of text and pre-ChatGPT human data, and finds that RL-tuned frontier models leave diffuse, distinctive fingerprints rather than converging on human style. The reader side matches: The Atlantic and Hard Fork (Every) report that disclosed AI authorship tanks audience approval, so visible human effort becomes the product, and Pangram defines slop as AI used to push effort onto other people.

## Insights

### Detection only becomes useful near a one-in-10,000 false positive rate
Early detectors could catch easy cases but failed on hard ones, which left the public believing AI detection was impossible. Pangram argues the gap between 95% accuracy and 99.99% is enormous in practice. They deliberately avoided selling to schools until their false positive rate reached 1 in 10,000, because wrongly accusing students was unacceptable. Reaching that bar is what let educators trust the results and what made the product take off on Twitter.
— a16z · 2026-12-03 · guest: — · [▶ 3:10](https://www.youtube.com/watch?v=2q3hhDDmgpQ&t=190) · `pi-2q3hhDDmgpQ-01`

### Training on every kind of text makes detection better everywhere
Pangram's first model was trained only on scraped college admissions essays. When a friend at Yelp flagged AI-generated reviews, they added reviews to the training set, and the model improved on both essays and reviews. That told them that understanding the broad distribution of how AI writes helps every use case. So they set out to train on essentially every type of text on the internet, which became their key breakthrough.
— a16z · 2026-12-03 · guest: — · [▶ 5:12](https://www.youtube.com/watch?v=2q3hhDDmgpQ&t=312) · `pi-2q3hhDDmgpQ-02`

### Clean human training data now requires excluding anything after ChatGPT
Because the internet is now flooded with AI text, Pangram labels human data with a temporal split: anything after ChatGPT's release is off-limits. Even late-2022 datasets turned out to be contaminated with early ChatGPT output. In one case, a 'false positive' in a hand-curated eval set turned out to be a reviewer whose entire profile was AI-written. This creates a long-term problem: language keeps evolving, and reliably labeling genuinely human 2026 writing is an open research question.
— a16z · 2026-12-03 · guest: — · [▶ 6:41](https://www.youtube.com/watch?v=2q3hhDDmgpQ&t=401) · `pi-2q3hhDDmgpQ-03`

### AI tells shifted from single words to diffuse, low-level signals
Early models overused specific words like 'delve', 'intricate', 'tapestry' and 'landscape', some at 1,000x human frequency. Labs then trained those words back down to normal levels. The tells moved to phrase-level patterns like 'it's not just X, it's Y', ChatGPT's staccato sentences in fiction, Claude's rambling paragraphs, and Claude's recent 'honestly' and 'load-bearing'. Today there is no single smoking gun. Pangram instead aggregates many weak signals across a whole text to get a strong prediction.
— a16z · 2026-12-03 · guest: — · [▶ 9:02](https://www.youtube.com/watch?v=2q3hhDDmgpQ&t=542) · `pi-2q3hhDDmgpQ-04`

### Smarter models are becoming more distinctive, not less detectable
A common assumption is that better models will eventually be indistinguishable from humans. Pangram sees the opposite in text. Reinforcement learning and post-training push models toward their own aesthetic preferences as well as correctness. That's why a Claude slide deck or a ChatGPT website is recognizable at a glance. Since a handful of models are used by huge numbers of people, readers quickly learn these house styles. Labs may also decide writing is 'good enough' and focus their improvements elsewhere.
— a16z · 2026-12-03 · guest: — · [▶ 14:37](https://www.youtube.com/watch?v=2q3hhDDmgpQ&t=877) · `pi-2q3hhDDmgpQ-05`

### Slop is AI used to push effort onto other people
The guest separates 'slop' from AI content in general. Slop is low-effort output that makes it cheap to dump work on others, such as sending colleagues an unreviewed 15-page AI design doc. The worst pattern is the 'expansive' prompt: turning five bullet points into an essay full of filler, when readers wanted your thinking, not Claude's. Compressing your own 15 pages into a one-pager is a task AI handles well without producing slop. For applications like YC's, AI pulls writing toward the median, which defeats the purpose when you need to stand out.
— a16z · 2026-12-03 · guest: — · [▶ 24:25](https://www.youtube.com/watch?v=2q3hhDDmgpQ&t=1465) · `pi-2q3hhDDmgpQ-06`

### False positives shrink as documents get longer
Pangram admits it does produce false positives at its 1-in-10,000 rate, so in schools it is meant to start a conversation about the student's writing process, not to deliver a verdict. On short texts of 50–200 words, a false positive is plausible. Across a full book, it looks like A Tale of Two Cities: one flagged paragraph, so 99.8% human. By contrast, some books published today score 70–90% AI. That difference matters because authors have lost book deals over undisclosed AI use.
— a16z · 2026-12-03 · guest: — · [▶ 36:05](https://www.youtube.com/watch?v=2q3hhDDmgpQ&t=2165) · `pi-2q3hhDDmgpQ-07`

### Disclosed AI authorship tanks audience approval, so 'no AI writing' is strategic
The Atlantic's rule is that AI may never write a word, even though the business side uses AI heavily. When a story spikes in subscriptions, AI generates marketing headlines and spreads them across platforms. Thompson cites an advertising study: unlabeled, an AI-made ad beats human-made ones, but once people are told who made it, they hate the AI ad. He also points to a broader backlash, noting 43 of 44 recent data-center ballot initiatives went against build-outs. Roose adds that AI writing breaks the writer-reader pact because readers no longer feel they are hearing another human's thoughts.
— Every · 2026-11-25 · guest: Nick Thompson (The Atlantic), Kevin Roose (Hard Fork) · [▶ 13:34](https://www.youtube.com/watch?v=jSceRLMu8Fg&t=814) · `pi-jSceRLMu8Fg-01`

### 'Effort signaling' explains why video and podcasts are winning
Writing used to serve as proof of thinking, but that no longer holds once anything can be AI-generated. Roose argues creators must now show the work behind the work, like an artist posting a time-lapse, because people value things more when they see human effort. Video and podcasts put that effort on screen, which ties to his theory that post-AGI media is about monetizing audience relationships. He also notes that YouTube news content is mostly not made by journalists, which he sees as an opening.
— Every · 2026-11-25 · guest: Nick Thompson (The Atlantic), Kevin Roose (Hard Fork) · [▶ 23:41](https://www.youtube.com/watch?v=jSceRLMu8Fg&t=1421) · `pi-jSceRLMu8Fg-05`

## Related themes
- [Narrative & media strategy](narrative-and-media-strategy.md) — the same Atlantic / Hard Fork episode on how media businesses respond to AI
- [Generative media & multimodal production](generative-media-and-multimodal.md) — the production side of AI content

## Source episodes
- [a16z — Why ChatGPT and Claude Still Don’t Write Like Humans (2026-12-03)](../episodes/2026/2026-12-03--a16z--why-chatgpt-and-claude-still-don-t-write-like-huma.md)
- [Every — Readers Don't Trust AI Writing (2026-11-25)](../episodes/2026/2026-11-25--every--readers-don-t-trust-ai-writing.md)
