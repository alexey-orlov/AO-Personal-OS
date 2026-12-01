#!/usr/bin/env python3
"""Independent calculation of the group-3 rows of F0103309 (non-VAT payer: 5% + military levy 1%).

The declaration is cumulative from 1 January, so the quarter's income is added to the
previous declaration's row 06. Every amount is rounded half-up to kopecks, as the form does.

  calc.py --income 300000 --basis q   --prev-income 650000.50     # figure is the quarter only
  calc.py --income 950000.50 --basis ytd --prev-income 650000.50  # figure is Jan..end of quarter
  calc.py --income 300000 --prev-income 650000.50                 # basis unknown: prints both
  options: --prev-ep / --prev-vz  rows 13 / 24 as the form prefilled them (checked against 5% / 1%
           of --prev-income); --estimate  Alex's own tax figure, compared with the result.
Q1: --prev-income 0.
"""
import argparse
from decimal import Decimal as D, ROUND_HALF_UP

K = D("0.01")


def r(x):
    return x.quantize(K, ROUND_HALF_UP)


def rows(ytd, prev_ep, prev_vz):
    r06 = r(ytd)
    r11 = r(r06 * D("0.05"))
    r23 = r(r06 * D("0.01"))
    return {"06": r06, "08": r06, "11": r11, "12": r11, "13": prev_ep, "14.1": r11 - prev_ep,
            "14": r11 - prev_ep, "23": r23, "24": prev_vz, "25": r23 - prev_vz}


def show(title, ytd, prev_income, prev_ep, prev_vz, estimate):
    t = rows(ytd, prev_ep, prev_vz)
    print(f"== {title}: row 06 = {t['06']}, quarter income = {t['06'] - prev_income}")
    print("   " + "  ".join(f"{k}={v}" for k, v in t.items()))
    pay = t["14"] + t["25"]
    print(f"   payable for the quarter: single tax {t['14']} + military levy {t['25']} = {pay}")
    if estimate is not None:
        print(f"   vs estimate {estimate}: difference {r(estimate - pay)}; "
              f"estimate / 6% = {r(estimate / D('0.06'))}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--income", type=D, required=True)
    p.add_argument("--basis", choices=["q", "ytd", "both"], default="both")
    p.add_argument("--prev-income", type=D, required=True, help="row 06 of the previous declaration (0 for Q1)")
    p.add_argument("--prev-ep", type=D, help="row 13 as prefilled (= previous row 12)")
    p.add_argument("--prev-vz", type=D, help="row 24 as prefilled (= previous row 23)")
    p.add_argument("--estimate", type=D)
    a = p.parse_args()

    exp_ep, exp_vz = r(a.prev_income * D("0.05")), r(a.prev_income * D("0.01"))
    prev_ep = exp_ep if a.prev_ep is None else a.prev_ep
    prev_vz = exp_vz if a.prev_vz is None else a.prev_vz
    for name, got, exp in (("row 13", prev_ep, exp_ep), ("row 24", prev_vz, exp_vz)):
        if got != exp:
            print(f"!! {name} = {got}, but 5%/1% of previous row 06 gives {exp}: "
                  "check the previous declaration (15%/3% income or a correction) before going on")
    if a.basis in ("q", "both"):
        show("figure = quarter only", a.prev_income + a.income, a.prev_income, prev_ep, prev_vz, a.estimate)
    if a.basis in ("ytd", "both"):
        show("figure = year to date", a.income, a.prev_income, prev_ep, prev_vz, a.estimate)


if __name__ == "__main__":
    main()
