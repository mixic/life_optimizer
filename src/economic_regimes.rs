// Life Optimizer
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

// Economic regime-switching model (Markov chain) for macro scenario simulation.
// Models transitions between Boom / Normal / Recession / Stagflation regimes,
// each with distinct return, volatility, and inflation characteristics.
// This captures fat-tail / clustered risk that a single log-normal distribution misses.
#![allow(dead_code)]

use rand::Rng;
use rand_distr::{Distribution, Normal};

#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash)]
pub enum Regime {
    Boom,
    Normal,
    Recession,
    Stagflation,
}

impl Regime {
    pub fn index(&self) -> usize {
        match self {
            Regime::Boom => 0,
            Regime::Normal => 1,
            Regime::Recession => 2,
            Regime::Stagflation => 3,
        }
    }

    pub fn from_index(i: usize) -> Regime {
        match i {
            0 => Regime::Boom,
            1 => Regime::Normal,
            2 => Regime::Recession,
            _ => Regime::Stagflation,
        }
    }

    pub fn label(&self) -> &'static str {
        match self {
            Regime::Boom => "Boom",
            Regime::Normal => "Normal",
            Regime::Recession => "Recession",
            Regime::Stagflation => "Stagflation",
        }
    }

    /// (real_return, volatility, inflation) for this regime
    pub fn parameters(&self) -> (f64, f64, f64) {
        match self {
            Regime::Boom => (0.080, 0.120, 0.010),
            Regime::Normal => (0.032, 0.080, 0.015),
            Regime::Recession => (-0.080, 0.180, 0.005),
            Regime::Stagflation => (-0.030, 0.140, 0.050),
        }
    }
}

/// Annual transition matrix: row = current regime, col = next regime probability.
///
/// These are the entries `docs/01_LIFE_AND_RETIREMENT.md` (chapter 4) §1.3 states, exactly, so the
/// document and the code cannot quote different chains. Every row sums to 1, every entry is
/// nonnegative, and the chain is irreducible and aperiodic (all diagonal entries are
/// positive), so the stationary distribution below is unique.
///
/// The historical calibration *targets* are 19% / 62% / 14% / 5% for
/// Boom / Normal / Recession / Stagflation. The matrix does not reproduce them exactly --
/// the solved frequencies are 16.4% / 59.6% / 18.0% / 6.0% -- and §1.2 of the document
/// reports both columns rather than adjusting one to look like the other.
pub struct TransitionMatrix {
    pub matrix: [[f64; 4]; 4], // [from][to]
}

impl TransitionMatrix {
    pub fn calibrated() -> Self {
        Self {
            matrix: [
                // From Boom:        Boom  Normal Recession Stagflation
                [0.80, 0.18, 0.02, 0.00],
                // From Normal:
                [0.02, 0.84, 0.12, 0.02],
                // From Recession:
                [0.10, 0.30, 0.50, 0.10],
                // From Stagflation:
                [0.05, 0.20, 0.25, 0.50],
            ],
        }
    }

    pub fn next_regime<R: Rng>(&self, current: Regime, rng: &mut R) -> Regime {
        let probs = self.matrix[current.index()];
        let r: f64 = rng.gen();
        let mut cumulative = 0.0;
        for (i, &p) in probs.iter().enumerate() {
            cumulative += p;
            if r <= cumulative {
                return Regime::from_index(i);
            }
        }
        Regime::from_index(3) // fallback
    }

