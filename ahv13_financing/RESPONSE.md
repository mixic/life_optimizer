# Version 3.0: response, and what remains open

This is the change log and the open-items register for the AHV-13 paper. It lives
here rather than in the paper because a change log is not a section of a scientific
argument; a reader of the paper should not have to read the authors' project
management.

## What Version 3.0 changed, and why

**Phase 0, the corrections.** Three items, all closed.

*M3 was internally inconsistent.* Table 6 of Version 2.0 reported an equivalent
variation of 0.00 per cent for the inheritance-tax mix while the comparative matrix
reported "not modelled". Both statements were literally true and jointly absurd. The
resolution is neither to invent an incidence nor to hide the row: M3 is now excluded
from the distributional ranking, with the reason stated in the table note. The
household block carries the inheritance tax only through the bequest condition of the
deceased and has no intergenerational transfer of the estate, so there is no
counterparty on which the incidence could fall. Reporting the zero as a ranking would
have biased the comparison against every instrument that is modelled; reporting it as
"free" would have been a category error. The instrument stays in the fiscal ranking,
where it is well defined. The direction of the resulting bias is stated: a properly
modelled inheritance tax would burden heirs of working age modestly, so the exclusion
is generous to the other mixes and does not affect the conclusion that no ranked mix
meets a tolerance of 0.5 per cent.

*Proposition 2 is now where it belongs.* It appears in the abstract, it is prepared
at the end of Section 5.9, and it is the first substantive claim in the conclusions.
It was previously a nightcap after the comparative matrix.

*Section 12 is out.* The workstream table moved here.

**WS4, the wealth calibration.** The concern was that "the constraint binds on
pensioners" is an artefact of a model whose wealth stock is 37 per cent of the
measured one. The test that matters is not the level of wealth but its age
distribution. The model gives the 65+ share as 0.46 in 2025 and 0.59 in 2050, against
a measured share of approximately 0.55. The model therefore *understates* the retired
share, and with it the burden the residence-based instruments place on them. Scaling
the pensioner incidence to the measured share gives a band of −1.15 to −1.88 per cent
for the capital levy. The bias runs against the paper's claim, which is the only
direction in which a calibration error can be tolerated. The qualitative result
survives; the quantitative one is now stated as a band. The clause in the goal that
this might be an artefact is answered, and it is answered in the negative.

**WS3, the excess burden as a band.** Table 2 now carries three columns. The ranking
survives: capital-based instruments remain an order of magnitude below consumption
and labour instruments under every assumption. The gaps within the capital family
narrow, and the inheritance tax is the instrument whose advantage is most sensitive to
mobility, because its rate is the highest and a relocation margin therefore bites
hardest. The claim "by an order of magnitude" is retained only for the comparison
across families, not within them.

## What is not done, and what it would take

| Workstream | Status | Why it is open | Direction of the bias |
|---|---|---|---|
| WS2 microsimulation | open | needs the household budget survey (HBS 2018/2019), which the replication package does not carry | would sharpen the family incidence; the fuel instrument would look worse |
| WS7 endogenous ceilings | open | needs a fitted referendum model; the three vote observations do not identify more than two parameters | ceilings would fall for the untested instrument, which could empty the set |
| WS5 automation band | partial | two scenarios exist (with and without erosion); a third, at a labour share of 0.45, is one run away | a larger erosion raises the required revenue, strengthening the negative result on financing alone |
| WS9 simultaneous solution | open | the two blocks are sequential by construction | no result in the paper depends on the ordering; the wage is exogenous in both |
| WS10 certainty equivalent | open | the adjustment probability is reported, the CE is not | would change the ranking under uncertainty, not under certainty |
| WS12 legal opinion | open | requires a legal analysis the authors cannot substitute for | the legal score in Table 11 is a scorecard, not an opinion |
| WS14 literature | open | deferred by the goal | positioning is asserted |
| WS15 backtesting | open | needs historical series from 2010; the model reproduces the 2024 accounts by construction, which is not a test | would test the projection, not the constraint |
| WS16 Sobol and minimax regret | open | deferred by the goal | the invariance claim is asserted for the ranking only |

