# Rules for a group-3 ФОП, non-VAT payer (checked 2026-12-01)

Read at report time. Rewrite to current truth each year. Sources: dtkt = news.dtkt.ua article
number. tax.gov.ua and the Tax Code (ПКУ) text on zakon.rada.gov.ua refused automated reading in
2026, so ПКУ points are as the ДПС statements quoted by Дебет-Кредит and Бухплатформа put them.

## Form
- F0103309: наказ Мінфіну № 578 (19.06.2015) as worded by наказ № 57 (31.01.2025), in force
  since 20.02.2025; no newer edition as of 01.12.2026 (zakon.rada.gov.ua/laws/show/z0799-15,
  dtkt 110364).
- Cumulative from 1 January; the quarter's tax = row 12 − row 13, the levy = row 23 − row 24
  (ukr.net «9 місяців 2026» manual, dtkt 110364).
- Q1, half-year and 9 months have no annexes. The annual declaration adds Додаток 1 (ЄСВ, row 21),
  skipped only if an employer paid at least the minimum ЄСВ for every month (dtkt 110364, 107107).

## Rates and limits, 2026
- Single tax 5% (3% for a VAT payer), 15% on income over the limit (п. 293.3, 293.4).
- Military levy 1% of the same income, in the same declaration (rows 23–25) and paid on the same
  deadline; unchanged from 2025 (dtkt 110364, 114443).
- Limit 10 091 049 UAH = 1167 × the minimum wage at 01.01.2026, 8 647 UAH (dtkt 106205).
- No rule in force in 2026 makes a group-3 ФОП register for VAT (dtkt 113984). Bill № 14025 failed
  on 10.03.2026; check again for 2027.

## Deadlines
- Filing: 40 days after the quarter («Граничний термін» in the form list); a weekend moves it to
  the next working day (п. 49.20).
- Payment: 10 days after the statutory 40th day, not after a shifted one (п. 295.3, 57.1). 2026:
  Q1 11.05 / 20.05, H1 10.08 / 19.08, 9 months 09.11 / 19.11; the year 09.02 / 19.02.2027
  (computed).
- Own ЄСВ: 1 902.34 UAH a month (22% × 8 647); ДПС reads the quarterly deadline as the 19th of the
  following month (dtkt 106387).

## Late
- A first declaration for a period is «Звітна» even when late; «Звітна нова» replaces one before
  the deadline, «Уточнююча» corrects one after it (dtkt 69100, 116509).
- Late filing: 340 UAH, 1 020 UAH if a fine for the same violation was applied within the year
  (п. 120.1).
- Late payment: 5% of the late amount if paid within 30 days of the payment deadline, 10% after
  (п. 124.1, per ДПС via dtkt 113189); the same scale for the levy. Late filing does not move the
  payment deadline.
- Пеня from the 91st day after the payment deadline (пп. 129.1.3).
- Martial-law reliefs in 2026 cover only a payer who could not file because of the war and proves
  it (пп. 69.1), and self-corrections under ст. 50 (пп. 69.38); none for an ordinary late filer
  (dtkt 114701, 110699).

## Payment details (from the cabinet's «Реквізити», checked 2026-12-01)
Take them from the cabinet at report time (`__f3.requisites()`, IBANs grouped by 4); a difference
from this list, compared without spaces, is a change to report. Purpose of payment: `*;101;<РНОКПП>;<текст>;;;` (101 = сплата податків).

| Code | What | Recipient, ЄДРПОУ | IBAN |
|---|---|---|---|
| 18050400 | єдиний податок, Голосіївський р-н (UA80000000000126643) | ГУК (Головне УДКСУ) у м. Києві, 37993783 | UA058999980314080699000026002 |
| 11011700 | військовий збір, м. Київ (UA80000000000093317) | ГУК (Головне УДКСУ) у м. Києві, 37993783 | UA868999980313131029000026001 |
| 71040000 | ЄСВ | ГУ ДПС у м. Києві, 44116011 | UA708999980000355679204022615 |

- 2026 changes: the military-levy accounts (codes 11011000, 11011001, 11011600, 11011700,
  11011800) changed on 01.07.2026 under Law № 4908-IX, and since then they are paid only to the new
  ones; Kyiv's 2025 account was UA328999980313020198000026001 (Держказначейство via dtkt 112418).
  Single tax and ЄСВ kept their 2025 accounts.
- ДПС Київ publishes the full lists as XLSX at kyiv.tax.gov.ua/rahunki-dlya-splati-platejiv
  (a download: ask Alex first). Treasury accounts may change on 1 January: re-check each year.
- During the year, own ЄСВ payments show as «+» (advance) on the 2026 card; the liability is
  posted only by the annual declaration.
