#!/usr/bin/env python3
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
build_paper.py -- generate the LaTeX source of the A13-AHV paper and compile it
to PDF.

    paper/ahv13_paper.md  ->  paper/ahv13_paper.tex  ->  paper/ahv13_paper.pdf

The Markdown file is the single source of truth for the prose.  This script
implements the subset of Markdown used in the paper (headings, paragraphs,
display and inline mathematics, pipe tables, figures, ordered and unordered
lists, bold/italic), special-cases the theorem-like blocks of Section 6, and
injects a hand-written bibliography so that the printed document is a
self-contained scientific paper.

Usage
    py -3 code/build_paper.py            # build
    py -3 code/build_paper.py --keep     # keep .aux/.log
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PAPER = os.path.join(ROOT, "paper")
MD = os.path.join(PAPER, "ahv13_paper.md")
TEX = os.path.join(PAPER, "ahv13_paper.tex")
PDF = os.path.join(PAPER, "ahv13_paper.pdf")

# ------------------------------------------------------------------------------
# 1. Unicode -> LaTeX
# ------------------------------------------------------------------------------
UNICODE = {
    "\u2212": "-",              # minus sign
    "\u2013": "--",             # en dash
    "\u2014": "---",            # em dash
    "\u2019": "'",              # right single quote
    "\u2018": "`",
    "\u201c": "``",
    "\u201d": "''",
    "\u00b7": r"$\cdot$",
    "\u00a0": "~",
    "\u2248": r"$\approx$",
    "\u2264": r"$\leq$",
    "\u2265": r"$\geq$",
    "\u00d7": r"$\times$",
    "\u2192": r"$\rightarrow$",
    "\u21d2": r"$\Rightarrow$",
    "\u2191": r"$\uparrow$",
    "\u2193": r"$\downarrow$",
    "\u2713": r"$\checkmark$",
    "\u2717": r"$\times$",
    "\u2020": r"$^{\dagger}$",
    "\u00b0": r"$^{\circ}$",
    "\u00b9": r"$^{1}$",
    "\u2080": r"$_{0}$",
    "\u00b2": r"$^{2}$",
    "\u00b3": r"$^{3}$",
    "\u207b": r"$^{-}$",
}

TEX_SPECIALS = {
    "&": r"\&", "%": r"\%", "#": r"\#", "_": r"\_",
    "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}", "\\": r"\textbackslash{}",
}


def esc(s: str) -> str:
    """Escape LaTeX special characters in a text (non-math) fragment."""
    out = []
    for ch in s:
        out.append(TEX_SPECIALS.get(ch, ch))
    return "".join(out)


def inline(s: str) -> str:
    """
    Convert one line of Markdown inline content to LaTeX.

    Mathematics is stashed behind placeholders first, so that neither the
    escaping nor the emphasis patterns can touch it (an asterisk inside
    $R^{*}$ is not an italic marker).
    """
    for k, v in UNICODE.items():
        s = s.replace(k, v)
    math = []

    def stash(m):
        math.append(m.group(0))
        return "\x00%d\x00" % (len(math) - 1)

    s = re.sub(r"\$[^$]*\$", stash, s)
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", s)
    s = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"\\emph{\1}", s)
    s = re.sub(r"Figure\s+(\d+)([a-z]?)", figure_ref, s)
    s = re.sub(r"\x00(\d+)\x00", lambda m: math[int(m.group(1))], s)
    return s


def figure_ref(m: "re.Match") -> str:
    """
    Turn a body reference "Figure N" into \\ref{...}, so that the number printed
    in the PDF is the one LaTeX assigns and the Markdown number can never drift
    from it.  "Figure 4a" becomes "Figure~\\ref{fig:retage}a".
    """
    key = "Figure %d" % int(m.group(1))
    if key not in FIGURES:
        raise SystemExit("body reference to a figure that is not in FIGURES: %r" % m.group(0))
    return "Figure~\\ref{%s}%s" % (FIGURES[key][0], m.group(2))


def strip_eq_number(s: str) -> str:
    """Remove a trailing \\qquad (n) tag from a display equation."""
    return re.sub(r"\s*\\qquad\s*\(A?\d+\)\s*$", "", s.strip())


