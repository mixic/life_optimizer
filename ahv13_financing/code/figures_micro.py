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
Figure 6: within-cohort incidence.  (a) by quintile for the ranked mixes,
(b) singles against couples with children for the capital levy, (c) the
family differential by instrument, with the band over the declared
household-scale elasticities.

Reads out/micro_hbs.json, produced by micro_hbs.py.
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

M = json.load(open(os.path.join(OUT, "micro_hbs.json"), encoding="utf-8"))
plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": 0.28,
                     "figure.dpi": 160, "axes.spines.top": False,
                     "axes.spines.right": False})

MIXES = ["M2", "M4", "M6", "M7", "M8"]
LAB = {"M2": "MO + wealth", "M4": "MO + capital", "M6": "MO + federal",
       "M7": "MO + mixed", "M8": "capital only"}

fig = plt.figure(figsize=(9.6, 3.4))
gs = fig.add_gridspec(1, 3, width_ratios=[1.25, 1.0, 1.0], wspace=0.34)

# (a) by quintile ----------------------------------------------------------
ax0 = fig.add_subplot(gs[0, 0])
x = np.arange(5)
w = 0.16
for i, k in enumerate(MIXES):
    ax0.bar(x + (i - 2) * w, M["mixes"][k]["quintile"], w, label=LAB[k])
ax0.axhline(0, color="k", lw=0.8)
ax0.set_xticks(x)
ax0.set_xticklabels(["Q1", "Q2", "Q3", "Q4", "Q5"], fontsize=8)
ax0.set_ylabel("burden, % of household income")
ax0.set_title("(a) By quintile", fontsize=9)
ax0.legend(fontsize=6.2, ncol=2, loc="lower left")

# (b) singles against couples with children, capital levy ------------------
ax1 = fig.add_subplot(gs[0, 1])
single = [c["ev"]["M4"] for c in M["cells"] if c["type"] == "single_wa"]
couple = [c["ev"]["M4"] for c in M["cells"] if c["type"] == "couple_kids"]
ax1.plot(x, single, "o-", label="single")
ax1.plot(x, couple, "s--", label="couple with children")
ax1.axhline(0, color="k", lw=0.8)
ax1.set_xticks(x)
ax1.set_xticklabels(["Q1", "Q2", "Q3", "Q4", "Q5"], fontsize=8)
ax1.set_ylabel("burden, % of household income")
ax1.set_title("(b) Capital levy, by household type", fontsize=9)
ax1.legend(fontsize=7)

# (c) the family differential, with its band -------------------------------
ax2 = fig.add_subplot(gs[0, 2])
mix_names = ["M4", "M2", "M7", "VAT", "OIL"]
short = {"M4": "capital", "M2": "wealth", "M7": "mixed",
         "VAT": "VAT", "OIL": "fuel"}
pos = np.arange(len(mix_names))
med = [M["bands"]["%s|family" % m]["p50"] for m in mix_names]
lo = [M["bands"]["%s|family" % m]["p10"] for m in mix_names]
hi = [M["bands"]["%s|family" % m]["p90"] for m in mix_names]
ax2.errorbar(pos, med,
             yerr=[np.array(med) - np.array(lo), np.array(hi) - np.array(med)],
             fmt="o", color="#c44e52", capsize=3, lw=1.2, ms=5)
ax2.axhline(1.0, color="k", lw=0.8, ls=":")
ax2.set_xticks(pos)
ax2.set_xticklabels([short[m] for m in mix_names], rotation=20, fontsize=7.5)
ax2.set_ylim(0.95, 1.65)
ax2.set_ylabel("couple with children / single")
ax2.set_title("(c) Family differential, 10-90 band", fontsize=9)

fig.savefig(os.path.join(FIG, "fig6_within_cohort.png"), bbox_inches="tight")
print("figure 6 written")
