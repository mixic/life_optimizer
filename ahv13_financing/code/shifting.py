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
shifting.py -- the incidence of a shifted levy, and where the binding household
type changes.

The overlapping-generations block is a small open economy with an exogenous
wage, so it cannot shift any part of a capital levy to labour.  The empirical
literature on corporate-tax incidence says that part of such a burden does reach
wages, 40 to 50 per cent in the estimates the paper cites.  This module imposes
that channel on the partial-incidence accounting of Section 6.6 rather than
pretending the model produces it.

Let R be the revenue, R_W the lifetime resources of the working household, R_P
those of the retired, lambda the share of the burden shifted to labour and phi
the pensioner share of the taxed base.  The two burdens are

    b_W(lambda) = lambda * R / R_W
    b_P(lambda) = phi * (1 - lambda) * R / R_P

and the constraint's maximum is eps*(lambda) = max(b_W, b_P).  The two are equal
at

    lambda* = phi R_W / (R_P + phi R_W),

which at the calibrated values is 0.6: below it the pensioner binds, above it the
worker does, and at it both carry the same burden.  eps* is minimised there,
because spreading a fixed burden over groups with different resources lowers the
largest share.

Writes out/shifting.json.
"""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")

# the revenue the capital-income instrument has to raise in the mix, CHF bn [C]
R_STAR = 5.0
# lifetime resources of the two household types, CHF bn, as in v5_ai_rent.py [C]
WORKER_RESOURCES = 450.0
PENSIONER_RESOURCES = 120.0
# share of the taxed base held by the retired [C]
PHI = 0.40

GRID = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
# the range the empirical literature supports for the wage share of a corporate
# tax, used in Section 10 [C]
EMPIRICAL = (0.40, 0.50)


def burdens(lam, revenue=R_STAR, phi=PHI,
            rw=WORKER_RESOURCES, rp=PENSIONER_RESOURCES):
    """Burden of each household type as a share of its lifetime resources."""
    return lam * revenue / rw, phi * (1.0 - lam) * revenue / rp


def turning_point(phi=PHI, rw=WORKER_RESOURCES, rp=PENSIONER_RESOURCES):
    return phi * rw / (rp + phi * rw)


def main():
    lam_star = turning_point()
    rows = []
    for lam in GRID:
        w, p = burdens(lam)
        rows.append(dict(lam=lam, worker=w, pensioner=p, eps=max(w, p),
                         binding="worker" if w >= p else "pensioner"))
    w_lo, p_lo = burdens(EMPIRICAL[0])
    w_hi, p_hi = burdens(EMPIRICAL[1])
    print("turning point lambda* = %.3f" % lam_star)
    print("%5s %9s %11s %8s %s" % ("lam", "worker", "pensioner", "eps*", "binds"))
    for r in rows:
        print("%5.1f %8.2f%% %10.2f%% %7.2f%% %s"
              % (r["lam"], 100 * r["worker"], 100 * r["pensioner"],
                 100 * r["eps"], r["binding"]))
    print()
    print("empirical range %.2f to %.2f: worker %.2f%% to %.2f%%, "
          "pensioner %.2f%% to %.2f%%"
          % (EMPIRICAL[0], EMPIRICAL[1], 100 * w_lo, 100 * w_hi,
             100 * p_lo, 100 * p_hi))
    # the tolerance at which the shifted levy becomes admissible
    for tol in (0.5, 1.0, 1.5, 2.0):
        ok = [r["lam"] for r in rows if r["eps"] <= tol / 100.0]
        print("admissible at %.1f per cent for lambda in %s"
              % (tol, ", ".join("%.1f" % x for x in ok) if ok else "no value on the grid"))

    data = dict(rows=rows, turning_point=lam_star, empirical=list(EMPIRICAL),
                revenue=R_STAR, worker_resources=WORKER_RESOURCES,
                pensioner_resources=PENSIONER_RESOURCES, phi=PHI)
    with open(os.path.join(OUT, "shifting.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)
    print("\nwrote shifting.json")


if __name__ == "__main__":
    main()
