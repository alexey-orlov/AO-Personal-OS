#!/usr/bin/env python3
"""split_entries.py — bill per-account hours by slicing Clockify entries.

    ./split_entries.py --entries raw.json --alloc allocation.json -o entries.json

When Alex gives hours per account (each with its Workday PID) rather than per
entry, a mixed entry ("Personalizing offering for the customers", 5:50) has to
land partly on several projects. The allocation file says how, entry by entry;
this script cuts each entry into consecutive slices of its own time window and
sets "pr" on every slice, so report_build.py puts each slice in its project's
block. It writes nothing unless:

  * every split key matches exactly one entry ("dd/mm/yyyy HH:MM" = date + start);
  * each entry's slices add up to its duration to the second (a null slice takes
    the remainder, at most one per entry);
  * every PR it routes to is either "rest" or listed in "targets", and each
    target PR totals exactly its target, so the summary tab shows Alex's hours,
    not an approximation;
  * the grand total equals the source's.

Entries the allocation does not mention go whole to "rest". An unsplit entry
keeps its printed start/end; a split one keeps its first start and last end, and
the cut points in between come from the slice durations.

Allocation file (see .work/allocation-<YYYY-MM>.json):
  {"rest": "PR-58146",
   "targets": {"PR-59236": "8:30", ...},
   "split": {"26/11/2026 09:30": [["PR-59236", "2:30"], ["PR-58971", "1:50"],
                                  ["PR-53232", null]], ...}}
"""
import argparse
import json
import sys
from datetime import timedelta


def die(msg):
    sys.exit(f'split_entries: {msg}')


def td(s):
    parts = [int(x) for x in s.split(':')]
    if len(parts) == 2:
        parts.append(0)
    h, m, sec = parts
    return timedelta(hours=h, minutes=m, seconds=sec)


def fmt(t):
    s = int(t.total_seconds())
    return f'{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}'


def clock(t):
    """Time of day for a cut point; wraps past midnight like the entry itself."""
    return fmt(timedelta(seconds=int(t.total_seconds()) % 86400))


def key(e):
    return f"{e['date']} {e['start'][:5]}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--entries', required=True, help='entries JSON from pdf_parse / clockify_fetch')
    ap.add_argument('--alloc', required=True, help='allocation JSON (rest, targets, split)')
    ap.add_argument('-o', '--out', required=True)
    a = ap.parse_args()

    src = json.load(open(a.entries))
    alloc = json.load(open(a.alloc))
    rest = alloc['rest']
    split = alloc.get('split', {})
    targets = {pr: td(v) for pr, v in alloc.get('targets', {}).items()}

    by_key = {}
    for e in src['entries']:
        by_key.setdefault(key(e), []).append(e)
    for k in split:
        n = len(by_key.get(k, []))
        if n != 1:
            die(f'split key {k!r} matches {n} entries; expected exactly 1')

    out, totals = [], {}
    for e in src['entries']:
        k = key(e)
        plan = split.get(k, [[rest, None]])
        unknown = [pr for pr, _ in plan if pr != rest and pr not in targets]
        if unknown:
            die(f'{k}: routes to {unknown}, which is neither "rest" nor in "targets"')
        dur = td(e['dur'])
        nulls = [i for i, (_, d) in enumerate(plan) if d is None]
        if len(nulls) > 1:
            die(f'{k}: more than one remainder (null) slice')
        fixed = sum((td(d) for _, d in plan if d is not None), timedelta())
        if nulls:
            left = dur - fixed
            if left <= timedelta():
                die(f'{k}: fixed slices ({fmt(fixed)}) leave nothing of the entry ({e["dur"]})')
            plan = [(pr, fmt(left) if d is None else d) for pr, d in plan]
        elif fixed != dur:
            die(f'{k}: slices add up to {fmt(fixed)}, the entry is {e["dur"]}')

        if len(plan) == 1:
            pieces = [dict(e, pr=plan[0][0])]
        else:
            pieces, t = [], td(e['start'])
            for i, (pr, d) in enumerate(plan):
                last = i == len(plan) - 1
                pieces.append(dict(e, pr=pr, dur=fmt(td(d)), start=clock(t),
                                   end=e['end'] if last else clock(t + td(d))))
                t += td(d)
            pieces.reverse()                      # the source runs newest first
        for p in pieces:
            totals[p['pr']] = totals.get(p['pr'], timedelta()) + td(p['dur'])
        out.extend(pieces)

    want = sum((td(e['dur']) for e in src['entries']), timedelta())
    got = sum((td(p['dur']) for p in out), timedelta())
    if got != want:
        die(f'grand total moved: {fmt(got)} after splitting, {fmt(want)} in the source')
    off = {pr: (fmt(totals.get(pr, timedelta())), fmt(t)) for pr, t in targets.items()
           if totals.get(pr, timedelta()) != t}
    if off:
        die(f'target(s) missed (got, want): {off}')

    with open(a.out, 'w') as fh:
        json.dump({'source': f"{src.get('source', '?')}+split", 'period_total': fmt(got),
                   'entries': out}, fh, indent=1, ensure_ascii=False)
    for pr, t in sorted(totals.items(), key=lambda x: -x[1]):
        print(f'  {pr:10} {fmt(t)}{"  (rest)" if pr == rest else ""}', file=sys.stderr)
    print(f'split_entries: {len(src["entries"])} entries -> {len(out)} slices, '
          f'total {fmt(got)} unchanged, all targets met', file=sys.stderr)


if __name__ == '__main__':
    main()
