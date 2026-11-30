# Konjunktur Monte Carlo: financing strategies, the state, and Swiss households

A stochastic model of the Swiss economy from 2026 to 2075, used to ask what
different **saving and financing strategies** do to society, to the state, and to
the micro and macro economy — when the cycle is driven by the world economy, by
the oil price, and by war.

It is the risk dimension of the question in
[`../ahv13_financing/`](../ahv13_financing/README.md). That paper solves one
projection under certainty and asks which instrument satisfies a sustainability
constraint. This model asks the complementary question: **given that the world is
not certain, which strategies survive bad draws, who carries the risk, and what
does the cycle do to the answer?**

## What it finds

Four results, in the order of how much they should change a reader's mind.

**1. The strategies are close to macro-neutral and far from distributionally
neutral.** All six land within 0.2 pp of the same mean growth rate, because a
contribution or a consumption tax that pays pensions is a transfer between
households with similar spending propensities, not a withdrawal from demand. The
differences that matter are in *who pays* and *when*: the status quo starts
adjusting in 2037 and settles at 10.65 % from 2040; a capital-income levy holds the
rate at 8.65 % until 2053 and settles at 10.2 %; the annual-balance rule climbs
smoothly to 12.6 %.

**2. The mineral oil reallocation is insufficient, and the model shows how it
fails rather than that it fails.** It delays the first adjustment by two years
(2039 against 2037) and is exhausted by 2045. The capital-income levy, alone,
delays it by sixteen years. This is the certainty result of the paper reproduced under
uncertainty.

**3. The instrument that is cheapest in the median is not the one that is safest
in the tail.** The capital levy lowers the probability that an emergency
adjustment is ever needed from 100 % (status quo) to 83 %, but it also concentrates
the burden: by 2075 the top quintile has lost 2.4 % of disposable income against
1.7 % for the bottom. VAT does the reverse — it raises the poverty rate relative to
every other strategy.

**4. War and oil matter for the economy and much less for the pension timing than
one would expect.** A high-conflict world (a war year in 2.7 % of years) cuts mean
growth from 1.51 % to 1.27 % and the 5th percentile from 0.45 % to 0.09 %, but it
moves the median 2050 fund by only CHF 2 bn. The buffer is large relative to the
annual cyclical swing, and the adjustment is timed by demography, not by the
cycle. The share of adjustments landing in a contraction is 37 %, against an
unconditional 34 %, and the jump is 1.11 pp in a contraction against 1.00 pp in an
expansion: an 11 per cent excess, not a mechanism. The buffer is large relative to
the annual cyclical swing, and the timing is set by demography.

## Design

Three blocks, all vectorised over 4,000 paths × 50 annual periods.

### Shocks

The world growth gap $z_t$ and the log oil-price deviation $o_t$ are a two-factor
system driven by correlated fat-tailed innovations ($t_5$, $\rho = -0.35$ between
the oil shock and growth):

$$z_{t} = \rho_z z_{t-1} + \sigma_z u_{1t} + g_{war}\mathbf{1}^{war}_t + g_{dis}\mathbf{1}^{dis}_t, \qquad
o_{t} = \rho_{oil} o_{t-1} + \sigma_{oil} u_{2t} + j_{ten}\mathbf{1}^{ten}_t + j_{war}\mathbf{1}^{war}_t.$$

A three-state Markov chain — calm, tension, war — drives the conflict dummies, with
transition matrix

$$P = \begin{pmatrix} 0.955 & 0.043 & 0.002\\ 0.400 & 0.550 & 0.050\\ 0.600 & 0.300 & 0.100\end{pmatrix},$$

which gives a war year in 0.7 % of years and at least one over the horizon in 27 %
of paths. A war year also carries a 30 % chance of a financial disaster. All paths
use **common random numbers**: the same shocks across strategies, so that a
difference between two strategies is policy, not luck.

### Macro

Swiss growth loads on the world cycle (β = 0.90, plus 0.25 lagged), on the change
in the oil price in CHF (β = −0.03), and on a war-year confidence term; the CHF
appreciates when the world slows (safe haven), which dampens the import bill.
Unemployment follows Okun's law with persistence; inflation is a fuel pass-through
plus a Phillips term; the real wage sum grows with productivity and employment.

