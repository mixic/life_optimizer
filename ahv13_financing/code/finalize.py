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
Produces out/tables.json from out/results.json: the mix rows, the Harberger
marginal excess burdens at the reference and at the required wedges, the
scaling-invariance check, and the `headlines` block that
`code/check_consistency.py` compares README and the paper against.

Efficiency costs use the Harberger approximation MEB = 0.5*eps*t/(1-t),
calibrated to the elasticities used in the OLG (documented in the paper).
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "out")
sys.path.insert(0, HERE)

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

# The wedge each capital-based instrument actually faces in the admissible mix
# (results.json, automation scenario). Table 2 of the paper reports the
# reference wedge; section 5.4 reports both and the ranking check below.
SOLVED_MIX = {"K": "M4_MO_capital", "W": "M2_MO_wealth", "I": "M3_MO_inheritance"}
SOLVED_FIELD = {"K": "capital_rate", "W": "wealth_rate", "I": "inherit_rate"}


def meb(k, t=None):
    d = MEB[k]
    wedge = d["t"] if t is None else t
    return 0.5 * d["eps"] * wedge / (1.0 - wedge)


def harberger_block(results):
    """Reference and required wedges, and whether the ranking is invariant."""
    solved = {}
    for k, mix in SOLVED_MIX.items():
        solved[k] = float(results["mixes"][mix]["rates"][SOLVED_FIELD[k]])
    ref = {k: meb(k) for k in ("K", "W", "I")}
    at_required = {k: meb(k, solved[k]) for k in ("K", "W", "I")}
    order = lambda d: sorted(d, key=lambda k: d[k])

    # The model's bases are smaller than the national accounts'. Scaling the effective
    # rate up to raise the same revenue overstates the total deadweight loss by the
    # scaling factor (EB ~ t^2 B with t scaled by s and B by 1/s), so the per-franc
    # burdens are deflated by that factor before the ranking is compared. s_K is the
    # effective/statutory ratio in results.json; s_W is the national-accounts stock over
    # the model's (4.9/1.8, Section 10); bequests are not understated (s_I = 1).
    k_rate = float(results["mixes"]["M4_MO_capital"]["rates"]["capital_rate"])
    k_eff = float(results["mixes"]["M4_MO_capital"]["rates"]["_eff_K"])
    base_scaling = {"K": k_eff / k_rate, "W": 4.9 / 1.8, "I": 1.0}
    at_true_base = {k: at_required[k] / base_scaling[k] for k in ("K", "W", "I")}
    return dict(
        reference_wedge={"K": MEB["K"]["t"], "W": MEB["W"]["t"], "I": MEB["I"]["t"]},
        required_wedge=solved,
        meb_reference=ref,
        meb_required=at_required,
        base_scaling=base_scaling,
        meb_true_base=at_true_base,
        ranking_reference=order(ref),
        ranking_required=order(at_required),
        ranking_true_base=order(at_true_base),
        ranking_invariant=(order(ref) == order(at_required) == order(at_true_base)),
    )


def required_revenue(results):
    """R*, the permanent revenue that solves G0(R*) = 0 on the frozen-tau path.

    The model's rev_extra is expressed at the 2025 wage level and indexed to the
    wage sum, so the annuity factor is built from W_t/W_2025 rather than from a
    flat discount sum. Returns the 2025- and 2035-level values.
    """
    import run_all as RA

    years = RA.YRS
    tau0 = np.full(len(years), RA.TAU0)
    out = {}
    for tag, auto in (("automation", True), ("no_automation", False)):
        _, _, agg, _ = RA.olg_paths(np.interp(RA.YRS5, years, tau0), automation=auto)
        wage = RA.to_annual(agg["W"])
        g0 = RA.sustainability(np.zeros(len(years)), tau0, wage)["G0"]
        basis = wage / wage[0]
        disc = (1.0 + RA.P["r_f"]) ** -(years - 2025)
        factor = float(np.sum(basis[1:] * disc[1:])) + float(np.mean(basis[-6:])) / RA.P["r_f"] * disc[-1]
        r_star = g0 / factor
        i25 = int(np.where(years == 2025)[0][0])
        i35 = int(np.where(years == 2035)[0][0])
        out[tag] = dict(
            G0=float(g0),
            r_star_2025=float(r_star),
            r_star_2035=float(r_star * wage[i35] / wage[i25]),
        )
    return out


