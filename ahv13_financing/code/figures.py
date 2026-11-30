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

"""Figures and paper tables for the A13-AHV paper."""
import json
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "out")
FIG = os.path.join(HERE, "..", "figures")
os.makedirs(FIG, exist_ok=True)

R = json.load(open(os.path.join(OUT, "results.json"), encoding="utf-8"))
RN = json.load(open(os.path.join(OUT, "results_noauto.json"), encoding="utf-8"))
T = json.load(open(os.path.join(OUT, "tables.json"), encoding="utf-8"))

plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": 0.3,
                     "figure.dpi": 160, "axes.spines.top": False,
                     "axes.spines.right": False})

# ---------------------------------------------------------------- figure 1
fp = np.genfromtxt(os.path.join(OUT, "fund_paths.csv"), delimiter=",", names=True)
yrs = fp["year"]
fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.4))
ax[0].plot(yrs, fp["SQ"], lw=2, label="status quo (endogenous $\\tau$)")
ax[0].plot(yrs, fp["frozen"], lw=1.6, ls="--", label="$\\tau$ frozen at 8.65 %")
for k, c in (("M2", "#1f77b4"), ("M4", "#2ca02c"), ("M6", "#d62728")):
    ax[0].plot(yrs, fp[k], lw=1.2, label=f"mix {k}")
ax[0].axhline(0, color="k", lw=0.8)
ax[0].set_xlim(2025, 2100)
ax[0].set_ylim(-20, 260)
ax[0].set_xlabel("year")
ax[0].set_ylabel("AHV fund, CHF bn (real 2024)")
ax[0].set_title("(a) AHV fund under alternative financing")
ax[0].legend(fontsize=7, loc="upper left")
# contribution rate path
yt = sorted(int(k) for k in R["status_quo"]["tau"])
y = np.array(yt, float)
tau = [R["status_quo"]["tau"][str(int(v))] for v in y]
ax[1].plot(y, np.array(tau) * 100, "o-", lw=2, label="status quo $\\tau_t$")
ax[1].axhline(8.65, color="k", ls=":", lw=1.2, label="statutory rate 8.65 %")
ax[1].set_xlabel("year")
ax[1].set_ylabel("contribution rate, % of wage sum")
ax[1].set_title("(b) The boomerang: required contribution rate")
ax[1].legend(fontsize=7)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig1_fund_and_tau.png"))
plt.close(fig)

# ---------------------------------------------------------------- figure 2
fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.4))
# cohort EV for selected mixes
coh = np.array([int(c) for c in sorted(R["mixes"]["M4_MO_capital"]["EV"], key=int)])
for name, lab in (("M2_MO_wealth", "MO + wealth tax"),
                  ("M4_MO_capital", "MO + capital-income levy"),
                  ("M6_MO_federal", "MO + federal contribution")):
    m = R["mixes"][name]
    ev = np.array([m["EV"][str(int(c))] for c in coh])
    ax[0].plot(coh, ev * 100, lw=1.4, label=lab)
ax[0].axhline(0, color="k", lw=0.8)
ax[0].set_xlabel("birth cohort")
ax[0].set_ylabel("equivalent variation, % of lifetime resources")
ax[0].set_title("(a) Lifetime incidence, relative to the status quo")
ax[0].legend(fontsize=7)
ax[0].set_xlim(2025, 2200)
# required revenue vs scenario
lab, rev25, rev35 = [], [], []
for x in T["rows"]:
    if x["scenario"] == "automation":
        lab.append(x["mix"].split("_", 1)[1].replace("_", " "))
        rev25.append(x["rev2025"])
        rev35.append(x["rev2035"])
ypos = np.arange(len(lab))
ax[1].barh(ypos - 0.2, rev25, 0.38, label="2025")
ax[1].barh(ypos + 0.2, rev35, 0.38, label="2035")
ax[1].set_yticks(ypos)
ax[1].set_yticklabels(lab, fontsize=7)
ax[1].set_xlabel("CHF bn (real 2024)")
ax[1].set_title("(b) Revenue needed to meet both constraints")
ax[1].legend(fontsize=7)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig2_incidence_revenue.png"))
plt.close(fig)

# ---------------------------------------------------------------- figure 3
fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.4))
g = np.array([float(v) for v in R["ga_sq"].values()])
cs = np.array([int(k) for k in R["ga_sq"].keys()])
o = np.argsort(cs)
ax[0].bar(cs[o], g[o], width=3.6, color="#4c72b0")
ax[0].axhline(0, color="k", lw=0.8)
ax[0].set_xlabel("birth cohort")
ax[0].set_ylabel("PV of net payments, CHF thousands")
ax[0].set_title("(a) Generational accounts, status quo")
ax[0].set_xlim(2020, 2200)
# sensitivity of G0 to the discount rate is computed elsewhere; show revenue
# requirement under the two automation scenarios
lab2, a, b = [], [], []
for x in T["rows"]:
    if x["scenario"] != "automation":
        continue
    name = x["mix"]
    w = RN["mixes"].get(name, {})
    lab2.append(name.split("_", 1)[1].replace("_", " "))
    a.append(x["rev2035"])
    b.append(w.get("rev2035", 0) if w.get("feasible") else 0)
ypos = np.arange(len(a))
ax[1].barh(ypos - 0.2, a, 0.38, label="automation scenario")
ax[1].barh(ypos + 0.2, b, 0.38, label="no further automation")
ax[1].set_yticks(ypos)
ax[1].set_yticklabels(lab2, fontsize=7)
ax[1].set_xlabel("revenue needed in 2035, CHF bn")
ax[1].set_title("(b) The cost of the automation channel")
ax[1].legend(fontsize=7)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig3_accounts_automation.png"))
plt.close(fig)

print("figures written")
