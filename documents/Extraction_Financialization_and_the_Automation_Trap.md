# Extraction, Financialization, and the Automation Trap: A Monte Carlo Model of the Global Producer–Consumer Game

*The mathematical synthesis of the current world economic situation. It
covers the resource curse, financialization of commodities, resource
nationalism, the Lewis Turning Point, the flying-geese production-migration
pattern, and technofeudal capture — each treated qualitatively, with
real-world citations. This chapter formalizes those mechanisms into a single
model and runs an actual Monte Carlo simulation, in the spirit of this
project's own `monte_carlo.rs`, to ask a concrete question: given current
trends, what happens to the next region entering the "producer" role — and
does automation change the answer?*

---

## 1. What this model tries to capture

Four claims from the preceding discussion, each individually evidenced, are
combined here into one dynamical system:

1. **The Lewis Turning Point** — a region's wages stay suppressed while
   surplus labor exists, then rise sharply once it's exhausted, historically
   triggering a "graduation" from producer to consumer role (Japan → Korea/
   Taiwan → China, each empirically documented).
2. **The resource curse / rentier-state mechanism** (Ross, 2001) — conflict
   risk rises with resource-rent dependence and falls with governance
   quality, and the two interact: high rents *and* weak governance is far
   worse than either alone (the DRC vs. Botswana divergence already
   discussed).
3. **Financialization of commodities** (Krippner 2011; Tang & Xiong) —
   speculative capital flow intensity amplifies extraction pressure on
   resource-rich, weak-governance regions independent of real supply and
   demand.
4. **Resource nationalism as a feedback response** — the DRC's 2025 cobalt
   export restrictions, Zimbabwe's lithium export ban, and Indonesia's
   nickel export ban are real, current examples of regions responding to
   extraction pressure by trying to capture more value locally.

To these four, the model adds one variable not present in the classical
Lewis/flying-geese literature, because it didn't exist when that literature
was written: **a rising global automation share**, reflecting the
accelerating AI/robotics capital cycle already documented in
`FASHION_FORCED_OBSOLENCE_AND_TECHNO_FEUDALISM.md` §5 (~\$725 billion in
2026 hyperscaler capex, up 77% from 2025). The model's central question is
whether this changes the historical pattern.

---

## 2. The formal model

Four regions $i \in \lbrace \text{West}, \text{China}, \text{Emerging}, \text{Frontier}\rbrace$,
each with state variables evolving annually over horizon $T$:

$$
w_i(t) \in [0,1] \quad \text{(wage/development index)}, \qquad g_i(t) \in [0,1] \quad \text{(governance quality)}, \qquad \rho_i \quad \text{(resource-rent share of GDP)}
$$

**Conflict risk** (resource-curse mechanism, logistic form):

$$
P(\text{conflict}_i(t)) = \sigma\Big(3.2 \cdot \rho_i \cdot (1 - g_i(t)) + 1.4 \cdot \epsilon_i(t) - 2.0 \cdot g_i(t) - 1.5\Big)
$$

where $\sigma$ is the logistic function and $\epsilon_i(t)$ is external
extraction pressure:

$$
\epsilon_i(t) = \rho_i \cdot \phi(t) \cdot \big(1 - \mathbb{1}[\text{nationalist}_i(t)] \cdot 0.25\big)
$$

$\phi(t) \in \lbrace 1.0, 1.6 \rbrace$ is a two-state Markov financialization
regime (Low/High speculative intensity), with persistence probability 0.85
(Low→Low) and 0.65 (High→High).

**Resource nationalism is a feedback response with an exit**, which the first
draft of this chapter did not have. Adoption is a small annual hazard that
rises after lived conflict, and an active regime can unwind when the pressure
that produced it has subsided:

$$
P(\text{adopt}_i(t)) = 0.012 + 0.14 \cdot \mathbb{1}[\text{prior conflict}_i], \qquad
P(\text{unwind}_i(t)) = \begin{cases} 0.06 & \phi(t) = 1.0 \text{ and } g_i(t) > 0.65 \\ 0.015 & \text{otherwise} \end{cases}
$$

The draft's version of this equation had no exit, so with a 0.05 hazard the
state saturated at $1 - 0.95^{40} = 87$ per cent even with no conflict at all,
and at 99.9 per cent with any conflict. That is a property of the hazard, not
of the world, and it is corrected here. The correction has a consequence that
is reported in Section 4: the prior-conflict multiplier is permanent in the
model, so a region that has had even one conflict year adopts at 15.2 per cent
a year for the rest of the horizon, and the exit is not strong enough to bring
nationalism back to the pre-conflict level.

