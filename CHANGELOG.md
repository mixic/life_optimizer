# Changelog

*What changed, when, and why. Written from the commit history rather than from memory, and grouped
by the thing a reader would care about rather than by the order the commits landed.*

The project does not issue numbered releases. Dates are the date of the change.

---

## Unreleased — 2026-12-02 — post-review consolidation of the ten essays

The ten essays and papers named in the external review are now three thematic guides under
`docs/`, with a shared foundations file and a redirect map. The change ledger — every fix,
where it lives, and the test that pins it — is
[`documents/REVIEW_FIX_LEDGER.md`](documents/REVIEW_FIX_LEDGER.md).

### Structure

- **`docs/FOUNDATIONS.md`** defines the three epistemic labels (`[Measured]`, `[Model]`,
  `[Normative/Assumed]`), maps them to the code's `Provenance` enum, and gives the canonical
  definition of the concepts that were previously re-explained in four places: technofeudalism
  and cloud rent, the fourth class, Jevons's rebound, the Pareto-inferior equilibrium, the
  security dilemma, and the credibility stock.
- **`docs/01_LIFE_AND_RETIREMENT.md`**, **`docs/02_AI_ENGINEERING.md`** and
  **`docs/03_GEOPOLITICS_AND_INFORMATION.md`** carry the ten documents as chapters: every
  table, proof and caveat retained, headings demoted one level, links retargeted, section
  numbers still chapter-local. The build verified 197/197 headings and 459/459 long paragraphs
  against the originals.
- **The ten legacy paths are redirect stubs**, so nothing that linked to them is broken.
  **`documents/INDEX.md`** maps every legacy path to its chapter and lists the documents that
  were deliberately not consolidated.

### Model

- **The extraction model now has five stated laws of motion** (documented and tested):
  governance drifts, the wage index is capped by governance and clamped, conflict memory
  decays, nationalism adopts and unwinds against that memory, and local value capture adjusts
  partially towards its target. The wage ceiling and the memory are what stop three regions
  pinning at 1.000 and nationalism saturating.
- Re-run at 10,000 paths × 40 years, seed 2026_1130: Frontier Lewis probability 15.6% against
  25.3% with damping off; nationalism at the horizon 24.2 / 39.5 / 54.3 / 83.0 per cent;
  final wages 0.911–0.930 (West) to 0.212–0.601 (Frontier). The chapter's earlier
  factor-of-twelve claim is explicitly withdrawn.

### Editorial

- **First person removed** from all ten documents, with every source-access caveat preserved
  in the impersonal voice rather than dropped.
- **Six broken figure links** fixed (`documents/` has no `figures/`), two stale CLI examples
  corrected (`pension` requires `--retirement-needs`; `--glide-path` does not exist; and the
  early-retirement command was missing the value for `--married`).
- **77 code and README references** retargeted from `documents/X.md` to the guide and chapter
  that now carry the text.

---

## Unreleased — 2026-12-02 — mathematical and statutory hardening

Mathematical and statutory hardening across `INFORMATION_WARFARE.md`,
`ECONOMIC_SCENARIOS.md` and `EARLY_RETIREMENT.md`. The full delta, with the test that pins
each item and the caveat that survives it, is in
[`documents/MATHEMATICAL_HARDENING_CHANGELOG.md`](documents/MATHEMATICAL_HARDENING_CHANGELOG.md).

### Correctness

- **A duplicate equation number (24)** in `INFORMATION_WARFARE.md` — the expected instalment
  damage and the private return to lying shared it. Renumbered to (25) and (26).
- **Theorem 6's corner case was backwards.** Above the critical time cost the optimum is
  `T → 0` (one concentrated claim), not `T → ∞`; the boundary case is a tangency at `z = 2`,
  not an interior extremum. The document's own proof contradicted its statement.
- **The four-state Markov chain's quoted stationary distribution was wrong.** The matrix in
  `ECONOMIC_SCENARIOS.md` implies `[0.1644, 0.5963, 0.1796, 0.0598]`, not `[0.19, 0.62,
  0.14, 0.05]`. `stationary_distribution` now solves `π = πP` exactly (residual `1.1e-16`),
  and the document reports the calibration target and the solved frequency side by side.
- **`src/economic_regimes.rs` used a different matrix** from the one the document specifies;
  it now uses the document's.
- **AHVG Art. 10 bridge contributions were computed and never charged**, so every early
  retirement was cheaper than the plan it was describing. They are charged now.
- **AHVG Art. 40a Abs. 3's 40% low-income relief was stated and never applied.** Applied.
- **The second pillar was one tier**, so the statutory 6.8% was applied to salary above the
  mandatory ceiling. Mandatory and extra-mandatory capital are now separate, and the annuity
  is the shadow calculation `max(capital · applied, mandatory · 6.8%)`.
- **Part-time BVG contributions were multiplied by the employment fraction twice.**
- **Real and nominal CHF were mixed**: the nominal return is now constructed as
  `(1 + r)(1 + π)` including the cross term, real contributions are indexed, the adequacy
  check compares real with real, and §1.4 of `ECONOMIC_SCENARIOS.md` states the convention.
- **The pension-loss formula divided by the adequacy floor** rather than the baseline and
  changed sign between the text and the tables. One convention now: loss is positive when
  the stress scenario is worse.
- **`--conversion-rate` was mapped onto the statutory parameter**, so the CLI printed the
  fund's applied rate and the statutory floor swapped. It now sets the applied rate.

### Verification

- `multipolar_sim`'s information module: 21 tests, six of them new — the `r ≤ κ` coupling
  domain, the interior-vs-floor reversion target, irreducibility, the ring radius at `n ≥ 3`
  and `n = 2`, the instalment tangency and corner, and the credibility clip.
