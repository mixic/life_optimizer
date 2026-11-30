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
A13-AHV : experiment driver.
Writes out/results.json and out/*.csv for the paper and the figures.
"""
import json
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import model as M

P = M.P
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "out")
os.makedirs(OUT, exist_ok=True)

P["beta_ann"] = 0.990
P["beta5"] = P["beta_ann"] ** 5
P["phi_b"] = 0.50

TAU0 = P["tau0"]
YRS = M.YRS
T5 = P["T"]
YRS5 = 2025 + 5 * np.arange(T5)


def alpha_at(year):
    t = np.clip((np.asarray(year, float) - 2025) / 75.0, 0.0, 1.0)
    return P["alpha0"] + (P["alpha1"] - P["alpha0"]) * (3 * t ** 2 - 2 * t ** 3)


# ------------------------------------------------------------------------------
# Block B wrapper
# ------------------------------------------------------------------------------
def olg_paths(tau_path, thK=0.0, thW=0.0, automation=True):
    pol = M.make_policy(np.asarray(tau_path, float))
    if automation:
        share = (1.0 - alpha_at(YRS5)) / (1.0 - P["alpha0"])
        pol["w5"] = pol["w5"] * share
        pol["W"] = M.N[:, :P["ret_age"]].sum(1) * pol["l"] * pol["w5"] / 5000.0
    pol["thetaK"] = np.full(T5, float(thK))
    pol["thetaW"] = np.full(T5, float(thW))
    sol = M.solve_households(pol)
    agg = M.aggregate(sol, pol)
    U = M.lifetime_utility(sol["X"])
    return pol, sol, agg, U


def to_annual(x5):
    return np.interp(YRS, YRS5, x5, left=x5[0], right=x5[-1])


# ------------------------------------------------------------------------------
# Block A : official aggregates
# ------------------------------------------------------------------------------
E = M.FISC["E"].copy() / 1000.0          # annual expenditure, CHF bn
VAT = M.FISC["M"].copy() / 1000.0
FED = M.FISC["F"].copy() / 1000.0
OTH = M.FISC["O"].copy() / 1000.0
GV, GF, GO = VAT[0] / E[0], FED[0] / E[0], OTH[0] / E[0]

W_REF = M.FISC["LS"]                     # official AHV wage sum, CHF m (annual)
GDP = W_REF / (1 - P["alpha0"])           # reference GDP, CHF m


def sustainability(rev_extra, tau_annual, W_annual):
    rev = tau_annual * W_annual + (GV + GF + GO) * E + rev_extra
    defi = E - rev
    fund = np.empty(len(YRS))
    fund[0] = P["fund_2025"]
    for i in range(1, len(YRS)):
        fund[i] = fund[i - 1] * (1 + P["r_f"]) - defi[i]
    mask = (YRS >= 2026) & (YRS <= P["constraint_horizon"])
    ok_res = bool(np.all(fund[mask] >= P["reserve_rule"] * E[mask]))
    ratio = fund[mask] / E[mask]
    bad = np.where((YRS >= 2026) & (fund < P["reserve_rule"] * E))[0]
    disc = (1 + P["r_f"]) ** -(YRS - 2025)
    pv = float(np.sum(defi[1:] * disc[1:]))
    tail = float(np.mean(defi[-6:])) / P["r_f"] * disc[-1]
    G0 = pv + tail - P["fund_2025"]
    return dict(ok=ok_res and (G0 <= 0), ok_res=ok_res,
                min_ratio=float(ratio.min()),
                deplete=int(YRS[bad[0]]) if len(bad) else None,
                G0=float(G0), fund=fund, defi=defi, rev=rev)


# ------------------------------------------------------------------------------
# status quo : tau balances the current account
# ------------------------------------------------------------------------------
def build_status_quo(automation=True):
    """Closed-loop status quo: the contribution rate balances the current
    account in every year (no VAT increase, no new instrument)."""
    tau5 = np.full(T5, TAU0)
    for _ in range(60):
        pol, sol, agg, U = olg_paths(tau5, automation=automation)
        W = to_annual(agg["W"])
        tn = np.clip((E * (1 - GV - GF - GO)) / W, 0.0, 0.30)
        tn5 = np.interp(YRS5, YRS, tn)
        d = np.max(np.abs(tn5 - tau5))
        tau5 = 0.5 * tau5 + 0.5 * tn5
        if d < 1e-7:
            break
    pol, sol, agg, U = olg_paths(tau5, automation=automation)
    W = to_annual(agg["W"])
    tau_ann = np.clip((E * (1 - GV - GF - GO)) / W, 0.0, 0.30)
    return tau_ann, pol, sol, agg, U, W


# ------------------------------------------------------------------------------
# instruments
# ------------------------------------------------------------------------------
UNIT = dict(MO=2.00, MOS=5.00, K=2.23, W=4.20, I=3.00, FTT=2.00, F=3.00)


def yield_path(name, u):
    """CHF bn per year, 2025 reference level, scaled with reference GDP."""
    u = np.asarray(u, float)
    g = GDP / GDP[0]
    if name == "MO":
        return UNIT["MO"] * u * (1 - P["mo_erosion"]) ** (YRS - 2025) * g
    if name == "MOS":
        return UNIT["MOS"] * u * np.maximum(0.0, 1 - P["mo_eps"] * u) * g
    if name == "K":
        return 0.01 * u * 0.75 * alpha_at(YRS) * GDP / 1000.0
    if name == "W":
        return UNIT["W"] * u * g
    if name == "I":
        return UNIT["I"] * u * g
    if name == "FTT":
        return UNIT["FTT"] * u * np.exp(-1.2 * np.maximum(0.0, u - 1.0)) * g
    if name == "F":
        return UNIT["F"] * u * g
    raise KeyError(name)


def rates_of(weights, lam):
    """Implied statutory rates of a mix (for reporting)."""
    revW = float(yield_path("W", weights.get("W", 0.0) * lam)[0]) if weights.get("W") else 0.0
    revK = float(yield_path("K", weights.get("K", 0.0) * lam)[0]) if weights.get("K") else 0.0
    return dict(
        _revW=revW, _revK=revK,
        wealth_rate=0.0033 * weights.get("W", 0.0) * lam,
        inherit_rate=0.10 * weights.get("I", 0.0) * lam,
        capital_rate=0.01 * weights.get("K", 0.0) * lam,
        mo_realloc=min(1.0, weights.get("MO", 0.0) * lam),
        mo_surcharge=0.20 * weights.get("MOS", 0.0) * lam,
        ftt_rate=weights.get("FTT", 0.0) * lam,
        federal_add=UNIT["F"] * weights.get("F", 0.0) * lam,
    )


def mix_revenue(weights, lam, resp=None):
    tot = np.zeros(len(YRS))
    for k, w in weights.items():
        u = min(1.0, w * lam) if k == "MO" else w * lam
        if u <= 0:
            continue
        r = yield_path(k, u)
        if resp and k in resp:
            r = r * resp[k]
        tot = tot + r
    return tot


WEALTH_BASE_SHARE = 0.26


def mix_policy(tau_annual, r, automation=True, agg_base=None):
    pol, sol, agg, U = olg_paths(np.interp(YRS5, YRS, tau_annual), automation=automation)
    agg_base = agg if agg_base is None else agg_base
    R5 = (1 + P["r"]) ** 5
    w0 = max(float(agg_base["K"][0]), 1e-6)          # model wealth 2025, CHF bn
    cap_inc = (R5 - 1.0) / 5.0 * w0                   # model capital income 2025
    # effective rates chosen so that households bear exactly the revenue raised
    r["_eff_W"] = r.get("_revW", 0.0) / w0
    r["_eff_K"] = r.get("_revK", 0.0) / max(cap_inc, 1e-6)
    pol["thetaK"] = np.full(T5, r["_eff_K"])
    pol["thetaW"] = np.full(T5, r["_eff_W"])
    pol["thetaI"] = r["inherit_rate"]
    if r["federal_add"] > 0:
        nad = M.N.sum(1)
        pol["ls"] = 5.0 * r["federal_add"] * np.interp(YRS5, YRS, GDP / GDP[0]) * 1000.0 / nad
    return pol


def solve_mix(weights, tau_annual, W_annual, automation=True):
    """Solve the scale lambda so that both sustainability tests hold."""
    base_sus = sustainability(np.zeros(len(YRS)), tau_annual, W_annual)
    gap0 = -base_sus["G0"]

    def feas(lam):
        rev = mix_revenue(weights, lam)
        s = sustainability(rev, tau_annual, W_annual)
        return s["ok"], s, rev

    lo, hi = 0.0, 0.05
    while not feas(hi)[0] and hi < 512:
        hi *= 2.0
    if not feas(hi)[0]:
        # instrument set is capped: report the best achievable outcome
        best = None
        for lam in np.linspace(0.0, 4.0, 400):
            s = sustainability(mix_revenue(weights, lam), tau_annual, W_annual)
            if best is None or s["G0"] < best[1]["G0"]:
                best = (lam, s)
        lam, s = best
        return dict(lam=float(lam), ok=False, sus=s, rev=mix_revenue(weights, lam),
                    resp={}, rates=rates_of(weights, lam))
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if feas(mid)[0]:
            hi = mid
        else:
            lo = mid
        if hi - lo < 1e-4 * max(1.0, hi):
            break
    ok, sus, rev = feas(hi)
    # behavioural response: two refinement passes on the wealth/capital bases
    resp = {}
    for _ in range(2):
        r = rates_of(weights, hi)
        _, _, agg_b, _ = olg_paths(np.interp(YRS5, YRS, tau_annual), automation=automation)
        pol_r = mix_policy(tau_annual, r, automation)
        sol_r = M.solve_households(pol_r)
        agg_m = M.aggregate(sol_r, pol_r)
        resp = dict(W=float(np.mean(agg_m["K"] / np.maximum(agg_b["K"], 1e-9))),
                    K=float(np.mean(agg_m["K"] / np.maximum(agg_b["K"], 1e-9))),
                    I=float(np.mean(agg_m["Bq"] / np.maximum(agg_b["Bq"], 1e-9))))
        lo2, hi2 = hi * 0.5, hi * 2.0
        while not sustainability(mix_revenue(weights, hi2, resp), tau_annual, W_annual)["ok"] and hi2 < 1e4:
            hi2 *= 2
        for _ in range(40):
            mid = 0.5 * (lo2 + hi2)
            if sustainability(mix_revenue(weights, mid, resp), tau_annual, W_annual)["ok"]:
                hi2 = mid
            else:
                lo2 = mid
        hi = hi2
    ok, sus, rev = feas(hi)
    return dict(lam=float(hi), ok=bool(ok), sus=sus, rev=rev, resp=resp,
                rates=rates_of(weights, hi))


# ------------------------------------------------------------------------------
# welfare and generational accounts
# ------------------------------------------------------------------------------
def cohort_metrics(sol, pol, U, agg):
    """EV relative to a reference (computed outside), plus net tax payments."""
    return None


def gen_accounts(sol, pol, agg, tau_annual):
    """PV of net payments to the AHV/other instruments, by cohort (CHF thousands)."""
    J, T = P["J"], P["T"]
    coh = sol["coh"]
    disc_y = 2025 + 5 * np.arange(T)
    pv_tax = np.zeros(len(coh))
    pv_pen = np.zeros(len(coh))
    for ci, c in enumerate(coh):
        for j in range(1, J + 1):
            t = c + j - 1
            if not (0 <= t < T):
                continue
            tt = t
            d = (1 + P["r_f"]) ** (-(5 * t))
            if j <= P["ret_age"]:
                earn = pol["w5"][tt] * pol["l"][tt]
                pv_tax[ci] += d * pol["tau"][tt] * earn
                a = sol["A"][ci, j - 1]
                pv_tax[ci] += d * (pol["thetaK"][tt] * (1 + P["r"]) ** 5 * a
                                   + 5 * pol["thetaW"][tt] * a)
            else:
                pv_pen[ci] += d * pol["p5"][tt]
    return pv_tax - pv_pen


def ev_from_utility(U_ref, U_new, sig=None):
    sig = P["sigma"] if sig is None else sig
    return (U_ref / U_new) ** (1.0 / (sig - 1.0)) - 1.0


# ------------------------------------------------------------------------------
# main experiment
# ------------------------------------------------------------------------------
def run(automation=True):
    res = {}
    tau_sq, pol_sq, sol_sq, agg_sq, U_sq, W_sq = build_status_quo(automation=automation)
    sus_sq = sustainability(np.zeros(len(YRS)), tau_sq, W_sq)
    res["status_quo"] = dict(
        tau={int(y): float(v) for y, v in zip([2025, 2030, 2035, 2040, 2050, 2075],
                                             np.interp([2025, 2030, 2035, 2040, 2050, 2075], YRS, tau_sq))},
        G0=sus_sq["G0"], deplete=sus_sq["deplete"],
        min_ratio=sus_sq["min_ratio"], fund_2025=P["fund_2025"],
        rev2025=float(sus_sq["rev"][1]),
        fund={int(y): float(f) for y, f in zip(YRS[::5], sus_sq["fund"][::5])},
        W2025=float(W_sq[1]))

    # ---- counterfactual with tau frozen at tau0 (used as the reform baseline)
    tau0_path = np.full(len(YRS), TAU0)
    pol0, sol0, agg0, U0 = olg_paths(np.interp(YRS5, YRS, tau0_path), automation=automation)
    W0 = to_annual(agg0["W"])
    sus0 = sustainability(np.zeros(len(YRS)), tau0_path, W0)
    res["frozen_tau"] = dict(G0=sus0["G0"], deplete=sus0["deplete"],
                             min_ratio=sus0["min_ratio"],
                             fund={int(y): float(f) for y, f in zip(YRS[::5], sus0["fund"][::5])})

    MIXES = {
        "M1_mineral_oil_only": dict(MO=1.0),
        "M2_MO_wealth": dict(MO=1.0, W=1.0),
        "M3_MO_inheritance": dict(MO=1.0, I=1.0),
        "M4_MO_capital": dict(MO=1.0, K=1.0),
        "M5_MO_ftt": dict(MO=1.0, FTT=1.0),
        "M6_MO_federal": dict(MO=1.0, F=1.0),
        "M7_MO_mixed": dict(MO=1.0, W=1 / 3, I=1 / 3, K=1 / 3),
        "M8_capital_only": dict(K=1.0),
        "M9_MO_surcharge": dict(MO=1.0, MOS=1.0),
    }
    res["mixes"] = {}
    details = {}
    for name, wts in MIXES.items():
        out = solve_mix(wts, tau0_path, W0, automation=automation)
        if out is None:
            res["mixes"][name] = dict(feasible=False)
            continue
        r = out["rates"]
        pol_m = mix_policy(tau0_path, r, automation)
        sol_m = M.solve_households(pol_m)
        agg_m = M.aggregate(sol_m, pol_m)
        U_m = M.lifetime_utility(sol_m["X"])
        ev = ev_from_utility(U0, U_m)
        ga0 = gen_accounts(sol0, pol0, agg0, tau0_path)
        ga1 = gen_accounts(sol_m, pol_m, agg_m, tau0_path)
        # money-metric welfare: PV of lifetime full consumption per cohort
        pvx = np.zeros(len(sol_m["coh"]))
        for ci in range(len(sol_m["coh"])):
            pvx[ci] = float(np.sum(sol0["X"][ci] * (1 + P["r_f"]) ** (-5 * np.arange(P["J"]))))
        w = np.zeros(len(sol_m["coh"]))
        for ci, c in enumerate(sol_m["coh"]):
            n = 0.0
            for j in range(1, P["J"] + 1):
                t = c + j - 1
                if 0 <= t < T5:
                    n = float(M.N[t, j - 1])
                    break
            w[ci] = n
        rev = out["rev"]
        disc = (1 + P["r_f"]) ** -(YRS - 2025)
        mo_share = float(yield_path("MO", min(1.0, wts.get("MO", 0.0) * out["lam"]))[0]) if wts.get("MO") else 0.0
        rev_taxed = rev * max(0.0, 1.0 - mo_share / max(float(rev[0]), 1e-9))
        rev_pv = float(np.sum(rev_taxed))
        ev_money = float(np.sum(w * ev * pvx) / 1000.0)
        dwl = (-ev_money) - rev_pv
        evg = {}
        for lab, lo, hi in [("future", 2060, 9999), ("young", 2000, 2039),
                            ("prime", 2040, 2059)]:
            idx = [ci for ci, c in enumerate(sol_m["coh"]) if lo <= c <= hi]
            if idx:
                evg[lab] = float(np.sum(w[idx] * ev[idx]) / max(np.sum(w[idx]), 1e-9))
        res["mixes"][name] = dict(
            feasible=bool(out["ok"]), lam=out["lam"], rates=r,
            ev_money=ev_money, rev_pv=rev_pv, dwl=dwl,
            dwl_per_chf=dwl / max(rev_pv, 1e-9), ev_groups=evg,
            swf_util=float(np.sum(w * ev) / max(np.sum(w), 1e-9)),
            swf_rawl=float(np.min(ev)),
            swf_genn=float(np.max(ev) - np.min(ev)),
            ev_mean=float(np.sum(w * ev) / max(np.sum(w), 1e-9)),
            ev_min=float(np.min(ev)), ev_range=float(np.max(ev) - np.min(ev)),
            G0=out["sus"]["G0"], min_ratio=out["sus"]["min_ratio"],
            deplete=out["sus"]["deplete"],
            rev2025=float(out["rev"][1]), rev2035=float(out["rev"][11]),
            rev2050=float(out["rev"][26]),
            EV={int(2025 + 5 * i): float(ev[ci]) for i, ci in
                enumerate(range(len(sol_m["coh"])))},
            resp=out["resp"])
        details[name] = dict(ev=ev, sol=sol_m, pol=pol_m, agg=agg_m, ga0=ga0, ga1=ga1,
                             rev=out["rev"], sus=out["sus"])

    # ---- reference objects for the paper
    res["cohorts"] = [int(2025 + 5 * i) for i in range(len(sol_sq["coh"]))]
    res["ga_sq"] = dict(zip([str(c) for c in res["cohorts"]],
                            [float(x) for x in gen_accounts(sol_sq, pol_sq, agg_sq, tau_sq)]))
    res["ga_frozen"] = dict(zip([str(c) for c in res["cohorts"]],
                                [float(x) for x in gen_accounts(sol0, pol0, agg0, tau0_path)]))
    res["W_sq"] = {int(y): float(v) for y, v in zip(YRS[::5], W_sq[::5])}
    res["W0"] = {int(y): float(v) for y, v in zip(YRS[::5], W0[::5])}
    res["agg"] = dict(wealth0=float(agg0["K"][0]), wealth2050=float(agg0["K"][5]),
                      bequests0=float(agg0["Bq"][0]), L0=float(agg0["L"][0]))
    res["dep"] = {int(y): float(v) for y, v in zip(YRS[::5], M.DEP[::5])}

    fn = "results.json" if automation else "results_noauto.json"
    with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)

    # csv of the fund paths
    fnc = "fund_paths.csv" if automation else "fund_paths_noauto.csv"
    with open(os.path.join(OUT, fnc), "w", encoding="utf-8") as f:
        f.write("year,SQ,frozen,M1,M2,M3,M4,M5,M6,M7,M8,M9\n")
        for i, y in enumerate(YRS):
            row = [str(int(y)), f"{sus_sq['fund'][i]:.1f}", f"{sus0['fund'][i]:.1f}"]
            for name in MIXES:
                d = details.get(name)
                row.append(f"{d['sus']['fund'][i]:.1f}" if d else "")
            f.write(",".join(row) + "\n")
    return res


if __name__ == "__main__":
    r = run(True)
    r2 = run(False)
    print(json.dumps(r["status_quo"], indent=1, default=float))
    print(json.dumps(r["frozen_tau"], indent=1, default=float))
    for k, v in r["mixes"].items():
        if not v.get("feasible"):
            print(k, "INFEASIBLE")
            continue
        print(f"{k:22s} lam={v['lam']:.3f} G0={v['G0']:8.1f} minRatio={v['min_ratio']:.2f} "
              f"rev2025={v['rev2025']:5.2f} rev2035={v['rev2035']:5.2f} "
              f"rates={ {a: round(b,4) for a,b in v['rates'].items()} }")
