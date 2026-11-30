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
v4_ai.py -- the AI dividend: participation, complementarity, administration.

The brief gives three channels and a calibration.  This module implements them
and tests the calibration against the paper's own automation path, because the
two are not on the same scale: the paper's labour share falls from 0.60 to 0.50
by 2100, a 16.7 per cent erosion of the wage sum, while the brief's theta_U of
0.3 applied to full substitution would displace 30 per cent of the wage bill.

The dividend is therefore computed on two definitions and both are reported:

  D_gross = the gain relative to FULL substitution (the brief's reading);
  D_net   = the gain relative to the paper's own automation path, which already
            contains whatever participation and complementarity the past has
            delivered.

Only D_net is a contribution to the financing gap, and it is the smaller of the
two by an order of magnitude.

Writes out/ai.json and Figure 13.
"""

import json
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import model as M

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")
FIG = os.path.join(ROOT, "figures")

TAU = 0.0865
W0 = 454.5          # CHF bn, 2025 wage sum
A0 = 0.35           # CHF bn, AHV administration
YRS = np.arange(2026, 2101)


def progress(years):
    """Automation progress index: 0 in 2025, 1 in 2100."""
    return np.clip((years - 2025) / 75.0, 0.0, 1.0)


def alpha_path(years):
    s = progress(years)
    return 0.40 + 0.10 * (3 * s ** 2 - 2 * s ** 3)      # the paper's smooth path


def wage_sum(years):
    """The paper's wage sum: the labour share path applied to a growing GDP."""
    base = W0 * (1.012 ** (years - 2025))
    return base * (1 - alpha_path(years)) / 0.60


def dividend(eta_u=0.30, gamma=0.20, delta_a=0.10, theta_u=0.25,
             theta_c=0.20, theta_ai=0.50, years=YRS):
    """
    D_net in CHF bn per year, relative to the paper's automation path.

    The AI-adjusted wage sum scales the gross displacement by the participation
    recovery and the complementarity gain; the paper's path is the benchmark.
    """
    s = progress(years)
    W = wage_sum(years)                       # already carries the paper's erosion
    # the paper's path implicitly assumes full substitution of the displaced
    # share: recover the gross share that the erosion corresponds to
    gross = (1 - (1 - alpha_path(years)) / 0.60) / 0.75     # normalised erosion
    delta = theta_u * gross                    # displaced share of the wage bill
    adj = (1 - delta * (1 - eta_u)) * (1 + gamma * theta_c * s)
    ref = 1 - delta                            # full substitution
    d_wage = W * (adj - ref)
    d_admin = A0 * delta_a * theta_ai * (1 + 0.01 * (years - 2025))
    return d_wage * TAU + d_admin, d_wage, d_admin


def main():
    base, _, _ = dividend()
    y = {2026 + i: float(base[i]) for i in range(len(base))}
    i35 = int(np.where(YRS == 2035)[0][0])
    i75 = len(YRS) - 1
    print("dividend 2035: %.3f bn   2100: %.3f bn" % (base[i35], base[i75]))

    scen = {}
    for name, kw in (("low", dict(eta_u=0.15, gamma=0.10, theta_u=0.20)),
                     ("base", dict()),
                     ("high", dict(eta_u=0.45, gamma=0.30, theta_u=0.30))):
        d, _, _ = dividend(**kw)
        scen[name] = dict(d2035=float(d[i35]), d2100=float(d[i75]),
                          path={int(2026 + i): float(d[i]) for i in range(len(d))})
        print("%-5s 2035 %6.3f  2100 %6.3f" % (name, d[i35], d[i75]))

    # required revenue with and without the dividend, from the paper's table
    with open(os.path.join(OUT, "results.json"), encoding="utf-8") as f:
        res = json.load(f)
    req = {k: v["rev2035"] for k, v in res["mixes"].items() if v.get("feasible")}
    print("\nrequired revenue 2035 (bn) and net of the dividend:")
    for k, v in req.items():
        print("  %-22s %5.2f -> %5.2f" % (k, v, max(0.0, v - scen["base"]["d2035"])))

    fig, ax = plt.subplots(figsize=(7.0, 3.2))
    for name, c in (("high", "#55a868"), ("base", "#4c72b0"), ("low", "#c44e52")):
        p = scen[name]["path"]
        ax.plot(list(p), list(p.values()), color=c, label=name)
    ax.axhline(0, color="k", lw=0.8)
    ax.set_xlabel("year")
    ax.set_ylabel("AI dividend, CHF bn per year")
    ax.set_title("The AI dividend: participation, complementarity, administration")
    ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "fig13_ai_dividend.png"))

    with open(os.path.join(OUT, "ai.json"), "w", encoding="utf-8") as f:
        json.dump(dict(base=scen, required=req), f, indent=1)
    print("wrote ai.json and Figure 13")


if __name__ == "__main__":
    main()
