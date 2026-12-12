# Meeting scheduling: decisions log

Why each rule in `SKILL.md` and `softserve.md` exists: the run, what went wrong or what Alex said, and the rule it became. Newest last. Runtime instructions never live here; a rule is written into the skill, and only its story lands here.

Sources: every session transcript on KN7X2Y65NX that used a calendar tool or asked to schedule, read 2026-12-11 (six sessions, 2026-11-19 to 2026-12-11). Sessions with no correction are listed at the end.

## 2026-12-10 · Rob Duckworth and Dmytro Dudchenko

**Ask:** "Suggest time slots for these 2, and let's schedule upon my confirmation." Rob asked to move a 15-min call to the next day; Dmytro asked for a voice call.

**What happened:** after Alex picked a slot for each in the question widget, I sent the move and the new invite in one step. He stopped both and asked "What is your proposal for Rob's meeting?" Once I showed it (which meeting, now, proposed, both zones, what stays), he said "Yes, move it", then "Yes, send it" for Dmytro.

**Rules:** a slot pick is not the go-ahead to write when he asked for confirmation; show the exact write first; one write per yes. A move edits the existing event, so the Teams link stays.

## 2026-12-10 · Tetra Technologies (Kenneth Gilley, Zach Crane, Inna Abolikhina)

**Ask:** Kenneth asked in a Teams thread to move the internal Oracle call to when Zach can attend and to add the Agentic SDLC for R&D offer. "Book this one with my confirmation pls."

1. My first slot search covered Kenneth and Zach only. Alex: "we will need to have Inna on the call as well." Inna was in the thread. **Rule:** attendees are everyone the thread names for the meeting.
2. My update had no text for the new people. Alex: "The invite should have a brief one-liner on the context of the meeting, so Zach understands it." **Rule:** every invite carries a context line written for the attendee who knows least.
3. My line ended "ahead of Zach's intro to Tetra". Alex: "the one-liner should more easy going; i don't like the phrasing of ahead of Zach's intro to Tetra (you can't name people and tell them about what will happen to them if that was not discussed with them)." **Rule:** the line never states a named person's future unless they agreed to it. My slot question had the same leak ("around when Kenneth plans to introduce Zach to Tetra").
4. Alex: "Note this scheduled as suggested by Kenneth." **Rule:** when someone else proposed the meeting, the invite says so ("Setting this up as Kenneth suggested: ...").
5. Replacing the body dropped Outlook's formatted Teams block, which I rebuilt by hand as a plain join link. **Rule [SoftServe]:** read the event before a body update and carry its Teams block over.

## 2026-12-11 · Honeywell (Lowell Gilvin, Joby Kennedy)

**Ask:** a Teams note to two US sellers, with "it will be meeting with both of them with my approval next week. Ideally not taking early morning slots so that I reserve them for European meetings ... meetings with US sellers and US people, not in those very limited early morning slots."

- **Rule:** early Pacific mornings stay for European meetings, and meetings with people in the US only stay out of them. Also written in `CLAUDE.md` (About me, Context).
- **Addresses [SoftServe]:** `search_people` found neither seller, since it only returns people Alex has written to. Lowell's address came from the members of a Teams group chat. My guess jkenn@ for Joby came back unknown; jkenne@ was right. **Rule:** the surname pattern is a guess, and a guess is verified by a free/busy check before it goes on an invite.
- **Slot:** Alex answered the slot question with the two addresses and "invite both", without naming a slot. I booked my recommended Tue 15 Dec 10:00 PT and said so; he did not object. The skill now treats a skipped question as unanswered.
- The invite moved the account in the outreach tracker (not-started → reached-out), per the tracker contract.

## 2026-12-11 · Michael Monastiero (Hexagon Mining), a follow-up after two missed calls

**Ask:** a Teams message that continues the chat naturally, after the call was booked twice and never happened.

1. My draft: "Would you have 30 min next week? Just let me know a time that works and I'll send the invite." Alex: "Not just say that, but ask for 15 minutes and suggest some appropriate slot on Tuesday and Wednesday as well." **Rules:** a message that asks to meet proposes two concrete slots on different days; a retry or catch-up asks for 15 min.
2. Alex: "You can check his calendar as well, obviously, so that it's suitable for him as well up front." **Rule:** check every attendee's free/busy before proposing.
3. **[SoftServe]** Michael's free/busy came back unknown through the connector and in Outlook's Scheduling Assistant (he is outside the company directory), yet he had accepted an invite to mmona@. **Rule:** say whose calendar couldn't be read, pick times that work in every US time zone, and end on a soft out ("or let me know what suits you better").