# ------------------------------------------------------------------------------
# 2. Preamble
# ------------------------------------------------------------------------------
PREAMBLE = r"""
\documentclass[11pt,a4paper]{article}

\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage[english]{babel}
\usepackage[left=2.4cm,right=2.4cm,top=2.5cm,bottom=2.6cm]{geometry}
\usepackage{amsmath,amssymb,amsthm}
\usepackage{booktabs,tabularx,array}
\usepackage{graphicx}
\usepackage{microtype}
\usepackage{caption}
\usepackage{xcolor}
\usepackage{hyperref}

\captionsetup{font=small,labelfont=bf,justification=justified,
  singlelinecheck=false,skip=6pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0.55em}
\renewcommand{\arraystretch}{1.12}
\setlength{\emergencystretch}{2em}

\newtheorem{proposition}{Proposition}
\newtheorem{corollary}{Corollary}
\renewcommand{\theproposition}{\arabic{proposition}}
\renewcommand{\thecorollary}{\arabic{corollary}}

\hypersetup{
  colorlinks=true,
  linkcolor=black,
  citecolor=blue!45!black,
  urlcolor=blue!45!black,
  pdftitle={Financing the Thirteenth AHV Pension without Taxing Work},
  pdfsubject={Generational accounting and overlapping generations},
  pdfkeywords={AHV, pay-as-you-go, generational accounting, tax incidence,
               automation, mineral oil tax, Switzerland}
}

\newcommand{\thesisnote}[1]{\begin{quote}\small\itshape #1\end{quote}}

\begin{document}
"""

# ------------------------------------------------------------------------------
# 3. Bibliography (hand-written; the Markdown list is skipped)
# ------------------------------------------------------------------------------
BIB = r"""
\begin{thebibliography}{99}
\setlength{\itemsep}{1pt}

\bibitem{auerbach1987}
Auerbach, A.~J., and L.~J. Kotlikoff (1987).
\newblock \emph{Dynamic Fiscal Policy}. Cambridge University Press.

\bibitem{arulampalam2012}
Arulampalam, W., M.~P. Devereux, and G.~Maffini (2012).
\newblock The direct incidence of corporate income tax on wages.
\newblock \emph{European Economic Review} 56(6), 1038--1054.

\bibitem{bsv2025}
Bundesamt f\"ur Sozialversicherungen (2025).
\newblock \emph{Finanzperspektiven der AHV und der IV bis 2040}. Bern,
  20.\ August 2025.

\bibitem{bsv2025b}
Bundesamt f\"ur Sozialversicherungen (2025).
\newblock \emph{AHV-Statistik 2024}. Bern.

\bibitem{boadway1984}
Boadway, R., and D. Wildasin (1984).
\newblock \emph{Public Sector Economics}. Little, Brown.

\bibitem{diamond1965}
Diamond, P.~A. (1965).
\newblock National debt in a neoclassical growth model.
\newblock \emph{American Economic Review} 55(5), 1126--1150.

\bibitem{efk2016}
Eidgen\"ossische Finanzkontrolle (2016).
\newblock \emph{Pr\"ufung der Verwendung des Mineral\"olsteuerertrags}. Bern.

\bibitem{fuest2018}
Fuest, C., A. Peichl, and S. Siegloch (2018).
\newblock Do higher corporate taxes reduce wages? Micro evidence from Germany.
\newblock \emph{American Economic Review} 108(2), 393--418.

\bibitem{ghh1988}
Greenwood, J., Z. Hercowitz, and G.~W. Huffman (1988).
\newblock Investment, capacity utilization, and the real business cycle.
\newblock \emph{American Economic Review} 78(3), 402--417.

\bibitem{harberger1964}
Harberger, A.~C. (1964).
\newblock The measurement of waste.
\newblock \emph{American Economic Review} 54(3), 58--76.

\bibitem{kotlikoff1992}
Kotlikoff, L.~J. (1992).
\newblock \emph{Generational Accounting: Knowing Who Pays, and When, for What We
  Spend}. Free Press.

\bibitem{nieuwkoop2002}
Nieuwkoop, R., et al. (2002).
\newblock \emph{OLGA: Overlapping Generations Model and Generational
  Accounting}. National Research Programme 45, Swiss National Science
  Foundation.

\bibitem{samuelson1958}
Samuelson, P.~A. (1958).
\newblock An exact consumption-loan model of interest with or without the social
  contrivance of money.
\newblock \emph{Journal of Political Economy} 66(6), 467--482.

\bibitem{br2025}
Schweizerischer Bundesrat (2025).
\newblock \emph{Botschaft zum Bundesbeschluss \"uber die Zusatzfinanzierung der
  AHV durch eine Erh\"ohung der Mehrwertsteuer}. Bern.

\bibitem{br2018}
Schweizerischer Bundesrat (2018).
\newblock \emph{Stellungnahme zum Postulat Reynard 17.3036 ``Keine
  Einkommenssteuer f\"ur Roboter und k\"unstliche Intelligenz''}. Bern.

\bibitem{bv}
Bundesverfassung der Schweizerischen Eidgenossenschaft, SR 101,
\newblock Articles 86 and 112.

\bibitem{ahvg}
Bundesgesetz \"uber die Alters- und Hinterlassenenversicherung (AHVG),
\newblock SR 831.10.

\end{thebibliography}
"""

