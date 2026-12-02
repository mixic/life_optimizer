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

## Status

| Section | German | Serbian |
|---------|--------|---------|
| Title, subtitle, author note | done | done |
| Abstract (12 paragraphs) | done | done |
| Keywords, JEL | done | done |
| §1 Introduction (incl. Table of instruments) | done | done |
| §2 Institutional and legal architecture | done | done |
| §3 The analytical framework (9 numbered equations) | done | done |
| §4–§11 | pending | pending |
| References heading | pending | pending |
| Appendix A–O | pending | pending |

Current size: German 7,142 words / 15 pages, Serbian 6,813 words / 14 pages; both
report zero overfull boxes. The English source is 37,538 words of body text, so
roughly 30,500 words per language remain. Batches are translated in order, and
each batch is rebuilt and checked against the English source before the next one
starts.

Two typographic accommodations were needed once §3 arrived, both recorded in
`code/build_translation.py`:

- **Headings are set ragged-right.** Without hyphenation a long heading has no
  break points, so a justified heading stretches its word spaces until it reads
  as spaced-out letters. Visible in the Serbian section titles before the fix.
- **One soft hyphen in the German §3.4 table.** `Kapitaleinkommensabgabe` is 25
  letters and 2.6 pt too wide for its column; U+00AD between `Kapital` and
  `einkommens` gives TeX a break point, and the rendered label breaks as
  `Kapitaleinkommens-` / `abgabe`. It is the only hand-inserted break in the two
  editions, and it is invisible when the column is wide enough.
