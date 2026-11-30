# -*- coding: utf-8 -*-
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

"""Figures for konjunktur_mc.  Reads out/results.json and out/paths.npz."""

from __future__ import annotations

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

R = json.load(open(os.path.join(OUT, "results.json"), encoding="utf-8"))
Z = np.load(os.path.join(OUT, "paths.npz"))
S = R["strategies"]
K = R["konjunktur"]

plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": 0.28,
                     "figure.dpi": 160, "axes.spines.top": False,
                     "axes.spines.right": False, "lines.linewidth": 1.6})
C = {"S0_status_quo": "#4c72b0", "S6_annual_balance": "#2b2b2b",
     "S1_prefund": "#dd8452", "S2_vat": "#55a868",
     "S3_capital": "#c44e52", "S4_mineral_oil": "#8172b3",
     "S5_household_saving": "#937860"}
SHORT = {"S0_status_quo": "S0 status quo", "S6_annual_balance": "S6 annual balance",
         "S1_prefund": "S1 pre-funding", "S2_vat": "S2 VAT",
         "S3_capital": "S3 capital levy", "S4_mineral_oil": "S4 mineral oil",
         "S5_household_saving": "S5 household saving"}


def yrs(d):
    return np.array([int(k) for k in d])


# ---------------------------------------------------------------- figure 1
ser = K["series"]
y = np.array(ser["year"])
fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.5))
ax[0].fill_between(y, ser["g_p05"], ser["g_p95"], color="#4c72b0", alpha=0.20,
                   label="5–95 % of paths")
ax[0].plot(y, ser["g_p50"], color="#4c72b0", lw=2, label="median")
ax[0].axhline(0.016, color="k", ls=":", lw=1, label="mean 1.6 %")
ax[0].set_xlabel("year")
ax[0].set_ylabel("real GDP growth")
ax[0].set_title("(a) Swiss Konjunktur")
ax[0].legend(fontsize=7, loc="lower left")

oil50 = np.exp(Z["oil"][:, 24]) * 75.0
ax[1].hist(oil50, bins=45, color="#c44e52", alpha=0.75, density=True)
for q, lab in ((0.5, "median"), (0.95, "95th percentile")):
    v = np.quantile(oil50, q)
    ax[1].axvline(v, color="k", ls="--" if q == 0.95 else "-", lw=1.2,
                  label=f"{lab}: {v:.0f} USD")
ax[1].set_xlabel("Brent in 2050, USD/bbl")
ax[1].set_ylabel("density across paths")
ax[1].set_title("(b) Oil price in 2050, with conflict jumps")
ax[1].legend(fontsize=7)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig1_konjunktur.png"))
plt.close(fig)

# ---------------------------------------------------------------- figure 2
fig, ax = plt.subplots(1, 3, figsize=(9.6, 3.1))
tags = ["low", "base", "high"]
lab = ["low risk", "baseline", "high risk"]
W = R["war_sensitivity"]
for a, key, title in ((ax[0], "p_war", "P(at least one war year)"),
                      (ax[1], "g_mean", "mean GDP growth"),
                      (ax[2], "fund_2050", "AHV fund 2050, CHF bn")):
    vals = [W[t][key] for t in tags]
    bars = a.bar(lab, vals, color=["#55a868", "#4c72b0", "#c44e52"], width=0.6)
    a.set_title(title, fontsize=9)
    for b, v in zip(bars, vals):
        a.text(b.get_x() + b.get_width() / 2, v, f"{v:.3g}",
               ha="center", va="bottom", fontsize=8)
    if key == "g_mean":
        a.set_ylim(min(vals) * 0.9, max(vals) * 1.05)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig2_war_risk.png"))
plt.close(fig)

# ---------------------------------------------------------------- figure 3
fig, ax = plt.subplots(figsize=(7.4, 3.8))
for k in ("S0_status_quo", "S6_annual_balance", "S1_prefund", "S2_vat",
          "S3_capital", "S4_mineral_oil"):
    d = S[k]["tau_path"]
    ax.plot(yrs(d), np.array(list(d.values())) * 100, color=C[k], label=SHORT[k])
