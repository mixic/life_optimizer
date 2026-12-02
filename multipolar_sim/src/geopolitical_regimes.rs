// Multipolar World Simulator
// Copyright (C) 2026 MILAN NIKOLIC
//
// This program is free software: you can redistribute it and/or modify
// it under the terms of the GNU General Public License as published by
// the Free Software Foundation, either version 3 of the License, or
// (at your option) any later version.
//
// This program is distributed in the hope that it will be useful,
// but WITHOUT ANY WARRANTY; without even the implied warranty of
// MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
// GNU General Public License for more details.
//
// You should have received a copy of the GNU General Public License
// along with this program.  If not, see <https://www.gnu.org/licenses/>.

//! Four-region Monte Carlo model of extraction, financialization, resource
//! nationalism, and automation-dampened development.
//!
//! This is the implementation of
//! `docs/03_GEOPOLITICS_AND_INFORMATION.md` (chapter 2) §2. The
//! document states the mechanism and the epistemic caveat; this module is where
//! the mechanism is made precise enough to interrogate, and its test module is
//! where the laws of motion are checked:
//!
//! 1. **Governance has a law of motion.** `g_i(t)` drifts towards institutional
//!    stability outside conflict and erodes during it, so the conflict trap is
//!    inside the model instead of being an exogenous constant.
//! 2. **The wage index is bounded and conflict bites.** `w_i(t)` is clamped to
//!    `[0.01, ceiling(g_i)]` with `ceiling = 0.55 + 0.45 g_i`, and an active
//!    conflict year multiplies the increment by a negative factor, so war
//!    stalls development instead of only raising the probability of nationalism.
//!    The governance-tied ceiling is what keeps the developed regions from
//!    pinning at 1.000 and making their trajectories uninformative.
//! 3. **Nationalism is reversible and remembers conflict for a while.** Adoption
//!    is a small annual hazard that rises with a *decaying* memory of lived
//!    conflict, and an active regime unwinds faster the longer the peace has
//!    lasted. A permanent multiplier would saturate adoption at 63-91 per cent
//!    regardless of what was happening, which is a property of the hazard and not
//!    of the world.
//! 4. **Local value capture adjusts rather than switching.** `local-share_i(t)`
//!    moves a fraction of the way towards its nationalist target each year, so
//!    the transfer is a policy that takes time to implement, not a step.
//! 5. **China starts below its own Lewis threshold.** The draft's initialisation
//!    left China at the threshold, so the automation switch could not move it;
//!    at 0.46 the transition is a question the model can answer.
//!
//! Run it with `--geo` from the crate's binary, or through the tests:
//!
//! ```text
//! cargo run -p multipolar_sim -- --geo --runs 10000 --automation-dampening 0.9
//! ```

use std::env;

/// How much of a conflict year's memory survives the next year. A memory of 1.0
/// falls to 0.10 after nine years of peace, so "prior conflict" is a property of
/// the recent past rather than of the whole horizon.
const CONFLICT_MEMORY_DECAY: f64 = 0.75;
/// Annual adoption hazard with no conflict memory at all.
const NATIONALISM_ADOPT_BASE: f64 = 0.012;
/// Additional annual adoption hazard per unit of conflict memory.
const NATIONALISM_ADOPT_PER_MEMORY: f64 = 0.22;
/// Speed at which local value capture moves towards its target, per year.
const LOCAL_SHARE_ADJUSTMENT: f64 = 0.35;
/// Wage-index ceiling at zero governance, and the extra headroom per unit of
/// governance: `ceiling = WAGE_CEILING_BASE + WAGE_CEILING_GOVERNANCE * g`.
const WAGE_CEILING_BASE: f64 = 0.55;
const WAGE_CEILING_GOVERNANCE: f64 = 0.45;

/// The four macro regions in the producer-consumer-automation game.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum RegionId {
    West,
    China,
    Emerging,
    Frontier,
}

impl RegionId {
    pub const ALL: [RegionId; 4] =
        [RegionId::West, RegionId::China, RegionId::Emerging, RegionId::Frontier];

    pub fn name(self) -> &'static str {
        match self {
            RegionId::West => "West",
            RegionId::China => "China",
            RegionId::Emerging => "Emerging",
            RegionId::Frontier => "Frontier",
        }
    }
}

/// Two-state financialization regime phi(t) controlling speculative extraction intensity.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum FinancializationRegime {
    Low,
    High,
}

