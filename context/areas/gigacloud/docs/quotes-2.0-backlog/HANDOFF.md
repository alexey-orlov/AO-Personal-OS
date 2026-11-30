# Квоти 2.0 — backlog kit

The Google Sheet **«Квоти 2.0 — беклог доопрацювань CRM»** ([open](https://docs.google.com/spreadsheets/d/1XGAka7wtCUNR8_kW1Kn0b1AFRrXiycfb7B9rvKUjYos/edit)) is built from this folder. It lives in Alex's Drive `_GigaCloud/Calls/`, next to the two call recordings, their transcripts (Google Docs), the requirements doc and Alex's «Product automation tasks.xlsx». Wiki page: [crm-quotes](../../crm-quotes.md).

## Tabs

- **Беклог** — the executive view: one row per task (title + one-line task, why, status, which call discussed it, owner, open questions, source), grouped as epics · point fixes · to discuss · closed.
- **Реалізація** — Alex's four implementation columns from his «Quotes 2.0» tab (catalogue changes · how the price is created · how it gets into the quote · sales-margin question) for every E and T row, plus any D row with data.
- **Джерела** — the calls, the doc and Alex's tab, with links; every doc requirement and every case of Alex's tab mapped to its rows.

## Files

- `backlog_data.py` — every row, its `impl` columns and the «Джерела» content. **The only place to edit content.**
- `build_backlog.py` — clears the three tabs and rewrites them from the data file (values, merges, dropdown, status colours). Idempotent.
- `named_transcripts.py` — made the Drive copies of the transcripts with speaker names (one-off; raw transcripts stay in `automations/call-pipeline/.work/transcripts/`, never committed).

Rebuild:

```bash
GSHEETS_TOKEN=$HOME/Documents/GitHub/AO-Personal-OS/automations/gsheets/.work/token.json python3 context/areas/gigacloud/docs/quotes-2.0-backlog/build_backlog.py
```

## Rules the table follows (Alex, 2026-11-30)

- **E — епік:** a new price type, a whole new workflow, or a big new object model. **T — точкова доробка:** no new price types and no new calculation methods. **D — до обговорення:** no agreed solution yet (a problem without a solution, a solution without a stated problem, or options not chosen); never invent the missing half. **Z — закрито:** already works, rejected, or replaced by other rows.
- **Executive view:** the main tab is readable cold — plain words, a short title, one line of task and one of why, at most three short open points; Creatio object and field names go to «Реалізація». Detail beyond that lives in the wiki and the transcripts.
- A discussed item states the verbal solution as the to-do; «Навіщо» is the user or business problem it solves.
- «Обговорено» says which call discussed it (18.11, 30.11) or «ні». «Статус» is one enumerated value (the dropdown) and alone drives the colour: Погоджено · Рішення озвучено (voiced on a call, no objection) · Пропозиція (voiced or written by Alex, not agreed yet) · Підтримано, оцінити (doc supports it, calls did not discuss it) · Не вирішено (D rows) · Вже працює · Відхилено · Замінено.
- **Реалізація** copies Alex's tab: his «Х» becomes «Без змін», «Х (Окремої ціни нема)» «Окремої ціни немає»; a column with no source stays empty. Implementation detail from the calls is allowed, dated (18.11 / 30.11).
- Language: Ukrainian, like the requirements doc.

## Adding more of Alex's items

Alex's «Quotes 2.0» tab was merged on 2026-11-30 (map on «Джерела»). Its «Ongoing tasks» tab (the CRM task tracker with Jira links) holds more quote-area tasks that were not merged. For any new item: one row, «Джерело» names its origin; both a problem and a solution → E or T by the rule above, one missing → D as is. Then rebuild.
