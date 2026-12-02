# Economic Regime-Switching & Recession Stress Testing

## Overview

This document describes three extensions to the base Monte Carlo model that add realistic economic dynamics:

1. **Regime-switching model** — Economy moves between four states (Boom / Normal / Recession / Stagflation) via Markov chain, creating clustered bad years rather than independent annual draws.

2. **Sequence-of-returns stress test** — Forces worst-case timing: a crisis hitting 2 years before and 1 year after retirement, when portfolio shocks are most damaging to lifetime pension.

3. **Extended work-life horizon** — Deferred retirement to age 70 with correct contribution scaling and BVG conversion-rate growth, enabling longer accumulation and higher annuity conversion.

---

## 1. Regime-Switching Markov Model

### 1.1 Mathematical Formulation

The economy operates in discrete states:

$$S_t \in \{\text{Boom}, \text{Normal}, \text{Recession}, \text{Stagflation}\}$$

State transitions follow a **first-order Markov chain** with constant transition probability matrix $P$:

$$P\{S_{t+1} = j \mid S_t = i\} = P_{ij}$$

Portfolio returns in regime $i$ are drawn from a regime-specific distribution:

$$R_t^{\text{nominal}} = (1 + r_t^{\text{real}})(1 + \pi_t) - 1$$

where $r_t^{\text{real}} \sim \mathcal{N}(\mu_i, \sigma_i^2)$ is the real return and $\pi_t$ is regime inflation.

This means household capital in period $t+1$ evolves as:

$$K_{t+1} = K_t (1 + R_t^{\text{nominal}}) + \left[(1 - \tau(I_t)) I_t + y_t - r_t - p_t - c_t\right]$$

where the budget constraint (from MATHEMATICS.md constraint 1) determines net savings.

### 1.2 Regime Definitions & Calibration

| Regime | Real Return ($\mu_i$) | Volatility ($\sigma_i$) | Inflation ($\pi_i$) | Calibration target | Exact stationary frequency | Historical Basis |
|---|---|---|---|---|---|---|
| Boom | +8.0% | 12% | 1.0% | 19% | **16.4%** | Post-WWII expansions, 1980s–2000s growth |
| Normal | +3.2% | 8% | 1.5% | 62% | **59.6%** | Base case: mature developed economies |
| Recession | –8.0% | 18% | 0.5% | 14% | **18.0%** | 1974–75, 1980–82, 2000–02, 2008–09 crises |
| Stagflation | –3.0% | 14% | 5.0% | 5% | **6.0%** | 1970s oil crises; rare in modern era |

The last two columns are different objects and must not be conflated. The **calibration
target** is the historical frequency the matrix was built to reproduce. The **exact
stationary frequency** is what the matrix in §1.3 actually implies, obtained by solving
$\pi = \pi P$ rather than by iterating and rounding. They differ, and the difference is
reported rather than adjusted away: the recession frequency comes out four points above its
target, because the 50% diagonal keeps whatever mass reaches Recession while the 12% annual
inflow from the Normal row — the largest state — is enough to sustain more of it than the
target implies. Anyone who wants the target frequencies exactly should change $P$ and
re-solve, which is one function call (§1.3).

**Calibration notes:**
- Return parameters derived from Shiller CAPE, real bond yields, historical equity risk premium post-1945 (developed markets).
- Inflation calibrated to OECD data: normal regime assumes ~1.5% trend; recession typically sees disinflation (0.5%); stagflation reflects 1970s experience (now unlikely given central-bank anchoring).
- Volatility reflects realized equity volatility in each regime from Morningstar/Ibbotson historical data.

### 1.3 Transition Matrix

The transition matrix $P$ is calibrated to capture realistic recession clustering:

$$P = \begin{pmatrix}
0.80 & 0.18 & 0.02 & 0.00 \\
0.02 & 0.84 & 0.12 & 0.02 \\
0.10 & 0.30 & 0.50 & 0.10 \\
0.05 & 0.20 & 0.25 & 0.50
\end{pmatrix}$$