impl FinancializationRegime {
    pub fn multiplier(self) -> f64 {
        match self {
            FinancializationRegime::Low => 1.0,
            FinancializationRegime::High => 1.6,
        }
    }
}

/// CLI and simulation configuration parameters.
#[derive(Debug, Clone)]
pub struct SimulationConfig {
    pub runs: usize,
    pub horizon_years: usize,
    pub seed: u64,
    /// Strength of automation's dampening effect on wage growth (0.0..=1.0).
    pub automation_dampening: f64,
    /// Annual growth rate of global automation share a(t).
    pub automation_growth_rate: f64,
    /// Upper cap on global automation share a(t).
    pub automation_cap: f64,
    /// Wage/development index threshold required for a Lewis transition.
    pub lewis_threshold: f64,
    /// Mean initial governance quality for the Frontier region.
    pub frontier_governance_mean: f64,
    /// Standard deviation of initial governance quality for the Frontier region.
    pub frontier_governance_sd: f64,
}

impl Default for SimulationConfig {
    fn default() -> Self {
        Self {
            runs: 10_000,
            horizon_years: 40,
            seed: 2026_1130,
            automation_dampening: 0.9,
            automation_growth_rate: 0.045,
            automation_cap: 0.85,
            lewis_threshold: 0.55,
            frontier_governance_mean: 0.35,
            frontier_governance_sd: 0.18,
        }
    }
}

impl SimulationConfig {
    /// Parses CLI flags from an iterator (e.g., `std::env::args().skip(2)`).
    pub fn from_args<I, S>(args: I) -> Result<Self, String>
    where
        I: IntoIterator<Item = S>,
        S: AsRef<str>,
    {
        let mut cfg = Self::default();
        let mut iter = args.into_iter().map(|s| s.as_ref().to_string());

        while let Some(flag) = iter.next() {
            let parse_val = |name: &str, v: Option<String>| -> Result<String, String> {
                v.ok_or_else(|| format!("Missing value after flag `{name}`"))
            };

            match flag.as_str() {
                "--runs" => {
                    let raw = parse_val("--runs", iter.next())?;
                    cfg.runs = raw
                        .parse::<usize>()
                        .map_err(|_| format!("Invalid --runs value: `{raw}`"))?;
                }
                "--horizon-years" => {
                    let raw = parse_val("--horizon-years", iter.next())?;
                    cfg.horizon_years = raw
                        .parse::<usize>()
                        .map_err(|_| format!("Invalid --horizon-years value: `{raw}`"))?;
                }
                "--seed" => {
                    let raw = parse_val("--seed", iter.next())?;
                    cfg.seed =
                        raw.parse::<u64>().map_err(|_| format!("Invalid --seed value: `{raw}`"))?;
                }
                "--automation-dampening" => {
                    let raw = parse_val("--automation-dampening", iter.next())?;
                    cfg.automation_dampening = raw
                        .parse::<f64>()
                        .map_err(|_| format!("Invalid --automation-dampening value: `{raw}`"))?;
                }
                "--frontier-governance-mean" => {
                    let raw = parse_val("--frontier-governance-mean", iter.next())?;
                    cfg.frontier_governance_mean = raw.parse::<f64>().map_err(|_| {
                        format!("Invalid --frontier-governance-mean value: `{raw}`")
                    })?;
                }
                "--frontier-governance-sd" => {
                    let raw = parse_val("--frontier-governance-sd", iter.next())?;
                    cfg.frontier_governance_sd = raw
                        .parse::<f64>()
                        .map_err(|_| format!("Invalid --frontier-governance-sd value: `{raw}`"))?;
                }
                other => return Err(format!("Unknown flag `{other}`")),
            }
        }

        cfg.validate()?;
        Ok(cfg)
    }

    pub fn from_env() -> Result<Self, String> {
        // argv[1] is `--geo`, which this module's parser does not own.
        Self::from_args(env::args().skip(2))
    }

    pub fn validate(&self) -> Result<(), String> {
        if self.runs == 0 {
            return Err("--runs must be greater than 0".into());
        }
        if self.horizon_years == 0 {
            return Err("--horizon-years must be greater than 0".into());
        }
        if !(0.0..=1.0).contains(&self.automation_dampening) {
            return Err("--automation-dampening must be in [0.0, 1.0]".into());
        }
        if !(0.0..=1.0).contains(&self.frontier_governance_mean) {
            return Err("--frontier-governance-mean must be in [0.0, 1.0]".into());
        }
        if self.frontier_governance_sd < 0.0 {
            return Err("--frontier-governance-sd must be non-negative".into());
        }
        Ok(())
    }
}

