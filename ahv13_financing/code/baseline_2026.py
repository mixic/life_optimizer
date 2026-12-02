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
baseline_2026.py -- the July 2026 BSV revision, and what it does to the two
objects the paper's constraint is built on.

The paper's fiscal block reproduces the August 2025 BSV reference scenario.  On
2 July 2026 the Federal Social Insurance Office published a revised set of
financial perspectives, in 2025 prices, built on its ATLAS model and on the
employment data for 2025.  The revision is small in present value and larger in
the later years: the average current-account deficit over 2031 to 2040 is
CHF 4.1 bn instead of 3.7, and the fund reaches 23 per cent of annual
expenditure by 2040 instead of 33.

This module does not re-solve the model on the new baseline.  It measures the
difference between the two net-result paths and translates it into the two
objects the paper's propositions use: the intertemporal gap G0 and the required
permanent revenue R*.  The paper keeps the August 2025 baseline, and Appendix J
reports this delta beside it, because the ATLAS component table (expenditure,
VAT, federal contribution and other revenue separately) is not in the
replication package and mixing the new net series with the old component split
would misstate the incidence.

Writes out/baseline_2026.json.
"""

import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")
DATA = os.path.join(ROOT, "data")

R_F = 0.02          # discount rate for G0, as in the paper
LAST = 2040         # last year of the published series
BASE_YEAR = 2025    # year from which the present value is taken


def load_july():
    """The July 2026 series, one row per year."""
    rows = {}
    with open(os.path.join(DATA, "bsv_2026-07_referenz.csv"), encoding="utf-8") as f:
        head = f.readline().strip().split(",")
        for line in f:
            v = line.strip().split(",")
            if len(v) < len(head):
                continue
            rows[int(v[0])] = dict(zip(head, v))
    return rows


def load_august():
    """The August 2025 net result, from the model's baseline table."""
    import model as M
    B = M.BSV
    return {int(y): float(n) for y, n in zip(B[:, 0], B[:, 6])}


def main():
    aug = load_august()
    jul = load_july()
    years = [y for y in sorted(aug) if BASE_YEAR < y <= LAST]

    extra = {y: aug[y] - float(jul[y]["umlageergebnis_mio_preise2025"])
             for y in years}
    disc = {(1 + R_F) ** -(y - BASE_YEAR) for y in years}
    pv = sum(extra[y] * (1 + R_F) ** -(y - BASE_YEAR) for y in years)

    tail = {}
    for name, series in (("august", aug),
                         ("july", {y: float(jul[y]["umlageergebnis_mio_preise2025"])
                                   for y in years})):
        last5 = [-series[y] for y in sorted(series)[-5:]]
        tail[name] = float(np.mean(last5)) / R_F * (1 + R_F) ** -(LAST - BASE_YEAR)

    d_g0 = pv + (tail["july"] - tail["august"])          # CHF m
    d_r = d_g0 * R_F                                     # perpetuity equivalent

    mean_aug = np.mean([aug[y] for y in years if 2031 <= y <= 2040])
    mean_jul = np.mean([float(jul[y]["umlageergebnis_mio_preise2025"])
                        for y in years if 2031 <= y <= 2040])

    print("revision, CHF m: extra deficit by year")
    for y in years:
        print("  %d  %+6.0f" % (y, extra[y]))
    print()
    print("PV of the extra deficits 2026-2040 : %+.1f bn" % (pv / 1000))
    print("tail, August 2025                  : %+8.1f bn" % (tail["august"] / 1000))
    print("tail, July 2026                    : %+8.1f bn" % (tail["july"] / 1000))
    print("delta G0                           : %+.1f bn" % (d_g0 / 1000))
    print("delta R* (perpetuity at 2 per cent): %+.2f bn" % (d_r / 1000))
    print()
    print("mean current-account result 2031-2040: August %.0f, July %.0f CHF m"
          % (mean_aug, mean_jul))
    print("fund, pct of annual expenditure: 2035 August 60, July 51; "
          "2040 August 33, July 23")

    data = dict(
        source="BSV Finanzperspektiven der AHV, 2 July 2026, current law, "
               "2025 prices; series in data/bsv_2026-07_referenz.csv",
        years=years, extra=extra, pv_pv=pv, tail=tail, delta_g0=d_g0,
        delta_rstar=d_r, mean_aug=float(mean_aug), mean_jul=float(mean_jul),
        r_f=R_F,
    )
    with open(os.path.join(OUT, "baseline_2026.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)
    print("\nwrote baseline_2026.json")


if __name__ == "__main__":
    main()
