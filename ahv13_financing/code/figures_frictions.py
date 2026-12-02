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
Figure 16: the two residence-based instruments net of avoidance.  (a) the
revenue each raises against the rate, with the required revenue and the
political ceiling; (b) the marginal excess burden per franc, with and without
the avoidance channel.

Reads out/frictions.json, produced by frictions.py.
"""

import json
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")
FIG = os.path.join(ROOT, "figures")

F = json.load(open(os.path.join(OUT, "frictions.json"), encoding="utf-8"))
plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": 0.28,
                     "figure.dpi": 160, "axes.spines.top": False,
                     "axes.spines.right": False})

fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.5))
theta = np.linspace(0.0, 0.06, 400)

for inst, colour in (("capital", "#4c72b0"), ("wealth", "#c44e52")):
    b0 = F["bases"][inst]
    a0 = F["a0"][inst]
    eti = F["eti"]
    rev = theta * b0 * (1 - a0) * (1 - theta) ** eti
    ax[0].plot(100 * theta, rev, color=colour, lw=1.5,
               label="capital levy" if inst == "capital" else "wealth tax")
    ax[0].axhline(F["req"][inst], color=colour, ls=":", lw=1.0)
    ax[0].axvline(100 * F["ceilings"][inst], color=colour, ls="--", lw=0.9, alpha=0.7)
    ax[0].plot(100 * F["rows"][inst]["rate"], F["req"][inst], "o",
               color=colour, ms=6)
    meb = F["meb0"][inst] + 0.5 * eti * theta / (1 - theta)
    ax[1].plot(100 * theta, 100 * meb, color=colour, lw=1.5)
    ax[1].axhline(100 * F["meb0"][inst], color=colour, ls=":", lw=1.0)
    ax[1].plot(100 * F["rows"][inst]["rate"], 100 * F["rows"][inst]["meb_net"],
               "o", color=colour, ms=6)

ax[0].set_xlabel("statutory rate, %")
ax[0].set_ylabel("revenue, CHF bn")
ax[0].set_title("(a) Net revenue and the two ceilings", fontsize=9)
ax[0].legend(fontsize=7, loc="upper left")
ax[0].annotate("required 4.87 bn", xy=(1.0, F["req"]["capital"]), fontsize=6.5,
               xytext=(0.5, F["req"]["capital"] + 1.2))
ax[0].annotate("required 5.85 bn", xy=(1.0, F["req"]["wealth"]), fontsize=6.5,
               xytext=(2.6, F["req"]["wealth"] + 0.6))

ax[1].set_xlabel("statutory rate, %")
ax[1].set_ylabel("marginal excess burden, % of revenue")
ax[1].set_title("(b) The cost per franc, with avoidance", fontsize=9)

fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig16_frictions.png"), bbox_inches="tight")
print("figure 16 written")
