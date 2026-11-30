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
"""Figure 10: within-cohort incidence by income quintile and household type."""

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

M = json.load(open(os.path.join(OUT, "micro.json"), encoding="utf-8"))
plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": 0.28,
                     "figure.dpi": 160, "axes.spines.top": False,
                     "axes.spines.right": False})

LAB = {"M2_MO_wealth": "MO + wealth", "M4_MO_capital": "MO + capital",
       "M6_MO_federal": "MO + federal", "M7_MO_mixed": "MO + mixed",
       "M8_capital_only": "capital only"}
names = [k for k in LAB if k in M]

fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.6))
w = 0.16
x = np.arange(5)
for i, k in enumerate(names):
    ev = 100 * np.array(M[k]["ev"])
    ax[0].bar(x + (i - 2) * w, ev, w, label=LAB[k])
ax[0].axhline(0, color="k", lw=0.8)
ax[0].set_xticks(x)
ax[0].set_xticklabels(["Q1\npoorest", "Q2", "Q3", "Q4", "Q5\nrichest"], fontsize=7)
ax[0].set_ylabel("equivalent variation, % of income")
ax[0].set_title("(a) Within-cohort incidence by quintile")
ax[0].legend(fontsize=6.5, ncol=2)

k = "M4_MO_capital"
ev = 100 * np.array(M[k]["ev"])
evf = 100 * np.array(M[k]["ev_family"])
ax[1].plot(x, ev, "o-", label="single, no children")
ax[1].plot(x, evf, "s--", label="with children")
ax[1].axhline(0, color="k", lw=0.8)
ax[1].set_xticks(x)
ax[1].set_xticklabels(["Q1", "Q2", "Q3", "Q4", "Q5"], fontsize=8)
ax[1].set_ylabel("equivalent variation, % of income")
ax[1].set_title("(b) Household type: the capital levy mix")
ax[1].legend(fontsize=7)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig10_within_cohort.png"))
print("figure 10 written")
