---
name: meeting-scheduling
description: Find times, propose slots, and book, move or reschedule meetings in Alex's calendars, with his yes before every calendar write. Covers who must attend (everyone the thread names), checking every attendee's free/busy, Alex's time windows (his day starts at 06:00 PT; early Pacific mornings kept for Europe and US-only meetings kept out of them), meeting length, the invite's one-line context, the two concrete slots a scheduling message proposes, and the SoftServe Outlook and Teams mechanics, marked [SoftServe]. Learns from every correction. Use on "suggest time slots", "book a call with X", "schedule this with my confirmation", "move the meeting to tomorrow", "reschedule", "send an invite", "find a time for X and Y", "set up a call", "add to my calendar", "ask him for 15 minutes", or a pasted Teams or mail thread that asks to meet or to move a meeting. The words of any message come from message-writing; this skill decides the people, slots, length and invite.
disable-model-invocation: false
user-invocable: true
---

# Meeting scheduling

A run ends with the right people in the right slot, an invite each of them understands, and nothing written to a calendar that Alex did not approve.

**Scope labels.** A rule marked **[SoftServe]** holds only for Alex's SoftServe calendar (Outlook) and SoftServe Teams; its detail lives in `references/softserve.md`, read whenever the meeting is in the SoftServe calendar. Every unmarked rule holds for every calendar. The story behind each rule (the run, Alex's words) is in `references/decisions-log.md`; read it only when a rule seems not to fit the case.

## Step 1. Read the request and the thread

- Read the whole thread Alex points at (screenshot, Teams chat, mail): what is asked (a new meeting, a move, times to offer in a message), the topic, who proposed the meeting, the day if one was named, and every person the thread says should be there.
- **Attendees are everyone the thread names for the meeting**, not only the person who wrote last. When the thread leaves someone open, ask about them as a separate question in the same widget call as the slots.
- **A move edits the existing event**: find it in the calendar by title or attendee, so its link and history stay. A new invite is only for a meeting that doesn't exist yet.
- **Which calendar:** meetings with SoftServe people go in SoftServe Outlook [SoftServe]; personal events go in Google. Only SoftServe Outlook shows all of Alex's busy time (calendar-sync, the job that copies busy blocks between his calendars, fills it), so check free time there even for a Google booking.

## Step 2. Find slots

- **Who is critical decides the slot, never the invite.** A slot offered must have every critical attendee fully free: a tentative hold counts as busy for them. Nice-to-have attendees may be tentative or busy, said next to the slot. Everyone invited goes on as required unless Alex says optional.
- **Check every attendee's free/busy** before proposing anything, not only Alex's. When someone's calendar can't be read, say whose next to the slots, pick times that fall in working hours in every time zone they might be in (for the US, 10:00–13:00 PT is 13:00–16:00 ET), and give the message a soft out. [SoftServe] one more place to look first is in the reference.
- **Alex's windows.** He is in San Francisco (Pacific time).
  - His day starts at 06:00 PT: never propose an earlier start.
  - A meeting with anyone in Europe starts no later than 18:30 Kyiv (08:30 PT most of the year; convert on the day, since the US and Europe change clocks on different dates).
  - The early Pacific morning is his only overlap with Europe: keep it for meetings with people in Europe.
  - A meeting with people in the US only stays out of the early Pacific morning.
  - Blocks Alex marks as unavailable ("Do not book", focus time) count as busy.
- **Length:** 15 min for a catch-up, a follow-up or a second try at a call that didn't happen. Any other length is the one the request or thread names, or the one the slot question proposes for Alex to accept. A moved meeting keeps its length unless its scope grew. The proposal says which length and why.
- Show every slot in **each attendee's local time** (PT, ET, Kyiv...). A time zone that is a guess is marked "assumed".

## Step 3. Propose, then confirm the exact write

