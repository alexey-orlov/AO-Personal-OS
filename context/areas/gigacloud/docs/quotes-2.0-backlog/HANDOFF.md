# Квоти 2.0 — backlog kit

The Google Sheet **«Квоти 2.0 — беклог доопрацювань CRM»** ([open](https://docs.google.com/spreadsheets/d/1XGAka7wtCUNR8_kW1Kn0b1AFRrXiycfb7B9rvKUjYos/edit)) is built from this folder. It lives in Alex's Drive `_GigaCloud/Calls/`, next to the two call recordings, their transcripts (Google Docs), the requirements doc and Alex's «Product automation tasks.xlsx». Wiki page: [crm-quotes](../../crm-quotes.md).

## Tabs

- **Беклог** — the executive view: one row per task (title + one-line task, why, status, which call discussed it, owner, questions and dependencies, source), grouped as epics · point fixes · to discuss · closed; a three-line legend (sources, statuses, people and terms) under the title, each section's definition in its band.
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

- **IDs are stable:** Q-01, Q-02, … never renumbered when a row changes section; a new row takes the next free number. The section is the `sec` field: **E — епік** (a new price type, a whole new workflow, or a big new object model) · **T — точкове доопрацювання** (no new price types or calculation methods) · **D — до обговорення** (no solution proposed, or options not chosen; never invent the missing half) · **Z — закрито** (already works, rejected, or replaced by other rows).
- **Executive view:** the main tab is readable cold — plain words, a title that says what changes, one line of task and one of why (a user or business problem, not the task restated), at most three short points; acronyms explained where they appear; Creatio object and field names go to «Реалізація»; one name per thing (базовий продукт, підсумок, CRM-аналітик). Checked by a fresh-context reviewer holding only the sheet text (2026-11-30). Detail beyond that lives in the wiki and the transcripts.
- A discussed item states the verbal solution as the to-do; «Навіщо» is the user or business problem it solves.
- «Обговорено» says which call discussed it (18.11, 30.11) or «ні». «Статус» is one enumerated value (the dropdown) and alone drives the colour: Погоджено (in the doc or on a call) · Рішення озвучено (voiced on a call, no objection) · Пропозиція (a single solution proposed, not agreed yet) · Підтримано, оцінити (doc supports it, needs an estimate) · Не вирішено (D rows) · Вже працює · Відхилено · Замінено. In «Хто» the first name leads; «—» = nobody named by the sources.
- **Реалізація** copies Alex's tab: his «Х» becomes «Без змін», «Х (Окремої ціни нема)» «Окремої ціни немає»; a column with no source stays empty. Implementation detail from the calls is allowed, dated (18.11 / 30.11).
- Language: Ukrainian, like the requirements doc.

## Adding more of Alex's items

Alex's «Quotes 2.0» tab was merged on 2026-11-30 (map on «Джерела»). Its «Ongoing tasks» tab (the CRM task tracker with Jira links) holds more quote-area tasks that were not merged. For any new item: one row, «Джерело» names its origin; both a problem and a solution → E or T by the rule above, one missing → D as is. Then rebuild.