**Governance has a law of motion**, which the draft also lacked:

$$
g_i(t+1) = g_i(t) + \begin{cases} -0.025\,(1 + \rho_i) & \text{conflict year} \\ +0.004\,\big(1 - g_i(t)\big) & \text{otherwise} \end{cases}
$$

so a region that does not fight drifts slowly towards institutional stability,
and a region that fights erodes it. The conflict trap is therefore inside the
model rather than an exogenous constant.

**Wage growth**, dampened by the global automation share $a(t)$ and stalled by
conflict:

$$
\Delta w_i(t) = 0.018 \cdot \max\big(0.05,\; 1 - 0.9 \cdot a(t)\big) \cdot \big(1 + 0.3 \cdot g_i(t)\big) \cdot \big(-0.35 \text{ if conflict, else } 1\big),
\qquad w_i(t+1) = \min\big(1.0,\; w_i(t) + \Delta w_i(t)\big)
$$

with $a(t)$ starting at 0.08 and growing at 4.5 per cent a year, bounded at
0.85. Over a forty-year horizon that growth reaches $0.08 \cdot 1.045^{40} =
0.465$, not the bound: the dampening factor at the end of the horizon is
therefore $1 - 0.9 \cdot 0.465 = 0.58$, not the floor of 0.05. A region
transitions from producer to consumer role (Lewis transition) once
$w_i(t) \geq 0.55$.

Two initialisations matter and are chosen rather than inherited. China starts
at $w = 0.46$, below its threshold, because the draft put it at the threshold
itself, where the automation switch cannot move it and the transition is
assumed rather than modelled. The Frontier's governance is drawn from
$\mathcal{N}(0.35, 0.18)$ so that the Botswana–DRC heterogeneity is a
distribution rather than a single value.

**Value capture** splits each year's produced value between the producing
region, a financial/consumer-class intermediary layer, and automation-capital
owners:

$$
V_i(t) = \rho_i \cdot (1 + w_i(t)), \qquad V_i^{\text{local}} = V_i(t) \cdot \text{local-share}_i(t), \qquad V_i^{\text{remainder}} = V_i(t) - V_i^{\text{local}}
$$

$$
V_i^{\text{remainder}} \; \text{splits as} \; (1-a(t)) \to \text{consumer/financial class}, \qquad a(t) \to \text{automation-capital owners}
$$

with $\text{local-share}_i(t) = \text{base}_i + 0.18\,\mathbb{1}[\text{nationalist}_i(t)]$ for the Frontier and correspondingly smaller boosts elsewhere.

---

## 3. Simulation design and an explicit epistemic caveat

10,000 simulated 40-year futures, four regions initialized with
illustrative starting values (West: high wage/governance, near-zero resource
dependence; China: mid-transition, deliberately below the threshold the model applies; Emerging
["China Plus One" bloc — Vietnam/India/Mexico-type]: early-transition,
moderate governance; Frontier [Africa-type]: low wage, high resource rent,
low mean governance with wide variance — reflecting the real heterogeneity
between, say, Botswana and the DRC rather than a single "Africa" value).

**This must be stated plainly, in keeping with this project's own standard
(`FutureWork.md` §2.4's "weak validation and calibration culture" critique,
which applies here with full force): every parameter in this model is
reasoned and literature-informed, not fitted to historical data.** This is
an illustrative model built to test whether a specific mechanism
(automation dampening) changes a qualitative conclusion, not a calibrated
quantitative forecast of what will actually happen to any real country. The
right way to read the results below is "does adding this mechanism change
the story," not "this is what will happen to Africa."

---

## 4. Results

The numbers below are the output of the implemented module
(`multipolar_sim/src/geopolitical_regimes.rs`, run with `--geo`), 10,000
paths of 40 years, seed 2026_1130. They differ from the first draft's, and
Section 5 explains why.

### 4a. Baseline (automation dampening active, reflecting current trends)

| Region | Conflict years, P10 / median / P90 | Lewis probability | Final wage, P10 / median / P90 |
|---|---|---|---|
| West | 0 / 2 / 4 | 100 % | 1.000 / 1.000 / 1.000 |
| China | 1 / 3 / 5 | 100 % | 0.996 / 1.000 / 1.000 |
| Emerging | 2 / 5 / 9 | 99.9 % | 0.701 / 0.789 / 0.862 |
| Frontier | 8 / 19 / 25 | **16.0 %** | 0.211 / 0.345 / 0.606 |

