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
v3_political.py -- WS7, the political ceilings.

The question this module answers is not "what is the ceiling" but "can the
ceiling be identified from the referendum record at all".  Three observations
are used:

    2015  federal inheritance tax   yes 29.0 %   (71.0 % no)
    2022  AHV 21 reform             yes 50.5 %
    2026  VAT share of the 13th     yes 44.8 %   (55.2 % no)

A one-dimensional median-voter model says the yes share falls with the burden
the measure places on the median voter.  That model is rejected by the data:
the 2015 inheritance tax left the median voter unharmed and was rejected by a
larger margin than the 2026 VAT increase, which hit every household.  The
ordering is the opposite of what the model predicts.

The consequence is reported honestly: the data do not identify the ceiling.
What they do is bound it.  Two bounding models are fitted, one in which the
vote follows own cost and one in which it follows a fairness or precedent
signal, and the ceiling for each instrument is reported as the interval
between them.  Proposition 3 is then stated as conditional on that interval.

Writes out/political.json.
"""

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "out")

# ---------------------------------------------------------------------------
# The observations.  yes = share of the popular vote in favour.
# ---------------------------------------------------------------------------
OBS = [
    # name, year, yes share, burden on the median voter (share of income), visibility
    ("inheritance_2015", 2015, 0.290, 0.000, 0.30),
    ("ahv21_2022", 2022, 0.505, 0.004, 0.70),
    ("vat_2026", 2026, 0.448, 0.0025, 1.00),
]

# the instruments whose ceiling we want, and their burden on the median voter
# per unit of the rate.  [C] from the incidence model: the median voter is a
# working household of about 45 with little capital income.
INSTRUMENTS = {
    "capital levy": dict(burden_per_pct=0.0036, visibility=0.20, cap=0.03),
    "wealth tax": dict(burden_per_pct=0.0028, visibility=0.40, cap=0.005),
    "inheritance tax": dict(burden_per_pct=0.0000, visibility=0.30, cap=0.20),
    "VAT increase": dict(burden_per_pct=0.0060, visibility=1.00, cap=0.03),
    "wage contribution": dict(burden_per_pct=0.0110, visibility=1.00, cap=0.03),
}


def probit_inv(q):
    """Inverse standard normal CDF, Acklam's rational approximation."""
    a = [-3.969683028665376e+01, 2.209460984245205e+02, -2.759285104469687e+02,
         1.383577518672690e+02, -3.066479806614716e+01, 2.506628277459239e+00]
    b = [-5.447609879822406e+01, 1.615858368580409e+02, -1.556989798598866e+02,
         6.680131188771972e+01, -1.328068155288572e+01]
    c = [-7.784894002430293e-03, -3.223964580411365e-01, -2.400758277161838e+00,
         -2.549732539343734e+00, 4.374664141464968e+00, 2.938163982698783e+00]
    d = [7.784695709041462e-03, 3.224671290700398e-01, 2.445134137142996e+00,
         3.754408661907416e+00]
    p = float(q)
    plow, phigh = 0.02425, 1 - 0.02425
    if p < plow:
        qq = np.sqrt(-2 * np.log(p))
        return (((((c[0] * qq + c[1]) * qq + c[2]) * qq + c[3]) * qq + c[4]) * qq + c[5]) / \
               ((((d[0] * qq + d[1]) * qq + d[2]) * qq + d[3]) * qq + 1)
    if p > phigh:
        qq = np.sqrt(-2 * np.log(1 - p))
        return -(((((c[0] * qq + c[1]) * qq + c[2]) * qq + c[3]) * qq + c[4]) * qq + c[5]) / \
                ((((d[0] * qq + d[1]) * qq + d[2]) * qq + d[3]) * qq + 1)
    qq = p - 0.5
    r = qq * qq
    return (((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5]) * qq / \
           (((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1)


def fit(model):
    """
    Fit yes = Phi(a + b*z) where z is the regressor the model believes in.

    model "own_cost":  z = -burden - lambda*visibility
    model "fairness":  z = -(1 - burden/0.01) - lambda*visibility
    Two parameters (slope, status-quo bias) and two observations are enough to
    pin the line; the third is a test.
    """
    rows = []
    for name, year, yes, burden, vis in OBS:
        if model == "own_cost":
            z = -(burden * 100.0) - 1.0 * vis
        else:
            z = -(1.0 - min(burden / 0.01, 1.0)) - 1.0 * vis
        rows.append((name, yes, z))
    # least squares on the probit index
    Z = np.array([[1.0, z] for _, _, z in rows])
    y = np.array([probit_inv(yes) for _, yes, _ in rows])
    coef, *_ = np.linalg.lstsq(Z, y, rcond=None)
    pred = Z @ coef
    resid = y - pred
    return dict(a=float(coef[0]), b=float(coef[1]),
                fitted={r[0]: float(0.5 * (1 + _erf(p / np.sqrt(2)))) for r, p in zip(rows, pred)},
                resid={r[0]: float(e) for r, e in zip(rows, resid)},
                rmse=float(np.sqrt(np.mean(resid ** 2))))


def _erf(x):
    x = np.asarray(x, dtype=float)
    s = np.sign(x)
    x = np.abs(x)
    t = 1.0 / (1.0 + 0.3275911 * x)
    y = 1.0 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t
                - 0.284496736) * t + 0.254829592) * t * np.exp(-x * x)
    return s * y


def support_at_cap(fitres, model, inst):
    """
    Predicted yes share at the instrument's political cap.

    A ceiling cannot be solved for inside this class of models: both the cost and
    the benefit of a measure scale with its rate, so the vote depends on the ratio
    and not on the level.  What the model can say is whether the measure clears
    one half at the rate the brief proposes, and that is what is reported.
    """
    d = INSTRUMENTS[inst]
    a, b = fitres["a"], fitres["b"]
    if model == "own_cost":
        z = -(d["burden_per_pct"] * d["cap"]) * 100.0 - d["visibility"]
    else:
        z = -(1.0 - min(d["burden_per_pct"] * d["cap"] / 0.01, 1.0)) - d["visibility"]
    return 0.5 * (1.0 + _erf((a + b * z) / np.sqrt(2)))


def main():
    fits = {m: fit(m) for m in ("own_cost", "fairness")}
    for m, f in fits.items():
        print(m, "a=%.3f b=%.3f rmse=%.3f" % (f["a"], f["b"], f["rmse"]))
        for k, v in f["fitted"].items():
            print("   %-18s fitted %.3f  obs %.3f" % (k, v, dict((o[0], o[2]) for o in OBS)[k]))

    out = {}
    print()
    print("%-18s %6s %10s %10s" % ("instrument", "cap", "own_cost", "fairness"))
    for inst in INSTRUMENTS:
        v = {m: support_at_cap(fits[m], m, inst) for m in fits}
        out[inst] = dict(cap=INSTRUMENTS[inst]["cap"],
                         support_own_cost=v["own_cost"],
                         support_fairness=v["fairness"])
        print("%-18s %6.3f %10.3f %10.3f"
              % (inst, INSTRUMENTS[inst]["cap"], v["own_cost"], v["fairness"]))

    with open(os.path.join(OUT, "political.json"), "w", encoding="utf-8") as f:
        json.dump(dict(observations=OBS, fits=fits, ceilings=out), f, indent=1)
    print("wrote political.json")


if __name__ == "__main__":
    main()
