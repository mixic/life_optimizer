# Mathematical and statutory hardening: what changed, and what still is not established

*Companion to three chapters of the consolidated tracks — information warfare
([`../docs/03_GEOPOLITICS_AND_INFORMATION.md`](../docs/03_GEOPOLITICS_AND_INFORMATION.md)
chapter 3), economic regimes ([`../docs/01_LIFE_AND_RETIREMENT.md`](../docs/01_LIFE_AND_RETIREMENT.md)
chapter 4) and early retirement (same guide, chapter 5) — and to the code that implements
them. Every entry below is a fix that was applied, with the test that pins it and the caveat
that survives it. Nothing here is a plan; if an item is in this file it is in the code and the
build fails without it.*

The three chapters each carry their own correction list in place (information warfare §2.7,
economic regimes §1.2–§1.4, early retirement §7.1). This file is the single cross-document
record, so a reader who wants the delta rather than the argument does not have to read three
papers.

---

## 1. The one-line summary of each workstream

| Workstream | The defect | The fix |
|---|---|---|
| A. Information warfare | Two equations shared the number **(24)**; several proofs leaned on parameter domains never stated (`0 < r ≤ κ`, `Σ` irreducible, `n ≥ 3` for the `2σ` ring, the interior-vs-floor target); Theorem 6's corner case had its **direction reversed** | Renumbered (25)/(26); domains stated once in §2.7 and used in the proofs; the tangency at `δμ = 4χe⁻²` stated as a contact rather than an extremum; the large-`δ` corner is `T → 0`, not `T → ∞` |
| B. Economic scenarios | The four-state chain's quoted steady state **[19, 62, 14, 5]%** is not its stationary distribution; real and nominal CHF were mixed without a convention; the pension-loss formula divided by the **adequacy floor** instead of the baseline and changed sign between text and tables; the deferral increment was a hard-coded table | Exact `π = πP` solve (**16.4 / 59.6 / 18.0 / 6.0%**) with residual `< 1e-12`; a §1.4 units convention implemented as `real_return` / `deflate` / `inflate`; one loss convention, `(baseline − stress)/baseline`, positive = worse; `conversion_rate_at_age(base, age, increment, reduction)` |
| C. Early retirement | AHVG Art. 10 bridge contributions were **computed and never charged**; Art. 40a Abs. 3 relief was **stated and never applied**; the second pillar was **one tier** so 6.8% was applied above the mandatory ceiling; the three-step withdrawal cap was **described and not modelled**; same-year aggregation was **not applied**; `terminal_wealth_weight`'s sign lived only in prose | Charged, applied, split, modelled, aggregated and tested — see §4 |

---

## 2. Workstream A — `INFORMATION_WARFARE.md`, `multipolar_sim/src/information.rs`

### 2.1 Equation numbering

- The second `(24)` — the expected instalment damage `Φ(T)` in Theorem 6 — is now **(25)**,
  and the stationary condition `χz*²e^(−z*) = δμ` is **(26)**. The proof's internal reference
  moved with it. No other label changed, so `(1)`–`(23)` keep the numbers any external
  reference to them already uses.
- The audit's request was to renumber and shift "cleanly"; shifting every later label was not
  needed because nothing after `(24)` existed. The figure captions do not quote equation
  numbers, so nothing else had to move.

### 2.2 Domains the proofs use and the document now states

