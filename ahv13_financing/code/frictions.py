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
frictions.py -- the capital levy and the wealth tax net of avoidance.

The paper's excess burdens are deliberately frictionless: they price the saving
distortion of a levy on a base that the state is assumed to reach in full, and
Section 10 says so.  Swiss reality has two frictions that this module prices.

The first is structural.  Private capital gains on movable assets are not taxed,
companies can retain profit inside holding structures instead of distributing
it, and part of the base is foreign.  A residence-based levy on capital income
therefore reaches a share of the measured base at any rate, and a wealth tax
reaches a share of measured wealth.  That share is the parameter a0, declared
from the published descriptions of the two bases rather than estimated.

The second is behavioural.  At the rates involved, two to three per cent, the
elasticity of taxable income for capital is what governs the base response, and
the literature puts it between 0.2 and 0.5.  The paper's marginal excess burdens
exclude it; this module adds it.

The result is a net-revenue curve for each instrument with a Laffer point, a
required rate for the revenue the mix needs, and a revised marginal excess
burden.  The ranking across families of base is what the exercise is for: the
question is whether the capital instruments keep their advantage once the base
is priced as the state would actually find it.

Writes out/frictions.json.
"""

import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")

# the two bases, CHF bn, from Table 1 of the paper [C]
BASE_CAPITAL = 223.0
BASE_WEALTH = 0.26 * 4900.0
# the revenue each instrument carries in the mix, CHF bn [C]
REQ_CAPITAL = 4.87
REQ_WEALTH = 5.85
# political ceilings, as fractions of the base [D], from assumption A8
CEIL = dict(capital=0.03, wealth=0.005)

# the structural unreachable share and the elasticity of taxable income [D]
A0 = dict(capital=0.15, wealth=0.20)
A0_RANGE = dict(capital=(0.10, 0.25), wealth=(0.10, 0.30))
ETI = 0.35
ETI_RANGE = (0.20, 0.50)
# the paper's frictionless marginal excess burdens, from Table 2 [C]
MEB0 = dict(capital=0.0019, wealth=0.0004)


def base(theta, a0, eti, b0):
    """Reachable base at rate theta: structural share times the ETI response."""
    return b0 * (1.0 - a0) * (1.0 - theta) ** eti


def revenue(theta, a0, eti, b0):
    return theta * base(theta, a0, eti, b0)


def meb(theta, a0, eti, mb0):
    """Marginal excess burden per franc: the paper's own plus the avoidance part."""
    return mb0 + 0.5 * eti * theta / (1.0 - theta)


def required_rate(req, a0, eti, b0, hi=0.5):
    """The rate that raises `req`, by bisection on a monotone revenue curve."""
    lo = 0.0
    if revenue(hi, a0, eti, b0) < req:
        return float("nan")
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if revenue(mid, a0, eti, b0) < req:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def laffer(a0, eti, b0):
    """The revenue-maximising rate: d/dtheta of theta (1-theta)^eti = 0."""
    return 1.0 / (1.0 + eti)


def main():
    rows = {}
    for inst, b0, req in (("capital", BASE_CAPITAL, REQ_CAPITAL),
                          ("wealth", BASE_WEALTH, REQ_WEALTH)):
        a0, eti = A0[inst], ETI
        r = required_rate(req, a0, eti, b0)
        rows[inst] = dict(
            base=b0, required=req, a0=a0, eti=eti, ceiling=CEIL[inst],
            rate=r, share_of_ceiling=r / CEIL[inst] if r == r else float("nan"),
            laffer=laffer(a0, eti, b0),
            meb_plain=MEB0[inst], meb_net=meb(r, a0, eti, MEB0[inst]) if r == r else float("nan"),
            feasible=bool(r == r and r <= CEIL[inst]),
        )
        print("%-8s base %6.1f  required %5.2f  rate %.3f %%  ceiling %.2f %%  "
              "at ceiling %5.0f %%  MEB %.2f %% -> %.2f %%  Laffer %.0f %%"
              % (inst, b0, req, 100 * r, 100 * CEIL[inst],
                 100 * r / CEIL[inst], 100 * MEB0[inst],
                 100 * meb(r, a0, eti, MEB0[inst]), 100 * laffer(a0, eti, b0)))

    # the band over the declared ranges
    bands = {}
    for inst, b0, req in (("capital", BASE_CAPITAL, REQ_CAPITAL),
                          ("wealth", BASE_WEALTH, REQ_WEALTH)):
        lo, hi = A0_RANGE[inst]
        vals = []
        for a0 in (lo, A0[inst], hi):
            for eti in ETI_RANGE:
                vals.append(required_rate(req, a0, eti, b0))
        vals = [v for v in vals if v == v]
        bands[inst] = dict(lo=min(vals), hi=max(vals))
        print("%-8s rate band %.2f %% to %.2f %%  (ceiling %.2f %%)"
              % (inst, 100 * min(vals), 100 * max(vals), 100 * CEIL[inst]))

    # the two combinations of Corollary 1, with and without the frictions
    combos = {}
    for label, mo, kcap, wcap, icap in (
            ("generous", 2.0, 0.03, 0.005, 0.20),
            ("restrictive", 0.0, 0.01, 0.0033, 0.05)):
        plain = mo + kcap * BASE_CAPITAL + wcap * BASE_WEALTH + icap * 30.0
        net = (mo + revenue(kcap, A0["capital"], ETI, BASE_CAPITAL)
               + revenue(wcap, A0["wealth"], ETI, BASE_WEALTH) + icap * 30.0)
        combos[label] = dict(plain=plain, net=net)
        print("%-11s max yield plain %5.2f bn  net %5.2f bn  (requirement 7.0)"
              % (label, plain, net))

    data = dict(rows=rows, bands=bands, combos=combos, a0=A0, a0_range=A0_RANGE, eti=ETI,
                eti_range=ETI_RANGE, meb0=MEB0, ceilings=CEIL,
                bases=dict(capital=BASE_CAPITAL, wealth=BASE_WEALTH),
                req=dict(capital=REQ_CAPITAL, wealth=REQ_WEALTH))
    with open(os.path.join(OUT, "frictions.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)
    print("\nwrote frictions.json")


if __name__ == "__main__":
    main()