/// Per-region state in a single simulation path.
#[derive(Debug, Clone)]
pub struct RegionState {
    pub id: RegionId,
    /// Wage / development index w_i(t) in [0.0, 1.0].
    pub wage: f64,
    /// Institutional governance quality g_i(t) in [0.0, 1.0].
    pub governance: f64,
    /// Resource-rent share of GDP rho_i.
    pub resource_rent_share: f64,
    /// Baseline share of produced value retained locally.
    pub base_local_share: f64,
    /// Additional local value-capture boost when resource nationalism is active.
    pub nationalism_boost: f64,
    /// Whether resource nationalism is currently active.
    pub nationalist_active: bool,
    /// Decaying memory of lived conflict, in `[0, 1]`: `1` in a conflict year,
    /// multiplied by [`CONFLICT_MEMORY_DECAY`] in every year of peace. It is what
    /// the adoption hazard reads, so the response to conflict fades instead of
    /// lasting forever.
    pub conflict_memory: f64,
    /// Current share of produced value retained locally, in `[0, 0.95]`. A state
    /// variable with its own law of motion rather than a function of the
    /// nationalism flag: capture is a policy that takes years to implement.
    pub local_share: f64,
    /// Total years spent in active conflict over the simulation.
    pub conflict_years: usize,
    /// Whether wage >= lewis_threshold was reached.
    pub achieved_lewis_transition: bool,
    /// Cumulative value-capture totals across the horizon.
    pub cum_producer_value: f64,
    pub cum_intermediary_value: f64,
    pub cum_automation_value: f64,
}

impl RegionState {
    fn make(
        id: RegionId,
        wage: f64,
        governance: f64,
        resource_rent_share: f64,
        base_local_share: f64,
        nationalism_boost: f64,
        achieved_lewis_transition: bool,
    ) -> Self {
        Self {
            id,
            wage,
            governance,
            resource_rent_share,
            base_local_share,
            nationalism_boost,
            nationalist_active: false,
            conflict_memory: 0.0,
            local_share: base_local_share,
            conflict_years: 0,
            achieved_lewis_transition,
            cum_producer_value: 0.0,
            cum_intermediary_value: 0.0,
            cum_automation_value: 0.0,
        }
    }

    pub fn initial(id: RegionId, _rng: &mut Rng) -> Self {
        match id {
            // The West starts below its own governance-tied ceiling, so the
            // trajectory between the two is observable instead of being pinned at
            // the top of the index from year one.
            RegionId::West => Self::make(id, 0.76, 0.85, 0.04, 0.72, 0.05, true),
            // The draft initialised China at the Lewis threshold, where the
            // automation switch cannot move it. Below the threshold the transition
            // becomes a question the model can answer.
            RegionId::China => Self::make(id, 0.46, 0.62, 0.08, 0.64, 0.10, false),
            RegionId::Emerging => Self::make(id, 0.24, 0.50, 0.18, 0.52, 0.14, false),
            RegionId::Frontier => Self::make(id, 0.12, 0.35, 0.42, 0.38, 0.18, false),
        }
    }

    /// The wage index the region's institutional quality can support. Output per
    /// worker is bounded by the institutions that organise it, so this is a
    /// ceiling on the index rather than a target: a region whose governance
    /// erodes keeps the wage it has but stops gaining.
    pub fn wage_ceiling(&self) -> f64 {
        (WAGE_CEILING_BASE + WAGE_CEILING_GOVERNANCE * self.governance).clamp(0.05, 1.0)
    }

    /// The local value share the region is heading for: its base plus the
    /// nationalist boost when resource nationalism is active.
    pub fn target_local_share(&self) -> f64 {
        let bonus = if self.nationalist_active { self.nationalism_boost } else { 0.0 };
        (self.base_local_share + bonus).clamp(0.0, 0.95)
    }
}