ax.axhline(8.65, color="k", ls=":", lw=1, label="statutory rate 8.65 %")
ax.set_xlabel("year")
ax.set_ylabel("contribution rate, % of the wage sum")
ax.set_title("Who pays, and when: the contribution rate under each strategy")
ax.legend(fontsize=7, ncol=2, loc="upper left")
ax.set_ylim(8.0, 14.0)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig3_tau_paths.png"))
plt.close(fig)

# ---------------------------------------------------------------- figure 4
fig, ax = plt.subplots(figsize=(7.4, 3.6))
for k in ("S0_status_quo", "S6_annual_balance", "S3_capital", "S4_mineral_oil"):
    d = S[k]["fund_path"]
    ax.plot(yrs(d), list(d.values()), color=C[k], label=SHORT[k])
    if k == "S0_status_quo":
        lo = S[k]["fund_p10"]
        ax.fill_between(yrs(d), np.array(list(lo.values())),
                        np.array(list(d.values())), color=C[k], alpha=0.12)
ax.axhline(0, color="k", lw=0.8)
ax.set_xlabel("year")
ax.set_ylabel("AHV fund, CHF bn (real)")
ax.set_title("The fund under each strategy (shaded: 10th percentile to median, S0)")
ax.legend(fontsize=7)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig4_fund.png"))
plt.close(fig)

# ---------------------------------------------------------------- figure 5
fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.4))
names = [k for k in S]
xs = np.arange(len(names))
pov = [S[k]["poverty_2075"] * 100 for k in names]
debt = [S[k]["debt_ratio_2075"] * 100 for k in names]
ax[0].bar(xs, pov, color=[C[k] for k in names])
ax[0].set_xticks(xs)
ax[0].set_xticklabels([SHORT[k] for k in names], rotation=35, ha="right", fontsize=7)
ax[0].set_ylabel("poverty rate, % (2075)")
ax[0].set_title("(a) Social outcome")
ax[0].set_ylim(min(pov) - 0.3, max(pov) + 0.3)
ax[1].bar(xs, debt, color=[C[k] for k in names])
ax[1].set_xticks(xs)
ax[1].set_xticklabels([SHORT[k] for k in names], rotation=35, ha="right", fontsize=7)
ax[1].set_ylabel("federal debt / GDP, % (2075)")
ax[1].set_title("(b) The state's balance sheet")
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig5_social_state.png"))
plt.close(fig)

# ---------------------------------------------------------------- figure 6
fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.4))
base = S["S0_status_quo"]["p_recession_years"] * 100
p_adj = [S[k]["p_adjust"] * 100 for k in names]
p_rec = [S[k]["p_adjust_in_recession"] * 100 for k in names]
xs = np.arange(len(names))
ax[0].bar(xs - 0.2, p_adj, 0.38, color="#4c72b0", label="needs an adjustment")
ax[0].bar(xs + 0.2, p_rec, 0.38, color="#c44e52", label="of which in a contraction")
ax[0].axhline(base, color="k", ls="--", lw=1,
              label=f"unconditional contraction years ({base:.0f} %)")
ax[0].set_xticks(xs)
ax[0].set_xticklabels([SHORT[k] for k in names], rotation=35, ha="right", fontsize=7)
ax[0].set_ylabel("%")
ax[0].set_title("(a) How often is an adjustment needed?")
ax[0].legend(fontsize=6.5, loc="lower right")

j_rec = [S[k]["jump_in_recession"] * 100 for k in names]
j_exp = [S[k]["jump_in_expansion"] * 100 for k in names]
ax[1].bar(xs - 0.2, j_exp, 0.38, color="#55a868", label="in an expansion")
ax[1].bar(xs + 0.2, j_rec, 0.38, color="#c44e52", label="in a contraction")
ax[1].set_xticks(xs)
ax[1].set_xticklabels([SHORT[k] for k in names], rotation=35, ha="right", fontsize=7)
ax[1].set_ylabel("median jump, percentage points")
ax[1].set_title("(b) Size of the first jump")
ax[1].legend(fontsize=7)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig6_procyclical.png"))
plt.close(fig)

print("figures written to", FIG)