| Domain | Where it is needed | What breaks without it |
|---|---|---|
| `0 < r ≤ κ` | Theorem 2a's pathwise coupling | The unclipped drift `z(1 − r/κ) + r` has slope `1 − r/κ < 0` when `r > κ`, the clip does not restore the order, and the coupling can reverse within one step |
| `β(x) < r` for an interior target | Corollary 2.1 | The reversion target `κ(1 − β/r)` is negative above the break-even, the floor is absorbing, and "the stock reverts toward" is false rather than merely small |
| `Σ` irreducible (A7) | Theorem 3(i)–(iii) | A block-triangular `Σ` still has a Perron root, but the Perron vector is not strictly positive and `1/(1 − ρ)` is the multiplier of one class, not of the system |
| `n ≥ 3` for a `2σ` ring | §8's ring radius | At `n = 2` the two edge weights are the same matrix entry and the radius is `σ` |
| `G(E) > 0`, `C(E) = C₀ + κE > 0`, `E > 0` | Theorem 5(ii) | The elasticity `η_C = Eκ/C` is stated against **total** cost; using `C₀` changes the sign condition |

Tests: `the_coupling_needs_regeneration_no_faster_than_the_ceiling`,
`the_reversion_target_is_interior_only_below_the_break_even_lie`,
`a_reducible_contamination_graph_is_detected_rather_than_assumed`,
`the_ring_radius_is_twice_sigma_from_three_nodes_and_sigma_at_two`,
`the_credibility_stock_stays_inside_its_clip`.

### 2.3 Theorem 6's corner, which was backwards

The statement said that above the critical time cost `δμ > 4χe⁻²` the optimum is the corner
`T* → ∞` — the bloc "never stops dribbling". The algebra says the opposite. With `z = μM/T`,
`dJ/dz` has the sign of `H(z) = χz²e^(−z) − δμ`; above the critical value `H < 0` everywhere,
so `dJ/dz < 0` everywhere, so `J` is **decreasing in `z`**, i.e. **increasing in `T`**, and
the optimum is the smallest admissible `T` — one concentrated claim (`T = 1` in the discrete
problem). Dribbling forever is the *other* corner: `δ → 0` sends the interior root `z* → 0`,
hence `T* → ∞`.

The boundary case `δμ = 4χe⁻²` is a **tangency**: `H ≤ 0` with `H(2) = H′(2) = 0`, so `J′`
touches zero at `z = 2` and never changes sign. Calling it an interior extremum was wrong in
the same way that calling a saddle a minimum is wrong — the first-order condition holds and
the conclusion does not follow.

Tests: `the_instalment_boundary_is_a_tangency_and_the_corner_concentrates` (and the existing
interior-optimum test, whose message no longer says "unbounded"). `--verify` checks the same
two facts numerically before the figure is drawn.

### 2.4 New implementation surface, and why it is not decoration

- `CredibilityParams::domains_are_valid()` reports the Theorem 2a domain instead of asserting it.
- `CredibilityParams::has_interior_reversion_target(x)` separates Corollary 2.1's interior
  target from the absorbed floor.
- `Influence::is_irreducible()` decides A7 by strong connectivity of the *off-diagonal*
  support, in both directions.
- `instalment_critical_time_cost()` names the boundary that was a literal `4.0 * damage *
  exp(−2)` in two places.

### 2.5 What is still not established in A

- The **numbers** in Theorem 6 are illustrative; `χ` has no measured effect size, and the
  document says so in §6.1. The correction changes the *direction* of a comparative static,
  not the calibration.
- The `2σ` ring is a shape chosen to dial a spectral radius, not a measurement of any media
  system.
- `is_irreducible()` is a support test; it does not report *which* classes exist, so a caller
  that wants the classwise multiplier still has to find them.

---

## 3. Workstream B — `ECONOMIC_SCENARIOS.md`, `src/economic_regimes.rs`

### 3.1 The stationary distribution is solved

`π = πP` is now solved as a 4×4 linear system (three balance equations plus `Σπ = 1`) with
partial pivoting, not approximated by 1,000 power iterations. The exact result is

```
π = (0.164358, 0.596305, 0.179571, 0.059766)
```

with `‖πP − π‖∞ = 1.1e-16`. The document reports the calibration **target** (19 / 62 / 14 / 5)
and the **solved** frequency (16.4 / 59.6 / 18.0 / 6.0) side by side rather than adjusting
one until it looks like the other. The largest gap is Recession (+4 points), and the reason
is visible in the matrix: the Normal row's 12% outflow and the Boom row's 2% outflow add to
the Recession row's 50% persistence.

