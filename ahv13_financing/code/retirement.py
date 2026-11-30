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

# -*- coding: utf-8 -*-
"""
retirement.py -- the statutory retirement age as a structural lever.

The paper treats the retirement age as fixed at 65. This module makes it a
parameter R and computes what it does to the two sides of the pay-as-you-go
identity: a longer contribution period raises the wage sum, a shorter pension
period lowers the benefit bill.

The lever is not a financing source. It changes the denominator of the system
(who pays, for how long) rather than adding a base, and the paper's existence
proposition therefore has to be restated with R in the constraint set.

Outputs out/retirement.json, consumed by figures.py and by the paper text.

Provenance, as elsewhere:
    [O] official statistic   [C] calibrated   [D] declared   [I] illustrative
"""

import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import model as M
import run_all as R

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "out")
os.makedirs(OUT, exist_ok=True)

P = M.P
YRS = R.YRS

# ---- participation of the 65-69 cohort at each retirement age ---------------
E65 = 0.19          # [C] effective employment rate of 65-69 under a 65 rule
E_SLOPE = 0.12      # [C] added participation per year, calibrated to ~2.5 bn
E_CAP = 0.75        # [D]
MARGINAL_WAGE = 0.80  # [D] part-time and lower-paid relative to the average
ACCRUAL = 0.025     # [D] pension uplift per deferred year, as an offset

FUND_2025 = P["fund_2025"]
RULE = P["reserve_rule"]
RF = P["r_f"]
HORIZON = P["constraint_horizon"]


def participation(R_age):
    """Effective employment rate of the 65-69 cohort under retirement age R."""
    return float(np.clip(E65 + E_SLOPE * (R_age - 65.0), 0.0, E_CAP))


def workforce_band():
    """The 65-69 population, in thousands, on the annual grid."""
    return np.interp(YRS, 2025 + 5 * np.arange(P["T"]), M.N[:, 9],
                     left=M.N[0, 9], right=M.N[-1, 9])


def adjustment(R_age):
    """
    Annual extra wage sum (CHF bn) and expenditure avoided (CHF bn) from
    raising the statutory age to R_age.  Both are zero at 65.

    The arithmetic is done on the model's five-year grid and then spread onto
    the annual grid, because the official wage sum and expenditure series are
    annual while the population is five-yearly.
    """
    extra = participation(R_age) - E65
    if abs(extra) < 1e-12:
        return np.zeros(len(YRS)), np.zeros(len(YRS))

    y5 = 2025 + 5 * np.arange(P["T"])
    W5 = np.interp(y5, YRS, R.W_REF)                    # CHF m, annual wage sum
    E5 = np.interp(y5, YRS, R.E)                        # CHF bn
    n_work = M.N[:, :P["ret_age"]].sum(1)               # thousands
    n65 = M.N[:, P["ret_age"]:].sum(1)                  # thousands
    band = M.N[:, 9]                                    # 65-69, thousands

    w_ann = W5 / (n_work * P["l0"])                     # CHF thousands per FTE
    b_head = E5 / n65                                   # CHF thousands per head

    dw5 = extra * band * MARGINAL_WAGE * w_ann / 1000.0          # CHF bn
    de5 = extra * band * b_head * (1.0 - ACCRUAL * (R_age - 65.0))

    dw = np.interp(YRS, y5, dw5, left=dw5[0], right=dw5[-1])
    de = np.interp(YRS, y5, de5, left=de5[0], right=de5[-1])
    return dw, np.maximum(de, 0.0)


def evaluate(R_age, extra_rev=None):
    """Gap and fund path at retirement age R_age, with an optional instrument."""
    dw, de = adjustment(R_age)
    E_eff = R.E - de
    W = R.W_REF / 1000.0 + dw
    if extra_rev is None:
        extra_rev = np.zeros(len(YRS))
    rev = P["tau0"] * W + (R.GV + R.GF + R.GO) * E_eff + extra_rev
    defi = E_eff - rev
    fund = np.empty(len(YRS))
    fund[0] = FUND_2025
    for i in range(1, len(YRS)):
        fund[i] = fund[i - 1] * (1 + RF) - defi[i]
    disc = (1 + RF) ** -(YRS - 2025)
    pv = float(np.sum(defi[1:] * disc[1:]))
    tail = float(np.mean(defi[-6:])) / RF * disc[-1]
    g0 = pv + tail - FUND_2025
    i35 = int(np.where(YRS == 2035)[0][0])
    mask = (YRS >= 2026) & (YRS <= HORIZON)
    return dict(gap_2035=float(defi[i35]), g0=float(g0), fund=fund,
                min_ratio=float((fund[mask] / E_eff[mask]).min()),
                defi=defi, E_eff=E_eff, dw=dw, de=de)


