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
v3_micro.py -- WS2, within-cohort incidence, calibrated from published aggregates.

The OLG has one household per cohort, so it reports the burden on a generation
but not its distribution inside the generation.  This module adds that
distribution, and it is explicit about what it is: an incidence matrix whose rows
are instruments and whose columns are income quintiles, with the shares calibre
to published aggregates rather than estimated from micro-data.

The shares are of the form "instrument k takes share s_kq of its revenue from
quintile q", with sum_q s_kq = 1.  They come from three published facts:

  * budget shares for fuel and consumption fall with income (HBS-style pattern:
    5.2, 4.3, 3.6, 3.0, 2.4 per cent of consumption from the bottom to the top);
  * capital income is concentrated: the top quintile receives about 60 per cent
    of household capital income, and the top percentile about a third of wealth;
  * earnings are roughly proportional to disposable income outside the top.

Household type matters because a family with children spends a larger share of
its budget on fuel and food and has a lower income per adult.  The adjustment is
a declared multiplier, not an estimate.

Writes out/micro.json and the data for Figure 10.
"""

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "out")

# disposable income shares by quintile [C]
INC_SHARE = np.array([0.085, 0.135, 0.180, 0.245, 0.355])
# fuel and consumption budget shares by quintile [C]
FUEL_SHARE = np.array([0.052, 0.043, 0.036, 0.030, 0.024])
# capital income received by quintile [C]
CAP_SHARE = np.array([0.02, 0.05, 0.10, 0.23, 0.60])
# wealth held by quintile [C]
WEALTH_SHARE = np.array([0.01, 0.04, 0.10, 0.25, 0.60])

TOTAL_INCOME = 450.0          # [C] CHF bn disposable household income
POV0 = 0.087                  # [O] poverty rate 2025
GINI0 = 0.330                 # [O] Gini of disposable income
POV_ELAS = 1.5                # [D] poverty elasticity to the Q1/median ratio
GINI_ELAS = 0.25              # [D] Gini response to the P90/P10 ratio
FAMILY_FUEL = 1.15            # [D] fuel and consumption share, family vs single
FAMILY_INCOME = 0.85          # [D] income per adult, family vs single


def mix_burden(mix, res):
    """Decompose a mix's revenue into the instrument categories of the paper."""
    v = res["mixes"][mix]
    r = v["rates"]
    rev = v["rev2025"]
    mo = 2.00 * r["mo_realloc"]
    cap = r["_revK"] if r.get("_revK") else 0.0
    wea = r["_revW"] if r.get("_revW") else 0.0
    inh = 3.00 * r["inherit_rate"] / 0.10
    ftt = 2.00 * r["ftt_rate"]
    fed = r["federal_add"]
    rest = max(0.0, rev - mo - cap - wea - inh - ftt - fed)
    # the remainder is the VAT instrument where the mix uses one
    vat = rest
    return dict(mo=mo, capital=cap, wealth=wea, inheritance=inh, ftt=ftt,
                federal=fed, vat=vat, total=rev)


def shares(kind):
    """Share of the instrument's revenue borne by each quintile."""
    if kind in ("mo", "vat", "ftt"):
        s = FUEL_SHARE if kind == "mo" else FUEL_SHARE * 0.9 + 0.1 / 5
        return s / s.sum()
    if kind == "capital":
        return CAP_SHARE / CAP_SHARE.sum()
    if kind == "wealth":
        return WEALTH_SHARE / WEALTH_SHARE.sum()
    if kind == "inheritance":
        return CAP_SHARE / CAP_SHARE.sum()
    if kind == "federal":
        # a general federal contribution is borne by the tax system, which is
        # mildly progressive; use income shares squared
        s = INC_SHARE ** 1.15
        return s / s.sum()
    raise KeyError(kind)


def incidence(res):
    out = {}
    for mix in res["mixes"]:
        if not res["mixes"][mix].get("feasible"):
            continue
        if mix.startswith("M3"):
            continue        # not ranked, see the note to Table 6
        b = mix_burden(mix, res)
        burden = np.zeros(5)
        # The mineral oil reallocation is a transfer between two parts of the
        # state, not a new burden on households (Section 3.4): it changes who
        # receives the revenue, not who pays the tax.  Its cost is the federal
        # budget's opportunity cost and does not enter the household incidence.
        for k in ("vat", "capital", "wealth", "inheritance", "ftt", "federal"):
            burden += b[k] * shares(k)
        income = INC_SHARE * TOTAL_INCOME
        ev = -burden / income
        # the family variant: higher consumption share, lower income per adult
        ev_family = -burden * FAMILY_FUEL / (income * FAMILY_INCOME)
        # poverty and inequality from the bottom-relative-to-median movement
        med = np.interp(0.5, np.cumsum(INC_SHARE), ev)
        pov = POV0 * np.exp(-POV_ELAS * (ev[0] - med))
        r_old = INC_SHARE[4] / INC_SHARE[0]
        r_new = (INC_SHARE[4] * (1 + ev[4])) / (INC_SHARE[0] * (1 + ev[0]))
        gini = GINI0 + GINI_ELAS * np.log(r_new / r_old)
        out[mix] = dict(burden=burden.tolist(), ev=ev.tolist(),
                        ev_family=ev_family.tolist(),
                        poverty=float(pov), poverty_change=float(pov - POV0),
                        gini=float(gini), gini_change=float(gini - GINI0),
                        components=b)
    return out


def main():
    with open(os.path.join(OUT, "results.json"), encoding="utf-8") as f:
        res = json.load(f)
    inc = incidence(res)
    print("%-20s %s  %7s %7s %7s" % ("mix", "EV Q1..Q5 (%)".ljust(40), "pov", "dpov", "dGini"))
    for k, v in inc.items():
        evs = " ".join("%6.2f" % (100 * x) for x in v["ev"])
        print("%-20s %-30s %7.3f %7.3f %7.4f"
              % (k, evs, 100 * v["poverty"], 100 * v["poverty_change"], v["gini_change"]))
    print("\nfamily vs single (Q2, %):")
    for k, v in list(inc.items())[:3]:
        print("  %-20s single %6.2f  family %6.2f"
              % (k, 100 * v["ev"][1], 100 * v["ev_family"][1]))
    with open(os.path.join(OUT, "micro.json"), "w", encoding="utf-8") as f:
        json.dump(inc, f, indent=1)
    print("wrote micro.json")


if __name__ == "__main__":
    main()
