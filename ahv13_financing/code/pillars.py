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
pillars.py -- the three pillars in the base of the residence-based instruments.

The overlapping-generations block has one stock of household saving.  Swiss
households hold three: taxable private financial and real assets, occupational
pension claims (Pillar 2, BVG) and tied retirement accounts (Pillar 3a).  The
cantonal wealth tax reaches the first and neither of the others, and the
capital-income levy reaches the income of the first and not the returns of the
funds.  This module asks what the exemption does to the wealth tax.

Two effects run in opposite directions and the module measures both.  The base
is smaller, so the statutory rate needed to raise a given revenue rises, which
brings the instrument closer to its political ceiling.  And the retired hold a
larger share of their wealth in the exempt pillars, so the burden moves off the
pensioner and towards the active household, which is the opposite of what
Section 5.9 reports for the taxed base as it stands.

The split is declared, not estimated: Pillar 2 assets are CHF 1.2 trn and Pillar
3a CHF 0.15 trn against measured household wealth of CHF 4.9 trn, which is a 28
per cent exempt share of the total but a much smaller share of the part above
the wealth-tax threshold, because pension claims are capped by the insured
salary and the contribution limits.  The module reports the two bounds: the
exempt share of the *taxed* base, which is the parameter that matters for the
rate, and the exempt share of each household type's wealth, which is the
parameter that matters for the incidence.

Writes out/pillars.json.
"""

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")
sys.path.insert(0, HERE)

import micro_hbs as MH     # noqa: E402

# measured stocks, CHF trn [O]
WEALTH_TOTAL = 4.9
PILLAR2 = 1.20
PILLAR3A = 0.15
EXEMPT_TOTAL = (PILLAR2 + PILLAR3A) / WEALTH_TOTAL      # 0.276 of total wealth

# the wealth tax base as the paper uses it: 26 per cent of national wealth,
# that is the part above the CHF 5 m threshold (Section 3.4) [C]
BASE_SHARE = 0.26
REFERENCE_RATE = 0.0033
CEILING = 0.005

# the exempt share of the *taxed* base: pension claims above the CHF 5 m
# threshold are rare, because Pillar 2 is capped by the insured salary and 3a by
# the contribution limit [D]
EXEMPT_TAXED = 0.10
EXEMPT_TAXED_RANGE = (0.05, 0.20)

# the exempt share of each household type's wealth [D], anchored on the
# age profile of Pillar 2: retired households hold most of their pension wealth
# as claims rather than as private assets
PILLAR_BY_TYPE = {
    "single_wa": 0.12,
    "couple_nc": 0.18,
    "couple_kids": 0.20,
    "single_parent": 0.08,
    "single_ret": 0.38,
    "couple_ret": 0.42,
}

# the revenue the wealth tax has to raise in mix M2, CHF bn, from Table 1 [C]
REV_M2_WEALTH = 5.85


def build(pillar=PILLAR_BY_TYPE, exempt_taxed=EXEMPT_TAXED):
    cells = MH.build()
    for c in cells:
        p = pillar[c["type"]]
        c["pillar"] = p
        c["wealth_taxable"] = c["wealth"] * (1.0 - p)
    agg = sum(c["w_p"] * c["wealth"] for c in cells)
    taxable = sum(c["w_p"] * c["wealth_taxable"] for c in cells)
    return cells, agg, taxable


def main():
    cells, agg, taxable = build()
    print("exempt share of total wealth (declared): %.3f" % EXEMPT_TOTAL)
    print("model weighted exempt share        : %.3f" % (1.0 - taxable / agg))

    # the taxed base, as the paper computes it
    base_total = BASE_SHARE * WEALTH_TOTAL * 1000.0          # CHF bn
    for label, ex in (("no exemption", 0.0),
                      ("exempt share of the taxed base, low 0.05", 0.05),
                      ("exempt share of the taxed base, central %.2f" % EXEMPT_TAXED,
                       EXEMPT_TAXED),
                      ("exempt share of the taxed base, high 0.20", 0.20),
                      ("exempt share of the whole base %.3f" % EXEMPT_TOTAL,
                       EXEMPT_TOTAL)):
        base = base_total * (1.0 - ex)
        rate = REV_M2_WEALTH / base
        print("%-52s base %6.0f bn  rate %.3f %%  at ceiling %.0f %%"
              % (label, base, 100 * rate, 100 * rate / CEILING))

    # incidence: the burden each type bears, before and after the exemption
    rows = []
    per_type = {}
    for c in cells:
        per_type.setdefault(c["type"], dict(w=0.0, w_taxable=0.0, w_p=0.0,
                                            cap=0.0))
        per_type[c["type"]]["w"] += c["w_p"] * c["wealth"]
        per_type[c["type"]]["w_taxable"] += c["w_p"] * c["wealth_taxable"]
        per_type[c["type"]]["cap"] += c["w_p"] * c["cap"]
        per_type[c["type"]].setdefault("cap_taxable", 0.0)
        per_type[c["type"]]["cap_taxable"] += c["w_p"] * c["cap"] * (1.0 - c["pillar"])
        per_type[c["type"]]["w_p"] += c["w_p"]

    rate_ceiling = REV_M2_WEALTH / (base_total * (1 - EXEMPT_TAXED))
    rate_plain = REV_M2_WEALTH / base_total
    # the capital-income levy: the refunds of the pension funds are not
    # household capital income, so the base loses the same exempt share and each
    # type keeps only the income of its private assets
    exempt_cap = sum(c["w_p"] * c["cap"] * c["pillar"] for c in cells) / \
        max(sum(c["w_p"] * c["cap"] for c in cells), 1e-12)
    cap_scale = 1.0 / (1.0 - exempt_cap)
    for c in cells:
        c["cap_taxable"] = c["cap"] * (1.0 - c["pillar"])
    for t, d in per_type.items():
        ev_before = rate_plain * (d["w"] / d["w_p"])
        ev_after = rate_ceiling * (d["w_taxable"] / d["w_p"])
        rows.append(dict(type=t, ev_before=float(ev_before),
                         ev_after=float(ev_after),
                         levy_before=float(d["cap"] / d["w_p"]),
                         levy_after=float(cap_scale * d["cap_taxable"] / d["w_p"]),
                         pillar=PILLAR_BY_TYPE[t]))
        print("%-14s pillar %.2f  wealth %.2f%% -> %.2f%%  levy %.2f%% -> %.2f%%"
              % (t, PILLAR_BY_TYPE[t], 100 * ev_before, 100 * ev_after,
                 100 * d["cap"] / d["w_p"], 100 * cap_scale * d["cap_taxable"] / d["w_p"]))

    data = dict(exempt_total=EXEMPT_TOTAL, exempt_taxed=EXEMPT_TAXED,
                exempt_taxed_range=EXEMPT_TAXED_RANGE, base_total_bn=base_total,
                base_share=BASE_SHARE, reference_rate=REFERENCE_RATE,
                ceiling=CEILING, rev_m2=REV_M2_WEALTH,
                rate_plain=rate_plain, rate_ceiling=rate_ceiling,
                pillar_by_type=PILLAR_BY_TYPE, by_type=rows,
                model_exempt_share=float(1.0 - taxable / agg))
    with open(os.path.join(OUT, "pillars.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)
    print("\nwrote pillars.json")


if __name__ == "__main__":
    main()