A financing strategy enters the cycle through a **net** demand impulse, not a gross
one:

$$\text{demand}_t = \frac{-(1-s_w)\,\Delta\text{levy}_t + (1-s_p)\,\Delta\text{spent}_t}{GDP_t},$$

where $s_w = 0.11$ and $s_p = 0.04$ are the saving rates of workers and pensioners.
Because a levy that pays pensions is spent again, the net withdrawal is the
difference in saving propensities, not the size of the levy. The exceptions are
pre-funding (the money is not paid out) and a higher household saving rate. The
multiplier acts on the *change* in the impulse, so a permanent levy shifts the
**level** of GDP, not its growth rate.

### Fiscal

The AHV fund follows

$$A_{t+1} = A_t(1 + r_t) + \tau_t W_t + 0.202\,E_t + V_t + M_t + K_t - E_t,$$

with a stochastic return $r_t = 2\% + 0.30 z_t + \varepsilon_t$, $\varepsilon \sim N(0, 6\%)$.
Two adjustment rules are compared. The **floor rule** (status quo and the five
alternatives) leaves the contribution rate alone until the fund would fall below
the statutory 50 % of annual expenditure; then it applies a capped emergency
package — up to 2 pp on the rate, up to 10 % on benefits — and whatever is still
missing goes on the rate, flagged. The **annual-balance rule** (S6) sets the rate
to balance the current account every year, as in the paper. The federal budget
carries the rising contribution and any oil reallocation; a debt ratio above 50 %
adds a risk premium.

### Households

A reduced-form incidence layer, not a microsimulation. Disposable income by income
quintile moves with the contribution rate, the fuel bill (quintile-specific budget
shares), VAT, the capital levy (borne by the top quintile) and the cycle (lower
quintiles more sensitive). Two summary statistics are reported: a poverty rate
calibrated to 8.7 % in 2025 and driven by the ratio of the bottom quintile to the
median, and a Gini calibrated to 0.330 and driven by the top-to-bottom ratio.

## Results

### The economy

| Variable | 5th pct | median | 95th pct |
|---|---|---|---|
| Mean GDP growth, 2026–2075 | 0.42 % | 1.48 % | 2.54 % |
| GDP growth in 2030 | −2.63 % | 1.49 % | 5.52 % |
| Unemployment 2050 | 1.65 % | 2.84 % | 4.12 % |
| Mean inflation | 0.70 % | 0.80 % | 0.90 % |
| Brent in 2050 (USD) | 52 | 78 | 115 |

The oil-price distribution has the shape the conflict process implies: a median
near the declared 75 USD and a right tail to 170 in the war years.

### The strategies

| Strategy | τ 2075 | Fund 2075 | P(adjustment) | In a contraction | Top-quintile Δ | Bottom-quintile Δ | Poverty | Gini |
|---|---|---|---|---|---|---|---|---|
| S0 status quo | 10.65 % | 39.6 | 100 % | 37 % | −2.41 % | −2.73 % | 8.72 % | 0.331 |
| S1 pre-funding | 10.65 % | 39.6 | 99.8 % | 40 % | −2.41 % | −2.72 % | 8.72 % | 0.331 |
| S2 VAT 1.5 pp | 10.65 % | 49.2 | 97.1 % | 34 % | −2.98 % | −3.56 % | 8.75 % | 0.332 |
| S3 capital levy 2.5 % | **10.24 %** | **54.6** | **83.4 %** | 36 % | −2.40 % | **−1.66 %** | **8.68 %** | **0.328** |
| S4 mineral oil | 10.65 % | 40.3 | 100 % | 35 % | −2.36 % | −2.66 % | 8.72 % | 0.331 |
| S5 household saving | 10.65 % | 39.3 | 100 % | 37 % | −2.42 % | −2.75 % | 8.72 % | 0.331 |
| S6 annual balance | 12.33 % | 146.2 | 0 % | — | −3.89 % | −4.19 % | 8.72 % | 0.331 |

Three readings. The **capital levy** is the only instrument that both delays the
adjustment and improves the distribution — it is the only one that takes from the
top quintile more than from the bottom. **VAT** is regressive exactly as the paper
predicted, and it is the only strategy that raises the poverty rate. **Household
saving** (S5) does nothing for the public gap — the point of including it — and
costs a small permanent level of GDP through the demand channel.

