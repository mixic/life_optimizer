# Translations of the AHV13 paper

Two translated editions of `paper/ahv13_paper.md` live here, one directory per
language:

| Directory | Language | Script |
|-----------|----------|--------|
| `de/`     | German   | Latin   |
| `sr/`     | Serbian  | Cyrillic (official script; a Latin transliteration is mechanical if it is wanted) |

Each directory holds `ahv13_paper.md` (the source), `ahv13_paper.tex` (generated)
and `ahv13_paper.pdf` (generated). **Only the `.md` is written by hand.** The
`.tex` and `.pdf` are rebuilt from it:

```
py -3 code/build_translation.py --all          # both languages
py -3 code/build_translation.py --lang de      # one language
py -3 code/build_translation.py --all --keep   # keep the .log, to read the boxes
```

The build runs from `ahv13_financing/` and needs `xelatex` on `PATH` (or in the
MiKTeX install directory). It does not touch the English edition, and the English
edition does not use it: `code/build_paper.py` remains a pdfLaTeX + babel build
and is unmodified.

## What is translated, and what is not

Translated: every word a reader sees — title, subtitle, abstract, section
headings, body prose, table and figure captions, keywords.

Not translated, and not to be translated:

- **Structural markers.** The converter in `code/build_paper.py` matches on, and
  strips, `## Abstract`, `## References`, `**Keywords:**`, `**JEL:**`,
  `**Table 3.**`, `**Figure 4.**`, `**Proposition 1 (…)**`, `*Proof sketch.*`,
  `![Figure 9](…)` and `Figure 9` in body references. These tokens are never
  printed; `code/build_translation.py` renames what *is* printed (`Tabelle`,
  `Abbildung`, `Слика`, `Кључне речи`, `Тврдња`, …). Translating a marker breaks
  the build rather than the page, which is the point — but it still wastes a
  cycle, so leave them alone.
- **Inline mathematics** (`$…$`), which is language-neutral.
- **Statute and instrument names and abbreviations**: `AHV`, `BVG`, `IV`, `EO`,
  `BV`, `DBG`, `BVV 2`, `AHVG`, and citations of the form `Art. 112 BV`. A
  translated statute name would name a statute that does not exist.
- **The bibliography.** The references are the same works under the same names in
  every edition; only the heading follows the language.
- **Canton codes, `§` cross-references, and every number.** A number in the
  translation that disagrees with the English paper is a defect, not a variant.

## Statements and proofs

Propositions and corollaries need three things from the translator, and getting
any of them wrong is caught by the build rather than by a reader:

1. The **marker word stays Latin**. `**Proposition 1 (…)` and `**Corollary 1 (…)`
   must be written with the Latin word, because that is what the converter matches;
   the word that is *printed* comes from `\newtheorem` and follows the language
   (`Proposition` / `Korollar` in German, `Тврдња` / `Последица` in Serbian). This
   is not a stylistic choice. On the first attempt the Serbian edition was given
   `**Тврдња 1 (постојање).**`, the converter did not recognise it as a
   proposition, and the build stopped with *"propositions are not numbered in
   order of appearance: expected proposition 1, found proposition 2"*.
2. The **parenthetical label is translated**, because it is printed: `(Existenz)`,
   `(Kalibrierung)`, `(постојање)`, `(калибрација)`. It is inserted raw into
   `\begin{proposition}[…]`, so it must not contain markdown.
3. The **proof marker stays `*Proof sketch.*`** in the Markdown, for the same
   reason as (1); `build_translation.py` renames the printed label to
   `Beweisskizze` / `Скица доказа`.

Cross-references in prose must use the *printed* name, not the marker:
`Korollar 1` in German and `Королар 1` in Serbian, never `Corollary 1`.

## Build guarantees

`code/build_translation.py` imports the converter rather than copying it, so the
table and figure counters, the equation counter, the proposition counter and the
figure-order check are the same code that typesets the English edition.

