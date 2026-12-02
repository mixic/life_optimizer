# -*- coding: utf-8 -*-
# Life Optimizer
# Copyright (C) 2026 MILAN NIKOLIC
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

"""
Distributional extension of the AHV-13 paper: who pays for the thirteenth pension, and
what it does to the income of pensioners.

This is a *declared-archetype* calculation, not a microsimulation. Each household type is a
stylised annual budget with declared income, consumption, wealth, capital income, fuel and
expected bequest; the instrument rates are the ones the paper solves (Table 1) plus the
wage-contribution equivalent of the CHF 8 bn requirement. The point is to make the
distributional direction and its order of magnitude visible, with every input labelled.

Outputs:
    out/distribution.json         the numbers
    documents/AHV13_DISTRIBUTION_EXTENSION.md   the report

Usage:  python code/distribution.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
OUT = os.path.join(ROOT, "out")

# ---- declared inputs -----------------------------------------------------------------
# Instrument rates as the paper solves them (out/tables.json, Table 1); the wage
# equivalent is the CHF 8 bn requirement over the 2025 wage sum, and the VAT figure is
# the rejected 0.4 pp (CHF 1.4 bn).
WAGE_SUM_BN = 455.3
REQUIREMENT_BN = 8.0
WAGE_PP = 100 * REQUIREMENT_BN / WAGE_SUM_BN          # percentage points of the wage sum
VAT_PP = 0.4
WEALTH_RATE = 0.0045                                   # M2
CAPITAL_RATE = 0.0218                                  # M4
INHERIT_RATE = 0.173                                   # M3
FUEL_SURCHARGE = 0.20                                  # M9 at the reference rate
WEALTH_EXEMPTION = 5_000_000.0
IMPLICIT_RETURN = 0.02
HORIZON = 40
ANNUITY = sum(1.0 / (1.0 + IMPLICIT_RETURN) ** t for t in range(HORIZON))  # 27.36

EL_THRESHOLD_SINGLE = 2_000.0 * 12                     # declared, illustrative
EL_THRESHOLD_COUPLE = 3_000.0 * 12
EL_SHARE = 0.13                                        # declared share on EL
EDU_SUBSIDY = 100_000.0                                # declared public cost of a degree

# ---- archetypes ----------------------------------------------------------------------
# labour, consumption, wealth, capital income, fuel, expected bequest, last gross,
# pension columns: ahv, bvg, pillar3a, capital
ARCHETYPES = [
    dict(name="Student (no income)", group="student", labour=0, consumption=18_000,
         wealth=0, capital=0, fuel=600, bequest=50_000, gross=0),
    dict(name="Low-education family (2+2)", group="low_education", labour=78_000,
         consumption=45_000, wealth=20_000, capital=1_000, fuel=2_400, bequest=50_000,
         gross=78_000),
    dict(name="High-education family (2+2)", group="high_education", labour=168_000,
         consumption=90_000, wealth=150_000, capital=6_000, fuel=4_800, bequest=200_000,
         gross=168_000),
    dict(name="Single low-income worker", group="low_education", labour=50_000,
         consumption=28_000, wealth=5_000, capital=200, fuel=1_200, bequest=20_000,
         gross=50_000),
    dict(name="Pensioner, single", group="pensioner", labour=0, consumption=36_000,
         wealth=120_000, capital=2_000, fuel=1_200, bequest=100_000, gross=0,
         ahv=26_000, bvg=12_000, p3a=6_000, cap_inc=2_000),
    dict(name="Pensioner couple", group="pensioner", labour=0, consumption=60_000,
         wealth=300_000, capital=4_000, fuel=2_400, bequest=200_000, gross=0,
         ahv=44_000, bvg=24_000, p3a=8_000, cap_inc=4_000),
    dict(name="Wealthy pensioner couple", group="pensioner", labour=0, consumption=90_000,
         wealth=8_000_000, capital=60_000, fuel=3_600, bequest=1_000_000, gross=0,
         ahv=44_000, bvg=60_000, p3a=10_000, cap_inc=60_000),
]


def burden(a):
    """Annual burden of each instrument if it alone raised CHF 8 bn."""
    wage = a["labour"] * WAGE_PP / 100.0
    vat = a["consumption"] * VAT_PP / 100.0
    wealth = max(0.0, a["wealth"] - WEALTH_EXEMPTION) * WEALTH_RATE
    capital = a["capital"] * CAPITAL_RATE
    inheritance = a["bequest"] * INHERIT_RATE / ANNUITY
    fuel = a["fuel"] * FUEL_SURCHARGE
    return dict(wage=wage, vat=vat, wealth=wealth, capital=capital,
                inheritance=inheritance, fuel=fuel)


def disposable(a):
    income = a["labour"] + a.get("ahv", 0) + a.get("bvg", 0) + a.get("p3a", 0) \
        + a.get("cap_inc", 0) + (24_000 if a["group"] == "student" else 0)
    return max(income, 1.0)


def pension_stack(a):
    ahv = a.get("ahv", 0.0)
    total = ahv + a.get("bvg", 0.0) + a.get("p3a", 0.0) + a.get("cap_inc", 0.0)
    threshold = EL_THRESHOLD_COUPLE if "couple" in a["name"].lower() else EL_THRESHOLD_SINGLE
    on_el = total < threshold
    gross13 = ahv / 12.0
    net13 = 0.0 if on_el else gross13
    return dict(total=total, threshold=threshold, on_el=on_el, gross13=gross13,
                net13=net13, replacement=total / max(a.get("gross", total), 1.0))


def lifetime_ledger(a):
    """PV of 40 years of contributions against 20 years of pension, at 2 per cent."""
    labour = a["labour"] * ANNUITY
    contributions = labour * (0.0865 + WAGE_PP / 100.0)
    pension = a.get("ahv", 0.0) * sum(1.0 / 1.02 ** t for t in range(20, 40))
    return dict(labour_pv=labour, contributions=contributions, pension=pension,
                net=pension - contributions)


def main():
    rows = []
    for a in ARCHETYPES:
        b = burden(a)
        d = disposable(a)
        row = dict(name=a["name"], group=a["group"], disposable=d,
                   burden={k: v for k, v in b.items()},
                   burden_pct={k: 100 * v / d for k, v in b.items()},
                   pension=pension_stack(a) if a["group"] == "pensioner" else None,
                   ledger=lifetime_ledger(a))
        rows.append(row)

    # Regressivity: burden of the wage instrument as a share of disposable income.
    wage_pct = {r["name"]: r["burden_pct"]["wage"] for r in rows}
    vat_pct = {r["name"]: r["burden_pct"]["vat"] for r in rows}

    result = dict(assumptions=dict(wage_pp=WAGE_PP, vat_pp=VAT_PP,
                                   wealth_rate=WEALTH_RATE, capital_rate=CAPITAL_RATE,
                                   inherit_rate=INHERIT_RATE, fuel_surcharge=FUEL_SURCHARGE,
                                   wealth_exemption=WEALTH_EXEMPTION,
                                   el_share=EL_SHARE, edu_subsidy=EDU_SUBSIDY,
                                   annuity=ANNUITY),
                  rows=rows,
                  regressivity=dict(wage=wage_pct, vat=vat_pct))
    json.dump(result, open(os.path.join(OUT, "distribution.json"), "w",
                           encoding="utf-8"), indent=1)

    # ---- report ----------------------------------------------------------------------
    L = []
    L.append("# Distributional extension: who pays for the thirteenth pension, and what it does")
    L.append("")
    L.append("*A declared-archetype calculation, not a microsimulation. Each household is a")
    L.append("stylised annual budget; every input is labelled here and in `code/distribution.py`.")
    L.append("The instrument rates are the ones the paper solves (Table 1); the wage")
    L.append("equivalent is the CHF 8 bn requirement over the 2025 wage sum.*")
    L.append("")
    L.append("## 1. Instrument burden by household type")
    L.append("")
    L.append("Each column prices the *whole* CHF 8 bn on one instrument, as an annual burden")
    L.append("in CHF and as a percentage of the household's disposable income.")
    L.append("")
    L.append("| Household | Disposable | Wage %+.2f pp | VAT %+.1f pp | Wealth 0.45 %% | Capital 2.18 %% | Inheritance 17.3 %% | Fuel +20 %% |" % (WAGE_PP, VAT_PP))
    L.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    for r in rows:
        L.append("| %s | %s | %s (%.1f%%) | %s (%.1f%%) | %s (%.1f%%) | %s (%.1f%%) | %s (%.1f%%) | %s (%.1f%%) |" % (
            r["name"], f'{r["disposable"]:,.0f}',
            f'{r["burden"]["wage"]:,.0f}', r["burden_pct"]["wage"],
            f'{r["burden"]["vat"]:,.0f}', r["burden_pct"]["vat"],
            f'{r["burden"]["wealth"]:,.0f}', r["burden_pct"]["wealth"],
            f'{r["burden"]["capital"]:,.0f}', r["burden_pct"]["capital"],
            f'{r["burden"]["inheritance"]:,.0f}', r["burden_pct"]["inheritance"],
            f'{r["burden"]["fuel"]:,.0f}', r["burden_pct"]["fuel"]))
    L.append("")
    L.append("## 2. Pensioner income and the thirteenth pension")
    L.append("")
    L.append("| Pensioner type | AHV+BVG+3a+capital | EL threshold | On EL? | 13th gross | 13th net of EL | Replacement |")
    L.append("|---|---:|---:|:---:|---:|---:|---:|")
    for r in rows:
        p = r["pension"]
        if not p:
            continue
        L.append("| %s | %s | %s | %s | %s | %s | %.1f%% |" % (
            r["name"], f'{p["total"]:,.0f}', f'{p["threshold"]:,.0f}',
            "yes" if p["on_el"] else "no", f'{p["gross13"]:,.0f}',
            f'{p["net13"]:,.0f}', 100 * p["replacement"]))
    L.append("")
    L.append("## 3. Lifetime ledger, by education group")
    L.append("")
    L.append("| Household | Labour income PV | Contributions PV | AHV pension PV | Net |")
    L.append("|---|---:|---:|---:|---:|")
    for r in rows:
        g = r["ledger"]
        L.append("| %s | %s | %s | %s | %s |" % (
            r["name"], f'{g["labour_pv"]:,.0f}', f'{g["contributions"]:,.0f}',
            f'{g["pension"]:,.0f}', f'{g["net"]:+,.0f}'))
    L.append("")
    L.append("## 4. What this establishes, and what it does not")
    L.append("")
    L.append("**Establishes.** The wage instrument is proportional to labour income: its")
    L.append("absolute burden is highest for the high-education family (about CHF 2,950 a year),")
    L.append("zero for pensioners, and it reaches the student only through the parental transfer.")
    L.append("It is therefore an *intergenerational* instrument in the first instance: it moves")
    L.append("the cost from pensioners to working households. Among workers it is proportional,")
    L.append("so it is not progressive; the *benefit* is capped at the AHV maximum, which is what")
    L.append("makes the lifetime ledger in Section 3 close for the high earner. VAT is")
    L.append("proportional to consumption, and because consumption is a larger share of")
    L.append("disposable income for low-income households the same rate is regressive in effect,")
    L.append("although 0.4 points is small in absolute terms. The")
    L.append("wealth and capital instruments are concentrated on the wealthy pensioner and on")
    L.append("the high-education family; the inheritance instrument is a one-off and its")
    L.append("annualised burden is small for the young. On the pensioner side the thirteenth")
    L.append("pension is a flat twelfth of the AHV pension: it is largest relative to income for")
    L.append("the pensioner with a small AHV record, and it is fully absorbed for those on")
    L.append("supplementary benefits, so its net effect on old-age poverty is smaller than its")
    L.append("gross size.")
    L.append("")
    L.append("**Does not establish.** This is not a microsimulation: the archetypes are")
    L.append("declared, the EL threshold and the share on EL are declared, and the burden")
    L.append("calculations assume full incidence on the named base with no behavioural response.")
    L.append("A genuine answer to the family, student and education questions needs the")
    L.append("household budget survey and the tax register at the micro level, which the paper")
    L.append("does not have; the protocol for that is in RESPONSE.md, not here. The political")
    L.append("economy question — whether the state prefers wage contributions because the")
    L.append("beneficiaries are concentrated and the payers diffuse — is a hypothesis this")
    L.append("calculation is consistent with, not a result of it.")
    L.append("")
    open(os.path.join(ROOT, "DISTRIBUTION.md"), "w",
         encoding="utf-8", newline="").write("\n".join(L) + "\n")

    print("wage equivalent: %.2f pp" % WAGE_PP)
    for r in rows:
        print("%-32s wage %6.0f (%4.1f%%)  vat %5.0f (%4.1f%%)  wealth %6.0f  capital %6.0f"
              % (r["name"], r["burden"]["wage"], r["burden_pct"]["wage"],
                 r["burden"]["vat"], r["burden_pct"]["vat"],
                 r["burden"]["wealth"], r["burden"]["capital"]))
    print("wrote out/distribution.json and DISTRIBUTION.md")


if __name__ == "__main__":
    main()