The **annual-balance rule** is the honest counterfactual: it never needs an
emergency adjustment and builds a fund of CHF 146 bn, at the price of a rate that
reaches 12.6 % and a burden that is uniformly 1.5 pp heavier on every quintile.

### War risk

| Regime | P(≥1 war year) | War years | Mean growth | Growth p05 | Fund 2050 | Brent 2050 |
|---|---|---|---|---|---|---|
| Low | 7.9 % | 0.18 % | 1.51 % | 0.45 % | 29.7 | 75.7 |
| Baseline | 25.9 % | 0.67 % | 1.46 % | 0.38 % | 29.2 | 76.9 |
| High | 71.0 % | 2.70 % | 1.27 % | 0.09 % | 27.5 | 80.4 |

Conflict is a first-order risk to the *economy* — it triples the probability of a
bad growth decade — and a second-order risk to the pension fund, because the fund's
exposure to the cycle is small relative to its demographic exposure.

## Figures

| | |
|---|---|
| [`figures/fig1_konjunktur.png`](figures/fig1_konjunktur.png) | GDP fan chart and the oil-price distribution in 2050 |
| [`figures/fig2_war_risk.png`](figures/fig2_war_risk.png) | The three conflict regimes |
| [`figures/fig3_tau_paths.png`](figures/fig3_tau_paths.png) | Who pays, and when: the contribution rate by strategy |
| [`figures/fig4_fund.png`](figures/fig4_fund.png) | The fund under each strategy |
| [`figures/fig5_social_state.png`](figures/fig5_social_state.png) | Poverty and federal debt in 2075 |
| [`figures/fig6_procyclical.png`](figures/fig6_procyclical.png) | How often an adjustment is needed, and how large it is |

## Running it

```bash
py -3 code/mc_run.py       # ~40 s for 7 strategies x 4,000 paths
py -3 code/mc_figures.py   # writes figures/*.png
```

Python 3, NumPy and matplotlib. `out/results.json` holds every summary statistic;
`out/paths.npz` holds the paths used by the figures.

## Calibration and provenance

Every parameter in `code/mc_model.py` carries a mark: `[O]` official statistic,
`[C]` calibrated to an official target or a published elasticity, `[D]` declared
assumption with no measurement, `[I]` illustrative order of magnitude.

The official anchors are the AHV fund (CHF 59.1 bn), the contribution rate
(8.65 %), the federal contribution (20.2 %), the wage sum (CHF 454.5 bn), the
statutory reserve rule (50 % of expenditure), the poverty rate (8.7 %) and the Gini
(0.330). The behavioural parameters — world persistence, the Swiss beta, Okun's
coefficient, the fuel elasticities — are calibrated to published ranges. The
conflict transition matrix, the oil jumps in tension and war years, the disaster
probability and the fiscal multiplier are **declared**: there is no measurement
for them, and a reader should treat the war-sensitivity table as a range of
assumptions, not as a forecast.

## What the model is not

1. **The household block is reduced-form.** It distributes a known aggregate
   burden across quintiles using fixed incidence rules. It is not a microsimulation
   and it cannot answer questions about transitions between income states.
2. **There are no wealth effects and no Ricardian offset.** A fund drawdown is
   assumed to circulate as demand; the asset side of the private sector is not
   modelled.
3. **The demand channel is a reduced-form multiplier.** It is small by
   construction, because most strategies are transfers between households. That is
   a finding, not an omission, but it is a finding conditional on the saving-rate
   differential of 7 pp.
4. **The war process is invented.** It is calibrated to a frequency that makes a
   war year rare but not negligible, and the sensitivity table is the honest way to
   read it.
5. **Everything is annual and real.** No quarterly dynamics, no nominal illusion,
   no exchange-rate model beyond the safe-haven term.

## Relation to the rest of the repository

The pension arithmetic and the instrument menu come from
[`../ahv13_financing/`](../ahv13_financing/README.md). The financing strategies are
the ones that paper evaluates, with the scales set so that the comparison is about
risk rather than about effort. The optimizer in the repository root answers what a
working life is worth to the person choosing it; this model asks what the same
working life costs, and who pays, when the world does not cooperate.
