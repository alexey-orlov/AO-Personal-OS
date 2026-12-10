#!/usr/bin/env python3
"""
sync_core.py — deterministic brain for the calendar-sync automation.

Forward: SoftServe meetings -> SS: copies in Google. Busy blocks: busy time in Google and
GigaCloud -> "Busy" in SoftServe, busy time in SoftServe and personal Google -> "Busy" in
GigaCloud. run.py does the I/O (EventKit reader/writer, Google API); this module owns
everything that must be EXACT and testable. No network, stdlib only, single file.

Run isolated to avoid the macOS TCC import-scan of ~/Documents:
    python3 -I automations/calendar-sync/sync_core.py <subcommand>   # see main()

Subcommands (all JSON on stdin -> JSON on stdout unless noted):
  reconcile          source events + known copies -> {creates,updates,deletes,skips}
  extract            Google events -> our SS: copies vs native events
  reverse-sources    Google events -> busy slots to block in SoftServe
  eventkit-busy      Apple Calendar rows -> busy slots to block in the other work calendar
  gc-google-busy     Google events -> busy slots to block in GigaCloud
  reverse-reconcile  busy slots + known blocks -> writer commands (either work calendar)
  schedule           -> {in_window, is_open_hour, next_delay_seconds, ...}
  log-run            append one run record to the run-log (jsonl)
  daily-summary      aggregate UNREPORTED runs -> one Telegram message; mark reported
  commit             apply executed creates/updates/deletes to the ledger

Design notes:
  * OWA renders this SS mailbox in a non-Kyiv timezone (observed: US/Pacific).
    We self-calibrate: the skill passes OWA's displayed "current time" wall clock
    (`owa_now_wall`) alongside true `now_utc`; we derive the offset and convert
    every event to Europe/Kyiv. An explicit `owa_tz` (IANA) overrides and is
    DST-correct per-event. Getting this wrong = every event hours off.
  * We only ever touch Google events we created: each carries an `SS: ` prefix
    AND a hidden `[[ss-sync:<key>]]` marker. The ledger is the primary index;
    the marker lets us re-link if the ledger is lost.
"""

import sys
import json
import re
import hashlib
from datetime import datetime, timedelta, timezone, date
from zoneinfo import ZoneInfo

DEFAULT_CONFIG = {
    "days_ahead": 14,                       # this week + next week (2 full weeks)
    "prefix": "SS: ",
    "attendee": "orlov.alexej@gmail.com",   # sole attendee — never SS colleagues
    "softserve_email": "olekorlov@softserveinc.com",
    "tz": "Europe/Kyiv",
    "marker": "ss-sync",
    "match_overlap_minutes": 90,            # native-dup time tolerance
    "busy_title": "Busy",                   # placeholder title, SoftServe and GigaCloud alike
    "reverse_marker": "gcal-busy",          # SoftServe placeholders carry [[gcal-busy:<key>]] in notes
    "gc_marker": "busy-sync",               # GigaCloud placeholders carry [[busy-sync:<key>]] in notes
    "gc_email": "",                         # GigaCloud identity: a meeting GigaCloud holds isn't blocked there
    "gc_google_copy": "",                   # Google's copy of GigaCloud's calendar: never blocks GigaCloud
}
KEEP_LOG_DAYS = 30                          # reported run-log rows older than this are dropped

# Titles that mean "this meeting is off" — RU / UK / EN. Case-insensitive.
_CANCEL_RE = re.compile(
    r"^\s*(отмен[её]н[оаы]?|скасовано|відмінено|cancell?ed|canceled)\s*[:\-–]\s*",
    re.IGNORECASE | re.UNICODE,
)
_PREFIX_RE = re.compile(r"^\s*SS:\s*", re.IGNORECASE)
_WS_RE = re.compile(r"\s+")


# --------------------------------------------------------------------------- #
# small helpers
# --------------------------------------------------------------------------- #
def _utc(dt_iso):
    """Parse an ISO timestamp to an aware UTC datetime. Accepts trailing 'Z'."""
    s = dt_iso.strip().replace("Z", "+00:00")
    dt = datetime.fromisoformat(s)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def _naive(dt_iso):
    """Parse a naive wall-clock ISO string (no tz) -> naive datetime."""
    s = dt_iso.strip().replace("Z", "")
    # drop any offset if present; we want the wall clock only
    s = re.sub(r"[+\-]\d{2}:?\d{2}$", "", s)
    return datetime.fromisoformat(s)


def is_cancelled(title):
    return bool(_CANCEL_RE.match(title or ""))


def normalize_title(title):
    """Strip an SS:/cancel prefix, collapse whitespace, casefold — for keys/match."""
    t = title or ""
    t = _CANCEL_RE.sub("", t)
    t = _PREFIX_RE.sub("", t)
    t = _WS_RE.sub(" ", t).strip()
    return t.casefold()


def display_title(title):
    """The title we actually copy (cancel/SS prefixes removed, whitespace tidy)."""
    t = _PREFIX_RE.sub("", title or "")
    return _WS_RE.sub(" ", t).strip()


def _sha(*parts):
    h = hashlib.sha1("".join("" if p is None else str(p) for p in parts).encode("utf-8"))
    return h.hexdigest()


