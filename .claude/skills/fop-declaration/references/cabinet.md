# Electronic Cabinet map for F0103309 (walked 2026-12-01)

Rewrite to current truth when the cabinet changes; reasons go to `decisions.md`.

## Pages

| Page | Path | Use |
|---|---|---|
| Перегляд звітності | `/vreporting` | filed documents of the year: `__f3.list()` |
| Filed document | `/vreporting/view/<year>/<id>` | PDF drawn on canvas, no text: § Reading a filed declaration |
| Введення звітності | `/reporting/doc` | drafts of the selected period; toolbar Створити · Вилучити · Редагувати · Підписати · Відправити |
| Form list | `/reporting/doc/new` | forms for the period, with «Граничний термін» (filing deadline) |
| Creation dialog | `/reporting/doc/newadd` | Стан документа, Номер однотипного документа (2+ means a draft exists), Код ДПІ, fill options, annexes |
| Editor | `/reporting/doc/<year>/<id>` | toolbar: «Зберегти», ✓, ↻, print, export, import, 🔑 sign, ✈ send, ?, «Старий редактор», ✕; «Авто розрахунок» ticked |
| Стан розрахунків з бюджетом | `/tax-account` | per payment code: overpaid «+», debt «−», пеня, «Реквізити» |

Logged out, the landing page shows a «Вхід» link; logged in, the header shows the РНОКПП and name.

## Periods

Dropdown labels, with a Latin i inside: Q1 «I квартал», Q2 «Пiврiччя», Q3 «9 мiсяцiв», Q4 «Рiк».
The form ticks the matching box: «I квартал», «півріччя», «три квартали», «рік». The 2026
declarations were filed under exactly these labels.

## DPS prefill («Заповнити на основі даних ДПС»), as seen 2026-12-01

Right as it comes: name, РНОКПП, phone, ДПІ, the five KVEDs (62.02, 63.11, 62.01, 62.09, 70.22),
the signer block, «Дата подання» = today, «Звітна» and the period box, and rows 13 and 24, which
carry the previous declaration's rows 12 and 23.

Wrong or empty, typed every time (labels for `__f3.focusText`):
- row 9 «Фактична чисельність найманих працівників»: empty → `0` (`__f3.focus('9')`)
- «Адреса електронної пошти»: empty → `orlov.alexej@gmail.com`
- «Податкова адреса»: comes with the street's old name, «УКРАЇНА, 03150, М.КИЇВ, ГОЛОСІЇВСЬКИЙ
  Р-Н, ВУЛ. ГОРЬКОГО, БУД. 160, КВ.16» → type it as in Alex's filed declarations: `УКРАЇНА, МІСТО
  КИЇВ, ГОЛОСІЇВСЬКИЙ Р-Н, ВУЛ. АНТОНОВИЧА, БУД. 160, КВ. 16`

## Editor behaviour

- Fields carry no name or id; `f3.js` finds each by the row-code cell of its row («9» employees,
  «06» income at 5%, «09» the 15% tax; the two are different rows).
- Type by focus + select (script), real typing, then Tab. Tab runs the auto-calculation of 08,
  11, 12, 14.1, 14, 23 and 25; never type into those. Decimal point «.»; values display with
  spaces between thousands.
- «Зберегти» returns to the list. The status tooltip «Перевірено» means the form's own check
  passed. Clicking a row only selects it; «Редагувати» opens it.

## Reading a filed declaration

The view draws the PDF on canvas, and the page's API (`/ws/api/regdoc/...`) answers 401 without the
session's bearer token: never extract tokens. Read it with zoom:
- in `/vreporting` click the row; the scroll container is the div whose class contains
  `grab-to-pan`;
- at a 1568×768 frame, `scrollTop = 2180` with zoom region `[330,240,1500,768]` shows rows 05–14.1
  (06, 08, 11, 12, 13), and `scrollTop = 3740` shows rows 23–25. Another window size shifts these;
- `calc.py` flags it when rows 12/23 are not 5%/1% of row 06.

## Q4 / annual declaration (not walked yet)

Period «Рiк». It adds Додаток 1 (F0133109: ЄСВ by month, which feeds row 21). Додаток 2
(F0133209, мінімальне податкове зобов'язання) concerns agricultural land and is not Alex's. The
first annual run walks Додаток 1 and then rewrites this section.
