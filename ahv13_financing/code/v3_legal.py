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
v3_legal.py -- WS12, the legal-institutional layer.

This is an *assessment* by economists, not a legal opinion.  It does three
things and nothing more:

  1. it records, for each instrument, the constitutional provision that would
     have to carry it, whether an amendment of the Constitution is required,
     and whether a double majority of people and cantons would therefore be
     needed;
  2. it attaches a feasibility score on the 0-5 scale the brief asks for, with
     the criterion for each point stated;
  3. it simulates the probability that an instrument is *available* at all,
     when the legal interpretation is itself uncertain and a constitutional
     amendment requires a vote that the model of Appendix F can predict.

The probabilities on the legal interpretations are declared, not estimated.
The point of the simulation is not the number; it is that legal uncertainty is
a first-order source of uncertainty about whether any admissible mix exists,
and that it is of the same size as the economic uncertainty the rest of the
paper quantifies.
"""

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "out")
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------------------
# Instrument, constitutional basis, amendment required, score 0-5, and the
# legal reading under which it is available without an amendment.
# ---------------------------------------------------------------------------
LEGAL = {
    "Mineral oil reallocation": dict(
        basis="Art. 86 BV (earmarking); MinVG SR 725.116.2",
        amendment="only under the broad reading",
        score=2,
        needs_vote=0.5,          # probability that the reading is the broad one
        statutory_share=0.45,    # probability of the narrow reading
    ),
    "Capital-income levy": dict(
        basis="Art. 128 BV (direct federal tax on income)",
        amendment="not if inside the income tax; yes if a separate tax",
        score=4,
        needs_vote=0.40,
        statutory_share=0.60,
    ),
    "Wealth tax": dict(
        basis="Art. 128 BV (no federal wealth tax today)",
        amendment="yes",
        score=1,
        needs_vote=1.00,
        statutory_share=0.0,
    ),
    "Inheritance tax": dict(
        basis="Art. 128 BV (no federal inheritance tax)",
        amendment="yes (rejected 2015)",
        score=1,
        needs_vote=1.00,
        statutory_share=0.0,
    ),
    "Federal contribution": dict(
        basis="Art. 112 BV and the federal budget",
        amendment="no",
        score=4,
        needs_vote=0.0,
        statutory_share=1.0,
    ),
    "VAT increase": dict(
        basis="Art. 130 BV",
        amendment="no",
        score=5,
        needs_vote=0.0,
        statutory_share=1.0,
    ),
    "Wage contribution": dict(
        basis="Art. 112 BV / AHVG",
        amendment="no",
        score=5,
        needs_vote=0.0,
        statutory_share=1.0,
    ),
}

# predicted yes share at the required rate, from Appendix F (mean of the two
# specifications), used as the probability that a required referendum passes
REFERENDUM = {
    "Mineral oil reallocation": 0.46,
    "Capital-income levy": 0.33,
    "Wealth tax": 0.36,
    "Inheritance tax": 0.34,
    "Federal contribution": 0.46,
    "VAT increase": 0.46,
    "Wage contribution": 0.46,
}


def availability(rng, n=200_000):
    """
    P(instrument is legally available and politically passable).

    An instrument that needs no amendment is available; one that needs an
    amendment is available only if the applicable constitutional vote succeeds,
    and the probability of that is the predicted yes share of Appendix F, capped
    below one half because the model does not produce a passing majority at the
    required rates.
    """
    draw_vote = rng.random(n)
    out = {}
    for k, d in LEGAL.items():
        statutory = rng.random(n) < d["statutory_share"]
        # where a vote is required, it must succeed
        vote_ok = draw_vote < REFERENDUM[k]
        out[k] = float(np.mean(statutory | (d["needs_vote"] > 0) & vote_ok))
    return out


def main():
    rng = np.random.default_rng(20261130)
    avail = availability(rng)
    print("%-24s %6s %8s %8s" % ("instrument", "score", "needs", "p_avail"))
    for k, d in LEGAL.items():
        print("%-24s %6d %8.2f %8.3f" % (k, d["score"], d["needs_vote"], avail[k]))

    # whether any instrument is available at all, per draw
    n = 200_000
    rng = np.random.default_rng(20261130)
    draw_vote = rng.random(n)
    ADMISSIBLE = [k for k in LEGAL if k not in ("VAT increase", "Wage contribution")]
    any_avail = np.zeros(n, dtype=bool)
    capital_avail = None
    for k, d in LEGAL.items():
        statutory = rng.random(n) < d["statutory_share"]
        vote_ok = draw_vote < REFERENDUM[k]
        a = statutory | (vote_ok & (d["needs_vote"] > 0))
        if k in ADMISSIBLE:
            any_avail |= a
        if k == "Capital-income levy":
            capital_avail = a
    print("\nP(at least one admissible instrument available) = %.3f" % any_avail.mean())
    print("P(capital levy available)            = %.3f" % capital_avail.mean())

    with open(os.path.join(OUT, "legal.json"), "w", encoding="utf-8") as f:
        json.dump(dict(legal=LEGAL, referendum=REFERENDUM, availability=avail,
                       p_any=float(any_avail.mean()),
                       p_capital=float(capital_avail.mean())), f, indent=1)
    print("wrote legal.json")


if __name__ == "__main__":
    main()
