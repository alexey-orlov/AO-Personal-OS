# Квоти 2.0 — backlog kit

The Google Sheet **«Квоти 2.0 — беклог доопрацювань CRM»** ([open](https://docs.google.com/spreadsheets/d/1XGAka7wtCUNR8_kW1Kn0b1AFRrXiycfb7B9rvKUjYos/edit)) is built from this folder. It lives in Alex's Drive `_GigaCloud/Calls/`, next to the two call recordings, their transcripts (Google Docs) and the requirements doc. Wiki page: [crm-quotes](../../crm-quotes.md).

## Files

- `backlog_data.py` — every row and the «Джерела» tab. **The only place to edit content.**
- `build_backlog.py` — clears both tabs and rewrites them from the data file (values, merges, dropdown, status colours). Idempotent.
- `named_transcripts.py` — made the Drive copies of the transcripts with speaker names (one-off; raw transcripts stay in `automations/call-pipeline/.work/transcripts/`, never committed).

Rebuild:

```bash
GSHEETS_TOKEN=$HOME/Documents/GitHub/AO-Personal-OS/automations/gsheets/.work/token.json python3 context/areas/gigacloud/docs/quotes-2.0-backlog/build_backlog.py
```

## Rules the table follows (Alex, 2026-11-30)

- **E — епік:** a new price type, a whole new workflow, or a big new object model. **T — точкова доробка:** no new price types and no new calculation methods. **D — до обговорення:** a problem without an agreed solution, or a solution without a stated problem, or options not chosen; never invent the missing half. **Z — закрито:** already works, rejected, or replaced by other rows.
- A discussed item states the verbal solution as the to-do; «Навіщо» is one line on the problem it solves.
- «Обговорено» says which call discussed it (18.11, 30.11) or «ні». «Статус» is one enumerated value (the dropdown) and alone drives the colour: Погоджено · Рішення озвучено (voiced on a call, no objection) · Пропозиція (voiced, disputed or unfinished) · Підтримано, оцінити (doc supports it, calls did not discuss it) · Не вирішено (D rows) · Вже працює · Відхилено · Замінено. Nuance goes to «Відкрите / залежності»; several open points are a list, one bullet per line.
- Each row cites its doc item or call in «Джерело»; the «Джерела» tab maps every doc requirement to its rows.
- Language: Ukrainian, like the requirements doc; short cells.

## Adding Alex's ideas file

Alex's own Excel of quote ideas had not reached the Drive folder on 2026-11-30. When it does: one row per idea, «Джерело» = «Ідеї Олексія»; an idea with both a problem and a solution goes to E or T by the rule above, one missing either goes to D as is. Then rebuild.
