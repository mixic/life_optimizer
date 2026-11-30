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
"""Figures 11 and 12: the legal map, and the probability of availability."""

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

D = json.load(open(os.path.join(OUT, "legal.json"), encoding="utf-8"))
L = D["legal"]

plt.rcParams.update({"font.size": 8.5, "axes.grid": False, "figure.dpi": 160,
                     "axes.spines.top": False, "axes.spines.right": False})

names = list(L)
short = {"Mineral oil reallocation": "Mineral oil\nreallocation",
         "Capital-income levy": "Capital-income\nlevy",
         "Wealth tax": "Wealth tax",
         "Inheritance tax": "Inheritance tax",
         "Federal contribution": "Federal\ncontribution",
         "VAT increase": "VAT increase",
         "Wage contribution": "Wage\ncontribution"}

# ---------------------------------------------------------------- figure 11
rows = ["amendment\nrequired", "double majority\nrequired", "feasibility\nscore (0-5)"]
M = np.zeros((3, len(names)))
for j, k in enumerate(names):
    d = L[k]
    M[0, j] = 1.0 if d["needs_vote"] > 0.9 else (0.5 if d["needs_vote"] > 0 else 0.0)
    M[1, j] = M[0, j]
    # colour by ease, so green means "no obstacle"
    M[0, j] = 1.0 - M[0, j]
    M[1, j] = 1.0 - M[1, j]
    M[2, j] = d["score"] / 5.0

fig, ax = plt.subplots(figsize=(8.6, 2.9))
im = ax.imshow(M, cmap="RdYlGn", vmin=0, vmax=1, aspect="auto")
ax.set_yticks(range(3))
ax.set_yticklabels(rows, fontsize=7.5)
ax.set_xticks(range(len(names)))
ax.set_xticklabels([short.get(k, k) for k in names], fontsize=7)
for i in range(3):
    for j in range(len(names)):
        txt = ("%.1f" % L[names[j]]["score"]) if i == 2 else \
              ("no" if M[i, j] == 1 else ("maybe" if M[i, j] == 0.5 else "yes"))
        ax.text(j, i, txt, ha="center", va="center", fontsize=7.5, color="k")
ax.set_title("Legal position of each instrument (green: no obstacle)", pad=8)
fig.colorbar(im, ax=ax, shrink=0.75, ticks=[0, 0.5, 1],
             label="0 none, 0.5 contingent, 1 required")
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig11_legal_map.png"))
plt.close(fig)

# ---------------------------------------------------------------- figure 12
avail = [D["availability"][k] for k in names]
score = [L[k]["score"] for k in names]
fig, ax = plt.subplots(figsize=(8.2, 3.2))
x = np.arange(len(names))
bars = ax.bar(x, avail, color=plt.cm.RdYlGn(np.array(score) / 5.0), width=0.62)
ax.axhline(0.5, color="k", ls=":", lw=1, label="one half")
ax.set_xticks(x)
ax.set_xticklabels([short.get(k, k) for k in names], fontsize=7)
ax.set_ylabel("P(legally available)")
ax.set_ylim(0, 1.1)
for b, v in zip(bars, avail):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.02, "%.2f" % v,
            ha="center", fontsize=7.5)
ax.set_title("Probability that the instrument can be used at all, "
             "given the contested readings and the required vote")
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig12_legal_availability.png"))
plt.close(fig)
print("figures 11 and 12 written")