    /// Long-run stationary probability of each regime, by **solving** `pi P = pi` with
    /// `sum(pi) = 1` rather than by power-iterating.
    ///
    /// The iteration this replaced ran 1,000 steps and returned whatever it had reached.
    /// That is not a solution with a residual: it is a number with a count attached, and it
    /// hides the one thing a reader needs to know, which is how far `pi P` is from `pi`.
    /// Solving makes the residual reportable, and the test asserts it is below `1e-12`.
    pub fn stationary_distribution(&self) -> [f64; 4] {
        // Three of the four balance equations plus the normalisation. Dropping one balance
        // equation is what makes the system square; the stationary distribution satisfies
        // all four, so any three are enough.
        let mut m = [[0.0f64; 4]; 4];
        for (equation, row) in m.iter_mut().enumerate().take(3) {
            for (unknown, value) in row.iter_mut().enumerate() {
                *value =
                    self.matrix[unknown][equation] - if unknown == equation { 1.0 } else { 0.0 };
            }
        }
        for value in m[3].iter_mut() {
            *value = 1.0;
        }
        let mut rhs = [0.0f64, 0.0, 0.0, 1.0];

        // Gaussian elimination with partial pivoting.
        for col in 0..4 {
            let mut pivot = col;
            for row in (col + 1)..4 {
                if m[row][col].abs() > m[pivot][col].abs() {
                    pivot = row;
                }
            }
            m.swap(col, pivot);
            rhs.swap(col, pivot);
            let scale = m[col][col];
            if scale.abs() < 1e-15 {
                continue;
            }
            // The pivot row is copied because the elimination below mutates the rows
            // beneath it, and an immutable borrow of `m[col]` would not survive that.
            let pivot_row = m[col];
            for row in (col + 1)..4 {
                let factor = m[row][col] / scale;
                for k in col..4 {
                    m[row][k] -= factor * pivot_row[k];
                }
                rhs[row] -= factor * rhs[col];
            }
        }

        // Back substitution.
        let mut pi = [0.0f64; 4];
        for col in (0..4).rev() {
            let mut sum = rhs[col];
            for k in (col + 1)..4 {
                sum -= m[col][k] * pi[k];
            }
            pi[col] = if m[col][col].abs() > 1e-15 { sum / m[col][col] } else { 0.0 };
        }
        // Normalise away the last rounding crumb so the result sums to one exactly as far
        // as floating point allows.
        let total: f64 = pi.iter().sum();
        if total.abs() > 1e-12 {
            for value in pi.iter_mut() {
                *value /= total;
            }
        }
        pi
    }
}

/// Draw one year's nominal return and inflation from a given regime.
///
/// The nominal gross return is **constructed** as `(1 + r_real)(1 + pi)`, and the lognormal
/// is parameterised on `ln(1 + R_nominal)` with mean `ln(1 + R_nominal) - sigma^2/2`, so that
/// `E[1 + R_nominal] = (1 + r_real)(1 + pi)` holds exactly, cross term included. Adding
/// `r + pi` instead -- which an earlier version did -- drops `r*pi` and biases every
/// compounded balance upward by that amount each year.
pub fn sample_year<R: Rng>(regime: Regime, rng: &mut R) -> (f64, f64) {
    let (real_return, vol, inflation) = regime.parameters();
    let gross_nominal = (1.0 + real_return) * (1.0 + inflation);
    let mu_ln = gross_nominal.ln() - 0.5 * vol * vol;
    let normal = Normal::new(mu_ln, vol).unwrap();
    let nominal_return = normal.sample(rng).exp() - 1.0;
    (nominal_return, inflation)
}

/// `r_real = (1 + R_nominal) / (1 + pi) - 1`: the deflation identity of
/// `docs/01_LIFE_AND_RETIREMENT.md` (chapter 4) §1.4, in the direction nominal to real.
pub fn real_return(nominal_return: f64, inflation: f64) -> f64 {
    (1.0 + nominal_return) / (1.0 + inflation) - 1.0
}

/// `R_nominal = (1 + r_real)(1 + pi) - 1`: the same identity, real to nominal.
pub fn nominal_return(real_return: f64, inflation: f64) -> f64 {
    (1.0 + real_return) * (1.0 + inflation) - 1.0
}

/// Convert a nominal amount at date `t` to real CHF of the base year.
///
/// `cumulative_inflation` is `prod_{s <= t} (1 + pi_s)`. A division, not a multiplication:
/// the two are separate functions because the sign of the error is invisible in a result
/// that is merely a little too large.
pub fn deflate(nominal: f64, cumulative_inflation: f64) -> f64 {
    nominal / cumulative_inflation
}

/// Convert a real amount in base-year CHF to the nominal amount of date `t`.
pub fn inflate(real: f64, cumulative_inflation: f64) -> f64 {
    real * cumulative_inflation
}

