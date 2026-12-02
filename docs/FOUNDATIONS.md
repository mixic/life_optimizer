# Foundations: epistemic rules and shared definitions

*This file is the single place where the vocabulary shared by the three thematic tracks is
defined. It exists because the same four or five concepts — technofeudalism, the fourth
class, Jevons's rebound, the Pareto-inferior equilibrium, the security dilemma — were being
re-explained in four different documents with four slightly different meanings. A reader who
wants the argument rather than the definitions can skip to the track guide; a reader who
wants to know what a word means here, or what a number is entitled to claim, starts here.*

---

## 1. The three epistemic labels

Every quantitative statement in the three tracks is one of three kinds, and the kind is
part of the statement. The labels are `[Measured]`, `[Model]` and `[Normative/Assumed]`.

### [Measured]

A figure taken from a source outside this repository, with the source, vintage and sample
identified, and with its uncertainty stated where the source states one. Measured does not
mean certain: a survey estimate with a wide confidence interval is measured, and quoting it
as a point is the error the label is meant to prevent.

Examples: the 2026 AHV maxima (BSV), the OAK BV aggregate conversion rate of 5.22%, the
13 payments under AHVG Art. 34ter, the referendum result of 22 September 2024.

### [Model]

A number produced by executing a defined model on declared parameters. It is true *of the
model* and carries no claim about the world beyond the mechanism the model isolates. Every
figure in `03` for the four-region simulation and every figure in `01` for the pension
projection is of this kind, even where the inputs are measured: the model is the claim.

A model output can be falsified by showing that its mechanism is wrong, or that its
parameters are outside the range where the mechanism operates. It cannot be falsified by
showing that the world turned out differently, because it never claimed to predict the world
— unless the document says it did, which is why a predictive claim has to be made explicitly.

### [Normative/Assumed]

A choice: a preference, a distributive principle, a functional form, or a value with no
empirical content. Declaring it is what separates a model from an argument dressed as one.

Examples: `terminal_wealth_weight` (what a franc left at death is worth), the
`ContributionPrinciple` variants, the automation-dampening coefficient of 0.9, the wage
ceiling `0.55 + 0.45 g`, the shape of the capital-withdrawal tariff.

### The rules

1. **A claim carries its label.** Prose may state the label once per paragraph or table
   rather than after every number, but a number whose label cannot be recovered from
   context is a defect.
2. **An unmeasured parameter may be used, but it must be named.** Each document has a
   section — "what is not established" — that lists what is being used and not known:
   `ρ` in the AI productivity literature, `μ`, `χ`, the macro cost of misinformation, and
   the counterfactual in information warfare, the automation path in the extraction model,
   the cantonal tariff in the pension model.
3. **No label upgrade.** Consolidation, editing or re-plotting may not turn an `[Assumed]`
   into a `[Measured]` by dropping the qualifier. This is the specific failure the whole
   apparatus exists to prevent, and it is why the qualifiers are short and repeatable.
4. **Bands, not points, where the uncertainty is not known.** A model output quoted as
   `1.34` when the mechanism could produce anything from 1.2 to 1.6 is a claim the document
   cannot support. Where an interval is known it is reported; where it is not, the number is
   marked as a point of the model and the missing interval is stated as missing.
5. **The label applies to the claim, not to the author.** "The paper says" is not a
   provenance. A citation is not a measurement; a measurement is not a citation.

### How the labels map to the code's provenance vocabulary

The Rust modules carry a `Provenance` enum with `Sourced`, `Declared` and
`VariesByFundOrCanton`. The mapping is:

| Label | Provenance variant | What it means in a parameter table |
|---|---|---|
| `[Measured]` | `Sourced` | A statute, a published table, an official aggregate, at a named vintage |
| `[Normative/Assumed]` | `Declared` | A choice the model makes and exposes; the comment says why |
| `[Model]` | — (an output) | The result of running the model, never a parameter |
| `[Measured]` with a range | `VariesByFundOrCanton` | The rule is law, the number is not; the parameter is injectable |

A parameter that is `Varies` is not "approximately sourced": it is a rule whose input the
model cannot know, which is why the field is injectable and the table says *varies*.

---

## 2. Shared definitions

Each definition below is canonical for the three tracks. A chapter may use the term without
re-defining it; where a chapter restates it at length, the restatement is carried by that
chapter's own argument and must not contradict this entry.

### 2.1 Technofeudalism and cloud rent

