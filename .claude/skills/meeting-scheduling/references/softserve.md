# [SoftServe] Outlook calendar and Teams

These rules hold only for Alex's SoftServe calendar (Outlook, Microsoft 365) and SoftServe Teams. The general rules in `../SKILL.md` apply on top.

## The calendar

- SoftServe meetings are booked in SoftServe Outlook. Its free/busy is the whole picture of Alex's day: calendar-sync copies his busy time from his other calendars into it as "Busy" blocks (`automations/calendar-sync/README.md`), so one check covers everything.
- The claude.ai Microsoft 365 connector reads and writes the calendar. The `ms365` MCP server is read-only.
  - `find_meeting_availability` and `outlook_find_available_time` take times in UTC and return them in Pacific time.
  - `outlook_calendar_search` finds the event to move, by title or `attendee`.
  - `outlook_create_event` with `isOnlineMeeting: true` creates the Teams meeting; set `showAs: busy`.
  - `outlook_update_event` replaces whatever it is given. Attendees replace the whole list, so send everyone. A body replaces the whole body, so read the event first (`read_resource` on `calendar:///events/{id}`) and carry its Teams block (join link, meeting ID, passcode) into the new body. A time-only update leaves the rest, link included.
  - Outlook sends attendees the invite or the update itself.

## Addresses

- `search_people` only returns people Alex has already written to. For anyone else, look in the members of his Teams chats (`teams_list_chats`), then in his mail.
- Addresses usually take the first initial plus the first four letters of the surname (rduck@, kgill@, zcran@), but not always: Joby Kennedy is jkenne@.
- An address not read from the directory, a chat or mail is a guess: check it with a free/busy call first. "Unknown" means no such mailbox, so it never goes on an invite. One exception: a person outside the company directory also comes back unknown, and an invite they accepted before proves the address works (mmona@, 2026-12-11).

## When someone's free/busy can't be read

1. Open the Scheduling Assistant of Outlook on the web in Alex's Chrome (signed in), read their busy times from a new draft meeting, and discard the draft without sending.
2. If it still shows unknown, say so next to the slots, pick times that work in every US time zone (10:00–13:00 PT is 13:00–16:00 ET), and end the message with a soft out.

## Teams

- The connector reads Teams chats but cannot post to them. Draft each reply in chat for Alex to paste.
- A colleague who wrote in Ukrainian gets the reply in Ukrainian.

## Outreach accounts

- A meeting booked or moved for a Jumpstart or Oracle outreach account changes that account in the outreach tracker: follow `.claude/references/jumpstart-outreach-tracker.md` in the same run (Honeywell, 2026-12-11: not-started → reached-out once the invite went out).
