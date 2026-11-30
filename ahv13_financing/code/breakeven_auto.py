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
breakeven_auto.py -- how far the labour share can fall before the capital levy
hits its political ceiling.

The paper's central quantitative result depends on the automation scenario: the
labour share falls from 0.40 to 0.50 (in alpha, the capital share) between 2025
and 2100, and the required revenue roughly triples.  A referee will ask how much
of the answer that scenario carries.  This module answers it by re-solving the
capital-income mix for a grid of terminal capital shares and reporting the rate
the mix requires against its ceiling.

The terminal share is patched into the model's parameter dictionary, which the
demographic and production blocks share, and the mix is solved with the same
bisection the paper uses.  Writes out/breakeven_auto.json.

Usage: py -3 code/breakeven_auto.py [alpha_end ...]
"""

import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_all as RA  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")

# the ceiling of the capital-income levy under assumption A8, and the reference
# rate of the instrument (Table 1 of the paper)
CEILING = 0.03
REFERENCE = 0.01


def solve_at(alpha_end):
    """Solve the mineral-oil-plus-capital mix at a terminal capital share."""
    RA.P["alpha1"] = float(alpha_end)
    t0 = time.time()
    res = RA.run(automation=True)
    lam = res["mixes"]["M4_MO_capital"]["lam"]
    rate = lam * REFERENCE
    mo = res["mixes"]["M4_MO_capital"].get("rev2025")
    return dict(alpha_end=float(alpha_end), lam=float(lam), rate=float(rate),
                feasible=bool(rate <= CEILING), rev2025=mo,
                margin=float(CEILING - rate), seconds=round(time.time() - t0, 1))


def main():
    grid = [float(x) for x in sys.argv[1:]] or [0.55, 0.60]
    out = []
    for a in grid:
        r = solve_at(a)
        out.append(r)
        print("alpha_end %.2f  lambda %.3f  capital rate %.2f %%  feasible %s  (%.0f s)"
              % (a, r["lam"], 100 * r["rate"], r["feasible"], r["seconds"]),
              flush=True)
    # the calibrated case, from the stored results
    with open(os.path.join(OUT, "results.json"), encoding="utf-8") as f:
        base = json.load(f)
    lam0 = base["mixes"]["M4_MO_capital"]["lam"]
    out.insert(0, dict(alpha_end=0.50, lam=lam0, rate=lam0 * REFERENCE,
                       feasible=lam0 * REFERENCE <= CEILING,
                       margin=CEILING - lam0 * REFERENCE, seconds=0.0))
    with open(os.path.join(OUT, "breakeven_auto.json"), "w", encoding="utf-8") as f:
        json.dump(dict(ceiling=CEILING, reference=REFERENCE, rows=out), f, indent=1)
    print("\nwrote breakeven_auto.json")


if __name__ == "__main__":
    main()