# Inline citation injection, applied to the converted LaTeX text.
CITES = [
    ("in the Auerbach--Kotlikoff tradition",
     r"in the Auerbach--Kotlikoff tradition~\cite{auerbach1987}"),
    ("Greenwood--Hercowitz--Huffman (GHH) form",
     r"Greenwood--Hercowitz--Huffman (GHH) form~\cite{ghh1988}"),
    ("using the Harberger approximation",
     r"using the Harberger approximation~\cite{harberger1964}"),
    ("(the empirical literature on corporate-tax incidence suggests 40--50 per cent)",
     r"(the empirical literature on corporate-tax incidence suggests 40--50 per"
     r" cent~\cite{arulampalam2012,fuest2018})"),
    ("(BSV 2025).", r"(\cite{bsv2025})."),
    ("the BSV reference scenario of August 2025",
     r"the BSV reference scenario of August 2025~\cite{bsv2025}"),
    ("Nieuwkoop", r"Nieuwkoop"),
]

# Keyed by the number in the Markdown alt text.  The order of the values is the
# order of appearance in the document, and the figure counter is checked against
# it while parsing (see FIG_ORDER below), so a figure inserted out of sequence
# fails the build instead of producing a paper with misnumbered exhibits.
FIGURES = {
    "Figure 1": ("fig:fund", "fig1_fund_and_tau.png"),
    "Figure 2": ("fig:incidence", "fig2_incidence_revenue.png"),
    "Figure 3": ("fig:accounts", "fig3_accounts_automation.png"),
    "Figure 4": ("fig:retage", "fig4_retirement_age.png"),
    "Figure 5": ("fig:support", "fig5_support_ratio.png"),
    "Figure 6": ("fig:within", "fig6_within_cohort.png"),
    "Figure 7": ("fig:aidiv", "fig7_ai_dividend.png"),
    "Figure 8": ("fig:airent", "fig8_ai_rent_incidence.png"),
    "Figure 9": ("fig:bc_tau", "fig9_bc_tau_paths.png"),
    "Figure 10": ("fig:bc_cycle", "fig10_bc_cycle.png"),
    "Figure 11": ("fig:bc_war", "fig11_bc_war_risk.png"),
    "Figure 12": ("fig:polmap", "fig12_political_map.png"),
    "Figure 13": ("fig:legalmap", "fig13_legal_map.png"),
    "Figure 14": ("fig:legalavail", "fig14_legal_availability.png"),
    "Figure 15": ("fig:hybrid", "fig15_hybrid_frontier.png"),
    "Figure 16": ("fig:frictions", "fig16_frictions.png"),
}

# Alt-text keys of the figures, in the order they were emitted.
FIG_ORDER = []


# ------------------------------------------------------------------------------
# 4. Converter
# ------------------------------------------------------------------------------
def cells(row: str) -> list[str]:
    row = row.strip()
    if row.startswith("|"):
        row = row[1:]
    if row.endswith("|"):
        row = row[:-1]
    return [c.strip() for c in row.split("|")]


def is_table_row(line: str) -> bool:
    s = line.strip()
    return s.startswith("|") and s.endswith("|") and s.count("|") >= 2


def is_table_sep(line: str) -> bool:
    s = line.strip()
    return bool(re.fullmatch(r"\|[\s:\-\|]+\|", s)) and "-" in s


