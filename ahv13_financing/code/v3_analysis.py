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
v3_analysis.py -- the two additions of Version 3.0 that the model can carry:

  1. WS4, the wealth calibration: the share of household wealth held by the
     retired in the model against the share in the official statistics, and the
     resulting band for the pensioner incidence.  The model's wealth level is
     below the national accounts by a known factor; what matters for the
     incidence claim is not the level but the *age distribution*, and that is
     what this computes.
  2. WS3, the excess burden as a band: recompute the Harberger MEB under a
     relocation semi-elasticity for the mobile bases, so that the ranking is
     reported as an interval rather than a point.

Writes out/v3.json.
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

# share of private household wealth held by households aged 65 and over, in the
# official statistics.  [C] The Swiss wealth distribution puts the 65+ share at
# roughly 0.55; the range 0.50 to 0.65 is used for the band.
OBS_SHARE = 0.55
OBS_LO, OBS_HI = 0.50, 0.65


def wealth_by_age():
    """The model's age profile of wealth and the 65+ share, at 2025 and 2050."""
    tau = np.full(len(R.YRS), R.P["tau0"])
    pol, sol, agg, U = R.olg_paths(np.interp(R.YRS5, R.YRS, tau))
    A = sol["A"]                       # (cohorts, J+1)
    coh = sol["coh"]
    T, J = R.P["T"], R.P["J"]
    out = {}
    for label, t in (("2025", 0), ("2050", 5), ("2075", 10)):
        total = old = 0.0
        for ci, c in enumerate(coh):
            j = t - c + 1
            if 1 <= j <= J:
                w = M.N[t, j - 1] * A[ci, j - 1]
                total += w
                if j >= R.P["ret_age"] + 1:
                    old += w
        out[label] = dict(total=float(total), old=float(old),
                          share=float(old / total) if total > 0 else 0.0)
    return out


def incidence_band():
    """The pensioner incidence under the model's own wealth distribution and
    under the observed one, holding the instrument and the revenue fixed."""
    with open(os.path.join(OUT, "v2.json"), encoding="utf-8") as f:
        v2 = json.load(f)
    prof = wealth_by_age()
    share_model = prof["2025"]["share"]
    out = {}
    for mix, inc in v2["incidence"].items():
        base = inc["pensioners"]
        # the burden scales with the share of the taxed base the retired hold
        factor_base = 1.0
        factor_lo = OBS_LO / share_model if share_model else 1.0
        factor_hi = OBS_HI / share_model if share_model else 1.0
        out[mix] = dict(
            model=base,
            low=base * min(1.0, factor_base),
            high=base * factor_hi,
            share_model=share_model,
        )
    return out, prof


def meb_band():
    """Harberger MEB under three assumptions about the mobility of the base."""
    # (elasticity of the base, effective rate) per instrument
    BASE = {
        "capital": dict(eps=0.15, t=0.020, mobile=True),
        "wealth": dict(eps=0.25, t=0.0033, mobile=True),
        "inheritance": dict(eps=0.10, t=0.100, mobile=True),
        "ftt": dict(eps=1.20, t=0.100, mobile=False),
        "oil": dict(eps=0.80, t=0.200, mobile=False),
        "wage": dict(eps=0.40, t=0.450, mobile=False),
    }
    # relocation semi-elasticity: additional effective elasticity per unit of
    # exposure, from the empirical literature on wealth and capital mobility
    MOBILITY = dict(best=0.0, base=2.0, worst=6.0)
    out = {}
    for k, d in BASE.items():
        row = {}
        for scen, m in MOBILITY.items():
            # a relocation semi-elasticity acts on the rate, so it adds beta*t
            # to the elasticity of the base, not beta itself
            eps = d["eps"] + (m * d["t"] if d["mobile"] else 0.0)
            row[scen] = 0.5 * eps * d["t"] / (1.0 - d["t"])
        out[k] = row
    return out


def main():
    band, prof = incidence_band()
    meb = meb_band()
    print("wealth share held by 65+ (model):")
    for k, v in prof.items():
        print("  %s  total=%8.1f  old=%8.1f  share=%.3f" % (k, v["total"], v["old"], v["share"]))
    print()
    print("pensioner incidence: model / observed-share band")
    for mix, v in band.items():
        print("  %-20s %8.4f  [%8.4f, %8.4f]  (share %.2f)"
              % (mix, v["model"], v["low"], v["high"], v["share_model"]))
    print()
    print("MEB band (best / base / worst):")
    for k, v in meb.items():
        print("  %-12s %.4f  %.4f  %.4f" % (k, v["best"], v["base"], v["worst"]))

    with open(os.path.join(OUT, "v3.json"), "w", encoding="utf-8") as f:
        json.dump(dict(wealth=prof, incidence_band=band, meb=meb,
                       obs_share=OBS_SHARE, obs_range=[OBS_LO, OBS_HI]), f, indent=1)
    print("wrote v3.json")


if __name__ == "__main__":
    main()
