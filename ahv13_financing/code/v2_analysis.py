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
v2_analysis.py -- the three computations that Version 2.0 adds to the paper:

  1. the substantive non-burdening constraint, on household types rather than
     on the instrument set: the burden each admissible mix places on workers,
     on pensioners, and on the household in the worst position, with the
     tolerance epsilon at which each mix becomes admissible;
  2. the robustness region of the existence set: how far each mix is from the
     boundary at which the constraint set becomes empty;
  3. the discounting band: the present-value gap under flat and declining
     discount schedules, which is why the headline is the annual flow.

Writes out/v2.json for the paper and the figures.
"""

import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import model as M
import run_all as R

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "out")

# cohort index i corresponds to model cohort c = i - 15:  the cohort that
# enters the model at age 20 in year 2025 + 5c.  In 2025, cohorts i <= 6 are
# aged 65 or more, cohorts i >= 7 are of working age.
PENSIONER_MAX = 6


def load():
    with open(os.path.join(OUT, "results.json"), encoding="utf-8") as f:
        return json.load(f)


def household_incidence(res):
    """Equivalent variation by household type, from the cohort series."""
    out = {}
    for name, v in res["mixes"].items():
        if not v.get("feasible"):
            continue
        ev = v["EV"]
        keys = sorted(int(c) for c in ev)
        vals = np.array([ev[str(k)] for k in keys])
        pens = vals[:PENSIONER_MAX + 1]
        work = vals[PENSIONER_MAX + 1:]
        out[name] = dict(
            pensioners=float(np.mean(pens)),
            workers=float(np.mean(work)),
            worst=float(np.min(vals)),
            worst_is_pensioner=bool(np.argmin(vals) <= PENSIONER_MAX),
            eps_star=float(-np.min(vals)),          # tolerance at which admissible
            eps_work=float(-np.mean(work)),
        )
    return out


def robustness(res):
    """Distance from emptiness: the scale each mix carries against the scale at
    which its instruments hit the political ceilings."""
    out = {}
    for name, v in res["mixes"].items():
        if not v.get("feasible"):
            continue
        r = v["rates"]
        # the binding instrument, scaled to its reference ceiling
        caps = []
        if r["capital_rate"] > 0:
            caps.append(("capital", r["capital_rate"], 0.03))
        if r["wealth_rate"] > 0:
            caps.append(("wealth", r["wealth_rate"], 0.005))
        if r["inherit_rate"] > 0:
            caps.append(("inheritance", r["inherit_rate"], 0.20))
        binding = max(caps, key=lambda t: t[1] / t[2]) if caps else None
        out[name] = dict(
            lam=float(v["lam"]),
            g0=float(v["G0"]),
            binding=binding[0] if binding else "none",
            rate=float(binding[1]) if binding else 0.0,
            cap=float(binding[2]) if binding else 0.0,
            utilisation=float(binding[1] / binding[2]) if binding else 0.0,
            headroom=float(1.0 - binding[1] / binding[2]) if binding else None,
        )
    return out


def discounting():
    """
    The present-value gap under flat and declining discount schedules.

    The primary deficit path does not depend on the discount rate: it is fixed by
    the frozen contribution rate and the model's wage sum. Only the discounting of
    that path changes, so one evaluation of the path is enough.
    """
    tau0 = np.full(len(R.YRS), R.P["tau0"])
    pol, sol, agg, U = R.olg_paths(np.interp(R.YRS5, R.YRS, tau0))
    W = R.to_annual(agg["W"])
    sus = R.sustainability(np.zeros(len(R.YRS)), tau0, W)
    defi = sus["defi"]
    yrs = R.YRS - 2025

    def pv(schedule):
        disc = (1.0 + schedule) ** -yrs
        pv_flow = float(np.sum(defi[1:] * disc[1:]))
        tail = float(np.mean(defi[-6:])) / schedule[-1] * disc[-1]
        return pv_flow + tail - R.P["fund_2025"]

    out = {str(r): pv(np.full(len(yrs), r)) for r in (0.01, 0.02, 0.03)}
    out["ramp"] = pv(np.linspace(0.025, 0.012, len(yrs)))
    out["check_2pct_sustainability"] = float(sus["G0"])
    return out


def main():
    res = load()
    inc = household_incidence(res)
    rob = robustness(res)
    disc = discounting()

    print("mix                   workers  pensioners   worst  eps*   util  binding")
    for k, v in inc.items():
        r = rob.get(k, {})
        print("%-20s %8.4f  %8.4f  %7.4f %6.4f  %5.2f  %s"
              % (k, v["workers"], v["pensioners"], v["worst"], v["eps_star"],
                 r.get("utilisation", 0.0), r.get("binding", "-")))
    print()
    print("discounting:", {k: round(v, 1) for k, v in disc.items()})

    with open(os.path.join(OUT, "v2.json"), "w", encoding="utf-8") as f:
        json.dump(dict(incidence=inc, robustness=rob, discounting=disc), f, indent=1)
    print("wrote v2.json")


if __name__ == "__main__":
    main()