/// Summary statistics across all Monte Carlo paths for one region.
#[derive(Debug, Clone)]
pub struct RegionSummary {
    pub region: RegionId,
    pub conflict_years_p10: f64,
    pub conflict_years_median: f64,
    pub conflict_years_p90: f64,
    pub lewis_transition_prob: f64,
    pub nationalism_active_prob: f64,
    pub final_wage_p10: f64,
    pub final_wage_median: f64,
    pub final_wage_p90: f64,
    pub value_share_producer: f64,
    pub value_share_intermediary: f64,
    pub value_share_automation: f64,
    /// Total value produced over the horizon, CHF-normalised by rho_i(1+w_i).
    /// Carried so that the four regions can be aggregated by value and not by
    /// the unweighted mean of four shares.
    pub total_value: f64,
}

/// Aggregates the four regions' value capture by value, for the chapter's table.
pub fn aggregate_value_capture(report: &SimulationReport) -> (f64, f64, f64) {
    let total: f64 = report.regions.iter().map(|r| r.total_value).sum();
    let total = total.max(f64::EPSILON);
    let p: f64 = report.regions.iter().map(|r| r.value_share_producer * r.total_value).sum();
    let i: f64 = report.regions.iter().map(|r| r.value_share_intermediary * r.total_value).sum();
    let a: f64 = report.regions.iter().map(|r| r.value_share_automation * r.total_value).sum();
    (p / total, i / total, a / total)
}

/// Complete simulation output across all four regions.
#[derive(Debug, Clone)]
pub struct SimulationReport {
    pub config: SimulationConfig,
    pub final_automation_share: f64,
    pub regions: [RegionSummary; 4],
}

/// Logistic sigmoid function.
#[inline]
pub fn logistic(x: f64) -> f64 {
    1.0 / (1.0 + (-x).exp())
}

/// The memory law: a conflict year sets the memory to one, a year of peace
/// discounts it by [`CONFLICT_MEMORY_DECAY`].
///
/// Extracted so the law can be tested on its own rather than only through a
/// path: the point of the memory is that "prior conflict" stops being permanent,
/// and a test that could only observe it through a thousand random paths would be
/// testing the paths.
#[inline]
pub fn next_conflict_memory(memory: f64, in_conflict: bool) -> f64 {
    (memory.max(0.0) * CONFLICT_MEMORY_DECAY).max(if in_conflict { 1.0 } else { 0.0 })
}

/// Advances one region by a single year `t` given financialization multiplier `phi`
/// and global automation share `automation_share`.
pub fn step_region(
    region: &mut RegionState,
    phi: f64,
    automation_share: f64,
    cfg: &SimulationConfig,
    rng: &mut Rng,
) {
    // 1. Resource nationalism: a hazard that reads the *decaying* memory of conflict, and an
    // exit that is faster the longer the peace has lasted. Both sides are functions of state,
    // so the share is not an absorbing fixed point; an adoption hazard that ignored the
    // memory would saturate at whatever 1 - (1 - h)^T happens to be.
    let memory = region.conflict_memory;
    if region.nationalist_active {
        // High governance and low speculative pressure can ease nationalist export
        // restrictions, and peace itself unwinds them: the longer since the last conflict,
        // the likelier the regime is to come down.
        let base_unwind = if phi <= 1.05 && region.governance > 0.65 { 0.06 } else { 0.015 };
        let unwind_prob = (base_unwind + 0.10 * (1.0 - memory)).clamp(0.0, 0.5);
        if rng.next_f64() < unwind_prob {
            region.nationalist_active = false;
        }
    } else {
        let adopt_prob =
            (NATIONALISM_ADOPT_BASE + NATIONALISM_ADOPT_PER_MEMORY * memory).clamp(0.0, 0.65);
        if rng.next_f64() < adopt_prob {
            region.nationalist_active = true;
        }
    }

    // 2. External extraction pressure and conflict probability.
    let nat_discount = if region.nationalist_active { 0.25 } else { 0.0 };
    let extraction_pressure = region.resource_rent_share * phi * (1.0 - nat_discount);

    let logit = 3.2 * region.resource_rent_share * (1.0 - region.governance)
        + 1.4 * extraction_pressure
        - 2.0 * region.governance
        - 1.5;
    let in_conflict = rng.next_f64() < logistic(logit);

    if in_conflict {
        region.conflict_years += 1;
    }
    // Memory: a conflict year sets it to one, a year of peace discounts it. The maximum
    // keeps a conflict that is still happening from being discounted in the same step.
    region.conflict_memory = next_conflict_memory(memory, in_conflict);

    // 3. Governance drift: slow institutional improvement outside conflict, erosion during conflict.
    let governance_delta = if in_conflict {
        -0.025 * (1.0 + region.resource_rent_share)
    } else {
        0.004 * (1.0 - region.governance)
    };
    region.governance = (region.governance + governance_delta).clamp(0.02, 0.99);

    // 4. Wage growth with automation dampening, an active conflict penalty, and a ceiling
    // set by governance. The increment is capped by the headroom to that ceiling, so a
    // region at its institutional limit stays there instead of being pushed through it, and
    // a wage already above a fallen ceiling is never forced down by the cap itself.
    let bargaining_factor = (1.0 - cfg.automation_dampening * automation_share).max(0.05);
    let governance_factor = 1.0 + 0.3 * region.governance;
    let conflict_wage_multiplier = if in_conflict { -0.35 } else { 1.0 };

    let raw_wage_delta = 0.018 * bargaining_factor * governance_factor * conflict_wage_multiplier;
    let headroom = (region.wage_ceiling() - region.wage).max(0.0);
    let increment = raw_wage_delta.min(headroom).max(-region.wage);
    region.wage = (region.wage + increment).clamp(0.01, 1.0);

    if region.wage >= cfg.lewis_threshold {
        region.achieved_lewis_transition = true;
    }

    // 5. Local value capture adjusts towards its target instead of switching to it: a
    // nationalist export restriction takes years to legislate and to enforce, so the share
    // retained locally is a state with its own law of motion.
    let target = region.target_local_share();
    region.local_share = (region.local_share
        + LOCAL_SHARE_ADJUSTMENT * (target - region.local_share))
        .clamp(0.0, 0.95);

    // 6. Value capture triad: producer vs. consumer/financial vs. automation-capital owners.
    let total_value = region.resource_rent_share * (1.0 + region.wage);
    let local_val = total_value * region.local_share;
    let remainder = (total_value - local_val).max(0.0);

    let automation_val = remainder * automation_share;
    let intermediary_val = (remainder - automation_val).max(0.0);

    region.cum_producer_value += local_val;
    region.cum_intermediary_value += intermediary_val;
    region.cum_automation_value += automation_val;
}

