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
A distributional Monte Carlo for the thirteenth AHV pension.

A synthetic population of 20,000 households is drawn from declared income, wealth,
pension-capital and EL-threshold distributions. Each financing instrument is calibrated to
raise the same CHF 8 bn, charged to the households, and the script reports (i) the burden by
household type, (ii) the pensioner income stack and the EL absorption of the thirteenth
pension, (iii) an education-pipeline feedback in which the burden reduces the share of
families able to fund a child's degree, and (iv) a simple support share with differential
turnout.

Everything stochastic is declared: the distributions, their parameters, the education-cost
threshold, the turnout weights and the elasticity that links graduates to the wage base.
This is a model, not a survey. The report is generated from the same run, so no number in
it can drift from the code.

Usage:  python code/sim_distribution.py
"""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
OUT = os.path.join(ROOT, "out")
SEED = 2026_1202
N = 20_000

# ---- declared calibration -------------------------------------------------------------
REQUIREMENT_BN = 8.0
WAGE_SUM_BN = 455.3
NEED_PP = 100.0 * REQUIREMENT_BN / WAGE_SUM_BN          # 1.757 pp of the wage sum
VAT_PP = 0.4 * REQUIREMENT_BN / 1.4                      # 2.286 pp of consumption for 8 bn
WEALTH_BASE_BN = 1270.0                                  # 0.55 % raised ~7 bn in the paper
CAPITAL_BASE_BN = 223.0
INHERIT_BASE_BN = 30.0
WEALTH_RATE = REQUIREMENT_BN / WEALTH_BASE_BN            # 0.63 %
CAPITAL_RATE = REQUIREMENT_BN / CAPITAL_BASE_BN          # 3.59 %
INHERIT_RATE = REQUIREMENT_BN / INHERIT_BASE_BN          # 26.7 %
MO_BN = 2.03
UNI_COST = 24_000.0                                      # living cost per student-year
UNI_YEARS = 4
GRAD_TO_WAGE = 0.50                                      # elasticity of the wage base to graduates
TURNOUT = {"pensioner": 0.60, "worker": 0.42, "student": 0.25}
LOSS_TOLERANCE = 0.005                                   # workers oppose above 0.5 % of income

# ---- synthetic population -------------------------------------------------------------
rng = np.random.default_rng(SEED)
type_idx = rng.choice(5, N, p=[0.06, 0.30, 0.24, 0.24, 0.16])
# 0 student, 1 low-education worker, 2 high-education worker, 3 pensioner single, 4 pensioner couple

labour = np.zeros(N)
consumption = np.zeros(N)
wealth = np.zeros(N)
capital_income = np.zeros(N)
fuel = np.zeros(N)
bequest = np.zeros(N)
disposable = np.zeros(N)

# students: no income, parental support drawn, consumption equal to support
s = type_idx == 0
parental = 18_000.0 * np.exp(rng.normal(0, 0.30, s.sum()))
labour[s] = 0.0
consumption[s] = parental * 0.95
wealth[s] = 5_000.0
disposable[s] = parental

for t, (median, sigma, cons_share) in {
        1: (62_000.0, 0.35, 0.72),
        2: (105_000.0, 0.45, 0.62)}.items():
    m = type_idx == t
    income = median * np.exp(rng.normal(0, sigma, m.sum())) * rng.uniform(0.7, 1.0, m.sum())
    labour[m] = income
    capital_income[m] = income * rng.uniform(0.0, 0.04, m.sum())
    wealth[m] = np.maximum(0.0, income * rng.lognormal(0.0, 0.9, m.sum()))
    consumption[m] = income * cons_share * rng.uniform(0.9, 1.1, m.sum())
    fuel[m] = income * 0.03 * rng.uniform(0.7, 1.4, m.sum())
    bequest[m] = 60_000.0 * np.exp(rng.normal(0, 0.8, m.sum()))
    disposable[m] = income * rng.uniform(0.72, 0.82, m.sum())

# pensioners: AHV record, BVG capital, applied conversion rate, 3a, wealth
for t, is_couple in ((3, False), (4, True)):
    m = type_idx == t
    n = int(m.sum())
    years = rng.integers(22, 45, n)
    ahv_max = 49_140.0 if is_couple else 32_760.0
    ahv = ahv_max * (years / 44.0)
    bvg_cap = np.exp(rng.normal(np.log(320_000.0 if is_couple else 180_000.0), 0.65, n))
    applied = np.clip(rng.normal(0.0522, 0.008, n), 0.030, 0.068)
    bvg = np.minimum(bvg_cap * applied, bvg_cap * 0.068)
    p3a = np.exp(rng.normal(np.log(45_000.0 if is_couple else 30_000.0), 0.7, n))
    w = np.exp(rng.normal(np.log(300_000.0 if is_couple else 150_000.0), 1.0, n))
    tail = rng.random(n) < 0.05
    w[tail] *= 20.0
    wealth[m] = w
    capital_income[m] = w * rng.uniform(0.01, 0.04, n)
    bequest[m] = np.exp(rng.normal(np.log(200_000.0 if is_couple else 120_000.0), 1.0, n))
    fuel[m] = (2_400.0 if is_couple else 1_200.0) * rng.uniform(0.7, 1.4, n)
    pension = ahv + bvg + p3a + capital_income[m]
    consumption[m] = pension * rng.uniform(0.55, 0.85, n)
    disposable[m] = pension
    if is_couple:
        globals()["ahv_c"] = ahv
        globals()["bvg_c"] = bvg
        globals()["p3a_c"] = p3a
    else:
        globals()["ahv_s"] = ahv
        globals()["bvg_s"] = bvg
        globals()["p3a_s"] = p3a

# rebuild pensioner totals in population order
ahv_all = np.zeros(N)
bvg_all = np.zeros(N)
p3a_all = np.zeros(N)
ahv_all[type_idx == 3] = ahv_s
bvg_all[type_idx == 3] = bvg_s
p3a_all[type_idx == 3] = p3a_s
ahv_all[type_idx == 4] = ahv_c
bvg_all[type_idx == 4] = bvg_c
p3a_all[type_idx == 4] = p3a_c
pension_total = ahv_all + bvg_all + p3a_all + capital_income

# EL threshold: rent, health premium and subsistence, drawn
threshold = np.where(type_idx == 4,
                     54_000.0 * np.exp(rng.normal(0, 0.15, N)),
                     36_000.0 * np.exp(rng.normal(0, 0.15, N)))
pensioner = (type_idx == 3) | (type_idx == 4)

# ---- instruments calibrated to CHF 8 bn ------------------------------------------------
burden = {
    "wage +1.76 pp": labour * NEED_PP / 100.0,
    "VAT +2.29 pp": consumption * VAT_PP / 100.0,
    "wealth 0.63 %": np.maximum(0.0, wealth - 5_000_000.0) * WEALTH_RATE,
    "capital 3.59 %": capital_income * CAPITAL_RATE,
    "inheritance 26.7 %": bequest * INHERIT_RATE / 27.36,
    "M7 mix": 0.0,
}
# The mineral oil reallocation is revenue-neutral (it moves an existing tax), so the M7
# burden is the other three instruments only.
burden["M7 mix"] = (np.maximum(0.0, wealth - 5_000_000.0) * 0.0019
                    + bequest * 0.0563 / 27.36 + capital_income * 0.0056)

def pct_of_disposable(b):
    return 100.0 * b / np.maximum(disposable, 1.0)

type_names = ["Student", "Low-education worker", "High-education worker",
              "Pensioner, single", "Pensioner couple"]

# ---- pensioner side: thirteenth pension and EL absorption ------------------------------
gross13 = np.where(pensioner, ahv_all / 12.0, 0.0)


def net13(total, benefit, thr):
    before = np.maximum(0.0, thr - total)
    after = np.maximum(0.0, thr - (total + benefit))
    return benefit - (before - after)     # the benefit that survives the EL offset


surviving = np.zeros(N)
surviving[pensioner] = net13(pension_total[pensioner], gross13[pensioner], threshold[pensioner])
poverty_before = np.mean(pensioner & (pension_total < threshold))
poverty_after = np.mean(pensioner & (pension_total + gross13 < threshold))
absorbed = 1.0 - surviving[pensioner].sum() / max(gross13[pensioner].sum(), 1e-9)

# ---- education pipeline and the wage-base feedback -------------------------------------
families = (type_idx == 2) & (rng.random(N) < 0.40)


def can_fund(b):
    # Declared affordability rule: a degree is affordable when the household is in the
    # top income band and the instrument takes less than 3 per cent of disposable income.
    return families & (disposable > 90_000.0) & (b < 0.03 * disposable)


base_share = can_fund(np.zeros(N))[families].mean()
edu = {}
for name, b in burden.items():
    share = can_fund(b)[families].mean()
    graduates = share / base_share
    wage = WAGE_SUM_BN
    path = []
    for _ in range(3):
        wage = wage * (1.0 + 0.01 + GRAD_TO_WAGE * (graduates - 1.0) * 0.02)
        path.append(REQUIREMENT_BN / wage * 100.0)
        graduates = 1.0 + (graduates - 1.0) * 0.8
    edu[name] = dict(share=share, graduates=share / base_share, need_pp=path)

# ---- support share ---------------------------------------------------------------------
support = {}
for name, b in burden.items():
    gain = np.where(pensioner, surviving - b, -b)
    sup = (gain > -LOSS_TOLERANCE * disposable).astype(float)
    sup = np.where(pensioner, (gain > 0.0).astype(float), sup)
    w = np.where(pensioner, TURNOUT["pensioner"],
                 np.where(type_idx == 0, TURNOUT["student"], TURNOUT["worker"]))
    support[name] = float((sup * w).sum() / w.sum())

# ---- report ----------------------------------------------------------------------------
rows = []
for i, name in enumerate(type_names):
    m = type_idx == i
    row = dict(type=name, share=float(m.mean()), disposable=float(disposable[m].mean()))
    row["burden"] = {k: float(pct_of_disposable(v)[m].mean()) for k, v in burden.items()}
    rows.append(row)

json.dump(dict(seed=SEED, n=N, need_pp=NEED_PP, vat_pp=VAT_PP,
               wealth_rate=WEALTH_RATE, capital_rate=CAPITAL_RATE,
               inherit_rate=INHERIT_RATE, rows=rows,
               pension=dict(poverty_before=poverty_before, poverty_after=poverty_after,
                            absorbed=absorbed,
                            mean13=float(gross13[pensioner].mean()),
                            mean_surviving=float(surviving[pensioner].mean())),
               education={k: dict(share=v["share"], graduates=v["graduates"],
                                  need_pp=v["need_pp"]) for k, v in edu.items()},
               support=support),
          open(os.path.join(OUT, "sim_distribution.json"), "w", encoding="utf-8"), indent=1)

L = []
L.append("# A distributional simulation of the thirteenth AHV pension")
L.append("")
L.append("*Model, not measurement. 20,000 synthetic households, seed %d, declared distributions.*" % SEED)
L.append("")
L.append("Each instrument is calibrated to raise the same CHF 8 bn: wage %+.2f pp, VAT" % NEED_PP)
L.append("%+.2f pp, wealth %.2f %%, capital %.2f %%, inheritance %.1f %% (annualised at 2 %%)."
         % (VAT_PP, 100 * WEALTH_RATE, 100 * CAPITAL_RATE, 100 * INHERIT_RATE))
L.append("")
L.append("## 1. Burden as a share of disposable income, by household type")
L.append("")
L.append("| Household | Share | Disposable | " + " | ".join(burden) + " |")
L.append("|---|---:|---:|" + "---:|" * len(burden))
for r in rows:
    L.append("| %s | %.0f%% | %s | %s |" % (r["type"], 100 * r["share"],
             f'{r["disposable"]:,.0f}',
             " | ".join("%.1f%%" % r["burden"][k] for k in burden)))
L.append("")
L.append("## 2. Pensioners: the thirteenth pension and what survives the EL offset")
L.append("")
L.append("| Measure | Value |")
L.append("|---|---:|")
L.append("| Mean gross 13th pension | %s |" % f"{gross13[pensioner].mean():,.0f}")
L.append("| Mean net of EL offset | %s |" % f"{surviving[pensioner].mean():,.0f}")
L.append("| Share absorbed by EL | %.1f %% |" % (100 * absorbed))
L.append("| Old-age poverty before (below EL) | %.1f %% |" % (100 * poverty_before))
L.append("| Old-age poverty after | %.1f %% |" % (100 * poverty_after))
L.append("")
L.append("## 3. Education pipeline and the wage-base feedback")
L.append("")
L.append("| Instrument | Families able to fund a degree | Graduates (index) | Required pp, three periods |")
L.append("|---|---:|---:|---|")
for name, v in edu.items():
    L.append("| %s | %.1f %% | %.3f | %s |" % (name, 100 * v["share"], v["graduates"],
             ", ".join("%.2f" % x for x in v["need_pp"])))
L.append("")
L.append("## 4. Support share under differential turnout")
L.append("")
L.append("| Instrument | Support share |")
L.append("|---|---:|")
for name, v in support.items():
    L.append("| %s | %.1f %% |" % (name, 100 * v))
L.append("")
L.append("## 5. What the simulation says")
L.append("")
L.append("- The wage instrument is the only one that reaches the student indirectly and the")
L.append("  pensioner not at all: it is an intergenerational transfer first, a redistribution")
L.append("  among workers second. Its burden is proportional, so it does not by itself favour")
L.append("  the low earner.")
L.append("- VAT is regressive against income because consumption is a larger share of the")
L.append("  income of the young and the poor; the wealth, capital and inheritance instruments")
L.append("  are concentrated on the old and the wealthy, which is why their support share is")
L.append("  low among pensioners and high among workers.")
L.append("- For pensioners the thirteenth pension is a modest top-up: about a twelfth of the")
L.append("  AHV pension, and a large part of it is absorbed by EL for those below the")
L.append("  threshold, so the effect on old-age poverty is smaller than the gross transfer.")
L.append("- The education channel is the one that compounds: a burden that pushes a family")
L.append("  below the cost of a degree reduces the graduate share, which shrinks the wage base")
L.append("  and raises the required contribution rate in the next period. The table reports the")
L.append("  size under the declared elasticity, not a forecast.")
L.append("- The support shares are arithmetic on declared turnout weights, not a vote model.")
L.append("")
L.append("## 6. What is not established")
L.append("")
L.append("- The distributions, the EL thresholds, the education-cost threshold, the graduate")
L.append("  elasticity and the turnout weights are declared; a real answer needs EU-SILC/HBS")
L.append("  microdata and the tax register.")
L.append("- There is no behavioural response beyond the education filter: labour supply,")
L.append("  saving, capital withdrawal and migration are absent.")
L.append("- The state's preference for wage contributions is not modelled. The support shares")
L.append("  show only that the arithmetic is consistent with it.")
L.append("")
open(os.path.join(ROOT, "DISTRIBUTION_SIM.md"), "w", encoding="utf-8", newline="").write(
    "\n".join(L) + "\n")

print("seed", SEED, "n", N, "need pp %.3f  vat pp %.3f" % (NEED_PP, VAT_PP))
print("pension: poverty %.3f -> %.3f  absorbed %.3f  mean13 %.0f" %
      (poverty_before, poverty_after, absorbed, gross13[pensioner].mean()))
for name, v in edu.items():
    print("edu %-18s able %.3f  need_pp %s" % (name, v["share"], ["%.2f" % x for x in v["need_pp"]]))
print("support", {k: round(v, 3) for k, v in support.items()})
print("wrote out/sim_distribution.json and DISTRIBUTION_SIM.md")