def table_env(rows: list[list[str]], caption: str) -> str:
    ncol = max(len(r) for r in rows)
    rows = [r + [""] * (ncol - len(r)) for r in rows]

    rag = r">{\raggedright\arraybackslash}"
    # width of the first column from its longest entry, so that a label like
    # "M2 MO + wealth" is not broken over three lines
    w1 = min(3.0, max(0.9, 0.17 * max(len(r[0]) for r in rows)))
    long_first = max(len(r[0]) for r in rows) > 5
    if ncol == 7 and not long_first:    # Table 1: mix / instruments / numbers
        spec = r"@{}p{0.9cm}Xp{1.0cm}Xp{1.5cm}p{1.5cm}p{1.0cm}@{}"
        size = r"\small"
    elif ncol == 7:                     # Table 6: labels in the first column
        # ragged-right as well: a justified 3 cm column squeezes the spaces out
        # of a short label and prints "M3MO+inheritance"
        spec = "@{}" + rag + "p{%.2fcm}" % w1 + "*{6}{%sX}" % rag + "@{}"
        size = r"\footnotesize"
    elif ncol >= 8:                    # Table 9: strategies under uncertainty
        spec = "@{}" + rag + "p{1.95cm}" + "*{%d}{%sX}" % (ncol - 1, rag) + "@{}"
        size = r"\footnotesize"
    elif ncol >= 6:                    # Table 6: the comparative matrix
        spec = ("@{}" + rag + "p{1.6cm}" + rag + "p{1.9cm}"
                + rag + "p{2.05cm}" + rag + "p{1.15cm}" + "XX@{}")
        size = r"\footnotesize"
    else:
        spec = "@{}" + "*{%d}{%sX}" % (ncol, rag) + "@{}"
        size = r"\small"

    body = []
    for i, r in enumerate(rows):
        body.append(" & ".join(inline(c) for c in r) + r" \\")
        if i == 0:
            body.append(r"\midrule")

    lines = [r"\begin{table}[htbp]", r"\centering"]
    if caption:
        lines.append(r"\caption{%s}" % inline(caption))
    if len(rows) > 20:
        # a long body has to fit a page: smaller type and no stretched rows
        size = r"\scriptsize"
        lines.append(r"\renewcommand{\arraystretch}{1.0}")
    lines += [size, r"\begin{tabularx}{\textwidth}{%s}" % spec, r"\toprule",
              *body, r"\bottomrule", r"\end{tabularx}", r"\end{table}"]
    return "\n".join(lines)


def figure_env(key: str, caption: str) -> str:
    label, fname = FIGURES[key]
    path = "../figures/" + fname
    return "\n".join([
        r"\begin{figure}[htbp]",
        r"\centering",
        r"\includegraphics[width=\textwidth]{%s}" % path,
        r"\caption{%s}" % inline(caption),
        r"\label{%s}" % label,
        r"\end{figure}",
    ])


def heading(level: int, text: str) -> list[str]:
    # LaTeX numbers sections and subsections itself, so a label typed into the
    # Markdown must be removed or the PDF prints it twice ("F.1 F.1 The vote").
    text = re.sub(r"^\d+(\.\d+)*\.?\s+", "", text.strip())
    text = re.sub(r"^Appendix\s+[A-Z]\.?\s*", "", text.strip())
    text = re.sub(r"^[A-Z]\.\d+(\.\d+)*\.?\s+", "", text.strip())
    if re.match(r"^(\d+(\.\d+)*|[A-Z]\.\d+)[.)]?\s", text):
        raise SystemExit("heading still carries a section label: %r" % text)
    t = inline(text)
    if level == 2:
        return ["\\section{%s}" % t]
    if level == 3:
        return ["\\subsection{%s}" % t]
    return ["\\subsubsection{%s}" % t]


TH_COUNTER = {"proposition": 0, "corollary": 0}
EQ_COUNTER = [0]
TABLE_COUNTER = [0]


def display_equation(eq_text: str) -> list[str]:
    """
    Render one display equation.  A trailing \\qquad (n) tag means the Markdown
    declares the number: the LaTeX counter is forced to it and the declaration is
    checked against the order of appearance, so a numbered equation in the text can
    never print under a different number than the one it is cited by.
    """
    eq = eq_text.strip()
    m = re.search(r"\\(?:quad|qquad)\s*\(A?(\d+)\)\s*$", eq)
    out = []
    if m:
        num = int(m.group(1))
        expected = EQ_COUNTER[0] + 1
        if num != expected:
            raise SystemExit(
                "equations are not numbered in order of appearance: expected (%d), "
                "found (%d)" % (expected, num))
        EQ_COUNTER[0] = num
        eq = eq[:m.start()].rstrip()
        out.append(r"\setcounter{equation}{%d}" % (num - 1))
        env = "equation"
    else:
        env = "equation*"
    short = len(eq) <= 95
    out.append(r"\begin{%s}" % env if short else r"{\small\begin{%s}" % env)
    out.append(eq)
    out.append(r"\end{%s}" % env if short else r"\end{%s}}" % env)
    return out


