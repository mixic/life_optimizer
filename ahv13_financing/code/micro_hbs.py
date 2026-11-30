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
micro_hbs.py -- a synthetic-population microsimulation of the within-cohort
incidence of the financing mixes.

What this is
------------
Thirty household cells: five equivalised-income quintiles crossed with six
household types.  Each cell carries a population weight, a budget structure
(fuel, consumption, capital income, wealth, all as shares of household income)
and a disposable income.  Every instrument is evaluated on the cells, so the
distributional statistics -- poverty, the Gini, the burden by quintile and by
household type -- are computed on the population rather than adjusted by a
multiplier.

What this is not
----------------
It is not the household budget survey.  The HBS unit records are not in the
replication package and are not publicly downloadable.  What is used here is a
population whose *marginal* structure is declared inside the range the
published aggregates support, with every parameter marked and reported as a
band.  The paper calls it a synthetic-population microsimulation, in the section
that reports it and in the limitations.  Swapping in the scientific-use file
would replace five declared calibrations with five estimates, and nothing else
in the model would change.

The unit of account
-------------------
Quintiles are defined on equivalised disposable income, with the OECD-modified
scale m = 1 + 0.5*(adults-1) + 0.3*children.  Two households in the same
quintile therefore have the same equivalised income by construction.  That is
the right comparison for a welfare statement: a couple with children is not
poorer than a single because it has more mouths to feed, only because its
income per equivalent adult is lower.

Why the choice matters
----------------------
It is what makes the family differential a *result*.  At the same equivalised
income a two-adult household has more absolute income and holds more wealth and
capital income, because the household is the unit at which those stocks are
held; the size of that effect is a property of the household-scale economy,
which the budget and wealth surveys document but this model cannot estimate.
The differential is therefore reported as a band over that parameter, not as a
point, and the direction of the bias is stated where it is used.

