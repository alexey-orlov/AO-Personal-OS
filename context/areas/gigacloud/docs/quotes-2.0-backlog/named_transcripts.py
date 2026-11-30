"""Make readable copies of the two Quotes 2.0 transcripts with speaker names.

Writes <out_dir>/<name>.txt for Drive, and prepends a one-line speaker map to the
raw pipeline transcript (so the call-pipeline's analysis sees the names too).
"""
import re
import sys
from pathlib import Path

TRANSCRIPTS = Path("/Users/olekorlov/Documents/GitHub/AO-Personal-OS/automations/call-pipeline/.work/transcripts")
OUT = Path(sys.argv[1])

CALLS = [
    {
        "raw": "20261118 100840-Quotes20part1.txt",
        "out": "Квоти 2.0 — транскрипт 18.11.2026.txt",
        "title": "Квоти 2.0: список кейсів, архітектура рішень, план робіт — 18.11.2026",
        "map": {"A": "Любомир", "B": "Ярослав", "C": "Олексій", "D": "Едік"},
    },
    {
        "raw": "20261130 170748-Quotes20part2.txt",
        "out": "Квоти 2.0 — транскрипт 30.11.2026.txt",
        "title": "Quotes 2.0: друга частина обговорення — 30.11.2026",
        "map": {"A": "Олексій", "B": "Лена", "C": "Любомир", "D": "Едік", "E": "Ярослав"},
    },
]

NOTE = ("Транскрипт AssemblyAI. Спікерів AssemblyAI позначає літерами; імена підставлені за змістом розмови: {legend}. "
        "На межах реплік розмітка іноді зсувається, а мова розпізнається одна на весь запис ({lang}), "
        "тому репліки іншою мовою передано наближено.")

for c in CALLS:
    raw_path = TRANSCRIPTS / c["raw"]
    text = raw_path.read_text(encoding="utf-8")
    m = re.match(r"\[detected language: (\w+)\]\n\n", text)
    lang = m.group(1) if m else "?"
    body = text[m.end():] if m else text
    legend = ", ".join(f"{k} — {v}" for k, v in c["map"].items())
    named = re.sub(r"^Speaker ([A-Z]):", lambda mm: c["map"].get(mm.group(1), "Speaker " + mm.group(1)) + ":", body, flags=re.M)
    (OUT / c["out"]).write_text(c["title"] + "\n\n" + NOTE.format(legend=legend, lang=lang) + "\n\n" + named, encoding="utf-8")
    # one-line speaker map for the pipeline's analysis, added once
    if "[speaker map" not in text:
        en = {"Любомир": "Lyubomyr Doroshenko (COO)", "Ярослав": "Yaroslav (CRM analyst)", "Олексій": "Alex Orlov (CPO)",
              "Едік": "Eduard (Edik) Kuznietsov (Product Lead)", "Лена": "Lena (business-process lead, runs the requirements doc)"}
        line = "[speaker map, inferred from the conversation: " + "; ".join(f"Speaker {k} = {en[v]}" for k, v in c["map"].items()) + "]\n"
        head, sep, rest = text.partition("\n\n")
        raw_path.write_text(head + "\n" + line + sep + rest, encoding="utf-8")
    print(OUT / c["out"])
