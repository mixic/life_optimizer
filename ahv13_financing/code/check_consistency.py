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
Cross-document consistency check for the AHV-13 paper.

The paper quotes a small set of headline numbers in README.md and in
paper/ahv13_paper.md. They may be rounded; they may not disagree. This script
extracts each claim with an explicit pattern, compares it with the canonical
value that code/finalize.py wrote into out/tables.json, and exits non-zero on a
mismatch. build_paper.py runs it before the LaTeX build, so an inconsistent
paper cannot be compiled.

Usage:
    python code/check_consistency.py            # check, print a table
    python code/check_consistency.py --quiet    # only the summary line
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
OUT = os.path.join(ROOT, "out")
README = os.path.join(ROOT, "README.md")
PAPER = os.path.join(ROOT, "paper", "ahv13_paper.md")


class Claim:
    """One headline number, its canonical value, and how to find it in prose."""

    def __init__(self, name, path, pattern, expected, tol=0.0, mode="abs"):
        self.name = name
        self.path = path
        self.pattern = pattern
        self.expected = expected
        self.tol = tol
        self.mode = mode

    def found(self):
        text = open(self.path, encoding="utf-8").read()
        values = []
        for m in re.findall(self.pattern, text):
            try:
                if self.mode == "range":
                    values.append((float(m[0]), float(m[1])))
                else:
                    raw = m if isinstance(m, str) else m[0]
                    values.append(float(raw))
            except (ValueError, TypeError):
                continue
        return values

    def verdict(self):
        values = self.found()
        if not values:
            return False, "not found", _fmt(self.expected)
        if self.mode == "range":
            lo, hi = values[0]
            ok = lo <= self.expected[0] + self.tol and hi >= self.expected[1] - self.tol
            return ok, "%g-%g" % (lo, hi), _fmt(self.expected)
        for v in values:
            if abs(v - self.expected) > self.tol + 1e-12:
                return False, "%g" % v, _fmt(self.expected)
        return True, "%g" % min(values), _fmt(self.expected)


def _fmt(v):
    if isinstance(v, (list, tuple)):
        return "[" + ", ".join("%g" % x for x in v) + "]"
    return "%g" % v