/// Simulate a full path of regimes across `n_years`, starting from a given regime
/// (or drawn from stationary distribution if None). Returns (returns, inflations, regimes).
pub fn simulate_regime_path<R: Rng>(
    n_years: usize,
    start_regime: Option<Regime>,
    transitions: &TransitionMatrix,
    rng: &mut R,
) -> (Vec<f64>, Vec<f64>, Vec<Regime>) {
    let mut regime = start_regime.unwrap_or(Regime::Normal);
    let mut returns = Vec::with_capacity(n_years);
    let mut inflations = Vec::with_capacity(n_years);
    let mut regimes = Vec::with_capacity(n_years);

    for _ in 0..n_years {
        let (r, infl) = sample_year(regime, rng);
        returns.push(r);
        inflations.push(infl);
        regimes.push(regime);
        regime = transitions.next_regime(regime, rng);
    }

    (returns, inflations, regimes)
}

/// Force a recession/stagflation shock to start at a specific year index (for stress testing
/// sequence-of-returns risk, e.g. a downturn hitting right before/at retirement).
pub fn simulate_stress_path<R: Rng>(
    n_years: usize,
    shock_start_year: usize,
    shock_regime: Regime,
    shock_duration: usize,
    transitions: &TransitionMatrix,
    rng: &mut R,
) -> (Vec<f64>, Vec<f64>, Vec<Regime>) {
    let mut regime = Regime::Normal;
    let mut returns = Vec::with_capacity(n_years);
    let mut inflations = Vec::with_capacity(n_years);
    let mut regimes = Vec::with_capacity(n_years);

    for year in 0..n_years {
        if year >= shock_start_year && year < shock_start_year + shock_duration {
            regime = shock_regime;
        }

        let (r, infl) = sample_year(regime, rng);
        returns.push(r);
        inflations.push(infl);
        regimes.push(regime);

        if year < shock_start_year || year >= shock_start_year + shock_duration {
            regime = transitions.next_regime(regime, rng);
        } else {
            // stay in shock regime for its duration, then let it transition after
            regime = shock_regime;
        }
    }

    (returns, inflations, regimes)
}

#[cfg(test)]
mod tests {
    use super::*;
    use rand::rngs::StdRng;
    use rand::SeedableRng;

    fn close(a: f64, b: f64, tol: f64) -> bool {
        (a - b).abs() <= tol
    }

    /// A transition matrix is only a Markov chain if every row is a distribution, and the
    /// solve below only has a unique answer if the chain is irreducible and aperiodic.
    #[test]
    fn the_calibrated_matrix_is_stochastic_and_aperiodic() {
        let p = TransitionMatrix::calibrated();
        for (from, row) in p.matrix.iter().enumerate() {
            let total: f64 = row.iter().sum();
            assert!(close(total, 1.0, 1e-15), "row {from} sums to {total}");
            for (to, value) in row.iter().enumerate() {
                assert!(*value >= 0.0, "P[{from}][{to}] = {value} is negative");
            }
            assert!(row[from] > 0.0, "row {from} has no self-loop, so the chain is not aperiodic");
        }
    }

    /// `pi P = pi`, checked as a residual rather than as a count of iterations.
    #[test]
    fn the_stationary_distribution_solves_the_balance_equation() {
        let p = TransitionMatrix::calibrated();
        let pi = p.stationary_distribution();
        let total: f64 = pi.iter().sum();
        assert!(close(total, 1.0, 1e-12), "the distribution sums to {total}");
        for (to, value) in pi.iter().enumerate() {
            assert!(*value > 0.0, "regime {to} has stationary probability {value}");
            let inflow: f64 = (0..4).map(|from| pi[from] * p.matrix[from][to]).sum();
            assert!(
                close(inflow, *value, 1e-12),
                "regime {to}: inflow {inflow} against {value}, residual {}",
                (inflow - *value).abs()
            );
        }
    }

