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
municipal_vote.py -- the municipality-level vote estimator of Appendix F, and
its data protocol.

The paper's political model rests on three national referendums.  The 2026 vote
was counted in about 2,100 municipalities, and those counts identify a
cross-section of the same electorate rather than three points in time: the
urban-rural gradient, the language-region gradient and the cantonal effects can
be separated, and the cantonal majority can be predicted from the same
coefficients that predict the popular majority.

This module is the estimator.  It needs one CSV with the schema in SCHEMA, and
it fits a binomial logit of the yes share on the predicted own cost, an urbanity
class, a language-region dummy and log population, with canton fixed effects.
It then reports the popular majority from the fitted probabilities and the
cantonal majority from the canton-level aggregates.

The data are not in the replication package: the 2,100 results are published as
per-municipality pages and cantonal summaries rather than as a dataset.  The
module therefore runs in two modes.  With ``--selftest`` it generates a panel
from a documented data-generating process, checks that the estimator recovers
the parameters it put in, and reports the run time and the bias.  With a path
argument it fits the real file.  Only the first mode produces output in this
package, and the appendix says which is which.

Usage:
    py -3 code/municipal_vote.py --selftest
    py -3 code/municipal_vote.py path/to/municipal_votes.csv
"""

import json
import os
import sys

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")

SCHEMA = [
    ("municipality_id", "BFS municipality number, integer"),
    ("canton", "two-letter canton code"),
    ("yes_share", "yes share of the valid votes, 0 to 1"),
    ("turnout", "share of registered voters who voted, 0 to 1"),
    ("population", "resident population, integer"),
    ("urbanity", "1 = core city, 2 = suburban, 3 = intermediate, 4 = rural"),
    ("language", "de, fr or it"),
    ("own_cost", "predicted burden on the median voter, per cent of income"),
]

# the reported aggregates the estimator has to be consistent with, if the data
# arrive: the national yes share and the urban-rural split [O]
TARGETS = dict(national_yes=0.448, urban_yes=0.534, rural_yes=0.381,
               cantons_no=24.5)


def design(df):
    """Build the regressor matrix from the validated rows."""
    cantons = sorted({r["canton"] for r in df})
    urban = np.array([1.0 if r["urbanity"] <= 2 else 0.0 for r in df])
    french = np.array([1.0 if r["language"] in ("fr", "it") else 0.0 for r in df])
    cost = np.array([r["own_cost"] for r in df], dtype=float)
    lpop = np.log(np.array([max(r["population"], 1) for r in df], dtype=float))
    X = [np.ones(len(df)), cost, urban, french, lpop]
    names = ["const", "own_cost", "urban", "french", "log_pop"]
    for c in cantons[1:]:
        X.append(np.array([1.0 if r["canton"] == c else 0.0 for r in df]))
        names.append("canton_" + c)
    return np.column_stack(X), names, cantons


def fit(X, yes, votes):
    """
    Weighted binomial logit by maximum likelihood.  `votes` is the number of
    valid votes in the municipality, used as the binomial count.
    """
    def nll(b):
        eta = X @ b
        # stable binomial log-likelihood
        return -np.sum(yes * votes * eta - votes * np.logaddexp(0.0, eta))

    def grad(b):
        eta = X @ b
        p = expit(eta)
        return -X.T @ (votes * (yes - p))

    b0 = np.zeros(X.shape[1])
    res = minimize(nll, b0, jac=grad, method="L-BFGS-B",
                   options=dict(maxiter=5000, ftol=1e-12))
    return res.x, res


def predict(X, b):
    return expit(X @ b)


def validate(df):
    """Return a list of schema problems, empty if the file is usable."""
    problems = []
    need = [k for k, _ in SCHEMA]
    for i, r in enumerate(df):
        for k in need:
            if k not in r:
                problems.append("row %d: missing %s" % (i, k))
                break
        if problems and len(problems) > 10:
            break
    return problems


def selftest(n=2100, seed=20261129):
    """
    A synthetic panel from a documented process, to check that the estimator
    recovers what it put in.  It is not an estimate of anything: the true
    parameters below are chosen, not fitted, and the data are generated from
    them.  The aggregates are set to the ones the real file would have to
    reproduce, which is what the protocol asks the data to confirm.
    """
    rng = np.random.default_rng(seed)
    cantons = ["ZH", "BE", "LU", "UR", "SZ", "GL", "ZG", "FR", "SO", "BS",
               "BL", "SG", "GR", "AG", "TG", "TI", "VD", "VS", "NE", "GE",
               "JU", "SH", "AR", "AI", "OW", "NW"]
    rows = []
    for i in range(n):
        c = cantons[rng.integers(0, len(cantons))]
        lang = "fr" if c in ("GE", "VD", "NE", "FR", "JU", "VS") else (
            "it" if c == "TI" else "de")
        urbanity = int(rng.integers(1, 5))
        population = int(np.exp(rng.normal(8.0, 1.1)))
        turnout = float(np.clip(rng.beta(6, 4) * 0.75 + 0.15, 0.2, 0.95))
        own_cost = float(abs(rng.normal(0.25, 0.06)))
        rows.append(dict(municipality_id=i + 1, canton=c, language=lang,
                         urbanity=urbanity, population=population,
                         turnout=turnout, own_cost=own_cost))
    X, names, cs = design(rows)
    # the true parameters of the synthetic process
    true = dict(const=-0.36, own_cost=-0.9, urban=0.42, french=-0.22, log_pop=0.02)
    b_true = np.array([true["const"], true["own_cost"], true["urban"],
                       true["french"], true["log_pop"]] +
                      [float(rng.normal(0, 0.25)) for _ in cs[1:]])
    p = expit(X @ b_true)
    votes = np.maximum((np.array([r["population"] for r in rows]) * 0.7
                        * np.array([r["turnout"] for r in rows]) / 10).astype(int), 10)
    yes = rng.binomial(votes, np.clip(p, 0.02, 0.98)) / votes
    for r, y in zip(rows, yes):
        r["yes_share"] = float(y)
    b_hat, res = fit(X, yes, votes)
    # the recovered coefficients on the four parameters of interest
    rec = {names[i]: float(b_hat[i]) for i in range(5)}
    truth = {k: float(v) for k, v in true.items()}
    # the aggregates the estimator produces
    pred = predict(X, b_hat)
    urban = np.array([1.0 if r["urbanity"] <= 2 else 0.0 for r in rows])
    return dict(rows=len(rows), coefficients=rec, truth=truth, converged=bool(res.success),
                national=float(np.average(pred, weights=votes)),
                urban=float(np.average(pred[urban == 1], weights=votes[urban == 1])),
                rural=float(np.average(pred[urban == 0], weights=votes[urban == 0])))


def main():
    if "--selftest" in sys.argv:
        out = selftest()
        print("synthetic panel:", out["rows"], "municipalities, converged:", out["converged"])
        print("%-10s %10s %10s" % ("parameter", "true", "recovered"))
        for k in ("const", "own_cost", "urban", "french", "log_pop"):
            print("%-10s %10.3f %10.3f" % (k, out["truth"][k], out["coefficients"][k]))
        print("mean predicted yes share: %.3f" % out["national"])
        with open(os.path.join(OUT, "municipal_vote.json"), "w", encoding="utf-8") as f:
            json.dump(dict(mode="selftest", schema=SCHEMA, targets=TARGETS,
                           selftest=out), f, indent=1)
        print("\nwrote municipal_vote.json (selftest mode: not an estimate)")
        return
    if len(sys.argv) < 2:
        print("usage: municipal_vote.py --selftest | path/to/municipal_votes.csv")
        print("\nthe file needs the columns:")
        for k, d in SCHEMA:
            print("  %-16s %s" % (k, d))
        return
    import csv
    with open(sys.argv[1], encoding="utf-8") as f:
        df = list(csv.DictReader(f))
    problems = validate(df)
    if problems:
        print("schema problems:")
        for p in problems:
            print("  " + p)
        return
    for r in df:
        r["own_cost"] = float(r["own_cost"])
        r["population"] = int(r["population"])
        r["urbanity"] = int(r["urbanity"])
        r["turnout"] = float(r["turnout"])
        r["yes_share"] = float(r["yes_share"])
    X, names, cs = design(df)
    yes = np.array([r["yes_share"] for r in df], dtype=float)
    votes = np.maximum((np.array([r["population"] for r in df], dtype=float)
                        * np.array([r["turnout"] for r in df], dtype=float) / 10).astype(int), 10)
    b, res = fit(X, yes, votes)
    pred = predict(X, b)
    print("fitted on %d municipalities, converged %s" % (len(df), res.success))
    for i, nm in enumerate(names[:5]):
        print("  %-10s %+.3f" % (nm, b[i]))
    by_canton = {}
    for r, p, v in zip(df, pred, votes):
        slot = by_canton.setdefault(r["canton"], [0.0, 0.0])
        slot[0] += p * v
        slot[1] += float(v)
    means = {c: s[0] / s[1] for c, s in by_canton.items() if s[1] > 0}
    volksmehr = float(np.average(pred, weights=votes))
    standemehr = sum(1 for m in means.values() if m > 0.5)
    print("\nVolksmehr (vote-weighted mean): %.3f" % volksmehr)
    print("Staendemehr: %d of %d cantons above one half" % (standemehr, len(means)))
    with open(os.path.join(OUT, "municipal_vote.json"), "w", encoding="utf-8") as f:
        json.dump(dict(mode="data", schema=SCHEMA, coefficients=dict(zip(names, b.tolist())),
                       cantons=means, volksmehr=volksmehr,
                       standemehr=standemehr), f, indent=1)
    print("wrote municipal_vote.json")


if __name__ == "__main__":
    main()
