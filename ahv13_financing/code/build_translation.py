"""
Build a translated edition of the AHV13 paper.

The English edition is typeset with pdfLaTeX + babel(english).  A translation
cannot take that route: `ngerman.ldf` and the Serbian language definition are
not installed, and MiKTeX tries to fetch them over the network, which hangs the
build.  So the translated editions use XeLaTeX + fontspec + a system font, and
they give up Babel entirely.  The cost of dropping Babel is the loss of the
language's hyphenation patterns; the mitigation is a larger `emergencystretch`
(see `PREAMBLE`), and the build reports how many overfull boxes remain rather
than letting them pass unmentioned.

The *conversion* of Markdown to LaTeX is not reimplemented here.  It is imported
from `build_paper.py`, so a translated edition is typeset by exactly the code
that typesets the English one -- the same table numbering, the same figure
ordering, the same proposition counters, the same stashing of inline
mathematics.  Two converters would eventually disagree; one cannot.

The one thing that has to be restated per language is the *printed* label.  The
translated Markdown deliberately keeps the English structural tokens that the
converter matches on (`## Abstract`, `## References`, `**Keywords:**`,
`**Table 3.**`, `**Figure 4.**`, `**Proposition 1 (...)**`, `*Proof sketch.*`,
`![Figure 9](...)`, and body references of the form `Figure 9`), because those
tokens are matched and stripped and never printed.  What *is* printed is renamed
by `LANGS[...]["subs"]` below, which rewrites the LaTeX after conversion.  The
rule for the translator is therefore simple: translate every word a reader will
see, and leave the structural markers alone.

Usage:
    py -3 code/build_translation.py --lang de
    py -3 code/build_translation.py --all
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TRANSLATIONS = os.path.join(ROOT, "paper", "translations")

sys.path.insert(0, HERE)
import build_paper as bp  # noqa: E402  (needs HERE on sys.path first)


# ------------------------------------------------------------------------------
# 1. Per-language tables
# ------------------------------------------------------------------------------
# `preamble` sets the names LaTeX prints from a macro rather than from a literal.
# `subs` rewrites literals in the converted body.  Every substitution must fire:
# a rename that silently stops matching becomes a build failure here instead of
# an English word on page 40 of the German edition.
LANGS = {
    "de": {
        "name": "Deutsch",
        "mainfont": "Times New Roman",
        "theorems": (r"\newtheorem{proposition}{Proposition}",
                     r"\newtheorem{corollary}{Korollar}"),
        "preamble": r"""
\renewcommand{\figurename}{Abbildung}
\renewcommand{\tablename}{Tabelle}
\renewcommand{\refname}{Literaturverzeichnis}
\renewcommand{\abstractname}{Zusammenfassung}
\renewcommand{\appendixname}{Anhang}
\renewcommand{\contentsname}{Inhalt}
\renewcommand{\proofname}{Beweis}
""",
        "subs": [
            # (pattern, replacement, required only if this appears in the TeX)
            (r"\\textbf\{Keywords:\}", r"\\textbf{Schlüsselwörter:}", None),
            (r"Figure~\\ref", r"Abbildung~\\ref", r"\ref{fig:"),
            (r"\\begin\{proof\}\[Proof sketch\]", r"\\begin{proof}[Beweisskizze]",
             r"\begin{proof}"),
        ],
        "pdf_subject": "Generationenbilanzierung und überlappende Generationen",
        "pdf_keywords": "AHV, Umlageverfahren, Generationenbilanz, Steuerinzidenz, "
                        "Automatisierung, Mineralölsteuer, Schweiz",
    },
    "sr": {
        "name": "српски",
        "mainfont": "Times New Roman",
        "theorems": (r"\newtheorem{proposition}{Тврдња}",
                     r"\newtheorem{corollary}{Последица}"),
        "preamble": r"""
