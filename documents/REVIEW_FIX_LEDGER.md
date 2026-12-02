# Review-fix ledger

*What the post-review revision changed, item by item, with the check that pins each change.
Written from the diff rather than from memory.*

The review named four workstreams. Workstream 1's first three documents had already been
corrected in the preceding revision, and this ledger records that work as done with its tests
rather than repeating it; Workstream 1's fourth document, and Workstreams 2 and 3, are new in
this revision. Every claim below is checkable in the repository at the commit that carries
this file.

---

## Workstream 1 — mathematical, statistical and statutory fixes

### `INFORMATION_WARFARE.md` — done in the preceding revision, verified here

| Item | Status | Where | Pinned by |
|---|---|---|---|
| Duplicate equation label (24) | Fixed: the instalment damage is (25), the stationary condition (26) | 03 Chapter 3, §3.7 | label scan finds (1)–(26), unique and ordered |
| Domains `0 < r ≤ κ`, interior vs floor target, `Σ` irreducible, `n ≥ 3` for `2σ`, `η_C` on total cost | Stated in one place and used in the proofs | 03 Chapter 3, §2.7 | `the_coupling_needs_regeneration_no_faster_than_the_ceiling`, `the_reversion_target_is_interior_only_below_the_break_even_lie`, `a_reducible_contamination_graph_is_detected_rather_than_assumed`, `the_ring_radius_is_twice_sigma_from_three_nodes_and_sigma_at_two` |
| The `δμ = 4χe⁻²` boundary | Stated as a tangency, not an interior extremum; the large-δ corner is `T → 0` | 03 Chapter 3, §3.7 | `the_instalment_boundary_is_a_tangency_and_the_corner_concentrates`; `--verify` |

### `ECONOMIC_SCENARIOS.md` — done in the preceding revision, verified here

| Item | Status | Where | Pinned by |
|---|---|---|---|
| Stationary distribution consistent with `P` | Solved exactly: `(0.164358, 0.596305, 0.179571, 0.059766)`, residual `1.1e-16` | 01 Chapter 4, §1.2–§1.3 | `the_stationary_distribution_solves_the_balance_equation` |
| Real vs nominal CHF units | A §1.4 convention implemented as `real_return` / `deflate` / `inflate`; the lognormal carries the cross term | 01 Chapter 4, §1.4 | `the_nominal_return_carries_the_cross_term`, `deflating_and_inflating_undo_each_other` |
| §3.2 loss formula and §5.1–§5.2 signs | Loss is `(baseline − stress)/baseline`, positive = worse, in text, tables and CLI | 01 Chapter 4, §3.2, §5 | CLI `print_stress_test_result`; the worked example is arithmetic-consistent |
| BVG deferral increments parameterised | `conversion_rate_at_age(base, age, deferral, reduction)`, shared with the early-retirement model | 01 Chapter 4, §4.2 | `the_conversion_schedule_is_parameterised_not_tabulated` |

### `EARLY_RETIREMENT.md` — done in the preceding revision, verified here

| Item | Status | Where | Pinned by |
|---|---|---|---|
| AHVG Art. 10 bridge contributions | Charged, not merely reported; the range is still reported, so the charge is a lower bound | 01 Chapter 5, §2.2 | `bridge_year_ahv_contributions_reach_the_shortfall_test` |
| AHVG Art. 40a Abs. 3 low-income relief | Applied against a declared proxy for the career average | 01 Chapter 5, §2.2, §4 table | `the_low_income_relief_cuts_the_early_draw_penalty` |
| Mandatory vs extra-mandatory BVG, applied vs statutory rates | Two tiers; annuity is `max(capital · applied, mandatory · statutory)`, the shadow calculation | 01 Chapter 5, §2.2, §4.3 | `the_bvg_tiers_and_the_shadow_calculation` |
| Same-year aggregation (DBG 38 / StHG 11.3) | `TaxTreatment::capital_benefit_tax` taxes the sum | 01 Chapter 5, §2.5 | `same_year_capital_benefits_are_aggregated` |
| BVG Art. 13a Abs. 2 three-step cap | Cardinality constraint solved exactly, with the support-ordering proof | 01 Chapter 5, §2.5 | `the_step_cap_bounds_the_capital_benefit_years`, `a_step_capped_plan_matches_a_brute_force_search` |
| `terminal_wealth_weight` sign | `U = consumption + w · terminal`; the penalty is `(1 − w)W`; a higher `w` is a reward | 01 Chapter 5, §7.1 | `the_terminal_wealth_weight_is_a_reward_and_the_penalty_its_complement` |

### `Extraction_Financialization_and_the_Automation_Trap.md` — new in this revision

| Item | Status | Where | Pinned by |
|---|---|---|---|
| Explicit law of motion for `g_i(t)` | Was present; kept and documented | 03 Chapter 2, §2 | `the_wage_ceiling_keeps_trajectories_informative` (governance drives the ceiling) |
| Explicit law of motion for `local-share_i(t)` | **New**: partial adjustment `s ← s + 0.35(target − s)`, clamped at 0.95 | 03 Chapter 2, §2 | `local_share_moves_towards_its_target` |
| Wage clamping and conflict penalty | Clamp `[0.01, ceiling(g)]`, increment limited by headroom, `−0.35` in a conflict year | 03 Chapter 2, §2 | `the_wage_ceiling_keeps_trajectories_informative` |
| Nationalism adoption/reversal calibrated so it does not saturate | **New**: decaying conflict memory (`0.75`/yr) drives adoption `0.012 + 0.22 m`, and the exit rises with the peace dividend `+0.10(1 − m)` | 03 Chapter 2, §2 | `conflict_memory_decays_after_peace`, `nationalism_does_not_saturate` |
| Baseline wage initialisation informative | **New**: West starts at 0.76 and every region is capped by its governance; the final-wage table now spans 0.71–0.94 rather than pinning three regions at 1.000 | 03 Chapter 2, §4 | `the_wage_ceiling_keeps_trajectories_informative` |

