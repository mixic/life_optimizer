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

"""
A13-AHV : final post-processing.
Produces out/tables.md and out/results_summary.json from out/results.json.
Efficiency costs use the Harberger approximation MEB = 0.5*eps*t/(1-t),
calibrated to the elasticities used in the OLG (documented in the paper).
"""
import json
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "out")

# Harberger marginal excess burden per CHF of revenue
#  eps = elasticity of the tax base, t = effective tax wedge on that base
MEB = {
    "tau":  dict(eps=0.40, t=0.45, note="labour supply elasticity, total wedge"),
    "K":    dict(eps=0.15, t=0.02, note="saving elasticity, levy on capital income"),
    "W":    dict(eps=0.25, t=0.0033, note="taxable-wealth elasticity, 0.33 % rate"),
    "I":    dict(eps=0.10, t=0.10, note="bequest elasticity, 10 % rate"),
    "MO":   dict(eps=0.80, t=0.20, note="fuel demand elasticity, 20 % surcharge"),
    "FTT":  dict(eps=1.20, t=0.10, note="transaction volume elasticity"),
    "F":    dict(eps=0.00, t=0.00, note="lump-sum equivalent (spending offset)"),
}


def meb(k):
    d = MEB[k]
    return 0.5 * d["eps"] * d["t"] / (1.0 - d["t"])


def main():
    r = json.load(open(os.path.join(OUT, "results.json"), encoding="utf-8"))
    rn = json.load(open(os.path.join(OUT, "results_noauto.json"), encoding="utf-8"))
    rows = []
    for tag, res in (("automation", r), ("no_automation", rn)):
        for name, v in res["mixes"].items():
            if not v.get("feasible"):
                continue
            rate = v["rates"]
            shares = {}
            weights = {"MO": rate["mo_realloc"], "K": rate["capital_rate"],
                       "W": rate["wealth_rate"], "I": rate["inherit_rate"],
                       "FTT": rate["ftt_rate"], "F": rate["federal_add"],
                       "MOS": rate["mo_surcharge"]}
            rev_units = {"MO": rate["mo_realloc"], "K": rate["_revK"] / 2.23 if rate["_revK"] else 0,
                         "W": rate["_revW"] / 4.2 if rate["_revW"] else 0,
                         "I": rate["inherit_rate"] / 0.10, "FTT": rate["ftt_rate"],
                         "F": rate["federal_add"] / 3.0}
            tot = sum(rev_units.values()) or 1.0
            meb_mix = sum(meb(k) * u / tot for k, u in rev_units.items() if k in MEB)
            rows.append(dict(scenario=tag, mix=name, lam=v["lam"], G0=v["G0"],
                             rev2025=v["rev2025"], rev2035=v["rev2035"],
                             wealth_rate=rate["wealth_rate"],
                             inherit_rate=rate["inherit_rate"],
                             capital_rate=rate["capital_rate"],
                             mo=rate["mo_realloc"], mo_surch=rate["mo_surcharge"],
                             federal=rate["federal_add"], meb=meb_mix,
                             ev_mean=v.get("ev_mean"), ev_min=v.get("ev_min"),
                             ev_range=v.get("ev_range")))
    json.dump(dict(rows=rows, meb={k: meb(k) for k in MEB}),
              open(os.path.join(OUT, "tables.json"), "w", encoding="utf-8"), indent=1)
    print(f"{'scenario':13s} {'mix':22s} {'lam':>5s} {'rev25':>6s} {'rev35':>6s} {'MEB':>6s}")
    for x in rows:
        print(f"{x['scenario']:13s} {x['mix']:22s} {x['lam']:5.2f} {x['rev2025']:6.2f} "
              f"{x['rev2035']:6.2f} {x['meb']:6.3f}")


if __name__ == "__main__":
    main()