def content_hash(norm_title, start_kiev_iso, end_kiev_iso, location, join_url,
                 description="", resp="", transparency=""):
    # description carries note + organizer + participants + the user's RSVP; resp + transparency
    # carry the Busy/Free state. Any of these changing -> the copy is updated.
    return _sha(norm_title, start_kiev_iso, end_kiev_iso, location or "", join_url or "",
                description or "", resp or "", transparency or "")[:16]


_RID_RE = re.compile(r"/RID=(-?\d+)$")
_APPLE_EPOCH = 978307200   # 2001-01-01T00:00:00Z, the epoch of Apple's RID and Calendar.sqlitedb dates


def occurrence_utc(ev):
    """The ORIGINAL start of an occurrence, in UTC. A detached occurrence (one instance of a
    series that was moved or edited) carries it in its iCal id as '/RID=<seconds since 2001>';
    EventKit's occurrence date is the fallback, then the start."""
    m = _RID_RE.search(str(ev.get("ical_uid") or ""))
    if m:
        return datetime.fromtimestamp(int(m.group(1)) + _APPLE_EPOCH, timezone.utc)
    occ = ev.get("occurrence") or ev.get("start_wall")
    return _utc(occ) if occ else None


def source_key(ev, start_kiev):
    """PER-OCCURRENCE key from EventKit's external id (calendarItemExternalIdentifier).

    A series shares one external id, so a recurring or detached occurrence adds the UTC date of
    its ORIGINAL start (a detached one carries it as /RID=), and moving one occurrence, even to
    another day, updates its copy instead of re-creating it. For an Exchange account the external
    id is made by macOS, not the server's iCal UID: re-downloading the account (README, Resetting
    Apple Calendar's copy) gives every meeting a new one and re-creates every copy once
    (2026-12-10: 37 copies). Without an external id, the legacy key below is used."""
    uid = ev.get("ical_uid")
    if uid:
        base = "uid:" + _RID_RE.sub("", str(uid))
        if ev.get("recurring") or ev.get("detached") or _RID_RE.search(str(uid)):
            occ = occurrence_utc(ev) or start_kiev.astimezone(timezone.utc)
            base += "@" + occ.strftime("%Y%m%d")
        return base
    return legacy_key(ev, start_kiev)


def legacy_key(ev, start_kiev):
    """The key scheme used until 2026-12-10: EventKit's local id; else title + Kyiv date.

    A recurring series shares ONE EventKit id across every instance, so for recurring
    events we append the Kyiv date — otherwise weekly/daily occurrences collide on a single
    key and overwrite each other (one copy goes stale; the exact 'Weekly sync-up' bug).

    Date-in-key means a same-day reschedule is an UPDATE (key stable) while a cross-day move
    degrades to delete+create — both leave Google correct.
    """
    day = start_kiev.date().isoformat()
    if ev.get("owa_id"):
        base = "id:" + str(ev["owa_id"])
        return base + "@" + day if ev.get("recurring") else base
    return "td:" + _sha(normalize_title(ev.get("title", "")), day)[:16]


# --------------------------------------------------------------------------- #
# timezone self-calibration
# --------------------------------------------------------------------------- #
def owa_offset_minutes(owa_now_wall, now_utc):
    """OWA wall clock minus true UTC, rounded to the nearest 15 minutes.

    owa_now_wall: naive datetime shown by OWA ("current time" label).
    now_utc:      aware UTC datetime (true now).
    Returns int minutes (negative when OWA is behind UTC, e.g. -420 = PDT).
    """
    delta_min = (owa_now_wall - now_utc.replace(tzinfo=None)).total_seconds() / 60.0
    return int(round(delta_min / 15.0)) * 15


def to_kiev(start_wall, owa_tz, offset_min, tz):
    """Interpret an OWA-displayed wall time and return it in the target tz (aware)."""
    if owa_tz:
        aware = start_wall.replace(tzinfo=ZoneInfo(owa_tz))
    else:
        aware = (start_wall - timedelta(minutes=offset_min)).replace(tzinfo=timezone.utc)
    return aware.astimezone(ZoneInfo(tz))


def week_window(now_utc, days_ahead, tz):
    """[Monday 00:00 of this week, +days_ahead) in the target tz — 'this+next week'."""
    znow = now_utc.astimezone(ZoneInfo(tz))
    start = znow.replace(hour=0, minute=0, second=0, microsecond=0) - timedelta(days=znow.weekday())
    return start, start + timedelta(days=days_ahead)


# --------------------------------------------------------------------------- #
# Google payload
# --------------------------------------------------------------------------- #
_CONN_PREFIXES = ("join:", "join microsoft teams", "join on your computer", "join the meeting now",
                  "meeting id:", "passcode:", "phone conference id:", "video conference id",
                  "dial-in", "dial in", "find a local number", "one tap mobile",
                  "need help?", "for organizers:", "org help", "tenant id", "alternate vtc")
_STATUS_LABEL = {"accepted": "accepted", "declined": "declined", "tentative": "tentative", "needsAction": "no response"}