- `economic_regimes`: 7 new tests, including the exact stationary residual and the
  deflation identities.
- `early_retirement`: 33 integration tests, nine of them new — bridge contributions charged,
  the low-income relief, the BVG tiers and shadow calculation, the part-time double count,
  the three-step cap (with a brute-force check), same-year aggregation, the 3a window, and
  the `terminal_wealth_weight` sign.
- `tools/plot_information_warfare.py --verify` checks the ring radius, the tangency and the
  corner direction numerically before it draws anything.

---

## Unreleased — 2026-10-18

A response to an external review of the repository. The review was audited first, in
`CRITIQUE_RESPONSE.md`, because it reads as a list of equals and is not one. Every item below is
answered in that document.

### Correctness

- **BVG contributions were levied on gross salary.** The statutory base is
  `min(salary, upper limit) − coordination deduction`, and nothing at all below the entry threshold
  (BVG Art. 2 Abs. 1, Art. 8 Abs. 1; BVV 2 Art. 5). Contributions were 46% too high and projected
  retirement income 20% too high, in every case the tool had ever reported. Found while writing the
  `--verbose` block that was meant to make those assumptions visible.
- **The BVG upper-limit cap was missing** from `early_retirement.rs`, which documented it and never
  applied it.
- **The team externality is now modelled.** `--team-size`, `--redistribution` and
  `--externality-weight` compute the hours a reduction moves onto colleagues; every reduction result
  carries a warning; a reduction with no team parameters is reported as *not modelled* rather than
  as having no effect. Before this, the tool preferred a schedule that pushes work onto other people
  over one that genuinely produces less.

### Decision support

- **Retirement needs are an input.** `--retirement-needs`, `--retirement-needs-percent` and an
  interactive prompt set the figure; the report shows a 60/75/90 range and the level at which the
  plan stops working.
- **The margin is reported, not just the leader.** The top three feasible options print with their
  margins, and a margin inside a declared 2% band is called a tie rather than a win.
- **A robustness block** re-runs the search with each declared preference halved and doubled. It
  reports an optimum sitting at the edge of the search range as uninformative rather than stable.
- **`--verbose`** prints the pension assumptions: conversion rate with its override flag, the
  contribution base with its statutory citation, the age-banded schedule, and the market
  assumptions.
- **`--ai-scenario sceptical|neutral|optimistic`** sets the five AI coefficients together, anchored
  to the published range in `AI_AS_CATALYST.md` §4. An unknown name is refused, not defaulted.

### Documentation and credibility

- `VALIDATION.md` — what has been checked against an outside source, what has not, and the measured
  discrepancies. Records that twenty-three of twenty-six cantons have no external reference point.
- `CRITIQUE_RESPONSE.md` — the review, claim by claim, with the file and line that settles each.
- `tests/validation.rs` — shape checks on the tax engine and a Monte Carlo convergence check, which
  did not exist.
- `tests/bvg_contribution_base.rs` — the contribution base, entry threshold and cap, including the
  test that would have caught the defect above.
- The interactive mode is documented with a transcript of a real session.
- CI status badge; the clone URL in the install instructions corrected from a placeholder.
- Design philosophy rewritten positively; the GPL rationale now says what the licence is meant to
  prevent.

---

## 2026-10-05 — the psychological and workflow layers

- `THE_PSYCHOLOGICAL_LAYER.md` and the `human_capacity` crate: assistance solved for rather than
  chosen, a deskilling threshold, a defect floor, and a paired Monte Carlo over 2,000 people.
- `OPTIMIZING_FOR_WHAT.md` and the `knowledge_work` crate: the JIT transplant, the load identity,
  two thresholds (commitment at 0.888, stability at 0.839), a nine-proposition certificate, and a
  direction framework that reports its own indeterminacy.
- `VERIFYING_THE_CLAIMS.md`: two passages checked claim by claim against the sources and the models.
- Two defects found by running rather than by reading: a utilisation computed eight times too small,
  and a cohort that collapsed to a single point.

## 2026-10-04 — early retirement

- `EARLY_RETIREMENT.md`, `src/early_retirement.rs`, `src/simplex.rs`, and `tests/early_retirement.rs`:
  the withdrawal allocation as a linear program, its dual, a 10,000-path risk sweep, and the
  education-contribution question priced but deliberately not ranked.
- `THE_RECIPROCITY_OF_THE_EDUCATED.md`: what a publicly funded qualification obliges its holder to
  return.
- Four defects found by the run: a withdrawal applied after the pot was empty, a retirement age
  subtracted from a horizon already in retirement years, an allocation that ignored *when* the money
  was needed, and an AHV pension penalised twice.

## 2026-09-22 — strategy, spoilers and information

- `STRATEGY_COMPARISON.md`, `THIRD_PARTY_SPOILER.md` and `INFORMATION_WARFARE.md`, with their
  modules and figures: two strategies priced on one budget and one clock, conflict as a failed
  equilibrium, and legitimation as a production function whose capital is credibility.

## Earlier

- The optimiser itself: the tax engine, the cantonal schedules and Steuerfuss data, the utility
  function, the Monte Carlo pension projection, and the multi-crate split that keeps illustrative
  simulator figures out of the reported tax numbers.
- `AI_AS_CATALYST.md`: the published evidence on AI-assisted software work, and what it implies for
  validating delivered quality.

---

## How to read this file

An entry that says a defect was found also says what found it, because the second half is the useful
part. The pattern in this repository is that running the tool finds more than reading it does: the
BVG error above survived 458 passing tests and was found by writing the document that asked what the
assumptions were.