/// Runs the full Monte Carlo simulation across all configured paths.
pub fn run_simulation(cfg: SimulationConfig) -> SimulationReport {
    cfg.validate().expect("invalid simulation config");

    let mut rng = Rng::new(cfg.seed);

    let mut conflict_years_hist: [Vec<f64>; 4] = [
        Vec::with_capacity(cfg.runs),
        Vec::with_capacity(cfg.runs),
        Vec::with_capacity(cfg.runs),
        Vec::with_capacity(cfg.runs),
    ];
    let mut final_wages_hist: [Vec<f64>; 4] = [
        Vec::with_capacity(cfg.runs),
        Vec::with_capacity(cfg.runs),
        Vec::with_capacity(cfg.runs),
        Vec::with_capacity(cfg.runs),
    ];
    let mut lewis_hits = [0usize; 4];
    let mut nationalist_end_hits = [0usize; 4];
    let mut sum_producer = [0.0f64; 4];
    let mut sum_intermediary = [0.0f64; 4];
    let mut sum_automation = [0.0f64; 4];
    let mut final_automation_acc = 0.0f64;

    for _run in 0..cfg.runs {
        let mut regions = [
            RegionState::initial(RegionId::West, &mut rng),
            RegionState::initial(RegionId::China, &mut rng),
            RegionState::initial(RegionId::Emerging, &mut rng),
            RegionState::initial(RegionId::Frontier, &mut rng),
        ];

        // Draw Frontier governance from configured mean/sd so sensitivity can be tested directly.
        let frontier_g = (cfg.frontier_governance_mean
            + cfg.frontier_governance_sd * rng.next_normal_01())
        .clamp(0.02, 0.99);
        regions[3].governance = frontier_g;

        let mut regime = if rng.next_f64() < 0.35 {
            FinancializationRegime::High
        } else {
            FinancializationRegime::Low
        };
        let mut automation_share = 0.08_f64.min(cfg.automation_cap);

        for _year in 0..cfg.horizon_years {
            // Two-state Markov transition for financialization regime.
            regime = match regime {
                FinancializationRegime::Low => {
                    if rng.next_f64() < 0.85 {
                        FinancializationRegime::Low
                    } else {
                        FinancializationRegime::High
                    }
                }
                FinancializationRegime::High => {
                    if rng.next_f64() < 0.65 {
                        FinancializationRegime::High
                    } else {
                        FinancializationRegime::Low
                    }
                }
            };

            let phi = regime.multiplier();

            for r in &mut regions {
                step_region(r, phi, automation_share, &cfg, &mut rng);
            }

            automation_share =
                (automation_share * (1.0 + cfg.automation_growth_rate)).min(cfg.automation_cap);
        }

        final_automation_acc += automation_share;

        for (idx, r) in regions.iter().enumerate() {
            conflict_years_hist[idx].push(r.conflict_years as f64);
            final_wages_hist[idx].push(r.wage);
            if r.achieved_lewis_transition {
                lewis_hits[idx] += 1;
            }
            if r.nationalist_active {
                nationalist_end_hits[idx] += 1;
            }
            sum_producer[idx] += r.cum_producer_value;
            sum_intermediary[idx] += r.cum_intermediary_value;
            sum_automation[idx] += r.cum_automation_value;
        }
    }

    let runs_f = cfg.runs as f64;
    let summaries: [RegionSummary; 4] = std::array::from_fn(|idx| {
        let (c10, c50, c90) = percentiles(&mut conflict_years_hist[idx]);
        let (w10, w50, w90) = percentiles(&mut final_wages_hist[idx]);

        let total_val =
            (sum_producer[idx] + sum_intermediary[idx] + sum_automation[idx]).max(f64::EPSILON);

        RegionSummary {
            region: RegionId::ALL[idx],
            conflict_years_p10: c10,
            conflict_years_median: c50,
            conflict_years_p90: c90,
            lewis_transition_prob: lewis_hits[idx] as f64 / runs_f,
            nationalism_active_prob: nationalist_end_hits[idx] as f64 / runs_f,
            final_wage_p10: w10,
            final_wage_median: w50,
            final_wage_p90: w90,
            value_share_producer: sum_producer[idx] / total_val,
            value_share_intermediary: sum_intermediary[idx] / total_val,
            value_share_automation: sum_automation[idx] / total_val,
            total_value: total_val,
        }
    });

    SimulationReport {
        config: cfg,
        final_automation_share: final_automation_acc / runs_f,
        regions: summaries,
    }
}