Two things are specific to the translations and are checked rather than assumed:

1. A label rewrite that stops matching fails the build. If a later edit to the
   converter changes what it emits, the build refuses instead of printing an
   English word on page 40 of the German edition.
2. The figure-order check is suspended *only* while the edition contains no
   figures, so a partial translation can be built. As soon as a figure appears,
   the original check runs over the translated file unchanged.

## Known limitations

- **No hyphenation.** `ngerman.ldf` and the Serbian language definition are not
  installed, and MiKTeX hangs trying to fetch them, so both editions drop Babel
  entirely and typeset with `fontspec` + Times New Roman. The mitigation is
  `\emergencystretch=4em`; the build prints the number of overfull boxes so the
  cost is visible rather than silent. Expect a few long German compounds to
  project into the margin.
- **Machine translation of a legal-economics paper is not a publication.** Both
  texts need review by a native speaker with the relevant legal and statistical
  vocabulary before they are circulated. The numbers, the structure and the
  argument are preserved; the register is not guaranteed.
- **Figure artwork is shared with the English edition, so its axis labels and
  legends are still in English.** The captions are translated (`Abbildung 1:`,
  `Слика 1:`) and the figures are the same sixteen PNGs, because a chart of CHF
  billions is the same chart in every edition. Translating the labels inside the
  charts means translating the label strings in `code/figures*.py` and generating
  a per-language figure directory; that is a separate job and it is not done.
  A reader of the German PDF therefore sees German prose around English charts.

## Status

| Section | German | Serbian |
|---------|--------|---------|
| Title, subtitle, author note | done | done |
| Abstract (12 paragraphs) | done | done |
| Keywords, JEL | done | done |
| §1 Introduction (incl. Table of instruments) | done | done |
| §2 Institutional and legal architecture | done | done |
| §3 The analytical framework (9 numbered equations) | done | done |
| §4 Calibration | done | done |
| §5.1–§5.4 (Figures 1–2, Tables 1–2) | done | done |
| §5.5–§5.8 (Figures 3–5, Tables 3–5) | done | done |
| §5.9–§5.11 (Figure 6, Tables 6–8) | done | done |
| §6.1–§6.5 (Propositions 1–3, Corollaries 1–4, Figure 7) | done | done |
| §6.6–§6.8 (Proposition 4, Corollary 5, Figure 8) | done | done |
| §7 Financing under a stochastic business cycle (Figures 9–11, Tables 9–10) | done | done |
| §8 Positive and normative analysis (Table 11) | done | done |
| §9.1–§9.2 The referendum condition and Proposition 5 (Table 12, Figure 12) | done | done |
| §9.3 Legal availability (Figures 13–14) | done | done |
| §10 Limitations of the quantitative framework (eleven items) | done | done |
| §11 Conclusions, and the political-sources note | done | done |
| References (heading only; the bibliography is shared) | done | done |
| Appendix A Equations (A1–A9) | done | done |
| Appendix B Calibration table, C Solution algorithm | done | done |
| Appendix D Generational accounts, E Discounting sensitivity (Table 13) | done | done |
| Appendix F Endogenous political ceilings (Table 14) | done | done |
| Appendix G Doctrinal assessment of the instruments | done | done |
| Appendix H Synthetic population (Table 15) | done | done |
| Appendix I The incidence of a shifted levy (Table 16) | done | done |
| Appendix J July 2026 baseline revision (Table 17) | done | done |
| Appendix K Hybrid frontier (Table 18, Figure 15) | done | done |
| Appendix L Pillars 2 and 3a (Tables 19–20) | done | done |
| Appendix M Net of avoidance (Tables 21–22, Figure 16) | done | done |
| Appendix N Municipality-level vote estimator (Tables 23–24) | done | done |
| Appendix O Automation channel by sector (Table 25) | done | done |

**The translation is complete.** German is 34,839 source-words' worth of text on
73 pages, Serbian 32,642 on 68; the English edition is 69 pages. Both report zero
overfull boxes.