def clean_notes(raw):
    """Real meeting note only — drop the Teams/Zoom join boilerplate + confidentiality footer."""
    if not raw:
        return ""
    t = raw.replace("\r", "")
    for pat in (r"(?is)_{4,}.*?Microsoft Teams.*$", r"(?is)Microsoft Teams meeting.*$",
                r"(?is)_{4,}.*?Join Zoom.*$", r"(?is)Join Zoom Meeting.*$",
                r"(?is)[^\n]*is inviting you to a scheduled Zoom meeting.*$"):
        t = re.sub(pat, "", t)
    out = []
    for ln in t.split("\n"):
        s, low = ln.strip(), ln.strip().lower()
        if re.fullmatch(r"_{4,}", s) or re.fullmatch(r"\[.*\]", s):
            continue
        if any(low.startswith(p) for p in _CONN_PREFIXES):
            continue
        if "may contain confidential" in low or "strictly prohibited" in low:
            continue
        out.append(ln)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()


def build_description(ev):
    """Clean, human description: real note (if any) + organizer + participants with status."""
    blocks = []
    note = clean_notes(ev.get("notes"))
    if note:
        blocks.append(note)
    # The user's own RSVP, stated plainly — this is the honest "did I accept?" signal,
    # since Google forces the owner's attendee responseStatus to 'accepted' regardless.
    blocks.append("Your response: " + _STATUS_LABEL.get(ev.get("my_status") or "", "no response"))
    org, orgmail = (ev.get("organizer") or "").strip(), (ev.get("organizer_email") or "").strip()
    if org or orgmail:
        blocks.append("Organizer: " + ("%s <%s>" % (org, orgmail) if (org and orgmail) else (org or orgmail)))
    atts = ev.get("attendees") or []
    if atts:
        # EventKit returns attendees in an UNSTABLE order across reads — sort deterministically
        # so an identical roster yields an identical description (no phantom hourly updates).
        atts = sorted(atts, key=lambda a: ((a.get("name") or a.get("email") or "").casefold(),
                                           (a.get("email") or "").casefold()))
        lines = ["Participants (%d):" % len(atts)]
        for a in atts[:25]:
            nm = (a.get("name") or a.get("email") or "").strip()
            st = _STATUS_LABEL.get(a.get("status"), "")
            lines.append("  • " + nm + ((" — " + st) if st else ""))
        if len(atts) > 25:
            lines.append("  • (+%d more)" % (len(atts) - 25))
        blocks.append("\n".join(lines))
    return "\n\n".join(blocks)


def response_status(my):
    """SS participation -> Google attendee responseStatus.

    Crucially, an absent/unknown/unanswered RSVP maps to 'needsAction', NEVER to
    'accepted' — we must not assert an acceptance the user didn't make (the bug this
    fixes). NOTE: Google forces the calendar OWNER's responseStatus to 'accepted' on
    events they own, so this field is best-effort; the user-visible Busy/Free signal is
    carried by `transparency`, and the honest RSVP is spelled out in the description."""
    return {"accepted": "accepted", "declined": "declined",
            "tentative": "tentative", "needsAction": "needsAction"}.get(my or "", "needsAction")


def is_busy(my):
    """Block time only for meetings the user positively committed to: accepted or
    tentative -> Busy. Declined / not-yet-answered / unknown -> Free (don't hold time)."""
    return (my or "") in ("accepted", "tentative")


def build_payload(ev, start_kiev, end_kiev, cfg):
    """create_event/update_event params. The sync marker lives in extendedProperties (set by run.py),
    so the description stays clean."""
    join = ev.get("join_url")
    payload = {
        "summary": cfg["prefix"] + display_title(ev.get("title", "")),
        "attendees": [{"email": cfg["attendee"], "responseStatus": response_status(ev.get("my_status"))}],
        "location": join or ev.get("location") or "",
        "description": build_description(ev),
        "visibility": "private",
        "notificationLevel": "NONE",
        "timeZone": cfg["tz"],
        # Busy only for meetings the user positively committed to (accepted/tentative);
        # declined / unanswered / unknown -> Free, so they never silently hold the user's time.
        "transparency": "opaque" if is_busy(ev.get("my_status")) else "transparent",
    }
    if ev.get("all_day"):
        payload["allDay"] = True
        payload["startTime"] = start_kiev.date().isoformat()
        payload["endTime"] = end_kiev.date().isoformat()
    else:
        payload["startTime"] = start_kiev.isoformat()
        payload["endTime"] = end_kiev.isoformat()
    return payload


# --------------------------------------------------------------------------- #
# reconcile
# --------------------------------------------------------------------------- #
_OFFSET_RE = re.compile(r"(Z|[+\-]\d{2}:?\d{2})$")


def _to_tz(dt_iso, owa_tz, offset_min, tz):
    """One source time -> aware datetime in tz.

    A string that carries its own offset is an ABSOLUTE instant (the EventKit reader emits
    the Mac's local offset — Kyiv, CET or PST depending on where the Mac is): convert the
    instant, never re-read its wall clock as Kyiv time. Only an offset-less wall time (the
    legacy OWA scrape) goes through owa_tz / the calibrated offset."""
    s = dt_iso.strip()
    if _OFFSET_RE.search(s):
        return _utc(s).astimezone(ZoneInfo(tz))
    return to_kiev(_naive(s), owa_tz, offset_min, tz)


def _convert(ev, owa_tz, offset_min, cfg):
    return (_to_tz(ev["start_wall"], owa_tz, offset_min, cfg["tz"]),
            _to_tz(ev["end_wall"], owa_tz, offset_min, cfg["tz"]))