- **Slots Alex will book** go in the question widget: one question per meeting, in the same widget call, up to four slots each, the recommended one first with a one-line reason. Option text holds times and calendar facts only, never anyone's plans.
- **Before every calendar write, show the write and wait for Alex's yes.** A slot pick is never the yes. The write is one short block:
  - new invite, or move (from when to when)
  - title, day, time in every attendee's zone, length
  - attendees
  - the invite's context line
  - what stays the same (link, existing text)
- **One write per yes.** Never send two calendar writes in one step, even two that were both approved.
- "Book it", "send it" or "move it" said about a write he has seen is the yes ("invite both" means one invite with both people on it). A skipped question is not: ask it again.
- An address that hasn't been verified blocks the write ([SoftServe] how to verify, and the one exception, in the reference).

## Step 4. Write the invite

- **Context line.** Every invite opens with one easy-going sentence on what the meeting is about, written for the attendee who knows least.
  - When someone else proposed the meeting, it says so: "Setting this up as Kenneth suggested: a quick sync on ..."
  - It never states what will happen to anyone named (an intro, a handover, a new role) unless that person agreed to it. A plan heard from someone else stays out.
  - The topic and why these people, in plain words; no pitch.
- **Title:** the subject itself, short, in the name Alex uses for it ("Honeywell: Agentic Engineering & Oracle AI offers", "Physical AI offerings internal site"), not what happens in the meeting ("walkthrough", "how we use it"). The context line uses the same name.
- **A meeting about a site, deck or document carries its link** in the invite, on its own line under the context line.
- Online meeting on when anyone joins remotely; shown as busy.
- After the write, read the event back: time, attendees, link.

## Step 5. Messages around the meeting

The wording of every message follows the `message-writing` skill; this step decides only what it proposes.

- **A message that asks to meet** (no invite yet, or they asked to move it): pick two slots yourself, checked against both calendars, and put them in the draft, on two different days unless the day was named. Give them in the recipient's time zone, with the length ("15 min") and a soft out: "or let me know what suits you better". Never only "let me know a time". Name the slots in one line under the draft so Alex can swap them.
- **Calendly** is only for recruiters and cold contacts outside the company (message-writing's Scheduling section covers it), never for colleagues, even when their calendar can't be read.
- **After booking or moving**, draft the short reply to whoever asked, in their language: "No problem! Moved it to tomorrow, 2:00 PM ET. Same Teams link."

## Step 6. Report

One short block: what was booked or moved, the time in every attendee's zone, who was invited, and every assumption (an assumed time zone, a calendar that couldn't be read).

## Self-check before any calendar write

- Did I read the whole thread and include everyone it names for the meeting?
- Did I check every attendee's free/busy, and say whose I couldn't read?
- Does the slot start at 06:00 PT or later, by 18:30 Kyiv when anyone is in Europe, keep the early PT morning for Europe and a US-only meeting out of it, and avoid blocks marked unavailable?
- Is every critical attendee fully free (not tentative), and is everyone invited as required unless Alex said optional?
- Does the title name the subject (not the activity), and does an invite about a site, deck or document carry its link?
- Is the length right (15 min for a catch-up or a retry; any other length named in the request or accepted by Alex)?
- Is it a move of the existing event, where one exists?
- Did Alex say yes to this exact write, and is it the only write in this step?
- Does the invite have its context line, name who proposed the meeting, and say nothing about a named person's future?
- Is every address verified? [SoftServe] Does an update that touches attendees or the body carry the full list and the Teams block?

## After every run: learn

When Alex corrects anything in a run (a slot, an attendee, the length, the invite text, the order of steps), before the turn closes:

1. Name the general rule behind the correction: the class of mistake, not the phrase. Store only what Alex said, or an option he chose that stated the rule. A rule read into his picks, his silence or a skipped question is never stored: ask it as a question or leave it out.
2. Write it here under its step, or in `references/softserve.md` when it holds only for SoftServe's calendar or Teams. Sharpen an existing rule rather than add a near-duplicate, and add a self-check line when it can be checked before a write.
3. Add the run to `references/decisions-log.md`: date, what happened, his words, the rule.
4. Tell Alex in one line what was generalized and where it was written.
