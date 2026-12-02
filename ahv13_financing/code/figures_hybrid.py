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
Figure 15: the cost of the constraint.  (a) the capital-levy rate that remains
necessary against the excess burden per franc of revenue, for a grid of payroll
and VAT concessions; (b) the same cells scored by the vote model of Appendix F.

Reads out/hybrid.json, produced by hybrid.py.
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

H = json.load(open(os.path.join(OUT, "hybrid.json"), encoding="utf-8"))
rows = [r for r in H["rows"] if r.get("ok")]
plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": 0.28,
                     "figure.dpi": 160, "axes.spines.top": False,
                     "axes.spines.right": False})

fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.5))

# (a) the frontier ---------------------------------------------------------
rate = np.array([r["rate"] for r in rows])
meb = np.array([100 * r["meb_per_franc"] for r in rows])
wage = np.array([r["d_tau"] for r in rows])
vat = np.array([r["d_vat"] for r in rows])
sc = ax[0].scatter(rate, meb, c=wage + vat, cmap="viridis", s=42,
                   edgecolor="k", linewidth=0.4, zorder=3)
ax[0].plot(rate[0], meb[0], "o", ms=9, mfc="none", mec="#c44e52", mew=1.6,
           zorder=4, label="the paper's mix, no concession")
ax[0].set_xlabel("capital-levy rate still required, % of the capital base")
ax[0].set_ylabel("excess burden, % of revenue raised")
ax[0].set_title("(a) The price of the constraint", fontsize=9)
ax[0].invert_xaxis()
ax[0].legend(fontsize=6.5, loc="upper left")
cb = fig.colorbar(sc, ax=ax[0], fraction=0.046, pad=0.02)
cb.set_label("concession, pp of payroll plus VAT", fontsize=7)
cb.ax.tick_params(labelsize=6.5)

# (b) the vote model -------------------------------------------------------
order = sorted(rows, key=lambda r: (r["d_tau"], r["d_vat"]))
labels = ["%g/%g" % (r["d_tau"], r["d_vat"]) for r in order]
vals = [100 * r["support"] for r in order]
x = np.arange(len(order))
ax[1].bar(x, vals, color="#4c72b0", width=0.72)
ax[1].axhline(50, color="k", lw=0.8, ls=":")
ax[1].set_ylim(0, 60)
ax[1].set_xticks(x)
ax[1].set_xticklabels(labels, rotation=90, fontsize=6)
ax[1].set_xlabel("payroll / VAT concession, pp", fontsize=7)
ax[1].set_ylabel("predicted yes share, %")
ax[1].set_title("(b) What the vote model says about them", fontsize=9)

fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig15_hybrid_frontier.png"), bbox_inches="tight")
print("figure 15 written")