def _native_duplicate(ev, start_kiev, end_kiev, natives, cfg):
    """A pre-existing Google event that already represents this SS meeting."""
    nt = normalize_title(ev.get("title", ""))
    tol = timedelta(minutes=cfg["match_overlap_minutes"])
    ss = cfg["softserve_email"].casefold()
    for n in natives:
        if normalize_title(n.get("title", "")) != nt:
            continue
        try:
            nstart = _utc(n["start_kiev"])
        except Exception:
            continue
        if abs((nstart - start_kiev.astimezone(timezone.utc)).total_seconds()) > tol.total_seconds():
            continue
        people = [p.casefold() for p in (n.get("attendees") or [])]
        if n.get("organizer"):
            people.append(str(n["organizer"]).casefold())
        if any(ss in p for p in people):
            return True
    return False


def reconcile(inp):
    cfg = dict(DEFAULT_CONFIG)
    cfg.update(inp.get("config") or {})
    now_utc = _utc(inp["now_utc"])
    owa_tz = inp.get("owa_tz")
    offset_min = owa_offset_minutes(_naive(inp["owa_now_wall"]), now_utc) if inp.get("owa_now_wall") else 0
    win_start, win_end = week_window(now_utc, cfg["days_ahead"], cfg["tz"])

    # Existing copies we own: union of the ledger and any marker-tagged Google events. When
    # Google lists more than one copy for a key, the one the ledger points at is kept (else the
    # first listed); the deletion pass prunes the others as duplicates.
    existing = {}  # source_key -> {google_event_id, content_hash, start_kiev}
    for k, v in (inp.get("ledger") or {}).items():
        existing[k] = dict(v)
    live = {}      # source_key -> [copy, ...] as listed in Google
    for c in inp.get("google_copies") or []:
        if c.get("source_key"):
            live.setdefault(c["source_key"], []).append(c)
    for k, cs in live.items():
        cur = existing.setdefault(k, {})
        c = next((x for x in cs if x.get("google_event_id") == cur.get("google_event_id")), cs[0])
        cur.update({"google_event_id": c.get("google_event_id"),
                    "content_hash": c.get("content_hash", cur.get("content_hash")),
                    "start_kiev": c.get("start_kiev", cur.get("start_kiev"))})

    natives = inp.get("google_native") or []
    creates, updates, skips = [], [], []
    seen = set()

    for ev in inp.get("source_events") or []:
        start_kiev, end_kiev = _convert(ev, owa_tz, offset_min, cfg)
        key = source_key(ev, start_kiev)
        if key in seen:
            # two source items on one key (never seen in practice): keep them apart by start
            # time, so they don't overwrite one copy in turn on every run
            key += "~" + start_kiev.astimezone(timezone.utc).strftime("%H%M")
        seen.add(key)

        if is_cancelled(ev.get("title", "")) or ev.get("status") == "canceled":
            # handled in the deletion pass via `seen` exclusion; nothing to create. EventKit's
            # status catches a cancellation whose title carries no "Canceled:" prefix.
            seen.discard(key)
            continue

        # Key migration: a copy made under the legacy key (EventKit's local id) is adopted, not
        # re-created: it moves to the new key and is rewritten so Google carries the new key.
        prev_key = None
        if key not in existing:
            lk = legacy_key(ev, start_kiev)
            if lk != key and lk in existing and existing[lk].get("google_event_id"):
                existing[key] = existing.pop(lk)
                prev_key = lk

        payload = build_payload(ev, start_kiev, end_kiev, cfg)
        chash = content_hash(normalize_title(ev.get("title", "")),
                             start_kiev.isoformat(), end_kiev.isoformat(),
                             payload["location"], ev.get("join_url"),
                             payload["description"], payload["attendees"][0].get("responseStatus", ""),
                             payload.get("transparency", ""))
        rec = {"source_key": key, "content_hash": chash,
               "start_kiev": start_kiev.isoformat(), "title": payload["summary"]}

        if key in existing:
            cur = existing[key]
            if cur.get("content_hash") == chash and cur.get("google_event_id") and not prev_key:
                skips.append({"source_key": key, "reason": "up-to-date"})
            else:
                upd = {**rec, "google_event_id": cur.get("google_event_id"), "payload": payload}
                if prev_key:
                    upd["prev_key"] = prev_key
                updates.append(upd)
        elif _native_duplicate(ev, start_kiev, end_kiev, natives, cfg):
            skips.append({"source_key": key, "reason": "native-duplicate"})
        else:
            creates.append({**rec, "payload": payload})

    # Deletions: every copy we own — from the ledger AND the live Google read, deduped by
    # event id — whose source occurrence vanished (cancelled, removed, moved out of window),
    # is a stale duplicate left by the old shared-key scheme, or is a second live copy of a
    # current occurrence (reason "duplicate": the occurrence keeps the copy `existing` holds).
    # Deduping by event id (not by source_key) is what lets us prune BOTH copies when two
    # collided on one legacy key. Guards: never prune on an incomplete read, and never prune a
    # copy whose meeting starts before the time the read covers from (`source_from`, the read's
    # start; never earlier than Monday, so past weeks stay as they are): the read never looked
    # there, so it can't tell the meeting is gone. Until 2026-11-27 this guard used Monday while
    # the read started at "now", and every copy was deleted as soon as its meeting ended.
    deletes = []
    covered_from = win_start.astimezone(timezone.utc)
    if inp.get("source_from"):
        covered_from = max(covered_from, _utc(inp["source_from"]))
    if inp.get("source_complete", True):
        owned = {}   # google_event_id -> (source_key, start_kiev)
        for k, cur in existing.items():
            gid = cur.get("google_event_id")
            if gid:
                owned.setdefault(gid, (k, cur.get("start_kiev")))
        for c in inp.get("google_copies") or []:
            gid = c.get("google_event_id")
            if gid:
                owned.setdefault(gid, (c.get("source_key"), c.get("start_kiev")))
        updated_gids = {u["google_event_id"] for u in updates if u.get("google_event_id")}
        for gid, (key, sk) in owned.items():
            if gid in updated_gids:
                continue
            if key in seen:
                if gid == (existing.get(key) or {}).get("google_event_id"):
                    continue   # the copy a current source occurrence maps to -> keep
                reason = "duplicate"
            else:
                reason = "gone-or-cancelled"
            try:
                covered = sk is None or _utc(sk) >= covered_from
            except Exception:
                covered = True
            if covered:
                deletes.append({"source_key": key, "google_event_id": gid, "reason": reason})

    return {
        "owa_offset_minutes": offset_min,
        "window": {"start_kiev": win_start.isoformat(), "end_kiev": win_end.isoformat()},
        "creates": creates, "updates": updates, "deletes": deletes, "skips": skips,
        "counts": {"create": len(creates), "update": len(updates),
                   "delete": len(deletes), "skip": len(skips)},
    }