Writes out/micro_hbs.json and out/micro_hbs.csv.
"""

import json
import os
from math import erf, log, sqrt

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")

# ---------------------------------------------------------------------------
# 1. The declared population
# ---------------------------------------------------------------------------
# shares are shares of households; children are counted in equivalents, so 1.6
# is a household with between one and two children [C]
TYPES = [
    dict(key="single_wa", label="single, working age", adults=1, kids=0.0,
         retired=False, share=0.19),
    dict(key="couple_nc", label="couple, no children", adults=2, kids=0.0,
         retired=False, share=0.17),
    dict(key="couple_kids", label="couple with children", adults=2, kids=1.6,
         retired=False, share=0.21),
    dict(key="single_parent", label="single parent", adults=1, kids=1.6,
         retired=False, share=0.05),
    dict(key="single_ret", label="single, retired", adults=1, kids=0.0,
         retired=True, share=0.16),
    dict(key="couple_ret", label="couple, retired", adults=2, kids=0.0,
         retired=True, share=0.22),
]

NQ = 5
SIGMA = 0.55               # gives a Gini of about 0.30, the published range [C]

MEAN_FUEL = 0.048          # motor fuel and heating oil, share of income [C]
MEAN_CONS = 0.78           # consumption expenditure, share of income [C]
MEAN_CAP = 0.08            # capital income, share of income [C]
MEAN_WEALTH = 4.0          # wealth / disposable income [C]

E_FUEL = -0.35             # elasticity with respect to equivalised income [D]
E_CONS = -0.12
E_CAP = 1.55
E_WEALTH = 2.20

E_FUEL_M = 0.30            # elasticity with respect to adults in the household [D]
E_CONS_M = 0.28
E_CAP_M = 0.35
E_WEALTH_M = 0.45

RET_WEALTH = 1.50          # retired hold more wealth at the same income [D]
RET_FUEL = 1.15            # and heat more [D]

POVERTY_BASE = 0.087       # published poverty rate, used to place the line [O]

# the aggregate burdens the cells have to reproduce, in per cent of lifetime
# resources: the person-weighted mean of the worker and pensioner equivalent
# variations of Table 6, with a pensioner share of 0.21 [C]
PENSIONER_SHARE = 0.21
AGG = {
    "M2": 0.79 * -0.94 + 0.21 * -1.34,
    "M4": 0.79 * -0.80 + 0.21 * -1.15,
    "M6": 0.79 * -1.42 + 0.21 * -1.29,
    "M7": 0.79 * -0.60 + 0.21 * -0.86,
    "M8": 0.79 * -0.94 + 0.21 * -1.34,
}

# statutory rates of each mix, from Table 1 of the paper [C]
MIXES = {
    "M2": dict(wealth=0.0045),
    "M4": dict(capital=0.0218),
    "M6": dict(lump=1.0),
    "M7": dict(wealth=0.0019, capital=0.0056),
    "M8": dict(capital=0.0256),
    # the consumption instruments are not in the ranked set; they are carried
    # so that the family differential can be stated for both families of base
    "VAT": dict(vat=0.015),
    "OIL": dict(oil=0.20),
}


def _Phi(x):
    return 0.5 * (1.0 + erf(x / sqrt(2.0)))


def _Phi_inv(p):
    lo, hi = -8.0, 8.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if _Phi(mid) < p:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def quintile_bounds(sigma=SIGMA):
    mu = -sigma ** 2 / 2.0
    return [float(np.exp(mu + sigma * _Phi_inv(q / NQ))) for q in range(NQ + 1)]


def quintile_means(sigma=SIGMA):
    """
    Mean equivalised income of each quintile, as a multiple of the mean.

    For Y = exp(mu + sigma*Z) with mu = -sigma^2/2 (so that E[Y] = 1) the
    partial moment is E[Y 1{Z < x}] = Phi(x - sigma); the quintile mean is
    therefore nq times the difference of the partial moments at the bounds.
    """
    return [NQ * (_Phi(_Phi_inv((q + 1) / NQ) - sigma)
                  - _Phi(_Phi_inv(q / NQ) - sigma)) for q in range(NQ)]


def poverty_line(sigma=SIGMA, rate=POVERTY_BASE):
    """
    The equivalised-income level that reproduces the published poverty rate in
    a lognormal with the declared Gini.  The level is therefore calibrated and
    the change is what the model computes; the note to the table says so.
    """
    mu = -sigma ** 2 / 2.0
    return float(np.exp(mu + sigma * _Phi_inv(rate)))


# ---------------------------------------------------------------------------
# 2. Build the cells
# ---------------------------------------------------------------------------
def build(sigma=SIGMA, mean_fuel=MEAN_FUEL, mean_cons=MEAN_CONS,
          mean_cap=MEAN_CAP, mean_wealth=MEAN_WEALTH, params=None):
    p = dict(e_fuel=E_FUEL, e_cons=E_CONS, e_cap=E_CAP, e_wealth=E_WEALTH,
             e_fuel_m=E_FUEL_M, e_cons_m=E_CONS_M, e_cap_m=E_CAP_M,
             e_wealth_m=E_WEALTH_M, ret_wealth=RET_WEALTH, ret_fuel=RET_FUEL)
    if params:
        p.update(params)

    ym = quintile_means(sigma)
    cells = []
    for q in range(NQ):
        for t in TYPES:
            m = 1.0 + 0.5 * (t["adults"] - 1) + 0.3 * t["kids"]
            y_eq = ym[q]
            cells.append(dict(
                q=q + 1, type=t["key"], label=t["label"],
                w=0.2 * t["share"], m=m, y_eq=y_eq, income=y_eq * m,
                fuel_raw=(y_eq ** p["e_fuel"]) * (m ** p["e_fuel_m"])
                          * (p["ret_fuel"] if t["retired"] else 1.0),
                cons_raw=(y_eq ** p["e_cons"]) * (m ** p["e_cons_m"]),
                cap_raw=(y_eq ** p["e_cap"]) * (t["adults"] ** p["e_cap_m"]),
                wealth_raw=(y_eq ** p["e_wealth"]) * (t["adults"] ** p["e_wealth_m"])
                           * (p["ret_wealth"] if t["retired"] else 1.0),
            ))

    tot_h = sum(c["w"] for c in cells)
    tot_p = sum(c["w"] * c["m"] for c in cells)
    for c in cells:
        c["w_h"] = c["w"] / tot_h
        c["w_p"] = c["w"] * c["m"] / tot_p

    for key_raw, key_share, target in (("fuel_raw", "fuel", mean_fuel),
                                       ("cons_raw", "cons", mean_cons),
                                       ("cap_raw", "cap", mean_cap)):
        s = sum(c["w_p"] * c[key_raw] for c in cells)
        for c in cells:
            c[key_share] = c[key_raw] * target / s

    s = sum(c["w_p"] * c["wealth_raw"] / c["y_eq"] for c in cells)
    for c in cells:
        c["wealth_ratio"] = c["wealth_raw"] / c["y_eq"] * mean_wealth / s
        c["wealth"] = c["wealth_ratio"] * c["income"]
    return cells


# ---------------------------------------------------------------------------
# 3. Instruments
# ---------------------------------------------------------------------------
def raw_burden(c, spec):
    b = 0.0
    if "wealth" in spec:
        b += spec["wealth"] * c["wealth"]
    if "capital" in spec:
        b += spec["capital"] * c["cap"] * c["income"]
    if "vat" in spec:
        b += spec["vat"] * c["cons"] * c["income"]
    if "oil" in spec:
        b += spec["oil"] * c["fuel"] * c["income"]
    if "lump" in spec:
        b += spec["lump"] * c["income"]
    return b


def incidence(cells, mix, target_pct):
    """Burden as a share of household income, rescaled to the aggregate EV."""
    spec = MIXES[mix]
    raw = [raw_burden(c, spec) / c["income"] for c in cells]
    mean = sum(c["w_p"] * r for c, r in zip(cells, raw))
    if abs(mean) < 1e-12:
        return [0.0 for _ in cells]
    scale = abs(target_pct / 100.0) / mean
    return [r * scale for r in raw]


# ---------------------------------------------------------------------------
# 4. Distributional statistics
# ---------------------------------------------------------------------------
def _gini(values, weights):
    v = np.asarray(values, dtype=float)
    w = np.asarray(weights, dtype=float)
    idx = np.argsort(v)
    v, w = v[idx], w[idx]
    cw = np.cumsum(w)
    cw = cw / cw[-1]
    lorenz = np.cumsum(v * w)
    lorenz = lorenz / lorenz[-1]
    return float(1.0 - 2.0 * np.trapezoid(lorenz, cw))


def _poor_share(y_eq, burden, sigma, line, lo, hi):
    """
    Share of a cell that falls below the line after a burden of `burden` per
    cent of household income.  Within the cell, equivalised income is
    lognormal truncated to the quintile, so a proportional burden shifts the
    line rather than the point: the cell contributes the probability mass
    between its lower bound and the shifted line.
    """
    mu = -sigma ** 2 / 2.0
    mass = _Phi((log(hi) - mu) / sigma) - _Phi((log(lo) - mu) / sigma)
    if mass <= 0:
        return 0.0
    x = log(line / max(1.0 - burden, 1e-6))
    p = (_Phi((x - mu) / sigma) - _Phi((log(lo) - mu) / sigma)) / mass
    return float(min(max(p, 0.0), 1.0))


def _weighted_median(values, weights):
    idx = np.argsort(values)
    v, w = np.asarray(values)[idx], np.asarray(weights)[idx]
    cw = np.cumsum(w)
    cw = cw / cw[-1]
    return float(np.interp(0.5, cw, v))


def distribution(cells, burdens, sigma=SIGMA):
    """
    Poverty and inequality before and after the burden.

    Poverty is relative: the line is the one that reproduces the published rate
    in the baseline distribution, and it moves with the median, because the
    Swiss measure is a share of median income and a reform that lowers the
    median lowers the line.  The fixed-line variant is carried as well, because
    the two answer different questions: the relative measure says whether the
    poor fall further behind the middle, the fixed-line measure whether they
    fall below a real threshold.
    """
    line = poverty_line(sigma)
    bounds = quintile_bounds(sigma)
    w = np.array([c["w_p"] for c in cells], dtype=float)
    y0 = np.array([c["y_eq"] for c in cells], dtype=float)
    y1 = np.array([max(c["y_eq"] * (1.0 - b), 1e-9)
                   for c, b in zip(cells, burdens)], dtype=float)
    med0 = _weighted_median(y0, w)
    med1 = _weighted_median(y1, w)
    line_rel = line * med1 / med0
    pov0 = pov1 = pov1_abs = 0.0
    for i, c in enumerate(cells):
        lo, hi = bounds[c["q"] - 1], bounds[c["q"]]
        pov0 += c["w_p"] * _poor_share(c["y_eq"], 0.0, sigma, line, lo, hi)
        pov1 += c["w_p"] * _poor_share(c["y_eq"], burdens[i], sigma, line_rel, lo, hi)
        pov1_abs += c["w_p"] * _poor_share(c["y_eq"], burdens[i], sigma, line, lo, hi)
    return dict(pov0=100 * pov0, pov1=100 * pov1, pov1_abs=100 * pov1_abs,
                gini0=_gini(y0, w), gini1=_gini(y1, w))


def family_ratio(cells, burdens):
    """Burden of couples with children relative to singles, per quintile."""
    out = {}
    for q in range(1, NQ + 1):
        fam = famw = sing = singw = 0.0
        for c, b in zip(cells, burdens):
            if c["q"] != q:
                continue
            if c["type"] == "couple_kids":
                fam += c["w_p"] * b
                famw += c["w_p"]
            elif c["type"] == "single_wa":
                sing += c["w_p"] * b
                singw += c["w_p"]
        out[q] = (fam / famw) / (sing / singw) if singw and famw and sing else float("nan")
    return out


# ---------------------------------------------------------------------------
# 5. One evaluation, and the Monte Carlo over the declarations
# ---------------------------------------------------------------------------
def _summary(cells, b):
    d = distribution(cells, b)
    return dict(
        mean=-100 * sum(c["w_p"] * x for c, x in zip(cells, b)),
        pov_change=d["pov1"] - d["pov0"],
        pov_change_abs=d["pov1_abs"] - d["pov0"],
        gini_change=d["gini1"] - d["gini0"],
        family=family_ratio(cells, b),
        quintile=[-100 * sum(c["w_p"] * x for c, x in zip(cells, b) if c["q"] == q)
                  / max(sum(c["w_p"] for c in cells if c["q"] == q), 1e-12)
                  for q in range(1, NQ + 1)],
    )


def evaluate(sigma=SIGMA, params=None, means=None):
    means = means or {}
    cells = build(sigma=sigma, params=params, **means)
    out = dict(mixes={}, cells=[])
    burdens = {}
    for mix, target in AGG.items():
        burdens[mix] = incidence(cells, mix, target)
        out["mixes"][mix] = _summary(cells, burdens[mix])
    for mix in ("VAT", "OIL"):
        spec = MIXES[mix]
        b = [raw_burden(c, spec) / c["income"] for c in cells]
        s = abs(AGG["M4"] / 100.0) / max(
            sum(c["w_p"] * x for c, x in zip(cells, b)), 1e-12)
        out["mixes"][mix] = _summary(cells, [x * s for x in b])
    for i, c in enumerate(cells):
        out["cells"].append(dict(
            q=c["q"], type=c["type"], label=c["label"], w=c["w_p"],
            y_eq=c["y_eq"], income=c["income"], fuel=c["fuel"], cons=c["cons"],
            cap=c["cap"], wealth_ratio=c["wealth_ratio"],
            ev={m: -100 * burdens[m][i] for m in AGG},
        ))
    d = distribution(cells, [0.0] * len(cells))
    out["baseline"] = dict(poverty=d["pov0"], gini=d["gini0"],
                           line=poverty_line(sigma))
    return out


def monte_carlo(n=1000, seed=20261130):
    rng = np.random.default_rng(seed)
    mixes = list(AGG) + ["VAT", "OIL"]
    keys = ([(m, "q%d" % q) for m in mixes for q in range(1, NQ + 1)]
            + [(m, "family") for m in mixes]
            + [(m, "pov") for m in AGG] + [(m, "gini") for m in AGG])
    acc = {k: [] for k in keys}
    base = evaluate()
    for _ in range(n):
        params = dict(
            e_fuel=E_FUEL + rng.normal(0, 0.10),
            e_cons=E_CONS + rng.normal(0, 0.06),
            e_cap=E_CAP + rng.normal(0, 0.25),
            e_wealth=E_WEALTH + rng.normal(0, 0.30),
            e_fuel_m=max(0.05, E_FUEL_M + rng.normal(0, 0.12)),
            e_cons_m=max(0.05, E_CONS_M + rng.normal(0, 0.10)),
            e_cap_m=max(0.05, E_CAP_M + rng.normal(0, 0.15)),
            e_wealth_m=max(0.05, E_WEALTH_M + rng.normal(0, 0.15)),
            ret_wealth=RET_WEALTH * rng.uniform(0.85, 1.15),
            ret_fuel=RET_FUEL * rng.uniform(0.90, 1.10),
        )
        means = dict(mean_fuel=MEAN_FUEL * rng.uniform(0.90, 1.10),
                     mean_cap=MEAN_CAP * rng.uniform(0.85, 1.15))
        r = evaluate(sigma=SIGMA * rng.uniform(0.95, 1.05), params=params, means=means)
        for m in mixes:
            for q in range(1, NQ + 1):
                acc[(m, "q%d" % q)].append(r["mixes"][m]["quintile"][q - 1])
            vals = [v for v in r["mixes"][m]["family"].values() if v == v]
            acc[(m, "family")].append(float(np.mean(vals)))
        for m in AGG:
            acc[(m, "pov")].append(r["mixes"][m]["pov_change"])
            acc[(m, "gini")].append(r["mixes"][m]["gini_change"])
    bands = {}
    for k, v in acc.items():
        v = np.asarray(v, dtype=float)
        v = v[np.isfinite(v)]
        bands["%s|%s" % k] = dict(p10=float(np.percentile(v, 10)),
                                  p50=float(np.percentile(v, 50)),
                                  p90=float(np.percentile(v, 90)))
    return base, bands


# ---------------------------------------------------------------------------
# 6. Main
# ---------------------------------------------------------------------------
def main():
    base, bands = monte_carlo()
    b = base["baseline"]
    print("synthetic population: poverty %.2f %%, Gini %.3f, line %.3f of mean income"
          % (b["poverty"], b["gini"], b["line"]))
    print("%-4s %6s  %-34s %6s %8s %8s"
          % ("mix", "mean", "quintiles Q1..Q5", "family", "dpov", "dgini"))
    for m in list(AGG) + ["VAT", "OIL"]:
        s = base["mixes"][m]
        fam = float(np.mean([v for v in s["family"].values() if v == v]))
        print("%-4s %6.2f  %s %6.2f %8.3f %8.4f"
              % (m, s["mean"], " ".join("%6.2f" % x for x in s["quintile"]),
                 fam, s["pov_change"], s["gini_change"]))
    print()
    for m in ("M2", "M4", "M6", "M7", "VAT", "OIL"):
        k = "%s|family" % m
        print("%-4s family ratio  p10 %.2f  p50 %.2f  p90 %.2f"
              % (m, bands[k]["p10"], bands[k]["p50"], bands[k]["p90"]))
    print()
    for m in ("M2", "M4", "M7"):
        k = "%s|pov" % m
        print("%-4s poverty change p10 %+0.3f  p50 %+0.3f  p90 %+0.3f"
              % (m, bands[k]["p10"], bands[k]["p50"], bands[k]["p90"]))

    data = dict(baseline=b, cells=base["cells"], mixes=base["mixes"], bands=bands,
                params=dict(sigma=SIGMA, mean_fuel=MEAN_FUEL, mean_cons=MEAN_CONS,
                            mean_cap=MEAN_CAP, mean_wealth=MEAN_WEALTH,
                            e_fuel=E_FUEL, e_cons=E_CONS, e_cap=E_CAP,
                            e_wealth=E_WEALTH, e_fuel_m=E_FUEL_M,
                            e_cons_m=E_CONS_M, e_cap_m=E_CAP_M,
                            e_wealth_m=E_WEALTH_M, agg=AGG, types=TYPES))
    with open(os.path.join(OUT, "micro_hbs.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)
    with open(os.path.join(OUT, "micro_hbs.csv"), "w", encoding="utf-8") as f:
        cols = ["q", "type", "w", "income", "fuel", "cap", "wealth_ratio"]
        cols += ["ev_" + m for m in AGG]
        f.write(",".join(cols) + "\n")
        for c in base["cells"]:
            f.write(",".join(str(c[k]) for k in
                             ["q", "type", "w", "income", "fuel", "cap",
                              "wealth_ratio"])
                    + "," + ",".join("%.4f" % c["ev"][m] for m in AGG) + "\n")
    print("\nwrote micro_hbs.json and micro_hbs.csv")


if __name__ == "__main__":
    main()