**Technofeudalism** is Varoufakis's thesis that the dominant relation in the platform economy
is not market exchange but *rent*: the owner of the cloud infrastructure ("cloudalist")
licenses access to it, and the user's activity on it produces value that the owner captures
without owning the user's labour in the wage-relation sense. The relation is described as
feudal because the recurring payment is for *continued access to the means of production*,
which the user neither owns nor can defer, rather than for a good that changes hands.

**Cloud rent** is the concrete form: a recurring charge for access to compute, storage and
platform services that the payer does not own and cannot substitute away from without
leaving the platform. It is rent on *access*, not a price for a unit of output, which is why
it survives improvements in the efficiency of the underlying service — the improvement
lowers the cost of delivery without lowering the price of entry.

**What it is not.** It is not a synonym for market power or for antitrust harm: a firm can
have market power and charge a price for a good, which is a different relation. It is not a
claim that property rights have legally changed. It is not a claim that all cloud use is
extraction — a workload that could run anywhere is not rented in this sense.

**Where it is used.** `01` chapters 1 and 2 (the household and the device), `03` chapters 2
and 4 (the extraction model and the automation trap).

### 2.2 The fourth class ("Consumers")

The fourth class is the set of people and institutions positioned in the *circulation* of
value — between production and final use — who consume media, goods and wealth in large
volume while contributing comparatively little direct production: financial traders, layers
of logistics and distribution, administrative middlemen, and the platform intermediaries
that rent access rather than make anything.

The distinction is Tullock's and Krueger's between **profit-seeking** (creating value and
being rewarded for it) and **rent-seeking** (capturing a share of value already created, by
position rather than by production). Graeber's survey evidence on jobs their holders
consider pointless, and Philippon's finding that the cost of financial intermediation has
not fallen with technology, are the empirical neighbours; neither is the definition.

**What it is not.** It is not "consumers" in the ordinary sense of households buying goods;
everyone consumes. It is not a moral verdict on the individuals in those roles. It is not
identical to Graeber's category, which is about perceived pointlessness rather than about
position in the value chain.

**Where it is used.** `03` chapter 1, where it is added to Plato's three classes, and `01`
chapter 2, where the same position appears as the intermediary layer in the value-capture
split.

### 2.3 Jevons's paradox and rebound

**Jevons's paradox** is the observation, from *The Coal Question* (1865), that improving the
efficiency of steam engines did not reduce Britain's total coal consumption but raised it:
a cheaper unit of work made coal-powered work worth doing in places it had not been worth
doing before.

**Rebound** is the modern generalisation. An efficiency improvement lowers the effective
price of a service; the quantity demanded rises; total resource use rises by less than the
engineering saving (weak rebound) or by more (backfire, the strong form). The *direct*
rebound is the same user doing more; the *indirect* rebound is the saved money spent on
something else resource-intensive.

**What it is not.** It is not "efficiency does not work": it predicts that efficiency lowers
cost and raises quantity, which is the opposite of nothing. It is not automatic — the size of
the rebound is an empirical question in each case, and the model documents say so rather than
assuming the strong form.

**Where it is used.** `01` chapter 2, §8 (efficiency research and the footprint), and `03`
chapter 2 (why efficiency gains do not close the rent relation).

### 2.4 Pareto-inferior equilibrium

A **Pareto-inferior Nash equilibrium** is an equilibrium outcome that is Pareto-dominated by
another feasible outcome — one in which at least one party is better off and none is worse
off — which no party can reach by unilateral action. The canonical instance in this
repository is engineered obsolescence paired with replacement on the producer's schedule:
the durable-design, hold-out outcome would leave both sides better off in aggregate (higher
consumer surplus, lower e-waste, lower long-run extraction pressure), and neither side can
get there alone, which is why the equilibrium persists without anyone preferring it.

**What it is not.** It is not a market failure in general, and it is not a claim that the
participants are irrational: each is best-responding. It is not a statement that a
Pareto-improvement is achievable — a Pareto-inferior equilibrium can be stable precisely
because the improvement requires coordination or regulation. And the comparison is only as
good as the specified feasible set and welfare criterion, which the argument has to state.

**Where it is used.** `01` chapter 2 (the obsolescence game), `01` chapter 3 (the sparing
argument), `03` chapter 1.

### 2.5 The security dilemma

A **security dilemma** exists when the measures one state takes to make itself more secure
are indistinguishable, to its rivals, from measures that would make it more dangerous, so
that each state's defensive build-up lowers its rivals' security and provokes a
corresponding build-up. Three conditions are load-bearing: offence and defence cannot be
distinguished by the other side; there is no credible commitment device that would let both
sides stop; and the states prefer security to expansion, so the spiral is not driven by
aggression.

**What it is not.** It is not any arms race — an arms race driven by expansionist intent is
not a dilemma, it is a conflict. It is not a claim that the states are irrational: the
spiral is the equilibrium of rational, fearful players.