# --------------------------------------------------------------------------- #
# reverse leg: Google busy -> SS "Busy" placeholders (1:1, content-free)
# --------------------------------------------------------------------------- #
def _rev_hash(start_iso, end_iso):
    """Hash over the ABSOLUTE instants (UTC), not the raw strings — Google and EventKit render
    the same moment with different offsets, so we must normalize or an unchanged slot never skips."""
    def norm(s):
        try:
            return _utc(s).isoformat()
        except Exception:
            return s or ""
    return _sha(norm(start_iso), norm(end_iso))[:16]


def _ours(text, cfg):
    """A "Busy" block this sync wrote: SoftServe's carry the reverse marker, GigaCloud's the gc
    marker. Never a source of busy time in either direction, or a block would be blocked back
    (an SS meeting -> a GigaCloud block -> an SS block over the meeting it came from)."""
    t = text or ""
    return any("[[%s:" % m in t for m in (cfg.get("reverse_marker"), cfg.get("gc_marker")) if m)


def _google_is_busy(ev):
    """A timed, busy, not-cancelled, not-self-declined Google event = time the user actually holds."""
    if ev.get("status") == "cancelled":
        return False
    if not (ev.get("start") or {}).get("dateTime"):        # all-day events don't hold a time slot
        return False
    if ev.get("transparency") == "transparent":            # explicitly marked Free
        return False
    for a in ev.get("attendees") or []:
        if a.get("self") and a.get("responseStatus") == "declined":
            return False
    return True


def _google_is_ss_related(ev, cfg):
    """Anti-recursion (Loop A): skip our own forward copies AND events already on SS."""
    if _PREFIX_RE.match(ev.get("summary") or ""):                       # forward "SS: ..." copy
        return True
    if ((ev.get("extendedProperties") or {}).get("private") or {}).get("ssSync"):
        return True
    ss = cfg["softserve_email"].casefold()
    if ss in ((ev.get("organizer") or {}).get("email") or "").casefold():
        return True
    return any(ss in (a.get("email") or "").casefold() for a in (ev.get("attendees") or []))


def reverse_sources(inp):
    """Google events (each tagged with `_cal`) -> busy slots to block in SS, anti-recursion applied.
    A GigaCloud block seen through Google's copy of the GigaCloud feed (the source while GigaCloud's
    account is out of Apple Calendar) carries its marker in the description and is skipped."""
    cfg = dict(DEFAULT_CONFIG); cfg.update(inp.get("config") or {})
    out = []
    for ev in inp.get("events") or []:
        if not _google_is_busy(ev) or _google_is_ss_related(ev, cfg) or _ours(ev.get("description"), cfg):
            continue
        out.append({"key": "%s::%s" % (ev.get("_cal", ""), ev.get("id", "")),
                    "start": (ev.get("start") or {}).get("dateTime"),
                    "end": (ev.get("end") or {}).get("dateTime")})
    return {"busy_events": out}