/// Renders the report as the table the document's results section shows.
///
/// The layout is deliberately the one a reader of the chapter expects: one row
/// per region, then the three value-capture shares, so that a re-run can be
/// compared with the published numbers line by line.
pub fn render(report: &SimulationReport) -> String {
    let mut out = String::new();
    out.push_str(&format!(
        "four-region simulation: {} runs, {} years, seed {}, dampening {:.2}, final automation share {:.3}\n\n",
        report.config.runs,
        report.config.horizon_years,
        report.config.seed,
        report.config.automation_dampening,
        report.final_automation_share
    ));
    out.push_str(&format!(
        "{:<9}{:>12}{:>12}{:>10}{:>8}{:>10}{:>10}{:>10}\n",
        "region", "conflict p10", "median", "p90", "lewis", "wage p10", "median", "p90"
    ));
    for r in &report.regions {
        out.push_str(&format!(
            "{:<9}{:>12.1}{:>12.1}{:>10.1}{:>8.1}{:>10.3}{:>10.3}{:>10.3}\n",
            r.region.name(),
            r.conflict_years_p10,
            r.conflict_years_median,
            r.conflict_years_p90,
            100.0 * r.lewis_transition_prob,
            r.final_wage_p10,
            r.final_wage_median,
            r.final_wage_p90
        ));
    }
    out.push_str("\nvalue capture (producer / intermediary / automation-capital)\n");
    for r in &report.regions {
        out.push_str(&format!(
            "{:<9}{:>8.1}%{:>8.1}%{:>8.1}%   nationalism at end {:>5.1}%\n",
            r.region.name(),
            100.0 * r.value_share_producer,
            100.0 * r.value_share_intermediary,
            100.0 * r.value_share_automation,
            100.0 * r.nationalism_active_prob
        ));
    }
    let (p, i, a) = aggregate_value_capture(report);
    out.push_str(&format!(
        "{:<9}{:>8.1}%{:>8.1}%{:>8.1}%   (aggregated by value)\n",
        "all",
        100.0 * p,
        100.0 * i,
        100.0 * a
    ));
    out
}

