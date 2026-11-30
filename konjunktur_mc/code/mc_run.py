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
Run the Monte Carlo experiment across the six financing strategies, plus two
sensitivity runs on the shock process.

Writes out/results.json and out/paths.npz, which mc_figures.py reads.
"""

from __future__ import annotations

import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mc_model as M

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "out")
os.makedirs(OUT, exist_ok=True)

SEED = 20261130
N = 4000


def quantiles(x, qs=(0.05, 0.25, 0.5, 0.75, 0.95)):
    return {f"p{int(q * 100):02d}": float(np.quantile(x, q)) for q in qs}


def procyclicality(res):
    """Share of paths whose first emergency adjustment lands in a recession."""
    stress = res["fis"]["stress"]
    g = res["mac"]["g"]
    has = stress.any(axis=1)
    first = np.argmax(stress, axis=1)
    yrs = np.arange(stress.shape[1])[None, :]
    at = stress & (yrs == first[:, None])
    recession = g < 0.005                      # a contraction, not a slow year
    hit = (at & recession).any(axis=1)
    base_rate = float(recession.mean())
    jump = np.where(has, res["fis"]["tau"][np.arange(len(first)), first]
                    - np.where(first > 0,
                               res["fis"]["tau"][np.arange(len(first)),
                                                 np.maximum(first - 1, 0)], 0.0865),
                    0.0)
    # the size of the first jump, split by the state of the cycle
    rec_first = (at & recession).any(axis=1)
    exp_first = has & ~rec_first
    jump_rec = float(np.median(jump[rec_first])) if rec_first.any() else 0.0
    jump_exp = float(np.median(jump[exp_first])) if exp_first.any() else 0.0
    return dict(p_adjust=float(has.mean()),
                p_adjust_in_recession=float(hit.sum() / max(has.sum(), 1)),
                p_recession_years=base_rate,
                jump_in_recession=jump_rec,
                jump_in_expansion=jump_exp,
                median_first_year=float(np.median(first + 2026)),
                median_jump=float(np.median(jump[has])) if has.any() else 0.0)


def collect(name, res):
    s = M.summary(res)
    s.update(procyclicality(res))
    s["label"] = M.LABELS[name]
    s["tau_path"] = {str(2026 + i): float(np.median(res["fis"]["tau"][:, i]))
                     for i in range(res["fis"]["tau"].shape[1])}
    s["tau_p90"] = {str(2026 + i): float(np.quantile(res["fis"]["tau"][:, i], 0.90))
                    for i in range(res["fis"]["tau"].shape[1])}
    s["fund_path"] = {str(2026 + i): float(np.median(res["fis"]["fund"][:, i]))
                      for i in range(res["fis"]["fund"].shape[1])}
    s["fund_p10"] = {str(2026 + i): float(np.quantile(res["fis"]["fund"][:, i], 0.10))
                     for i in range(res["fis"]["fund"].shape[1])}
    s["poverty_path"] = {str(2026 + i): float(np.median(res["mic"]["poverty"][:, i]))
                         for i in range(res["mic"]["poverty"].shape[1])}
    s["debt_path"] = {str(2026 + i): float(np.median(res["fis"]["debt_ratio"][:, i]))
                      for i in range(res["fis"]["debt_ratio"].shape[1])}
    return s


def main():
    out = {"meta": dict(seed=SEED, N=N, T=M.P["T"], years=[2026, 2075],
                        strategies={k: M.LABELS[k] for k in M.STRATEGIES})}

    # ---- the six strategies --------------------------------------------------
    strategies = {}
    store = {}
    for name in M.STRATEGIES:
        res = M.run(name, N=N, T=M.P["T"], seed=SEED)
        strategies[name] = collect(name, res)
        store[name] = res
        s = strategies[name]
        print("%-22s tau75=%5.2f fund75=%7.1f p_adj=%4.2f in_rec=%4.2f pov75=%5.3f debt75=%5.2f"
              % (name, s["tau_2075"], s["fund_2075"], s["p_adjust"],
                 s["p_adjust_in_recession"], s["poverty_2075"], s["debt_ratio_2075"]))
    out["strategies"] = strategies

    # ---- Konjunktur: the shock process itself --------------------------------
    ref = store["S0_status_quo"]
    T = M.P["T"]
    out["konjunktur"] = dict(
        g_mean=quantiles(ref["mac"]["g"].mean(axis=1)),
        g_2030=quantiles(ref["mac"]["g"][:, 4]),
        g_2050=quantiles(ref["mac"]["g"][:, 24]),
        u_2050=quantiles(ref["mac"]["u"][:, 24]),
        pi_mean=quantiles(ref["mac"]["pi"].mean(axis=1)),
        oil_2035=quantiles(np.exp(ref["mac"]["oil"][:, 9]) * M.P["oil0"]),
        oil_2050=quantiles(np.exp(ref["mac"]["oil"][:, 24]) * M.P["oil0"]),
        oil_2075=quantiles(np.exp(ref["mac"]["oil"][:, 49]) * M.P["oil0"]),
        p_war_any=float(ref["sh"]["war"].any(axis=1).mean()),
        war_year_share=float(ref["sh"]["war"].mean()),
        tension_year_share=float((ref["sh"]["state"] == 1).mean()),
    )
    g = ref["mac"]["g"]
    out["konjunktur"]["series"] = {
        "year": [2026 + i for i in range(T)],
        "g_p05": [float(np.quantile(g[:, i], 0.05)) for i in range(T)],
        "g_p50": [float(np.median(g[:, i])) for i in range(T)],
        "g_p95": [float(np.quantile(g[:, i], 0.95)) for i in range(T)],
        "oil_p50": [float(np.median(np.exp(ref["mac"]["oil"][:, i])) * M.P["oil0"])
                    for i in range(T)],
        "oil_p95": [float(np.quantile(np.exp(ref["mac"]["oil"][:, i]), 0.95) * M.P["oil0"])
                    for i in range(T)],
        "u_p50": [float(np.median(ref["mac"]["u"][:, i])) for i in range(T)],
    }

    # ---- sensitivity to the war regime --------------------------------------
    sens = {}
    for tag, p_adj in (("low", 0.4), ("base", 1.0), ("high", 2.5)):
        p = dict(M.P)
        tr = np.array(M.P["trans"], dtype=float)
        tr[0, 2] *= p_adj
        tr[0, 1] *= p_adj
        tr[1, 2] *= p_adj
        tr = tr / tr.sum(axis=1, keepdims=True)
        p["trans"] = tr.tolist()
        res = M.run("S0_status_quo", N=2500, T=T, seed=SEED + 1, p=p)
        g = res["mac"]["g"]
        sens[tag] = dict(
            p_war=float(res["sh"]["war"].any(axis=1).mean()),
            war_share=float(res["sh"]["war"].mean()),
            g_mean=float(g.mean()),
            g_p05=float(np.quantile(g.mean(axis=1), 0.05)),
            oil_2050=float(np.median(np.exp(res["mac"]["oil"][:, 24]) * p["oil0"])),
            fund_2050=float(np.median(res["fis"]["fund"][:, 24])),
            poverty_2050=float(np.median(res["mic"]["poverty"][:, 24])),
            adjust=float(res["fis"]["stress"].any(axis=1).mean()),
        )
        print("war sensitivity %-5s p_war=%.2f g=%.4f fund50=%6.1f" %
              (tag, sens[tag]["p_war"], sens[tag]["g_mean"], sens[tag]["fund_2050"]))
    out["war_sensitivity"] = sens

    with open(os.path.join(OUT, "results.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)

    np.savez_compressed(
        os.path.join(OUT, "paths.npz"),
        **{f"tau_{k}": store[k]["fis"]["tau"][::20] for k in store},
        **{f"fund_{k}": store[k]["fis"]["fund"][::20] for k in store},
        **{f"pov_{k}": store[k]["mic"]["poverty"][::20] for k in store},
        **{f"debt_{k}": store[k]["fis"]["debt_ratio"][::20] for k in store},
        g=ref["mac"]["g"][::20], oil=ref["mac"]["oil"][::20],
    )
    print("wrote", os.path.join(OUT, "results.json"))


if __name__ == "__main__":
    main()
