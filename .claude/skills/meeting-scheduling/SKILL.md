---
name: meeting-scheduling
description: Find times, propose slots, and book, move or reschedule meetings in Alex's calendars, with his yes before every calendar write. Covers who must attend (everyone the thread names), checking every attendee's free/busy, Alex's time windows (early Pacific mornings kept for Europe, US people from 10:00 PT), meeting length, the invite's one-line context, the two concrete slots a scheduling message proposes, and the SoftServe Outlook and Teams mechanics, marked [SoftServe]. Learns from every correction. Use on "suggest time slots", "book a call with X", "schedule this with my confirmation", "move the meeting to tomorrow", "reschedule", "send an invite", "find a time for X and Y", "set up a call", "add to my calendar", "ask him for 15 minutes", or a pasted Teams or mail thread that asks to meet or to move a meeting. The words of any message come from message-writing; this skill decides the people, slots, length and invite.
disable-model-invocation: false
user-invocable: true
---

# Meeting scheduling

A run ends with the right people in the right slot, an invite each of them understands, and nothing written to a calendar that Alex did not approve.

**Scope labels.** A rule marked **[SoftServe]** holds only for Alex's SoftServe calendar (Outlook) and SoftServe Teams; its detail lives in `references/softserve.md`, which is read whenever the meeting is in the SoftServe calendar. Every unmarked rule holds for every calendar. The story behind each rule (the run, Alex's words) is in `references/decisions-log.md`; read it only when a rule seems not to fit the case.

## Step 1. Read the request and the thread

- Read the whole thread Alex points at (screenshot, Teams chat, mail): what is asked (a new meeting, a move, times to offer in a message), the topic, who proposed the meeting, and every person the thread says should be there.
- **Attendees are everyone the thread names for the meeting**, not only the person who wrote last. When the thread leaves someone open, ask in the slot question.
- **A move edits the existing event**: find it in the calendar by title or attendee, so its link and history stay. A new invite is only for a meeting that doesn't exist yet.
- **Which calendar:** meetings with SoftServe people go in SoftServe Outlook [SoftServe]; personal events go in Google. calendar-sync copies each calendar's busy time into the others, so booking in the right one is enough.

## Step 2. Find slots

- **Check every attendee's free/busy** before proposing anything, not only Alex's. When someone's calendar can't be read, say so next to the slots ([SoftServe] fallbacks in the reference).
- **Alex's windows.** He is in San Francisco (Pacific time).
  - The early Pacific morning is his only overlap with Europe: keep it for meetings with people in Europe.
  - Meetings with people in the US start at 10:00 PT or later.
  - A meeting with people in both Europe and the US goes where it is working hours, or close, for everyone. When the meeting was already pushed back, the earliest workable day beats the most comfortable hour (inferred).
  - "Do not book" and focus blocks count as busy.
- **Length:** 15 min for a catch-up, a follow-up or a second try at a call that didn't happen; 30 min when there are two topics or new people need context. A moved meeting keeps its length unless its scope grew; then the proposal says so.
- Show every slot in **each attendee's local time** (PT, ET, Kyiv...). A time zone that is a guess is marked "assumed".

## Step 3. Propose, then confirm the exact write

- Slots go in the question widget: up to four, the recommended one first with a one-line reason. Option text holds times and calendar facts only, never anyone's plans.
- **When Alex asked for confirmation** ("with my confirmation", "upon my confirmation"), a slot pick is not the go-ahead. Show the write in one short block and wait for his yes:
  - new invite, or move (from when to when)
  - title, day, time in every attendee's zone, length
  - attendees, any address that is a guess marked
  - the invite's context line
  - what stays the same (link, existing text)
- **One write per yes.** Never send two calendar writes in one step, even two that were both approved.
- "Book it", "send it" or "invite both" for a proposal he has seen is the yes. A skipped question is not: ask it again.

## Step 4. Write the invite

- **Context line.** Every invite opens with one easy-going sentence on what the meeting is about, written for the attendee who knows least.
  - When someone else proposed the meeting, it says so: "Setting this up as Kenneth suggested: a quick sync on ..."
  - It never states what will happen to anyone named (an intro, a handover, a new role) unless that person agreed to it. A plan heard from someone else stays out.
  - The topic and why these people, in plain words; no pitch.
- **Title:** the topic, short ("Honeywell: Agentic Engineering & Oracle AI offers").
- Online meeting on when anyone joins remotely; shown as busy.
- After the write, read the event back: time, attendees, link.

## Step 5. Messages around the meeting

The wording of every message follows the `message-writing` skill; this step decides only what it proposes.

- **A message that asks to meet** (no invite yet, or they asked to move it) proposes two concrete slots on two different days, checked against both calendars, in the recipient's time zone, with the length ("15 min") and a soft out: "or let me know what suits you better". Never only "let me know a time".
- Calendly is for people outside the company whose calendar Alex can't see (recruiters, cold contacts); message-writing's Scheduling playbook covers it.
- **After booking or moving**, draft the short reply to whoever asked, in their language: "No problem! Moved it to tomorrow, 2:00 PM ET. Same Teams link."

## Step 6. Report

One short block: what was booked or moved, the time in every attendee's zone, who was invited, and every assumption (an address that is a guess, an assumed time zone).

## Self-check before any calendar write

- Did I read the whole thread and include everyone it names for the meeting?
- Did I check every attendee's free/busy, and say whose I couldn't read?
- Does the slot keep the early PT morning for Europe, start US meetings at 10:00 PT or later, and avoid Do-not-book blocks?
- Is the length right (15 min for a catch-up or a retry)?
- Is it a move of the existing event, where one exists?
- Did Alex say yes to this exact write, and is it the only write in this step?
- Does the invite have its context line, name who proposed the meeting, and say nothing about a named person's future?
- [SoftServe] Is every address verified, and does an update that touches attendees or the body carry the full list and the Teams block?

## After every run: learn

When Alex corrects anything in a run (a slot, an attendee, the length, the invite text, the order of steps), before the turn closes:

1. Name the general rule behind the correction: the class of mistake, not the phrase.
2. Write it here under its step, or in `references/softserve.md` when it holds only for SoftServe's calendar or Teams. Sharpen an existing rule rather than add a near-duplicate, and add a self-check line when it can be checked before a write.
3. Add the run to `references/decisions-log.md`: date, what happened, his words, the rule.
4. Tell Alex in one line what was generalized and where it was written.
