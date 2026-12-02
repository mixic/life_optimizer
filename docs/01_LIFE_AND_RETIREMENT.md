# 01 — Life, Work, and Retirement

The personal track. What a life is for, why the work that pays for it is organised the way it is, and what it actually costs to fund the years after it.

---

## How to read this track

This track starts from the question the rest of the repository exists to answer: given
the life a person wants, what does it cost, and what is the least they can work to fund it?
The answer is not a number. It is a chain of five arguments, and the chapters are ordered as
the chain runs.

**Chapters 1 and 2 are the frame.** Chapter 1 asks when a worker actually performs well and
whether the answer is what an employer has an incentive to want; chapter 2 asks whether the
things a person buys are optional at all, once fashion, forced obsolescence and the datacenter
behind the screen are in the picture. Both conclude that the household is not a free chooser:
the pressure is structural, and the fourth class that mediates it is defined once in
[`FOUNDATIONS.md`](FOUNDATIONS.md) §2.2.

**Chapter 3 is the instrument shelf.** Innovative methods in finance are priced here, with the
same discipline as everything else in the repository: a method that cannot be distinguished
from a story about a method is labelled as one.

**Chapters 4 and 5 are the measured core.** Chapter 4 is the regime-switching and stress-test
model behind the pension projection; chapter 5 is the early-retirement optimisation itself,
including the statutory parameters and the withdrawal linear program. These are the two
chapters whose numbers are reproduced by `cargo test` and by the commands they name, and they
carry the repository's provenance discipline in its most developed form.

Read 1 and 2 for the argument, 4 and 5 for the numbers, and 3 when a financial product needs
to be priced rather than believed.

**Chapters in this track:**