## Final verification

Checked against the English source at the Markdown level, which is where a
translation can silently drop something, and at the PDF level, which is where it
can silently misnumber something:

| | English | German | Serbian |
|---|---|---|---|
| Level-2 headings (`##`) | 28 | 28 | 28 |
| Level-3 headings (`###`) | 56 | 56 | 56 |
| Level-4 headings (`####`) | 1 | 1 | 1 |
| Figure markers | 16 | 16 | 16 |
| Table captions | 25 | 25 | 25 |
| Numbered equations | 22 | 22 | 22 |
| Propositions | 5 | 5 | 5 |
| Corollaries | 5 | 5 | 5 |
| Proof sketches | 4 | 4 | 4 |
| Tables 1..25 in the PDF | 25 distinct | 25 | 25 |
| Figures 1..16 in the PDF | 16 distinct | 16 | 16 |
| Unresolved `??` | 0 | 0 | 0 |
| Overfull hboxes | 8 | 0 | 0 |

The last row is the only one where the translations are better than the English
edition, and it is not a virtue of translation: the English tables are laid out
with the converter's fixed-width specs and the translations rewrite two of them
(see below).

Word counts differ across the three editions, and should: German compounds and
Serbian case endings do not track English word boundaries. Inline mathematics
counts 342 in the English Markdown against 345 in each translation; the
difference is three English spans that wrap across a source line
(`$\partial \tau/\partial t` ending one line and `\le 0$` starting the next), which
the translations keep on one line. The spans themselves are identical.

**Every number was compared, not sampled.** Normalising the decimal separator and
the thousand separator away, the English body and the two translations each
contain **629 distinct numeric tokens**, and the translations contain **zero
numbers absent from the English** — nothing was invented. The residual
English-only surpluses are bare small integers, and they come from the same
line-wrapping artefact: an English maths span that breaks across a source line is
stripped by the comparison script in one edition and not the other. The reference
list is excluded from the comparison because it is deliberately not translated.

A character-level check over the German source found exactly one wrong letter: a
Cyrillic `о` (U+043E) inside the German word `Nettoertrag` in the Figure 16
caption, typed during the German/Serbian alternation. It is fixed, and the check
is the reason this is a statement rather than a hope. The Serbian edition contains
eight Latin-1 accented characters, all intentional: `ä`, `ö`, `ü` in the German
institutional names the Serbian edition quotes, and `÷` in the calibration tables.

**Both editions now have zero unresolved cross-references.** The three `??` that
sat in §5.11 from round 8 onwards pointed at Figure 15, which lives in appendix K;
with K translated they resolve to `Abbildung 15a` / `Слика 15a` and the count of
`??` in both PDFs is now zero. The warning below is kept because it describes what
a partial edition looks like, not because it still applies.

Some of the appendices carry tables without a caption in the English edition (B,
D, and the two in F), so they consume no table number; that is why Table 13 opens
appendix E and Table 14 sits in F.3, and the numbering matches the English
edition rather than being renumbered by the translation.

Table 15 is the largest table in the paper — thirty data rows in seven columns.
`build_paper.table_env` switches it to `\scriptsize` on its own because it has
more than twenty rows, and the rendered page was inspected: all thirty rows fit
one page and the long row labels (`Einzelperson (erwerbstätig)`) wrap inside their
column rather than overflowing it.

**Statute citations change form, deliberately.** The English edition writes
`Article 86 BV` in running prose and `Art. 86` only where it quotes the German
convention; the translations use `Art. 86` throughout, twenty-two times each,
because that is the citation form in German and Serbian legal writing. The
articles and the SR numbers are identical across the three editions — `Art. 3`,
`Art. 86`, `Art. 112`, `Art. 126`, `Art. 128`–`131`, `SR 101`,
`SR 725.116.2` — and this was checked by counting them in the three Markdown
sources, not by eye. A reviewer diffing the texts will see many more `Art.`
strings in the translations than in the English; that is the convention, not a
new citation.