/// Entry point for `--geo`: parse this module's own flags, run, print.
pub fn run_cli() {
    let cfg = match SimulationConfig::from_env() {
        Ok(cfg) => cfg,
        Err(err) => {
            eprintln!("error: {err}");
            eprintln!(
                "usage: --geo [--runs N] [--horizon-years N] [--seed N] \
                 [--automation-dampening X] [--frontier-governance-mean X] \
                 [--frontier-governance-sd X]"
            );
            std::process::exit(2);
        }
    };
    let report = run_simulation(cfg);
    print!("{}", render(&report));
}

/// Computes P10, median (P50), and P90 in place via sorting.
fn percentiles(values: &mut [f64]) -> (f64, f64, f64) {
    values.sort_by(|a, b| a.total_cmp(b));
    let at = |q: f64| -> f64 {
        if values.is_empty() {
            return 0.0;
        }
        let pos = q * (values.len() - 1) as f64;
        let lo = pos.floor() as usize;
        let hi = pos.ceil() as usize;
        let frac = pos - lo as f64;
        values[lo] * (1.0 - frac) + values[hi] * frac
    };
    (at(0.10), at(0.50), at(0.90))
}

/// Deterministic SplitMix64 pseudo-random number generator.
#[derive(Debug, Clone)]
pub struct Rng {
    state: u64,
}

impl Rng {
    pub fn new(seed: u64) -> Self {
        Self { state: if seed == 0 { 0x9E37_79B9_7F4A_7C15 } else { seed } }
    }