| Value capture, aggregated by value | Producer | Consumer/financial | Automation-capital |
|---|---|---|---|
| All four regions | 58.3 % | 32.8 % | 8.9 % |

Nationalism active at the end of the horizon: West 62.9 per cent, China 84.2,
Emerging 89.8, Frontier 90.8.

### 4b. Counterfactual (automation dampening switched off, the pre-AI-boom pattern)

| Region | Conflict years, P10 / median / P90 | Lewis probability | Final wage, P10 / median / P90 |
|---|---|---|---|
| West | 0 / 2 / 4 | 100 % | 1.000 / 1.000 / 1.000 |
| China | 1 / 3 / 5 | 100 % | 1.000 / 1.000 / 1.000 |
| Emerging | 2 / 5 / 9 | 100 % | 0.806 / 0.921 / 1.000 |
| Frontier | 8 / 19 / 25 | **25.6 %** | 0.234 / 0.390 / 0.715 |

| Value capture, aggregated by value | Producer | Consumer/financial | Automation-capital |
|---|---|---|---|
| All four regions | 58.3 % | 32.7 % | 9.0 % |

---

## 5. Interpretation: the automation trap, and how large it is

The headline finding survives, with a much smaller magnitude than the first
draft reported. Switching automation dampening on lowers the Frontier's
probability of completing a Lewis transition within forty years **from 25.6
per cent to 16.0 per cent**, a factor of 1.6, and lowers its median final wage
index from 0.390 to 0.345.

Three things changed between the draft and the implementation, and each is
worth naming because the draft's factor of twelve was the product of all
three:

1. **The automation path.** The draft's $a(t)$ grew at 4.5 per cent a year and
   was bounded at 0.85, but its reported results imply a share near the bound
   by the end of the horizon. The bound is not reached: forty years of 4.5 per
   cent growth takes 0.08 to 0.465, so the dampening factor is 0.58 at the end
   rather than 0.05. The mechanism is the same; its size is a fifth of what the
   draft's numbers implied.
2. **Conflict now stalls wages.** The draft let the Frontier region's wage
   index grow in every year, including the nineteen conflict years it spends in
   the median path. Once conflict multiplies the increment by $-0.35$, the
   Frontier's development is held back by war as much as by automation, and the
   Lewis probability falls in *both* arms of the comparison.
3. **Nationalism is reversible.** With the draft's 0.05 hazard and no exit,
   adoption was 99.9 per cent and carried no information. It is now 63 to 91 per
   cent and varies by region, but it still does not restore the transition:
   capturing more value locally and raising broad-based wages remain distinct
   outcomes, which is the chapter's second finding and it survives the change.

The qualitative claim therefore stands and the quantitative one is withdrawn.
The historical flying-geese pattern may not repeat for the next region in line
because the competing "labour" is no longer other humans in the same country
but automated capital anywhere; what the implemented model says is that this
effect is real, and that in the Frontier's case it is smaller than the effect of
the conflict that the region is already living through.

---

## 6. The Rust module

The module is implemented, at `multipolar_sim/src/geopolitical_regimes.rs`, and
runs from the crate's binary:

```
cargo run -p multipolar_sim -- --geo --runs 10000 --automation-dampening 0.9
```

It exposes the parameters the chapter proposed — `--automation-dampening`,
`--frontier-governance-mean`, `--frontier-governance-sd` — plus `--runs`,
`--horizon-years` and `--seed`, and it prints the two tables of Section 4. Its
test module checks the four refinements this chapter's first draft left open:
that governance has a law of motion, that the wage index stays inside its
domain under conflict, that nationalism does not saturate, and that the
automation switch lowers the Frontier's transition probability.

It does not replace the personal pension and work-percentage optimizer. It sits
alongside it as a macro-context module, in the same way as the
competitiveness-regime proposal in
`NBA_Analogy_Multipolarity_and_Economic_Innovation.md` §6: the personal answer
to "how much of my income should come from capital" depends on which layer of
the global economy the question is situated in, and this module is that layer
made explicit.

---

## 7. Limitations, stated plainly

- **Four regions is a coarse simplification** of a world with dozens of
  economically distinct trajectories; "Frontier" in particular flattens
  enormous real heterogeneity (Botswana and the DRC are both notionally
  "Africa" and produced opposite historical outcomes under similar resource
  endowments, precisely because of the governance-variance term the model
  tries, imperfectly, to capture via a wide standard deviation).