def eventkit_busy(inp):
    """Events of a calendar read straight from Apple Calendar (ss-cal-read rows) -> busy slots for the
    calendar the blocks go to, by Google's rule: timed, not Free, not cancelled, not declined. Two
    directions use it: GigaCloud rows -> SoftServe blocks (the default) and SoftServe rows ->
    GigaCloud blocks (`target_email` = GigaCloud's address). A meeting with `target_email` among its
    people is already on the target calendar and is skipped; so is any Busy block this sync wrote.
    An unanswered invite blocks (only a decline frees the time), and EventKit's "notSupported"
    availability counts as busy: both are the safe side for the target calendar.
    Key "ek:<iCal UID>", plus the original start for an occurrence of a series (all of them share
    the UID), so a refresh never re-keys a slot. The key names no calendar or account: it sits in
    the notes of the placeholder, which anyone with full-details access to that calendar reads."""
    cfg = dict(DEFAULT_CONFIG); cfg.update(inp.get("config") or {})
    target = ((inp["target_email"] if "target_email" in inp else cfg["softserve_email"]) or "").casefold()
    out, keys = [], set()
    for e in inp.get("events") or []:
        if e.get("all_day") or not e.get("start") or not e.get("end"):
            continue
        if _ours(e.get("notes"), cfg):
            continue                                   # one of our own Busy blocks (anti-recursion)
        if e.get("availability") == "free" or e.get("status") == "canceled" or is_cancelled(e.get("title", "")):
            continue
        if e.get("my_status") == "declined":
            continue
        people = [e.get("organizer_email") or ""] + [a.get("email") or "" for a in e.get("attendees") or []]
        if target and any(target in p.casefold() for p in people):
            continue                                   # already on the target calendar itself
        key = "ek:%s" % (e.get("external_id") or e.get("uid") or "")
        if (e.get("recurring") or e.get("detached")) and e.get("occurrence"):
            key += "@" + _utc(e["occurrence"]).strftime("%Y%m%dT%H%M%SZ")
        if key in keys:
            continue                                   # one slot per key, or two placeholders fight over one
        keys.add(key)
        out.append({"key": key, "start": e["start"], "end": e["end"]})
    return {"busy_events": out}


def gc_google_busy(inp):
    """Google events (each tagged with `_cal`) -> busy slots to block in GigaCloud, by the rule
    SoftServe's blocks use (timed, not Free, not cancelled, not self-declined), minus: Google's copy
    of GigaCloud's own calendar (`gc_google_copy`), a SoftServe meeting or its SS: copy (SoftServe
    blocks GigaCloud straight from its own calendar), a meeting GigaCloud already holds (`gc_email`
    among its people), and any Busy block this sync wrote. Key "g:" + a hash of calendar and event
    id: it sits in the notes of the GigaCloud block, which GigaCloud colleagues with full-details
    access can read, so it must name no personal calendar or address."""
    cfg = dict(DEFAULT_CONFIG); cfg.update(inp.get("config") or {})
    gc = (cfg.get("gc_email") or "").casefold()
    copy = cfg.get("gc_google_copy") or ""
    out = []
    for ev in inp.get("events") or []:
        if copy and ev.get("_cal") == copy:
            continue                                   # GigaCloud itself, as Google sees it
        if not _google_is_busy(ev) or _google_is_ss_related(ev, cfg) or _ours(ev.get("description"), cfg):
            continue
        people = [(ev.get("organizer") or {}).get("email") or ""] + [a.get("email") or "" for a in ev.get("attendees") or []]
        if gc and any(gc in p.casefold() for p in people):
            continue                                   # already on GigaCloud itself
        out.append({"key": "g:" + _sha("%s::%s" % (ev.get("_cal", ""), ev.get("id", "")))[:16],
                    "start": (ev.get("start") or {}).get("dateTime"),
                    "end": (ev.get("end") or {}).get("dateTime")})
    return {"busy_events": out}


def reverse_reconcile(inp):
    """Busy slots + known placeholders -> {create, update, delete} writer commands, for either work
    calendar: SoftServe's blocks carry config `reverse_marker`, GigaCloud's run passes its gc marker
    there. (`ss_placeholders` / `ss_id` name the blocks and their ids in whichever calendar it is.)

    1:1 and content-free: each placeholder is just "Busy" at the slot's time, carrying a
    [[<marker>:<key>]] note so no leg reads it as busy time and we can re-link if the ledger is lost.
    Idempotency hash is over absolute instants; delete-guard mirrors the forward leg.
    `create_after` (an instant, optional): a slot that ended by then gets no new placeholder, so a
    first run never backfills the past part of the window; placeholders already there are kept."""
    cfg = dict(DEFAULT_CONFIG); cfg.update(inp.get("config") or {})
    title, mk = cfg.get("busy_title", "Busy"), cfg.get("reverse_marker", "gcal-busy")
    placeholders = inp.get("ss_placeholders") or []
    cutoff = _utc(inp["create_after"]) if inp.get("create_after") else None

    existing = {}   # key -> {ss_id, hash}
    for k, v in (inp.get("reverse_ledger") or {}).items():
        existing[k] = {"ss_id": v.get("ss_id"), "hash": v.get("hash")}
    on_ss = {}      # key -> placeholders read back from SS (more than one = duplicates)
    for p in placeholders:
        if p.get("key") and p.get("ss_id"):
            on_ss.setdefault(p["key"], []).append(p)
    # A slot keeps the placeholder the ledger points at while SS still has it; otherwise the
    # first one SS has (ledger lost, or its id vanished), and the ledger is re-pointed there.
    relinks = {}    # key -> {ss_id, hash} for run.py to write into the reverse ledger
    for k, ps in on_ss.items():
        cur = existing.setdefault(k, {})
        mine = next((p for p in ps if p["ss_id"] == cur.get("ss_id")), None)
        if mine is None:
            mine = ps[0]
            cur["ss_id"], cur["hash"] = mine["ss_id"], _rev_hash(mine.get("start"), mine.get("end"))
            relinks[k] = dict(cur)
        elif not cur.get("hash"):
            cur["hash"] = _rev_hash(mine.get("start"), mine.get("end"))

    seen, creates, updates, skips = set(), [], [], []
    for b in inp.get("busy_events") or []:
        key = b["key"]; seen.add(key)
        h = _rev_hash(b.get("start"), b.get("end"))
        cmd = {"key": key, "start": b.get("start"), "end": b.get("end"),
               "title": title, "marker": "[[%s:%s]]" % (mk, key), "hash": h}
        cur = existing.get(key)
        if cur and cur.get("ss_id"):
            if cur.get("hash") == h:
                skips.append({"key": key, "reason": "up-to-date"})
            else:
                updates.append({**cmd, "op": "update", "ss_id": cur["ss_id"]})
        elif cutoff and b.get("end") and _utc(b["end"]) <= cutoff:
            skips.append({"key": key, "reason": "ended"})
        else:
            creates.append({**cmd, "op": "create"})

    deletes = []
    if inp.get("source_complete", True):
        owned = {}   # ss_id -> key  (dedup so a stale duplicate placeholder is still pruned)
        for k, v in existing.items():
            if v.get("ss_id"):
                owned.setdefault(v["ss_id"], k)
        for p in placeholders:
            if p.get("ss_id"):
                owned.setdefault(p["ss_id"], p.get("key"))
        upd_ids = {u["ss_id"] for u in updates}
        for ssid, key in owned.items():
            if ssid in upd_ids:
                continue
            if key in seen:
                if ssid == (existing.get(key) or {}).get("ss_id"):
                    continue    # the placeholder this busy slot keeps
                # a second placeholder for a live slot: prune it, but keep the slot's ledger entry
                deletes.append({"op": "delete", "ss_id": ssid, "key": key, "duplicate": True})
                continue
            deletes.append({"op": "delete", "ss_id": ssid, "key": key})

    return {"creates": creates, "updates": updates, "deletes": deletes, "skips": skips,
            "relinks": relinks,
            "counts": {"create": len(creates), "update": len(updates),
                       "delete": len(deletes), "skip": len(skips)}}