1. [Happiness, fear, and the work-life question](#chapter-1-happiness-fear-and-the-work-life-question) — from `documents/HAPPINESS_OR_FEAR_WORK_LIFE.md`
2. [Fashion, forced obsolescence, and the datacenter](#chapter-2-fashion-forced-obsolescence-and-the-datacenter) — from `documents/FASHION_FORCED_OBSOLENCE_AND_TECHNO_FEUDALISM.md`
3. [Innovative methods in finance mathematics](#chapter-3-innovative-methods-in-finance-mathematics) — from `documents/INNOVATIVE_METHODS_FINANCE.md`
4. [Economic regimes and stress testing](#chapter-4-economic-regimes-and-stress-testing) — from `documents/ECONOMIC_SCENARIOS.md`
5. [Early retirement as an optimisation problem](#chapter-5-early-retirement-as-an-optimisation-problem) — from `documents/EARLY_RETIREMENT.md`

---

## Chapter 1: Happiness, fear, and the work-life question

> Canonical text, moved here from `documents/HAPPINESS_OR_FEAR_WORK_LIFE.md`. Every table, proof and caveat is retained.
> Section numbers restart at 1 inside the chapter, so "§2" means this chapter's §2.

*An extension of [`PHILOSOPHICAL_SOCIOLOGICAL_ASPECTS.MD`](../documents/PHILOSOPHICAL_SOCIOLOGICAL_ASPECTS.MD)
and [`CRITICS_CURRENT_WORK.md`](../CRITICS_CURRENT_WORK.md), asking a narrower and
more uncomfortable question: when does a worker actually perform best — and is
the answer the same thing an employer, or an economic system, has an incentive
to want?*

---

### 1. Three different engines for "giving your best"

Section 3c of the philosophical document already distinguished happiness rooted
in mastery and contribution from happiness rooted in leisure and family time.
This article asks a related but distinct question: **what psychological state
actually produces peak performance, and is it the state that feels good to be
in?**

It is useful to separate three distinct modes under which people report working
at, or near, their limit:

1. **Fear** — performing to avoid a negative outcome: losing the job, missing a
   target, being publicly humiliated in a review, falling behind colleagues.
2. **Urgency / "war mode"** — performing because the situation itself is
   framed as existential: a deadline that cannot move, a crisis, a market
   collapse, a genuine emergency. The threat is real and external, not
   manufactured, and it usually has a defined end.
3. **Happiness / intrinsic engagement** — performing because the work itself is
   experienced as meaningful, autonomous, and matched to one's skill — the
   *flow* and *self-determination* states already discussed in
   `PHILOSOPHICAL_SOCIOLOGICAL_ASPECTS.MD`, Section 3c.

These three are often treated interchangeably in management language — "the
team really stepped up under pressure" — but they are physiologically and
organizationally very different, and they have very different expiry dates.

---

### 2. What the evidence says about each mode

#### 2a. Fear and urgency: real, but time-limited fuel

The **Yerkes–Dodson law** (1908), one of the oldest findings in experimental
psychology, describes an inverted-U relationship between arousal (which
includes fear and stress) and performance: a moderate amount of pressure
improves focus and output, but beyond a certain point performance collapses.
Crucially, the peak of that curve sits at a *lower* arousal level for complex,
cognitively demanding tasks than for simple, repetitive ones — which matters
directly for knowledge work, the kind of work this project's own tax and
pension models assume as the default income source.

Robert Sapolsky's *Why Zebras Don't Get Ulcers* (1994) makes the physiological
mechanism explicit: the stress response (cortisol, adrenaline) evolved to
handle short, acute physical threats — the zebra outrunning the lion — not
prolonged psychological ones. Chronically elevated cortisol from an unresolved,
ongoing threat (a precarious job, an unrelenting KPI cycle) degrades memory,
immune function, and exactly the kind of flexible, creative cognition that
demanding project work requires. In other words: **fear can sharpen a sprint,
but it poisons a marathon.**

"War mode" performance is well documented in real emergencies — hospital
crisis wards, disaster response, wartime production. Historians of the WWII
homefront economy have long noted extraordinary short-term output gains under
existential mobilization. But every account of these episodes also describes
strict, if implicit, expectations of *eventual release* — the emergency ends,
rest resumes, normal life is expected to return. The mode is tolerable because
it is bounded. A permanent "war mode," sustained because a KPI cycle never
actually ends, has no such release valve.

#### 2b. Happiness and intrinsic motivation: the slower but durable engine

As already discussed in `PHILOSOPHICAL_SOCIOLOGICAL_ASPECTS.MD` §3c, Judge et
al.'s 2001 meta-analysis found a real, moderate, positive correlation between
job satisfaction and job performance, and Deci & Ryan's self-determination
theory identifies autonomy, competence, and relatedness — not fear — as the
drivers of sustained motivation. Fredrickson's **broaden-and-build theory**
(2001) adds a complementary mechanism: positive affective states widen
attention and behavioral repertoire, building durable psychological, social,
and cognitive resources over time, whereas fear narrows attention to threat
alone (useful for the zebra, less useful for solving an ambiguous engineering
problem).

The honest summary of the research: **fear and urgency can outperform
happiness in short, bounded bursts. Happiness outperforms fear over any
horizon long enough for the fear to become chronic** — and for most employment
relationships, "chronic" arrives faster than employers assume.

---

### 3. Why an employer might rationally choose fear anyway

If chronic fear degrades performance, why is it such a common management
default, especially in the neoliberal-era firm? Several structural reasons,
none of which require assuming malice:

- **Fear is cheap and fast to deploy.** Building genuine autonomy, mastery, and
  belonging (the SDT triad) takes sustained investment — in training,
  psychological safety, and management quality. A KPI attached to a
  performance-improvement-plan threat is nearly free to implement and produces
  a visible short-term output bump, which is exactly what the Yerkes–Dodson
  curve predicts.
- **Quarterly incentives reward the sprint, not the marathon.** A management
  team evaluated on this quarter's numbers has a rational incentive to extract
  the short-term arousal-driven performance gain, even while privately
  understanding that it will cost more later, if "later" belongs to someone
  else's tenure, budget cycle, or team.
- **Precarity as a management tool, not a side effect.** Sociologist Guy
  Standing's *The Precariat* (2011) argues that structural job insecurity — the
  explicit or implicit threat of replaceability referenced in
  `CRITICS_CURRENT_WORK.md` §1 — functions as a disciplining mechanism across
  entire labor markets, not just individual firms. David Harvey's *A Brief
  History of Neoliberalism* (2005) frames this as a deliberate rebalancing of
  power from labor to capital following the 1970s: weakened collective
  bargaining, more flexible (i.e., more easily terminated) employment, and the
  reframing of job security itself as economic rigidity to be eliminated.
- **Individual replaceability masks collective cost.** From any single
  manager's perspective, a burned-out worker can often be replaced from an
  ample labor pool. The cost of burnout is therefore *externalized* — paid by
  the worker's health, the next employer, the public health and social-security
  system — rather than fully borne by the firm that created the conditions. This
  is a textbook negative externality, structurally similar to environmental
  cost-shifting, and it is precisely why market incentives alone do not
  self-correct it.

None of this requires an employer to be cruel. It only requires an employer to
be responding rationally to short-term incentives while the *true* cost of the
strategy is deferred, diffused, and largely invisible on any single quarter's
balance sheet.

---

### 4. Is this strategy good in the long term? The evidence says no

The World Health Organization formally classified **burnout** as an
occupational phenomenon in the ICD-11 (2019), defined by three dimensions
originally identified in Christina Maslach's decades of research (the Maslach
Burnout Inventory, first published 1981): emotional exhaustion, depersonalization
/ cynicism toward the job, and a reduced sense of personal accomplishment.
Crucially, that third dimension — reduced accomplishment — means burnout is not
merely unpleasant for the worker; **it is a direct, measurable decline in the
very output the fear-based strategy was deployed to protect.**

Stevan Hobfoll's **Conservation of Resources (COR) theory** (1989) offers the
clearest mechanistic account of why fear-based extraction eventually fails on
its own terms: people invest and protect finite psychological resources (energy,
self-esteem, sense of control), and chronic resource loss without replenishment
produces a self-reinforcing "loss spiral" — each new demand is met with less
capacity than the last, precisely the opposite of what a KPI-driven manager
needs. Gallup's long-running global employee-engagement research has
repeatedly found that only a minority of employees worldwide report being
"engaged" at work, with disengagement correlating with higher turnover, lower
productivity, and higher reported stress — a pattern consistent with, if not
definitive proof of, the fear-strategy's long-run costs.

The "quiet quitting" phenomenon widely discussed since 2022 — workers doing
precisely the defined minimum and no more — is arguably the rational worker
response to a fear/urgency management regime once the worker recognizes that
extra discretionary effort is not reciprocated with security, and is simply
harvested as the new baseline expectation (echoing `CRITICS_CURRENT_WORK.md`
§1.2's point that AI-driven productivity gains risk raising the target `$G_t$`
rather than being shared as leisure). Once a workforce learns that giving 100%
extra effort only produces a 100%-extra-effort *baseline* for next quarter, the
rational response is to stop offering it — which is a second, structural way
the fear strategy undermines its own long-term output.

**Conclusion of this section:** the research converges on a clear answer. Fear
and urgency produce real but short-lived performance gains, followed by a
resource-depletion phase (burnout, disengagement, quiet quitting) that costs
more, in aggregate output, than the initial gain produced. A management
strategy built on sustained fear is not a sustainable strategy; it is a
short-term extraction against a long-term liability that the firm rarely
carries on its own books.


### 5. Technofeudalism: when the pressure becomes infrastructure

Section 3 raised the question of whether AI-driven productivity gains flow to
workers as leisure or are captured as a raised target. Economist and former
Greek finance minister Yanis Varoufakis's *Technofeudalism: What Killed
Capitalism* (2023) argues that this capture is no longer incidental — it has
become the structural logic of the economy itself, replacing capitalism's
traditional engine (profit from market competition) with something closer to
feudal **rent**.

#### 5a. The core argument, briefly

Varoufakis's central claim is that a small number of platform owners — Amazon,
Google, Meta, Apple, and their counterparts — have built what he calls **cloud
capital**: server farms, algorithms, and data infrastructure that, unlike
traditional factory capital, can reproduce and expand itself substantially
through *unpaid* user activity rather than only through waged labor. He
distinguishes:

- **Cloudalists** — the owners of cloud capital, functioning less like
  competing capitalists and more like feudal landlords collecting **cloud
  rent** for access to their platforms.
- **Cloud proles** — waged workers whose day-to-day tasks are directed by an
  algorithm rather than a human supervisor (the Uber driver, the warehouse
  picker guided by a handheld scanner, the delivery rider optimized by a
  dispatch model).
- **Cloud serfs** — everyone else, whose ordinary use of digital platforms
  generates data that trains and strengthens the platform's algorithms,
  functioning as a form of unpaid labor few of us experience as work at all.

The argument, in Varoufakis's own framing, is that markets and profit — the
"twin pillars" of capitalism — have been substantially displaced by platforms
and rent as the dominant mechanism of value capture. Critics such as Evgeny
Morozov and several academic reviewers have pushed back, arguing this is still
recognizably capitalism in a new guise rather than a genuinely post-capitalist
system — a live and unresolved debate that this article does not attempt to
settle, but that is worth knowing about before treating "technofeudalism" as an
uncontested description of the present.

#### 5b. AI-Leadership, Algorithmic Management and the Fear/Happiness Question

The mechanism described in Sections 2–4 above, precarity as discipline, output
measured and enforced from outside the worker's control, productivity gains
captured rather than shared — is not softened by algorithmic management. It is
industrialized by it. Where a human manager's use of fear as a management tool
is at least partially constrained by relationship, reputation, and inconsistent
enforcement, an algorithmic dispatch or performance-scoring system can apply
the same disciplining pressure continuously, precisely, and at a scale no
individual supervisor could sustain — what labor researchers studying gig-work
platforms have called **algorithmic management**: schedules, ratings, and
route assignments generated by opaque, constantly optimizing systems rather
than a negotiable human being.

This closes a loop that began in `CRITICS_CURRENT_WORK.md` §1: if AI raises
effective achievement capacity $A_t$, the platform, not the worker, decides
whether that surplus becomes rest or a higher $G_t$. Under a technofeudal
structure, the entity making that decision is increasingly not even a
traditional employer weighing quarterly incentives (Section 3), but a rent-
extracting platform whose entire business model depends on maximizing
throughput per cloud serf or cloud prole. The fear-based extraction strategy
described in Sections 2–4 does not disappear under technofeudalism — it becomes
harder to see, harder to negotiate with, and harder to resist, because there is
no manager to appeal to, only a scoring system to satisfy.

#### 5c. Is Technofeudalism, then, the endpoint of "not sustainable long-term"?

Varoufakis's own account suggests the strategy is not sustainable even on its
own terms, for reasons structurally similar to Section 4's argument about
burnout: he describes a **"shrinking of the global value base"** as surplus
concentrates in ever fewer hands while the broader population that once
consumed, invested, and generated demand is left with a shrinking share. If
chronic fear depletes an individual worker's psychological resources until
output declines (Hobfoll's COR theory), an economic system that concentrates
returns in a small rentier class while extracting attention and unpaid data
labor from everyone else may face an analogous macro-level depletion: a
narrowing base of demand, participation, and legitimacy that the system itself
depends on to keep expanding.

Whether that prediction is correct is a genuinely open empirical and political
question — this document takes no position on it — but it is the same shape of
argument made twice, at two different scales: **extraction strategies that look
efficient over one quarter, or one platform cycle, can be quietly liquidating
the very capacity — human or systemic — that future output depends on.**

---

### 6. What this means for a work-percentage optimizer

This article sits deliberately alongside a tool that computes an "optimal" work
percentage from salary, tax, and pension inputs. Two implications follow
directly from the argument above, and neither can be fixed by better
mathematics:

1. **The model implicitly assumes the fear/urgency channel is either absent or
   fully compensated for.** A worker choosing between 80% and 100% is assumed
   to be making a free allocation of hours against a stable, known, negotiable
   job. If the real situation is closer to Section 3's precarity-as-discipline
   or Section 5's algorithmic management, the "100%" option may not really be
   optional in the way the model's utility function treats it — a return to
   the employer-side framing already raised in
   `PHILOSOPHICAL_SOCIOLOGICAL_ASPECTS.MD` §3a and §3c.

2. **The pension and tax modeling in this project assumes formal, waged
   employment.** Cloud proles and cloud serfs, in Varoufakis's typology,
   frequently sit outside the AHV/BVG contribution structure this project
   models in detail — gig work, platform-mediated piece labor, and unpaid data
   labor do not cleanly map onto "work percentage of a full-time salary." A
   technofeudal labor market may need a materially different retirement-
   security model than the one built here, not just different tax brackets.

Neither of these is a flaw to patch with a new parameter. They are boundary
conditions on what "optimizing your work percentage" can even mean, and they
are exactly the kind of assumption this document series exists to surface
rather than hide.

---

### 7. Summary

- Fear and urgency produce real, but time-bounded, performance gains
  (Yerkes–Dodson); sustained beyond their natural limit, they degrade into
  burnout (Maslach, WHO ICD-11) and resource depletion (Hobfoll's COR theory).
- Happiness and intrinsic motivation (autonomy, competence, relatedness; flow)
  produce slower-building but more durable performance, and are systematically
  under-used by management strategies optimized for the current quarter rather
  than the worker's career.
- Neoliberal-era precarity (Standing, Harvey) functions as a deliberate
  discipline mechanism, not an accidental byproduct, and externalizes burnout's
  true cost onto the worker and the public system rather than the firm that
  produced it.
- Varoufakis's technofeudalism thesis describes a further intensification of
  this dynamic: algorithmic, rent-extracting platforms that can apply
  fear-adjacent disciplining pressure continuously and at scale, with
  productivity gains captured as platform rent rather than shared as worker
  leisure — a live and contested thesis, not a settled fact.
- Both the neoliberal-firm strategy and the technofeudal-platform strategy
  appear, on their own internal logic, to be extracting against a capacity
  (human or systemic) that is not infinitely renewable — which is the same
  argument made twice, at two different scales.
- A work-percentage optimizer built on stable wages, negotiable hours, and
  formal pension contributions is implicitly a capitalist-era tool. Its
  assumptions weaken, rather than merely need adjusting, the further a labor
  market moves toward precarity or technofeudal platform structures.

---

### Further reading

- Robert M. Yerkes & John D. Dodson, "The Relation of Strength of Stimulus to
  Rapidity of Habit-Formation" (1908) — the original arousal–performance curve
- Robert Sapolsky, *Why Zebras Don't Get Ulcers* (1994) — stress physiology and
  the mismatch between acute and chronic threat response
- Christina Maslach, the Maslach Burnout Inventory (1981) and subsequent work —
  exhaustion, cynicism, and reduced accomplishment as burnout's three dimensions
- World Health Organization, ICD-11 (2019) — formal classification of burnout
  as an occupational phenomenon
- Stevan E. Hobfoll, "Conservation of Resources: A New Attempt at Conceptualizing
  Stress" (*American Psychologist*, 1989)
- Barbara Fredrickson, "The Role of Positive Emotions in Positive Psychology:
  The Broaden-and-Build Theory" (2001)
- Guy Standing, *The Precariat: The New Dangerous Class* (2011)
- David Harvey, *A Brief History of Neoliberalism* (2005)
- Gallup, *State of the Global Workplace* (annual report series) — longitudinal
  employee engagement data
- Yanis Varoufakis, *Technofeudalism: What Killed Capitalism* (2023,
  [Melville House](https://www.amazon.de/Technofeudalism-Killed-Capitalism-Yanis-Varoufakis/dp/1847927270))
- Evgeny Morozov, "Critique of Techno-Feudal Reason" (*New Left Review*, 2022) —
  a critical counter-view worth reading alongside Varoufakis
- Cross-reference: [`PHILOSOPHICAL_SOCIOLOGICAL_ASPECTS.MD`](../documents/PHILOSOPHICAL_SOCIOLOGICAL_ASPECTS.MD)
  §3a–3c, and [`CRITICS_CURRENT_WORK.md`](../CRITICS_CURRENT_WORK.md) §1 and §5

---

## Chapter 2: Fashion, forced obsolescence, and the datacenter

> Canonical text, moved here from `documents/FASHION_FORCED_OBSOLENCE_AND_TECHNO_FEUDALISM.md`. Every table, proof and caveat is retained.
> Section numbers restart at 1 inside the chapter, so "§2" means this chapter's §2.

*A third companion to [`THEORY_OF_SPARING.md`](../documents/THEORY_OF_SPARING.md) and
[`HAPPINESS_OR_FEAR_WORK_LIFE.md`](#chapter-1-happiness-fear-and-the-work-life-question).
Where `THEORY_OF_SPARING.md` asked whether a purchase is needed at all, this
chapter asks a narrower and more concrete question: when the product in
question is a smartphone, a PC, or a car, and "fashion" pressures you to
replace it every few years — is that replacement actually optional, or has it
quietly become semi-mandatory? And if the compute that justifies the upgrade
is increasingly running in someone else's datacenter, does the consumer even
need the new device at all?*

---

### 1. Two different kinds of obsolescence

`THEORY_OF_SPARING.md` §3 already distinguished manufactured *desire* (new
niches, new interfaces) from manufactured *necessity* (planned obsolescence).
Extending a product's ownership from five years to ten forces those two
mechanisms apart, because they respond completely differently to the decision
to hold out:

- **Fashion-driven obsolescence** is aesthetic and status-based: new clothes,
  a car redesign, a phone in a new color and shape. Nothing stops the product
  from functioning after the fashion cycle moves on. Holding out simply costs
  social signaling value (Veblen, already discussed in `THEORY_OF_SPARING.md`
  §3), not function.
- **Support-driven obsolescence** is infrastructural: a defined date after
  which security patches, OS updates, or app compatibility stop, regardless of
  whether the hardware still works perfectly. Holding out here risks real
  functional and security consequences, not just social ones.

The smartphone and PC cases you raise sit mostly in the second category, and
that is precisely what makes the "keep it for 10 years" question harder than
"wear last year's jacket for another winter" — the obsolescence is not just
manufactured taste, it is manufactured *and enforced* through a support
calendar the consumer does not control.

---

### 2. The Windows 11 / TPM 2.0 case, precisely

This is a genuinely good test case because the facts are concrete and
verifiable, and because it illustrates that "hardware obsolescence" is often
a **policy choice layered on top of** physical capability, not a pure hardware
limit.

- Windows 10 reached end of mainstream support on October 14, 2025. Microsoft
  offers a paid Extended Security Updates (ESU) program — reported around
  $30/year for consumers — as a bridge for people who do not upgrade.
- Windows 11 requires TPM 2.0, a minimum RAM/storage floor, and a CPU from an
  approved generation list (roughly 8th-generation Intel Core and newer, AMD
  Ryzen 2000-series and newer). Microsoft has stated TPM 2.0 is a
  "non-negotiable standard for the future of Windows," citing BitLocker,
  Secure Boot, and multi-factor-authentication features that depend on it.
- Critically, **most PCs sold in roughly the last five to eight years already
  physically contain a TPM 2.0 module — it is simply disabled in firmware by
  default.** A meaningful share of "incompatible" PCs are incompatible only
  because a BIOS setting was never turned on, not because the silicon is
  missing. This has been documented repeatedly by IT support communities and
  hardware forums throughout 2025.
- The CPU-generation cutoff is separately contested: critics note that many
  processors just below Microsoft's approved list can run Windows 11
  perfectly well once TPM/Secure Boot checks are bypassed (a registry key,
  or tools like Rufus, are commonly used for this), suggesting the boundary is
  drawn at least partly for support-simplification and security-marketing
  reasons, not solely hard technical necessity.

The consumer-relevant conclusion: a meaningful fraction of the "obsolescence"
in this specific case is **reversible with technical knowledge the average
consumer does not have or is not expected to use**, and Microsoft has publicly
declined to lower the requirement despite the resulting e-waste concern being
raised repeatedly in technology press and enthusiast communities throughout
2025. This is exactly the Section 7 dynamic from `THEORY_OF_SPARING.md` —
producers setting the support-window parameters that determine whether
"holding out" is a viable consumer strategy — applied to an operating system
rather than a device.

---

### 3. Smartphones: a genuinely improving, but still incomplete, picture

Smartphone software support windows have lengthened materially in recent
years — flagship devices from major manufacturers now commonly ship with
commitments in the six-to-seven-year range, compared to two-to-three years a
decade ago. This is real progress, driven partly by regulatory pressure (the
EU's ecodesign and "right to repair" rules, phased in since 2023, mandate
minimum spare-parts availability and security-update periods for phones sold
in the EU) and partly by manufacturers competing on longevity as a
sustainability claim.

Two things nonetheless limit how far this extends a phone's *usable*, not
just *supported*, life:

- **Non-replaceable batteries.** A sealed battery that cannot be
  user-replaced converts a purely software-supported device into one with a
  hard physical failure point after a few hundred charge cycles — independent
  of whether the OS is still updated. This is the clearest example in this
  whole chapter of `THEORY_OF_SPARING.md` §3's planned-obsolescence critique
  (Bulow, 1986) applied to a specific, physical design choice.
- **App-ecosystem minimum requirements.** Even a phone still receiving
  security patches can be pushed into replacement by individual apps (banking,
  authentication, transit) raising their own minimum supported OS version
  faster than the phone's official support window allows — a second,
  decentralized obsolescence mechanism layered on top of the manufacturer's
  own support calendar, and one no single company is fully accountable for.

---

### 4. Is ten years actually rational? A cost-benefit reframing

`THEORY_OF_SPARING.md` §2 proposed a decision rule: effective value is utility
delivered per franc spent, weighted by realistic utilization. Applied here:

- **Realistic threat model for a typical consumer.** The security features
  TPM 2.0 and similar hardware-rooted protections defend against are real, but
  are disproportionately relevant to targeted attacks, enterprise
  environments, and high-value accounts — not the median personal-use
  scenario. Several of the sources documenting the TPM 2.0 rollout explicitly
  raise this point: the security case is strong for institutions and weaker,
  though not zero, for casual personal use.
- **The ESU bridge changes the arithmetic.** At roughly $30/year, several
  years of extended support cost a small fraction of a new device, which is a
  textbook case of the `THEORY_OF_SPARING.md` §2 "effective value" comparison:
  a low-cost bridge against a device with years of remaining physical life
  can easily out-perform a full replacement in utility-per-franc, particularly
  for a household already resource-constrained by the essential-cost pressure
  discussed in `THEORY_OF_SPARING.md` §7.
- **The opportunity cost is the part usually left out.** A new laptop and
  phone every five years, for a household of several people, over a decade,
  is a material sum — and `THEORY_OF_SPARING.md`'s formalization treats that
  sum as fungible: it can just as easily fund travel, shared experience, or
  savings as it can fund the next device cycle.

This connects directly to a well-documented finding in happiness research:
Van Boven & Gilovich's work on experiential versus material purchases (2003,
and a substantial body of subsequent replication) finds that spending on
experiences — travel being the paradigmatic example — tends to produce more
durable reported life satisfaction than spending on equivalent-value material
goods, partly because experiences resist the hedonic adaptation that quickly
normalizes a new device back to "unremarkable." A household reallocating a
tech-refresh budget toward travel is not simply trading one discretionary
category for another of equal standing — the research suggests it is trading
toward the category with better-documented long-run wellbeing return.

None of this means new hardware is never justified — a genuinely obsolete,
failing, or performance-limiting device is a real cost too. The point is that
the *default* five-year cycle is rarely actually re-examined against this
comparison; it is followed because it is the fashion-plus-support-window norm,
not because it was compared against the alternative.

---

### 5. The techno-feudal asymmetry: whose refresh cycle is this, really?

Here the argument connects directly to
`HAPPINESS_OR_FEAR_WORK_LIFE.md` §5's account of Varoufakis's
technofeudalism thesis, and it is worth being precise about scale, because the
asymmetry is large and current.

The four largest hyperscalers (Amazon, Microsoft, Alphabet/Google, and Meta)
have guided toward a combined capital expenditure of roughly **$725 billion
in 2026** — up around 77% from approximately $410 billion in 2025 — with the
large majority directed at AI datacenters, GPU clusters, and the power
infrastructure to run them. A meaningful share of this is now debt-financed:
industry reporting describes over $100 billion in new debt issuance across
hyperscalers in 2025 alone, with projections of substantially more over the
following years. This is not a steady-state cost; it is an accelerating,
largely debt-fueled capital cycle, and GPU generations underlying it (roughly
a two-year cadence in recent Nvidia architecture releases) age out of
frontier-competitive status faster than almost any consumer hardware category
discussed above.

The asymmetry with the household case in Sections 1–4 is stark:

- **A consumer deciding whether to replace a PC every 5 or 10 years is making
  a bounded, personally-financed capital decision** they can defer, reverse
  (via ESU-style bridges), or opt out of.
- **A consumer paying a monthly AI subscription or per-token API fee has no
  equivalent lever over the underlying infrastructure renewal decision at
  all.** They do not vote on, finance directly, or control when a datacenter
  is rebuilt around a newer GPU generation — they simply pay a recurring rent
  whose price reflects, among other things, the amortized cost of a capital
  cycle happening on a schedule set entirely by the platform owner.

This is precisely the **cloud rent** relationship `HAPPINESS_OR_FEAR_WORK_LIFE.md`
§5 already described: the consumer's household capex decision (keep the old
PC or not) is now increasingly decoupled from — and largely irrelevant to —
the far larger, faster-cycling capex decision (rebuild the datacenter or not)
that actually determines the cost and capability of the AI services they
subscribe to. Sparing at the household hardware level does not touch this
layer at all; it operates entirely downstream of it.

---

### 6. Does the consumer even need the powerful PC? A genuine paradigm question

This is the sharpest question in your framing, and it cuts in a
counterintuitive direction: **the more that compute-intensive work (LLM
inference, AI-assisted coding, image and video generation) moves to cloud
subscription and API-based services, the less local hardware performance
actually matters** — which is, in principle, an argument *for* extending
device lifecycles, not against it. A thin, older laptop that can run a
browser and a terminal is functionally sufficient to drive a cloud-hosted
coding agent or chat interface that does the heavy computation remotely. In
this sense, the shift toward cloud AI could reduce the pressure to buy new
*local* hardware precisely as the underlying compute need grows.

But this apparent relief comes with a structural trade, not a free lunch:

- **Capex is replaced by opex, and ownership is replaced by rent.** A
  household that stops needing to buy a new powerful PC every five years, but
  starts paying a recurring subscription or per-token fee for cloud AI
  compute, has not necessarily reduced its total long-run payments to the
  technology sector — it has shifted them from a depreciating owned asset to
  a non-owned, revocable, price-adjustable service. This is the household-
  level mirror of Varoufakis's core claim: value capture shifts from a
  competitive goods market (you own the laptop, competing manufacturers set
  its price once) to a rentier relationship (you never own the compute,
  and the rent-setter can change price, throttle access, or discontinue the
  service).
- **The dependency is less visible, which makes it harder to spare against.**
  A five-year-old laptop is a visible, self-contained decision the household
  can evaluate directly (Sections 1–4 above). A monthly AI subscription
  embedded across several tools and workflows is a diffuse, recurring, and
  easily overlooked cost — closer to `THEORY_OF_SPARING.md` §7b's
  "quasi-inelastic" category than to the elastic, sparing-eligible category,
  precisely because switching away from an AI tool that has become embedded
  in daily workflow carries its own switching cost.
- **There is a live counter-trend worth naming.** Open-weight models and
  increasingly capable on-device neural processing units (NPUs) in recent
  consumer hardware represent an explicit attempt to keep some AI capability
  local and owned rather than rented — a genuine, if currently partial,
  alternative to full cloud dependency. Whether this remains a meaningful
  counterweight to the hyperscaler capex cycle described in Section 5, or
  ends up as a minority niche alongside an overwhelmingly cloud-rent-based
  default, is a genuinely open question this document does not attempt to
  settle.

The honest framing of the paradigm shift, then, is not "the consumer needs
less hardware, so this is good news for sparing." It is: **the locus of
capital-cycle dependency is moving from a decision the household makes and
can defer (hardware replacement) to one it does not make and cannot defer
(paying for access to someone else's accelerating capex cycle)** — which may
reduce e-waste and household hardware spend while simultaneously deepening
the technofeudal rent relationship this document series has already
identified as the more structurally important trend.

---

### 7. The hidden cost of the cloud: memory prices, water, and exponential energy

Section 5 established that hyperscalers face an accelerating, largely
debt-financed capital cycle the consumer has no lever over. It is worth being
precise about three further costs embedded in that cycle, because they answer
your question directly: the memory price shock is not something only
consumers feel, and the resource cost of running the resulting infrastructure
extends well beyond money.

#### 7a. Hyperscalers pay the same inflated component prices consumers do — at far larger scale

The DRAM/NAND price shock already discussed in `THEORY_OF_SPARING.md` §6a does
not spare the hyperscalers; if anything it hits them harder, because a
single AI training cluster can require memory capacity equivalent to many
thousands of consumer devices, and much of it is high-bandwidth memory (HBM)
specifically bid up by AI accelerator demand. Every datacenter "renovation" —
the roughly two-year cadence at which frontier GPU generations are refreshed —
now competes for the same constrained memory supply that has driven consumer
component prices sharply higher since 2024. This means the ~$725 billion in
2026 hyperscaler capex discussed in Section 5 is not a fixed sum being spent
more aggressively; it is a sum that itself has to absorb a genuine, currently
ongoing input-cost shock, on top of the underlying growth in raw compute
purchased.

#### 7b. Water: a real, measurable, and geographically concentrated cost

Datacenter cooling — whether through evaporative cooling towers or newer
liquid/immersion methods — consumes water both directly (evaporated during
cooling) and indirectly (through the water intensity of the electricity that
powers the facility and its chillers). The scale is now large enough to be
a genuine infrastructure constraint, not a rounding error:

- U.S. datacenter water consumption, driven substantially by AI expansion,
  was estimated to approach nearly one trillion liters annually by 2025.
- Global AI-related water withdrawals have been projected to reach
  4.2–6.6 billion cubic meters annually by 2027 — a range researchers have
  compared to four to six times Denmark's total annual water consumption.
- Training a single large frontier model has been estimated, in at least one
  widely cited study of GPT-3-scale training in Microsoft's U.S. facilities,
  to consume several million liters of water for on-site cooling alone —
  before counting the indirect water embedded in the electricity used.
- Up to 85% of the water used in evaporative cooling does not return to the
  local water supply; it evaporates. This is precisely why datacenter
  expansion has become contentious in arid and semi-arid regions, where new
  facilities compete directly with municipal drinking water and agricultural
  irrigation — a tension reported in multiple U.S. states and, internationally,
  in several drought-affected regions where datacenter proposals have faced
  local opposition on exactly these grounds.

This is a cost with no equivalent in the consumer-hardware side of this
chapter's argument: a five-year-old laptop draws no water at all once
purchased. The datacenter behind a cloud AI subscription draws water
continuously, for as long as it runs — which is one further respect in which
Section 6's "capex-to-opex" shift is not resource-neutral, only differently
distributed.

#### 7c. Energy: growth that is genuinely exponential, not merely large

The International Energy Agency's 2025 *Energy and AI* report estimated
global datacenter electricity consumption at roughly 415 terawatt-hours in
2024, and projected this to **more than double by 2030** — a growth rate
substantially faster than overall electricity demand. In the United States
specifically, datacenters have grown from about 1.9% of national electricity
consumption in 2018 toward a share some projections place as high as 12% by
2028. AI-specific U.S. datacenter emissions have been projected to add
24–44 million additional metric tons of CO2-equivalent annually by 2030,
depending on the carbon intensity of the electricity supplying them — which
is itself why hyperscalers have increasingly turned to direct power-purchase
agreements with nuclear plants (Microsoft's agreement to help revive the
Three Mile Island plant being one widely reported example) rather than
relying solely on the existing grid.

This growth curve is the infrastructure-scale mirror of the household
question in Sections 1–4: just as a consumer rarely stops to ask whether a
five-year replacement cycle is actually justified by the marginal benefit
delivered, the AI infrastructure buildout rarely surfaces, in a way visible to
the end user, what a given query, image generation, or coding-agent session
actually cost in water and electricity to produce — the resource cost is real,
growing exponentially, and almost entirely invisible at the point of use.

---

### 8. Can this be done more efficiently? Small models, photonics, and the Jevons paradox

This is the most important question in this framing, because it asks whether
the resource cost documented in Section 7 is an inherent property of AI
compute, or a byproduct of a particular, currently dominant engineering
strategy — and, crucially, whether efficiency gains would actually *reduce*
the footprint of the system as a whole, or simply be absorbed into more of it.

#### 8a. Meaningfully more efficient models already exist and are improving quickly

Contrary to the assumption that AI capability requires ever-larger models,
there is an active and fast-moving research program aimed at exactly the
opposite: extracting more capability per unit of compute, memory, and energy.

- **Quantization** reduces the numerical precision used to store and compute
  a model's parameters (for example from 16-bit to 4-bit representations),
  cutting memory footprint and often substantially speeding up inference,
  typically with a modest, task-dependent accuracy cost.
- **Knowledge distillation** trains a much smaller "student" model to
  reproduce the behavior of a larger "teacher" model. A widely discussed 2025
  example: distilled versions of a large reasoning model (DeepSeek-R1),
  compressed down to a few billion parameters, achieved strong performance on
  demanding math and coding benchmarks — in some reported cases outperforming
  substantially larger general-purpose models on those specific tasks — at a
  small fraction of the parameter count and inference cost.
- **Pruning** removes redundant parameters entirely, and combined
  pruning-distillation-quantization pipelines have been shown in recent
  research to preserve most of a model's capability at a fraction of its
  original footprint.
- **Small language models (SLMs)**, generally under roughly 10 billion
  parameters and often specialized for a narrower task set, are an
  increasingly viable production alternative to frontier-scale general models
  for a large share of real-world use cases — the honest industry assessment
  emerging through 2025–2026 is that most practical tasks do not require
  frontier-model-level capability at all.

This directly answers part of your question: **a task that only needs a
correct classification, a short lookup, or a routine transformation, but is
routed through a frontier-scale model anyway, is an efficiency failure at
the task-allocation level** — the computational and resource equivalent of
using a full datacenter query to do what a much smaller, specialized model
(or, for the simplest cases, a plain deterministic script) could do at a
tiny fraction of the energy and water cost. Right-sizing the model to the
task, not just shrinking models in general, is where a meaningful share of
the "what do we actually get for this" gap sits.

#### 8b. Genuinely new hardware, a paradigm shift: Computing with light

A fundamentally different computer architecture based on light, is not speculative — 
it is an active, funded, commercially emerging field. 
Photonic (optical) computing performs the core operation of a neural network - large
matrix multiplications - using light rather than electrons: passing an
optical signal through a mesh of interferometers and phase shifters can
perform many multiply-accumulate operations essentially in parallel, in
roughly the time light takes to cross the chip, compared to many electronic
clock cycles for the equivalent operation.

- Companies including Lightmatter, Lightelligence, and Q.ANT have built
  photonic processors specifically for AI inference, with peer-reviewed
  results published in *Nature* in April 2025. Lightmatter's CEO has publicly
  claimed up to a 10x energy-efficiency improvement over an NVIDIA A100 GPU
  for inference workloads specifically — a claim specific to inference, not a
  general replacement claim for all computing.
- A related but distinct application — **photonic interconnects** (moving
  data between chips using light rather than copper, as opposed to computing
  with light) — is commercially further along: Marvell's acquisition of
  photonic-interconnect company Ayar Labs for $3.25 billion in December 2025
  is one concrete signal of how seriously the industry is investing in this
  adjacent optical technology, even where full optical computation is not yet
  mature.
- The honest current state, as of 2025–2026 industry assessment, is that
  photonic compute chips are **complementary accelerators for specific,
  matrix-multiplication-heavy inference workloads, not a general replacement**
  for electronic computing — the software ecosystem is far less mature than
  existing GPU tooling, and photonics handles the "linear algebra" portion of
  a workload while conventional electronics still manages control logic,
  memory, and the non-linear operations neural networks also require.

This is a genuinely promising efficiency lever, but it is not yet a
near-term solution to the energy and water figures in Section 7 — it is a
real research and early-commercial trajectory worth tracking, not a
currently available fix.

#### 8c. The Jevons paradox: why efficiency alone may not shrink the footprint

Here is the central strategic question your framing raises, and it deserves
a direct, historically grounded answer: **if AI compute becomes dramatically
more efficient, will total resource consumption actually fall?**

Economic history gives a specific, well-documented reason to doubt it. William
Stanley Jevons, writing in *The Coal Question* (1865), observed that
improvements in the efficiency of steam engines did not reduce Britain's total
coal consumption — they increased it, because a more efficient engine made coal
power profitable for a much wider range of uses than before. This
**rebound effect**, since generalized well beyond coal, is one of the most
robust findings in the economics of technological efficiency: making a
resource cheaper to use per unit of output typically *expands* the range of
economically viable uses for it faster than the per-unit saving reduces
consumption, producing a net increase in total resource use rather than a
decrease.

Applied here: if a distilled, quantized, or photonic-accelerated model can
answer a query at one-tenth the energy cost of today's frontier model, the
historically likely outcome is not that hyperscalers scale back datacenter
construction by a proportional amount. It is that the same capital is
redeployed toward **ten times as many queries, deeper agentic tool-calling
loops, longer context windows, more redundant retries, and entirely new
product categories** that were not economical at the old cost per query —
precisely mirroring how cheaper coal expanded, rather than shrank, its total
use in the 19th century. The 2026 capex figures in Section 5 are already
consistent with this pattern: even as model efficiency has measurably
improved year over year throughout the current AI buildout, aggregate
capital expenditure and energy demand have continued to grow, not shrink,
because efficiency gains have so far been reinvested into scale rather than
banked as reduced total footprint.

#### 8d. What this means for the Cloudalist model specifically

This has a direct and somewhat counterintuitive implication for Varoufakis's
technofeudalism framing, discussed in Section 5 and in
`HAPPINESS_OR_FEAR_WORK_LIFE.md` §5. A cloudalist's revenue depends on
*usage* of the platform, not on the efficiency of any individual query. A more
efficient model does not threaten the cloud-rent business model at all — if
anything, it strengthens it, by lowering the marginal cost of serving each
additional query and therefore widening the profitable range of use cases the
platform can rent access to, exactly as Jevons's coal-efficiency mechanism
predicts. Efficiency research is genuinely valuable — it is real, well
grounded, and worth pursuing — but it is not, by itself, a force that
disrupts the concentration of compute ownership Section 5 describes. It is,
if anything, a force that makes the underlying infrastructure cheaper to
operate and therefore *more* profitable to own, without changing who owns it.

The one place efficiency *does* meaningfully shift power, rather than just
lowering cost, is the "right-sizing" point in Section 8a taken to its logical
conclusion: a small, efficient, **locally run** model that handles the bulk
of routine tasks on a consumer's own device removes that workload from the
rented infrastructure entirely, rather than merely making the rented
infrastructure cheaper to run. This is the same distinction Section 6 already
drew between owned compute and rented compute — efficiency gains captured by
the cloudalist reinforce the rent relationship; efficiency gains captured by
the consumer, in the form of a genuinely capable model running on their own
hardware, are the one lever that reduces dependency on the rent relationship
itself, rather than just making it cheaper to sustain.

---

### 9. Extending the Life Optimizer consumption model

`THEORY_OF_SPARING.md` §8 already proposed splitting consumption into
inelastic, quasi-inelastic, and elastic tiers. This chapter's argument fits
directly into that structure and suggests one further refinement: separating
**owned-durable spending** (the device itself) from **recurring platform
rent** (the subscription that increasingly substitutes for local compute),
since the two behave very differently as elasticity categories and respond to
completely different sparing levers.

$$
Q_t = Q_t^{\text{device}} + Q_t^{\text{platform rent}}
$$

where $Q_t^{\text{device}}$ is amortized hardware replacement cost (directly
reducible by extending the replacement cycle from 5 to 10 years, as this
chapter argues is often underexplored) and $Q_t^{\text{platform rent}}$ is
recurring cloud/AI subscription and per-token spend (which Section 6 argues is
*not* reduced by extending device lifecycles, and may in fact be growing as a
substitute for them).

A device replacement cycle parameter follows naturally:

$$
Q_t^{\text{device}} = \frac{P_{\text{device}}}{\tau_{\text{replacement}}}
$$

where $\tau_{\text{replacement}}$ is the chosen ownership horizon in years.
Doubling $\tau_{\text{replacement}}$ from 5 to 10 halves this term directly —
a concrete, quantifiable version of the "keep it longer" strategy this chapter
opened with, and one the CLI could expose as `--device-replacement-years`
alongside the `--sparing-ratio` and `--quasi-inelastic-share` flags already
proposed in `FutureWork.md` §5.1.

---

### 10. Summary

- Fashion-driven obsolescence (aesthetic, status-based) and support-driven
  obsolescence (software/security lifecycle cutoffs) are distinct mechanisms
  that respond very differently to a "keep it longer" strategy — the second
  is the one that actually constrains extending PC and phone ownership from
  five to ten years.
- The Windows 11 / TPM 2.0 case shows that a meaningful share of "hardware
  obsolescence" is a support-policy choice layered on top of hardware that is
  often still physically capable — Microsoft has stated the requirement is
  non-negotiable despite the resulting e-waste concern being raised
  repeatedly since 2025.
- Smartphone support windows have genuinely lengthened (helped by EU
  right-to-repair regulation since 2023), but non-replaceable batteries and
  app-ecosystem minimum-version creep still limit how far official software
  support translates into extended real-world usable life.
- A cost-benefit reframing using the `THEORY_OF_SPARING.md` effective-value
  formula, combined with experiential-versus-material happiness research (Van
  Boven & Gilovich), suggests that redirecting a five-year tech-refresh
  budget toward travel and experience is not merely an equal trade but one
  with a documented long-run wellbeing advantage.
- The four largest hyperscalers are guiding toward roughly $725 billion in
  combined 2026 capital expenditure — a debt-fueled, rapidly accelerating
  capital cycle the consumer has no equivalent lever over, unlike their own
  household hardware-replacement decision.
- Moving compute to the cloud could, in principle, reduce the need for
  powerful local hardware — but this substitutes owned, deferrable capex for
  non-owned, non-deferrable platform rent, deepening rather than resolving
  the technofeudal dependency already identified in
  `HAPPINESS_OR_FEAR_WORK_LIFE` §5.
- The memory price shock hits hyperscalers at far greater absolute scale than
  consumers, and the resulting datacenter buildout carries real, measurable,
  and exponentially growing water and energy costs — global datacenter
  electricity demand is projected to more than double between 2024 and 2030,
  and AI-driven water withdrawals are already measured in billions of cubic
  meters annually.
- Genuinely more efficient AI — quantized and distilled small models,
  right-sized to the task, and eventually photonic hardware for
  matrix-heavy inference — is real, active, and improving quickly. But the
  Jevons paradox gives good historical reason to expect efficiency gains to be
  reinvested into more usage rather than banked as reduced total resource
  consumption, which would leave the cloudalist rent relationship intact, or
  even strengthened, rather than disrupted — unless the efficiency is captured
  by the consumer, in the form of locally run capability, rather than by the
  platform.
- The consumption model proposed in `THEORY_OF_SPARING.md` §8 can be extended
  with a device-replacement-horizon parameter and a separate platform-rent
  term, making this trade-off an explicit, adjustable input rather than an
  implicit five-year default.

---

### Further reading

- Jeremy Bulow, "An Economic Theory of Planned Obsolescence" (1986) — already
  cited in `THEORY_OF_SPARING.md` §3, directly applicable to sealed-battery
  smartphone design
- Leaf Van Boven & Thomas Gilovich, "To Do or to Have? That Is the Question"
  (*Journal of Personality and Social Psychology*, 2003) — the foundational
  experiential-versus-material purchase happiness research
- Microsoft, official Windows 11 minimum system requirements and TPM 2.0
  documentation (support.microsoft.com), and Microsoft's public statements
  reiterating TPM 2.0 as non-negotiable for future Windows versions
- European Commission, ecodesign and right-to-repair requirements for
  smartphones and tablets (phased in from 2023) — minimum spare-parts
  availability and security-update-period mandates
- Industry earnings and analyst reporting on 2025–2026 hyperscaler capital
  expenditure (Goldman Sachs analysis; company earnings calls for Amazon,
  Microsoft, Alphabet, and Meta) — the ~$725 billion 2026 combined AI capex
  figure and associated debt-financing reporting cited in Section 5
- International Energy Agency, *Energy and AI* (2025) — global datacenter
  electricity demand estimates and projections cited in Section 7c
- Lawrence Berkeley National Laboratory, *2024 United States Data Center
  Energy Usage Report* (Shehabi et al.) — U.S. datacenter electricity-share
  figures cited in Section 7c
- Li et al. (2023) and related 2025–2026 research on AI water footprint —
  the GPT-3 training water estimate and global 2027 AI water-withdrawal
  projections cited in Section 7b
- William Stanley Jevons, *The Coal Question* (1865) — the original
  formulation of the rebound effect underlying Section 8c's argument
- Recent (2024–2026) research on LLM compression: quantization (GPTQ,
  SmoothQuant, AWQ), knowledge distillation (DeepSeek-R1 distilled model
  family), and pruning-distillation-quantization pipelines — cited in
  Section 8a
- Reporting on photonic AI accelerators (Lightmatter, Lightelligence, Q.ANT,
  Celestial AI, Ayar Labs) and *Nature* publications on photonic processors
  (April 2025) — cited in Section 8b
- Cross-reference: [`THEORY_OF_SPARING.md`](../documents/THEORY_OF_SPARING.md) §2–3, §6a, §7–8;
  [`HAPPINESS_OR_FEAR_WORK_LIFE.md`](#chapter-1-happiness-fear-and-the-work-life-question)
  §5; [`FutureWork.md`](../FutureWork.md) §5.1

---

## Chapter 3: Innovative methods in finance mathematics

> Canonical text, moved here from `documents/INNOVATIVE_METHODS_FINANCE.md`. Every table, proof and caveat is retained.
> Section numbers restart at 1 inside the chapter, so "§2" means this chapter's §2.

A comprehensive guide to cutting-edge techniques in computational finance, with application to the life_optimizer project.

---

### Part I: Innovation in the Life_Optimizer Project

#### 1. Integrated Time-Life-Money Optimization

**What's unique:** Most pension models optimize only capital and returns. Life_optimizer jointly optimizes:

$$\max_{\{\theta_t\}_{t=0}^{T}} \mathbb{E}\left[\sum_{t=0}^{T} \beta^t \, u(c_t, l_t, f_t, h_t, s_t; z_t)\right]$$

where the utility function explicitly includes:
- $c_t$ = consumption (financial)
- $l_t$ = leisure (time)
- $f_t$ = family time (relationships)
- $h_t$ = health/stress (well-being)
- $s_t$ = savings rate (disciplined accumulation)

**Why rare:** Traditional finance separates financial planning from life planning. Life_optimizer bridges this gap.

**Domain:** Household economics + behavioral finance + stochastic control theory

**Challenge solved:** Retirement decisions aren't purely financial; they trade wealth against well-being. This model quantifies that trade-off.

#### 2. Regime-Switching Markov Chain with Stress-Testing

**What's novel:** Two-layer risk model:

1. **Regime-switching** captures **clustered downturns**
   - Instead of independent annual returns $R_t \sim \mathcal{N}(\mu, \sigma)$
   - Returns follow Markov chain: $S_t \in \{\text{Boom, Normal, Recession, Stagflation}\}$
   - **Real effect**: Recessions last 2–3 years consecutively (not 1 year), amplifying damage

2. **Sequence-of-returns stress test** targets **retirement timing risk**
   - Worst-case: Crisis hits exactly at $T$ (retirement date)
   - Forces recession for $t \in [T-2, T-1, T, T+1]$
   - **Realistic**: 2008 peak (July 2007) → crash (Sept 2008) → bottom (March 2009) = T-2/T-1/T pattern

**Why important:** Same average return (e.g., 5% over 30 years) has vastly different impact depending on *when* returns occur:
- Crisis early in career: recover via compounding
- Crisis at retirement: permanent loss (withdrawing capital at bottom)

**Mathematical insight:**
$$K_T = K_0 \prod_{t=0}^{T-1} (1 + R_t) + \sum_{s=0}^{T-1} S_s \prod_{t=s+1}^{T-1} (1 + R_t)$$

Second term shows: early withdrawals ($S_s$ large when $t$ near $T$) suffer most from late-period low returns.

#### 3. Swiss Pension System Specificity

**Domain expertise advantage:**
- **BVG conversion rate** optimization by deferral age (65 → 70)
- **Pillar 3a** tax-deduction timing and strategic drawdown
- **AHV** (state pension) integration and claiming-age trade-offs
- **Mandatory employer contributions** scaling with income bands
- **Early retirement penalties** (actuarial reduction)

**Why it matters:** Generic pension models (US 401k, UK ISA) miss these Swiss-specific opportunities for ~10–15% pension gain through timing optimization.

#### 4. Behavioral Utility Grounding

**Standard finance assumption:** Maximize wealth (linear utility).

**Life_optimizer assumption:** Utility exhibits:
- **Diminishing marginal utility of money**: $\frac{\partial u}{\partial c_t} > 0$ but $\frac{\partial^2 u}{\partial c_t^2} < 0$
  - CHF 1M is not 2× as good as CHF 500k
- **Non-monetary goods matter**: Leisure, family, health have real utility value
- **Threshold effects**: Below minimum consumption $R_t$, utility drops sharply (survival)

**Connection to literature:**
- **Prospect theory** (Kahneman & Tversky): People are loss-averse around reference points
- **Time-allocation economics** (Becker): Time is scarce; work/leisure trade-off is fundamental
- **Life satisfaction research** (Helliwell, Layard): Beyond ~CHF 150k/year, income happiness gains flatten

---

### Part II: Newest Trends in Finance Mathematics (2023–2026)

#### 1. Reinforcement Learning for Dynamic Portfolio Allocation

**Status:** Hot, rapidly productionizing

**Concept:** Instead of solving optimization problem once, learn a **policy** $\pi(s_t) \to a_t$ that adapts to state:

$$\max \mathbb{E}\left[\sum_{t=0}^{T} \gamma^t R_t \mid s_0\right]$$

where:
- $s_t$ = state (age, wealth, regime, market conditions)
- $a_t$ = action (work intensity $\theta_t$, asset allocation, consumption)
- $\pi$ = learned policy (neural network or value function)

**Algorithms:**
- **Deep Q-Learning (DQN)**: Learn action-value function $Q(s, a)$ via neural network
- **Policy Gradient (A3C, PPO)**: Directly learn policy $\pi(a|s)$ using gradient methods
- **Actor-Critic**: Combine both approaches for stability

**Advantage over classical optimization:**
- **Adaptive**: Responds to unexpected shocks (market crash, health event, job loss)
- **Non-linear**: Captures complex interactions (e.g., "if recession + low savings → defer retirement")
- **Scalable**: Handles high-dimensional state spaces (multiple economic indicators, personal circumstances)

**Example application to life_optimizer:**
```
State s_t = [age, wealth_K, regime_S, income_volatility, health_score]
Action a_t = [work_intensity_θ, stock_allocation_α, consumption_c]
Policy π learns: "At age 60 with K=500k and recession risk rising, shift to 50% bonds + reduce leisure"
```

**Rust implementation note:** Use `ndarray` for matrix ops + `tch-rs` (PyTorch bindings) or `burn` (pure Rust DL).

#### 2. Distributionally Robust Optimization (DRO)

**Status:** Emerging, gaining adoption in institutional asset management

**Problem it solves:** We don't know true return distribution; regime parameters are estimated with uncertainty.

**Standard approach (your project currently):**
$$\min_{\theta} \mathbb{E}_{\mathcal{P}}[L(\theta, R)]$$
where $\mathcal{P}$ = assumed distribution (regime-switching with fixed transition matrix)

**Robust approach (DRO):**
$$\min_{\theta} \max_{\mathcal{P} \in \mathcal{U}} \mathbb{E}_{\mathcal{P}}[L(\theta, R)]$$

where $\mathcal{U}$ = uncertainty set of plausible distributions (e.g., all distributions with Wasserstein distance < $\epsilon$ from empirical)

**Mathematical form:**

$$\mathcal{U} = \{ \mathcal{P} : W(\mathcal{P}, \hat{\mathcal{P}}) \leq \rho \}$$

where $W$ = Wasserstein distance, $\rho$ = confidence radius.

**Advantage:** Optimal solution is robust to misspecification of regime parameters.

**Application to life_optimizer:**
- Instead of stress-test assuming specific crash scenario, find **worst-case** parameter set
- Automatically discovers most fragile assumptions (e.g., "If transition to Recession is 20% instead of 12%, pension drops 25%")

**Computational cost:** Higher (min-max problem), but tractable for medium-scale problems via dual reformulation.

#### 3. Causal Inference for Financial Calibration

**Status:** Growing in academic finance; bleeding into industry (JP Morgan, BlackRock using causal DAGs)

**Problem it solves:** Correlation ≠ causation. Regime transitions may be caused by exogenous shocks.

**Classical approach:** Estimate transition matrix from historical data

$$P_{ij} = \frac{|\{t: S_t = i, S_{t+1} = j\}|}{|\{t: S_t = i\}|}$$

**Causal approach:** Model underlying drivers
$$S_t = f(\text{Oil price}, \text{Policy rate}, \text{Unemployment}, \text{Credit spread}, \epsilon_t)$$

**Tools:**
- **Causal DAGs** (directed acyclic graphs): Oil shock → Inflation → Central bank tightens → Recession
- **Structural Vector Autoregressions (SVAR)**: Separate correlation into causal channels
- **Instrumental variables**: If exogenous shock available, identify causal coefficient

**Example for life_optimizer:**

Current: Hardcoded transition matrix
```
Boom → Recession with probability 2%
```

Causal model:
```
Oil shock occurs (exogenous)
  → Inflation rises
    → Central bank raises rates
      → Credit tightens
        → Growth slows
          → Regime switches to Recession (now 12%, not 2%)
```

**Benefit:** Stress tests become more realistic because they target **root causes** not just timing.

**Rust implementation:** Use structural VAR estimation (linear algebra via `nalgebra`).

#### 4. Optimal Transport for Risk Metrics

**Status:** Academic; slow adoption in industry

**Concept:** Instead of Euclidean distance, use **Wasserstein distance** to measure portfolio risk:

$$W_p(\mu, \nu) = \left(\inf_{\pi} \mathbb{E}[\|X - Y\|^p] : \pi \text{ couples } \mu, \nu\right)^{1/p}$$

**Why:** Euclidean norm doesn't match human intuition about "distance" to bankruptcy.

Example:
- Portfolio A: CHF 600k with 90% probability, CHF 100k with 10% probability (mean = CHF 560k)
- Portfolio B: CHF 560k with 100% probability (mean = CHF 560k)

Euclidean distance: small
Wasserstein distance: large (because 10% tail risk is severe)

**Application to life_optimizer:**
- Measure distance from optimal plan to feasible region (maintain $c_t \geq R_t$, $P_{T+1} \geq P_{\min}$)
- Tighter tail-risk bounds than standard variance metrics

**Computational complexity:** Sinkhorn algorithm (iterative, ~$O(n^3 \log n)$ for $n$ scenarios), but parallelizable.

#### 5. Multi-Objective Optimization with Pareto Frontiers

**Status:** Practical, widely used in engineering and increasingly in finance

**Current approach:** Single utility function with weighted objectives
$$u(c_t, l_t, f_t, h_t, s_t; z_t) = w_c \log(c_t) + w_l \log(l_t) + w_f \log(f_t) + \ldots$$

**Problem:** Weights $w_i$ are subjective; different people have different preferences.

**Multi-objective approach:** Compute **Pareto frontier** — set of non-dominated solutions:

$$\text{Pareto} = \{ x : \forall x', \exists \text{ objective where } x \text{ is better} \}$$

**Algorithms:**
- **NSGA-II** (Non-dominated Sorting Genetic Algorithm): Evolutionary algorithm for multi-objective optimization
- **Weighted sum method**: Sweep weights $\lambda \in [0,1]$ and solve $\min_{\theta} \lambda f_1(\theta) + (1-\lambda) f_2(\theta)$
- **Constraint method**: Fix one objective, optimize others subject to threshold on first

**Application to life_optimizer:**

Objectives:
1. Maximize pension adequacy: $\max P_{T+1}$
2. Maximize leisure: $\max \sum l_t$
3. Maximize family time: $\max \sum f_t$
4. Minimize work stress: $\min \sum h_t^{\text{work}}$

**Pareto frontier shows:**
```
Scenario A: Pension CHF 5000/mo, Leisure 20h/week, Stress 7/10
Scenario B: Pension CHF 4500/mo, Leisure 25h/week, Stress 5/10
Scenario C: Pension CHF 4000/mo, Leisure 30h/week, Stress 3/10
```

Users pick which trade-off they prefer, rather than being locked into one optimum.

**Benefit:** Transparent, aligns with real decision-making (humans do multi-objective reasoning naturally).

#### 6. Explainable AI (XAI) for Regulatory Compliance

**Status:** Mandatory in EU (AI Act), UK (FCA guidance), increasingly adopted globally

**Problem:** Regulators require **interpretability**. "Trust the algorithm" is not acceptable for financial advice.

**Tools:**
- **SHAP (SHapley Additive exPlanations)**: Feature importance via cooperative game theory
- **LIME (Local Interpretable Model-agnostic Explanations)**: Local linear approximation to explain individual predictions
- **Attention mechanisms**: In neural networks, visualize which inputs drive decisions
- **Feature ablation**: Remove features one-by-one; measure impact on output

**Application to life_optimizer:**

Current output:
```
Recommended: Work to age 70, retire with CHF 4,800/mo pension
```

XAI output:
```
Contribution to this recommendation:
  - Sequence-of-returns risk (60%): Working 5 more years reduces crash impact
  - Conversion rate bonus (30%): Each year of deferral adds +0.2% conversion
  - Leisure cost (10%): Slight loss of leisure time, but outweighed by pension gain

Sensitivity:
  - If inflation rises 1% → pension falls CHF 120/mo (2.5% impact)
  - If recession lasts 3 years instead of 2 → pension falls CHF 300/mo (6.3% impact)
```

**Regulatory advantage:** Auditable, transparent, compliant with regulations.

#### 7. Agent-Based Modeling (ABM)

**Status:** Academic/research; gaining interest in macroeconomics and pension systems

**Concept:** Model economy as heterogeneous interacting agents, not aggregate equations.

**Agents:**
- Workers (heterogeneous skills, preferences, ages)
- Employers (hire/fire based on labor market)
- Pension funds (manage capital, set conversion rates)
- Central bank (policy rate responds to inflation/unemployment)

**Interactions:** Feedback loops not captured by static models
- "If many people work to 70 → labor market tightens → wages rise → early retirement becomes more attractive"
- "If pension funds suffer losses → reduce conversion rates → workers must defer longer"

**Current life_optimizer assumption:** Income $I_t$ is exogenous.

**ABM reality:** Income is endogenous (market-clearing wage depends on labor supply decisions).

**Advantage:** Captures macro effects of demographic shifts (aging population, reduced birth rate).

**Computational cost:** High (simulate millions of agents), but parallelizable (Rust is good here).

---

### Part III: Quantum Computing & Quantum Monte Carlo

#### 1. Quantum Monte Carlo: Fundamentals

**Classical Monte Carlo problem:**
To estimate $\mathbb{E}[f(X)]$ where $X \sim P$:

$$\hat{\mu} = \frac{1}{N} \sum_{i=1}^{N} f(X_i), \quad X_i \sim P$$

**Error decreases as:** $O(1/\sqrt{N})$ (slow; need $N = 10^8$ for 4 decimals)

**Quantum speedup:** Grover's algorithm + amplitude amplification can achieve $O(1/N)$ (quadratic speedup).

**Practical quantum MC algorithm:**

1. **State preparation:** Initialize quantum state $|\psi\rangle$ encoding distribution $P$
2. **Function evaluation:** Apply unitary $U_f$ computing $f$ on amplitude
3. **Amplitude amplification:** Grover operator amplifies correct answer
4. **Measurement:** Collapse to solution with higher probability

**Mathematical form:**

$$|\psi\rangle = \sum_{x} \sqrt{p(x)} |x\rangle$$

Apply $f$ → get amplitude $\propto f(x)$. Grover amplification increases amplitude of high-$f(x)$ states.

Final measurement gives estimate of $\mathbb{E}[f(X)]$ with $O(\sqrt{N})$ samples (vs. $O(N)$ classically).

#### 2. Quantum Applications in Finance

##### **A. Quantum Portfolio Optimization**

**Problem:** Optimize portfolio weights to maximize return subject to risk constraint.

**Classical:** Quadratic programming, $O(n^3)$ time for $n$ assets.

**Quantum:** Variational Quantum Eigensolver (VQE) or QAOA (Quantum Approximate Optimization Algorithm)
- Prepare quantum state encoding portfolio
- Measure expected return and risk
- Adjust quantum gates to improve
- Hybrid classical-quantum loop

**Speedup:** $O(n \log n)$ with quantum; potential 100–1000× on 50–100 assets.

**Reality check (2026):** Still requires fault-tolerant quantum computers (~1000+ logical qubits). Current NISQ devices (~100 noisy qubits) can handle toy problems only.

##### **B. Quantum Monte Carlo for Option Pricing**

**Problem:** Estimate $\mathbb{E}[e^{-rT} \max(S_T - K, 0)]$ (European call option).

**Classical:** Monte Carlo with $N = 10^6$ paths takes seconds; $N = 10^9$ takes hours.

**Quantum MC:** Quadratic speedup → same accuracy in $\sqrt{N}$ = 1000 paths.

**Algorithm (Quantum Amplitude Estimation):**
1. Prepare superposition of $N$ future price paths
2. Mark paths where payoff > some threshold
3. Amplify amplitude of marked paths (Grover)
4. Measure probability → estimate option value

**Speedup factor:** $\sqrt{10^6} = 1000$× faster (theory)

**Practical impact:** Compute complex derivatives (Bermudan options, exotics) in real time.

##### **C. Quantum Machine Learning for Regime Detection**

**Problem:** Classify market state (Boom/Normal/Recession/Stagflation) from high-dimensional data.

**Classical ML:** Neural network, 10–100ms inference time.

**Quantum ML (future):**
- Encode market features (prices, volumes, volatility indices) into quantum state
- Apply quantum kernel (inner product in high-dimensional Hilbert space)
- Classify via quantum SVM (Support Vector Machine)

**Potential speedup:** $O(d^2)$ classical → $O(\log d)$ quantum for $d$ features.

**Reality:** Quantum feature map not yet faster than classical on real hardware; still experimental.

#### 3. Quantum Monte Carlo for Life_Optimizer

##### **Specific Use Case: Regime-Switching Simulation**

**Current classical approach:**
- Simulate 10,000 Monte Carlo paths
- Each path samples 50 years of returns
- Each year samples regime transition + return
- Total: ~500k random draws per simulation run

**Time:** ~1–5 seconds on modern CPU

**Quantum approach:**
- Encode regime transition matrix as quantum circuit
- Prepare superposition of all 10,000 paths simultaneously (quantum parallelism)
- Amplitude-encode return samples
- Measure outcome probabilities

**Potential speedup:** $\sqrt{10000} \approx 100$× (quadratic)
- 1–5 seconds → 10–50 milliseconds
- Enables real-time stress testing and sensitivity analysis

##### **Practical Roadmap**

| Timeline | Feasibility | Implementation |
|---|---|---|
| **Now (2024–2026)** | Available | Hybrid classical-quantum using NISQ simulators (Qiskit, Cirq) |
| **2027–2030** | Emerging | 100–1000 qubit systems (Google, IBM, IonQ) viable for 100–500 asset portfolios |
| **2030+** | Production | 10,000+ qubit fault-tolerant systems enable real-time portfolio optimization |

##### **Near-term Implementation for Life_Optimizer**

Use **quantum circuit simulator** (not real quantum computer):

```rust
// Pseudocode: Quantum regime-switching simulator
use qiskit_rust::*;

let n_paths = 4; // 2^2 quantum states = 4 classical paths
let n_years = 3;

// Create quantum circuit
let qc = QuantumCircuit::new(n_paths.log2() as usize);

// Step 1: Initialize superposition (all paths equally likely)
for i in 0..n_paths.log2() as usize {
    qc.h(i); // Hadamard (superposition)
}

// Step 2: Encode regime transitions for each year
for year in 0..n_years {
    // Apply controlled rotations encoding transition probabilities
    // e.g., Boom→Normal with 18% probability = rotation by 18.5 degrees
    qc.cry(0.185 * std::f64::consts::PI, 0, 1);
}

// Step 3: Measure outcomes
let counts = qc.simulate(1000); // 1000 measurement shots
// Extract regime sequence and compute final pension

// Step 4: Repeat, aggregate results
let pension_mean = aggregate(counts);
```

**Advantage:** Simulator is deterministic yet explores all paths via superposition. Exact same result as classical MC but structure enables future quantum speedup.

#### 4. Quantum Hardware Limitations & Challenges

##### **NISQ Era (Now, ~2024–2030)**
- **Decoherence:** Qubits lose quantum state after ~1 microsecond
- **Gate errors:** ~0.1–1% per gate; 100-gate circuit has ~10% failure rate
- **Limited qubits:** 50–500 qubits, mostly noisy
- **No error correction:** Can't run truly long algorithms

**Consequence:** Quantum computers not actually faster than classical for most finance problems *today*.

##### **Solutions in Development**
1. **Error mitigation:** Classical post-processing to reduce noise without full error correction
2. **QAOA/VQE:** Hybrid algorithms that don't require deep circuits
3. **Quantum simulators:** Software (Qiskit, Cirq) simulate small quantum computers; useful for R&D and education

##### **Realistic Timeline for Finance Production Use**
- **2024–2026:** Simulators only (good for research)
- **2027–2028:** NISQ devices competitive for small problems (5–20 asset portfolios)
- **2029–2032:** 1000-qubit devices enable real competitive advantage
- **2033+:** Fault-tolerant quantum computers standard for large-scale optimization

#### 5. Quantum vs. Classical: When to Use Each

| Problem | Classical | Quantum | Winner |
|---|---|---|---|
| **Monte Carlo with <1M samples** | 1 ms | Overhead dominates | Classical (100×) |
| **Monte Carlo with 10M samples** | 100 ms | 1 ms | Quantum (100×) |
| **Portfolio optimization (10 assets)** | 0.1 ms | 10 ms | Classical (100×) |
| **Portfolio optimization (1000 assets)** | 10 s | 100 ms | Quantum (100×) |
| **Derivative pricing (exotic, high-dim)** | 10 s | 100 ms | Quantum (100×) |
| **Machine learning classification** | 10 ms | 100 ms | Classical (10×) |

**Rule of thumb:** Quantum wins when:
1. High-dimensional integration / MC (dimension > 50–100)
2. Polynomial speedup is significant (10–1000×)
3. Classical baseline is already slow (>1 second)

---

### Part IV: Recommended Integration into Life_Optimizer

#### **Immediate (2024–2025): Foundation**
1. Document current innovation (time-life-money integration, regime-switching, Swiss specificity)
2. Create Pareto frontier visualization (multi-objective optimization)
3. Add XAI layer (SHAP-style feature importance)

#### **Short-term (2025–2026): Advanced Methods**
1. **Causal calibration** of regime transitions (SVAR analysis of macro drivers)
2. **Simple RL policy** (Q-learning for adaptive de-risking glide paths)
3. **Quantum circuit simulator** framework (Qiskit Rust bindings or pure Rust VQE)

#### **Medium-term (2027–2029): Cutting-edge**
1. **Distributionally robust optimization** (worst-case regime parameter discovery)
2. **Agent-based model** of labor market + pension system (feedback loops)
3. **Deploy on real quantum hardware** (if Qiskit simulator proves valuable)

#### **Research (2029+): Speculative**
1. **Quantum machine learning** for regime classification
2. **Quantum-enhanced portfolio optimization** with 1000+ assets
3. **Integration with real quantum computing service** (AWS Braket, Azure Quantum)

---

### Conclusion

**Life_optimizer is already innovative:**
- Time-life-money integration (rare, valuable)
- Regime-switching + stress test (solid, modern)
- Swiss domain expertise (niche advantage)

**Frontier methods to adopt:**
- **Pareto visualization** (high ROI, low effort) → immediately actionable
- **Causal inference** (medium ROI, medium effort) → more robust scenarios
- **RL policy learning** (high ROI, high effort) → adaptive recommendations
- **Quantum simulation** (low ROI near-term, high ROI post-2030) → prepare infrastructure

**Most exciting direction:** Combine **causal reasoning** (understand *why* regime shifts occur) + **RL learning** (adapt recommendations based on state) + **Pareto frontiers** (let users choose trade-offs). This would be genuinely state-of-the-art.

---

### References & Resources

#### Academic
- Kahneman, D., & Tversky, A. (1979). "Prospect Theory: An Analysis of Decision under Risk"
- Becker, G. S. (1965). "A Theory of the Allocation of Time"
- Hamilton, J. D. (1989). "A New Approach to the Economic Analysis of Nonstationary Time Series"
- Shapley, L. S. (1953). "A Value for n-Person Games" (SHAP values foundation)
- Rahimian, H., & Mehrotra, S. (2016). "Distributionally Robust Optimization"

#### Quantum Computing
- Nielsen, M. A., & Chuang, I. L. (2010). *Quantum Computation and Quantum Information*
- Dobšíček, M., et al. (2022). "Quantum Amplitude Amplification and Estimation"
- Stamatopoulos, N., et al. (2020). "Option Pricing using Quantum Computers" (IBM Research)

#### Software / Frameworks
- **Quantum:** Qiskit (IBM), Cirq (Google), PennyLane (Xanadu), Silq (ETH Zurich)
- **Causal inference:** DoWhy (Microsoft), CausalImpact (Google), EconML (Microsoft)
- **ML/RL:** TensorFlow, PyTorch, Stable-Baselines3 (RL)
- **Rust quantum:** `qiskit-rust`, `ndarray`, `burn` (deep learning)

---

*Document version: 1.0 | Last updated: 2026-08-15*

---

## Chapter 4: Economic regimes and stress testing

> Canonical text, moved here from `documents/ECONOMIC_SCENARIOS.md`. Every table, proof and caveat is retained.
> Section numbers restart at 1 inside the chapter, so "§2" means this chapter's §2.

### Overview

This document describes three extensions to the base Monte Carlo model that add realistic economic dynamics:

1. **Regime-switching model** — Economy moves between four states (Boom / Normal / Recession / Stagflation) via Markov chain, creating clustered bad years rather than independent annual draws.

2. **Sequence-of-returns stress test** — Forces worst-case timing: a crisis hitting 2 years before and 1 year after retirement, when portfolio shocks are most damaging to lifetime pension.

3. **Extended work-life horizon** — Deferred retirement to age 70 with correct contribution scaling and BVG conversion-rate growth, enabling longer accumulation and higher annuity conversion.

---

### 1. Regime-Switching Markov Model

#### 1.1 Mathematical Formulation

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

#### 1.2 Regime Definitions & Calibration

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

#### 1.3 Transition Matrix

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

#### 1.4 Units: real and nominal, stated once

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

### 2. Connection to Household Constraints

#### 2.1 Budget Constraint Impact

Economic regimes directly affect household feasibility through capital returns:

$$c_t = (1 - \tau(I_t)) I_t + y_t - r_t - p_t$$

where $y_t$ includes **pension/investment withdrawals**, which depend on capital accumulated under regime-specific returns. A recession-heavy path reduces $y_t$ in later periods, constraining $c_t$ unless $I_t$ is adjusted (staying in workforce longer, increasing $\theta_t$).

#### 2.2 Pension Adequacy Constraint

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

#### 2.3 Work-Time Allocation

If a recession threatens to violate constraint 4 (consumption adequacy $c_t \geq R_t$) or constraint 5 (pension adequacy), the household can:
- Increase work intensity: $h_t^{\text{work}} = \theta_t H_{\text{full}}$ with higher $\theta_t$
- Defer retirement: extend $T$ to allow more accumulation years
- Reduce discretionary outflows: lower $p_t$ (savings rate)

The regime-switching model quantifies how economic timing constrains these trade-offs.

---

### 3. Sequence-of-Returns Stress Test

#### 3.1 Problem Statement

The **sequence-of-returns risk** is the volatility in timing of returns relative to cash flows. Mathematically:

Two portfolios with **identical average real return** $\bar{r}$ but different year-to-year sequences can have vastly different ending values due to:

$$K_T = K_0 \prod_{t=0}^{T-1} (1 + R_t) + \sum_{s=0}^{T-1} S_s \prod_{t=s+1}^{T-1} (1 + R_t)$$

where $S_t$ is net savings in year $t$. A recession just after retirement reduces $R_t$ when $S_t$ is most negative (i.e., when withdrawing to fund $c_t$).

#### 3.2 Stress Test Design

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

#### 3.3 Historical Justification

Stress-test scenarios align with observed worst-case sequences:
- **2008 crisis**: Market peaked July 2007, crashed Sept 2008, bottomed March 2009 — exactly the T-2/T-1/T pattern.
- **Early retirement risk**: Retirees who retired in 2007 faced reduced pension + market crash simultaneously.

---

### 4. Extended Retirement Horizon (to Age 70)

Working beyond age 65 to age 70 creates two benefits and one constraint:

#### 4.1 Longer Accumulation

Extended work period increases:
- **Contribution years**: 5 additional years of retirement savings ($\theta_t = 1$ or partial).
- **Compounding horizon**: Each additional year of returns compounds on a larger base.

Work-time constraint becomes:
$$l_t + f_t + h_t^{\text{work}} + h_t^{\text{sleep}} + h_t^{\text{other}} = 168$$

with $h_t^{\text{work}} = \theta_t H_{\text{full}}$ where $\theta_t \in [0, 1]$ for each $t \in [65, 70]$.

#### 4.2 Conversion Rate Bonus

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

#### 4.3 Trade-off: Leisure and Health

Extending work reduces leisure and family time:
$$\Delta l_t = -\theta_t H_{\text{full}} + \text{early retirement}_t$$

The utility cost enters the objective function (MATHEMATICS.md):

$$u(c_t, l_t, f_t, h_t, s_t; z_t)$$

Optimal retirement age balances:
- **Pension adequacy gain** from 5 more accumulation years + higher conversion rate
- **Leisure cost** from continued work and reduced $l_t, f_t$
- **Health risk** (not formally modeled, but empirically: health cost accelerates after 65–70)

---

### 5. Output Interpretation & Quantitative Mitigation

#### 5.1 Three Key Output Sections

Running the simulator generates:

##### 1. **Regime-Switching Model Output**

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

##### 2. **Stress Test: Recession at Retirement**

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

##### 3. **Mitigation Strategies**

Quantified impact of protective measures:

#### 5.2 Quantitative De-Risking Examples

##### Strategy 1: **Glide Path to Bonds (5 years before retirement)**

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

##### Strategy 2: **Cash Buffer (2 years of expenses)**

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

##### Strategy 3: **Flexible Retirement Timing**

If stress test triggers, delay retirement by 2 years:

$$\text{Deferred path}: K_{T+2} = K_T (1 + R_T)(1 + R_{T+1}) + 2 \times \text{contributions}$$

Even with recession at T, two more working years + recovery usually allows:

- **Additional accumulation**: CHF 40–60k (2 years × salary contribution)
- **Recovery compounding**: ~+6% (year T+2 and T+3 assumed return to Normal)
- **Higher conversion rate**: +0.4% (age 67 vs. 65)

**Result**: Pension boost = +12–18%, which recovers roughly two thirds to nine tenths of a
19% stress loss — most of it, not all of it. "Fully offsetting" was the earlier claim and it
was arithmetic that did not add up: +12% against −19% is still −9%.

##### Strategy 4: **Staggered Pillar 3a Withdrawals**

Instead of lump-sum conversion at T, spread withdrawals over 3–5 years post-retirement:

$$P_t^{\text{staged}} = \frac{K_T}{5} \times \text{conv.rate} + AHV + \text{prior-year Pillar 3a}$$

Advantage: Market recovers during withdrawal period; reduces forced selling at market bottom.

**Estimated improvement**: +4–8% pension resilience in stress scenarios.

---

### 6. Why This Matters for Working to Age 70

#### 6.1 Extended Exposure vs. Extended Accumulation

Working 35 years (age 35→70) vs. 30 years (35→65):
- **More good years**: 5 extra compounding years in normal/boom regimes → +20–30% capital
- **More exposure**: 5 extra years facing recession risk → about **half** an additional
  recession expected (5 years × an 18% recession frequency ÷ a 2-year mean duration), and
  roughly a one-in-three chance of at least one starting. The earlier text said "~1
  additional recession", which doubles the hazard.

Regime-switching + stress test quantifies whether the accumulation gain outweighs tail risk.

#### 6.2 Conversion Rate Offset

The BVG conversion-rate gain (+1.0 percentage point, 65→70 on the default schedule)
partially hedges sequence-of-returns risk:
- Static model: loss from early retirement plus a crisis at the retirement date = 25–30%
- With the deferred conversion rate: loss = 18–23% — the offset saves 7 percentage points

The offset is a real hedge but a partial one: it is smaller than the shock it is hedging,
and it is a *rate* applied to a capital that the same crisis has already reduced.

#### 6.3 Mitigation Toolkit

At age 70 (vs. 65), you have additional flexibility:
- **More years to recover**: If crisis hits at 68, you have 2+ years of working income to replenish
- **Flexible working**: Can reduce $\theta_t$ gradually (move from full-time to part-time) rather than stopping abruptly
- **Staggered withdrawals**: Easier to avoid forced selling into down markets

---

### Usage Examples

The regime-switching model and the forced-crisis stress test run inside the `pension` and
`optimize` commands and print their own sections; there is no separate flag for them.

```powershell
# Optimise the work percentage, then the regime-switching and stress results
.\life-optimizer.exe optimize --salary 100000 --age 35 --married true --retirement-age 70 --life-expectancy 90 --pillar3a 7056

# Pension-only deep dive, working to 70. --retirement-needs is required: the adequacy
# verdict depends on it and the tool refuses to invent a figure.
.\life-optimizer.exe pension --salary 100000 --age 35 --work-pct 1.0 --retirement-age 70 --life-expectancy 90 --pillar3a 7056 --retirement-needs 4000

# The stress test at 60: the pension command prints the marked-to-market median and the
# forced-crisis comparison. The glide path and cash-buffer strategies of §5.2 are priced
# by the scenario analysis in this chapter, not by a command-line flag.
.\life-optimizer.exe pension --salary 100000 --age 60 --retirement-needs 4000 --retirement-age 65
```

---

## Chapter 5: Early retirement as an optimisation problem

> Canonical text, moved here from `documents/EARLY_RETIREMENT.md`. Every table, proof and caveat is retained.
> Section numbers restart at 1 inside the chapter, so "§2" means this chapter's §2.

*Code in `src/early_retirement.rs` and `src/simplex.rs`. Companion to
`PENSION_OPTIMIZATION.md`, which projects a plan, and to `monte_carlo.rs`, which
simulates one.*

---

### 1. What changes from projecting to optimising

`PENSION_OPTIMIZATION.md` answers: *given* a retirement age and a work percentage, what
pension results, and is it adequate? That is a projection with a check at the end, and it
leaves the two decisions that matter most — when to stop, and how to take the money out —
to the reader.

This document answers the decisions:

1. **When** to retire, priced in both pillars and against the consumption the person has
   declared.
2. **How** to take the capital out, because in a progressive system the *timing* of a
   withdrawal moves the tax on it by more than a year of contributions does.
3. **How much is enough** — the smallest accumulation that funds the declared consumption,
   rather than the largest that feels safe.

Point 3 is the one the request names, and it needs saying plainly: **over-saving is a
cost, not a safety margin.** A model that only asked "will it last?" would report
"yes, comfortably" for every plan that saved too much, and would therefore never find the
optimum. So the objective charges for the money that was never consumed.

---

### 2. The model

#### 2.1 Inputs

| Group | What is specified |
| --- | --- |
| Income | Full-time salary, and the employment fraction actually worked |
| Family | Married or single, children, and per the tax schedule |
| Consumption | A **profile**, not a number: the mandatory floor and the lifestyle target come from the existing `ConsumptionTiers` in `consumption.rs`, so there is exactly one definition of "needed" in the repository |
| Accumulation | Existing BVG and Pillar 3a capital, taxable savings, AHV contribution years already accrued |
| Clock | Current age, life expectancy, and the retirement age under consideration |
| Law | The statutory parameters of §4, each with a provenance |

#### 2.2 Entitlements

**Pillar 1 (AHV).** The pension scales with the contribution record up to the full number
of years and then with the early-draw reduction:

```
record   = min(1, (accrued + work_fraction · years_to_retirement) / 44)
draw_age = max(retirement_age, 63)                  AHV cannot start before completed 63
early    = min(reference_age − draw_age, 2) · 6.8% · (1 − 0.40 if low income)
AHV      = max_annual(family) · record · (1 − early)
```

Both terms matter and leaving either out understates the price of retiring early. A
60-year-old has five fewer contributing years *and* the full 13.6% actuarial cut. **AHVG
Art. 40a Abs. 3 cuts that reduction by 40% where the average annual income is below twice
the minimum annual pension** — CHF 32,760 on the 2026 figures — turning 6.8% a year into
4.08%. The relief is applied, not just noted: the household's insured income at retirement
stands in for the career average, which is a declared proxy because the model does not
observe the career. It is visible in `Entitlements::ahv_low_income_relief_applied`.

**Pillar 2 (BVG), in two tiers.** Contributions accrue at the statutory age-banded rates
(7/10/15/18% by age band) on insured salary, credited at the **minimum** interest rate, and
the capital is tracked in two parts:

```
mandatory  = clamp(min(salary · work_fraction, 90 720) − 26 460, 0, 64 260)
extra      = max(salary · work_fraction − 90 720, 0)
capital    = Σ both tiers · (1 + 1.25%) + insured · rate(age)
annuity    = max(capital · applied_rate(age), mandatory_capital · statutory_rate(age))
```

with `applied_rate(age)` and `statutory_rate(age)` both carrying the early-draw reduction or
deferral increment for that age. The split is not bookkeeping: the statutory minimum interest,
the 6.8% conversion rate and the age bands protect the **mandatory** (Obligatorium) part only;
capital on salary above the CHF 90,720 upper limit is **extra-mandatory**
(Überobligatorium) and follows the fund's own regulations. A plan that applied 6.8% to a
CHF 200,000 salary would be claiming a guarantee the law does not give.

**The conversion rate is a floor plus a shadow calculation.** `applied_rate` defaults to the
statutory 6.8% and is injectable; the average rate Swiss funds actually apply is 5.22%
(§4.3). Rates *below* 6.8% on the whole assets are lawful because the fund must compare the
annuity it would pay against the statutory minimum on the mandatory capital and pay the
higher — the `max` above. That is why a 5.22% aggregate and a 6.8% floor coexist, and why
the model reports both `bvg_applied_rate` and `bvg_shadow_annuity` rather than one blended
number.

**Pillar 3a.** Accumulates at the ceiling (CHF 7,258 for 2026) at the same minimum rate. It
may be drawn **from age 60**, five years before the reference age, and the person does not
have to stop working (BVV 3 Art. 3 Abs. 1) — so between 60 and 63 the third pillar and
taxable savings are the only capital legally available.

**The bridge.** The years between retirement and the AHV reference age have no AHV in them.
That gap is why early retirement is expensive, and it is the thing a single "annual
retirement income" figure hides. It carries a second charge that the earlier version of the
model computed but never deducted: a non-employed person **owes AHV contributions until the
reference age** (AHVG Art. 3 Abs. 1bis, Art. 10), a table amount between CHF 530 and
CHF 26,500 assessed on wealth and rental income (AHVV Art. 28). The model charges the
statutory minimum by default — so the bridge is a **lower bound** — and reports the range.

#### 2.3 The withdrawal problem, which is where the money is

Given a capital `W` to draw over `H` years, with committed base income `b_t` in year `t`
(AHV plus any annuity bought), choose withdrawals to minimise total tax.

The tax schedule is **banded**: an allowance, then bands of constant marginal rate. That
makes the problem a **linear program**. One variable per (year, band) pair:

```
minimise    Σ_t Σ_b  m_b · y[t][b]                    total tax
subject to  Σ_b y[t][b] ≤ available(t, b)  for all t   residual room in that band
            Σ_t Σ_b y[t][b] = W                        the whole capital is placed
            y ≥ 0
```

where `m_b` is band `b`'s marginal rate and `available(t,b)` is how much of band `b` year
`t` still has free once its base income `b_t` has filled the bands beneath it.

**Why residual capacity rather than a "fund at least the base" constraint.** That
constraint has a negative right-hand side, and `src/simplex.rs` refuses those — correctly,
because negating such a row to make it acceptable silently flips the meaning of its dual.
Measuring each band's *remaining* room encodes the same requirement with non-negative
numbers.

**Why no bottom-up ordering constraints.** They look necessary and are not. The bands'
rates increase, so any solution that used an expensive band while a cheaper one still had
room is strictly improvable and cannot be optimal. Adding them anyway was a real bug: once
the base income fills the cheap bands their residual capacity is zero, and an ordering
constraint then forces every higher band to zero as well — making the problem infeasible
for *any* capital at all.

#### 2.4 The dual is the answer

The LP's single coupling constraint is "place the whole capital". Its **dual is the
marginal tax rate of the next franc withdrawn**, and the KKT conditions say:

> At the optimum, no year offers a cheaper next franc than the multiplier, and at least one
> year offers exactly that rate.

That is the precise form of the rule of thumb the whole exercise is about: *spread the
withdrawal until the next franc costs the same wherever it goes, and no further.* It also
gives the closed form: a capital is spread over `ceil(W / cheap_room)` years.

**The obvious statement of this is wrong, and the test suite proves it.** Asserting that
every year receiving a withdrawal sits at the same marginal rate fails, because a year can
stop exactly on a band boundary and report the band above it. The correct assertion is
complementary slackness, and that is what the test checks — after the naive version failed.

#### 2.5 The constraints the tax code is not

Three rules bound a withdrawal schedule without being part of its cost, and leaving them out
makes the optimisation recommend plans no fund would execute.

1. **At most three second-pillar steps** (BVG Art. 13a Abs. 2). This is a *cardinality*
   constraint on the support of the solution, so the feasible set stops being convex and the
   problem stops being a linear program. Making it one by adding a binary variable per year
   would be a mixed-integer program, which `src/simplex.rs` does not solve and does not
   pretend to. The answer is nevertheless exact: the marginal cost of the next franc in a
   year is `T′(base + x)`, which is nondecreasing in the committed income `base`, so the
   optimal support is the `max_steps` years with the **lowest** committed income and
   water-filling over exactly those years is optimal. `optimise_withdrawal_steps` implements
   that, and `a_step_capped_plan_matches_a_brute_force_search` checks it against an
   exhaustive search over every permitted support.
2. **Same-year aggregation.** Every capital benefit paid in the same year is taxed on its
   sum — second and third pillar together, and across spouses (DBG Art. 38, StHG
   Art. 11 Abs. 3). Since the tariff is progressive, taxing the same money pillar by pillar
   understates the bill, and `TaxTreatment::capital_benefit_tax` is the aggregating function.
   The separate tariff, not the ordinary one, is applied to the sum; the two are different
   taxes and the model keeps them apart.
3. **The 3a window opens before the 2nd pillar.** Third-pillar capital may be drawn from 60
   even in employment (BVV 3 Art. 3 Abs. 1), second-pillar capital from 63 as of right
   (BVG Art. 13 Abs. 2). Between 60 and 63 the third pillar and taxable savings are the only
   capital legally available, which is exactly the window the bridge calculation is about.

**One simplification is stated rather than hidden.** The model has a single pot and no cash
bucket, so the step cap is applied to the *discretionary* spread and not to the consumption
floor: in life, a plan that needs twenty years of spending takes one lump sum and spends it
down, which is one benefit event and not twenty. Applying the cap to the floor as well would
make every ordinary plan infeasible, and would be a statement about the model's accounting
rather than about the law.

---

### 3. Three independent routes, and why three

| Route | What it is |
| --- | --- |
| **Simplex** | The tableau solver in `src/simplex.rs`, two-phase, **Bland's rule** |
| **Greedy** | Fill the cheapest band in whichever year has room, band by band |
| **KKT** | Complementary slackness, checked against the LP's dual |

They are separate implementations on purpose. Two implementations that share code cannot
check each other, and a solver that agrees only with itself proves nothing. The tests
assert that simplex and the greedy fill produce the **same tax** on the same instances.

Bland's rule is chosen over Dantzig's deliberately: slower, and it cannot cycle. A solver
that returns a wrong optimum because it looped is worse than one that takes more
iterations. The test for it is **Beale's classic cycling example**, with a known optimum.

---

### 4. The Swiss parameters, and which of them are actually law

Every parameter carries a provenance, and `provenance_table()` prints them together.

| Parameter | Value | Status |
| --- | ---: | --- |
| AHV maximum, single | CHF 32,760/yr | **Sourced** — 13 × CHF 2,520 |
| AHV maximum, couple | CHF 49,140/yr | **Sourced** — 13 × CHF 3,780 |
| AHV minimum, single | CHF 16,380/yr | **Sourced** — 13 × CHF 1,260 |
| AHV reference age | 65 | **Sourced** — AHVG Art. 21 |
| AHV earliest draw | 63 | **Sourced** — AHVG Art. 40 |
| AHV early reduction | 6.8%/yr, max 13.6% | **Sourced** — AHVV Art. 56bis |
| AHV low-income relief on that reduction | 40% below 2 × minimum pension | **Sourced** — AHVG Art. 40a Abs. 3 |
| AHV full contribution years | 44 | **Sourced** — AHVG Art. 29 |
| **Umwandlungssatz (statutory floor)** | **6.8%** | **Sourced** — BVG Art. 14 Abs. 2 |
| BVG reference age / earliest draw | 65 / 63 | **Sourced** — BVG Art. 13 |
| Coordination deduction / entry threshold | 26,460 / 22,680 | **Sourced** — BVG Art. 8, BVV 2 Art. 5 |
| BVG upper limit (Obligatorium) | CHF 90,720 | **Sourced** — BVG Art. 8 Abs. 1 |
| BVG minimum interest | 1.25% | **Sourced** — BVV 2 Art. 12 lit. k |
| BVG savings credits | 7/10/15/18% | **Sourced** — BVG Art. 16 |
| Pillar 2 withdrawal steps | 3 | **Sourced** — BVG Art. 13a Abs. 2 |
| Pillar 3a ceiling | CHF 7,258 | **Sourced** — BVV 3 Art. 7 |
| Pillar 3a earliest draw | 60 | **Sourced** — BVV 3 Art. 3 Abs. 1 |
| Non-employed AHV contribution | CHF 530–26,500 | **Sourced** — AHVG Art. 10 |
| **BVG applied conversion rate** | 6.8% default; 5.22% aggregate | **VARIES — fund** |
| **Conversion-rate deferral increment** | +0.20 pp/yr *declared* | **VARIES — fund** |
| **BVG early-withdrawal reduction** | *declared* | **VARIES — no statutory schedule** |
| **Capital-withdrawal tax bands** | *declared* | **VARIES — cantonal** |

#### 4.1 Three figures the research corrected

**(i) The AHV annual maxima are 13 monthly payments, not 12.** AHVG Art. 34ter introduced a
thirteenth old-age pension from 2026. Using the pre-2026 annual figures would understate a
funded plan by a full month of pension per year.

**(ii) The statutory BVG early draw is completed age 63, not 58.** BVG Art. 13 Abs. 2, as
amended by AHV 21. Funds *may* permit retirement from 58 under BVV 2 Art. 1i, but that is a
plan feature and not a right. The first version of this model defaulted to 58 and so made
early retirement look more available than the statute does.

**(iii) The conversion rate stands at 6.8% because the reform was rejected.** The attempt to
lower it to 6.0% failed in the referendum of **22 September 2024** by 1,655,513 votes to
810,569 — **32.9% in favour, 67.1% against**. A model that assumed the lower rate would have
been modelling a law that does not exist.

#### 4.2 The two parameters that are *not* law, and why that is the finding

**The early-withdrawal reduction of the conversion rate has no statutory schedule.** It is a
reglementary benefit each fund writes into its own regulations. Two published funds differ by
roughly a **factor of two** per year of early draw — about 4.3% a year relative in the
mandatory part of one, about 2.3% in another. There is no number to source here. A single
figure would be an invention with a citation-shaped hole where the caveat should be, which is
why the field is injectable and the table says **varies**.

**The capital-withdrawal tax depends on the canton of domicile.** The federal share is one
fifth of the ordinary tariff (DBG Art. 38), but the cantonal tariff runs from a flat **2%**
(Zurich, Thurgau) to a progressive scale reaching about **6%** (Geneva). The default bands
are a declared stand-in in that shape.

**One rule that makes the optimisation possible, and one that constrains it.** A capital
benefit is taxed **separately** from ordinary income, as a full annual tax in the year of
receipt (DBG Art. 38, StHG Art. 11 Abs. 3) — so splitting a withdrawal across years lowers
the rate. But **all capital benefits paid in the same year are aggregated**, including
second and third pillar together and across spouses; and second-pillar capital may be drawn
in **at most three steps** (BVG Art. 13a Abs. 2). Both constraints belong in a plan the model
recommends, and neither is optional.

#### 4.3 The 6.8% is a floor almost nobody receives, and that matters for the plan

The statutory minimum conversion rate is **6.8%**, but the federal supervisory commission's
own aggregate — 1,257 funds, CHF 1,352 bn — puts the **average rate actually applied at
5.22%**, against 5.17% planned five years ahead. Rates *below* the legal minimum on the whole
retirement assets are lawful, because the guaranteed minimum pension is protected by the
shadow calculation: the fund must compare the resulting annuity against the statutory minimum
and pay the higher.

This is the single largest gap between a legally correct projection and a useful one. A plan
priced at 6.8% would overstate the annuity from a given capital by roughly a quarter, and the
overstatement would land precisely on the decision this model exists to inform — whether the
pot is big enough. The parameter is therefore injectable, the default is the statutory floor
because that is what the law guarantees, and **any plan built on the default should say so**.
Reading the conversion rate from the fund's own statement is worth more here than any other
single input.

**Two timing rules that bound an early-retirement plan.** Third-pillar capital may ordinarily
be drawn **five years before the reference age** — age 60 — and the person does **not** have
to stop working (BVV 3 Art. 3 Abs. 1). Second-pillar capital may be drawn in at most three
steps (BVG Art. 13a Abs. 2), and the statutory early-draw age is 63 (BVG Art. 13 Abs. 2),
with funds permitted to go to 58 (BVV 2 Art. 1i). Between 60 and 63, then, the only capital
legally available is the third pillar and taxable savings — which is exactly the window the
bridge calculation is about.

---

### 5. Risk, made explicit rather than summarised

A 10,000-path Monte Carlo over real returns and longevity, seeded so that two strategies are
compared against **the same paths**. The reported measures, per strategy:

| Measure | What it answers |
| --- | --- |
| `probability_of_shortfall` | How often the money ran out before the end of life |
| `expected_shortfall` | How bad it was when it did — the mean gap, not just the frequency |
| `mean_terminal_wealth` | **The over-saving measure.** A large number is a cost |
| `p10 / median / p90 terminal wealth` | The spread, so a single mean cannot hide a fat tail |
| `mean_lifetime_tax` | What the timing of the withdrawals cost |

**One return draw per path, not one per year.** Averaging annual draws would shrink the
variance toward zero as the horizon grew, making a long retirement look *safer* than a short
one. The horizon has to enter as longevity risk, which is what it actually is.

**The trade-off the model exists to expose.** Annuitising more of the capital removes
sequence and longevity risk from that part of the pot, and it also leaves less unconsumed
wealth. Both halves are asserted in the tests: the shortfall probability must not rise, and
the terminal wealth must not rise either. A model in which annuitising reduced risk *and*
left more money behind would not have a trade-off in it at all.

---

### 6. The normative question, which this model prices and does not answer

> *A highly educated worker was educated at public expense and earns more, so they should
> also contribute more.*

The model's answer is that this is **two claims, and only the first is a calculation**.

**The calculable part.** Under the ordinary progressive schedule, a high earner's lifetime
income tax already exceeds what the state spent on their education by a large multiple. The
test fixture computes it and the code reports `tax_multiple_of_state_cost`. So the argument
cannot be "the educated pay nothing back" — they pay back several times over. The open
question is whether that multiple is the *right* multiple.

**The part that is not a calculation.** `ContributionPrinciple` has four variants, each a
defensible distributive principle, and the model prices all four and **ranks none**:

| Principle | What it says | What the ledger shows |
| --- | --- | --- |
| `AbilityToPay` | Contribute in proportion to income — what the existing tax does | Surcharge zero; the multiple is already several times over |
| `EducationCostRecovery` | Recover the state's outlay, as a surcharge | A definite annual figure, and regressive across careers of different length |
| `BenefitReceived` | Contribute in proportion to the earnings premium | Proportional to income, so formally similar to the first |
| `Flat` | Everyone contributes the same | Its share of income **falls** as income rises |

That last row is the mechanical fact that makes the flat principle contestable, and the
model reports it rather than burying it: a flat charge is a smaller share of a high income,
which is what "regressive in effect" means. The test suite asserts it.

**A model that baked in one of these would be presenting an argument as a calculation.** So
the principle is a declared input, the report prints all four ledgers side by side, and the
choice is left where it belongs.

---

### 7. What is not established

1. **No return forecast.** The Monte Carlo uses a declared lognormal in real terms with a
   volatility the caller supplies; it is not fitted and not a market view. `economic_regimes.rs`
   holds the regime-switching model and is deliberately *not* used here, because mixing a
   richer return model into this question would make the strategy comparison depend on a
   market view rather than on the withdrawal decision.
2. **Longevity is a simple spread** around life expectancy, clipped to the horizon. Declared.
3. **The fund's own regulations are not modelled.** The conversion rate by retirement age,
   any early-withdrawal reduction, and the crediting rate all come from the fund's
   `Vorsorgereglement`. The model takes them as parameters; it cannot derive them, and §4.2
   says so.
4. **Cantonal tax detail is a declared shape**, not a canton's published tariff. The mode is
   built to take the real bands.
5. **The bridge-year AHV contributions are charged at the statutory minimum**, not at the
   amount a wealthier household would owe, because AHVG Art. 10 is a table assessed on wealth
   and rental income the model does not observe. The charge is therefore a **lower bound**,
   and the range (CHF 530 to CHF 26,500 a year) is reported beside it. The AHVG Art. 40a
   Abs. 3 relief *is* applied, but against a declared proxy for the career average income
   (the insured income at retirement), because the career itself is not observed.
6. **`terminal_wealth_weight` is a preference and has no right value.** The convention is
   stated once and tested in both directions: the objective is
   `consumption + w · terminal_wealth`, so `w = 1` is indifference between consuming a franc
   and leaving it, `w = 0` makes the terminal pot worthless, and **raising `w` raises the
   value of leaving money and therefore lowers the penalty on over-saving**. The penalty is
   `(1 − w) · W` and it is what makes "a large terminal pot is a cost" a statement about a
   function rather than a slogan. The mean terminal wealth is the statistic to read as that
   cost, the median is the robust version of it, and the earlier pairing of a 0–10 score with
   a `72/100` label in the companion document was a scale error now corrected.
7. **No claim that early retirement is optimal for anyone in particular.** The model finds the
   optimum *given* the declared consumption profile and preferences. Change the profile and
   the answer changes, which is the point rather than a defect.

#### 7.1 What this revision corrected

The statutory and algebraic changes, each of which moved a number:

| # | What was wrong | What it is now |
|---|---|---|
| 1 | The AHVG Art. 10 bridge contributions were computed as a range and **not charged**, so every bridge was cheaper than the plan the person pays for | Charged at the statutory minimum, deducted from the bridge income in the withdrawal plan and in the shortfall test, with the range still reported |
| 2 | The AHVG Art. 40a Abs. 3 low-income relief was **stated but not applied** | Applied, against a declared proxy for the career average income, and flagged on the entitlement |
| 3 | The second pillar was **one tier**, so the statutory 6.8% was applied to salary far above the mandatory ceiling | Split into mandatory and extra-mandatory capital; the annuity is `max(capital · applied, mandatory · 6.8%)`, which is the shadow calculation |
| 4 | The applied conversion rate was **not injectable as a separate parameter** from the statutory floor | Separate `bvg_applied_conversion_rate`, defaulting to the floor, with the 5.22% aggregate reported in §4.3 |
| 5 | Part-time contributions were multiplied by the employment fraction **twice** | Once, on the insured salary |
| 6 | The deferral schedule was a **hard-coded table** | `base + increment · (age − 65)` with the increment a declared parameter, shared with the regime model |
| 7 | BVG Art. 13a Abs. 2's **three-step cap** was described and not modelled | Modelled as a cardinality constraint solved exactly (`optimise_withdrawal_steps`), checked against brute force |
| 8 | Same-year **aggregation** of capital benefits across pillars and spouses was not applied | `TaxTreatment::capital_benefit_tax` aggregates the sum; the separate tariff is applied to it |
| 9 | `terminal_wealth_weight`'s **sign** was described in prose only | `Preferences::objective`, `over_saving_penalty` and `marginal_value_of_terminal_wealth` state it, and the test asserts that a higher weight is a *reward* |

The one thing that remains an assumption rather than a calculation is item 5's *amount*: the
statute's table depends on wealth, and the model charges its floor.

---

### 8. Reproduction

```sh
cargo test --test early_retirement     # the age matrix and the contract, 33 integration tests
cargo test --lib simplex               # the solver, including Beale's cycling example
cargo test --lib early_retirement      # the internals: the allocation, the ledger, the shadow tests

# The plan, the allocation, the risk sweep and the four ledgers. Pass your own fund's
# figures: --conversion-rate is the one that matters most.
cargo run -- early-retirement --salary 120000 --age 45 --married true \
  --conversion-rate 0.052 --early-reduction 0.002 --annuity-share 1.0 \
  --retirement-age 63 --paths 10000 --export out/early-retirement

python tools/plot_early_retirement.py out/early-retirement \
  --out figures/early-retirement-1-risk.png
```

The mode prints, in order: the parameters and their provenance; the entitlements with the
bridge years called out; the allocation the LP chooses, checked against the water-filling
solution; the risk sweep across retirement ages; the smallest extra capital that funds the
consumption to a declared confidence; and the four education ledgers together. The figure
refuses to draw unless its three consistency checks pass, one of which is the claim that
retiring later cannot raise the shortfall probability.

### 9. What the figures show, and one inconsistency found while drawing them

`figures/early-retirement-1-risk.png` plots the shortfall probability, the median
unconsumed wealth at death, and the total capital, all against the retirement age.

The first version of that figure showed unconsumed wealth in the **millions** while the
terminal table showed tens of thousands. The cause was a real defect rather than a plotting
error: the table printed the **median** and the CSV exported the **mean**, under one name.
The mean is dominated by the lucky paths, where a fixed real withdrawal compounds for
decades and leaves a fortune, so it is a statement about the right tail of the return draw
rather than about a retirement. The export was changed to the median, and the check that
would have caught it is now in the plotting script's own consistency tests.

---

## What this track is not

It is not a forecast. Every quantitative chapter in it is a model on declared
parameters, and each chapter's own "what is not established" section is the list of
what it uses and does not know. Consolidation moved those sections; it did not shorten
them. The shared vocabulary and epistemic labels are in
[`FOUNDATIONS.md`](FOUNDATIONS.md); the map back to the original files is in
[`../documents/INDEX.md`](../documents/INDEX.md).
