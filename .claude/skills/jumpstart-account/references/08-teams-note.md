# 8 · Teams note to the account's owner

**How to write it**
- Invoke `message-writing` and follow its playbook "Chat first contact": three bubbles, the hook rule, the combined question, and Alex's English and Ukrainian forms.

**Fields** (`teams_note`)
- `to`, `lang` ("EN" or "UA"), `attach` ("<Account> one-pagers": the customer one-pager and the account one-pager), an optional `note`.
- `msgs`: three messages.
- An optional `alt`: {`label`, `msgs`}, for a co-owner's follow-up.

**Run B: the forward note** (card 00)
- It goes to whoever brought the account; `kind: "forward"`, `attach`: "<Account> deck".
- `msgs[0]`: one line to them.
- `msgs[1]`: the message they send the customer contact in their own name (message-writing):
  - what we've done and its public result;
  - the deck's starting points, in the customer's words;
  - the stated reason, answered;
  - an easy ask: a 30–45 minute educational session.
- `msgs[2]`: the line that goes with the deck. `note`: who sends what to whom.

**Language**
- message-writing's language rule decides: colleagues who write in Ukrainian get Ukrainian.

**The hook**
- Take it from stage 4's best hook.
- With no current sign of AI on the team's radar, the research line stays out (the playbook's rule).
- When the fit is weak, the note says so.

**Alex's own draft**
- When Alex writes the note himself, edit it with message-writing's editing rules (minimal changes), then store his final text in `teams_note` with `author: "alex"`. The page has three slots (Hi, Pitch, Files), so extra middle bubbles join `msgs[1]`. The checker skips the playbook checks for it.

**Sent stays sent**
- Before changing a note, read `tracking/<slug>.status`.
- If it is `reached-out` or later, or Alex says the note went out: draft a follow-up and leave the note as sent.
- When a hook changes before sending, list the changes in the report.