# --------------------------------------------------------------------------- #
# schedule gate  (every 30 minutes around the clock, Mon–Fri, in the zone run.sh passes = the Mac's)
# Alex works with Europe and the US at once (moved to SF 2026-11-19), so every hour of a
# weekday counts; the gate only turns away stray weekend ticks launchd coalesces on wake.
# --------------------------------------------------------------------------- #
def schedule(inp):
    cfg = dict(DEFAULT_CONFIG)
    cfg.update((inp or {}).get("config") or {})
    now = _utc(inp["now_utc"]) if inp.get("now_utc") else datetime.now(timezone.utc)
    z = now.astimezone(ZoneInfo(cfg["tz"]))
    in_window = z.weekday() <= 4
    secs = 1800 - ((z.minute % 30) * 60 + z.second)    # to the next :00 / :30 tick
    if secs <= 0:
        secs += 1800
    return {
        "tz_now": z.isoformat(),
        "weekday": z.weekday(),
        "hour": z.hour,
        "in_window": in_window,
        "is_open_hour": z.hour == 8 and z.weekday() <= 4,   # 08:00 and 08:30 both; the summary goes once
        "next_delay_seconds": max(60, min(1800, secs)),
    }


# --------------------------------------------------------------------------- #
# run-log + daily summary
# --------------------------------------------------------------------------- #
def _read_jsonl(path):
    rows = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    rows.append(json.loads(line))
    except FileNotFoundError:
        pass
    return rows


def log_run(inp):
    path = inp["path"]
    rec = {
        "ts": inp.get("ts") or datetime.now(timezone.utc).isoformat(),
        "ok": bool(inp.get("ok", False)),
        "added": int(inp.get("added", 0)),
        "modified": int(inp.get("modified", 0)),
        "deleted": int(inp.get("deleted", 0)),
        "rev_added": int(inp.get("rev_added", 0)),        # reverse leg: SS 'Busy' placeholders
        "rev_modified": int(inp.get("rev_modified", 0)),
        "rev_deleted": int(inp.get("rev_deleted", 0)),
        "gc_added": int(inp.get("gc_added", 0)),          # GigaCloud leg: GigaCloud 'Busy' placeholders
        "gc_modified": int(inp.get("gc_modified", 0)),
        "gc_deleted": int(inp.get("gc_deleted", 0)),
        "error": inp.get("error"),
        "reported": False,
    }
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return {"ok": True, "logged": rec["ts"]}