The code matrix was **not** the document's matrix before this change (the code used
`[0.50, 0.35, 0.10, 0.05]` in its Boom row). The code now uses the document's `P`, so the
specification and the implementation are the same object.

Tests: `the_calibrated_matrix_is_stochastic_and_aperiodic`,
`the_stationary_distribution_solves_the_balance_equation`,
`the_stationary_distribution_is_the_one_the_document_reports`,
`the_solver_reproduces_a_hand_computed_distribution` (a two-block chain with `π = (2/3, 1/3)`).

### 3.2 Units, stated once and implemented

`§1.4` of the document now says: household state is **real**, regime parameters are **real**,
the nominal return is **constructed** as `(1 + r)(1 + π)`, deflating is a **division** by the
cumulative index, and the two pillars are indexed differently — AHV to prices and wages (real
constant), BVG fixed nominal (real decaying). Three consequences, all fixed in code:

1. `sample_year` parameterised the lognormal on `ln(1 + R_nominal) − σ²/2`, so
   `E[1 + R] = (1 + r)(1 + π)` **including** the cross term. The old `r + π` dropped it.
2. The regime simulation's contributions are now multiplied by the price index at the start
   of each service year, so a constant **real** contribution is what compounds. A constant
   nominal contribution shrinks in real terms over a 35-year career.
3. The adequacy check compares **real BVG + real AHV** against the real need. It previously
   added a deflated BVG annuity to a nominal AHV figure, and the drawdown treated the AHV as
   a fixed nominal amount even though it is indexed.

Tests: `the_nominal_return_carries_the_cross_term`, `deflating_and_inflating_undo_each_other`,
`the_sampled_returns_have_the_constructed_mean`.

### 3.3 The loss convention, one sign everywhere

The formula was

```
Pension Loss (%) = (P_min^baseline − P_T^stress) / P_min^baseline
```

which divides a *difference* by the **adequacy floor** rather than by the baseline it is a
difference from, and then appears in the tables with a minus sign in front. It is now

```
Loss(%) = (P^baseline − P^stress) / P^baseline × 100,     positive = worse
```

and the same convention is used in §3.2, §5.1, §5.2 and in `mc_display::print_stress_test_result`.
The quality-of-life score was quoted as `72/100` against a 0–10 implementation; it is now
`7.0/10` with the coverage ratio beside it.

The worked example's numbers were rebuilt so they are arithmetically consistent with one
another and with the adequacy condition: a stress **median** of CHF 3,400 against a CHF 3,000
floor is compatible with 78% adequacy, whereas the old text paired a CHF 4,350 target with a
CHF 4,200 median and 78% adequacy, which cannot all be true. The baseline is 4,200, the
stress 3,400, the loss 19.0%, the capital loss 18.8%, and the document explains why the two
percentages differ (the AHV component is unchanged by the market shock).

### 3.4 The deferral schedule is a formula

`deferred_retirement_factor` was a nine-arm `match` with the numbers written in. It is now
`conversion_rate_at_age(base_rate, age, deferral_increment, early_reduction)`, with both
slopes declared constants (`DEFERRAL_INCREMENT_PER_YEAR = 0.002`,
`EARLY_DRAW_REDUCTION_PER_YEAR = 0.002`). The defaults reproduce the familiar schedule
(6.8 / 7.0 / 7.2 / … / 7.8%), and the early-draw slope was **aligned with
`early_retirement.rs`**, which used 0.002 while the regime model implied about 0.006 — two
models in one crate pricing the same early retirement differently. The alignment lowers the
early-draw penalty in the regime model; 63 is now 6.4% rather than 5.5%.

Test: `the_conversion_schedule_is_parameterised_not_tabulated` (which also asserts the two
crates agree on the slope).