**Where it is used.** `03` chapter 1 (§4).

### 2.6 Legitimation and the credibility stock

**Legitimation** is `Λ(b)`, the fraction of the cost of force that believed culpability
removes: at `b = 0` an operation pays for itself or it does not; as belief rises, the
politically feasible set of operations widens.

**Credibility** is a depletable stock `k_i(t)`, bounded in `[0, κ]`, which regenerates at
rate `r` and is damaged by detected falsehood at `χ` per unit of exposed mass, with detection
hazard `μ`. A lie is an injection `s = x·k` — the product of mass and credibility — so
spending credibility is the price of being believed.

**What it is not.** It is not "propaganda works". The model's central result is that the
liar pays, that the reserve is finite, and that the defence against lying is a public good
among the states it protects, so it is under-provided.

**Where it is used.** `03` chapter 3, in full.

### 2.7 "What is not established"

Every document in the three tracks ends with a section of this name, or with an equivalent
list. It is not a disclaimer and it is not boilerplate: it is the list of things the document
uses and does not know, written so that a reader can price the conclusion.

**Rule:** consolidation may move such a section and may merge two of them, but it may not
shorten one, soften one, or drop an item. A caveat that disappears in an edit is the failure
mode this whole apparatus is built to catch, because it is invisible in the rendered output.

---

## 3. Reading a number

Five conventions decide whether two numbers can be compared. Each is stated once here and
applied in the chapters.

1. **Real or nominal.** Household state in the pension model is real (constant purchasing
   power of the base year); the regime model constructs the nominal return from the real one
   and the regime's inflation. AHV is indexed and BVG annuities are not, so the two are
   deflated differently. `01` chapter 4, §1.4, is the full convention.
2. **Stock or flow.** Capital, credibility and conflict memory are stocks; contributions,
   damage and adoption hazards are flows. A rate applied to the wrong one is off by the
   horizon.
3. **Per capita or aggregate.** The four-region simulation reports value capture aggregated
   *by value*, not as an unweighted mean of four shares; a region with a small value base
   cannot dominate the aggregate.
4. **Percentage or percentage point.** A conversion rate moving from 6.8% to 5.2% has fallen
   by 1.6 points, not by 1.6 per cent. The documents say which.
5. **The sign of a loss.** Loss is `(baseline − stress) / baseline`, so a positive number is
   worse. The convention is stated in `01` chapter 4, §3.2, and used in every table there.

---

## 4. The three tracks

| Track | File | The question | The constituents |
|---|---|---|---|
| **01** | [`01_LIFE_AND_RETIREMENT.md`](01_LIFE_AND_RETIREMENT.md) | What is a life for, and what does it cost to fund one? | Happiness and fear at work; forced obsolescence; innovative finance; economic regimes; early retirement |
| **02** | [`02_AI_ENGINEERING.md`](02_AI_ENGINEERING.md) | What does AI assistance do to the work and to the assurance of it? | AI as a catalyst; the resource, assurance and automation ties |
| **03** | [`03_GEOPOLITICS_AND_INFORMATION.md`](03_GEOPOLITICS_AND_INFORMATION.md) | How do blocs capture value, and how is belief manufactured? | The fourth class; extraction and the automation trap; information warfare; the case record |

The tracks share one spine: **value capture at three scales**. In `01` the scale is the
household — what a wage buys, what a pension funds, what a device rents from its owner. In
`02` it is the firm and the team — what assistance does to the work and to the ability to
assure it. In `03` it is the bloc — who captures the surplus of a supply chain, and who pays
for the belief that makes the capture legitimate.

A reader who wants one track should read it alone; the chapters are written to stand. A
reader who wants the argument should read `01` chapter 2 (the mechanism), `03` chapter 2
(the macro version of it), and `02` (the engineering version), in that order.

---

## 5. Change control

- Every correction to a number, a law of motion or a statutory parameter is recorded with the
  test that pins it and the caveat that survives it, in
  [`../documents/MATHEMATICAL_HARDENING_CHANGELOG.md`](../documents/MATHEMATICAL_HARDENING_CHANGELOG.md)
  and, for the review that produced the current structure, in
  [`../documents/REVIEW_FIX_LEDGER.md`](../documents/REVIEW_FIX_LEDGER.md).
- A parameter table in the code and the parameter table in the prose are the same table. If
  they disagree, the code's `provenance_table()` output is the version of record and the
  prose is wrong.
- A model output quoted in a chapter must be reproducible by the command the chapter names.
  A chapter that quotes a number no command produces is a draft, not a result.