def daily_summary(inp):
    path = inp["path"]
    rows = _read_jsonl(path)
    pending = [r for r in rows if not r.get("reported")]
    attempts = len(pending)
    ok = sum(1 for r in pending if r.get("ok"))
    events = sum(int(r.get("added", 0)) + int(r.get("modified", 0)) for r in pending)
    deleted = sum(int(r.get("deleted", 0)) for r in pending)
    rev = sum(int(r.get("rev_added", 0)) + int(r.get("rev_modified", 0)) for r in pending)
    rev_del = sum(int(r.get("rev_deleted", 0)) for r in pending)
    gcb = sum(int(r.get("gc_added", 0)) + int(r.get("gc_modified", 0)) for r in pending)
    gc_del = sum(int(r.get("gc_deleted", 0)) for r in pending)
    msg = "SoftServe calendar sync: %d attempts, %d successful. %d events added/modified." % (
        attempts, ok, events)
    if deleted:
        msg += " %d removed." % deleted
    if rev or rev_del:
        msg += "\nGoogle+GigaCloud→SS busy-blocks: %d added/updated%s." % (
            rev, (", %d removed" % rev_del) if rev_del else "")
    if gcb or gc_del:
        msg += "\nSS+Google→GigaCloud busy-blocks: %d added/updated%s." % (
            gcb, (", %d removed" % gc_del) if gc_del else "")
    errs = [r for r in pending if r.get("error")]
    if errs:
        msg += "\n\nErrors:"
        for r in errs[:5]:
            msg += "\n- %s: %s" % (r.get("ts", "?")[:16], str(r["error"])[:200])
        if len(errs) > 5:
            msg += "\n- (+%d more)" % (len(errs) - 5)

    if not inp.get("dry_run"):
        # Rows already reported are kept for KEEP_LOG_DAYS, then dropped: since 2026-12-10 a run
        # follows every calendar change, so the log no longer grows by a steady 48 rows a day.
        cutoff = datetime.now(timezone.utc) - timedelta(days=int(inp.get("keep_days", KEEP_LOG_DAYS)))
        kept = []
        for r in rows:
            try:
                old = r.get("reported") and _utc(r.get("ts", "")) < cutoff
            except ValueError:
                old = False
            if not old:
                r["reported"] = True
                kept.append(r)
        with open(path, "w", encoding="utf-8") as f:
            for r in kept:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return {"message": msg, "attempts": attempts, "ok": ok,
            "events": events, "deleted": deleted, "had_errors": bool(errs)}


# --------------------------------------------------------------------------- #
# ledger commit
# --------------------------------------------------------------------------- #
def commit(inp):
    path = inp["path"]
    try:
        with open(path, "r", encoding="utf-8") as f:
            ledger = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        ledger = {}
    applied = inp.get("applied") or {}
    now = datetime.now(timezone.utc).isoformat()
    for item in (applied.get("creates") or []) + (applied.get("updates") or []):
        k = item["source_key"]
        if item.get("prev_key"):          # a copy adopted from its legacy key
            ledger.pop(item["prev_key"], None)
        ledger[k] = {
            "google_event_id": item.get("google_event_id"),
            "content_hash": item.get("content_hash"),
            "start_kiev": item.get("start_kiev"),
            "title": item.get("title"),
            "last_synced": now,
        }
    for item in applied.get("deletes") or []:
        ledger.pop(item.get("source_key"), None)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(ledger, f, ensure_ascii=False, indent=2, sort_keys=True)
    return {"ok": True, "entries": len(ledger)}


# --------------------------------------------------------------------------- #
# extract — split a connector list_events payload into our copies vs natives
# --------------------------------------------------------------------------- #
def extract(inp):
    """Parse Google events (as returned by the connector's list_events) into:
      google_copies  — ours (description carries the [[marker:key]] tag)
      google_native  — everything else (candidates for native-duplicate match)
    Keeps the gid/source_key/hash binding exact so updates/deletes never go astray.
    """
    cfg = dict(DEFAULT_CONFIG)
    cfg.update((inp or {}).get("config") or {})
    key_re = re.compile(r"\[\[%s:([^\]]+)\]\]" % re.escape(cfg["marker"]))
    hash_re = re.compile(r"\[\[ss-hash:([^\]]+)\]\]")
    copies, natives = [], []
    for e in inp.get("events") or []:
        start = (e.get("start") or {}).get("dateTime") or (e.get("start") or {}).get("date")
        end = (e.get("end") or {}).get("dateTime") or (e.get("end") or {}).get("date")
        ep = ((e.get("extendedProperties") or {}).get("private") or {})
        key, chash = ep.get("ssSync"), ep.get("ssHash")
        if not key:                                    # fallback: legacy in-description marker
            m = key_re.search(e.get("description") or "")
            if m:
                key = m.group(1)
                hh = hash_re.search(e.get("description") or "")
                chash = hh.group(1) if hh else None
        if key:
            copies.append({"google_event_id": e.get("id"), "source_key": key,
                           "content_hash": chash, "start_kiev": start, "title": e.get("summary")})
        else:
            atts = [a.get("email") for a in (e.get("attendees") or []) if a.get("email")]
            natives.append({"title": e.get("summary"), "start_kiev": start, "end_kiev": end,
                            "attendees": atts, "organizer": (e.get("organizer") or {}).get("email")})
    return {"google_copies": copies, "google_native": natives}


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
_COMMANDS = {
    "reconcile": reconcile,
    "extract": extract,
    "reverse-sources": reverse_sources,
    "eventkit-busy": eventkit_busy,
    "gc-google-busy": gc_google_busy,
    "reverse-reconcile": reverse_reconcile,
    "schedule": schedule,
    "log-run": log_run,
    "daily-summary": daily_summary,
    "commit": commit,
}


def main(argv):
    if len(argv) < 2 or argv[1] not in _COMMANDS:
        sys.stderr.write("usage: sync_core.py {%s} < input.json\n" % "|".join(_COMMANDS))
        return 2
    raw = sys.stdin.read().strip()
    inp = json.loads(raw) if raw else {}
    out = _COMMANDS[argv[1]](inp)
    sys.stdout.write(json.dumps(out, ensure_ascii=False, indent=2))
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