### 3.5 What is still not established in B

- The four-state chain and its return/inflation parameters remain a **declared calibration**,
  not an estimate. The stationary distribution is now exact *given* the matrix; the matrix is
  still a judgement.
- The `P_min = CHF 3,000` floor and the `CHF 4,000` lifestyle target in §5 are declared for
  the worked example; the code takes them from `ConsumptionTiers` and the document says so.
- The stress test forces a 3-year window; it is a scenario, not a probability statement about
  where crises occur.

---

## 4. Workstream C — `EARLY_RETIREMENT.md`, `src/early_retirement.rs`, `src/simplex.rs`

### 4.1 AHVG Art. 10 bridge contributions are charged

`project` already computed the statutory range; it now also charges
`ahv_non_employed_annual_assumed` (default: the statutory **minimum**, CHF 530) in every
bridge year, and `evaluate_strategy` subtracts it from the committed income so the shortfall
test sees it. The range is still reported, and the CLI prints both the range and the charge.

The amount is a **lower bound**: AHVG Art. 10 is a table assessed on wealth and rental income
(AHVV Art. 28), which the model does not observe, so charging the floor is the honest choice
and saying so is the point.

Test: `bridge_year_ahv_contributions_reach_the_shortfall_test` — a cap-less household's
shortfall rises by exactly five years of the charge.

### 4.2 AHVG Art. 40a Abs. 3 relief is applied

Where the average annual income is below twice the minimum annual pension (CHF 32,760 on the
2026 figures), the reduction itself is cut by 40%: 6.8% a year becomes 4.08%. The career
average is not observed, so the **insured income at retirement** is the declared proxy, and
`Entitlements::ahv_low_income_relief_applied` records the decision.

Test: `the_low_income_relief_cuts_the_early_draw_penalty` (and the default household, at
CHF 120,000, must **not** receive it).

### 4.3 The second pillar is two tiers, and 6.8% is a shadow floor

Capital is tracked as **mandatory** (insured salary up to the CHF 90,720 upper limit, less
the CHF 26,460 coordination deduction) and **extra-mandatory** (salary above the limit). The
annuity is

```
max(capital · applied_rate, mandatory_capital · statutory_rate)
```

which is the shadow calculation: it is why a fund applying 5.22% to the whole assets and a
6.8% statutory floor can both be lawful, and it is reported as
`bvg_applied_rate` / `bvg_shadow_annuity` rather than blended.

