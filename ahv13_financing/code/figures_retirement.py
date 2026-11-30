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
"""Figures 7-9 of the paper: the retirement-age lever, the support ratio, and
the political feasibility map."""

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
os.makedirs(FIG, exist_ok=True)

D = json.load(open(os.path.join(OUT, "retirement.json"), encoding="utf-8"))
K = json.load(open(os.path.join(OUT, "results.json"), encoding="utf-8"))

plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": 0.28,
                     "figure.dpi": 160, "axes.spines.top": False,
                     "axes.spines.right": False, "lines.linewidth": 1.6})

ages = [r["age"] for r in D["rows"]]
gap35 = [r["gap_2035"] for r in D["rows"]]
g0 = [r["g0"] for r in D["rows"]]
req = [r["required"] for r in D["rows"]]

# ---------------------------------------------------------------- figure 4
fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.5))
ax0b = ax[0].twinx()
ax0b.plot(ages, gap35, "o-", color="#4c72b0",
          label="current-account gap, 2035 (right)")
ax0b.set_ylabel("current-account gap 2035, CHF bn", color="#4c72b0")
ax0b.tick_params(axis="y", colors="#4c72b0")
ax0b.grid(False)
ax[0].plot(ages, g0, "s-", color="#c44e52", label="present-value gap $G_0$ (left)")
ax[0].axhline(0, color="k", lw=0.8)
ax[0].axvline(D["break_even"], color="k", ls=":", lw=1,
              label=f"break-even {D['break_even']:.1f}")
ax[0].set_xlabel("statutory retirement age")
ax[0].set_ylabel("present-value gap, CHF bn")
ax[0].set_title("(a) The lever: what one year of age is worth")
ax[0].legend(fontsize=7)

names = ["M2_MO_wealth", "M3_MO_inheritance", "M4_MO_capital",
         "M6_MO_federal", "M7_MO_mixed"]
labels = {"M2_MO_wealth": "MO + wealth", "M3_MO_inheritance": "MO + inheritance",
          "M4_MO_capital": "MO + capital levy", "M6_MO_federal": "MO + federal",
          "M7_MO_mixed": "MO + mixed"}
for i, n in enumerate(names):
    if n not in D["mixes"]:
        continue
    m = D["mixes"][n]
    ax[1].plot(ages, [m[str(int(a))] for a in ages], "o-", label=labels[n],
               color=plt.cm.viridis(i / (len(names) - 1)))
ax[1].set_xlabel("statutory retirement age")
ax[1].set_ylabel("instrument scale $\\lambda$")
ax[1].set_title("(b) What the financing mix has to do")
ax[1].legend(fontsize=7)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig4_retirement_age.png"))
plt.close(fig)

# ---------------------------------------------------------------- figure 5
S = D["support"]
fig, ax = plt.subplots(figsize=(6.8, 3.4))
ax.plot(S["hist_years"], S["hist_vals"], "o-", color="#2b2b2b",
        label="contributors per pensioner, 1960–2025")
ax.plot(S["fut_years"], S["ref"], "-", color="#4c72b0", lw=2,
        label="projection, reference")
ax.fill_between(S["fut_years"], S["lo"], S["hi"], color="#4c72b0", alpha=0.18,
                label="scenario band")
ax.axhline(1.0, color="k", lw=0.8, ls=":")
for y in (2025, 2035, 2050):
    i = int(np.argmin(np.abs(np.array(S["fut_years"]) - y)))
    ax.annotate(f"{S['ref'][i]:.2f}", (y, S["ref"][i]),
                textcoords="offset points", xytext=(0, 8), fontsize=7,
                ha="center", color="#4c72b0")
ax.set_xlabel("year")
ax.set_ylabel("contributors per pensioner")
ax.set_title("The support ratio, 1960–2050")
ax.legend(fontsize=7)
ax.set_ylim(0.8, 5.4)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig5_support_ratio.png"))
plt.close(fig)

# ---------------------------------------------------------------- figure 12
# Conditions, scored from the analysis: 2 = satisfied, 1 = conditional,
# 0 = not satisfied.
INSTRUMENTS = [
    ("Mineral oil reallocation", 2, 1, 1),
    ("Mineral oil surcharge", 0, 0, 0),
    ("Federal wealth tax", 2, 0, 0),
    ("Inheritance tax", 2, 0, 0),
    ("Capital-income levy", 2, 1, 1),
    ("Financial transaction tax", 0, 0, 0),
    ("Federal contribution", 2, 0, 0),
    ("VAT increase", 0, 0, 0),
    ("Wage contributions", 0, 0, 0),
]
fig, ax = plt.subplots(figsize=(7.2, 3.9))
rows = [r[0] for r in INSTRUMENTS]
vals = np.array([[r[1], r[2], r[3]] for r in INSTRUMENTS], dtype=float)
im = ax.imshow(vals, cmap="RdYlGn", vmin=0, vmax=2, aspect="auto")
ax.set_xticks([0, 1, 2])
ax.set_xticklabels(["non-burdening\nconstraint", "referendum\nmajority",
                    "admissible\n(both)"], fontsize=8)
ax.set_yticks(range(len(rows)))
ax.set_yticklabels(rows, fontsize=8)
for i in range(len(rows)):
    for j in range(3):
        mark = {0: r"$\times$", 1: r"$\sim$", 2: r"$\checkmark$"}[int(vals[i, j])]
        ax.text(j, i, mark, ha="center", va="center", fontsize=11, color="k")
ax.set_title("Two constraints, and their intersection")
fig.colorbar(im, ax=ax, shrink=0.6, ticks=[0, 1, 2],
             label="0 not met, 1 conditional, 2 met")
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig12_political_map.png"))
plt.close(fig)

print("figures 4, 5 and 12 written")