\renewcommand{\figurename}{Слика}
\renewcommand{\tablename}{Табела}
\renewcommand{\refname}{Литература}
\renewcommand{\abstractname}{Сажетак}
\renewcommand{\appendixname}{Прилог}
\renewcommand{\contentsname}{Садржај}
\renewcommand{\proofname}{Доказ}
""",
        "subs": [
            # (pattern, replacement, required only if this appears in the TeX)
            (r"\\textbf\{Keywords:\}", r"\\textbf{Кључне речи:}", None),
            (r"Figure~\\ref", r"Слика~\\ref", r"\ref{fig:"),
            (r"\\begin\{proof\}\[Proof sketch\]", r"\\begin{proof}[Скица доказа]",
             r"\begin{proof}"),
        ],
        "pdf_subject": "Генерацијско рачуноводство и преклапајуће генерације",
        "pdf_keywords": "AHV, расподелни систем, генерацијско рачуноводство, "
                        "инциденција пореза, аутоматизација, порез на минерална уља, "
                        "Швајцарска",
    },
}


# ------------------------------------------------------------------------------
# 2. Preamble for a translated edition
# ------------------------------------------------------------------------------
# Every literal percent sign is doubled, because this template is applied with
# %-formatting.
PREAMBLE = r"""\documentclass[11pt,a4paper]{article}

%% XeLaTeX finds the system font by name; fontspec also makes the source UTF-8 by
%% construction, so neither inputenc nor fontenc has anything left to do.
\usepackage{fontspec}
\setmainfont{%(mainfont)s}
\usepackage[left=2.4cm,right=2.4cm,top=2.5cm,bottom=2.6cm]{geometry}
\usepackage{amsmath,amssymb,amsthm}
\usepackage{booktabs,tabularx,array}
\usepackage{graphicx}
\usepackage{caption}
\usepackage{xcolor}
\usepackage{hyperref}

\captionsetup{font=small,labelfont=bf,justification=justified,
  singlelinecheck=false,skip=6pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0.55em}
\renewcommand{\arraystretch}{1.12}
%% No hyphenation patterns are available for this language offline.  A generous
%% emergencystretch lets TeX stretch a line rather than overrun the margin; that
%% is not hyphenation, and long compounds will occasionally still project.
\setlength{\emergencystretch}{4em}
\tolerance=1800
\hyphenpenalty=200

%% Headings are set ragged-right.  Without hyphenation a long German or Serbian
%% heading has no break points, so a justified heading stretches the word spaces
%% until it reads as spaced-out letters -- visible in the Serbian section titles
%% before this was added.  Ragged-right headings cannot stretch.  Every literal
%% percent sign is doubled here because the template is applied with %% formatting.
\makeatletter
\renewcommand\section{\@startsection{section}{1}{\z@}%%
  {-3.5ex \@plus -1ex \@minus -.2ex}%%
  {2.3ex \@plus.2ex}%%
  {\normalfont\Large\bfseries\raggedright}}
\renewcommand\subsection{\@startsection{subsection}{2}{\z@}%%
  {-3.25ex \@plus -1ex \@minus -.2ex}%%
  {1.5ex \@plus .2ex}%%
  {\normalfont\large\bfseries\raggedright}}
\renewcommand\subsubsection{\@startsection{subsubsection}{3}{\z@}%%
  {-3.25ex \@plus -1ex \@minus -.2ex}%%
  {1.5ex \@plus .2ex}%%
  {\normalfont\normalsize\bfseries\raggedright}}
\makeatother

%(theorems)s
\renewcommand{\theproposition}{\arabic{proposition}}
\renewcommand{\thecorollary}{\arabic{corollary}}

%(preamble)s

\hypersetup{
  colorlinks=true,
  linkcolor=black,
  citecolor=blue!45!black,
  urlcolor=blue!45!black,
  pdftitle={%(pdftitle)s},
  pdfsubject={%(subject)s},
  pdfkeywords={%(keywords)s},
  pdflang={%(pdflang)s}
}

