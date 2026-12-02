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
hybrid.py -- what the non-burdening constraint costs in political feasibility.

The paper answers its question under a constraint that forbids any increase in
the wage contribution and any increase in VAT.  Swiss packages do not look like
that: they split the burden across a small payroll adjustment, a small VAT
adjustment, expenditure reprioritisation and incentives to work longer, and the
AHV 2030 consultation is built that way.  This module prices the constraint by
relaxing it.

For a grid of concessions (a payroll increase and a VAT increase, in percentage
points) the module re-solves the mineral-oil-plus-capital mix so that the
sustainability constraint still holds, and reports the capital-levy rate that
remains necessary, the burden the package places on the median voter, and the
predicted yes share from the vote model of Appendix F.

Two mechanisms are endogenised and one is not.  The payroll increase runs
through the overlapping-generations block, so the labour-supply response is
inside the revenue it raises, which is why a point of contribution buys less
than a point of the base.  The VAT increase is added as a revenue flow at the
rate the 2026 proposal implies, CHF 3.75 bn per point, and its burden on the
median voter is taken from the same incidence model that prices the
instruments.  What is not endogenised is the general-equilibrium effect of
either on the capital stock; the module inherits the small-open-economy
assumption of the paper.

Writes out/hybrid.json.
"""

import json
import os
import sys
from math import erf, sqrt

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import model as M          # noqa: E402
import run_all as RA       # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")

TAU0 = M.P["tau0"]
YRS = M.YRS
YRS5 = RA.YRS5

# CHF bn of VAT revenue per percentage point of the rate, from the 2026
# proposal: 0.4 points were projected to raise CHF 1.5 bn [O]
VAT_PER_POINT = 1.5 / 0.4

# the median voter's burden in per cent of income per point of the rate, as in
# v3_political.py: a point of contribution costs 1.1 per cent, a point of VAT
# 0.6 per cent, a point of capital levy 0.36 per cent [C]
BURDEN = dict(wage=0.011, vat=0.006, capital=0.0036)
VIS = dict(wage=1.0, vat=1.0, capital=0.20)

# the vote model, own-cost specification, fitted in v3_political.py [C]
A_VOTE, B_VOTE = -0.6939033421462222, -0.532129361376959

GRID = [0.0, 0.2, 0.4, 0.6]


def support(burden_points, vis):
    """Predicted yes share for a median-voter burden in per cent of income."""
    z = -burden_points - vis
    return 0.5 * (1.0 + erf((A_VOTE + B_VOTE * z) / sqrt(2.0)))


def solve_hybrid(d_tau, d_vat):
    """
    Re-solve the mineral-oil-plus-capital mix with a payroll and a VAT
    concession, both in percentage points of the respective rate.
    """
    tau_path = np.full(len(YRS), TAU0 + d_tau / 100.0)
    _, _, agg, _ = RA.olg_paths(np.interp(YRS5, YRS, tau_path))
    W_ann = RA.to_annual(agg["W"])
    vat_rev = VAT_PER_POINT * d_vat          # CHF bn
    weights = dict(MO=1.0, K=1.0)

    def ok_at(lam):
        s = RA.sustainability(RA.mix_revenue(weights, lam) + vat_rev,
                              tau_path, W_ann)
        return s["ok"]

    lo, hi = 0.0, 0.05
    for _ in range(60):
        if ok_at(hi):
            break
        hi *= 1.5
    else:
        return dict(ok=False)
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if ok_at(mid):
            hi = mid
        else:
            lo = mid
        if hi - lo < 1e-5 * max(1.0, hi):
            break
    rates = RA.rates_of(weights, hi)
    return dict(ok=True, lam=float(hi), rate=float(rates["capital_rate"]))


def main():
    # marginal excess burdens of the three instruments, Table 2 of the paper
    meb = dict(capital=0.0019, wage=0.164, vat=0.067)
    rows = []
    for d_tau in GRID:
        for d_vat in GRID:
            r = solve_hybrid(d_tau, d_vat)
            if not r["ok"]:
                rows.append(dict(d_tau=d_tau, d_vat=d_vat, ok=False))
                continue
            rate_pts = 100.0 * r["rate"]
            k_rev = float(RA.mix_revenue({"K": 1.0}, r["lam"])[0])
            mo_rev = float(RA.mix_revenue({"MO": 1.0}, 1.0)[0])
            w_rev = d_tau / 100.0 * float(RA.W_REF[1]) / 1000.0
            vat_rev = VAT_PER_POINT * d_vat
            eb = (meb["capital"] * k_rev + meb["wage"] * w_rev
                  + meb["vat"] * vat_rev)
            burden = (BURDEN["wage"] * d_tau + BURDEN["vat"] * d_vat
                      + BURDEN["capital"] * rate_pts)
            rows.append(dict(d_tau=d_tau, d_vat=d_vat, ok=True, lam=r["lam"],
                             rate=rate_pts, k_rev=k_rev, mo_rev=mo_rev,
                             w_rev=w_rev, vat_rev=vat_rev, revenue=k_rev + mo_rev + w_rev + vat_rev,
                             meb_cost=eb, meb_per_franc=eb / max(k_rev + mo_rev + w_rev + vat_rev, 1e-9), burden=burden,
                             support=support(burden, 1.0 if (d_tau or d_vat) else VIS["capital"])))

    print("%6s %6s %7s %8s %7s" % ("dtau", "dvat", "levy%", "MEB/fr", "support"))
    for r in rows:
        if not r["ok"]:
            print("%6.1f %6.1f   infeasible" % (r["d_tau"], r["d_vat"]))
            continue
        print("%6.1f %6.1f %7.2f %8.4f %7.2f"
              % (r["d_tau"], r["d_vat"], r["rate"], r["meb_per_franc"], r["support"]))

    with open(os.path.join(OUT, "hybrid.json"), "w", encoding="utf-8") as f:
        json.dump(dict(rows=rows, a=A_VOTE, b=B_VOTE, vat_per_point=VAT_PER_POINT,
                       burden=BURDEN, vis=VIS, grid=GRID, meb=meb), f, indent=1)
    print("\nwrote hybrid.json")


if __name__ == "__main__":
    main()
