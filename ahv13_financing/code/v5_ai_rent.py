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
v5_ai_rent.py -- M4a, the AI-attributable profit tax.

The brief proposes it as the politically attractive variant of the capital levy,
on the ground that it reaches only the AI-attributable part of profit and
therefore burdens pensioners less than M4.  The premise is half right and the
half that is wrong is the decisive one.

What is right: the pensioner burden does fall, because pension funds own only
about a fifth of the equity that receives the profit, so the retired bear
0.4 x 0.20 = 8 per cent of the tax rather than the 40 per cent they bear of a
general capital-income levy.

What is wrong: the burden does not disappear, it moves.  A tax on corporate
profit is shifted, and the empirical literature puts roughly a third on labour
and a third on consumers.  M4 reaches labour not at all; M4a reaches it with a
third of its yield.  The substantive constraint of Section 3.5 is defined on
workers, so the instrument that looks kinder to pensioners is the one that
violates the constraint.

Writes out/ai_rent.json and Figure 14.
"""

import json
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")
FIG = os.path.join(ROOT, "figures")

# the revenue the capital-income instrument has to raise in the mix (CHF bn, 2035)
R_STAR = 5.0
# corporate profit base, CHF bn: gross operating surplus net of depreciation, [C]
PROFIT0 = 100.0
# worker and pensioner lifetime resources, CHF bn, for the EV denominators [C]
WORKER_RESOURCES = 450.0
PENSIONER_RESOURCES = 120.0

BASE = dict(pi_ai=0.15, theta_ai=0.20, labour=0.30, consumer=0.30,
            shareholder=0.40, fund_share=0.20, lev_workers=0.00,
            lev_pensioners=0.40)


def compare(pi_ai=0.15, labour=0.30, consumer=0.30, fund_share=0.20,
            lev_pensioners=0.40, revenue=R_STAR):
    """
    Incidence and required rate under M4 (a levy on capital income) and M4a (a
    levy on AI-attributable profit).  Returns the burden of each household type
    as a share of its resources, which is the epsilon-star of Section 3.5.
    """
    share = 1.0 - labour - consumer
    # M4: borne entirely by owners of capital income
    m4 = dict(required_rate=0.022,
              workers=0.0,
              pensioners=revenue * lev_pensioners / PENSIONER_RESOURCES,
              shareholders=revenue * (1 - lev_pensioners) / WORKER_RESOURCES)
    # M4a: on AI-attributable profit, shifted along the empirical shares
    base_ai = pi_ai * PROFIT0
    rate = revenue / base_ai if base_ai > 0 else float("inf")
    pen_share = share * fund_share
    m4a = dict(required_rate=rate, base=base_ai,
               workers=(revenue * labour) / WORKER_RESOURCES,
               consumers=revenue * consumer / (0.52 * 780.0),
               pensioners=revenue * pen_share / PENSIONER_RESOURCES,
               shareholders=revenue * share * (1 - fund_share) / WORKER_RESOURCES)
    for k in (m4, m4a):
        k["eps_star"] = max(k["workers"], k["pensioners"])
        k["binding"] = "worker" if k["workers"] >= k["pensioners"] else "pensioner"
    return dict(m4=m4, m4a=m4a)


def main():
    base = compare()
    for k in ("m4", "m4a"):
        d = base[k]
        print("%s: rate %.1f %%  workers %.3f  pensioners %.3f  eps* %.3f  binds on %s"
              % (k, 100 * d["required_rate"], d["workers"], d["pensioners"],
                 d["eps_star"], d["binding"]))

    scen = {}
    for name, kw in (("low", dict(pi_ai=0.10, labour=0.20, consumer=0.20)),
                     ("base", dict()),
                     ("high", dict(pi_ai=0.25, labour=0.40, consumer=0.40))):
        c = compare(**kw)
        scen[name] = dict(m4a_eps=c["m4a"]["eps_star"],
                          m4a_rate=c["m4a"]["required_rate"],
                          m4a_binding=c["m4a"]["binding"],
                          workers=c["m4a"]["workers"],
                          pensioners=c["m4a"]["pensioners"])
        print("%-5s M4a rate %5.1f %%  eps* %.3f  workers %.3f  pensioners %.3f  binds on %s"
              % (name, 100 * c["m4a"]["required_rate"], c["m4a"]["eps_star"],
                 c["m4a"]["workers"], c["m4a"]["pensioners"], c["m4a"]["binding"]))

    # where the burden lands
    fig, ax = plt.subplots(figsize=(6.6, 3.3))
    x = np.arange(2)
    w = 0.26
    types = [("workers", "#4c72b0"), ("pensioners", "#c44e52"),
             ("consumers", "#dd8452")]
    for i, (k, c) in enumerate(types):
        vals = [100 * base["m4"].get(k, 0.0), 100 * base["m4a"].get(k, 0.0)]
        ax.bar(x + (i - 1) * w, vals, w, color=c, label=k)
    ax.set_xticks(x)
    ax.set_xticklabels(["M4\nlevy on capital income", "M4a\nlevy on AI profit"])
    ax.set_ylabel("burden, % of lifetime resources")
    ax.set_title("Who pays: the same revenue, two incidence patterns")
    ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "fig14_ai_rent_incidence.png"))

    with open(os.path.join(OUT, "ai_rent.json"), "w", encoding="utf-8") as f:
        json.dump(dict(base=base, scenarios=scen), f, indent=1)
    print("wrote ai_rent.json and Figure 14")


if __name__ == "__main__":
    main()
