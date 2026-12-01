---
name: fop-declaration
description: Fill Alex's quarterly single-tax declaration as a group-3 ФОП (form F0103309, «Податкова декларація платника єдиного податку – фізичної особи – підприємця») in the DPS Electronic Cabinet (cabinet.tax.gov.ua) through his logged-in Chrome, and leave it as a saved draft that he signs and sends himself. Turns the quarter's income into the year-to-date figure the form wants, creates the draft for the right period, types the income, lets the form compute the 5% single tax and the 1% military levy, checks every computed row against an independent calculation, saves the draft and reports what is due and by when. Use on /fop-declaration, "заполни декларацию ФОП", "декларация за Q3", "заповни декларацію єдиного податку", "налоги ФОП за квартал", "fill my tax declaration", or when Alex gives a quarter's income (and maybe his own tax figure) for the tax cabinet.
disable-model-invocation: false
user-invocable: true
---

# ФОП group-3 declaration → Електронний кабінет (draft only)

`scripts/f3.js` drives the cabinet pages; `scripts/calc.py` does the math independently. The UI
map and the prefill quirks are in `references/cabinet.md`; rates, deadlines and late-filing
consequences, with sources, in `references/rules.md`; the reasons behind the rules in
`references/decisions.md`.

## Hard rules

- **Draft only.** Never press «Підписати» or «Відправити», never apply a key, never «Вилучити» a
  document. Alex signs and sends himself.
- **Never log in for Alex.** Signing in takes his КЕП or Дія.Підпис: ask him and wait.
- **Row 06 is cumulative from 1 January.** Alex usually gives the quarter alone. If his message
  does not say which, ask, showing both outcomes from `calc.py`.
- **One declaration per period.** Already filed for the period (`/vreporting`) → stop and ask: a
  correction is another document type (звітна нова before the deadline, уточнююча after). A draft
  already there (`/reporting/doc`) → open it instead of creating a second one.
- **Stop on any mismatch:** a form row that differs from `calc.py`, rows 13/24 empty after Q1,
  income at 15% or 3%, a changed group, KVED list or tax office.

## Run

1. **Inputs.** Year and quarter (default: the last ended quarter with nothing filed), Alex's
   income figure and whether it is the quarter or year-to-date, his own tax figure if given.
2. **Open.** Load the Chrome tools in one ToolSearch call. New tab →
   `https://cabinet.tax.gov.ua/vreporting`, paste `scripts/f3.js`, run `__f3.loggedIn()`. False →
   one widget round: ask Alex to log in, plus any open input question. Then reload and paste
   again. Move only with `await __f3.go('<menu label>')`, which keeps the helper; if
   `typeof __f3` is ever `'undefined'`, paste it again.
3. **State.** `__f3.list()` on `/vreporting` lists the year's filed F0103309 with their period:
   «I квартал», «Пiврiччя», «9 мiсяцiв», «Рiк». For a quarter-only figure, read the previous
   declaration's rows 06, 12 and 23 as `references/cabinet.md` § Reading a filed declaration says
   (Q1: zeros).
4. **Calc.** `python3 scripts/calc.py --income <figure> --basis q|ytd --prev-income <prev 06>
   [--estimate <his tax>]`. Ask about the basis now if it is still open.
5. **Create.** `await __f3.go('Введення звітності')`, then `await __f3.period('<label>')`. A draft
   listed → click its row, «Редагувати», go to 6. Otherwise `await __f3.createDialog()` and expect
   «звітний документ», ДПІ «26 М.КИЇВ» / «50 ГУ ДПС У М.КИЄВІ, ЦЕНТРАЛЬНА ДПІ», «[x] Заповнити на
   основі даних ДПС», no annex ticked (Q4: cabinet.md). Note the «Граничний термін». Click the
   dialog's «Створити» once (find → ref).
6. **Fill.** One browser_batch: `__f3.focus('06')` → type the year-to-date income with a dot
   (`1234567.89`) → Tab; `__f3.focus('9')` → `0` → Tab; then every header value that
   `cabinet.md` § DPS prefill lists as wrong: `__f3.focusText('<label>')` → type → Tab.
7. **Check.** `__f3.read()`: every row equals `calc.py`; rows 13/24 equal the previous rows 12/23;
   `marks` = «Звітна» + the period box; KVEDs and header as in `cabinet.md`. Otherwise stop.
8. **Save.** Click «Зберегти» (first toolbar button) once. The list shows the draft with status
   «Перевірено» and no receipt. Reopen it and run `__f3.read()` once more.
9. **Report** in chat: rows 06, 08, 11–14, 23–25; due for the quarter = row 14 (єдиний податок,
   code 18050400) + row 25 (військовий збір, 11011700); Alex's estimate against it and the 6% base
   his figure implies; the filing deadline («Граничний термін») and payment deadline (+10 days)
   and, if today is past them, the consequences from `rules.md`; on
   `__f3.go('Стан розрахунків з бюджетом')`, `await __f3.requisites()` gives what is prepaid and
   the payment details (compare the IBANs with `rules.md` § Payment details and flag any change);
   "draft saved, not signed or sent". Leave the draft open in the editor if Alex wants to review
   and send it; otherwise close the tab.