def theorem_of(line: str):
    m = re.match(r"^\*\*(Proposition|Corollary)\s+(\d+)\s*\(([^)]*)\)\.\*\*\s*(.*)$",
                 line.strip())
    if not m:
        return None
    return m.group(1).lower(), int(m.group(2)), m.group(3), m.group(4)


def check_heading_spacing(lines: list[str], md_path: str) -> None:
    """Abort if a heading is not separated from the preceding text by a blank line.

    Markdown tolerates it and most renderers recover, which is exactly why it survives: the defect
    is invisible until a table or a paragraph swallows the heading. The build is the only place
    that sees the whole file, so it is the right place to refuse.
    """
    problems = []
    for index, line in enumerate(lines):
        if index == 0 or not line.startswith("#"):
            continue
        if lines[index - 1].strip() != "":
            problems.append((index + 1, line[:72]))
    if problems:
        for number, text in problems:
            print("%s:%d: heading is not preceded by a blank line: %s"
                  % (md_path, number, text), file=sys.stderr)
        raise SystemExit(
            "%d heading(s) in %s are not separated from the preceding text by a blank line"
            % (len(problems), md_path))


def check_figure_order(lines: list[str], md_path: str) -> None:
    """Abort unless figure numbers run 1, 2, 3, ... in order of first appearance.

    The rule the response document states. It is easy to break by moving a figure between
    sections, and the breakage is invisible in the PDF -- the numbers simply appear out of
    sequence and a reader turns back a chapter to find Figure 6. Appendix figures continue the
    main sequence rather than restarting it, so an appendix figure placed after the main text
    is in order by construction.
    """
    pattern = re.compile(r"!\[Figure\s+([0-9]+)")
    seen = []
    for index, line in enumerate(lines):
        for match in pattern.finditer(line):
            seen.append((index + 1, int(match.group(1))))
    if not seen:
        raise SystemExit("no figure references found in %s" % md_path)

    problems = []
    expected = 1
    for line_number, number in seen:
        if number != expected:
            problems.append((line_number, number, expected))
        expected = max(expected, number) + 1
    if problems:
        for line_number, number, wanted in problems:
            print("%s:%d: figure %d appears where figure %d was expected"
                  % (md_path, line_number, number, wanted), file=sys.stderr)
        raise SystemExit(
            "%d figure reference(s) in %s are out of order" % (len(problems), md_path))