**One defect of the English edition is reproduced rather than fixed.** In §9.3
the parenthetical after "M4 is the theoretically cleanest" is never closed before
"M7 is the politically more plausible", so the English sentence reads
"... faster than the liability. M7 is the politically more plausible) it spreads
the burden ...". The translations mirror the same misplacement so that the three
editions stay comparable, and the defect is recorded here for the author instead
of being quietly repaired. It is a defect of the source, not of the pipeline.

**A partial edition shows `??` where a cross-reference points into a section that
has not been translated yet.** §5.11 refers three times to Figure 15, which lives
in Appendix K, so both PDFs currently print `Abbildung ??` / `Слика ??` at those
three places. They resolve as soon as Appendix K is translated; the English
edition never shows them because it carries all sixteen figures. This is a
transient property of translating in order, not a defect in the pipeline.

## A defect this work found in the English edition

The English build had **eight overfull hboxes — the worst 16.7 pt — in three
tables**, and said nothing about it, because `compile_pdf` never looked at the
log. Full headers such as `Additional`, `Intergenerational` and `Equivalent`
stick out into the right margin of the printed PDF.

`code/build_paper.py` now prints the count after a successful compile:

```
overfull hboxes: 8 (worst 16.7pt) -- these print into the margin
```

That is a diagnostic only; the English PDF is byte-identical to what it was. The
underlying cause is the 7-column branch of `table_env`, which keys on whether the
first cell of any row is longer than five characters: when it is not, the table
is laid out as if it were Table 1, with five fixed-width columns of 0.9 to 1.5 cm.
Any 7-column table with a short first cell therefore gets columns far too narrow
for its headers. The translated editions avoid it by heading the first column
`Alter $R$` / `Старост $R$` rather than `$R$`, which flips the branch to the
`p{}` + `X` layout. Whether to fix the English tables the same way is a decision
about a frozen PDF, so it was not taken here.

## Typographic accommodations

These are recorded in `code/build_translation.py` and in the two Markdown files:

- **Headings are set ragged-right.** Without hyphenation a long heading has no
  break points, so a justified heading stretches its word spaces until it reads
  as spaced-out letters. Visible in the Serbian section titles before the fix.
- **Soft hyphens in a few table cells.** `Kapitaleinkommensabgabe`,
  `Finanztransaktionssteuer`, `Barwertlücke` and `Leistungskürzung` are long
  compounds that do not fit their columns; U+00AD gives TeX a break point, and
  the labels break at the hyphen. Invisible when the column is wide enough.
- **Two headers renamed for width.** Table 1's scale column is headed `Skala`
  rather than `Umfang` because `Umfang` is 4.3 pt too wide for a 1 cm column, and
  the `$R$` column of Table 5 is headed `Alter $R$` / `Старост $R$` to reach the
  layout branch described above.
- **Figure paths differ.** The English build writes into `paper/` and refers to
  `../figures/`; the translations write into `paper/translations/<lang>/` and
  refer to `../../../figures/`. The relabelling is done in
  `build_translation.install_figure_path`, not in the Markdown.
- **Six-column tables are re-laid-out.** `build_paper.table_env` has a dedicated
  spec for six-column tables with fixed columns of 1.6, 1.9, 2.05 and 1.15 cm.
  The 1.15 cm efficiency column cannot hold a translated cell — the German
  `0,037 (Opportunitätskosten nicht bepreist)` and the Serbian
  `0,037 (опортунитетни трошак није процењен)` both overflow it, and no number
  of soft hyphens rescues a 20-letter word in a 1.15 cm box.
  `build_translation.install_table_width` rewrites the tabularx spec for those
  tables to `p{w1}` plus five equal `X` columns, leaving every other table to
  the shared converter. This is the second deliberate divergence from the English
  layout, and it is also a third piece of evidence that the English tables are
  laid out badly: the English edition overflows the same column.