`--conversion-rate` now maps to `bvg_applied_conversion_rate` (the fund's rate), not to
`bvg_conversion_rate` (the statute's). The earlier mapping printed the two rates swapped.

Tests: `the_bvg_tiers_and_the_shadow_calculation` (both regimes: floor binds at 3.0%, applied
rate wins at 5.0%).

### 4.4 Part-time contributions were multiplied by the employment fraction twice

`insured` was built from `salary · work_fraction` and the contribution was then multiplied by
`work_fraction` again, charging a 50% employee 25% of the contribution. Fixed; the ratio of
two capitals now equals the ratio of the two insured salaries.

Test: `part_time_work_scales_the_second_pillar_once`.

### 4.5 The three-step cap is modelled, exactly

BVG Art. 13a Abs. 2 caps second-pillar capital at three withdrawal steps. That is a
**cardinality** constraint, so the problem is not a linear program and `src/simplex.rs` says
so in its module documentation rather than being handed a relaxation and asked for an answer.
`optimise_withdrawal_steps` solves it exactly: the marginal cost of a franc in year `y` is
`T′(base_y + x)`, nondecreasing in `base_y`, so the optimal support is the `max_steps` years
with the lowest committed income and water-filling over those years is optimal.
`WithdrawalPlan::capital_benefit_steps` reports the count.

Tests: `the_step_cap_bounds_the_capital_benefit_years` (cap enforced, tax ≥ uncapped, whole
capital still placed) and `a_step_capped_plan_matches_a_brute_force_search` (exhaustive search
over every permitted support on a five-year instance).

**Caveat.** The cap is applied to the *discretionary* spread, not to the consumption floor.
The model has one pot and no cash bucket, so a plan that needs twenty years of spending would
be made infeasible by a cap that in life is met by taking one lump sum. This is stated in the
document (§2.5) and in the CLI's closing caveat rather than hidden.

### 4.6 Same-year aggregation across pillars and spouses

`TaxTreatment::capital_benefit_tax(second_pillar, third_pillar, spouse)` taxes the **sum** at
the separate capital tariff (DBG Art. 38, StHG Art. 11 Abs. 3). The progressive tariff means
the aggregated bill exceeds the pillar-by-pillar one, and
`separately_taxed_capital_benefit` is exposed so the difference can be shown rather than
asserted.

Test: `same_year_capital_benefits_are_aggregated`.

### 4.7 `terminal_wealth_weight`: the sign, in code

The objective is `U = consumption + w · terminal_wealth`. Therefore:

- `w = 1`: indifference between consuming a franc and leaving it; terminal wealth does not
  enter `U` and the penalty is zero.
- `w = 0`: the terminal pot is worthless.
- **Raising `w` raises the value of leaving money and therefore lowers the penalty on
  over-saving.** The penalty is `(1 − w) · W`.

`Preferences::objective`, `Preferences::over_saving_penalty`,
`Preferences::marginal_value_of_terminal_wealth` and `Preferences::penalises_over_saving`
make this executable, and `RiskProfile::objective` takes the terminal-wealth statistic as an
**argument** so a ranking cannot silently value the lucky tail mean.

Test: `the_terminal_wealth_weight_is_a_reward_and_the_penalty_its_complement`, which asserts
both directions.

### 4.8 What is still not established in C

- **The bridge contribution's amount.** The statute's table depends on wealth and rental
  income; the model charges its CHF 530 floor and reports the CHF 26,500 ceiling. The bridge
  cost is therefore a lower bound.
- **The low-income proxy.** AHVG Art. 40a Abs. 3 refers to the average income over the
  contribution years; the model uses the insured income at retirement.
- **The three-step cap inside the risk sweep.** Enforced on the discretionary schedule only
  (§4.5).
- **The cantonal tariff** remains a declared shape (DBG Art. 38 gives the federal fifth; the
  cantonal scale is a stand-in in that shape).
- **The fund's regulations** are still parameters, not derivations: the applied conversion
  rate, the early-draw reduction, the deferral increment and the crediting rate all come from
  the `Vorsorgereglement`.
- **The career average income** and the **mortality spread** remain declared.

---

## 5. How to reproduce the checks

```sh
cargo test -p life-optimizer                       # the library and the integration suite
cargo test -p multipolar_sim                       # the information-warfare theorems
cargo test -p multipolar_sim information::         # only that module
cargo test -p life-optimizer --test early_retirement   # 33 tests
cargo test -p life-optimizer --lib economic_regimes    # 7 tests
python tools/plot_information_warfare.py --verify  # the figure's defining equations, and the binary
```

`--verify` re-checks the ring radius at `n = 3..8` and at `n = 2`, the instalment tangency
and the corner direction, and the credibility clip, before it draws anything. Every number
quoted in the three documents is either printed by one of those runs or marked as declared.

---

## 6. Scope note

This file records corrections to three documents and their code. It does not claim that the
models are now correct in any absolute sense: each of the three remains conditional on a
declared calibration, and §2.5, §3.5 and §4.8 list what those conditions are. The standard
applied here is narrower and checkable — that no equation is numbered twice, that no proof
uses a hypothesis the document does not state, that no quoted distribution is inconsistent
with the matrix that generates it, that no unit is mixed without a stated convention, that no
statutory charge is described and then omitted, and that every one of those claims is pinned
by a test rather than by a sentence.