- **The automation-dampening coefficient (0.9) is a modeling choice**, not
  an estimated parameter — it was chosen to be large enough to test whether
  the mechanism *could* matter, not because it has been fit to real wage and
  automation data. A smaller coefficient would show a smaller effect; the
  qualitative direction (automation dampens Lewis transitions) is more
  robust than the specific magnitude reported here. The implemented module
  also makes the magnitude depend on the automation path, which is itself a
  choice: at 4.5 per cent annual growth the share reaches 0.465 by 2100, and a
  faster path would raise the effect towards the draft's factor of twelve.
- **Conflict and automation are not independent in the data**, and the model
  treats them as if they were. A region at war is also a region where
  investment, and therefore automation, is deferred; the model lets the
  automation share rise on a global clock regardless of what is happening in
  the region. That is the next thing to relax.
- **The prior-conflict multiplier is permanent.** A region that has had one
  conflict year adopts nationalism at 15.2 per cent a year forever, which is
  why the West still ends the horizon with nationalism active in 63 per cent of
  paths. A decaying memory of conflict would be both more plausible and more
  informative, and it is a one-line change to the hazard.
- **Conflict is modeled as a single annual binary draw**, not as a process
  with genuine escalation dynamics, duration dependence, or spillover
  between regions — a real limitation relative to actual conflict.
- **No genuine multipolar strategic interaction between regions is modeled**
  — each region's trajectory evolves independently rather than in explicit
  response to the others' choices, which understates the game-theoretic
  richness of `MULTIPOLAR_GAME.md`
  §4's security-dilemma argument. A fuller version would let regions'
  automation-adoption and nationalism choices respond to each other's prior
  moves, not just to their own conflict history.

None of these limitations were papered over because doing so would
contradict the entire premise of this document series — the value of the
exercise is in making the mechanism precise enough to interrogate, not in
producing a number to believe uncritically.

---

## 8. Summary

- This chapter formalizes the preceding discussion's four mechanisms
  (Lewis Turning Point, resource curse, financialization amplification,
  resource-nationalism feedback) into a single dynamical model, and adds a
  fifth variable — rising global automation share — not present in the
  historical literature this pattern is drawn from.
- A 10,000-run, 40-year Monte Carlo simulation of the implemented module finds
  the "Frontier" region's probability of completing a historical-style Lewis
  transition falls from 25.6% to 16.0% once automation-driven
  labor-bargaining erosion is included — the qualitative mechanism of the
  "automation trap" raised earlier in this document series, at a magnitude a
  fifth of that of the first draft, whose automation path its own equation
  does not generate.
- Resource nationalism adoption is high, 63% to 91% depending on the region,
  and does not by itself restore the transition probability — capturing
  more local value and raising broad-based wages are mechanically distinct
  outcomes. The first draft's 99.5–99.9% was an artefact of a one-way
  adoption hazard.
- All parameters are explicitly illustrative and literature-informed, not
  empirically calibrated — the model is a tool for testing whether a
  mechanism changes a qualitative conclusion, not a forecast of any actual
  country's future, consistent with the calibration-honesty standard this
  entire project has held itself to since `FutureWork.md` §2.4.
- The Rust implementation is at `multipolar_sim/src/geopolitical_regimes.rs`,
  runs from the crate's binary with `--geo`, and its test module checks the four
  refinements the first draft left open.

---

## Further reading

- W. Arthur Lewis, "Economic Development with Unlimited Supplies of Labour"
  (1954) — the original Lewis model
- Michael Ross, "Does Oil Hinder Democracy?" (*World Politics*, 2001) — the
  rentier-state mechanism used in Section 2's conflict-risk formula
- Greta Krippner, *Capitalizing on Crisis* (2011, already cited in
  `MULTIPOLAR_GAME.md`)
- Tang & Xiong, "Index Investment and the Financialization of Commodities"
  (2012)
- Kaname Akamatsu's "flying geese" model of sequential East Asian
  industrialization
- Documented 2025 resource-nationalism cases: DRC cobalt export
  restrictions (February 2025), Zimbabwe's unprocessed-lithium export ban,
  Indonesia's unprocessed-nickel export ban (2020)
- Cross-reference: [`MULTIPOLAR_GAME.md`](MULTIPOLAR_GAME.md)
  §2–4, §7; [`NBA_Analogy_Multipolarity_and_Economic_Innovation.md`](NBA_Analogy_Multipolarity_and_Economic_Innovation.md)
  §5–6; [`FASHION_FORCED_OBSOLENCE_AND_TECHNO_FEUDALISM.md`](FASHION_FORCED_OBSOLENCE_AND_TECHNO_FEUDALISM.md)
  §5, §8; [`FutureWork.md`](../FutureWork.md) §2.4
