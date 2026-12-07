# Every — Retesting GPT-6.2 Astra & Sol

_source: youtube · channel: Every · published: 2026-11-21_
_video: https://www.youtube.com/watch?v=6-Aic69mz2c_
_guests: —_
_captured: 2026-12-07 (Path A) · digest run 20261205T1317-catchup_

## Summary
After their negative vibe check of OpenAI's GPT-6.2 Astra and Sol went viral and drew pushback, the Every team (Dan Shipper, Kieran, Mike Taylor, Katie Parrott, Jack, Tyler) reran their real-work tests to see whether the released models had changed. Their verdict: small improvements in places, but essentially the same models, still behind Fable, Opus, Argon and Carbon. The throughline is that OpenAI's signature strengths (speed, concision, actionability) have been dialed up so far that they now cost creativity, breadth of reasoning, and understanding of intent. The stream closes with first impressions of Google's newly released Gemini 4 Neon.

## Insights extracted (6)

- `pi-6-Aic69mz2c-01` — **Astra 6.2 over-optimizes for concision, even when depth was requested** → theme [GPT-6 Astra — launch-week hands-on reviews](../../themes/gpt-6-astra-launch-reviews.md)
  - detail: Asked for editorial feedback and a rewrite of an article, Astra put suggested copy at the top and squeezed the editorial thinking to the bottom, while Argon produced substantial, usable feedback. Its prose also gets compressed to the point of confusion, e.g. 'triple the runner-up's token count on every's openi leaderboard.' The point isn't that concision is bad. It's that the model applies it even where the task calls for thinking alongside the user.
  - anchor: "Astra 6.2 feels like it was trained for like concision and actionability" · t=270 · [▶ 4:30](https://www.youtube.com/watch?v=6-Aic69mz2c&t=270)

- `pi-6-Aic69mz2c-02` — **Astra fixates on narrow wins and misses the architectural big picture** → theme [GPT-6 Astra — launch-week hands-on reviews](../../themes/gpt-6-astra-launch-reviews.md)
  - detail: In an auto-research 'hill climb' task to speed up an app for user clicks, Astra won on 1 of 12 metrics by finding a single slow spot and going very hard on it. The Google model improved everything and won overall, and Astra itself admitted the other agent's approach was better because it had started too narrow. Kieran's broader point: OpenAI models usually do the right thing, but they don't reason about why. So when they go wrong, they can't reflect their way out, which matters most for architecture-heavy software work.
  - anchor: "Astra did win on one of them, but it missed all the others" · t=551 · [▶ 9:11](https://www.youtube.com/watch?v=6-Aic69mz2c&t=551)

- `pi-6-Aic69mz2c-03` — **Model makers routinely overshoot good traits into annoying ones** → theme [GPT-6 Astra — launch-week hands-on reviews](../../themes/gpt-6-astra-launch-reviews.md)
  - detail: Dan frames this as a common cycle. Labs tune a model to argue less, users complain it agrees too much, labs tune it to push back, and users find it unbearable. Tyler-style examples followed: training a model to ask clarifying questions produced Sol asking 'questions for question's sake.' This explains why many at Every had switched from Anthropic to OpenAI a year ago for its just-do-it attitude. Now that same trait, turned 'up to 12,' trades away creativity and breadth.
  - anchor: "As models get better, model companies pick dimensions of performance" · t=654 · [▶ 10:54](https://www.youtube.com/watch?v=6-Aic69mz2c&t=654)

- `pi-6-Aic69mz2c-04` — **Reruns barely moved scores; Fable sets an incumbent bar new models must clear** → theme [GPT-6 Astra — launch-week hands-on reviews](../../themes/gpt-6-astra-launch-reviews.md)
  - detail: Mike Taylor's pre- vs post-release reruns ranked essentially the same, with single-run variability in both directions. On his 'junior engineer' benchmark, where the model picks tasks from hundreds of backlog tickets it can do without asking and then ships PRs, Astra improved a lot, up to 29 points on some tickets. It still trailed Fable 5.2. His takeaway is that with so much competition, a new model has to be significantly better on at least a couple of dimensions to replace a daily driver.
  - anchor: "one of the things that I did see that was different is on my junior engineer benchmark" · t=1036 · [▶ 17:16](https://www.youtube.com/watch?v=6-Aic69mz2c&t=1036)

- `pi-6-Aic69mz2c-05` — **Sol defaults to a rigid house style even when told otherwise** → theme [GPT-6 Astra — launch-week hands-on reviews](../../themes/gpt-6-astra-launch-reviews.md)
  - detail: Across Tyler's creative-coding tests, 94% of Astra's pieces reused the same random-number grain code even after he said 'don't use grain.' Half used the Georgia font, and Sol kept reaching for a chartreuse green-yellow palette. Opus and Fable showed far more variance. Jack described the same feeling elsewhere: GPT-built games play 'on rails.' The pattern suggests the models steer users toward their own defaults instead of following creative direction.
  - anchor: "94% of Astra's pieces had the same random number code" · t=2975 · [▶ 49:35](https://www.youtube.com/watch?v=6-Aic69mz2c&t=2975)

- `pi-6-Aic69mz2c-06` — **Saturated everyday tasks shifted the battleground to creativity and autonomy** → theme [GPT-6 Astra — launch-week hands-on reviews](../../themes/gpt-6-astra-launch-reviews.md)
  - detail: Jack argues OpenAI won months ago because its models reliably handled daily knowledge work. After Sol 5.6, though, his real-world tasks were solved, so he now judges new models on creative capability, where Anthropic and Google have pushed ahead. Dan adds that saturation is a signal to move up a level, from drafting emails to having an agent answer most of them. In those less-supervised, futuristic workflows, the 6.2 models struggle. Dan also cautions that labs rebound fast: Google went from 'out of the race' to Argon, Carbon, Hydrogen and Neon, and Anthropic followed the hated Opus 5 with 5.5.
  - anchor: "my my real world benchmarks got saturated, right?" · t=4338 · [▶ 1:12:18](https://www.youtube.com/watch?v=6-Aic69mz2c&t=4338)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
