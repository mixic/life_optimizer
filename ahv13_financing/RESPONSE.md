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

*The trilemma is now where it belongs.* It appears in the abstract, it is prepared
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
five of six mixes) and its political aporia (Proposition 5, a condition on the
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
py -3 code/micro_hbs.py          # the synthetic population behind Section 5.10
py -3 code/figures.py
py -3 code/figures_retirement.py
py -3 code/figures_micro.py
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
instrument commands a majority in either model. Proposition 2 therefore follows: the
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
are in Section 3.3, Section 5.6, Section 6.5 (Proposition 3, Corollaries 3 and 4),
Section 9.2 and the conclusions, with Figure 7.

The result is smaller than the brief's Corollary 3 claims, and the reason matters. On
the brief's own formula and a calibration inside its stated ranges, the dividend is
CHF 0.29 billion a year in 2035, not 0.5, and 3.7 per cent of the requirement rather
than ten. The gap comes from what is counted as the counterfactual. The paper's
labour-share path was calibrated on observed data, which already contain whatever
participation and complementarity the past delivered; the dividend can therefore only
claim the part the historical path does not contain. Measured against full
substitution the number is larger, but full substitution is not the policy question.

The sign is not in doubt: participation and complementarity are fractions of a loss,
so Proposition 3 holds whenever either operates, and that condition is almost
vacuous. What the proposition establishes is the order of magnitude, and the order of
magnitude is that the dividend does not substitute for the capital-income levy. It
lowers the threshold in Proposition 5, which is the only condition the trilemma
collapsed to, and that is its real contribution.

The parameters are declared, not estimated: the participation recovery, the
complementarity elasticity, and the displaced share are each taken from the middle of
a range the literature supports. The band is 0.15 to 0.43 in 2035. A task-content
adoption of the Acemoglu-Restrepo framework to the Swiss labour force would replace
three declarations with three estimates, and it is the natural next step for this
channel.

## Version 5.1 addendum: the consistency pass, and the numbering behind it

This round is not a new result. It removes a contradiction, and it fixes a class of
handwork error that the review had begun to find and that ran further than the review
saw. Proposition numbers in this log follow the paper as it now stands; where an earlier
version numbered them differently, the mapping is trilemma 2 to 5, aporia 3 to 2, AI
dividend 4 to 3, AI-attributable levy 5 to 4.

**The contradiction is gone.** Section 11 said the AI-attributable profit tax was "not
in the model", "not tested" and "described without being priced", while Sections 5.9 and
6.6 modelled it, stated it as a proposition and priced it. The conclusions now report
what the paper establishes: modelled and priced in Section 6.6, $\varepsilon^{*}$ from
1.7 to 0.3 per cent of lifetime resources, a rate of 33 per cent against 2.2 on the
wider base, an attribution that no Swiss statistic supports, and a majority capability
that Appendix F cannot establish. The word "conjecture" is out of the paper. It was the
residue of the draft in which the instrument genuinely was not modelled, and leaving it
in would have been the one error a referee was certain to find.

**Every numbered object now carries the number the text gives it.** This went further
than the figure order the review caught, and three of the four were printing errors, not
ordering preferences.

*Figures.* Renumbered in order of appearance, 1 to 16, and the files renamed to match
(fig1 to fig14). The AI-attributable figure moved from Section 5.9 to Section 6.6, where
Proposition 4 formalises the instrument, so the incidence and the proposition that
contains it now sit together and Section 5.9 prices only the six original mixes. In-text
references are emitted as `\ref`, so a printed number can no longer disagree with the
number in the source.

*Propositions.* These were not merely out of order, they were printed one lower than
they were called from Section 6.4 onward, because amsthm numbers by appearance and the
Markdown declared the number it wanted. The trilemma was called Proposition 2 while
appearing last. They are now in order of appearance: existence 1, aporia 2, AI dividend
3, AI-attributable levy 4, trilemma 5. Every reference was remapped, including the
conclusions, the abstract and the change log above.

*Tables.* These had no LaTeX caption at all. The bold "Table n." line sat above the
tabular as an ordinary paragraph, free to float away from its table across a page break.
They now carry a real caption, with the counter forced to the declared number.

*Equations.* Equation (3) was tagged with `\quad` rather than `\qquad`, so it was never
numbered and every equation after it printed one lower than the text cited it. Fixed,
and the counter is forced to the declared number.

The build now fails if any of the four sequences is out of order. That is a guard rather
than a fix, and it is the one part of this round that should outlive the round: the class
of error the review found can no longer recur silently.

**Corollary bodies leaked their asterisks.** Multi-line italic statements were converted
one line at a time, so the opening and closing italic markers never met. The PDF printed
literal asterisks around Corollaries 3 and 4, and parts (ii) and (iii) of the
AI-attributable proposition fell outside the statement they belong to. Statements are now
joined per paragraph, and a numbered part stays inside its environment.

**The comparison of $\varepsilon^{*}$ is stated as what it is.** Both values come from
the same partial-incidence accounting with the revenue held at CHF 5.0 billion, not from
the overlapping-generations block, and the paper says so and explains why neither is
comparable to the 1.18 of Table 6. The claim that the burden "switches to the worker" is
also exactly knife-edge at the calibrated labour share: worker and pensioner bear 0.33
per cent each, and the worker binds only for a labour-incidence share above 0.30. The
paper now reports the fall in the maximum as the result and the identity of the binding
type as a property of the incidence assumption. The review asked for "the burden shifts
from pensioners to workers"; the paper says "moves off the pensioner", and the difference
is deliberate.

**The rate gap is fifteen, not six.** 33.3 against 2.2 per cent. The review's draft
paragraph said six times, which is what 33 against 5.6 would be; the abstract, Section
1.4, Proposition 4 and the conclusions all say fifteen.

**Abstract and Section 1.4 carry Proposition 4.** One sentence in the abstract and a
ninth contribution, which the review was right to miss: the most original instrument in
the paper was not in the list of what the paper does. Section 3.4 pointed at Section 6.5
for the evaluation of the variant; the evaluation is in 6.6, and the incidence split is
cited where it is used.

**Appendix F and Appendix G are in the document.** Table 14 sits in Appendix F, and the
legal map of Appendix G refers to Figures 13 and 14, all checked in the built PDF rather
than in the source. The review could not see them because its copy was truncated;
nothing was missing.

**What was deliberately not done here, and then was done.** Section 1.3 kept equations (1)
to (3) in this round, on the argument that moving them would renumber the whole equation
system. The author overruled that in the next round. Version 5.3 records the move and what
it cost.

Two draft artefacts came out of the paper in the same pass, because they belong in this
log and not in a submission: the two self-references to "Version 2.0" and the phrase
"the ceilings of the earlier version". The abstract sentence was rewritten again, and
more substantially, in Version 5.2 below, which also records the seven further references
of the same kind that this pass did not catch.

## Version 5.2 addendum: the paper stops describing its own revision history

The author's objection was to a sentence that a reader cannot decode, and it was right
on the principle and narrower than the practice. "Version 2.0" was one instance; a search
for the same class found eight more, and one of them was a statement about the constraint
that was not merely obscure but wrong.

**The constraint is added, not substituted.** The abstract said that the formal
non-burdening constraint is *replaced* by a substantive one. It is not: Section 3.5 keeps
constraint (9) in force and imposes the equivalent-variation constraint *alongside* it,
and the admissible set of Section 6.7 is defined by both, $G_0 \le 0$ and
$\Delta EV \ge -\bar\varepsilon$ together. The sentence now reads: "A substantive
constraint is then imposed alongside the formal one, stated on the equivalent variation of
working-age and retired households." So the edit is a correction of fact and not only of
tone, and the fix is in the direction the author asked for.

**A second "Version 2.0" was still in Section 3.5.** It survived the earlier pass because
the line break fell between the word and the number, so a line-based search could not see
it. Section 3.5 now opens "The constraint in (9) is formal: it forbids two instruments
and says nothing about who ends up paying", and the substantive constraint is "imposed
alongside it".

**"The brief" was the largest instance, and it appeared five times.** Sections 3.5, 5.2,
5.6, 5.9 and 8.1 referred to a document the reader has never seen, in a voice that made
the paper sound like a commissioned report. They are gone: the constraint is now simply
formal, the tolerance of one half of one per cent is "taken as the illustrative value",
the bias of the calibration is "stated rather than left to the reader", and Section 8
opens with the separation between positive and normative claims rather than with the
instruction to produce it.

**Four more of the same kind.** "A hard constraint imposed by the principal" (Section
1.2) is now "a constraint that the analysis accepts rather than derives". "A companion
Monte Carlo simulation" (abstract) is a Monte Carlo simulation; there is no companion
paper. "An earlier run of this table charged the reallocation to households" (Section
5.10) is now a conditional: charging it to households would reverse the ranking, which
is why Section 3.4 insists on the transfer treatment, and the reader is told the argument
rather than the authors' history. And "the question it was asked" (Sections 5.9 and 11)
is now "its own question" and "the form the paper's answer takes", because nobody asked
the paper anything.

What is left is the word "version" in three places where it means a variant of a
baseline or of an argument rather than a version of the paper, and those are correct
English.


## Version 5.3 addendum: the derivation leaves the introduction, and the appendices are verified

This round answers four points. Two of them were verification requests that a truncated
upload had turned into open questions, and both close in the affirmative.

**Appendix F and Appendix G are in the document, and here is where.** Appendix F, the
endogenous political ceilings, opens on page 44 and runs to page 46; its vote model is
estimated on the three referendums in Table 14, which prints on page 45 with the predicted
yes share for all five instruments under both specifications. Appendix G, the legal
assessment, opens on page 46 and closes before the references; its score of Table 12 is
stated in G.3. The legal map of Appendix G refers to Figures 13 and 14, which print on
page 37 in Section 9.3. Nothing is missing, and Proposition 2 is derived rather than
asserted: the proof sketch cites Table 14 and the monotonicity of the yes share in the
rate.

**The conclusions are complete.** The sentence the upload cut, "the rate that raises the
whole of it on this base is 33 per cent against 2.2 per cent on the wider one", continues
in the document with "and the household type on which the constraint binds is the worker
for any labour-incidence share above the calibrated 0.30". Section 11 runs from page 40 to
the references and ends, as intended, on the labour-market variable rather than on a tax.

**The derivation moved out of Section 1.3, and the cost was paid rather than avoided.**
Equations (1) to (3) and the paragraphs that carry them are now Appendix A.1, where the
amplification factor already lived; Section 1.3 states the mechanism in words, says that
the arithmetic is in Appendix A.1, and reports the result the paper actually uses: the
required permanent revenue approximately triples when the labour share falls from 0.60 to
0.50, from CHF 2.5 to 3.0 billion a year to CHF 7 to 9 billion. The cost was the
renumbering I had refused to pay in the previous round: the body equations (4) to (16) are
now (1) to (13), the appendix series is (A1) to (A9), and every citation moved with them,
including the two that point from the body into the appendix (the identity in (A1) in
Sections 3.6 and 5.8, the boomerang chain (A3) in Sections 1.3, 3.2, 5.8) and the two that
point from Appendix C to (A8) and (A9). The build's equation check makes a mistake in the
tags impossible to miss and a mistake in a citation easy to check by hand, which is what
was done: every "(n)" in the paper was read against the equation it now denotes.

**The two densest sections were split.** Section 5.9 now separates the M3 exclusion from
its justification, the result at a one-half tolerance from its interpretation, the
pensioner calibration from the bias direction, and the bias direction from its
consequences. Section 6.4 separates the aporia from the argument about what it costs the
paper to report it. Nothing was cut; the paragraphs were cut.

**Two defects surfaced while doing it.** The appendix subsection headings printed their
labels twice, "F.1 F.1 The vote", "G.1 G.1 The constitutional structure", because the
converter stripped the number from a numeric heading ("1.1 The referendum") but not from
an alphabetic one, and LaTeX numbers subsections itself. The heading function now strips
both forms and refuses to pass a heading that still carries a label. And the first column
of the seven- and eight-column tables was justified, which squeezed the spaces out of a
short label and printed "M3MO+inheritance" in Table 6; both now use ragged-right.

Sixty-nine pages, equations (1) to (13) and (A1) to (A9), figures 1 to 16, tables 1 to
14, propositions 1 to 5, no undefined references, no warnings.
## Version 5.4 addendum: the microsimulation, and the legal memorandum

Two of the open workstreams, WS2 and WS12, are closed to the extent they can be closed
without a data licence and without a lawyer. Neither is what the workstream register asked
for in the strict sense, and both say so in the paper.

### The micro layer is a population now, not a multiplier

Section 5.10 ran on an incidence matrix that distributed a known aggregate burden across
five quintiles with a declared multiplier for household type, and said so in every
paragraph. It is now thirty household cells, five equivalised-income quintiles crossed
with six household types, each with a weight, a disposable income and four budget shares
(fuel, consumption, capital income, wealth), each share responding to equivalised income
and to household size with an elasticity that is drawn rather than fixed. The burden of a
mix is computed on the cells, and the poverty rate, the Gini and the burden by household
type are computed on the resulting distribution. The module is `code/micro_hbs.py`; the
cells and the declarations are Appendix H and Table 15.

What it is not is the household budget survey. The unit records are not in the replication
package and are not publicly downloadable, so the population's marginals are declared
inside the published ranges: fuel at 4.8 per cent of income, consumption at 78, capital
income at 8, wealth at 4.0 times income, four income elasticities and four household-size
elasticities, two retired multipliers, a lognormal with sigma 0.55 that gives a Gini of
0.284, and a poverty line placed where the published rate of 8.7 per cent falls. Every
statistic that depends on a declaration is reported with its 10 to 90 band over 1,000
draws.

The results confirm the old table rather than overturning it, which is the useful
outcome. The quintile profile of the capital mixes is -0.20 to -2.54 per cent of income
against the old -0.24 to -2.16; the Gini falls by 0.0014 to 0.0041 against the old 0.0004
to 0.0049; the federal contribution is flat at 1.39 per cent. The family differential is
now a product of the household-scale elasticities instead of a declared factor, and it
comes out at 1.28 for the capital levy with a band of 1.12 to 1.46, and 1.21 for VAT. The
old factor of one third sits at the top of that band, and the paper now says so.

One number changes meaning rather than value. The old table reported poverty changes of
-0.01 to -0.10 points without saying which line it was measuring against. The new one
reports the relative measure, in which the line moves with the median, and states the
fixed-line variant in the note: on a fixed line every mix raises poverty, by 0.06 to 0.41
points, because every mix takes income from every household. Both statements are true and
they answer different questions; the table now says which question it is answering.

Figure 6 gains a third panel, the family differential by instrument with its band, and
Appendix H replaces the paragraph of caveats with thirty rows and the five declarations
behind them.

### The legal appendix is a memorandum now

Appendix G was two pages and three paragraphs. It is now eight sections in the form a
legal opinion takes: the three questions (competence, level of the norm, existing
destination) and why they come apart; Article 86 in full, with the statute, the two
readings of the earmarking, and what would settle the question; Article 128, with the
surcharge inside the direct federal tax separated from a separate federal tax on capital,
wealth or inheritance, and with the cantonal dimension; Articles 112, 126 and 130; the two
referendum regimes and how the instruments sort under them; the 40 per cent question and
why the paper's treatment of it is conservative; the score and the probabilities; and the
five questions a formal opinion would still have to take.

The probabilities of Section 9.3 are now derived rather than set. They are the probability
that a **legal path** to an instrument exists, not the probability that it is politically
successful, which is Appendix F's object, and the appendix says so and then decomposes
each one: the mineral oil reallocation at 0.70 from two readings of Article 86 given equal
weight, the capital levy at 0.73 from the surcharge reading and a contested competence, the
two amendment instruments at 0.36 and 0.34, the federal contribution at 1.00. Section 9.3
was rewritten to match: the legal uncertainty is second-order against the political one,
and the paper no longer blurs the two.

What it is not is a Rechtsgutachten. The provisions are paraphrased and flagged as needing
a check against SR 101, the practice is cited only where it is documented, no case law is
invoked that has not been read, and the two places where the doctrine is genuinely open are
stated as open rather than resolved. A lawyer would have to confirm every step; what the
appendix does is make each step explicit enough to be confirmed.

### The incident

A block of the authors' own working notes and of a shell command was written into the
paper by a here-string that ended one line too late. LaTeX accepted most of it and failed
only on a check mark, which is why the build caught it; the block is cut, Appendix G is
spliced from clean source, and the whole file was searched afterwards for stray markup,
of which none remains. It is recorded here because it is the kind of defect that a build
does not always catch, and because the paper had already been through one round of checking
numbering and nothing else.

### What the two deliverables are not

The microsimulation is static and synthetic: no behavioural response, no eligibility
rules, no second-round effects, no transitions. It distributes a burden that the
overlapping-generations block computes; it does not compute that burden. The memorandum is
doctrinal and not authoritative: it states the structure of the legal question, not the
answer to it. Both are labelled in the paper, in Section 5.10, in Appendix G and in
Section 10, and the labels say which sentence is a result and which is a reading.

## Version 5.5 addendum: two break-evens, and what they do to the paper's weakest points

This round adds no new instrument and no new model. It attacks the two questions a
referee would ask first, and it finds that one of them changes a sentence in the
limitations.

### The levy is shifted to wages, and the paper had the sign of the consequence wrong

Section 10 said that shifting "would weaken the case for the capital levy, because part of
its burden would land on the active workforce". The premise is right. The conclusion is
half right, and the half that is wrong is the one the paper's own metric measures.

With resources of CHF 450 bn for workers and CHF 120 bn for pensioners, a pensioner share
of the taxed base of 0.40 and a shifting share lambda, the two burdens are lambda*R/450 and
0.40*(1-lambda)*R/120. Their maximum is minimised exactly where they cross, at lambda* =
phi*R_W/(R_P + phi*R_W) = 0.6, and the crossing gives the whole story: the constraint's
maximum falls from 1.67 per cent to 0.67 over the range, while the burden on workers rises
from zero to 0.56 per cent over the empirical 0.4 to 0.5. The statistic improves as the
policy worsens, which is the strongest argument in the paper against reading the constraint
as a single number.

The empty set at a half of one per cent survives the channel. The verdict at one per cent
does not: it becomes admissible for shifting shares between 0.4 and 0.9. The pensioner
result survives the empirical range, and at 0.5 the two burdens are 0.83 and 0.56, which is
a thinner margin than the paper had before.

Corollary 5 and Section 6.8 carry this, Appendix I and Table 16 carry the grid, and Section
10's first limitation now says that the limitation is about the reading of the constraint
rather than about its level. The abstract, the conclusions and the list of contributions
each gained one clause, because three of them made a claim about the levy that the new
corollary sharpens.

### The automation scenario is a scenario, so here is where it breaks

The paper's largest assumption is the labour-share path, and the honest response is a
break-even rather than another scenario. Re-solving the mineral-oil-plus-capital mix for a
grid of terminal capital shares gives: 2.18 per cent of the capital base at 0.50, 2.49 at
0.52, 2.80 at 0.54, 3.10 at 0.56, 3.72 at 0.60. The 3 per cent ceiling of A8 is reached at a
terminal capital share of 0.553, a labour share of 0.447. The calibrated scenario uses
about three quarters of the levy's headroom, and the constraint survives any decline of the
labour share to 0.45.

The number is worth reading twice, because it cuts both ways. It says the paper's
conclusion is robust to a labour share materially below the calibrated one, which is the
reassurance the scenario needed. It also says that the answer is not robust to an
automation story much faster than the paper's: a labour share of 0.40 puts the levy at 3.72
per cent, a quarter above its ceiling, and the mix would have to move to the wealth and
inheritance bases, which is exactly the trade-off Section 6.7 prices.

### What this makes the paper, and what it still is not

Two propositions with closed-form turning points, a synthetic-population microsimulation
with bands, a doctrinal legal memorandum and two break-evens are a different paper from the
one that had one model and a table of scenarios. They do not make it a JEEA paper. What is
still missing, in the order a referee would raise it:

1. **Unit-record microsimulation.** The synthetic population declares what the HBS would
   estimate. Section 5.10 says so, Appendix H lists the declarations, and the module would
   take the file without a rewrite. Until then the within-cohort results are a
   well-labelled construction, not an estimate.
2. **An identified automation path.** The labour-share scenario is calibrated, and the
   break-even bounds its influence rather than identifying it. A task-content estimate for
   the Swiss labour force, in the Acemoglu-Restrepo framework, is the missing piece, and it
   would replace the scenario with a measurement.
3. **A theory of the optimal mix.** The paper shows which mixes are admissible and at what
   cost, not which mix a government that valued both constraints would choose. The
   ingredients are there, the excess burdens of Table 2 and the incidence of Table 6, and
   the problem is a constrained minimisation with two shadow prices; it is not written.
4. **A formal legal opinion.** Appendix G is the doctrinal structure, not the opinion.

The first two are data work and the third is a week of theory. None of them changes the
paper's central claim, which is a statement about the price and the incidence of a
constraint rather than about an instrument.

## Version 6.0 addendum: the v2 brief, what the data permit, and what is deferred

The v2 brief asks for five upgrades. One is delivered in this round, one is delivered as a
documented delta with a decision, and three are set out with the data they need. The order
matters, because everything downstream depends on the first.

### Task 1, the July 2026 baseline: verified, measured, and deliberately not adopted yet

The revision is real and it is larger than the brief states in the years that matter. The
BSV perspectives of 2 July 2026, in 2025 prices, put the current-account result at −1.3 bn
in 2026, −2.6 in 2030 and −4.9 in 2035, with the fund at 51 per cent of annual expenditure
in 2035 and 23 per cent in 2040. The paper's August 2025 baseline has −1.1, −1.9 and −4.2,
with 60 and 33 per cent. The average over 2031 to 2040 is −4.1 bn against −3.7.

What that does to the constraint is measured, not asserted. Discounting the difference at
the paper's 2 per cent and adding the terminal perpetuity gives +6.3 bn over 2026–2040 and
+8.2 bn in the tail, so G0 rises by 14.5 bn, from 551 to about 566, and the required
permanent revenue rises by 0.29 bn, from 7.0 to about 7.3. Every required rate rises by
about four per cent, the constructive margin narrows from 13 to 8 per cent, and every
negative result strengthens. Appendix J carries the two series, the table and the
arithmetic; `code/baseline_2026.py` and `data/bsv_2026-07_referenz.csv` reproduce it.

The baseline is not switched in this round, for three reasons that are stated in the
appendix: the ATLAS component table is not in the package, so imposing a net-result series
on the old expenditure and revenue components would misstate the incidence; the delta is
small against the discount-rate uncertainty the paper already reports; and a recalibration
that is not carried through every table and figure would leave the paper inconsistent. The
delta is the acceptance test for the switch, and the switch itself is one parameter and a
re-run once the component table is available.

### Task 4, municipal voting: the data is not a dataset

The brief asks for the 2,100 municipal results of 29 November 2026. What is published is
per-municipality pages and cantonal summaries, not a machine-readable file in the
replication package. Without the unit records the Volksmehr and Ständemehr cannot be
estimated at the municipal level, and a three-point national fit cannot be replaced by a
three-point national fit with more decimal places. What can be built now is the estimator
and the protocol: a municipality-level logit with canton fixed effects, a yes share
regressed on the predicted own cost, urbanity and language region, estimated separately for
the popular and the cantonal majority. It needs one CSV with municipality id, canton, yes
share, turnout, population and the urbanity class, and the model would then produce both
majorities from the same coefficients.

### Tasks 2, 3 and 5: what they need, and why they are not in this round

Each of the three changes the model rather than measuring it, and each has a dependency on
Task 1 that makes it cheaper to do after the baseline switch.

- *Task 2, the three pillars.* The paper's capital-income levy falls on household capital
  income and the wealth tax on private net wealth; occupational pension claims and Pillar
  3a balances are neither, which is why the cantonal wealth tax does not reach them. The
  model's aggregate wealth mixes the three, so the taxable base is overstated by the
  pension assets, roughly a quarter of the total. The correction is to split the aggregate
  into taxable and exempt components and to re-run the wealth tax and the capital levy on
  the taxable part, which raises the required statutory rate by the ratio of the two bases.
  It is a model change, and its size is large enough to move the capital levy towards its
  ceiling.
- *Task 3, the frictions.* The paper already carries a relocation semi-elasticity in the
  band of Table 2 and it reports the wealth-tax marginal excess burden as a lower bound for
  that reason. What the brief asks for is a net-revenue curve with a Laffer point, built
  from three channels: the exemption of private capital gains, the retention of profit
  inside holding structures, and the migration of top wealth holders. Two of the three are
  a function of the rate and can be imposed as declared elasticities with bands; the
  third needs the cantonal data on wealth-tax base migration.
- *Task 5, sectors and hybrids.* The hybrid packages need only a relaxation of the
  constraint, which is a filter in `solve_mix`, and a Pareto frontier over the relaxed set:
  this is the cheapest of the three and could be done in a round of its own. The sector
  split needs sectoral labour shares and task content, which is the same data problem as
  the AI dividend's three declared parameters.

### What the brief gets right, and what it overstates

Two of the five diagnoses are sharp: the baseline is a year behind, and the "zero wage, zero
VAT" constraint is a modelling choice that excludes the compromises Swiss politics actually
produces. The third, that the political model rests on three referendums, is right about
identification and wrong about the remedy, since the municipal data would identify a
cross-section of the same vote rather than the counterfactual. The fourth and fifth, on the
pillars and the frictions, are right about the omissions and understate their direction: the
wealth and capital bases are *overstated* by the pension assets and *understated* by the
reliefs, and the two do not cancel in a known direction.

The paper's central claim does not depend on any of the five. It is a statement about the
price and the incidence of a constraint, and all five change the price, not the object.

## Version 6.1 addendum: the hybrid frontier, and the v1-to-v2 delta table

### Task 5, delivered: what a concession buys and what it costs

Section 5.11, Appendix K, Table 18 and Figure 15 price the constraint by relaxing it. A grid
of payroll and VAT concessions from zero to 0.6 points, sixteen cells, each re-solving the
mineral-oil-plus-capital mix so that the sustainability constraint still holds, with the
payroll increase carried through the overlapping-generations block so that the labour-supply
response is inside the revenue it raises.

Three results. Each point of concession buys about half a point of the capital levy: the rate
the levy still needs falls from 2.0 per cent to 0.7 across the grid. The excess burden per
franc of revenue rises from 0.13 to 6.97 per cent, a factor of fifty-four, and the wage
contribution is what drives it, with a marginal excess burden of 0.164 against the levy's
0.0019. And the vote model cannot adjudicate the packages: the predicted yes share is 0.28 for
the pure mix and 0.44 for every package with a visible concession whatever its size, because
the model scores visibility and carries no benefit side.

The third result is a limitation and the paper reports it as one. A model that prices the cost
of a measure and not its benefit cannot compare a package that raises visible taxes with one
that raises invisible ones; it can only say that the invisible one is scored better, which is
what Proposition 2 already said. The section therefore separates what the model establishes,
the efficiency price of the constraint, from what it cannot, the political price of the
compromise.

The no-concession cell of the grid gives 2.0 per cent where Table 1 gives 2.18, because the
module solves the fiscal constraint without the behavioural refinement of Section 5.3. The
appendix note says so; the differences across the grid are unaffected.

### The v1-to-v2 delta table

Required by the brief, and the honest form of it: every row is either delivered, measured
rather than adopted, or blocked with the data it needs.

| Item | v1 (November 2026) | v2 | Where |
|---|---|---|---|
| Fiscal baseline | BSV August 2025, 2024 prices: −4.2 bn in 2035, fund 60 / 33 per cent in 2035 / 2040 | BSV July 2026: −4.9 bn, 51 / 23 per cent; measured, not adopted | Appendix J |
| Intertemporal gap G0 | 551 bn | 566 bn if the baseline is switched (+2.6 per cent) | Appendix J |
| Required permanent revenue | 7.0 bn | 7.3 bn if switched (+0.29) | Appendix J |
| Within-cohort layer | five quintiles, declared family multiplier 1.33 | thirty cells, synthetic population, 1,000 draws, family differential 1.28 [1.12, 1.46] | Section 5.10, Appendix H, Table 15, Figure 6 |
| Poverty measure | change, line unspecified | relative line, fixed-line variant in the note | Table 8 |
| Legal position | three paragraphs, a score | eight-section doctrinal memorandum, probabilities derived | Appendix G |
| Wage shifting of the levy | listed as a limitation, sign stated wrong | Corollary 5, turning point at a shifting share of 0.6 | Section 6.8, Appendix I, Table 16 |
| Automation scenario | two scenarios | break-even at a labour share of 0.447 | Section 5.6 |
| Hybrid packages | excluded by construction | sixteen-cell grid, excess burden up by a factor of 54 | Section 5.11, Appendix K, Table 18, Figure 15 |
| Municipal vote model | three national observations | unchanged; estimator and data protocol specified | below |
| Pillar 2 / 3a split | single aggregate wealth | unchanged; model change scoped | below |
| Tax frictions | relocation band in Table 2 only | unchanged; two of three channels are declared elasticities away | below |

### What is still open, and in which order

*Pillar 2 and 3a (Task 2).* The capital-income levy falls on household capital income and the
wealth tax on private net wealth; occupational pension claims and Pillar 3a balances are
neither, which is why the cantonal wealth tax does not reach them. The model's aggregate
wealth mixes the three, so the taxable base is overstated by the pension assets, roughly a
quarter of the total. The correction splits the aggregate and re-runs both residence-based
instruments on the taxable part, which raises the required statutory rate by the ratio of the
bases and moves the capital levy towards its ceiling. It is a model change of the same order
as the three-pillar rebuild the brief asks for.

*Tax frictions (Task 3).* Two of the three channels, the exemption of private capital gains and
the retention of profit inside holding structures, are a function of the rate and can be
imposed as declared elasticities with bands, in the same way as the relocation semi-elasticity
already in Table 2. The third, the migration of top wealth holders, needs the cantonal wealth
tax data on base migration, which is not in the package.

*Municipal voting (Task 4).* The estimator is specified: a municipality-level probit of the yes
share on the predicted own cost, an urbanity class and a language-region dummy, with canton
fixed effects, estimated separately for the popular and the cantonal majority. It needs one
CSV with municipality id, canton, yes share, turnout, population and urbanity class. The
2,100 results are published as per-municipality pages, not as a dataset, so the estimator
cannot be run in this package.

*The baseline switch (Task 1).* One parameter change in the fiscal block plus a re-run, with
the +14.5 bn and +0.29 bn of Appendix J as the acceptance test, once the ATLAS component table
is available.

## Version 6.2 addendum: the three pillars, and a result that reverses

### Task 2, delivered: what the exemption does to the wealth tax

Appendix L prices the split. Measured household wealth is CHF 4.9 trn, of which CHF 1.2 trn
is occupational pension capital and CHF 0.15 trn tied retirement accounts, so 28 per cent of
the stock is outside the base of every residence-based instrument the paper evaluates. The
cantonal wealth taxes reach private net wealth and neither of the pillars; the capital-income
levy reaches household capital income, which already excludes the funds' returns.

The relevant parameter is not the 28 per cent of total wealth but the exempt share of the part
above the CHF 5 m threshold, because Pillar 2 is capped by the insured salary and 3a by the
contribution limit, so pension claims are large in the middle of the distribution and small at
the top. That share is declared at 10 per cent with a range of 5 to 20.

Three results, and the third is a reversal.

The ceiling is consumed. The rate the wealth tax needs rises from 0.459 per cent on the total
base to 0.510 at the central exemption, which is above the 0.5 per cent ceiling of A8, and the
share of the ceiling rises from 92 to 102 per cent, with a range of 97 to 115 across the
declared exemption. The paper's M2 mix, which ran at 90 per cent of its ceiling, runs at or
beyond it.

The pensioner result weakens. The retired lose about a third of their wealth-tax burden because
between 38 and 42 per cent of their wealth is a pension claim, against a tenth for a working
couple.

The ranking reverses. On the total base the retired couple is the most burdened household type;
on the exempt base it is the couple with children, which is the household the non-burdening
constraint was written to protect. The paper's pensioner result is therefore a property of the
base the model carries, and the paper now says so where it reports the result, in Section 5.9,
and where it lists the limitations, in Section 10.

What is not done is the re-run of the capital-income levy on the split base. Its channel is
different and smaller, because the funds' returns never enter the household base; but the
retired's private capital income is smaller than the model's aggregate assumes, so their
burden falls there too and the required rate rises. The direction of both errors is stated in
Appendix L, and Table 6's pensioner burden is labelled an upper bound.

### Delta table, updated

| Item | v1 (November 2026) | v2 | Where |
|---|---|---|---|
| Fiscal baseline | BSV August 2025, 2024 prices: −4.2 bn in 2035, fund 60 / 33 per cent | BSV July 2026: −4.9 bn, 51 / 23 per cent; measured, not adopted | Appendix J |
| Intertemporal gap G0 | 551 bn | 566 bn if the baseline is switched | Appendix J |
| Required permanent revenue | 7.0 bn | 7.3 bn if switched | Appendix J |
| Within-cohort layer | five quintiles, declared family multiplier 1.33 | thirty cells, 1,000 draws, family differential 1.28 [1.12, 1.46] | Section 5.10, Appendix H |
| Legal position | three paragraphs, a score | eight-section doctrinal memorandum, probabilities derived | Appendix G |
| Wage shifting of the levy | a limitation, sign stated wrong | Corollary 5, turning point at 0.6 | Section 6.8, Appendix I |
| Automation scenario | two scenarios | break-even at a labour share of 0.447 | Section 5.6 |
| Hybrid packages | excluded by construction | sixteen-cell grid, excess burden up fifty-four times | Section 5.11, Appendix K |
| Pillar 2 / 3a | one stock of household saving | split; the exemption consumes the wealth tax's headroom and reverses the household ranking | Appendix L, Tables 19 and 20 |
| Municipal vote model | three national observations | unchanged; estimator and protocol specified | change log 6.1 |
| Tax frictions | relocation band in Table 2 | unchanged; two of three channels are declared elasticities away | change log 6.1 |

### What is left

Task 3, the tax frictions, is the next and the last of the model changes: two of the three
channels are declared elasticities with bands and can be imposed in the way the relocation
semi-elasticity already is, and the third needs cantonal base-migration data. Task 1 waits for
the ATLAS component table and Task 4 for the municipal dataset; both protocols are written.

## Version 6.3 addendum: the frictions, and a margin that disappears

### Task 3, delivered to the extent it can be priced

Appendix M prices the base as the state would find it. Two frictions, both declared.

The structural one: private capital gains on movable assets are untaxed, a company can retain
profit inside a holding structure instead of distributing it, and part of the base is foreign,
so a residence-based levy reaches a share of the measured base at any rate. That share is set
at 0.15 for the levy and 0.20 for the wealth tax, with ranges of 0.10 to 0.25 and 0.10 to 0.30.
The behavioural one: the elasticity of taxable income for capital, 0.35 with a range of 0.20 to
0.50, which adds the avoidance triangle to the paper's own excess burden.

Four results, and the last one matters most.

The excess burdens roughly triple, and the ranking survives. The levy's marginal excess burden
rises from 0.19 to 0.66 per cent and the wealth tax's from 0.04 to 0.14; both stay an order of
magnitude below the consumption and labour instruments. Table 2's ordering is intact and its
levels are not.

The wealth tax is not admissible on the priced base. It needs 0.575 per cent against a ceiling
of 0.5, and the band over the declared parameters runs from 0.51 to 0.66, so the conclusion
does not rest on the point value. That is the second independent reason for it, after the
pillar exemption of Appendix L.

The levy survives with a thin margin. It needs 2.59 per cent against 3, which is 86 per cent of
the ceiling, with a band of 2.44 to 2.96. The 2.18 per cent of Table 1 is the top of a band
rather than a point, because it is a statement about a base that is fully reachable.

And the restrictive combination of Corollary 1 empties. Its maximum admissible yield falls from
CHF 7.93 bn to 6.75 against a requirement of 7.0, so the 13 per cent margin the paper reports
becomes a 4 per cent shortfall; the generous ceilings of A8 still clear the requirement by a
factor of 2.7. Section 6.2 now says that the existence result is conditional on the base as
well as on the ceilings.

The relocation channel is not priced here: it needs the cantonal base-migration data, and it
remains the band of Table 2. What is priced is the part that can be declared, and the direction
of the error is stated.

### Delta table, updated

| Item | v1 (November 2026) | v2 | Where |
|---|---|---|---|
| Fiscal baseline | BSV August 2025: −4.2 bn in 2035, fund 60 / 33 per cent | BSV July 2026: −4.9 bn, 51 / 23 per cent; measured, not adopted | Appendix J |
| Intertemporal gap G0 | 551 bn | 566 bn if the baseline is switched | Appendix J |
| Required permanent revenue | 7.0 bn | 7.3 bn if switched | Appendix J |
| Within-cohort layer | five quintiles, multiplier 1.33 | thirty cells, 1,000 draws, family differential 1.28 [1.12, 1.46] | Section 5.10, Appendix H |
| Legal position | three paragraphs, a score | eight-section doctrinal memorandum | Appendix G |
| Wage shifting of the levy | a limitation, sign stated wrong | Corollary 5, turning point at 0.6 | Section 6.8, Appendix I |
| Automation scenario | two scenarios | break-even at a labour share of 0.447 | Section 5.6 |
| Hybrid packages | excluded by construction | sixteen-cell grid, excess burden up fifty-four times | Section 5.11, Appendix K |
| Pillar 2 / 3a | one stock of saving | split; the exemption consumes the wealth tax's headroom and reverses the ranking | Appendix L |
| Tax frictions | relocation band only | structural unreachability and elasticity; the levy at 86 per cent of its ceiling, the wealth tax beyond it, the restrictive margin gone | Appendix M, Tables 21 and 22 |
| Municipal vote model | three national observations | unchanged; estimator and protocol specified | change log 6.1 |

### Where the paper stands

Nine of the twelve rows are delivered, two are measured rather than adopted, and one is a
protocol. The constructive result of the paper has moved: in v1 the admissible set was
non-empty with a 13 per cent margin under the restrictive combination, and in v2 that margin is
gone once the base is priced. The normative message is unaffected and is in fact sharper: the
non-burdening constraint costs more than the frictionless arithmetic suggested, and the paper
now reports the price with the base that produces it.

Remaining: Task 1 waits for the ATLAS component table, Task 4 for the municipal dataset, and
the relocation channel of Task 3 for the cantonal base-migration data. All three protocols are
written.

## Version 6.4 addendum: the municipal estimator, built and checked on synthetic data

### Task 4, to the limit of the data

Appendix N carries the estimator the municipal counts would need. A binomial logit of the yes
share on the predicted own cost, an urbanity class, a language-region dummy and log population,
with a canton fixed effect, estimated by maximum likelihood with the number of valid votes as
the binomial count. The popular majority is the vote-weighted mean of the fitted probabilities
and the cantonal majority is the count of cantons whose own mean exceeds one half, so the two
majorities come out of one set of coefficients, which the three-point model cannot deliver at
all.

The estimator is run on a synthetic panel of 2,100 municipalities generated from a documented
process, and it recovers the parameters it put in: the own-cost slope at −0.859 against a true
−0.900, the urban dummy at 0.419 against 0.420, the language dummy at −0.246 against −0.220,
and both nuisance parameters within 0.002. Table 24 reports it and says in the note that
nothing in it is an estimate of Swiss voting behaviour. The check exists because an estimator
that cannot recover a known parameter cannot be trusted on real data, and because a replication
package should not carry a file that has never been run.

What it would add: the urban-rural gradient identified instead of imposed, and the cantonal
majority computed rather than asserted. What it would not: the transfer from the voted
instrument to a capital levy, which remains the extrapolation Appendix F reports one level up.
The data are published as per-municipality pages, not as a dataset, and the schema in Table 23
is what the file would have to contain.

### Delta table, updated

| Item | v1 (November 2026) | v2 | Where |
|---|---|---|---|
| Fiscal baseline | BSV August 2025: −4.2 bn in 2035, fund 60 / 33 per cent | BSV July 2026: −4.9 bn, 51 / 23 per cent; measured, not adopted | Appendix J |
| Intertemporal gap G0 | 551 bn | 566 bn if the baseline is switched | Appendix J |
| Required permanent revenue | 7.0 bn | 7.3 bn if switched | Appendix J |
| Within-cohort layer | five quintiles, multiplier 1.33 | thirty cells, 1,000 draws, family differential 1.28 [1.12, 1.46] | Section 5.10, Appendix H |
| Legal position | three paragraphs, a score | eight-section doctrinal memorandum | Appendix G |
| Wage shifting of the levy | a limitation, sign stated wrong | Corollary 5, turning point at 0.6 | Section 6.8, Appendix I |
| Automation scenario | two scenarios | break-even at a labour share of 0.447 | Section 5.6 |
| Hybrid packages | excluded by construction | sixteen-cell grid, excess burden up fifty-four times | Section 5.11, Appendix K |
| Pillar 2 / 3a | one stock of saving | split; the exemption consumes the wealth tax's headroom and reverses the ranking | Appendix L |
| Tax frictions | relocation band only | the levy at 86 per cent of its ceiling, the wealth tax beyond it, the restrictive margin gone | Appendix M |
| Municipal vote model | three national observations | estimator built and validated on a synthetic panel, schema and protocol specified, no results | Appendix N |

Ten of eleven rows are delivered or measured. What is left is the sector-differentiated
automation of Task 5, which is the last item that does not wait for data.

## Version 6.5 addendum: the sector composition, and the levy on the split base

### Task 5, completed: the automation channel by sector

Appendix O splits Swiss employment into six sectors and asks what the composition does to the
automation channel. The aggregate displacement is normalised to the paper's 0.25 share of the
wage bill, so the wage-sum path and every fiscal result are unchanged and the comparison is like
for like; the sectoral shares and the two sectoral parameters are declared, with bands.

Three results. The composition is **more complementary than the single parameter assumes**: an
employment-weighted complementarity share of 0.30 against the paper's declared 0.20, with the
routine share at 0.40 against 0.25 before normalisation. The **dividend is at the top of the
band**: CHF 0.41 bn in 2035 on the sector composition against the paper's central 0.29, and a
full propagation over the sectoral uncertainty would widen the band to 0.48. The paper keeps
0.29 and 0.15 to 0.43, because the sector shares are themselves declared, and says in the
appendix why multiplying two declared parameters does not produce an estimate.

And the **incidence is the opposite of the usual story**: retail, hospitality and transport lose
8.4 per cent of their wage bill, manufacturing 7.0, finance 5.6, business services 4.9, the
public sector 3.5 and pharma 2.8. The sectors the debate calls the winners of automation carry
the smallest losses, and the sectors with the least political voice carry the largest.

### The capital levy on the split base, closed

Section 6.2's re-run was the open end of Task 2. Table 20 now prices both residence-based
instruments on the total and the exempt base. The levy's required rate rises by a factor of
1.37, the working household's burden rises by 10 to 26 per cent, the retired's falls by 15 to
20, and the ranking that puts the retired at the top on the total base puts them at the bottom
on the exempt one, for both instruments.

### Delta table

| Item | v1 (November 2026) | v2 | Where |
|---|---|---|---|
| Fiscal baseline | BSV August 2025: −4.2 bn in 2035, fund 60 / 33 per cent | BSV July 2026: −4.9 bn, 51 / 23 per cent; measured, not adopted | Appendix J |
| Intertemporal gap G0 | 551 bn | 566 bn if the baseline is switched | Appendix J |
| Required permanent revenue | 7.0 bn | 7.3 bn if switched | Appendix J |
| Within-cohort layer | five quintiles, multiplier 1.33 | thirty cells, 1,000 draws, family differential 1.28 [1.12, 1.46] | Section 5.10, Appendix H |
| Legal position | three paragraphs, a score | eight-section doctrinal memorandum | Appendix G |
| Wage shifting of the levy | a limitation, sign stated wrong | Corollary 5, turning point at 0.6 | Section 6.8, Appendix I |
| Automation scenario | two scenarios, one complementarity share | break-even at a labour share of 0.447, and six sectors with a composition band | Sections 5.6, Appendix O |
| Hybrid packages | excluded by construction | sixteen-cell grid, excess burden up fifty-four times | Section 5.11, Appendix K |
| Pillar 2 / 3a | one stock of saving | split, both instruments priced on the exempt base, ranking reversed | Appendix L |
| Tax frictions | relocation band only | levy at 86 per cent of its ceiling, wealth tax beyond it, restrictive margin gone | Appendix M |
| Municipal vote model | three national observations | estimator built and validated on a synthetic panel, schema specified | Appendix N |

Eleven of eleven rows are delivered or measured. The one item the objective asks for that is not
done is the baseline switch itself, which is deferred in Appendix J with the reason, the
reconstruction it would need and the acceptance test it has to pass. Two further items are
protocols by necessity: the municipal dataset and the cantonal base-migration data.

### What a final round would do

Either implement the switch on the reconstructed expenditure path, re-run the model and rewrite
the fifty-odd numbers that depend on the baseline, accepting that the reconstruction attributes
the whole revision to expenditure because the ATLAS component table is not in the package; or
keep the documented delta. The first is a mechanical pass with a real risk of leaving the paper
internally inconsistent if it is not carried through every table and figure, and the second is
what the paper's own standard of one labelled baseline implies.

## Version 6.6 addendum: the baseline switch, re-solved, and a delta that shrinks

The switch is done as a re-solve, not as a recalibration of the published tables. Appendix J now
reports what happens when the July 2026 revision is applied to the expenditure path and the whole
model is re-run, and the answer is smaller than the present-value calculation the appendix
carried before.

The mechanism: the expenditure path is shifted by d/(1-g), with d the revision in the net result
and g = 0.295 the share of expenditure that returns as revenue, so that the model reproduces the
published change; the wage path is held, so the household block does not move.

| Object | August 2025 | July 2026, re-solved | Change |
|---|---|---|---|
| G0, frozen contribution rate | 550.8 bn | 557.5 bn | +6.7 bn, +1.2 per cent |
| Fund exhausted | 2039 | 2037 | two years earlier |
| Balancing rate in 2035 | 9.41 per cent | 9.54 per cent | +0.13 points |
| Required permanent revenue | 7.0 bn | 7.08 bn | +1.1 per cent |
| Capital levy rate | 2.18 per cent | 2.21 per cent | +1.4 per cent |
| Market instrument scale | 1.69 | 1.71 | +1.2 per cent |
| Constructive margin | 13 per cent | about 12 | −1 point |

The earlier +14.5 bn and +0.29 bn were wrong, and the reason is worth recording. That
calculation discounted the revised net result over 2026 to 2040 and then capitalised the last
five years of it, which pushes the revision into the infinite future. The model's terminal
perpetuity is the mean of the last six years of its own projection, which lie beyond 2040 and
are not revised. The model's number is the one the paper reports.

The smaller delta also settles the question the last round left open. A revision that moves G0
by 1.2 per cent and the required revenue by 1.1 per cent is smaller than the discount-rate band
of Appendix E, which moves G0 by hundreds of billions, and smaller than the uncertainty of the
automation scenario, which moves the requirement by a factor of three. Re-deriving every table
for a change of that size would replace a documented lag with a documented risk of
inconsistency. The paper keeps its baseline, publishes the re-solved number, and says why.

Section 5.1 carries the pointer with the corrected figures, and the acceptance test in the
appendix is now the re-solve itself.

### Delta table, final

| Item | v1 (November 2026) | v2 | Where |
|---|---|---|---|
| Fiscal baseline | BSV August 2025: G0 550.8 bn, fund out 2039, 9.41 per cent in 2035 | July 2026 re-solved: 557.5 bn, 2037, 9.54 per cent; measured, not adopted | Appendix J |
| Required permanent revenue | 7.0 bn | 7.08 bn on the newer baseline | Appendix J |
| Within-cohort layer | five quintiles, multiplier 1.33 | thirty cells, 1,000 draws, family differential 1.28 [1.12, 1.46] | Section 5.10, Appendix H |
| Legal position | three paragraphs, a score | eight-section doctrinal memorandum | Appendix G |
| Wage shifting of the levy | a limitation, sign stated wrong | Corollary 5, turning point at 0.6 | Section 6.8, Appendix I |
| Automation scenario | two scenarios, one complementarity share | break-even at a labour share of 0.447, six sectors with a composition band | Section 5.6, Appendix O |
| Hybrid packages | excluded by construction | sixteen-cell grid, excess burden up fifty-four times | Section 5.11, Appendix K |
| Pillar 2 / 3a | one stock of saving | split, both instruments priced on the exempt base, ranking reversed | Appendix L |
| Tax frictions | relocation band only | levy at 86 per cent of its ceiling, wealth tax beyond it, restrictive margin gone | Appendix M |
| Municipal vote model | three national observations | estimator built and validated, schema and protocol specified | Appendix N |

All five tasks of the brief are addressed. Four are delivered as results, one — the baseline —
as a re-solve that measures the revision and a decision not to adopt it, with the reason in the
appendix. The two items that remain protocols are protocols because the data are not published
in a form the package can ingest: the municipal counts and the cantonal base-migration data.

## Scope note, moved out of the paper

The following paragraph was Section 12 of the paper and is now here, because a change
log is not a section of a scientific argument.

This paper states the non-burdening constraint on household outcomes rather than on the
instrument set, prices it, assembles it with the sustainability and electoral
constraints into the trilemma of Proposition 5, and reports that the constructive result
does not survive the endogenisation of the political ceilings. It then prices a third
automation channel, the AI dividend, which is positive and worth a thirtieth of the gap.
The workstreams that remain open, with the reason each is open and the direction in
which closing it would move the results, are in the register above. The three that
matter for the conclusions are the microsimulation of household types, the task-content
calibration behind the AI dividend, and the legal opinion that would settle Article 86.
The first would sharpen the incidence result, the second would replace three declared
parameters with three estimates, and the third would determine whether the mineral oil
bridge exists at all.

---

## Version 6.7 addendum: review corrections B1–B8

The review of 2 December 2026 raised eight findings. None changed a model parameter, an
estimate or a financing number; B2, B3, B5 and B6 changed a *reported* number, and the rest
are wording, counting or scope. This addendum records each one with the check that verifies it.

| # | Finding | What changed | Where | Verified by |
|---|---|---|---|---|
| B1 | The mineral oil reallocation was called "necessary" in the abstract and the README while §5.3 says "not necessary" | Abstract and README now say "convenient but not necessary"; §5.2's heading and §5.3's sentence carry the same wording | `paper/ahv13_paper.md` abstract and §5.2–§5.3; `README.md` "What it finds" | `grep -n "necessary"` shows no contradiction; §5.3 states why the summary says convenient |
| B2 | Three page counts: 22 (README header), 67 (README layout), 48 (RESPONSE 5.3) | All three now say 69, the count the build prints | `README.md` lines 10 and 38; `RESPONSE.md` §5.3 | `code/build_paper.py` prints 69 pages; `grep -n "pages"` returns 69 only |
| B3 | Three figure counts: 3 (README), 14 (RESPONSE 5.1/5.3), 15 (RESPONSE 6.1) | The paper embeds 16 figures (`fig1`–`fig16` in `figures/`); README and RESPONSE now say 16, and the README distinguishes the three it shows from the sixteen in the paper | `README.md` layout block; `RESPONSE.md` §5.3 | `ls figures/` lists fig1–fig16; the paper has 16 `![` references |
| B4 | The README's MEB values mix columns of Table 2 (best, base, best) | A footnote states the column each value comes from and that §5.4 repeats the comparison at the required wedge and the true base, with the same ranking | `README.md`, under the results table | Footnote present; §5.4 carries the three-rankings sentence |
| B5 | §5.2 quoted a "requirement" of CHF 8.0–8.6 bn against a Table 1 range of 6.95–8.82 | §5.2 now quotes the CHF 7.9–8.8 bn range and cites Table 1 | `paper/ahv13_paper.md` §5.2 | Range matches the mixes that include the reallocation; §3.5.1 uses the same range |
| B6 | §3.5.1 said the decomposition "matches R* = 8.0" while lying outside 8.0 | §3.5.1 now says the decomposition sits just above R* ≈ 7.0 bn (2025-equivalent, CHF 8.0 bn in 2035 prices); the two units are named explicitly so that the 8.1–8.6 bn sum is not read as a contradiction of the 7.0 bn requirement | `paper/ahv13_paper.md` §3.5.1 | The two numbers are in different units: 8.1–8.6 bn is in 2035 prices, 7.0 bn is the 2025-equivalent requirement; §3.5.1 states both. The table reference is Table 1 |
| B7 | The paper uses "we" throughout although it has one author | A note under the author line states that the academic plural is used and the paper has a single author | `paper/ahv13_paper.md`, title block | Note visible in the PDF; the choice is recorded here |
| B8 | §1.1 repeated "The responsible minister" as the subject of two consecutive sentences | The second sentence now reads "In the same statement the situation was described as serious…" | `paper/ahv13_paper.md` §1.1 | No consecutive sentences share a subject in §1.1 |

**What is linguistic and what is numeric.** B1, B4, B7 and B8 are linguistic: no number moved.
B2, B3, B5 and B6 are numeric in the sense that a *quoted* number changed, but every one of
them was corrected to the value the model or the build already produced; no estimate, parameter
or financing result was recomputed.

## Version 6.8 addendum: residual corrections C2, C4, C5, D1–D3

The review of 2 December 2026 left six findings. Three were real and are fixed; **two were
already satisfied in the file the review names, and one proposed a cause that is false.** Both
kinds are recorded, because a correction log that silently drops the findings it disagrees with is
worth less than no log. No model parameter, econometric specification or financing number was
changed.

| # | Finding | What changed | Where | Verified by |
|---|---|---|---|---|
| D1 | RESPONSE 6.7 described §3.5.1 as putting the 8.1–8.6 bn sum on both sides of R* = 8.0, which it does not | The B6 row now says the decomposition sits *just above* R* ≈ 7.0 bn (2025-equivalent, CHF 8.0 bn in 2035 prices), and states that the two units are what prevent the 8.1–8.6 bn sum from reading as a contradiction | `RESPONSE.md` §6.7, row B6 — two cells | a grep for the removed verb (the one meaning "to enclose on both sides") returns **no hits**; the corrected row is quoted below |
| D3 | The verification note claimed `grep -n "pages"` returns 68 | Now says 69, the count the build prints | `RESPONSE.md` §6.7, row B2, last cell | the earlier page count now returns no match and the corrected one returns exactly one; `build_paper.py` prints `69 pages`; the PDF contains 69 `/Type /Page` objects |
| C5 | No blank line before §5.11 | **Already present.** The file has one, and a scan finds **zero** headings anywhere in the paper not preceded by a blank line | `paper/ahv13_paper.md:998` (heading at 999) | `grep -B1 "^### 5.11"` shows the blank line. The generator now enforces it: `check_heading_spacing()` in `code/build_paper.py` aborts the build, proved by deleting the blank line (exit 1) and restoring it (exit 0) |
| C2/D2 | The note to Table 3 explained the calibration but not why M2 and M8 raise different revenue at equal incidence | The note now carries a second paragraph with the actual mechanism; see below, the proposed explanation was **inverted** | `paper/ahv13_paper.md` §5.5, note to Table 3 | The two bases are read off the model: wealth tax CHF 1,747 bn at 0.449 % against capital levy CHF 227 bn at 2.561 %, both −0.954 % EV, revenues 7.85 and 5.82 bn |
| C4 | Figures were said to run out of order, with Figure 15 in §5.11 | **Already in order.** The references appear 1,2,…,16 with no violation; Figure 15 is in Appendix K at line 2661, after Figures 7–11 in §6.5–§7.4 | `paper/ahv13_paper.md` | All 16 referenced figures enumerated in file order. `check_figure_order()` in `code/build_paper.py` now aborts on any out-of-order reference, proved by swapping 10 and 11 (exit 1) |
| AP6 | Headline numbers could not be reconciled against `out/tables.json` | `code/check_consistency.py` extended with the three claims the review named and the checker lacked: the narrower 7.9–8.8 bn range, and the two R\* units | `code/check_consistency.py` | **35 of 35 claims ok.** Table below |

### The proposed cause for Table 3 was backwards

The brief for C2/D2 proposed explaining the revenue gap by "the capital levy's base is larger than
the wealth tax's". It is not. Read off the model's own revenue function
(`code/model.py:334–338`):

| Mix | Instrument | Effective rate | Implied base | Revenue 2025 | EV |
|---|---|---:|---:|---:|---:|
| M2 | wealth tax on the 26 % of wealth above CHF 5 m | 0.449 % | **CHF 1,747 bn** | 7.85 bn | −0.9541 % |
| M8 | capital levy on household capital income | 2.561 % | **CHF 227 bn** | 5.82 bn | −0.9547 % |

The wealth tax reaches a base **7.7 times larger**, so it raises *more* revenue at a *lower* rate
while delivering the same percentage burden. Written the other way round the note would have
asserted a falsehood: the mix with the larger base would have been described as the one with the
smaller. The note now states the correct direction and the arithmetic that produces it.

### AP6: the headline numbers against `out/tables.json`

| Number | Paper location | `tables.json` | Status |
|---|---|---|---|
| 8.2 / 9.4 / 10.9 % | §5.1, README | 8.228 / 9.408 / 10.878 | ok |
| 551 bn | §5.1, README | 550.82 | ok |
| 2039 | §5.1, README | 2039 | ok |
| 7–9 bn (2035 requirement) | §6.2, README | [6.950, 8.824] | ok |
| **7.9–8.8 bn** (2035, mixes with reallocation) | §3.5.1, §5.2 | [7.875, 8.824] | ok — *newly checked* |
| 2.5–3.0 bn (no automation) | §5.2, README | [2.520, 3.016] | ok |
| 2.0 bn, 2 %/yr, 23–26 % | §5.2, README | 2.034 bn, 2 %, [23.05, 25.83] | ok |
| MEB 0.15 / 0.04 / 0.56 / 10 / 6.7 / 16 | §5.3, README | 0.153 / 0.041 / 0.556 / 10 / 6.667 / 16.36 | ok |
| MEB at required wedge, true base | §5.4 | 0.167 / 0.056 / 1.045 / 0.021 / 0.043 / 1.045 | ok |
| 0.5–1.5 % of lifetime resources | §5.6, README | [0.611, 1.499] | ok |
| **R\* 7.0 bn (2025-equivalent)** | §3.5.1 | 6.825 | ok — *newly checked* |
| **R\* 8.0 bn (2035 prices)** | §3.5.1 | 7.989 | ok — *newly checked* |

Nothing in the table is marked "not checked". The three newly checked rows are the ones the
review named as unverifiable; they are now part of the build, so a future edit that reintroduces
the unit confusion fails the build rather than a review.

### What each finding was

- **Documentation:** D1, D3. Wording and a digit.
- **Explanation:** C2/D2. The note was incomplete and the supplied reason was inverted; the model
  was not at fault.
- **Craft:** C5. Already satisfied in the source; the substantive change is that the build now
  refuses to let it regress.
- **Verification:** C4 and AP6. Neither number changed. What changed is that the ordering and the
  headline set are now checked by the build rather than asserted in prose, which is why C4 joins
  C5 as "already correct, now enforced".

### Build state

`code/build_paper.py` exits 0, prints `69 pages`, and runs the consistency check to 35/35 before
writing the PDF. Two structural checks were added and both were proved to fire by deliberately
breaking the paper and restoring it:

| Check | Function | Negative test |
|---|---|---|
| A heading must follow a blank line | `check_heading_spacing()` | blank line deleted → exit 1, restored → exit 0 |
| Figure numbers must run 1…n in file order | `check_figure_order()` | figures 10 and 11 swapped → exit 1, restored → exit 0 |
