<div align="center">

# Life Optimizer

**A Rust-based decision tool for the work-percentage question every Swiss employee eventually faces:
"Should I work 100%, 80%, or something else — and can I actually afford it, now and in retirement?"**

[![CI](https://github.com/mixic/life_optimizer/actions/workflows/ci.yml/badge.svg)](https://github.com/mixic/life_optimizer/actions/workflows/ci.yml)
[![Rust](https://img.shields.io/badge/rust-2021-orange.svg)](https://www.rust-lang.org)
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](#license)

**Every claim in this repository is recorded with its standing and the condition that would
overturn it — [the claim ledger](#how-to-read-a-claim-here).** It is the shortest honest description
of what the project is entitled to say, and the table to read first.

</div>

---

## The problem it models

The tool answers one decision problem: given a salary, an age, a canton and a stated
household budget, which work percentage in the 50–100% range maximises the objective
described below, and what does that choice cost in retirement security?

Four features of the problem make a gross-minus-tax calculation insufficient. Each is
modelled explicitly rather than assumed away:

1. **Taxation is progressive and canton-specific.** Net income does not fall in proportion
   to gross income, so the net cost of reducing a schedule depends on the income level and
   on the canton of residence. The model applies the federal tariff and the cantonal tariff
   scaled by that canton's Steuerfuss, over imported schedules covering 23 of the 26 cantons.
2. **The objective is not income.** Consumption, leisure, family time and health enter a
   utility function whose relative weights depend on life stage. The weights are a modelling
   choice rather than a measurement, and they are labelled as such wherever they appear.
3. **Pillar 2 accrual is path-dependent.** Contributions are levied on the coordinated
   salary — insured salary above the coordination deduction and capped at the upper limit —
   at an age-banded savings rate. A career at 80% and a career at 100% therefore diverge in
   accumulated capital, and the divergence is realised at retirement rather than during the
   working years.
4. **Retirement is a stochastic, multi-decade phase.** Returns are simulated across the
   horizon from the stated retirement age to the stated life expectancy — 25 years by
   default, age 65 to 90. Adequacy is therefore reported as a distribution including its
   downside, not as a single projected figure.

The model couples these components and searches for the work percentage that maximises the
stated objective, rather than optimising net income alone.

### Design philosophy

Every formula is written out, every input is either sourced from a published document or
labelled `Declared`, and each assumption is positioned so that its effect on the answer is
observable:

- quantities are named rather than embedded in unstated coefficients;
- trade-offs are expressed as formulas, not as weights selected behind an interface;
- every variable — tax, inflation, pension contributions, utility, health stress, regime
  dependence — is exposed, and those that cannot be measured are marked accordingly;
- the model reports what it cannot establish.

Two properties follow, and both are reported outputs rather than disclaimers:

**A range is reported where a point is not estimable.** Retirement needs are reported across
60/75/90 together with the level at which the plan stops working; a recommendation carries
its margin to the runner-up and a robustness block showing how far it moves when a declared
preference is moved; and an optimum that sits at the edge of the searched range is reported
as boundary-dependent rather than stable.

**The limits are documented, not asserted.** [`VALIDATION.md`](VALIDATION.md) records what has
been checked against an external source and what has not.
[`CRITIQUE_RESPONSE.md`](CRITIQUE_RESPONSE.md) records an external review of this repository
claim by claim, including the claims on which the review was wrong and the ones where it
identified a real defect.

The intended output is a number together with the conditions under which it fails.

**A second question, with its own model.** The same apparatus is applied to a question about
AI-assisted development: for a fixed body of code, does the authoring time that machine
generation saves survive the comprehension and maintenance cost of code the engineer did not
write? `comprehension_cost` estimates that net effect on cumulative engineering hours over a
36-month horizon.

**The result is an identification failure, and that is the finding.** The model's load-bearing
parameters are all `Declared` — invented, plausible in sign, and unmeasured by any source the
literature provides. The largest single contributor, at 35.2% of the outcome variance, is how much
longer it takes to *diagnose* a defect in code you did not write; next is how steeply that cost
rises as comprehension falls (19.4%), then how wide the comprehension gap is on arrival (14.3% for
human-authored code, 12.2% for AI-authored). No published anchor constrains any of them. The honest headline is therefore not a
number of hours but this sentence: **the conclusion is not identified by the available anchors.**
What the model delivers is the specification of the measurement that would settle the question,
and it does not exist yet.

For scale only, and to be read as an illustration of the model's behaviour rather than as a
finding: in the central cell the net effect is negative, reaching −247 hours by month 36. The
mechanism the original hypothesis proposed — faster decay of the mental model — accounts for
6.1% of the outcome variance once interactions are counted, and 39 of those 247 hours. The
dominant channels are diagnosis cost and review leakage, neither of which the hypothesis named.

Pre-registration, decision rule, variance decomposition and figures are in
[`AI_AUTHORING_AND_COMPREHENSION.md`](AI_AUTHORING_AND_COMPREHENSION.md).

---

## How to read a claim here

The repository's rule is that every parameter and every empirical claim carries one of four marks.
Outputs of the tool are neither — they are consequences of the marks, not claims about the world.
The three are used consistently across the documents so a reader can tell immediately what kind of
statement they are looking at:

| Mark | Means | Where it is enforced |
|---|---|---|
| **Sourced** | checked against an external document, which is cited, and the check is reproducible | `VALIDATION.md`, `SWISS_TAX_DATA.md`, the `tools/verify_*.py` derivations |
| **Declared** | invented. Plausible in sign, labelled at the point of use, never presented as a measurement | the `Provenance` enum in `comprehension_cost`, `SWISS_TAX_DATA.md` §7 |
| **Unverified** | relied upon, but the source needed to check it could not be obtained. Distinct from Declared: the problem is access, not invention | `VALIDATION.md` §5.4 |
| **Conjecture** | an argument, not a result, carrying a stated refutation | `documents/THE_BY_PRODUCT_THEORY.md` opens with its refutation before its claim |

Four marks, and nothing is claimed at a fifth level. There is no category for "widely believed" or
"obvious" — those are the two that turn a claim into a defect.

### The claims, their standing, and what would overturn them

The point of this table is that the most confident claims and the least supported ones should not be
the same claims. If they ever are, the repository has a defect, and the defect is the one a
scientific reader will find first.

| Claim | Standing | What would overturn it | Where it is argued |
|---|---|---|---|
| Cantonal and federal tax scales match the official ESTV workbooks | **Sourced** — 46 bracket ladders, 635 rows, zero mismatches | one ladder that disagrees with its workbook | `VALIDATION.md` §2a |
| The deduction tables match their rules and phase-out workbooks | **Sourced** — 617 rules, 22 scales, zero discrepancies | a rule or scale that disagrees with the export | `VALIDATION.md` §5.7 |
| BVG contributions are levied on the coordinated salary | **Sourced** — worked from the statute by hand, asserted as a test | a contrary reading of BVG Art. 8 / BVV 2 Art. 5 | `VALIDATION.md` §3, §5.5 |
| Bern's 24.73% top rate is correct | **Unverified** — no Bern workbook exists and the tariff PDF's rate column did not decode | the Stadt Bern tariff being read by anyone | `VALIDATION.md` §5.4 |
| Economic regime transitions reflect business-cycle frequency | **Unverified** — "calibrated loosely" to post-WWII frequency, with no series fitted to it | a fit against a named business-cycle dataset | `src/economic_regimes.rs` |
| The named pension-fund conversion rates are current fund practice | **Unverified** — published reference rates, not checked against any fund's statement | any fund's published `Umwandlungssatz` | `src/main.rs`, `PENSION_OPTIMIZATION.md` |
| The Bern table's 2024-to-2025 vintage drift is 0.271 pp | **Sourced** — computed from the Steuerfuss rows | a base-tariff change between the two years | `VALIDATION.md` §5.3 |
| Market presets bracket a plausible range | **Declared** — compared against a published fund study as a bound check only | evidence that the presets overstate a favourable year | `VALIDATION.md` §5.6 |
| AI authoring time is not recovered over a 36-month horizon | **Declared and band-conditional** — negative in 100% of a ±50% band, 79% of a ±100% band | a positive sign across most of the wider band | `AI_AUTHORING_AND_COMPREHENSION.md` §5.3 |
| The erosion is driven by the decay asymmetry | **Not supported** — 6.1% of total-order variance, seventh of sixteen | — the analysis already argues against it | `AI_AUTHORING_AND_COMPREHENSION.md` §2.4 |
| Generative review is the repair | **Necessary, not sufficient** — closing the whole gap recovers 70% of the loss and leaves the sign negative | a run in which full reconstruction breaks even | `AI_AUTHORING_AND_COMPREHENSION.md` §5.5 |
| The four AI models share one mechanism | **Conjecture** — one author, one epistemic stance, evidence is non-independent | no stock decay in organisations that both adopt AI heavily and review generatively | `documents/THE_BY_PRODUCT_THEORY.md` |
| The perception gap is recoverable from telemetry when one channel observes belief directly | **Declared and simulation-checked** — rank 2 with condition 1.8; rank 1 and no estimate from behaviour alone | a rank-1 design that nonetheless achieves nominal calibration | `PERCEPTION_GAP_OBSERVABILITY.md` §3–§4 |

### Why the market presets are Declared and not Unverified

The two marks are easy to blur, and the boundary is worth one paragraph because the whole value of
the distinction is that it is applied with judgement rather than mechanically.

**Declared means the number was constructed. Unverified means a number was relied upon and its
source could not be obtained.** They fail differently and they are fixed differently: a Declared
value is fixed by a better model or a better argument, an Unverified one by getting hold of the
document.

So the three market presets (2.0%, 3.2%, 4.5% real) are **Declared** — they were constructed, and
the fact that they were afterwards bound-checked against a published fund study does not make them
retrieved. Bern's top rate is the opposite case: it came from a real published document, that
document could not be read, and no amount of modelling will settle it. The regime-switching
transition probabilities and the pension-fund conversion profiles sit with Bern, which is why the
mark is used four times rather than once.

### A note for reviewers

This repository is reviewed by fetching its files, and a fetched copy is a snapshot. Three review
rounds have now returned findings against text that had already been changed in a later commit — the
most recent being a synthesis sentence that was reframed as a conjecture one commit before it was
reported as unaddressed.

That is not an argument that the findings were wrong. It is a note about what a further round over
an unchanged copy can establish: it returns the same findings with more confidence, which is not the
same as new evidence. Before a review round, `git log --oneline -5` distinguishes the two cases in
one command.

## What it does

### 1. Work-life balance optimization
Runs a multi-objective utility function across candidate work percentages (50%–100%)
that weighs:
- **Consumption** — after-tax income vs. your personal budget
- **Leisure** — free time, with diminishing returns
- **Family** — weighted by life stage (new parent vs. empty nester)
- **Health** — a convex stress penalty for overwork
- **Security** — long-term pension adequacy

and returns the percentage that maximizes total utility, not just income.

### 2. Accurate Swiss tax modeling
- Official Stadt Bern 2024 tax tables (Kantons-, Gemeinde-, Kirchensteuer), looked up
  and interpolated by income, marital status, and children
- Mandatory social security layered on top (AHV/IV/EO, ALV, BVG)
- `--custom-tax-rate` override so you can plug in your own observed rate from a
  Lohnausweis instead of relying on tables that can't capture every personal deduction

### 3. Monte Carlo pension simulation

> **One input on this path is `Unverified`.** The economic-regime transition probabilities are
> described in the code as "calibrated loosely" to post-WWII business-cycle frequency, with no
> series fitted to them. They are load-bearing for the projection and the repository does not claim
> otherwise; the ledger in [How to read a claim here](#how-to-read-a-claim-here) records it with the
> check that would settle it.
Every work-percentage scenario is stress-tested against your actual retirement, not
just projected with a single "expected return" assumption:
- **10,000-path simulation** under Conservative / Base Case / Optimistic market
  assumptions (log-normal returns calibrated to Swiss BVG fund data)
- **Economic regime-switching model** — a Markov chain across Boom / Normal /
  Recession / Stagflation states, so bad years cluster the way they do in reality
  instead of being averaged away
- **Sequence-of-returns stress test** — forces a recession to hit in the 2 years
  before through 1 year after retirement, the single most dangerous timing for a
  pension, and reports how much your income would actually drop
- Supports **deferred retirement up to age 70**, with age-scaled BVG contribution
  rates and the higher conversion rate you earn by working longer
- Outputs a **quality-of-life score (0–10)** for retirement, not just a CHF figure

### 4. Lifetime strategy
Projects the optimal work percentage across your whole career (age 30–65+), since
the right answer at 28 (single, building a foundation) is not the right answer at 38
(kids, time is scarce) or at 60 (health, winding down).

### 5. Employer achievement capacity, honestly constrained

A work percentage is not purely yours to choose: it is bounded by what your employer
requires you to deliver. Pass `--required-output-index` and the optimizer only
recommends percentages that actually deliver the assigned goals, with or without AI
leverage:

- **AI as a range, not a point** — feasibility is judged at the *pessimistic* end of
  the declared productivity range, so a schedule that only works if AI performs at
  the top is labelled `ONLY IF AI DELIVERS at the optimistic end` — a bet on the tool
  rather than a credible reduction
- **Quality channels** — the share of the AI gain that survives verification and
  rework, and the defects induced by compressing the same output into fewer hours
- **Hidden work reported, not absorbed** — if the pessimistic AI outcome would demand
  evenings or weekends, that is printed in h/week beside the contract. It is not
  credited as leisure, and it is not added to the hours either: working the cover and
  missing the goal are two answers to the same shortfall, not two costs to add up, and
  the model prices the second through the replacement risk
- **Replacement risk** — a missed goal can be priced as a probability of job loss
  (`--enforcement risk-weighted`, which requires `--replacement-risk`), or refused
  outright (`strict`, the default)
- **Two-level consumption** — rent, debt instalments and other unavoidable costs form
  a mandatory floor that does not shrink when hours do, while lifestyle profiles
  (extreme-saving / moderate / normal / luxury) show what the same schedule costs at
  each living standard

The reasoning, the provenance of every coefficient, and an explicit list of what is
*not* modelled are in [`CRITICS_CURRENT_WORK.md`](CRITICS_CURRENT_WORK.md) §7, with
worked commands in [`EXAMPLES.md`](EXAMPLES.md).

---

## Companion tool: the multipolar world simulator

This repository contains a second and independent tool. `multipolar_sim` is a
Monte Carlo simulator for a multipolar world: five power blocs, every pair of them
playing a 2×2 Cooperate/Compete game each year with its Nash equilibrium solved (pure
or mixed), random annual shocks, and what the resulting world implies for pension
security.

```bash
cargo run -p multipolar_sim -- --sweep     # the informative mode
cargo run -p multipolar_sim -- --psyche    # the psychological layer
cargo run -p multipolar_sim -- --help
```

It also carries a second, independent model: a psychological layer of the sort
[`THE_PSYCHOLOGICAL_LAYER.md`](documents/THE_PSYCHOLOGICAL_LAYER.md) documents, in which
assistance is *solved for* rather than chosen, and what it costs is the practice that
builds the capacity to judge. `--psyche` runs a 2,000-person cohort twice on the same
seed — once tracking the machine's tempo, once holding assistance still — and prints
the gap. Its parameters are declared for the same reason the world simulator's are
invented: no measurement exists for them.

It exists because the optimizer above answers "what is best for *you*" and has no way
to represent "what happens if everyone does this" — the question
[`PHILOSOPHICAL_SOCIOLOGICAL_ASPECTS.MD`](documents/PHILOSOPHICAL_SOCIOLOGICAL_ASPECTS.MD)
section 2c raises about AHV as a pay-as-you-go intergenerational contract. The theory
it operationalises is in [`MULTIPOLAR_GAME.md`](docs/03_GEOPOLITICS_AND_INFORMATION.md#chapter-1-the-fourth-class-and-the-multipolar-game) section 4 and
[`THEORY_OF_SPARING.md`](documents/THEORY_OF_SPARING.md) section 7d.

> **Its parameters are illustrative, not calibrated, and nothing it prints is a
> forecast.** Run `--sweep`, which shows which conclusions hold across parameter
> ranges and which flip on small changes; that comparison is the result, not any
> single 50-year trajectory.

It is a **separate crate** rather than a module of `life-optimizer`, and that is
deliberate. Every figure the optimizer reports is either traced to an official source
or explicitly flagged as unsourced, with no fallback path by construction; the
simulator's figures are invented by construction. Keeping them in separate crates
means an illustrative number cannot reach a reported tax or pension figure by
accident — the boundary is a `use` statement that does not exist. The same separation
means a build failure in the simulator cannot block the optimizer. See
[`multipolar_sim/README.md`](multipolar_sim/README.md) for the model and
its module map.

---

## Companion paper: financing the 13th AHV pension without taxing work

`ahv13_financing` is a paper and the model behind it, on a question this repository
keeps meeting from the personal side. The optimizer answers what a working life is
worth to the person choosing it; the paper asks who pays when the pension system
adjusts, and what happens if the two obvious instruments are ruled out.

The setting is the vote of 29 November 2026. The thirteenth AHV monthly pension was
accepted in 2024 without a financing instrument. The VAT increase designed to pay for
part of it was rejected by 55.2 per cent of voters and 24 of 26 cantons, and the first
payment still goes out in December 2026. The question is whether the gap can be closed
without raising wage contributions and without raising VAT, and at what cost.

```bash
py -3 ahv13_financing/code/run_all.py       # solve the model, ~90 s
py -3 ahv13_financing/code/build_paper.py   # Markdown -> LaTeX -> PDF
```

The answer is a qualified yes, and the qualifications are the finding. The mineral oil
reallocation covers about a quarter of the requirement and its base is being electrified
away, so it is a bridge and not a foundation. Automation roughly triples the required
revenue, because the labour share falls and the contribution rate has to replace it.
On a Harberger measure a capital-income levy costs 0.15 per cent per franc raised against
16 per cent for a wage contribution, and it is the only admissible base that grows with
the automation gain — which is why the constraint set is non-empty at all, and why the
result is as fragile as it is.

It is a separate directory rather than a module of the optimizer, for the same reason
`multipolar_sim` is a separate crate: its figures come from a structural model with
declared parameters, and the optimizer's come from official tables or are flagged as
unsourced. The boundary should be a directory that cannot be `use`d by accident.

See [`ahv13_financing/README.md`](ahv13_financing/README.md) for the layout, the
rebuild commands and the five things the numbers are not, and
[`ahv13_financing/paper/ahv13_paper.pdf`](ahv13_financing/paper/ahv13_paper.pdf) for
the paper itself.

---

## Companion simulator: the Konjunktur Monte Carlo

`konjunktur_mc` asks the same question as the paper, but under uncertainty. The
paper solves one projection and asks which financing instrument satisfies a
sustainability constraint. This asks what happens across four thousand draws from a
world in which growth, the oil price and war are all random — which strategies
survive, who carries the risk, and what the cycle does to the answer.

```bash
py -3 konjunktur_mc/code/mc_run.py       # seven strategies x 4,000 paths
py -3 konjunktur_mc/code/mc_figures.py   # six figures
```

The shock process is the part that earns the name. A three-state conflict chain —
calm, tension, war — drives oil-price jumps and a world growth drag; oil and the
world cycle are correlated, fat-tailed, and pass through to Swiss inflation,
unemployment and the fund's return, with the franc appreciating as a safe haven
when the world slows.

Three results are worth carrying away. The strategies are close to macro-neutral and
far from distributionally neutral, because a levy that pays pensions is a transfer
between households with similar spending propensities: the capital levy holds the
contribution rate at 8.65 per cent until 2053 where the status quo gives way in
2037, and it is the only instrument that takes more from the top quintile than from
the bottom. The mineral oil reallocation buys two years and then runs out. And
conflict is a first-order risk to the economy — a high-conflict world cuts mean
growth from 1.51 to 1.27 per cent — and a second-order risk to the fund, because the
buffer swamps the annual cyclical swing and the adjustment is timed by demography.

It is a separate directory for the same reason the other two are: its numbers come
from a stochastic model with declared parameters, and the boundary should be a
directory that cannot be imported by accident. See
[`konjunktur_mc/README.md`](konjunktur_mc/README.md) for the model, the calibration
provenance and the five things it is not.

---

## AI authoring and comprehension: an identification failure, and what it would take

`comprehension_cost` asks whether the hours AI saves writing code are given back understanding
it. It is a separate crate for the same reason `multipolar_sim` is: its parameters are
hypotheses, and a `use` statement that does not exist is the strongest guarantee that they cannot
reach a reported tax or pension figure.

The design is a state-transition model. Modules carry an authoring mode, a comprehension level
that decays while untouched, a Poisson maintenance hazard, a resolution cost that rises as
comprehension falls, and a review gate whose catch probability is proportional to comprehension —
so what a low-comprehension review misses becomes a further stream of events. The parameter
ranges, the decision rule and the falsification condition were pre-registered before the model
ran, so the verdict could not be chosen after seeing the numbers.

**What the model establishes is narrower than its own output suggests, and that is the point.**
A variance-based decomposition over all sixteen inputs, varying jointly, attributes the outcome
as follows:

| Contributor | Share of variance (total order) | Constrained by a published anchor? |
|---|---:|---|
| Diagnosis cost at full comprehension | **35.2%** | No |
| How diagnosis cost rises as comprehension falls | **19.4%** | No |
| Initial comprehension after human authoring | 14.3% | No |
| Initial comprehension of AI-authored code | 12.2% | No |
| Leakage of defects past a failed review | 10.9% | No |
| **Retention asymmetry — the hypothesis's own mechanism** | **6.1%** | No |

Interactions account for **36.9%** of the variance, which is why a one-at-a-time sweep is
inadequate for this question and why the analysis is variance-based instead. The conclusion splits
into three separate claims, which the earlier version ran together:

- **The net sign is supported.** Cumulative benefit turns negative in month 3 and reaches −247
  hours at month 36, in the pre-registered central cell.
- **The proposed mechanism is not.** Faster retention loss accounts for 6.1% of the variance. It
  contributes, at 39 of those 247 hours; it does not explain.
- **The dominant channels are review leakage and diagnosis cost**, at 127 hours and 35.2% of the
  variance respectively. The hypothesis named neither.

The model does not assume its conclusion in the review term: review is charged in **both** arms.
The AI arm spends 47 hours reviewing against the human arm's 37, so every review figure in the
decomposition is a comprehension-driven excess, not an addition to a zero baseline.

Two safeguards are worth naming. Every comprehension-side parameter is marked `Declared`, and the
CLI prints the provenance table on its own output. And there is a control: with the comprehension
asymmetry removed, the same model reports **+13 h, +29 h and exactly 0 h** at 0%, 15% and 33%
authoring savings. A model that could not report a win would make the loss meaningless; that it
can is the only reason the result means anything.

```bash
cargo run -p comprehension_cost -- --sweep        # grid, verdict, global sensitivity, accounting
cargo run -p comprehension_cost -- --verbose      # month by month, central cell
cargo test -p comprehension_cost                  # eighteen tests, including both controls
```

Figures are in [`figures/`](figures), produced from the model's own CSV export by
`tools/plot_comprehension_cost.py`, which refuses to draw if the export is inconsistent.

The pre-registration, the decision rule fixed before the run, the audit of each published anchor
and the referee response are in
[`AI_AUTHORING_AND_COMPREHENSION.md`](AI_AUTHORING_AND_COMPREHENSION.md).

**And the question after that is pre-registered too, and it has now been run.**
[`PERCEPTION_GAP.md`](PERCEPTION_GAP.md) designs the estimator for the gap between what a person
believes about their own comprehension and what is true of it. The obstacle is not the filter: it is
that competence and confidence push the same observable signals in the same direction, so the gap is
generically **unidentifiable** from behavioural telemetry, and a Kalman filter will report it with a
tight band that means nothing. The document specifies the observability test, the confounded-versus-
identified control, and the probe design — a randomised review regime — that restores identifiability.

`perception_gap` is now built and run. Three results worth having:

- **Adoption changes the speed of the gap, not its destination.** This is a **property of the model's
  transition matrix, not a measurement**: both latents converge to fixed ceilings, so the steady-state
  gap is `β_ceiling − τ_floor` at every adoption share and what adoption buys is a half-life falling
  from 55 months to 13.5. It is reported because it organises the model, not because the world was
  observed to behave this way.
- **The identifiability result is sharper than predicted, and the pre-registration's own claim was
  too broad.** With self-report the design is well conditioned (1.8) at every level of the confound.
  Behaviour-only is *unobservable* at γ = 0 and merely *fragile* above it — it can see believed
  competence only because confidence contaminates behaviour, so the estimand becomes identifiable
  through the very quantity one was avoiding assuming.
- **The non-linearity objection was tested, not answered.** A bootstrap particle filter now ships
  beside the Kalman filter and agrees with it to three decimal places, because every map in this
  specification is affine — so no alternative filter changes the identifiability result *here*. Making
  that measurement exposed a bug in my own resampler that had produced a 25–35% false disagreement.
  [`PERCEPTION_GAP_OBSERVABILITY.md`](PERCEPTION_GAP_OBSERVABILITY.md) supplies the formal condition
  and corrects the derivation it was commissioned from; see below.
- **Unidentifiability shows up as miscalibration, not as error.** In the unobservable design the
  filter's RMSE stayed respectable while its band drifted from 73% to 62% coverage. A study reporting
  error alone would have called it healthy. That trap is why the crate carries a prior-only baseline
  and a dynamics-mismatch axis, both added after the first run and recorded as such.

**The next question is pre-registered and not yet built.** Amdahl's law bounds the speedup of an
accelerated stage by the fraction of the cycle that stage occupies, which means a 19% *slowdown*
cannot be produced by any code-stage speedup at all: inverted, the measurement implies a code stage
somewhere between 0.61× and 0.81× depending on the coding fraction. Something downstream must have
got slower. [`DELIVERY_FLOW.md`](DELIVERY_FLOW.md) specifies the two-stage queueing model that would
test whether comprehension is that something — its state transitions, its parameter set, its control,
and the observations that would give the Amdahl null the win over the queueing alternative. No crate
exists yet; that ordering is deliberate.

**What that agreement is worth, stated before the claim.** This is one of four models in the
repository that report AI costing the people using it more than the headline suggests. The four were
built by one author working from one epistemic stance, and all four rest on `Declared` parameters,
so their shared direction is not four independent observations of the world — it is one observation
repeated, and the repeated thing could be the author's prior rather than the world.

[`documents/THE_BY_PRODUCT_THEORY.md`](documents/THE_BY_PRODUCT_THEORY.md) is therefore offered as a
**conjecture**, and it states its refutation before its claim: if organisations with high AI
adoption *and* generative review protocols show no stock decay on the observables listed in its §5,
the conjecture is false. What it conjectures is that the four findings share one shape — AI
substitutes for production, and production was also producing the judgement, slack, skill and
comprehension a system needs in order to govern itself. Its §7 audits what each model contributes
that the others do not, because that audit is the only sense in which four models can support one
claim rather than illustrate one prior.

**What is measured, and what each measurement is worth:**

- The net sign is negative in the pre-registered central cell, and negative in **100%** of 4,096
  draws over a ±50% band around every declared value — but only **79%** of draws once the band is
  widened enough to contain `σ = 0`, the authoring saving a controlled study actually supports. The
  direction is conditional on the band, not a property of the world.
- The variance decomposition attributes **35.2%** of the outcome to diagnosis cost, 95% interval
  [31.5%, 39.5%], and **19.4%** to its comprehension slope at [17.1%, 21.6%]. Those two are
  separated, so they are ordered. The next two, at 14.3% and 12.2%, overlap and are reported as ties
  rather than ranked.
- **Interaction accounts for 36.9% of the variance.** That is the most consequential number here and
  it is not a technicality: it means the model's behaviour is not decomposable into independent
  parameter effects, so **no single measurement can settle this question**. Settling it requires a
  joint design varying diagnosis cost, comprehension gap and leakage together — a more expensive
  study than any the current literature offers, which is part of why it has not been done.
- **A figure worth more than any number above**, because it shows how much of the verdict is the
  prior rather than the model: the share of draws with a negative net effect, as the band widens.
  Twenty widths from ±10% to ±200% in steps of 0.1, 2,048 draws at each. It is flat at 100% only
  while the band is narrow, and settles at **74.4%** at ±200%. That floor is the last point of the
  curve and it is worth stating what it buys: even at a band wide enough to contain essentially any
  plausible value, the sign is still negative in about three draws in four — and that residual is a
  property of the model's structure, not a measurement of anything. See
  [`figures/comprehension-7-band.png`](figures/comprehension-7-band.png); the interval drawn around
  the curve is binomial sampling error on the proportion (Wilson), not the spread of individual
  draws.

### Generative review is necessary, not sufficient

This is a correction to the project's own argument, so it gets a subsection rather than a bullet.

The theory this work produced says the defect is *passive review*, not machine authorship, because
the memory literature finds the advantage of generating material over reading it disappears when
the reader performs the processing generation would force. That is a claim about the model's
parameterisation, so the model can test it — and it should, or the theory is an interpretation
protected from its own subject matter.

Making the share of the comprehension gap that review closes into a parameter and sweeping it:

| Gap closed by review | Comprehension on arrival | Benefit at month 36 | Crossover |
|---:|---:|---:|---|
| 0% — passive reading | 0.25 | −247 h | month 3 |
| 50% | 0.55 | −139 h | month 9 |
| 100% — full reconstruction | 0.85 | **−75 h** | **month 15** |

Full generative review recovers about **70% of the loss** and **twelve months of grace**, and leaves
the run negative, because four channels stay open: faster retention loss, the defect multiplier,
review leakage, and a diagnosis cost that scales with comprehension from whatever level it starts
at. An organisation that retrains its reviewers buys time and is still losing. Regime B in
[`documents/THE_BY_PRODUCT_THEORY.md`](documents/THE_BY_PRODUCT_THEORY.md) §5.2 is revised upward to
match.

---

## Example output

Abridged from a real run of `./life-optimizer optimize --salary 150000 --age 40`. Every block below
appears in an ordinary `optimize` invocation; sections that are not about the decision are elided
with `[...]` so the output can be read rather than scrolled. Nothing here is hand-written.

```
🎯 OPTIMAL SOLUTION FOUND!

Work Configuration:
  Work Percentage: 40%
  Gross Income:    60000 CHF/year
  After-Tax:       46148 CHF/year
  Monthly Net:     3846 CHF/month
  Tax Rate:        12.1% (official Bern table)

Financial Health:
  Status:          MEETS ALL REQUIREMENTS ✓
  Monthly Surplus: +86 CHF
    (tested against the mandatory floor of CHF 3760/month, not the full lifestyle basket)

Utility Score Breakdown:
  Consumption:     -0.06
  Leisure:         2.26
  Family:          2.59
  Health:          1.39
  Security:        1.20
  Weights:  consumption 0.25  leisure 0.20  family 0.25  health 0.15
            security 0.15
  TOTAL UTILITY:   7.34

  Colleagues:
    !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    WARNING: THE EFFECT ON COLLEAGUES IS NOT MODELLED
    !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    A reduced schedule usually moves work onto colleagues. This result does
    not account for that, so it cannot tell you whether the reduction is fair
    to your team, and it will favour such a schedule over one that
    genuinely produces less.

    This reduction is 25.2 hours a week if a team absorbs it, and those
    hours are currently attributed to nobody.

    Re-run with --team-size <n> (and --redistribution <0..1>) to see how many
    hours a week would land on each colleague.

[... pension projection, Monte Carlo and stress test ...]

Retirement needs, as an input rather than an assumption:
  You are evaluated at CHF 5590/month, from this household's modelled budget
  Projected income:  CHF 2207/month (BVG + AHV, real)
  -> BREAK-EVEN: this plan supports up to CHF 2207/month. You assume more than that.

   of that    needs/month   coverage     verdict
       60%           4472        49%       short
       75%           5590        39%       short <==
       90%           6708        33%       short

  The plan supports CHF 2207/month against a need of CHF 5590/month.
  Spending is not modelled as changing with age, health, or a partner's death.

Is the leader distinguishable from the runner-up?
      work    utility     margin    verdict
       40%       7.34       0.00     leader
       50%       7.17       0.17     behind
       60%       6.97       0.37     behind

  SEPARATED: 40% leads 50% by 0.17 utility points (2% of the leading score).
  The band is declared at 2% of the leading score: the utility scale is
  arbitrary, so a margin in points carries no meaning on its own.

Robustness: does the answer survive its own assumptions?
  Weights in use (declared, not measured):  consumption 0.25  leisure 0.20
  family 0.25  health 0.15  security 0.15

   input moved        by    optimal     shift
   consumption     x0.50        40%      none
   [... the other four weights, all "none" ...]
  consumption basket     x0.50        30%   -10 pts
  consumption basket     x2.00        90%   +50 pts

  SENSITIVE: The answer is 40%, but it moves between 30% and 90% when a single
  declared input is moved (widest shift 50 points). The table says which one.
  Treat the margin, not the leader, as the finding.
```

Read that output as an argument rather than a verdict. The weights do not move the answer at all;
the consumption basket moves it by fifty points. So the number rests on the budget model and not on
the preferences — the opposite of what most people would guess, and the kind of thing only a printed
sensitivity table can tell you.```

---

## Installation

Requires [Rust](https://www.rust-lang.org/tools/install) (2021 edition).

```bash
git clone https://github.com/mixic/life_optimizer.git
cd life-optimizer
cargo build --release
```

The binary will be at `target/release/life-optimizer` (or `.exe` on Windows).

This is a Cargo workspace. A bare `cargo build --release` builds only the
`life-optimizer` package, which is what the commands below use; the companion
simulator is a separate crate, so build both with `cargo build --release --workspace`
or just run it with `cargo run -p multipolar_sim`.

---

## Usage

### The interactive mode, as a transcript

Twelve flags are not an entry point. `interactive` asks the questions instead, and this is a real
session — the answers were piped in, so they do not echo inline in the captured output:

```
$ ./life-optimizer interactive

What is your full-time annual salary (CHF)? 120000
What is your age? 40
Are you married? (y/n) n
How many children do you have? 0

What are your priorities?
1. Balanced (equal weight to all factors)
2. Family-focused (prioritize time with family)
3. Career-focused (prioritize income and security)
Choose (1/2/3): 1

What will you need per month in retirement, in CHF?
  Leave blank to use this household's modelled budget.
  The result reports a 60/75/90 range and the level at which the plan stops
  working either way, so this is a starting point rather than a commitment.
Monthly need (CHF, blank for the modelled budget): 4500
  Using your figure.

Analyzing your situation...
```

Blank answers are taken as "use the model": a blank salary falls back to CHF 80,000, a blank age to
35, and a blank retirement need to this household's modelled budget rather than to a rule of thumb.

The interactive mode does **not** ask about your canton, your team, or the AI-productivity
coefficients. Canton defaults to Bern; the team externality is reported as not modelled, with the
warning that implies; the AI model is off. Each is available as a flag on the non-interactive
command.

### Find your optimal work percentage

```bash
./life-optimizer optimize \
  --salary 100000 \
  --age 35 \
  --married true \
  --children 2 \
  --retirement-age 65 \
  --life-expectancy 90 \
  --pillar3a 7056
```

### Use your own observed tax rate instead of official tables

```bash
./life-optimizer optimize --salary 100000 --age 35 --custom-tax-rate 0.20
```

### Compare specific scenarios side by side

```bash
./life-optimizer compare --salary 100000 --age 35 --married true --percentages "0.6,0.8,1.0"
```

### Deep-dive pension simulation for a specific work percentage, working to 70

```bash
./life-optimizer pension \
  --salary 100000 \
  --age 35 \
  --work-pct 1.0 \
  --retirement-age 70 \
  --life-expectancy 90 \
  --pillar3a 7056 \
  --retirement-needs 4200
```

`--retirement-needs` is **required**, and the omission is an error rather than a default. This
command used to apply 75% of net income — the conventional rule of thumb, and a measurement of
nobody's life — which meant its headline "are you covered?" answer was produced by an invented
number. `optimize` needs no such flag: it uses your own modelled budget, and reports the answer
across a 60/75/90 range either way.

### Lifetime strategy across your whole career

```bash
./life-optimizer lifetime --salary 100000 --age 30 --married true --children 2 --retirement-age 65
```

### Interactive mode

```bash
./life-optimizer interactive
```

---

## CLI reference

| Command | Purpose |
|---|---|
| `optimize` | Find the utility-maximizing work percentage for your situation |
| `compare` | Show gross/net/tax/utility side by side for chosen percentages |
| `pension` | Standalone Monte Carlo + regime-switching pension deep dive. Requires `--retirement-needs` |
| `lifetime` | Optimal work percentage trajectory across your career |
| `interactive` | Guided question-by-question setup |

Key flags (`optimize` / `pension`):

| Flag | Description | Default |
|---|---|---|
| `--salary` | Full-time annual gross salary (CHF) | required |
| `--age` | Current age | required |
| `--married` | Marital status | `false` |
| `--children` | Number of children | `0` |
| `--custom-tax-rate` | Override tables with your own observed total deduction rate (decimal) | official tables |
| `--retirement-age` | Planned retirement age (up to 70) | `65` |
| `--life-expectancy` | Planning horizon for retirement | `90` |
| `--pillar3a` | Annual Pillar 3a contribution (CHF, max 7,056) | `0` |
| `--profile` | `balanced` / `family` / `career` preference weighting | `balanced` |
| `--consumption-profile` | `extreme-saving` / `moderate` / `normal` / `luxury` lifestyle baseline | `normal` |
| `--monthly-debt` | Debt repayment or other unavoidable monthly outflow (CHF) — joins the mandatory floor | `0` |
| `--ai-scenario` | Named AI-adoption position: `sceptical`, `neutral` or `optimistic`. Sets the productivity gain, its optimistic end, the quality retention and the required output together, prints what it set, and is anchored to the published range in `docs/02_AI_ENGINEERING.md` (chapter 1) §4 | unset |

The employer-side achievement model — eight coefficients for what an employer demands, how much of
the AI gain survives review, and what missing the bar costs — is not on `optimize`. Every one of
those coefficients is illustrative, and a table of eight unmeasured numbers with defaults invites
the reading that they were measured. It is a separate verb:

```bash
./life-optimizer stress-ai --salary 120000 --age 40 \
  --required-output-index 1.2 --ai-productivity-gain 0.25 --ai-quality-retention 0.85 \
  --replacement-risk 2.5 --enforcement risk-weighted
```

`stress-ai` accepts every `optimize` flag plus the eight employer coefficients:
`--required-output-index`, `--ai-productivity-gain`, `--ai-productivity-gain-high`,
`--ai-quality-retention`, `--compression-quality-sensitivity`, `--replacement-risk`,
`--evaluation-period-years` and `--enforcement`. It runs the same search as `optimize`; the only
difference is where those eight numbers came from.

---

## How the math works

**Objective function:**

```
U = Σ β^t · u(consumption, leisure, family, health, security)
```

subject to budget, time (168 hrs/week), personal-requirement, and pension-adequacy
constraints. Full derivation, calibration notes, and the utility component formulas
are in [`MATHEMATICS.md`](MATHEMATICS.md).

**Tax engine:** progressive lookup tables (Stadt Bern 2024 official rates) with
linear interpolation between income brackets, layered with mandatory Swiss social
security (AHV/IV/EO 5.3%, ALV 1.1%, BVG ~6.5%).

**Pension engine:** age-scaled BVG contributions compounded annually under either
(a) a fixed log-normal return distribution per scenario, or (b) a 4-state Markov
regime-switching model (Boom/Normal/Recession/Stagflation), converted to an annuity
at retirement using an age-dependent conversion rate, then drawn down against
inflation-adjusted needs through your planning horizon. See
[`ECONOMIC_SCENARIOS.md`](docs/01_LIFE_AND_RETIREMENT.md#chapter-4-economic-regimes-and-stress-testing) and
[`PENSION_OPTIMIZATION.md`](PENSION_OPTIMIZATION.md) for details.

---

## Project structure

```
life-optimizer/
├── Cargo.toml                    Workspace manifest (root package: life-optimizer)
├── human_capacity/               The psychological layer, as a library: practice,
│                                 capacity, the tempo that forces assistance. Used by
│                                 multipolar_sim and by knowledge_work
├── knowledge_work/               Just-in-time logic in AI-assisted knowledge work, as a
│                                 library plus CLI: the operating envelope, the rework loop,
│                                 and the direction framework
├── comprehension_cost/           Whether AI authoring time survives comprehension, as a
│                                 library plus CLI: pre-registered, Declared parameters,
│                                 a control that lets it report the opposite conclusion
├── multipolar_sim/               Companion Monte Carlo world simulator (see above)
├── konjunktur_mc/                Companion Monte Carlo simulator: Swiss Konjunktur,
│                                 oil, conflict; seven financing strategies scored on
│                                 macro, fiscal and household outcomes across 4,000 paths
├── ahv13_financing/              Companion paper and model: the 13th AHV pension's
│                                 financing without wage contributions or VAT, and what
│                                 the non-burdening constraint costs; LaTeX paper,
│                                 three embedded figures, Python model
├── src/
│   ├── main.rs                   CLI, command dispatch, orchestration
│   ├── lib.rs                    Library surface and module map
│   ├── tax.rs                    Swiss tax: federal + cantonal + social security
│   ├── federal_tax.rs            Federal tariff, including closed-form formulas
│   ├── cantons.rs                Cantonal schedules, Steuerfuss, provenance rules
│   ├── deductions.rs             Deduction engine (rules, applicability, scales)
│   ├── requirements.rs           Personal budget, life stages, preference weights
│   ├── consumption.rs            Consumption basket and cost model
│   ├── optimizer.rs              Multi-objective utility optimization engine
│   ├── monte_carlo.rs            Pension Monte Carlo + regime-switching simulation
│   ├── economic_regimes.rs       Markov chain economic regime model
│   ├── display.rs                Work-life balance result formatting
│   ├── mc_display.rs             Pension simulation result formatting
│   └── *_data.rs                 GENERATED tables (ESTV scales, deductions, Steuerfuss)
├── source-documents/             The external sources themselves: ESTV workbooks,
│                                 ESTV "Tarife" exports, and the DBG / tariff PDFs,
│                                 with a manifest recording what each one feeds
├── MATHEMATICS.md                Full mathematical formulation
├── PENSION_OPTIMIZATION.md       Pension sustainability methodology
├── SWISS_TAX_DATA.md             Tax data provenance, coverage and known defects
├── VALIDATION.md                 What has been checked against an outside source, what has
│                                 not, and the BVG defect the check found
├── AI_AUTHORING_AND_COMPREHENSION.md
│                                 The pre-registered AI-authoring model: what the anchors
│                                 actually say, the decision rule, and the result that
│                                 argues against its own hypothesis
├── CRITIQUE_RESPONSE.md          An external review of this repository, audited claim by claim
├── CHANGELOG.md                  What changed, when, and why
├── TEAM_DEPENDENCIES.md          Why a reduced schedule is not a private transaction
├── CRITICS_CURRENT_WORK.md       External criticism, and §7: what is implemented, what is not
├── docs/                         The three canonical tracks, consolidated from documents/:
│                                 FOUNDATIONS.md (epistemic labels and shared definitions),
│                                 01_LIFE_AND_RETIREMENT.md, 02_AI_ENGINEERING.md,
│                                 03_GEOPOLITICS_AND_INFORMATION.md
├── documents/                    The arguments this tool came out of; see documents/README.md
│                                 for the index. The ten reviewed documents are now redirects
│                                 into docs/; the rest are standalone, and documents/INDEX.md
│                                 maps every legacy path. They are the same question at
│                                 different scales: what a working life is worth, what is owed
│                                 for the qualification behind it, and what the work does to
│                                 the person
├── figures/                      Figures drawn by tools/plot_ai_catalyst.py,
│                                 tools/plot_information_warfare.py, tools/plot_spoiler.py,
│                                 tools/plot_strategies.py, tools/plot_early_retirement.py,
│                                 tools/plot_psyche.py and tools/plot_workflow.py
├── EXAMPLES.md                   Worked usage examples
├── QUICKSTART.md                 Getting-started guide
└── PROJECT_SUMMARY.md            Executive overview
```

---

## Assumptions & limitations

- **Cantonal tax: 23 of 26 cantons are priced.** Bern uses its own official Stadt Bern 2024
  table (cantonal, municipal and church). Every other priced canton uses the ESTV Tarife export
  scale multiplied by that canton's Steuerfuss, both from the same year, and the output names
  which basis it used. Three cantons cannot be priced — **Fribourg, Geneva and Valais** — because
  their cantonal Steuerfuss cell in the official export is blank or ambiguous (`147.5%9)` for
  Geneva). The tool refuses rather than guessing, and the refusal names the cantons that work.
  For those three, use `--custom-tax-rate` with your own observed effective rate.
- Pension projections are **estimates**, not financial advice. Real BVG plans vary
  by employer (contribution rates, conversion rates, buy-in options).
- Market return assumptions are **three illustrative presets** (2.0%, 3.2% and 4.5% real),
  not a fitted model: no calibration to historical fund performance exists in this
  repository. They are compared against the published Swisscanto pension-fund study figures
  in `VALIDATION.md` §5.6, and the comparison is a bound check rather than a fit.
- The retirement "needs" figure has **no default**. `optimize` uses this household's
  modelled budget; `pension` requires `--retirement-needs` and exits rather than substituting
  75% of net income, which is a rule of thumb and a measurement of nobody's life.
- The achievement-capacity coefficients (AI productivity gain, quality retention,
  compression sensitivity, replacement risk) are **illustrative sensitivities, not
  estimates**. Nothing in the tool predicts your AI productivity; it exposes the
  coefficients so you can test what your answer depends on. All default to neutral.
- Team effects are **reported rather than silently ignored**. The model cannot tell whether a
  reduced schedule's work is redistributed or dropped, so it asks: `--team-size` and
  `--redistribution` compute the hours that land on each colleague, every reduction result carries
  a warning, and a reduction with no team parameters is reported as **not modelled** rather than as
  having no effect. The reasoning is in [`TEAM_DEPENDENCIES.md`](TEAM_DEPENDENCIES.md).

This tool is meant to inform a conversation with a financial advisor or pension
fund — not replace one.

---

## License

This project is licensed under the **GNU General Public License v3.0 (GPL-3.0)**.

**What the licence is meant to prevent.** The tool exists so a person can see how their own
retirement and work-percentage numbers are produced. A closed-source service that took this code,
wrapped it, and sold the answers back to the same people — without their being able to check the
assumptions, or to fork a version that told the truth about them — would defeat that purpose while
being perfectly legal under MIT. GPL v3 is what stops it: anyone who distributes a derivative must
distribute its source under the same terms.

It is not meant to stop anyone from *using* the tool, from forking it to model their own canton, or
from quoting and criticising the code. Running it, reading it, and publishing about it are all
unaffected.

* **Previous versions** remain available under the terms of the MIT License.

For more details, see the [LICENSE](LICENSE) file.

## Maintenance

This is a personal project, maintained by one person, and it is better to say so than to imply
otherwise.

**What that means in practice.** Issues and pull requests are welcome and are read, but there is no
response-time commitment and no release cadence. The bus factor is one. If you need a guaranteed
support relationship, this is not it, and you should fork it — the licence permits that, and the
code is organised for it.

**What is maintained carefully.** The verification work is not decorative: the test suite, the CI
configuration, and the documents that record what has and has not been checked (`VALIDATION.md`,
`CRITIQUE_RESPONSE.md`) are kept honest, because a financial-adjacent tool that lets its validation
drift is worse than one that never claimed any.

**What ages.** Bern's table is Stadt Bern 2024 and the other 22 priced cantons use ESTV imports of
the same vintage. Swiss tax law changes annually, so the tables drift out of date and
`--custom-tax-rate` is the mitigation.
`SWISS_TAX_DATA.md` records the provenance and the known defects. `CHANGELOG.md` records what
changed and when.

## Contributing

Issues and PRs welcome, particularly:
- The three unpriced cantonal Steuerfuss values, resolved against the official source
  (Fribourg, Geneva, Valais — see the assumptions block)
- Refinements to the regime-switching calibration
- Additional life-stage/preference profiles