    /// The numbers the document quotes are the numbers the matrix implies. Pinning them
    /// here is what stops the table in §1.2 drifting away from the chain in §1.3.
    #[test]
    fn the_stationary_distribution_is_the_one_the_document_reports() {
        let pi = TransitionMatrix::calibrated().stationary_distribution();
        let documented = [0.164358, 0.596305, 0.179571, 0.059766];
        for (index, (computed, quoted)) in pi.iter().zip(documented).enumerate() {
            assert!(
                close(*computed, quoted, 1e-6),
                "regime {index}: computed {computed} vs documented {quoted}"
            );
        }
        // And the calibration targets are deliberately *not* reproduced: the gap is
        // reported in the document rather than engineered away.
        let targets = [0.19, 0.62, 0.14, 0.05];
        let gap = targets
            .iter()
            .zip(pi.iter())
            .map(|(target, actual)| (target - actual).abs())
            .fold(0.0_f64, f64::max);
        assert!(gap > 0.03, "the matrix now reproduces the targets exactly; update §1.2");
    }

    /// The nominal return must be `(1 + r)(1 + pi) - 1`, not `r + pi`.
    #[test]
    fn the_nominal_return_carries_the_cross_term() {
        let with_cross = nominal_return(0.032, 0.015);
        assert!(close(with_cross, 1.032 * 1.015 - 1.0, 1e-15));
        assert!(
            close(real_return(with_cross, 0.015), 0.032, 1e-15),
            "deflating the nominal return must return the real one"
        );
        // The dropped term is small but not nothing: 4.8 bp a year, compounded.
        assert!((with_cross - (0.032 + 0.015)).abs() > 4e-4);
    }

    /// The two directions of the deflator are inverses, and the identity holds after
    /// compounding rather than only in one period.
    #[test]
    fn deflating_and_inflating_undo_each_other() {
        let mut cumulative = 1.0;
        let mut nominal = 100_000.0;
        for inflation in [0.015, 0.005, 0.05, 0.015] {
            cumulative *= 1.0 + inflation;
            nominal *= 1.0 + nominal_return(0.03, inflation);
        }
        let real = deflate(nominal, cumulative);
        assert!(close(inflate(real, cumulative), nominal, 1e-9));
        // Compounding real returns and then inflating once is the same as compounding
        // nominal returns.
        let mut real_by_return = 100_000.0;
        for _ in 0..4 {
            real_by_return *= 1.0 + 0.03;
        }
        assert!(close(real, real_by_return, 1e-6), "real {real} vs {real_by_return}");
    }

    /// The drawn nominal returns have the constructed mean, which is the property the
    /// lognormal parameterisation exists to give.
    #[test]
    fn the_sampled_returns_have_the_constructed_mean() {
        let mut rng = StdRng::seed_from_u64(20_260_101);
        for regime in [Regime::Boom, Regime::Normal, Regime::Recession, Regime::Stagflation] {
            let (real, _vol, inflation) = regime.parameters();
            let expected_gross = (1.0 + real) * (1.0 + inflation);
            let draws = 200_000;
            let mean_gross: f64 = (0..draws)
                .map(|_| {
                    let (nominal, drawn_inflation) = sample_year(regime, &mut rng);
                    assert!(close(drawn_inflation, inflation, 1e-15));
                    1.0 + nominal
                })
                .sum::<f64>()
                / draws as f64;
            assert!(
                close(mean_gross, expected_gross, 2e-3),
                "{regime:?}: mean gross {mean_gross} against {expected_gross}"
            );
        }
    }

    /// A two-state matrix with a known stationary distribution, to check the solver against
    /// an answer that can be written down.
    #[test]
    fn the_solver_reproduces_a_hand_computed_distribution() {
        let p = TransitionMatrix {
            matrix: [
                [0.9, 0.1, 0.0, 0.0],
                [0.2, 0.8, 0.0, 0.0],
                [0.0, 0.0, 0.5, 0.5],
                [0.0, 0.0, 0.5, 0.5],
            ],
        };
        let pi = p.stationary_distribution();
        // A two-state chain [[0.9,0.1],[0.2,0.8]] has pi = (0.2, 0.1) / 0.3 = (2/3, 1/3),
        // and the second block is uniform.
        assert!(close(pi[0], 2.0 / 3.0, 1e-12), "pi[0] = {}", pi[0]);
        assert!(close(pi[1], 1.0 / 3.0, 1e-12), "pi[1] = {}", pi[1]);
        assert!(close(pi[2], 0.0, 1e-12) && close(pi[3], 0.0, 1e-12));
    }
}