    pub fn next_u64(&mut self) -> u64 {
        self.state = self.state.wrapping_add(0x9E37_79B9_7F4A_7C15);
        let mut z = self.state;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58_476D_1CE4_E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D0_49BB_1331_11EB);
        z ^ (z >> 31)
    }

    /// Uniform float in [0.0, 1.0).
    pub fn next_f64(&mut self) -> f64 {
        const SCALE: f64 = 1.0 / ((1u64 << 53) as f64);
        ((self.next_u64() >> 11) as f64) * SCALE
    }

    /// Standard normal draw N(0, 1) via Box-Muller transform.
    pub fn next_normal_01(&mut self) -> f64 {
        let u1 = self.next_f64().max(1e-12);
        let u2 = self.next_f64();
        (-2.0 * u1.ln()).sqrt() * (2.0 * std::f64::consts::PI * u2).cos()
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn cli_parses_custom_parameters() {
        let cfg = SimulationConfig::from_args([
            "--runs",
            "500",
            "--horizon-years",
            "25",
            "--seed",
            "42",
            "--automation-dampening",
            "0.4",
            "--frontier-governance-mean",
            "0.5",
            "--frontier-governance-sd",
            "0.1",
        ])
        .expect("valid args should parse");

        assert_eq!(cfg.runs, 500);
        assert_eq!(cfg.horizon_years, 25);
        assert_eq!(cfg.seed, 42);
        assert!((cfg.automation_dampening - 0.4).abs() < 1e-12);
        assert!((cfg.frontier_governance_mean - 0.5).abs() < 1e-12);
        assert!((cfg.frontier_governance_sd - 0.1).abs() < 1e-12);
    }

    #[test]
    fn automation_dampening_lowers_frontier_lewis_probability() {
        let low_damp = run_simulation(SimulationConfig {
            runs: 2_000,
            horizon_years: 40,
            seed: 123,
            automation_dampening: 0.0,
            ..SimulationConfig::default()
        });

        let high_damp = run_simulation(SimulationConfig {
            runs: 2_000,
            horizon_years: 40,
            seed: 123,
            automation_dampening: 0.9,
            ..SimulationConfig::default()
        });

        let frontier_low = low_damp.regions[3].lewis_transition_prob;
        let frontier_high = high_damp.regions[3].lewis_transition_prob;
        assert!(
            frontier_high < frontier_low,
            "expected higher automation dampening ({frontier_high}) to lower Lewis transition prob vs ({frontier_low})"
        );
    }

    #[test]
    fn value_capture_shares_sum_to_one() {
        let report = run_simulation(SimulationConfig {
            runs: 500,
            horizon_years: 20,
            seed: 7,
            ..SimulationConfig::default()
        });

        for r in &report.regions {
            let sum =
                r.value_share_producer + r.value_share_intermediary + r.value_share_automation;
            assert!((sum - 1.0).abs() < 1e-9, "shares did not sum to 1.0: {sum}");
        }
    }

    #[test]
    fn nationalism_does_not_saturate() {
        // A permanent prior-conflict multiplier drove adoption to 63-91 per cent with almost
        // no state dependence. With a decaying memory the share has to track what is
        // happening now: no region may approach certainty, and the region that lives in
        // conflict must still be distinguishable from the one that does not.
        let report = run_simulation(SimulationConfig {
            runs: 2_000,
            horizon_years: 40,
            seed: 11,
            ..SimulationConfig::default()
        });
        for region in &report.regions {
            assert!(
                region.nationalism_active_prob < 0.90,
                "{} saturated at the end of the horizon: {}",
                region.region.name(),
                region.nationalism_active_prob
            );
        }
        let west = report.regions[0].nationalism_active_prob;
        let frontier = report.regions[3].nationalism_active_prob;
        assert!(
            frontier > west + 0.15,
            "the conflict-ridden region should differ from the peaceful one: {frontier} vs {west}"
        );
    }

    /// The memory law: one conflict year is remembered for about a decade, not forever.
    #[test]
    fn conflict_memory_decays_after_peace() {
        assert_eq!(next_conflict_memory(0.0, true), 1.0, "a conflict year is fully remembered");
        assert_eq!(next_conflict_memory(0.4, true), 1.0, "and overrides an older memory");
        let mut memory = 1.0;
        for _ in 0..3 {
            memory = next_conflict_memory(memory, false);
        }
        assert!(
            (memory - CONFLICT_MEMORY_DECAY.powi(3)).abs() < 1e-12,
            "three years of peace should discount the memory three times, got {memory}"
        );
        for _ in 0..20 {
            memory = next_conflict_memory(memory, false);
        }
        assert!(memory < 0.01, "twenty years of peace should all but forget the conflict");
    }

    /// Local value capture is a state with a law of motion, not a step on a flag.
    #[test]
    fn local_share_moves_towards_its_target() {
        let mut rng = Rng::new(99);
        let cfg = SimulationConfig::default();
        let mut region = RegionState::initial(RegionId::Frontier, &mut rng);
        let before = region.local_share;
        assert!((before - region.base_local_share).abs() < 1e-12);

        step_region(&mut region, 1.0, 0.10, &cfg, &mut rng);
        let target = region.target_local_share();
        let expected = before + LOCAL_SHARE_ADJUSTMENT * (target - before);
        assert!(
            (region.local_share - expected).abs() < 1e-12,
            "local share {} should have moved a fixed fraction towards {target}",
            region.local_share
        );
        assert!(region.local_share <= 0.95);
    }

    /// The wage index is capped by governance, so a developed region's trajectory is not
    /// pinned at the top of the index and the four regions remain comparable.
    #[test]
    fn the_wage_ceiling_keeps_trajectories_informative() {
        let report = run_simulation(SimulationConfig {
            runs: 400,
            horizon_years: 40,
            seed: 5,
            ..SimulationConfig::default()
        });
        for region in &report.regions {
            assert!(
                region.final_wage_p90 <= 1.0,
                "{} exceeded the index: {}",
                region.region.name(),
                region.final_wage_p90
            );
        }
        let saturated = report.regions.iter().filter(|r| r.final_wage_median >= 0.995).count();
        assert!(
            saturated <= 1,
            "the ceiling should keep at most the frontier region pinned, {saturated} were"
        );

        // And a step never pushes a region through its ceiling: the wage can exceed a ceiling
        // that has fallen (institutions erode, the wage does not), but it cannot *grow* while
        // it is at or above one. That is the invariant, stated as "no higher than the larger
        // of the current ceiling and its own previous value".
        let mut rng = Rng::new(17);
        let cfg = SimulationConfig::default();
        let mut region = RegionState::initial(RegionId::West, &mut rng);
        for _ in 0..40 {
            let before = region.wage;
            step_region(&mut region, 1.0, 0.08, &cfg, &mut rng);
            let bound = before.max(region.wage_ceiling());
            assert!(
                region.wage <= bound + 1e-12,
                "wage {} grew past the ceiling bound {bound}",
                region.wage
            );
        }
    }

    #[test]
    fn wage_index_stays_inside_its_domain() {
        let report = run_simulation(SimulationConfig {
            runs: 200,
            horizon_years: 40,
            seed: 3,
            ..SimulationConfig::default()
        });
        for r in &report.regions {
            assert!((0.01..=1.0).contains(&r.final_wage_p10));
            assert!((0.01..=1.0).contains(&r.final_wage_p90));
        }
    }
}