def convert(md_path: str) -> tuple[str, str]:
    with open(md_path, encoding="utf-8") as f:
        raw = f.read()
    lines = raw.split("\n")
    check_heading_spacing(lines, md_path)
    check_figure_order(lines, md_path)

    body: list[str] = []
    abstract: list[str] = []
    mode = "normal"            # normal | abstract | refs
    i = 0
    n = len(lines)
    first_h1 = True
    para: list[str] = []
    list_kind = None           # "item" | "enum" | None

    def flush_para():
        nonlocal para
        if para:
            target = abstract if mode == "abstract" else body
            target.append(inline(" ".join(x.strip() for x in para)))
            target.append("")
            para = []

    def close_list():
        nonlocal list_kind
        if list_kind == "item":
            body.append(r"\end{itemize}")
            body.append("")
        elif list_kind == "enum":
            body.append(r"\end{enumerate}")
            body.append("")
        list_kind = None

    while i < n:
        line = lines[i]
        s = line.strip()

        # ---- blank -----------------------------------------------------------
        if not s:
            flush_para()
            i += 1
            continue

        # ---- title block -----------------------------------------------------
        if first_h1 and s.startswith("# "):
            first_h1 = False
            i += 1
            while i < n and not lines[i].strip():
                i += 1
            if i < n and lines[i].strip().startswith("### "):
                i += 1
            while i < n and not lines[i].strip():
                i += 1
            if i < n and (lines[i].strip().startswith("**Milan Nikolic")
                          or lines[i].strip().startswith("**Working paper")):
                i += 1
            continue

        # ---- horizontal rule -------------------------------------------------
        if s == "---":
            flush_para()
            close_list()
            i += 1
            continue

        # ---- headings --------------------------------------------------------
        mh = re.match(r"^(#{2,4})\s+(.*)$", s)
        if mh:
            flush_para()
            close_list()
            level = len(mh.group(1))
            title = mh.group(2).strip()
            if title.lower() == "abstract":
                mode = "abstract"
                i += 1
                continue
            if title.lower() == "references":
                mode = "refs"
                i += 1
                continue
            if mode == "abstract":
                mode = "normal"
            if mode == "refs":
                mode = "normal"
            if title.startswith("Appendix A"):
                body.append(r"\appendix")
                body.append(r"\setcounter{equation}{0}")
                body.append(r"\renewcommand{\theequation}{A\arabic{equation}}")
                body.append("")
                EQ_COUNTER[0] = 0
            body.extend(heading(level, title))
            body.append("")
            i += 1
            continue

        if mode == "refs":
            i += 1
            continue

        # ---- keywords / JEL --------------------------------------------------
        if s.startswith("**Keywords:**") or s.startswith("**JEL:**"):
            flush_para()
            body.append(r"\vspace{0.4em}" if s.startswith("**Keywords:**") else "")
            if s.startswith("**Keywords:**") and mode == "abstract":
                mode = "normal"
            body.append(inline(s).replace("\\textbf{Keywords:}", r"\noindent\textbf{Keywords:}")
                                      .replace("\\textbf{JEL:}", r"\noindent\textbf{JEL:}"))
            body.append("")
            i += 1
            continue

        # ---- figure ----------------------------------------------------------
        mf = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", s)
        if mf:
            flush_para()
            close_list()
            key = mf.group(1).strip()
            expected = "Figure %d" % (len(FIG_ORDER) + 1)
            if key != expected:
                raise SystemExit(
                    "figures are not numbered in order of appearance: "
                    "expected %r, found %r (line %d)" % (expected, key, i + 1))
            FIG_ORDER.append(key)
            i += 1
            cap = ""
            while i < n and not lines[i].strip():
                i += 1
            if i < n and lines[i].strip().startswith("**Figure"):
                # A caption may run over several lines; join them until the first
                # blank line or the next block element, so that a wrapped caption
                # is not cut off mid-sentence in the PDF.
                cap_lines = [lines[i].strip()]
                i += 1
                while i < n:
                    nxt = lines[i].strip()
                    if not nxt or nxt.startswith("**") or nxt.startswith("!["):
                        break
                    cap_lines.append(nxt)
                    i += 1
                cap = re.sub(r"^\*\*Figure\s+\d+\.\*\*\s*", "", " ".join(cap_lines))
            body.append(figure_env(key, cap))
            body.append("")
            continue

        # ---- table -----------------------------------------------------------
        if is_table_row(s):
            flush_para()
            close_list()
            rows = []
            while i < n and is_table_row(lines[i].strip()):
                if not is_table_sep(lines[i].strip()):
                    rows.append(cells(lines[i]))
                i += 1
            # a caption in the preceding paragraph?  flush_para() leaves a blank
            # separator behind, so the caption sits two slots up, not one.
            caption = ""
            tab = None
            if body and body[-1] == "":
                body.pop()
            if body and re.match(r"^\\textbf\{Table\s+(\d+)\.", body[-1]):
                tab = int(re.match(r"^\\textbf\{Table\s+(\d+)\.", body[-1]).group(1))
                caption = re.sub(r"^\\textbf\{Table\s+\d+\.\s*", "", body[-1])
                caption = caption.rstrip("}")
                body.pop()
                if body and body[-1] == "":
                    body.pop()
            if tab is not None:
                expected = TABLE_COUNTER[0] + 1
                if tab != expected:
                    raise SystemExit(
                        "tables are not numbered in order of appearance: expected "
                        "Table %d, found Table %d" % (expected, tab))
                TABLE_COUNTER[0] = tab
                body.append(r"\setcounter{table}{%d}" % (tab - 1))
            body.append(table_env(rows, caption))
            body.append("")
            continue

        # ---- display mathematics --------------------------------------------
        if s.startswith("$$"):
            flush_para()
            close_list()
            body.extend(display_equation(s.strip("$").strip()))
            body.append("")
            i += 1
            continue

        # ---- theorem-like blocks --------------------------------------------
        th = theorem_of(s)
        if th:
            flush_para()
            close_list()
            env, num, label, rest = th
            expected = TH_COUNTER[env] + 1
            if num != expected:
                raise SystemExit(
                    "%ss are not numbered in order of appearance: expected %s %d, "
                    "found %s %d (line %d)"
                    % (env, env, expected, env, num, i + 1))
            TH_COUNTER[env] = num
            # Force the printed number to the one the Markdown declares, so that a
            # numbered statement in the text always carries the number it is called
            # by elsewhere in the paper.
            body.append(r"\setcounter{%s}{%d}" % (env, num - 1))
            body.append(r"\begin{%s}[%s]" % (env, label))
            i += 1
            buf: list[str] = [rest] if rest else []

            def flush_statement():
                if buf:
                    body.append(inline(" ".join(buf)))
                    buf.clear()

            while i < n:
                t = lines[i].strip()
                if t.startswith("$$"):
                    flush_statement()
                    body.extend(display_equation(t.strip("$").strip()))
                    i += 1
                    # the statement continues after a display if, and only if, the
                    # next block of prose is still part of it
                    while i < n and not lines[i].strip():
                        i += 1
                    continue
                if not t:
                    # A blank line ends the statement unless the next block is a
                    # further numbered part of it, as in (i), (ii), (iii).
                    j = i
                    while j < n and not lines[j].strip():
                        j += 1
                    if j < n and lines[j].strip().startswith("*("):
                        flush_statement()
                        body.append(r"\par")
                        i = j
                        continue
                    break
                buf.append(t)
                i += 1
            flush_statement()
            body.append(r"\end{%s}" % env)
            body.append("")
            continue

        mp = re.match(r"^\*Proof sketch\.\*\s*(.*)$", s)
        if mp:
            flush_para()
            close_list()
            body.append(r"\begin{proof}[Proof sketch]")
            if mp.group(1):
                body.append(inline(mp.group(1).replace(r"$\square$", "")))
            i += 1
            while i < n and lines[i].strip():
                body.append(inline(lines[i].strip().replace(r"$\square$", "")))
                i += 1
            body.append(r"\end{proof}")
            body.append("")
            continue

        # ---- lists -----------------------------------------------------------
        mi = re.match(r"^[-*]\s+(.*)$", s)
        me = re.match(r"^(\d+)\.\s+(.*)$", s)
        # A list can only start at the beginning of a block.  Without this check a
        # sentence that happens to wrap after a number ("... rejected by 55 to" /
        # "45. A one-dimensional model ...") is read as a numbered item.
        at_block_start = i == 0 or not lines[i - 1].strip()
        if (mi or me) and (at_block_start or list_kind is not None):
            flush_para()
            kind = "item" if mi else "enum"
            if list_kind != kind:
                close_list()
                body.append(r"\begin{itemize}" if kind == "item" else r"\begin{enumerate}")
                list_kind = kind
                enum_next = 1
            if me:
                num = int(me.group(1))
                if num != enum_next:
                    raise SystemExit(
                        "enumerated list out of sequence: expected item %d, found %d "
                        "(line %d)" % (enum_next, num, i + 1))
                enum_next = num + 1
            txt = mi.group(1) if mi else me.group(2)
            # A list item may be wrapped over several source lines: consume the
            # continuation lines until a blank line or a new structural token.
            # A line that starts with a number and a full stop continues the item
            # unless that number is the next item of this list, which is what
            # distinguishes a new item from a sentence opening on a year.
            item = [txt]
            i += 1
            while i < n:
                nxt = lines[i].strip()
                mnum = re.match(r"^(\d+)\.\s+", nxt)
                if (not nxt or re.match(r"^[-*]\s+", nxt)
                        or (mnum and int(mnum.group(1)) == enum_next)
                        or nxt.startswith("|") or nxt.startswith("#")
                        or nxt.startswith("$$") or nxt == "---"):
                    break
                item.append(nxt)
                i += 1
            body.append(r"\item " + inline(" ".join(item)))
            continue

        # ---- ordinary paragraph text ----------------------------------------
        close_list()
        para.append(s)
        i += 1

    flush_para()
    close_list()

    # ---- post-processing: citations -----------------------------------------
    body_txt = "\n".join(body)
    for old, new in CITES:
        if old in body_txt and new != old:
            body_txt = body_txt.replace(old, new, 1)

    return "\n".join(abstract), body_txt