def headlines(results, results_noauto, rows):
    """The numbers README and the paper quote, in one machine-readable place."""
    sq = results["status_quo"]
    frozen = results["frozen_tau"]
    feasible = [r for r in rows if r["scenario"] == "automation"]
    feasible_no = [r for r in rows if r["scenario"] == "no_automation"]
    rev35 = [r["rev2035"] for r in feasible]
    rev35_mo = [r["rev2035"] for r in feasible if r["mo"] > 0]
    rev25 = [r["rev2025"] for r in feasible]
    rev35_no = [r["rev2035"] for r in feasible_no]
    rev25_no = [r["rev2025"] for r in feasible_no]
    need = required_revenue(results)
    mo25 = float(results["mixes"]["M1_mineral_oil_only"]["rev2025"])
    mo35 = float(results["mixes"]["M1_mineral_oil_only"]["rev2035"])
    loss = sorted(
        abs(v)
        for r in feasible
        for v in (r["ev_mean"], r["ev_min"])
        if v is not None and abs(v) > 1e-6
    )
    return dict(
        tau_pct={"2025": 100 * sq["tau"]["2025"], "2035": 100 * sq["tau"]["2035"],
                 "2075": 100 * sq["tau"]["2075"]},
        G0_frozen_bn=float(frozen["G0"]),
        exhaustion_year=int(frozen["deplete"]),
        min_ratio=float(frozen["min_ratio"]),
        rev_2035_bn=[min(rev35), max(rev35)],
        rev_2025_bn=[min(rev25), max(rev25)],
        rev_2035_noauto_bn=[min(rev35_no), max(rev35_no)],
        rev_2025_noauto_bn=[min(rev25_no), max(rev25_no)],
        required_revenue=need,
        mineral_oil=dict(
            bn_2025=mo25,
            bn_2035=mo35,
            erosion_rate=float(__import__("run_all").P["mo_erosion"]),
            share_of_need_pct=[100 * mo25 / max(rev35_mo), 100 * mo25 / min(rev35_mo)],
        ),
        meb_reference={k: meb(k) for k in ("tau", "K", "W", "I", "MO", "FTT")},
        loss_abs_pct=[loss[0], loss[-1]],
        note=("Derived from out/results.json and out/results_noauto.json by "
              "code/finalize.py. `required_revenue` is R* from section 6.2; "
              "the 2035 value is R* at the 2035 wage level."),
    )


def main():
    r = json.load(open(os.path.join(OUT, "results.json"), encoding="utf-8"))
    rn = json.load(open(os.path.join(OUT, "results_noauto.json"), encoding="utf-8"))
    rows = []
    for tag, res in (("automation", r), ("no_automation", rn)):
        for name, v in res["mixes"].items():
            if not v.get("feasible"):
                continue
            rate = v["rates"]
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
    tables = dict(rows=rows, meb={k: meb(k) for k in MEB},
                  harberger=harberger_block(r),
                  headlines=headlines(r, rn, rows))
    json.dump(tables, open(os.path.join(OUT, "tables.json"), "w", encoding="utf-8"), indent=1)
    h = tables["harberger"]
    print(f"{'scenario':13s} {'mix':22s} {'lam':>5s} {'rev25':>6s} {'rev35':>6s} {'MEB':>6s}")
    for x in rows:
        print(f"{x['scenario']:13s} {x['mix']:22s} {x['lam']:5.2f} {x['rev2025']:6.2f} "
              f"{x['rev2035']:6.2f} {x['meb']:6.3f}")
    print()
    print("Harberger wedges: reference", h["reference_wedge"], "required", h["required_wedge"])
    print("ranking reference", h["ranking_reference"], "required", h["ranking_required"],
          "invariant", h["ranking_invariant"])
    print("headline requirement:", tables["headlines"]["required_revenue"])


if __name__ == "__main__":
    main()
