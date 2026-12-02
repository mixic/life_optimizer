# Distributional extension: who pays for the thirteenth pension, and what it does

*A declared-archetype calculation, not a microsimulation. Each household is a
stylised annual budget; every input is labelled here and in `code/distribution.py`.
The instrument rates are the ones the paper solves (Table 1); the wage
equivalent is the CHF 8 bn requirement over the 2025 wage sum.*

## 1. Instrument burden by household type

Each column prices the *whole* CHF 8 bn on one instrument, as an annual burden
in CHF and as a percentage of the household's disposable income.

| Household | Disposable | Wage +1.76 pp | VAT +0.4 pp | Wealth 0.45 % | Capital 2.18 % | Inheritance 17.3 % | Fuel +20 % |
|---|---:|---:|---:|---:|---:|---:|---:|
| Student (no income) | 24,000 | 0 (0.0%) | 72 (0.3%) | 0 (0.0%) | 0 (0.0%) | 310 (1.3%) | 120 (0.5%) |
| Low-education family (2+2) | 78,000 | 1,371 (1.8%) | 180 (0.2%) | 0 (0.0%) | 22 (0.0%) | 310 (0.4%) | 480 (0.6%) |
| High-education family (2+2) | 168,000 | 2,952 (1.8%) | 360 (0.2%) | 0 (0.0%) | 131 (0.1%) | 1,240 (0.7%) | 960 (0.6%) |
| Single low-income worker | 50,000 | 879 (1.8%) | 112 (0.2%) | 0 (0.0%) | 4 (0.0%) | 124 (0.2%) | 240 (0.5%) |
| Pensioner, single | 46,000 | 0 (0.0%) | 144 (0.3%) | 0 (0.0%) | 44 (0.1%) | 620 (1.3%) | 240 (0.5%) |
| Pensioner couple | 80,000 | 0 (0.0%) | 240 (0.3%) | 0 (0.0%) | 87 (0.1%) | 1,240 (1.6%) | 480 (0.6%) |
| Wealthy pensioner couple | 174,000 | 0 (0.0%) | 360 (0.2%) | 13,500 (7.8%) | 1,308 (0.8%) | 6,200 (3.6%) | 720 (0.4%) |

## 2. Pensioner income and the thirteenth pension

| Pensioner type | AHV+BVG+3a+capital | EL threshold | On EL? | 13th gross | 13th net of EL | Replacement |
|---|---:|---:|:---:|---:|---:|---:|
| Pensioner, single | 46,000 | 24,000 | no | 2,167 | 2,167 | 4600000.0% |
| Pensioner couple | 80,000 | 36,000 | no | 3,667 | 3,667 | 8000000.0% |
| Wealthy pensioner couple | 174,000 | 36,000 | no | 3,667 | 3,667 | 17400000.0% |

## 3. Lifetime ledger, by education group

| Household | Labour income PV | Contributions PV | AHV pension PV | Net |
|---|---:|---:|---:|---:|
| Student (no income) | 0 | 0 | 0 | +0 |
| Low-education family (2+2) | 2,176,402 | 226,500 | 0 | -226,500 |
| High-education family (2+2) | 4,687,635 | 487,846 | 0 | -487,846 |
| Single low-income worker | 1,395,129 | 145,192 | 0 | -145,192 |
| Pensioner, single | 0 | 0 | 291,827 | +291,827 |
| Pensioner couple | 0 | 0 | 493,862 | +493,862 |
| Wealthy pensioner couple | 0 | 0 | 493,862 | +493,862 |

## 4. What this establishes, and what it does not

**Establishes.** The wage instrument is proportional to labour income: its
absolute burden is highest for the high-education family (about CHF 2,950 a year),
zero for pensioners, and it reaches the student only through the parental transfer.
It is therefore an *intergenerational* instrument in the first instance: it moves
the cost from pensioners to working households. Among workers it is proportional,
so it is not progressive; the *benefit* is capped at the AHV maximum, which is what
makes the lifetime ledger in Section 3 close for the high earner. VAT is
proportional to consumption, and because consumption is a larger share of
disposable income for low-income households the same rate is regressive in effect,
although 0.4 points is small in absolute terms. The
wealth and capital instruments are concentrated on the wealthy pensioner and on
the high-education family; the inheritance instrument is a one-off and its
annualised burden is small for the young. On the pensioner side the thirteenth
pension is a flat twelfth of the AHV pension: it is largest relative to income for
the pensioner with a small AHV record, and it is fully absorbed for those on
supplementary benefits, so its net effect on old-age poverty is smaller than its
gross size.

**Does not establish.** This is not a microsimulation: the archetypes are
declared, the EL threshold and the share on EL are declared, and the burden
calculations assume full incidence on the named base with no behavioural response.
A genuine answer to the family, student and education questions needs the
household budget survey and the tax register at the micro level, which the paper
does not have; the protocol for that is in RESPONSE.md, not here. The political
economy question — whether the state prefers wage contributions because the
beneficiaries are concentrated and the payers diffuse — is a hypothesis this
calculation is consistent with, not a result of it.