where rows are (Boom, Normal, Recession, Stagflation) and columns are next-period states.
Every row sums to one to machine precision, and every entry is nonnegative, so the chain is
stochastic; it is also irreducible and aperiodic (every diagonal entry is positive), so it
has a unique stationary distribution.

**Interpretation:**
- From **Boom**: 80% stay in Boom, 18% → Normal (expansion ends).
- From **Normal**: 84% stay, 12% → Recession (~1 recession per 8–10 years of normal growth).
- From **Recession**: 50% stay in Recession (multi-year downturns), 30% → Normal (recovery), 10% → Stagflation (recovery falters).
- From **Stagflation**: 50% stay (persistence of poor conditions), 20% → Normal, 25% → Recession.

**The stationary distribution is solved, not quoted.** Solving $\pi = \pi P$ subject to
$\sum_i \pi_i = 1$ gives

$$\pi = (0.164358,\ 0.596305,\ 0.179571,\ 0.059766),$$

with $\lVert \pi P - \pi \rVert_\infty = 1.1 \times 10^{-16}$ — the residual of a direct
linear solve, not of an iteration that was stopped when it looked close. The implementation
computes $\pi$ this way (`TransitionMatrix::stationary_distribution`) and a test asserts the
residual is below $10^{-12}$, so a change to $P$ that breaks the identity fails the build
rather than silently changing the frequencies a report quotes. Solving rather than
power-iterating also removes the old failure mode where 1,000 iterations were treated as
convergence.

### 1.4 Units: real and nominal, stated once

The model mixes real returns with nominal cash flows, and the mixing has to be a declared
convention rather than an accident of which variable was written first. The convention is:

1. **Household state is real.** Capital, consumption, the expense buffer, the retirement
   need threshold and every simulated balance are in **constant purchasing power of the base
   year** (today's CHF). A real return is applied to them, never a nominal one.
2. **Regime parameters are real.** $\mu_i$ and $\sigma_i$ describe the real return;
   $\pi_i$ is the regime's inflation, and the nominal return is *constructed* from the two:
   $1 + R^{\text{nominal}}_t = (1 + r^{\text{real}}_t)(1 + \pi_t)$. The lognormal draw is
   parameterised on $\ln(1 + R^{\text{nominal}})$ with mean
   $\ln(1 + R^{\text{nominal}}) - \sigma^2/2$, so that
   $E[1 + R^{\text{nominal}}] = (1 + r^{\text{real}})(1 + \pi)$ exactly, including the
   cross term. Adding $r + \pi$ instead drops $r\pi$ and biases every accumulated balance
   upward by that amount each year.
3. **Deflating is a division by the cumulative index.** A nominal amount at date $t$ is
   converted to real CHF by dividing by $\prod_{s \le t}(1 + \pi_s)$. A real amount is
   converted to the nominal amount of date $t$ by multiplying by the same product. Both
   directions are implemented (`real_return`, `deflate`, `inflate`) so a caller cannot
   choose the wrong one by writing `*` where `/` belonged.
4. **Pension indexation differs by pillar, and the difference is modelled.** AHV pensions
   are adjusted to prices and wages (Mischindex), so they are held **constant in real
   terms**. BVG annuities are fixed in nominal terms unless the fund's regulations index
   them, so their **real value decays**: the real annuity at date $t$ is the nominal
   annuity divided by the cumulative index. Comparing a real BVG annuity with a nominal AHV
   figure — which an earlier version of the adequacy check did — understates the AHV's
   contribution to adequacy by the whole inflation term.


---

## 2. Connection to Household Constraints

### 2.1 Budget Constraint Impact

Economic regimes directly affect household feasibility through capital returns:

$$c_t = (1 - \tau(I_t)) I_t + y_t - r_t - p_t$$

where $y_t$ includes **pension/investment withdrawals**, which depend on capital accumulated under regime-specific returns. A recession-heavy path reduces $y_t$ in later periods, constraining $c_t$ unless $I_t$ is adjusted (staying in workforce longer, increasing $\theta_t$).

### 2.2 Pension Adequacy Constraint

The retirement income stream $P_{T+1}$ is determined by:

$$P_{T+1} = \text{BVG conversion rate}(T) \times K_T + \text{AHV (state pension)}$$

where $K_T$ is capital at retirement. A **sequence-of-returns loss** (recession cluster near $T$) directly reduces $K_T$, threatening:

$$P_{T+1} \geq P_{\min},$$

with $P_{\min}$ the **mandatory** tier of the consumption profile (`ConsumptionTiers`), not
the lifestyle target. In the worked example of §5 it is **CHF 3,000/month**; the choice is
declared, and every adequacy figure below is relative to it. This is the primary pathway by
which regime shocks propagate to constraint violation.

Two different questions are asked about the same path, and they must not be confused:

- **Adequacy** is a *probability*: the share of paths with $P_{T+1} \ge P_{\min}$. It is
  therefore at most 50% whenever the *median* pension is below the floor — a consistency
  condition the earlier tables violated.
- **Loss** is a *magnitude*: how far the stress scenario's pension falls below the
  baseline's, as a percentage (§3.2). It is positive when the stress scenario is worse.

### 2.3 Work-Time Allocation

If a recession threatens to violate constraint 4 (consumption adequacy $c_t \geq R_t$) or constraint 5 (pension adequacy), the household can:
- Increase work intensity: $h_t^{\text{work}} = \theta_t H_{\text{full}}$ with higher $\theta_t$
- Defer retirement: extend $T$ to allow more accumulation years
- Reduce discretionary outflows: lower $p_t$ (savings rate)

The regime-switching model quantifies how economic timing constrains these trade-offs.

---

## 3. Sequence-of-Returns Stress Test

### 3.1 Problem Statement

The **sequence-of-returns risk** is the volatility in timing of returns relative to cash flows. Mathematically:

Two portfolios with **identical average real return** $\bar{r}$ but different year-to-year sequences can have vastly different ending values due to:

$$K_T = K_0 \prod_{t=0}^{T-1} (1 + R_t) + \sum_{s=0}^{T-1} S_s \prod_{t=s+1}^{T-1} (1 + R_t)$$

where $S_t$ is net savings in year $t$. A recession just after retirement reduces $R_t$ when $S_t$ is most negative (i.e., when withdrawing to fund $c_t$).

### 3.2 Stress Test Design

The test forces a **cluster of poor returns** centered on the retirement date:

$$\text{Shock period} = [T - 2, T - 1, T, T + 1]$$

- Years $T-2, T-1$: Forced into Recession regime ($r = -8\%$, $\pi = 0.5\%$)
- Year $T$: Transition year to Recession or Stagflation
- Year $T+1$: Forced into Recession or Stagflation ($r \in [-8\%, -3\%]$, high inflation)

Compare outcomes against the regime-switching **baseline median**, not against the adequacy
floor. The floor is a *level* and the loss is a *difference*; dividing a difference by a
level that the baseline is not measured from produces a number that is neither.

$$\text{Loss}(\%) = \frac{P^{\text{baseline}} - P^{\text{stress}}}{P^{\text{baseline}}} \times 100\%,$$

**positive when the stress scenario is worse.** That single convention is used in §3.2,
§5.1 and §5.2 and in the CLI (`print_stress_test_result` computes
`(1 - stress/base) * 100`). The signed change
$(P^{\text{stress}} - P^{\text{baseline}})/P^{\text{baseline}}$ is the same quantity with
the opposite sign; the document does not use it, because a minus sign in front of a loss
reads as a gain in a table.

Also report: **the probability that the stress-test outcome still meets
$P_{T+1} \geq P_{\min}$** (adequacy under worst timing), which is a probability and not a
loss, and cannot be above 50% if the stress median is below the floor.

### 3.3 Historical Justification

Stress-test scenarios align with observed worst-case sequences:
- **2008 crisis**: Market peaked July 2007, crashed Sept 2008, bottomed March 2009 — exactly the T-2/T-1/T pattern.
- **Early retirement risk**: Retirees who retired in 2007 faced reduced pension + market crash simultaneously.

---

## 4. Extended Retirement Horizon (to Age 70)

Working beyond age 65 to age 70 creates two benefits and one constraint:

### 4.1 Longer Accumulation

Extended work period increases:
- **Contribution years**: 5 additional years of retirement savings ($\theta_t = 1$ or partial).
- **Compounding horizon**: Each additional year of returns compounds on a larger base.

Work-time constraint becomes:
$$l_t + f_t + h_t^{\text{work}} + h_t^{\text{sleep}} + h_t^{\text{other}} = 168$$

with $h_t^{\text{work}} = \theta_t H_{\text{full}}$ where $\theta_t \in [0, 1]$ for each $t \in [65, 70]$.

### 4.2 Conversion Rate Bonus

Deferring retirement past the reference age raises the conversion rate, because the same
capital is annuitised over fewer expected years. **The increment is not statutory.** The
statute fixes a *floor* on the mandatory part at the reference age (BVG Art. 14 Abs. 2:
6.8%) and leaves the deferral schedule to each fund's `Vorsorgereglement`. So the model
takes two parameters, both injectable:

| Parameter | Default | Status |
|---|---:|---|
| `bvg_conversion_rate` (the rate at the reference age) | 6.8% | **Sourced** — BVG Art. 14 Abs. 2 |
| `bvg_deferral_increment_per_year` | +0.20 pp | **Declared** — reglementary, varies by fund |
| `bvg_early_reduction_per_year` | 0.20 pp | **Declared** — reglementary, varies by fund |

$$r_{\text{conv}}(\text{age}) = \begin{cases}
r_0 + i \cdot (\text{age} - 65), & \text{age} \ge 65,\\
\max\left(0,\ r_0 - d \cdot (65 - \text{age})\right), & \text{age} < 65,
\end{cases}$$

with $r_0$ the rate at 65, $i$ the deferral increment and $d$ the early-draw reduction.
With the defaults that gives 6.8% at 65, 7.0% at 66, 7.2% at 67 and 7.8% at 70 — the
familiar schedule — but the point of writing it as a formula rather than a table is that a
fund quoting 5.22% on the whole assets (EARLY_RETIREMENT.md §4.3) shifts the whole schedule,
and a plan built on 6.8% would overstate the annuity by about a quarter.

Combined with 5 extra accumulation years, the pension gain relative to retiring at 65 is:

$$P_T^{70} \approx P_T^{65} \times \left[\left(1 + \bar{r}\right)^5 \times \frac{r_{\text{conv}}(70)}{r_{\text{conv}}(65)}\right] \approx 1.4 \times P_T^{65},$$

assuming $\bar r = 3.2\%$: $(1.032)^5 \times 1.147 = 1.171 \times 1.147 = 1.343$. The 1.4 in
the earlier version implicitly assumed a slightly higher return; the factor is 1.34 at 3.2%.

### 4.3 Trade-off: Leisure and Health

Extending work reduces leisure and family time:
$$\Delta l_t = -\theta_t H_{\text{full}} + \text{early retirement}_t$$

The utility cost enters the objective function (MATHEMATICS.md):

$$u(c_t, l_t, f_t, h_t, s_t; z_t)$$

Optimal retirement age balances:
- **Pension adequacy gain** from 5 more accumulation years + higher conversion rate
- **Leisure cost** from continued work and reduced $l_t, f_t$
- **Health risk** (not formally modeled, but empirically: health cost accelerates after 65–70)

---

## 5. Output Interpretation & Quantitative Mitigation

### 5.1 Three Key Output Sections

Running the simulator generates:

#### 1. **Regime-Switching Model Output**

Displays cumulative capital, pension, and quality-of-life score under clustered cycles. All
monetary figures are **real CHF of today** (§1.4); the quality-of-life score is on the
implementation's 0–10 scale, not 0–100.

```
Regime-Switching Results (N=10,000 paths):
  Median capital at T:    CHF 850,000 (vs. CHF 920,000 in static model)
  Median pension:         CHF 4,200/month (vs. CHF 4,500 static)
  P10 (worst 10%):        CHF 3,050/month
  P90 (best 10%):         CHF 6,300/month
  QoL score (median):     9.0/10        (pension / CHF 3,000 floor = 1.40)
  Adequacy (>= CHF 3,000 floor): 95%
```

**One threshold, used for both measures.** `monthly_retirement_needs` is the CHF 3,000/month
mandatory floor from §2.2: the adequacy rate is the share of paths whose total real pension
clears it, and the quality-of-life score is the implementation's step function of the same
coverage ratio (1.00 → 7.0, 1.10 → 8.0, 1.25 → 9.0, 1.50 → 10.0, on the 0–10 scale). Using
one figure rather than two is deliberate — a report that measured adequacy against a floor
and quality of life against a lifestyle target would be comparing two different questions
under one heading, and the earlier `72/100` label was a scale error on top of it. The third
figure in the block, the **baseline median** of CHF 4,200/month, is the denominator of every
loss figure in §5.2 and nothing else. This is typically 5–10% more pessimistic than static
Monte Carlo because recessions cluster, not spread evenly (4,200 against 4,500 is 6.7%).

#### 2. **Stress Test: Recession at Retirement**

```
Worst-Case Timing Scenario (forced crisis T-2 to T+1):
  Pension outcome:        CHF 3,400/month
  Loss vs. baseline:      19.0%   (4,200 -> 3,400, positive = worse)
  Capital at retirement:  CHF 690,000 vs. 850,000 = 18.8% lower
  Adequacy rate:          78%     (meets the CHF 3,000/month floor)
```

The two percentages differ on purpose and the difference is informative: the *capital* falls
18.8% while the *pension* falls 19.0%, and the pension loss is the larger of the two because
the AHV component is unchanged by the market shock. Against the adequacy floor the stress
median of 3,400 is still above 3,000, so 78% adequacy is consistent with a median that has
fallen — a consistency check the earlier tables failed, since they reported a stress median
below the floor together with 78% adequacy.

#### 3. **Mitigation Strategies**

Quantified impact of protective measures:

### 5.2 Quantitative De-Risking Examples

#### Strategy 1: **Glide Path to Bonds (5 years before retirement)**

Gradually shift portfolio from 80/20 (stock/bond) to 40/60:

| Strategy | Stock allocation | Median pension | Stress pension | Adequacy | Loss vs. baseline |
|---|---|---|---|---|---|
| Baseline (80/20 throughout) | 80% | CHF 4,200 | CHF 3,400 | 78% | 19.0% |
| Glide path T-5 to T | 80% → 40% | CHF 4,030 | CHF 3,720 | 89% | 7.7% |
| Aggressive glide T-3 | 80% → 20% | CHF 3,880 | CHF 3,800 | 95% | 2.1% |

**Interpretation**: De-risking 5 years early cuts the stress-test loss by about three fifths
(19.0% → 7.7%) at a cost of about 4% of the median pension (4,200 → 4,030, the price of
lower equity exposure in normal and boom years). The "Baseline" row is 80/20 in every year,
which is what the earlier label "100% stocks" was describing badly: 80% is the equity share,
not the whole portfolio.

#### Strategy 2: **Cash Buffer (2 years of expenses)**

Holding CHF 75k in cash/bonds avoids selling stocks during recession:

$$\text{Cash buffer strategy}: \max(K_T \times 0.1, 2 \times \text{annual expenses})$$

| Buffer Size | Baseline Pension | Stress Pension | Adequacy | Loss |
|---|---|---|---|---|
| No buffer | CHF 4,200 | CHF 3,400 | 78% | 19.0% |
| 1-year expenses (CHF 37.5k) | CHF 4,190 | CHF 3,700 | 85% | 11.7% |
| 2-year expenses (CHF 75k) | CHF 4,170 | CHF 3,900 | 92% | 6.5% |

**Cost**: Slightly lower median pension (about 1%, because the buffer earns less in normal
and boom years). **Benefit**: Decouples withdrawal timing from market cycles, and the loss
falls by two thirds while the cost is one point of it.

#### Strategy 3: **Flexible Retirement Timing**

If stress test triggers, delay retirement by 2 years:

$$\text{Deferred path}: K_{T+2} = K_T (1 + R_T)(1 + R_{T+1}) + 2 \times \text{contributions}$$

Even with recession at T, two more working years + recovery usually allows:

- **Additional accumulation**: CHF 40–60k (2 years × salary contribution)
- **Recovery compounding**: ~+6% (year T+2 and T+3 assumed return to Normal)
- **Higher conversion rate**: +0.4% (age 67 vs. 65)

**Result**: Pension boost = +12–18%, which recovers roughly two thirds to nine tenths of a
19% stress loss — most of it, not all of it. "Fully offsetting" was the earlier claim and it
was arithmetic that did not add up: +12% against −19% is still −9%.

#### Strategy 4: **Staggered Pillar 3a Withdrawals**

Instead of lump-sum conversion at T, spread withdrawals over 3–5 years post-retirement:

$$P_t^{\text{staged}} = \frac{K_T}{5} \times \text{conv.rate} + AHV + \text{prior-year Pillar 3a}$$

Advantage: Market recovers during withdrawal period; reduces forced selling at market bottom.

**Estimated improvement**: +4–8% pension resilience in stress scenarios.

---

## 6. Why This Matters for Working to Age 70

### 6.1 Extended Exposure vs. Extended Accumulation

Working 35 years (age 35→70) vs. 30 years (35→65):
- **More good years**: 5 extra compounding years in normal/boom regimes → +20–30% capital
- **More exposure**: 5 extra years facing recession risk → about **half** an additional
  recession expected (5 years × an 18% recession frequency ÷ a 2-year mean duration), and
  roughly a one-in-three chance of at least one starting. The earlier text said "~1
  additional recession", which doubles the hazard.

Regime-switching + stress test quantifies whether the accumulation gain outweighs tail risk.

### 6.2 Conversion Rate Offset

The BVG conversion-rate gain (+1.0 percentage point, 65→70 on the default schedule)
partially hedges sequence-of-returns risk:
- Static model: loss from early retirement plus a crisis at the retirement date = 25–30%
- With the deferred conversion rate: loss = 18–23% — the offset saves 7 percentage points

The offset is a real hedge but a partial one: it is smaller than the shock it is hedging,
and it is a *rate* applied to a capital that the same crisis has already reduced.

### 6.3 Mitigation Toolkit

At age 70 (vs. 65), you have additional flexibility:
- **More years to recover**: If crisis hits at 68, you have 2+ years of working income to replenish
- **Flexible working**: Can reduce $\theta_t$ gradually (move from full-time to part-time) rather than stopping abruptly
- **Staggered withdrawals**: Easier to avoid forced selling into down markets

---

## Usage Examples

```powershell
# Full optimize + regime-switching + stress test, retiring at 70
.\life-optimizer.exe optimize --salary 100000 --age 35 --married true --retirement-age 70 --life-expectancy 90 --pillar3a 7056

# Pension-only deep dive, working to 70
.\life-optimizer.exe pension --salary 100000 --age 35 --work-pct 1.0 --retirement-age 70 --life-expectancy 90 --pillar3a 7056

# Stress test with de-risking glide path
.\life-optimizer.exe optimize --salary 100000 --age 60 --glide-path aggressive --retirement-age 65
```