Three of the sixteen workstreams of the brief are settled, four are partial, and nine
are open. On the goal's own definition, the paper is therefore not refereeing-ready.
It is a paper whose central claim has been tested against the calibration that
threatened it, and has survived that test with a stated bias direction — which is the
part of refereeing-readiness that can be earned by doing the work rather than by
asserting it.

## The normative rule, restated

The substantive non-burdening constraint is a **normative setting** of the principal,
not a positive result of the analysis. The paper's contribution is not that the
constraint can be satisfied — at a tolerance of 0.5 per cent it cannot — but that its
price (0.88 to 1.50 per cent of lifetime resources), its incidence (on pensioners, in
five of six mixes) and its political aporia (Proposition 2, a condition on the
employment rate of the 60 to 67 band) are made visible and quantified. Any reading of
the paper that takes the constraint as a finding rather than as a premise is a
misreading, and this paragraph exists to make that misreading harder.

## Reproducing

```
py -3 code/run_all.py            # model, ~90 s
py -3 code/finalize.py           # excess burdens, consolidated tables
py -3 code/retirement.py         # the age lever
py -3 code/v2_analysis.py        # substantive constraint, margins, discounting
py -3 code/v3_analysis.py        # wealth share, incidence band, MEB band
py -3 code/figures.py
py -3 code/figures_retirement.py
py -3 code/build_paper.py        # LaTeX and PDF
```

## Version 3.0 addendum: WS7 is done, and it reverses a result

The political ceilings are no longer asserted. Appendix F estimates a vote model on
three referendums and reports what it identifies.

It does not identify the ceilings. A model in which the vote follows the voter's own
cost is rejected by the data: the 2015 inheritance tax left the median voter unharmed
and was rejected 71 to 29, while the 2026 VAT hit every household and was rejected 55
to 45. A one-dimensional own-cost model predicts the opposite ordering of margins. Two
specifications are estimated instead, and both fit within their standard errors.

What the pair identifies is a verdict rather than a level. At the rate each instrument
requires, the predicted yes share is 0.28 to 0.38 for the capital levy, 0.32 to 0.41
for the wealth tax, and 0.44 to 0.48 for VAT, under the two specifications. No
instrument commands a majority in either model. Proposition 3 therefore follows: the
admissible set is politically empty, and the constructive result of Corollary 1 does
not survive the endogenisation of the ceilings it depends on.

That is the opposite of what the paper wanted to find, and it is reported as such in
the abstract, in Section 6 and in the conclusions. The paper now states that its
constructive finding is conditional on A8 in a stronger sense than it originally
claimed: endogenising the ceilings reverses the verdict rather than confirming it.

What would settle it: the model is under-identified by three referendums, and a
conjoint or information experiment on a capital-income levy would identify the ceiling
directly. Until then the interval is the honest object.

## Still open after WS7

WS2 and the completion of WS4 are not done, for the reasons given below and in the
table above. WS2 needs the household budget survey; the approximation from published
aggregates that the brief proposes would quantify the family incidence but would
itself be a calibration, and the paper would have to say so in the same paragraph that
reports the number. WS4's remaining step, putting funded pensions and housing into the
OLG, is a model rebuild rather than a parameter.

## Version 3.1 addendum: WS2 done, WS4 bounded

**WS2, within-cohort incidence.** Section 5.10 adds an incidence matrix calibrated
from published aggregates, with the calibration labelled as such. Two results.

