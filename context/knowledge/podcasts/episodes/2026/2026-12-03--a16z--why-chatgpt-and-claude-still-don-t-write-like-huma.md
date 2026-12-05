# a16z — Why ChatGPT and Claude Still Don’t Write Like Humans

_source: youtube · channel: a16z · published: 2026-12-03_
_video: https://www.youtube.com/watch?v=2q3hhDDmgpQ_
_guests: —_
_captured: 2026-12-05 (Path A) · digest run 20261204T1302_

## Summary
The host interviews a co-founder of Pangram, an AI-content detector, about how AI text detection actually works and why it is still possible. The central argument is that AI models are becoming more capable but not less detectable. Post-training gives each model a distinctive style, and weak signals, aggregated across a long text, still reveal it. The conversation also covers what 'slop' really is, when using AI is harmless, and why people want to know what's AI even when they enjoy it.

## Insights extracted (7)

- `pi-2q3hhDDmgpQ-01` — **Detection only becomes useful near a one-in-10,000 false positive rate** → theme [AI writing: detection, trust & slop](../../themes/ai-writing-detection-and-trust.md)
  - detail: Early detectors could catch easy cases but failed on hard ones, which left the public believing AI detection was impossible. Pangram argues the gap between 95% accuracy and 99.99% is enormous in practice. They deliberately avoided selling to schools until their false positive rate reached 1 in 10,000, because wrongly accusing students was unacceptable. Reaching that bar is what let educators trust the results and what made the product take off on Twitter.
  - anchor: "the difference between like 95% accuracy versus 99.99 is just so huge" · t=190 · [▶ 3:10](https://www.youtube.com/watch?v=2q3hhDDmgpQ&t=190)

- `pi-2q3hhDDmgpQ-02` — **Training on every kind of text makes detection better everywhere** → theme [AI writing: detection, trust & slop](../../themes/ai-writing-detection-and-trust.md)
  - detail: Pangram's first model was trained only on scraped college admissions essays. When a friend at Yelp flagged AI-generated reviews, they added reviews to the training set, and the model improved on both essays and reviews. That told them that understanding the broad distribution of how AI writes helps every use case. So they set out to train on essentially every type of text on the internet, which became their key breakthrough.
  - anchor: "our very first model was like only trained on college admissions essays" · t=312 · [▶ 5:12](https://www.youtube.com/watch?v=2q3hhDDmgpQ&t=312)

- `pi-2q3hhDDmgpQ-03` — **Clean human training data now requires excluding anything after ChatGPT** → theme [AI writing: detection, trust & slop](../../themes/ai-writing-detection-and-trust.md)
  - detail: Because the internet is now flooded with AI text, Pangram labels human data with a temporal split: anything after ChatGPT's release is off-limits. Even late-2022 datasets turned out to be contaminated with early ChatGPT output. In one case, a 'false positive' in a hand-curated eval set turned out to be a reviewer whose entire profile was AI-written. This creates a long-term problem: language keeps evolving, and reliably labeling genuinely human 2026 writing is an open research question.
  - anchor: "the best way to do this is a temporal split" · t=401 · [▶ 6:41](https://www.youtube.com/watch?v=2q3hhDDmgpQ&t=401)

- `pi-2q3hhDDmgpQ-04` — **AI tells shifted from single words to diffuse, low-level signals** → theme [AI writing: detection, trust & slop](../../themes/ai-writing-detection-and-trust.md)
  - detail: Early models overused specific words like 'delve', 'intricate', 'tapestry' and 'landscape', some at 1,000x human frequency. Labs then trained those words back down to normal levels. The tells moved to phrase-level patterns like 'it's not just X, it's Y', ChatGPT's staccato sentences in fiction, Claude's rambling paragraphs, and Claude's recent 'honestly' and 'load-bearing'. Today there is no single smoking gun. Pangram instead aggregates many weak signals across a whole text to get a strong prediction.
  - anchor: "the early AI models they really had over reliance on a few like phrases" · t=542 · [▶ 9:02](https://www.youtube.com/watch?v=2q3hhDDmgpQ&t=542)

- `pi-2q3hhDDmgpQ-05` — **Smarter models are becoming more distinctive, not less detectable** → theme [AI writing: detection, trust & slop](../../themes/ai-writing-detection-and-trust.md)
  - detail: A common assumption is that better models will eventually be indistinguishable from humans. Pangram sees the opposite in text. Reinforcement learning and post-training push models toward their own aesthetic preferences as well as correctness. That's why a Claude slide deck or a ChatGPT website is recognizable at a glance. Since a handful of models are used by huge numbers of people, readers quickly learn these house styles. Labs may also decide writing is 'good enough' and focus their improvements elsewhere.
  - anchor: "They're getting more distinctive as RL and post training kind of shapes" · t=877 · [▶ 14:37](https://www.youtube.com/watch?v=2q3hhDDmgpQ&t=877)

- `pi-2q3hhDDmgpQ-06` — **Slop is AI used to push effort onto other people** → theme [AI writing: detection, trust & slop](../../themes/ai-writing-detection-and-trust.md)
  - detail: The guest separates 'slop' from AI content in general. Slop is low-effort output that makes it cheap to dump work on others, such as sending colleagues an unreviewed 15-page AI design doc. The worst pattern is the 'expansive' prompt: turning five bullet points into an essay full of filler, when readers wanted your thinking, not Claude's. Compressing your own 15 pages into a one-pager is a task AI handles well without producing slop. For applications like YC's, AI pulls writing toward the median, which defeats the purpose when you need to stand out.
  - anchor: "It enables people to kind of externalize their costs onto others" · t=1465 · [▶ 24:25](https://www.youtube.com/watch?v=2q3hhDDmgpQ&t=1465)

- `pi-2q3hhDDmgpQ-07` — **False positives shrink as documents get longer** → theme [AI writing: detection, trust & slop](../../themes/ai-writing-detection-and-trust.md)
  - detail: Pangram admits it does produce false positives at its 1-in-10,000 rate, so in schools it is meant to start a conversation about the student's writing process, not to deliver a verdict. On short texts of 50–200 words, a false positive is plausible. Across a full book, it looks like A Tale of Two Cities: one flagged paragraph, so 99.8% human. By contrast, some books published today score 70–90% AI. That difference matters because authors have lost book deals over undisclosed AI use.
  - anchor: "param is much more accurate on longer documents" · t=2165 · [▶ 36:05](https://www.youtube.com/watch?v=2q3hhDDmgpQ&t=2165)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
