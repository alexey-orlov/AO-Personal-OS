# How I AI — We built an AI basketball coach with Claude Code

_source: youtube · channel: How I AI · published: 2026-12-07_
_video: https://www.youtube.com/watch?v=Bg-lonhuqQ8_
_guests: Bill (Hoopsalytics), Mike (Hoopsalytics)_
_captured: 2026-12-09 (Path A) · digest run 20261208T1302_

## Summary
Coaches Bill and Mike, who built the basketball stats platform Hoopsalytics, show how they layered AI onto years of play-by-play data to give youth and high school coaches a 'Moneyball'-style assistant. Their argument is that AI is valuable when it is fed rich, unstructured domain data and tuned with expert knowledge, not used out of the box. That tuning includes how to read the stats and even the coach's own teaching vocabulary. The host frames this as a template for any team or business, and her nine-year-old son demonstrates turning his game stats into a presentation for his coach.

## Insights extracted (6)

- `pi-Bg-lonhuqQ8-01` — **Claude Code made a legacy PHP/MySQL product easy to extend** → theme [Vibe Coding & Non-Technical Builders](../../themes/vibe-coding-and-non-technical-builders.md)
  - detail: Hoopsalytics was originally hand-built on MySQL and PHP. Because that infrastructure already existed, Claude Code could read the codebase and learn the team's conventions. Bill can now 'vibe code' requests like 'add this statistic to this report' in plain language. The non-obvious point is that an older, established codebase is a strong use case for AI coding, not a weak one. Bill still describes it as a back-and-forth collaboration rather than full hands-off automation.
  - anchor: "we've discovered that, you know, Cloud Code could really help us out" · t=206 · [▶ 3:26](https://www.youtube.com/watch?v=Bg-lonhuqQ8&t=206)

- `pi-Bg-lonhuqQ8-02` — **AI turns six hours of film study into a minutes-long scouting report** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: Scouting an opponent used to mean watching three games (three hours) and breaking them down (another three hours). Busy volunteer coaches with families rarely have that time. The platform tracks about 120 data points per box score plus full play-by-play. AI can synthesize this into a scouting report or practice plan on request, such as 'my best player is out, what's my next best rotation?' It also explains analytics many coaches don't understand, for example why a player with high net points-per-possession should be on the floor.
  - anchor: "present a scouting report to a coach in minutes, whereas prior" · t=486 · [▶ 8:06](https://www.youtube.com/watch?v=Bg-lonhuqQ8&t=486)

- `pi-Bg-lonhuqQ8-03` — **Off-the-shelf models misread domain stats until experts correct them** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: Early on, the AI assumed a higher pace number meant faster play. In their metric, a higher number actually means slower play. The coaches therefore had to write explanations into their prompts for what each stat means and why it matters. They call this prompt layer their 'secret sauce.' It is the difference between a coach pasting a box score into a chatbot and getting analysis that reflects real basketball expertise.
  - anchor: "initially it thought that uh a higher number was faster pace" · t=1018 · [▶ 16:58](https://www.youtube.com/watch?v=Bg-lonhuqQ8&t=1018)

- `pi-Bg-lonhuqQ8-04` — **Feeding AI the coach's own vocabulary makes feedback actually teachable** → theme [AI agents & applications](../../themes/ai-agents-and-applications.md)
  - detail: Mike teaches shooting through 'three Rs': room, rhythm, and range. He writes clip comments in that language, and the AI builds each player's shooting evaluation and practice plan around those same terms. This sits alongside standard labels like catch-and-shoot or step-back. Players therefore get feedback in the words they already hear at practice, not generic analytics. The host saw the payoff at home: her son's high shooting percentage came less from being a better shooter and more from being better at getting into range.
  - anchor: "one of the things that I really emphasize with shooting is the three Rs" · t=635 · [▶ 10:35](https://www.youtube.com/watch?v=Bg-lonhuqQ8&t=635)

- `pi-Bg-lonhuqQ8-05` — **Model choice is cost-driven and judged by coaches' eyes, not formal evals** → theme [Eval design & agentic evaluation practice](../../themes/eval-design-and-practice.md)
  - detail: They started on Gemini and now use OpenRouter to swap models; at recording time they were on an OpenAI model. Their 'evals' are informal: Mike coaches a game, reads the AI summary, and checks whether it matches what he saw. Sometimes the summary surfaces something he missed. They deliberately avoid the most expensive frontier model because cheaper ones are 'just as good and faster' for this task. Bill's one structured test was having models predict a game's final score, tying the benchmark to real outcomes.
  - anchor: "we use open router to test different models" · t=1066 · [▶ 17:46](https://www.youtube.com/watch?v=Bg-lonhuqQ8&t=1066)

- `pi-Bg-lonhuqQ8-06` — **A nine-year-old's best prompt idea: teammates learning from each other** → theme [Vibe Coding & Non-Technical Builders](../../themes/vibe-coding-and-non-technical-builders.md)
  - detail: Henry pastes his team's stats into Claude, saves the output as a PDF, and turns it into a Gamma presentation he prints for his coach. The most distinctive part came from him, not Claude: a section pairing players by what they can teach each other. An early version said 'shoot more like Henry,' which his mom steered toward peer-to-peer framing. Coach Bill said he'd steal the idea for his own practice. It illustrates a theme of the episode: AI output gets far more useful when a human reshapes it for a specific audience.
  - anchor: "what they can learn from each other. So the original version" · t=1770 · [▶ 29:30](https://www.youtube.com/watch?v=Bg-lonhuqQ8&t=1770)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