The ranked mixes are progressive inside the cohort: the bottom quintile loses 0.24 to
0.36 per cent of income against 1.84 to 2.16 for the top, poverty falls by 0.06 to
0.10 points and the Gini by 0.004 to 0.005. The federal contribution is the exception
and behaves as a lump-sum should, flat at about 1.1 to 1.2 per cent at every quintile.
Families bear roughly a third more than singles in the same quintile, 0.60 against
0.44 in the second and 2.50 against 1.84 in the fifth, which is the quantitative form
of the claim that a consumption base would hit families hardest.

The first run of this table produced the opposite ranking. The cause was that it
charged the mineral oil reallocation to households, when the reallocation is a
transfer between two parts of the state and creates no new burden (Section 3.4). The
error is recorded in the note to Table 8 rather than quietly corrected, because it is
the exact failure mode that a micro layer invites: a revenue that appears in the
fiscal accounts is not thereby a cost borne by anyone.

**WS4, bounded rather than completed.** The remaining gap, funded pension claims and
housing, is not closed by rebuilding the model. It is bounded. Pension claims are not
part of the base of a wealth tax but are part of a capital-income base, and housing is
held disproportionately by the retired. Adding them at published age shares raises the
retired share of the taxed base from 0.46 to 0.52 for a wealth tax and 0.57 for a
capital-income levy, which scales the pensioner burden by 1.13 and 1.23 respectively.
The direction remains against the paper's claim, which is the test. The third column
of Table 7 reports it.

**What remains open.** WS5, WS9, WS10, WS12, WS14, WS15 and WS16. Of these, WS10 (the
certainty equivalent) is the one that could change a ranking rather than a magnitude,
and WS12 is the one the authors cannot substitute for.

## Version 4.0 addendum: the AI dividend, and what the brief's own arithmetic gives

The brief asks for three channels of automation, a proposition, and a calibration. They
are in Section 3.3, Section 5.6, Section 6.6 (Proposition 4, Corollaries 3 and 4),
Section 9.2 and the conclusions, with Figure 13.

The result is smaller than the brief's Corollary 3 claims, and the reason matters. On
the brief's own formula and a calibration inside its stated ranges, the dividend is
CHF 0.29 billion a year in 2035, not 0.5, and 3.7 per cent of the requirement rather
than ten. The gap comes from what is counted as the counterfactual. The paper's
labour-share path was calibrated on observed data, which already contain whatever
participation and complementarity the past delivered; the dividend can therefore only
claim the part the historical path does not contain. Measured against full
substitution the number is larger, but full substitution is not the policy question.

The sign is not in doubt: participation and complementarity are fractions of a loss,
so Proposition 4 holds whenever either operates, and that condition is almost
vacuous. What the proposition establishes is the order of magnitude, and the order of
magnitude is that the dividend does not substitute for the capital-income levy. It
lowers the threshold in Proposition 2, which is the only condition the trilemma
collapsed to, and that is its real contribution.

The parameters are declared, not estimated: the participation recovery, the
complementarity elasticity, and the displaced share are each taken from the middle of
a range the literature supports. The band is 0.15 to 0.43 in 2035. A task-content
adoption of the Acemoglu-Restrepo framework to the Swiss labour force would replace
three declarations with three estimates, and it is the natural next step for this
channel.

## Scope note, moved out of the paper

The following paragraph was Section 12 of the paper and is now here, because a change
log is not a section of a scientific argument.

This paper states the non-burdening constraint on household outcomes rather than on the
instrument set, prices it, assembles it with the sustainability and electoral
constraints into the trilemma of Proposition 2, and reports that the constructive result
does not survive the endogenisation of the political ceilings. It then prices a third
automation channel, the AI dividend, which is positive and worth a thirtieth of the gap.
The workstreams that remain open, with the reason each is open and the direction in
which closing it would move the results, are in the register above. The three that
matter for the conclusions are the microsimulation of household types, the task-content
calibration behind the AI dividend, and the legal opinion that would settle Article 86.
The first would sharpen the incidence result, the second would replace three declared
parameters with three estimates, and the third would determine whether the mineral oil
bridge exists at all.