The re-run with the new laws, seed 2026_1130, 10,000 paths of 40 years: Frontier Lewis
probability 15.6% against 25.3% with damping off (factor 1.62); nationalism at the horizon
24.2 / 39.5 / 54.3 / 83.0 per cent by region; final wages 0.911–0.930 (West) down to
0.212–0.601 (Frontier). The chapters' §4–§8 were rewritten to those numbers and the earlier
factor-of-twelve claim is explicitly withdrawn.

---

## Workstream 2 — editorial polish, epistemic hygiene, links

| Item | Status | How it was checked |
|---|---|---|
| First-person and drafting phrasing | Removed throughout the ten. The claims reference keeps every source-access caveat, converted to the impersonal voice ("the report could not be retrieved") rather than softened or dropped | a scan for `\bI\b` / `\bmy\b` over the ten now finds only the identity matrix `(1 − λ)·I` |
| "Draft" narrative in the Extraction chapter | Replaced by a statement of the model as implemented plus a "what changed" account; no "first draft" references remain | `grep -i draft` over the ten returns one factual "an earlier version" |
| Broken figure links | Six image links in `AI_AS_CATALYST.md` (5) and `INFORMATION_WARFARE.md` (1) were written relative to `documents/`, where no `figures/` directory exists. Retargeted to `../figures/` | link scan: 0 broken among the ten |
| Stale CLI examples | `pension` required `--retirement-needs` and was shown without it; `--glide-path` does not exist. Both replaced with commands that run, and the glide-path/buffer strategies are described as scenario analysis rather than a flag | both commands executed |
| `.md` vs `.MD` | The two `.MD` files (`PHILOSOPHICAL_SOCIOLOGICAL_ASPECTS.MD`, `PLATOS_TRIPARITITE_ORDER_AND_HAPPINES.MD`) are referenced with their actual case. No case mismatch introduced by the move; the rebuilt links use the on-disk names | case-sensitive scan |
| Test and plotting references | Every `cargo test` invocation names a target that exists; every `python tools/plot_*.py` named exists | scan of fenced commands against `tests/` and `tools/` |
| "What is not established" sections | All retained, moved with their chapters. No item removed | paragraph-coverage check (459/459) plus manual read of the three sections |

---

## Workstream 3 — consolidation

| Item | Status | Where |
|---|---|---|
| Shared epistemic labels `[Measured]` / `[Model]` / `[Normative/Assumed]` | Defined, with the mapping to the code's `Provenance` enum and five rules for their use | [`../docs/FOUNDATIONS.md`](../docs/FOUNDATIONS.md) §1 |
| Canonical definitions of the recurring concepts | Technofeudalism and cloud rent; the fourth class; Jevons and rebound; Pareto-inferior equilibrium; the security dilemma; legitimation and the credibility stock; the "what is not established" rule | `FOUNDATIONS.md` §2 |
| Unit and sign conventions stated once | Real vs nominal, stock vs flow, per-capita vs aggregate, percentage point vs per cent, the loss sign | `FOUNDATIONS.md` §3 |
| Three thematic guides | `01_LIFE_AND_RETIREMENT.md` (5 chapters), `02_AI_ENGINEERING.md` (1 chapter + 1 connective), `03_GEOPOLITICS_AND_INFORMATION.md` (4 chapters) | [`../docs/`](../docs/) |
| All tables, proofs and caveats retained | Chapters are the source text with headings demoted and links retargeted; the build verified 197/197 headings and 459/459 long paragraphs against the originals | the consolidation build (a one-off script, not kept: re-running it against the redirect stubs would produce empty chapters) |
| Legacy paths navigable | Each of the ten is now a redirect stub naming its chapter; `INDEX.md` maps every path | [`INDEX.md`](INDEX.md) |
| No duplicated concept explanations | Shared definitions live once in `FOUNDATIONS.md` and the guides link to them; where a chapter restates a concept because its argument depends on it, the restatement is retained and `FOUNDATIONS.md` is authoritative | `FOUNDATIONS.md` preamble |

**One judgement call.** The review's structure puts
`FASHION_FORCED_OBSOLENCE_AND_TECHNO_FEUDALISM.md` in both track 01 and track 02. Splitting it
would have left two incomplete halves, so the chapter lives whole in 01 (Chapter 2) and track
02 carries a connective chapter that states the engineering, assurance and resource
implications and links back. `INDEX.md` says so at the point where a reader would look.

---

## Verification

```sh
cargo test -q --workspace                    # all crates; 118 in multipolar_sim, 85 lib + integration in life-optimizer
cargo test -q -p multipolar_sim geopolitical # the extraction model's laws of motion
python tools/plot_information_warfare.py --verify
```

The consolidation build checked, before the sources were replaced by stubs:

- **197 headings** from the ten sources, all present in the guides, **0 missing**;
- **459 long paragraphs**, all present verbatim modulo link retargeting, **0 missing**;
- every relative link in `docs/` and in the stubs resolves to an existing file.

## What is not established after this revision

Unchanged, and deliberately so: `ρ` in the AI-productivity literature; `μ`, `χ`, the macro
cost of misinformation and the counterfactual in information warfare; every parameter of the
four-region extraction model; the cantonal capital-benefit tariff and the career-average
income in the pension model. The chapters' own "what is not established" sections remain the
version of record, and `docs/FOUNDATIONS.md` §2.7 makes shortening one a reportable defect.