\newcommand{\thesisnote}[1]{\begin{quote}\small\itshape #1\end{quote}}

\begin{document}
"""


# ------------------------------------------------------------------------------
# 3. Front matter
# ------------------------------------------------------------------------------
def parse_front_matter(lines: list[str]) -> dict[str, str]:
    """Read the title block from the Markdown instead of restating it in Python.

    The English build hard-codes its title in `build_paper.TITLE`, which is why
    the title and the abstract cannot drift apart.  A translation has no such
    constant, and inventing one would put the title in two places, so the
    translated Markdown is the only source for title, subtitle and author line.
    """
    i = 0
    n = len(lines)
    while i < n and not lines[i].startswith("# "):
        i += 1
    if i >= n:
        raise SystemExit("translation has no level-1 heading (the title)")
    title = lines[i][2:].strip()
    i += 1
    subtitle = ""
    author = ""
    while i < n:
        s = lines[i].strip()
        if not s:
            i += 1
            continue
        if s.startswith("### ") and not subtitle:
            subtitle = s[4:].strip()
        elif s.startswith("**Milan Nikolic") and not author:
            author = s
        else:
            break
        i += 1
    if not title:
        raise SystemExit("translation has an empty title")
    if not author:
        raise SystemExit(
            "translation has no author line starting with **Milan Nikolic")

    parts = [part.strip() for part in author.split("·")]
    name = bp.inline(parts[0].replace("*", ""))
    role = bp.inline(parts[1]) if len(parts) > 1 else ""
    date = bp.inline(parts[3]) if len(parts) > 3 else ""
    return {"title": title, "subtitle": subtitle, "name": name,
            "role": role, "date": date}


# Percent signs are doubled here too, for the same reason as in PREAMBLE.
TITLE = r"""
\title{%%
  \vspace{-2.2em}
  {\LARGE\bfseries %(title)s}\\[0.45em]
  {\large %(subtitle)s}\\[0.4em]
}
\author{%%
  %(name)s\\[0.25em]
  {\normalsize %(role)s}\\[0.15em]
  {\normalsize\texttt{m\_nikolic@yahoo.com}}
}
\date{\small %(date)s}
\maketitle
"""


# ------------------------------------------------------------------------------
# 4. Convert
# ------------------------------------------------------------------------------
def reset_converter_state() -> None:
    """Clear the counters `build_paper.convert` carries across calls.

    They are module-level on purpose -- one paper, one build.  Building two
    languages in one process would otherwise continue Table 12 in German where
    the Serbian edition stopped.
    """
    bp.TH_COUNTER["proposition"] = 0
    bp.TH_COUNTER["corollary"] = 0
    bp.EQ_COUNTER[0] = 0
    bp.TABLE_COUNTER[0] = 0
    bp.FIG_ORDER.clear()


def install_figure_check() -> None:
    """Skip the figure-order check while a translation is still partial.

    `check_figure_order` refuses a document that contains no figures, which is
    correct for the finished paper and wrong for a translated edition in
    progress: the front matter legitimately has none.  As soon as one figure
    appears the original check runs again, unchanged, over the translated file.
    """
    original = bp.check_figure_order

    def guarded(lines: list[str], md_path: str) -> None:
        if not any("![Figure" in line for line in lines):
            return
        original(lines, md_path)

    bp.check_figure_order = guarded


def install_figure_path() -> None:
    """Point \\includegraphics at the shared figure directory.

    `build_paper.figure_env` hard-codes "../figures/", which is correct when the
    .tex sits in paper/ and wrong when it sits in paper/translations/<lang>/.  The
    figures themselves are language-neutral -- a chart of CHF billions is the same
    chart in every edition -- so the translations do not carry copies of them.
    """
    original = bp.figure_env

    def relocated(key: str, caption: str) -> str:
        # The figures live in ahv13_financing/figures/.  The English build writes
        # its .tex into paper/, so it needs one level up; the translations write
        # into paper/translations/<lang>/, two levels deeper, so three.
        return original(key, caption).replace("../figures/", "../../../figures/")

    bp.figure_env = relocated


def install_table_width() -> None:
    """Give six-column tables a layout their translated cells can fit in.

    `build_paper.table_env` has a dedicated spec for six-column tables -- the
    comparative matrix -- with fixed columns of 1.6, 1.9, 2.05 and 1.15 cm.  The
    1.15 cm "Efficiency" column cannot hold a translated cell: the German
    "0,037 (Opportunitätskosten nicht bepreist)" and the Serbian
    "0,037 (опортунитетни трошак није процењен)" both overflow it, and no number
    of soft hyphens rescues a 20-letter word in a 1.15 cm box.

    The English edition has the same defect -- it is one of the three tables
    behind the eight overfull boxes that `build_paper.py` now reports -- but the
    English layout is frozen, so the change is made here, for the translations
    only.  Everything else is delegated to the shared converter; only the
    tabularx column specification is rewritten.
    """
    original = bp.table_env

    def widened(rows: list[list[str]], caption: str) -> str:
        if len(max(rows, key=len)) != 6:
            return original(rows, caption)
        tex = original(rows, caption)
        first = min(3.0, max(1.6, 0.17 * max(len(r[0]) for r in rows)))
        spec = (r"\begin{tabularx}{\textwidth}{@{}>{\raggedright\arraybackslash}"
                r"p{%.2fcm}*{5}{>{\raggedright\arraybackslash}X}@{}}" % first)
        tex, count = re.subn(
            r"\\begin\{tabularx\}\{\\textwidth\}\{.*\}", lambda _m: spec, tex)
        if count != 1:
            raise SystemExit(
                "six-column table: expected one tabularx spec, rewrote %d" % count)
        return tex

    bp.table_env = widened


def apply_labels(tex: str, lang: str) -> str:
    """Rename the printed labels, and refuse to do so silently.

    A substitution whose construct is present in the document must fire, or the
    build fails here rather than shipping an English word on a translated page.
    A substitution whose construct is absent (a front matter with no figures, a
    translated edition whose appendices have not been written yet) is simply not
    applicable, and requiring it would make a partial translation unbuildable.
    """
    missing = []
    for pattern, replacement, requires in LANGS[lang]["subs"]:
        applies = requires is None or requires in tex
        tex, count = re.subn(pattern, replacement, tex)
        if applies and count == 0:
            missing.append(pattern)
    if missing:
        raise SystemExit(
            "label rewrite(s) never matched in the %s edition: %s"
            % (lang, ", ".join(missing)))
    return tex


def build_tex(lang: str) -> tuple[str, str]:
    """Write and return (tex_path, tex_text) for one language."""
    directory = os.path.join(TRANSLATIONS, lang)
    md_path = os.path.join(directory, "ahv13_paper.md")
    if not os.path.exists(md_path):
        raise SystemExit("translation source not found: %s" % md_path)

    with open(md_path, encoding="utf-8") as handle:
        raw = handle.read()
    front = parse_front_matter(raw.split("\n"))

    reset_converter_state()
    abstract, body = bp.convert(md_path)

    theorem_a, theorem_b = LANGS[lang]["theorems"]
    head = PREAMBLE % {
        "mainfont": LANGS[lang]["mainfont"],
        "theorems": theorem_a + "\n" + theorem_b,
        "preamble": LANGS[lang]["preamble"].strip(),
        "pdftitle": bp.esc(re.sub(r"\*+", "", front["title"])),
        "subject": bp.esc(LANGS[lang]["pdf_subject"]),
        "keywords": bp.esc(LANGS[lang]["pdf_keywords"]),
        "pdflang": lang,
    }
    title = TITLE % {
        "title": bp.inline(front["title"]),
        "subtitle": bp.inline(front["subtitle"]),
        "name": front["name"],
        "role": front["role"],
        "date": front["date"],
    }

    parts = [head, title]
    if abstract.strip():
        parts.append(r"\begin{abstract}")
        parts.append(abstract.strip())
        parts.append(r"\end{abstract}")
    parts.append(r"\vspace{0.6em}")
    parts.append(body)
    # The bibliography is shared: the references are the same works under the
    # same names in every edition, and a translated citation title would cite a
    # work that does not exist.  Only its heading follows the language, which the
    # preamble already renames.
    parts.append(bp.BIB)
    parts.append(r"\end{document}")
    tex = apply_labels("\n\n".join(parts) + "\n", lang)

    tex_path = os.path.join(directory, "ahv13_paper.tex")
    with open(tex_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(tex)
    return tex_path, tex


# ------------------------------------------------------------------------------
# 5. Compile
# ------------------------------------------------------------------------------
def xelatex() -> str:
    found = shutil.which("xelatex")
    if found:
        return found
    fallback = os.path.join(
        os.environ.get("LOCALAPPDATA", ""), "Programs", "MiKTeX", "miktex",
        "bin", "x64", "xelatex.exe")
    if os.path.exists(fallback):
        return fallback
    raise SystemExit("xelatex not found on PATH or in the MiKTeX install directory")


def overfull(directory: str, log_text: str) -> tuple[int, float]:
    """Count overfull hboxes and record the worst one, in points."""
    count = 0
    worst = 0.0
    for line in log_text.splitlines():
        if line.startswith("Overfull \\hbox"):
            count += 1
            match = re.search(r"\(([0-9.]+)pt too wide\)", line)
            if match:
                worst = max(worst, float(match.group(1)))
    return (count, worst)


def compile_pdf(directory: str, keep: bool = False) -> tuple[int, int, int, float]:
    """Run xelatex twice.

    Returns (exit code, pages, overfull count, worst overfull).  The page count is
    read from the log rather than from the PDF: XeTeX compresses the page objects
    into object streams, so the English build's regex for `/Type /Page` finds
    nothing and reports zero pages for a document that has three.
    """
    binary = xelatex()
    cmd = [binary, "-interaction=nonstopmode", "-halt-on-error",
           "-file-line-error", "ahv13_paper.tex"]
    log_path = os.path.join(directory, "ahv13_paper.log")
    for run in (1, 2):
        result = subprocess.run(cmd, cwd=directory, capture_output=True,
                                text=True, errors="replace")
        if result.returncode != 0:
            print("xelatex failed on run %d (exit %d)"
                  % (run, result.returncode))
            if os.path.exists(log_path):
                text = open(log_path, encoding="utf-8", errors="replace").read()
                print("\n".join(
                    line for line in text[-6000:].splitlines()
                    if line.startswith("!") or "Error" in line
                    or line.startswith("l.") or "Warning" in line)[-4000:])
            else:
                print(result.stdout[-3000:])
            return (result.returncode, -1, -1, 0.0)

    pages = -1
    count, worst = (0, 0.0)
    if os.path.exists(log_path):
        log_text = open(log_path, encoding="utf-8", errors="replace").read()
        match = re.search(r"Output written on .*?\((\d+) pages?", log_text)
        if match:
            pages = int(match.group(1))
        count, worst = overfull(directory, log_text)
    if not keep:
        for extension in (".aux", ".log", ".out", ".toc"):
            path = os.path.join(directory, "ahv13_paper" + extension)
            if os.path.exists(path):
                os.remove(path)
    return (0, pages, count, worst)


# ------------------------------------------------------------------------------
# 6. Entry point
# ------------------------------------------------------------------------------
def build(lang: str, keep: bool = False) -> int:
    directory = os.path.join(TRANSLATIONS, lang)
    tex_path, tex = build_tex(lang)
    print("[%s] wrote %s (%d chars)"
          % (lang, os.path.relpath(tex_path, ROOT), len(tex)))
    code, pages, boxes, worst = compile_pdf(directory, keep=keep)
    if code != 0:
        return code
    pdf = os.path.join(directory, "ahv13_paper.pdf")
    print("[%s] wrote %s (%d pages, %.0f kB); overfull hboxes: %d (worst %.1fpt)"
          % (lang, os.path.relpath(pdf, ROOT), pages,
             os.path.getsize(pdf) / 1024, boxes, worst))
    return 0


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    parser = argparse.ArgumentParser()
    parser.add_argument("--lang", choices=sorted(LANGS), action="append")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--keep", action="store_true")
    args = parser.parse_args()

    langs = sorted(LANGS) if args.all else (args.lang or [])
    if not langs:
        parser.error("give --lang de|sr, or --all")

    install_figure_check()
    install_figure_path()
    install_table_width()
    worst = 0
    for lang in langs:
        worst = max(worst, build(lang, keep=args.keep))
    return worst


if __name__ == "__main__":
    sys.exit(main())