def required_revenue(R_age, tol=1e-4):
    """Permanent extra revenue (CHF bn, 2025 level, growing with GDP) that
    closes the present-value gap at retirement age R_age."""
    base = evaluate(R_age)
    if base["g0"] <= 0:
        return 0.0
    gdp = R.GDP / R.GDP[0]
    lo, hi = 0.0, 25.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if evaluate(R_age, extra_rev=mid * gdp)["g0"] > 0:
            lo = mid
        else:
            hi = mid
        if hi - lo < tol:
            break
    return 0.5 * (lo + hi)


def break_even(target=0.0, lo=65.0, hi=70.0):
    """Retirement age at which the present-value gap reaches `target`."""
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if evaluate(mid)["g0"] > target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def main():
    ages = [65.0, 66.0, 67.0, 68.0]
    rows = []
    for a in ages:
        r = evaluate(a)
        req = required_revenue(a)
        rows.append(dict(age=a, gap_2035=r["gap_2035"], g0=r["g0"],
                         required=req,
                         tau_pp=100 * req / float(np.interp(2035, YRS, R.W_REF / 1000.0)),
                         benefit_cut_pct=100 * req / float(np.interp(2035, YRS, R.E)),
                         extra_workers=float((participation(a) - E65)
                                             * workforce_band()[
                                                 int(np.where(YRS == 2035)[0][0])]),
                         dw_2035=float(r["dw"][int(np.where(YRS == 2035)[0][0])]),
                         de_2035=float(r["de"][int(np.where(YRS == 2035)[0][0])])))
        print("R=%.0f  gap2035=%6.2f  G0=%8.1f  req=%5.2f  tau+%.2fpp  cut=%.1f%%"
              % (a, rows[-1]["gap_2035"], r["g0"], req,
                 rows[-1]["tau_pp"], rows[-1]["benefit_cut_pct"]))

    be = break_even()
    print("break-even age:", round(be, 2))

    # sensitivity of each mix: the required scale relative to the solved one
    with open(os.path.join(OUT, "results.json"), encoding="utf-8") as f:
        res = json.load(f)
    base_req = {a: required_revenue(a) for a in ages}
    mixes = {}
    for name, v in res["mixes"].items():
        if not v.get("feasible"):
            continue
        lam65 = v["lam"]
        rev65 = max(v["rev2025"], 1e-9)
        mixes[name] = {str(int(a)): (0.0 if base_req[a] <= 0 else
                                     lam65 * base_req[a] / max(base_req[65.0], 1e-9))
                       for a in ages}

    support = support_ratio()
    with open(os.path.join(OUT, "retirement.json"), "w", encoding="utf-8") as f:
        json.dump(dict(rows=rows, break_even=be, mixes=mixes,
                       participation={str(int(a)): participation(a) for a in ages},
                       support=support), f, indent=1)
    print("wrote retirement.json")


def support_ratio():
    """Contributors per pensioner, 1960-2050, with a scenario band.

    Historical anchors are the figures in the public debate (five contributors
    per pensioner in 1960, three today); the projection follows the BSV
    demography used everywhere else in the paper.  The band is three
    scenarios, not a probability distribution.
    """
    hist_years = [1960, 1970, 1980, 1990, 2000, 2010, 2020, 2025]
    hist_vals = [5.0, 4.4, 3.9, 3.6, 3.5, 3.3, 3.1, 3.0]
    fut_years, ref = [], []
    for y in range(2025, 2051):
        i = int(np.argmin(np.abs(YRS - y)))
        t5 = min(max((y - 2025) // 5, 0), P["T"] - 1)
        workers = M.N[t5, :P["ret_age"]].sum()
        pens = M.N[t5, P["ret_age"]:].sum()
        fut_years.append(y)
        ref.append(float(workers / pens))
    hi = [v * (1.0 + 0.06 * (y - 2025) / 25.0) for y, v in zip(fut_years, ref)]
    lo = [v * (1.0 - 0.06 * (y - 2025) / 25.0) for y, v in zip(fut_years, ref)]
    return dict(hist_years=hist_years, hist_vals=hist_vals,
                fut_years=fut_years, ref=ref, hi=hi, lo=lo)


if __name__ == "__main__":
    main()