## 2026-12-11 · Dry run of the first version

A fresh-context reviewer ran the skill on the three runs above plus a new Chicago + Lviv case and found 15 gaps. The ones that would have caused a wrong action:
- The approval rule applied only "when Alex asked for confirmation", so a slot pick could have booked a meeting. Now every write waits for a yes, and a slot pick is never one.
- "Two slots on two different days" broke a request for tomorrow. Now: unless the day was named.
- Calendly read as fitting a colleague whose calendar couldn't be read. Now only for recruiters and cold contacts.
- The claim that calendar-sync copies every calendar into every other was wrong: only SoftServe Outlook holds all busy time.

## 2026-12-11 · Physical AI site walkthrough for the R&D weekly group

**Ask:** a 20-min follow-up to the weekly R&D meeting ("Weekly sync-up - R&D Product", 11 people) to show the Physical AI site, "the same participants", Tuesday or ideally Wednesday; critical: Alex, Bohdan, Inna, Dmytro Dudchenko, Leonid; Olha and "Natalia, the marketing person" (Nadiia Vykhrystiuk, inferred) preferred; everyone else nice to have.

1. My first slots ran from 05:30 PT to 19:00 Kyiv. Alex: "it should start ideally not later than 18.30 kyiv time", then "not earlier than 6 AM PT". **Rules:** Alex's day starts at 06:00 PT; a meeting with Europe starts by 18:30 Kyiv.
2. I offered slots where Bohdan, a critical attendee, had a tentative hold. Alex: "Bohdan shouldn't be tentative". **Rule:** a critical attendee must be fully free; tentative counts as busy for them.
3. I proposed marking the nice-to-have people optional. Alex chose "Everyone required". **Rule:** who is critical decides the slot, not the invite.
4. With those limits, the only fit was Tue 06:00–06:15 PT (Bohdan free 06:00–06:30, Alex's own bi-weekly from 06:15); Alex took 15 min over moving his bi-weekly or asking for time inside Thursday's weekly.
5. My title "Physical AI site: walkthrough and how we use it" became "Physical AI offerings internal site", and Alex added the site's link to the description. **Rules:** the title names the subject in Alex's name for it, not the activity; an invite about a site, deck or document carries its link.

## 2026-12-11 · Guesses taken out

Alex: "Don't store the guesses." Four rules had come from my reading of his picks or of a skipped question, not from his words: a fixed start hour for US meetings, where meetings with both Europe and the US go, the earliest day over the best hour, and a 30-min default. They were removed from the skill, this log and `CLAUDE.md`. **Rule:** only what Alex said, or an option he chose that stated it, is stored.

## 2026-12-12 · Logitech call with the delivery leads

**Ask:** a meeting with Logitech's account team (Chris Chandler, plus the delivery director Oleg Khomyk and the PM Yaryna Shtefanitsa from Chris's Teams message) on the hardware/firmware Jumpstart and the Oracle AI solutions; 30 min, as agreed with Chris on the 12-10 call. Booked Fri 12-18, 07:00 PT.

1. `search_people` knew neither delivery lead, and the guessed okhom@ and yshte@ came back unknown. The Outlook-web directory gave okhomyk@ and ypavli@ (another surname). **Mechanic:** the directory lookup, now in `softserve.md`.
2. Asked whether the invite should link the two one-pagers, Alex: "yes, add links. one-liner context text for delivery people - confirm with me first". Both links were made as SoftServe-wide view links (mechanic in `softserve.md`); the confirm step was already the rule.
3. Alex took context line A without its last clause ("and where you see them fitting on the account"). He gave no reason, so no rule is stored.

## Sessions with calendar work and no correction

- 2026-11-19: the Oracle AI Experience Live conference (18 Feb 2027) added to Alex's Google calendar, then read back.
- 2026-12-10: the calendar-sync investigation and its drift check (sync mechanics, owned by `automations/calendar-sync/`).
- 2026-12-11: calendar reads for the outreach tracker and the Honeywell comms fold.