def main():
    quiet = "--quiet" in sys.argv
    path = os.path.join(OUT, "tables.json")
    if not os.path.exists(path):
        print("consistency: out/tables.json is missing -- run code/finalize.py first")
        return 2
    tables = json.load(open(path, encoding="utf-8"))
    h = tables["headlines"]
    meb = tables["meb"]
    loss = [100.0 * v for v in h["loss_abs_pct"]]
    mo = h["mineral_oil"]
    need35 = h["rev_2035_bn"]
    need35_no = h["rev_2035_noauto_bn"]
    need = h["required_revenue"]["automation"]
    # The narrower 7.9-8.8 bn range is not 7-9 rounded: it is the 2035 requirement across the
    # mixes that include the mineral-oil reallocation, which is a subset of the rows. Checking it
    # separately is what catches a prose edit that silently substitutes the wider range.
    mo35 = sorted(r["rev2035"] for r in tables["rows"]
                  if r["scenario"] == "automation" and r.get("mo", 0.0) > 0.0)
    need35_mo = [mo35[0], mo35[-1]]

    claims = [
        Claim("tau 2025 (README)", README, r"(8\.2)\s*%", h["tau_pct"]["2025"], 0.05),
        Claim("tau 2035 (README)", README, r"(9\.4)\s*%", h["tau_pct"]["2035"], 0.05),
        Claim("tau 2075 (README)", README, r"(10\.9)\s*%", h["tau_pct"]["2075"], 0.05),
        Claim("tau 2025 (paper)", PAPER, r"(8\.2) per cent", h["tau_pct"]["2025"], 0.05),
        Claim("tau 2035 (paper)", PAPER, r"(9\.4) per cent", h["tau_pct"]["2035"], 0.05),
        Claim("tau 2075 (paper)", PAPER, r"(10\.9) per cent", h["tau_pct"]["2075"], 0.05),
        Claim("G0 frozen (README)", README, r"CHF (551) bn", h["G0_frozen_bn"], 1.0),
        Claim("G0 frozen (paper)", PAPER, r"G_0 = (551)", h["G0_frozen_bn"], 1.0),
        Claim("exhaustion (README)", README, r"exhausted (2039)", h["exhaustion_year"], 0.0),
        Claim("exhaustion (paper)", PAPER, r"exhausted in \*{0,2}(2039)", h["exhaustion_year"], 0.0),
        Claim("need 7-9 (README)", README, r"CHF (7)[\u2013-](9) bn", need35, 0.15, "range"),
        Claim("need 7-9 (paper)", PAPER, r"CHF (7)[\u2013-](9) billion", need35, 0.15, "range"),
        Claim("need 7.9-8.8 (paper)", PAPER, r"CHF (7\.9)[\u2013-](8\.8) bn",
              need35_mo, 0.05, "range"),
        # The two units section 3.5.1 now names: 7.0 bn is the 2025-equivalent requirement,
        # 8.0 bn is the same requirement in 2035 prices. Checked so the distinction cannot rot.
        Claim("R* 2025-equivalent (paper)", PAPER, r"\\approx (7\.0)\$? bn",
              need["r_star_2025"], 0.2),
        Claim("R* in 2035 prices (paper)", PAPER, r"CHF (8\.0) bn in 2035",
              need["r_star_2035"], 0.05),
        Claim("need no-auto (README)", README, r"CHF (2\.5)[\u2013-](3\.0) bn",
              need35_no, 0.15, "range"),
        Claim("need no-auto (paper)", PAPER, r"CHF (2\.5)[\u2013-](3\.0) billion",
              need35_no, 0.15, "range"),
        Claim("mineral oil bn (README)", README, r"CHF (2\.0) bn/yr", mo["bn_2025"], 0.05),
        Claim("mineral oil decay (README)", README, r"decaying (2)\s*%/yr",
              mo["erosion_rate"] * 100.0, 0.2),
        Claim("mineral oil share (README)", README, r"(23)[\u2013-](26)\s*% of the need",
              mo["share_of_need_pct"], 0.6, "range"),
        Claim("mineral oil share (paper)", PAPER, r"(23)[\u2013-](26) per cent",
              mo["share_of_need_pct"], 0.6, "range"),
        Claim("MEB capital (README)", README, r"(0\.15)\s*%", 100 * meb["K"], 0.01),
        Claim("MEB wealth (README)", README, r"(0\.04)\s*%", 100 * meb["W"], 0.01),
        Claim("MEB inheritance (README)", README, r"(0\.56)\s*%", 100 * meb["I"], 0.01),
        Claim("MEB fuel (README)", README, r"(10)\s*% / 6\.7", 100 * meb["MO"], 0.6),
        Claim("MEB FTT (README)", README, r"(6\.7)\s*%", 100 * meb["FTT"], 0.1),
        Claim("MEB wage (README)", README, r"(16)\s*%", 100 * meb["tau"], 0.5),
        # The same ranking at the wedges the mixes require (section 5.4).
        Claim("MEB capital at required wedge (paper)", PAPER, r"(0\.17), 0\.06 and 1\.05",
              100 * tables["harberger"]["meb_required"]["K"], 0.01),
        Claim("MEB wealth at required wedge (paper)", PAPER, r"0\.17, (0\.06) and 1\.05",
              100 * tables["harberger"]["meb_required"]["W"], 0.01),
        Claim("MEB inheritance at required wedge (paper)", PAPER, r"0\.17, 0\.06 and (1\.05)",
              100 * tables["harberger"]["meb_required"]["I"], 0.01),
        # And at the true (national-accounts) base, section 5.4.
        Claim("MEB wealth at true base (paper)", PAPER, r"(0\.02), 0\.04 and 1\.05",
              100 * tables["harberger"]["meb_true_base"]["W"], 0.01),
        Claim("MEB capital at true base (paper)", PAPER, r"0\.02, (0\.04) and 1\.05",
              100 * tables["harberger"]["meb_true_base"]["K"], 0.01),
        Claim("MEB inheritance at true base (paper)", PAPER, r"0\.02, 0\.04 and (1\.05)",
              100 * tables["harberger"]["meb_true_base"]["I"], 0.01),
        Claim("loss (README)", README, r"(0\.5)[\u2013-](1\.5)\s*% of lifetime", loss, 0.15, "range"),
        Claim("loss (paper)", PAPER, r"(0\.5)[\u2013-](1\.5) per cent of resources",
              loss, 0.15, "range"),
    ]

    failures = 0
    if not tables["harberger"]["ranking_invariant"]:
        failures += 1
        print("MISMATCH  Harberger ranking: the ordering of capital, wealth and inheritance "
              "changes when the wedge is rescaled to the required rate")
    if not quiet:
        print("%-26s %-9s %-12s %-14s %s" % ("claim", "file", "found", "expected", "verdict"))
    for c in claims:
        ok, found, expected = c.verdict()
        if not ok:
            failures += 1
        if not quiet:
            print("%-26s %-9s %-12s %-14s %s" % (
                c.name, os.path.basename(c.path), found, expected, "ok" if ok else "MISMATCH"))
    print()
    if failures:
        print("consistency: %d mismatch(es) out of %d claims" % (failures, len(claims)))
        print("build aborted: fix the prose or re-run code/finalize.py")
        return 1
    print("consistency: all %d headline claims agree with out/tables.json" % len(claims))
    return 0


if __name__ == "__main__":
    sys.exit(main())
