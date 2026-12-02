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
sectors.py -- the automation channel by sector, and what it does to the dividend.

The paper's automation scenario has one parameter: the labour share falls from
0.60 to 0.50, and the three AI channels of Section 6.5 are priced on a single
declared complementarity share.  Swiss employment is not one sector.  This
module splits it into six, each with a routine-task share and a complementarity
share, and asks two questions: whether the aggregate path the paper uses is
consistent with a plausible sectoral composition, and whether the dividend that
comes out of the composition differs from the one the single parameter gives.

Two things are held and one is not.  The aggregate displacement is normalised to
the paper's 0.25 share of the wage bill, so that the wage-sum path and the fiscal
results are unchanged and the comparison is like for like.  The sector shares and
the two sectoral parameters are declared from the task-content literature's
stylised facts rather than estimated, with bands, because the Swiss sectoral task
content is not in the replication package.  What is not held is the
complementarity share: the sector composition implies one, and the paper's
single parameter is a different and lower reading of the same object.

Writes out/sectors.json.
"""

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")
sys.path.insert(0, HERE)

import v4_ai as AI     # noqa: E402

# employment shares, routine-task shares and complementarity shares [D]
# the shares sum to one; the routine shares are relative weights, normalised
# below to the paper's aggregate displacement
SECTORS = [
    dict(key="pharma", label="pharma and chemicals", share=0.06,
         routine=0.20, complement=0.50),
    dict(key="finance", label="financial services", share=0.06,
         routine=0.40, complement=0.40),
    dict(key="business", label="business services and tech", share=0.20,
         routine=0.35, complement=0.45),
    dict(key="industry", label="manufacturing and construction", share=0.18,
         routine=0.50, complement=0.20),
    dict(key="retail", label="retail, hospitality and transport", share=0.22,
         routine=0.60, complement=0.10),
    dict(key="public", label="public sector, health and education", share=0.28,
         routine=0.25, complement=0.35),
]

# the paper's aggregate displacement share and complementarity share [C]
THETA_U = 0.25
THETA_C = 0.20
# the band on the dividend from v4_ai.py, CHF bn at 2035 [C]
BAND_2035 = (0.15, 0.43)


def aggregate(sectors=SECTORS):
    s = sum(x["share"] for x in sectors)
    w_routine = sum(x["share"] * x["routine"] for x in sectors) / s
    w_comp = sum(x["share"] * x["complement"] for x in sectors) / s
    return w_routine, w_comp


def dividend_at(theta_c, year=2035, **kw):
    """The paper's dividend with a given complementarity share."""
    d, _, _ = AI.dividend(theta_c=theta_c, **kw)
    i = int(np.where(AI.YRS == year)[0][0])
    return float(d[i])


def main():
    w_routine, w_comp = aggregate()
    print("employment-weighted routine share: %.3f" % w_routine)
    print("employment-weighted complementarity share: %.3f" % w_comp)
    print("the paper's single parameters: theta_U %.2f, theta_C %.2f"
          % (THETA_U, THETA_C))

    base = dividend_at(THETA_C)
    sector = dividend_at(w_comp)
    print("\ndividend 2035: single parameter %.3f bn, sector composition %.3f bn"
          % (base, sector))
    print("the paper's band at 2035: %.2f to %.2f bn" % BAND_2035)

    # the band over the sector parameters: routine shares +/-0.10, complement
    # shares +/-0.10, normalised to the aggregate
    rng = np.random.default_rng(20261130)
    draws = []
    for _ in range(400):
        sec = [dict(x, routine=float(np.clip(x["routine"] + rng.normal(0, 0.10), 0.05, 0.85)),
                    complement=float(np.clip(x["complement"] + rng.normal(0, 0.10), 0.0, 0.8)))
               for x in SECTORS]
        _, wc = aggregate(sec)
        draws.append(dividend_at(wc))
    lo, hi = float(np.percentile(draws, 10)), float(np.percentile(draws, 90))
    print("sector band: %.2f to %.2f bn" % (lo, hi))

    # the sectoral incidence of the erosion at 2100
    gross = (1.0 - (1.0 - 0.50) / 0.60) / 0.75
    rows = []
    for x in SECTORS:
        d = THETA_U * gross * x["routine"] / max(w_routine, 1e-9)
        rows.append(dict(key=x["key"], label=x["label"], share=x["share"],
                         routine=x["routine"], complement=x["complement"],
                         displaced=float(d * x["share"]),
                         wage_loss_pct=float(100 * d)))
        print("%-34s share %.2f  routine %.2f  comp %.2f  wage bill -%.1f %%"
              % (x["label"], x["share"], x["routine"], x["complement"], 100 * d))

    data = dict(sectors=SECTORS, aggregate=dict(routine=w_routine, complement=w_comp),
                paper=dict(theta_u=THETA_U, theta_c=THETA_C),
                dividend=dict(single=base, sector=sector, band=list(BAND_2035),
                              sector_band=[lo, hi]),
                incidence=rows)
    with open(os.path.join(OUT, "sectors.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)
    print("\nwrote sectors.json")


if __name__ == "__main__":
    main()
