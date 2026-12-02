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
baseline_switch.py -- re-solve the model on the July 2026 revision and compare
with the August 2025 baseline.

The paper's fiscal block carries the August 2025 BSV path.  The July 2026
revision changes the current-account result in every year from 2027 to 2039.
Appendix J measures that difference by present value, holding the model's
structure.  This module does the same thing the other way round: it shifts the
expenditure path so that the model reproduces the *change* in the published net
result, re-runs the whole model, and reports the objects the propositions use.
The shift is d/(1-g), where d is the revision in the net result and g is the
share of expenditure that returns as revenue (VAT share, federal contribution and
other income), because an expenditure path that is one franc higher costs the
net result 1-g francs.

What it does not do is set the level of the net result to the published one. The
model's contribution rate is the 2025 statutory rate of 8.23 per cent rather than
the 8.65 of the accounts, which leaves its net result about CHF 2 bn below the
BSV's in every year; correcting that is a separate calibration and would move
every number in the paper. What this module does is apply the *revision*, which
is what the brief asks for, and the comparison is between two runs of the same
model.

Writes out/baseline_switch.json.
"""

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")
DATA = os.path.join(ROOT, "data")


def load_july():
    rows = {}
    with open(os.path.join(DATA, "bsv_2026-07_referenz.csv"), encoding="utf-8") as f:
        head = f.readline().strip().split(",")
        for line in f:
            v = line.strip().split(",")
            if len(v) < len(head):
                continue
            rows[int(v[0])] = float(v[1])
    return rows


def main():
    import model as M

    july = load_july()
    B = M.BSV.copy()
    years = B[:, 0].astype(int)
    E_old = B[:, 1].copy()
    # the share of expenditure that comes back as revenue, at the model's 2024
    # ratios, which is what run_all uses
    g = float((B[0, 3] + B[0, 4] + B[0, 5]) / B[0, 1])
    d = np.array([B[i, 6] - july[years[i]] if years[i] in july else 0.0
                  for i in range(len(B))])
    E_new = E_old + d / (1.0 - g)
    B_new = B.copy()
    B_new[:, 1] = E_new
    B_new[:, 2] = B[:, 2] * (E_new / E_old)     # keep the implied wage sum
    import run_all as RA
    base = RA.run(automation=True)          # the August 2025 path, same process

    M.BSV = B_new
    M.FISC = M.build_fiscal()
    RA.E = M.FISC["E"] / 1000.0             # the fiscal block reads this global
    res = RA.run(automation=True)

    def delta(path, key):
        a, b = base[path][key], res[path][key]
        return dict(old=a, new=b, diff=b - a)

    out = dict(
        g=g, shift_bn=[(int(y), float(x) / 1000.0) for y, x in zip(years, d / (1 - g))],
        status_quo=dict(G0=delta("status_quo", "G0"),
                        deplete=dict(old=base["status_quo"]["deplete"],
                                     new=res["status_quo"]["deplete"]),
                        tau=dict(old=base["status_quo"]["tau"],
                                 new=res["status_quo"]["tau"])),
        frozen=dict(G0=delta("frozen_tau", "G0"),
                    deplete=dict(old=base["frozen_tau"]["deplete"],
                                 new=res["frozen_tau"]["deplete"]),
                    min_ratio=delta("frozen_tau", "min_ratio")),
        mixes={k: dict(lam=delta("mixes", None) if False else dict(
            old=base["mixes"][k].get("lam"), new=res["mixes"][k].get("lam")),
            G0=dict(old=base["mixes"][k].get("G0"), new=res["mixes"][k].get("G0")),
            rev2025=dict(old=base["mixes"][k].get("rev2025"),
                         new=res["mixes"][k].get("rev2025")))
            for k in res["mixes"]},
    )
    print("revenue share of expenditure g = %.3f" % g)
    print("\nfrozen contribution rate:")
    print("  G0        %.1f -> %.1f  (%+.1f)" % (base["frozen_tau"]["G0"],
                                                res["frozen_tau"]["G0"],
                                                res["frozen_tau"]["G0"] - base["frozen_tau"]["G0"]))
    print("  deplete   %s -> %s" % (base["frozen_tau"]["deplete"],
                                    res["frozen_tau"]["deplete"]))
    print("\nstatus quo (closed loop):")
    for y in (2025, 2035, 2075):
        print("  tau %s  %.2f -> %.2f %%" % (y, 100 * base["status_quo"]["tau"][y],
                                             100 * res["status_quo"]["tau"][y]))
    print("  G0        %.1f -> %.1f" % (base["status_quo"]["G0"], res["status_quo"]["G0"]))
    print("\nmixes:")
    for k in ("M2_MO_wealth", "M4_MO_capital", "M7_MO_mixed", "M8_capital_only"):
        a, b = base["mixes"][k], res["mixes"][k]
        print("  %-20s lam %.3f -> %.3f   rev2025 %.2f -> %.2f   G0 %.1f -> %.1f"
              % (k, a["lam"], b["lam"], a["rev2025"], b["rev2025"], a["G0"], b["G0"]))

    with open(os.path.join(OUT, "baseline_switch.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("\nwrote baseline_switch.json")


if __name__ == "__main__":
    main()