# ------------------------------------------------------------------------------
# 5. Assemble
# ------------------------------------------------------------------------------
TITLE = r"""
\title{%
  \vspace{-2.2em}
  {\LARGE\bfseries Financing the Thirteenth AHV Pension\\[0.15em]
   without Taxing Work}\\[0.9em]
  {\large A generational-accounting and overlapping-generations analysis\\
   of non-wage, non-VAT instruments for the Swiss old-age insurance}\\[0.4em]
}
\author{%
  Milan Nikolic\\[0.25em]
  {\normalsize Independent Researcher}\\[0.15em]
  {\normalsize\texttt{m\_nikolic@yahoo.com}}
}
\date{\small Working paper \textperiodcentered{} 30 November 2026}
\maketitle
"""


def build_tex() -> str:
    abstract, body = convert(MD)
    doc = [PREAMBLE, TITLE]
    if abstract.strip():
        doc.append(r"\begin{abstract}")
        doc.append(abstract.strip())
        doc.append(r"\end{abstract}")
    doc.append(r"\vspace{0.6em}")
    doc.append(body)
    doc.append(BIB)
    doc.append(r"\end{document}")
    return "\n\n".join(doc) + "\n"


# ------------------------------------------------------------------------------
# 6. Compile
# ------------------------------------------------------------------------------
def compile_pdf(keep: bool = False) -> int:
    cmd = ["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
           "-file-line-error", os.path.basename(TEX)]
    for run in (1, 2):
        res = subprocess.run(cmd, cwd=PAPER, capture_output=True, text=True,
                             errors="replace")
        if res.returncode != 0:
            log = os.path.join(PAPER, "ahv13_paper.log")
            print("pdflatex failed on run %d" % run)
            if os.path.exists(log):
                txt = open(log, encoding="utf-8", errors="replace").read()
                tail = txt[-4000:]
                print("\n".join(
                    l for l in tail.splitlines()
                    if l.startswith("!") or "Error" in l or "l." in l or
                    "LaTeX Warning" in l)[-3000:])
            return res.returncode
    # An overfull hbox is text that sticks out into the margin, and until this was
    # added the build said nothing about it: the English edition carried eight of
    # them, the worst 16.7 pt, in three tables whose headers are longer than their
    # columns. Printing the count does not change the PDF; it stops the defect from
    # being invisible.
    log = os.path.join(PAPER, "ahv13_paper.log")
    if os.path.exists(log):
        txt = open(log, encoding="utf-8", errors="replace").read()
        overfull = [l for l in txt.splitlines() if l.startswith("Overfull \\hbox")]
        if overfull:
            worst = 0.0
            for line in overfull:
                m = re.search(r"\(([0-9.]+)pt too wide\)", line)
                if m:
                    worst = max(worst, float(m.group(1)))
            print("overfull hboxes: %d (worst %.1fpt) -- these print into the margin"
                  % (len(overfull), worst))
    if not keep:
        for ext in (".aux", ".log", ".out"):
            p = os.path.join(PAPER, "ahv13_paper" + ext)
            if os.path.exists(p):
                os.remove(p)
    return 0


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--keep", action="store_true")
    args = ap.parse_args()

    if not os.path.exists(MD):
        print("source not found:", MD)
        return 2

    # The prose and out/tables.json must agree before anything is typeset. The check is
    # cheap and it is the only thing standing between a stale headline and a published PDF.
    check = os.path.join(HERE, "check_consistency.py")
    if os.path.exists(check):
        print("checking headline consistency ...")
        rc = subprocess.call([sys.executable, check, "--quiet"])
        if rc != 0:
            print("build aborted: the paper and out/tables.json disagree "
                  "(run code/check_consistency.py for the table)")
            return 3

    tex = build_tex()
    with open(TEX, "w", encoding="utf-8", newline="\n") as f:
        f.write(tex)
    print("wrote %s (%d lines, %d chars)" % (TEX, tex.count("\n"), len(tex)))
    rc = compile_pdf(keep=args.keep)
    if rc == 0:
        size = os.path.getsize(PDF)
        pages = count_pages(PDF)
        print("wrote %s (%d pages, %.0f kB)" % (PDF, pages, size / 1024))
    return rc


def count_pages(pdf: str) -> int:
    try:
        with open(pdf, "rb") as f:
            data = f.read()
        return len(re.findall(rb"/Type\s*/Page[^s]", data))
    except Exception:
        return -1


if __name__ == "__main__":
    sys.exit(main())
