# Investor Audit of the ECON 499R AI-and-Renewables Study

Dec 2, 2026 · @Shunji

## Bottom line for an investor

**The numbers are computed correctly, and the headline replication result is legitimate. But the study cannot tell an investor whether the AI boom raises U.S. renewables.** Its design throws away the national effect. Its AI measures don't track where AI draws power. Its data also end before most AI-driven projects could connect to the grid.

| Question | Audit answer |
| --- | --- |
| Are the datasets transcribed correctly? | Yes. All 557 non-suppressed state-year data-center job cells match the raw BLS files. Six generation spot checks also match the raw EIA file, and each cited estimate traces to a row of `paper_numbers.md`. |
| Is the failed Fang et al. replication legitimate? | Yes. Their +0.053 needs both no year effects and the old EIA accounting. The accounting change explains 61% of the move to a negative estimate. |
| Does the study show AI is not raising renewables? | No. It shows that **high-AI states did not add more renewables than low-AI states** through 2024. A national effect is invisible to it. It cannot detect wind and solar effects smaller than about a 2.5-fold rise in a Virginia-sized state. |
| Most serious flaws found | (1) A 2022 classification break in the data-center jobs series. (2) Jobs are counted at office counties, not at server campuses. (3) The primary tests drop 17 jurisdictions, including Oregon, Washington and Wyoming. (4) Fang's outcome is mostly wood and biofuels. |
| What would change the verdict | Data on corporate power contracts by project, the grid-connection queue as an outcome, campus-level AI power, and outcomes through 2027–2030. |

Read the result as **"not detectable with this design yet"**, not "no effect". Outside evidence points both ways. Big Tech now signs about half of global corporate clean-power contracts, while gas capacity in grid queues nearly doubled in 2025.

## Quick answers to the follow-up questions

**Did we use AI jobs or data-center jobs?** Both, in different stages. Your Stanford AI Index postings drive the headline Fang result; data-center jobs came in with the Zhang test.

| Stage | AI measure | Source |
| --- | --- | --- |
| Fang test: the replication ladder, +0.0531 down to −0.0479 | AI job postings | Stanford AI Index (Burning Glass, then Lightcast) |
| Zhang test, H1–H3 (Nov 2–9) | Private data-center jobs per 1,000 workers | BLS QCEW, NAICS 518210; the methods memo's U.S. stand-in for Zhang's robot density |
| Pre-registered primary tests P1–P3 (prompt 11) | AI power index A7, built from jobs and commercial electricity | The project's own index, with postings run beside it |

**Does the choice make a big difference?** It moves the point estimate, not the conclusion. Same outcome (total renewable use), same design (AI a year earlier, year effects, errors grouped by state):

| AI measure | Estimate | p | N |
| --- | --- | --- | --- |
| AI job postings (Stanford AI Index) | −0.0496 | 0.094 | 306 |
| Data-center jobs | −0.0259 | 0.664 | 357 |
| AI power index | +0.0340 | 0.154 | 357 |

On wind and solar with all controls, postings give −0.1202 (p 0.281) and the power index +0.0122 (p 0.919). The one postings result that clears the multiple-testing bar (−0.0903, q 0.037) fails the timing test: next year's postings give −0.1108.

**Can we just adjust the EIA data back?** The project already did. Rebuilding EIA's old accounting year by year gives +0.0137 (p 0.500) for Fang's column 6, against their +0.0531. That closes 61% of the gap to the June 2023 data but does not bring back a significant positive. The cleaner fix for an investor is to skip SEDS energy units and use wind and solar generation in MWh, which the accounting change never touched; P1 already does.

**Were any results significant for particular states?** A few. One exploratory by-fuel row passes both rules (AI postings and wind generation, negative), and AI tracks commercial electricity use in Virginia, Texas and Georgia. No main test passes both rules (details under "Modeling and timing flaws").

**Is a state fixed-effects panel a flaw?** No. It is the right starting point, but on its own it is too weak for this question (also under "Modeling and timing flaws").

**Have renewables grown, and what about batteries?** Yes, fast, nationally. U.S. solar additions went from 11.3 GW in 2022 to 31.2 GW in 2024 and 29.7 GW in 2025. Batteries went from 4.3 GW to 16.4 GW, while wind fell from 9.5 GW to 6.3 GW (EIA-860M, September 2026, units now operating). Batteries store power rather than generate it, and most are paired with solar. The project never used batteries as an outcome. Because this growth hit nearly every state at once, the year effects absorb it, so the study cannot link it to AI either way. Battery and by-fuel tests are in the Claude Code prompt below.

## Scope

I audited the final v1.0 project (tag `v1.0-final`) as an outside reviewer would. I re-ran nothing from the project's models; every new number below comes from descriptive checks on the project's own raw files.

- **Transcription:** compared the panel's data-center job counts with the 12 raw BLS QCEW files (2014–2025), and six generation cells with EIA's 2025 Final state file.
- **Validity:** traced the jobs measure to county level, checked the job-postings series by vendor and report edition, and measured the SEDS outcome's fuel mix.
- **Design:** measured how much variation the year effects remove, and which states the primary "all controls" sample drops.
- **Claims:** read `paper_numbers.md`, the summaries for prompts 11 and 12, `EXPERIMENTS.md`, `CLAUDE.md` and the interactive explorer.
- **Outside evidence:** BLS on the NAICS 2022 switch, BloombergNEF on corporate power contracts, and Berkeley Lab on data-center demand and grid queues.

The project's own 2026-11-04 audit was a self-check by the same assistant, as its header says. This one is also by an assistant, so treat it as a second look, not an independent review.

## Data audit

**Every value I checked was copied correctly from its source. The problems are in what the variables measure and in which states survive into the tests.** Most flagged items below were already disclosed somewhere in the project. Two were not: the 2022 jobs break and the gas-price sample loss.

| Dataset | Used as | What I checked | Result | Verdict |
| --- | --- | --- | --- | --- |
| BLS QCEW, NAICS 518210, private | AI measure: data-center jobs per 1,000 workers | 557 panel cells against the 12 raw files; national and county series | All 557 match. National jobs jump 20.1% in 2022, the year QCEW switched to NAICS 2022. Jobs sit in office counties, not campus counties | Flaw in use |
| EIA gas price to power plants | Control in the primary "all controls" tests | Coverage by state, 2018–2024 | Withheld every year for 17 jurisdictions, so they leave the primary tests, including OR, WA, WY, CO, OK and MN | Flaw in use |
| AI power index (A7) | AI measure in primary tests P1–P3 | Project's own validation | Tracks commercial electricity sales. Rank correlation with EPRI data-center power is 0.16 | Flaw in use |
| AI Index job postings (Burning Glass, then Lightcast) | AI measure: postings | Vendor and edition behind each year | Each year comes from a different report edition, and the vendor changes twice. National total: 795,624 in 2022, 461,225 in 2023, 658,548 in 2024 | Correct, with caveat |
| EIA SEDS renewables, current basis | Fang's outcome: total renewable energy use | Fuel mix by state | Wood and biofuels are 82–89% of Virginia's and Georgia's renewables, 2021–2024, and the median state's 67% in 2024 | Correct, with caveat |
| EPRI 2023 data-center share | AI measure A5 (share × after 2022) | Values against EPRI Table A1 | Virginia 25.59% matches. One year only, so A5 rests on one before–after comparison | Correct, with caveat |
| Georgia Power load filings and IRP | Georgia case box | Earlier page-level checks | Correct as filed; the four 2024 quarterly reports were never obtained | Correct, with caveat |
| EIA state generation, 2025 Final (Sept 2026) | Wind, solar and renewable share outcomes | GA 2025, VA 2024, TX 2023, IA 2020, CA 2019, ND 2022 | All six match. Utility-scale only, so rooftop solar is missing | Correct |
| BEA GDP, Census population, EIA prices | Controls | Project self-check of 2026-11-04 | 30 of 30 sampled cells matched | Correct |

## Measurement flaws

**The AI measures follow offices and hiring, not where AI draws power, and the jobs series has breaks.** Noise in a proxy pulls estimates toward zero, so each flaw tilts the study toward a null.

### 1. Data-center jobs: a code change and office locations

&#91;embedded content: BLS QCEW annual averages, NAICS 518210, U.S. private ownership, 2014–2025 raw files in data/raw/bls\]

BLS moved QCEW to NAICS 2022 starting with 2022 data. The 2022 definition of 518210 lists cloud computing, IaaS, PaaS, game-server hosting and cryptocurrency mining with no 2017 code. King County, Washington, went from 12,104 to 22,759 jobs in that single year. Year effects absorb the national part, but state jumps ranged from +15.5% at the median to +72.9% in Washington.

&#91;embedded content: BLS QCEW county files, NAICS 518210, private. Douglas 2015–2020 suppressed by BLS; Newton County, GA (Meta) suppressed in every year\]

Jobs are counted where the payroll sits. Loudoun County, Virginia's server-campus hub, had 1,550 such jobs in 2024, fewer than in 2016. Fairfax County's offices rose from 4,198 in 2018 to 10,574. Georgia's measure is mostly Atlanta's Fulton County, where the average pay is $205,621. Douglas County, home to a large campus, had 186 jobs. Georgia's climb from #22 to #3 is office growth.

The variation the model actually uses is mostly old noise. Eight state-years in 2016–2017 carry 44.7% of all state-specific year-to-year changes in the jobs measure. Rhode Island's 2017 drop of 1.5 log points leads them.

### 2. AI job postings: a new report edition every year

Each year's postings come from a different AI Index edition, and the vendor changes from Burning Glass to Emsi Burning Glass to Lightcast. Virginia's count runs 19,387, 34,221, 24,417, 31,186 and 41,950 over 2021–2025, and Georgia's has the same saw-tooth. After state and year effects, only 3.4% of the postings variance is left to identify an effect.

### 3. Should the study use AI jobs instead of data-center jobs?

No, that would not fix it. Neither tested paper used AI jobs as such: Zhang et al. used robot density in Chinese cities, and Fang et al. used AI job postings. The project already runs both data-center jobs (the Zhang test) and AI postings (the Fang test).

The channel to renewables is electricity drawn by computers, so the measure should follow power. AI postings follow talent and sit further from power than data-center jobs do: their rank correlations with EPRI's data-center electricity are 0.51 and 0.62. A power measure is the fix, such as campus megawatts or utility large-load filings. The code also labels 518210 "AI data centers", which overstates it: the industry covers all data processing and hosting.

### 4. Fang's outcome is mostly wood and biofuels

EIA's SEDS total renewable energy includes wood, waste, ethanol and biodiesel. Biomass is 82–89% of Virginia's and Georgia's SEDS renewables in 2021–2024, and 67% for the median state in 2024. Data centers buy electricity, so they can move only the remaining wind, solar, hydro and geothermal slice. Ruling out Fang's effect on this outcome tells an investor little about wind and solar.

### 5. Generation is counted where it is produced

Hyperscalers sign power contracts across state lines, so a Virginia campus's Texas wind contract shows up in Texas. Rooftop solar is missing. Renewable share also falls when new load is met with gas, even while renewable output grows.

### 6. The power-based measure exists for one year

EPRI's 2023 data-center share enters as share × after 2022, so it is identified by one before–after comparison with two or three post years. The project's drop-one-state check shows that only Virginia moves it.

## Modeling and timing flaws

**The models are run correctly, but they answer a narrower question than an investor's, with too little data to see slow effects.**

&#91;embedded content: Audit calculation on data/ff\_panel.csv, 2018–2024, 50 states + DC: 1 − (variance after state and year effects ÷ variance after state effects)\]

1. **Year effects delete the national effect.** Two-way fixed effects compare states with each other in the same year. If AI raises renewables everywhere at once, for example through contracts signed by four national buyers, that effect lands in the year effects and the study reports zero.
2. **The data end too early.** Outcomes stop in 2024 (SEDS) or 2025 (generation). U.S. data centers used 176 TWh in 2023 and are projected to use 325–580 TWh by 2028. Most AI-driven demand, and anything built to serve it, comes after the data.
3. **There is too little power.** The smallest wind-and-solar effect the design can reliably detect is 0.35 log points per unit of the power index. For Virginia's data-center share it is about 0.91 log points, a 2.5-fold rise.
4. **The primary sample drops the wrong states.** The gas-price control is withheld by EIA for AR, CO, DC, DE, HI, KY, ME, MN, MO, MS, MT, NH, OK, OR, VT, WA and WY. They include three of the ten highest data-center shares (OR, WY, WA) and four big wind states (CO, OK, MN, WY). One control costs a third of the sample.
5. **The tests can't separate AI from other growth.** Pet-care and distillery jobs "predict" renewables in the same specification. The renewable-mandate check, where the true effect is known to be positive and delayed, comes out negative.
6. **Leads are treated only as contamination.** Next year's data-center jobs predict a lower renewable share (−0.0197, p 0.006). That fits campuses choosing states whose new power is gas. It is not causal, but an investor should see that pattern rather than discard it.
7. **Smaller issues.** A5's continuous dose needs stronger parallel trends than a yes/no treatment (Callaway, Goodman-Bacon and Sant'Anna). Residual spatial correlation was significant in 10 of 11 years, so state-clustered errors may be too small. Grid markets cross state lines; PJM alone spans 13 states and DC.

### Were any state results significant?

A few. Among the main and state-group tests, none passes both the multiple-testing correction and the timing test. One exploratory by-fuel row does pass both, and AI is clearly tied to commercial electricity use in three states (below the table).

| Result | Estimate | Why it is not a finding |
| --- | --- | --- |
| AI postings × California and Texas → total renewable use | +0.209 (q < 0.001) | Next year's postings give +0.225: those states were already on that path |
| AI postings × high-2018-renewable states → wind and solar | −0.210 (q 0.057) | Next year's postings give −0.257 |
| Data-center jobs in low-price states → renewable share | −0.027 (p < 0.001) | Exploratory, 1 of 9 interactions; the pooled timing test fails |
| Fang's low-consumption states, Fang's own model | +0.060 (p 0.024) | Matches Fang's subgroup, but uses state effects only, 2018–2021 |
| Power index → total renewable use, Fang's model | +0.038 (p 0.011) | p rises to 0.154 with year effects, a lag and clustering; next year's value gives +0.042 (p 0.050) |
| Machine learning (DML), 32 states, post hoc | +0.05 to +0.07 (p 0.009–0.028) | First-difference OLS gives +0.041 (p 0.249) |
| New renewable MW per data-center job unit (H1) | +70.8 MW (p 0.033) | Vanishes per MW of capacity or per person; next year's value is also positive |
| Virginia | No estimate of its own | The only state whose removal moves the EPRI-share results; never significant |
| Georgia | +0.018 log points implied by AI vs +1.53 actual | AI's implied share of the rise is tiny |

No single state was estimated on its own. With 7–11 years per state, one state's regression cannot separate AI from that state's own trend; a synthetic control could.

Two more results from the Nov 7 extension (`results/2026-11-07/extend/`) belong in this list:

- **By fuel type, AI postings → wind generation: −0.0477 (q 0.086; next year's postings −0.0080, p 0.68).** It is the only by-fuel row of 36 that passes both rules. The project called it exploratory because the sign runs against the hypothesis and it loses significance with state trends (p 0.135). It should still be reported, not just footnoted.
- **AI → commercial electricity use per person** (the relevance check). Pooled across states it is null (−0.0037, p 0.76). State-specific slopes are large: Virginia +0.233, Texas +0.078 and Georgia +0.017 per unit of data-center jobs (all p < 0.01). This is the first link in the chain, AI raising power demand, and it shows up where the data centers are. These are single-state slopes on trending series with no timing test, so treat them as descriptive.

### Is a state fixed-effects panel a good idea?

Yes as a starting point; it is not the flaw. Without state effects, the model would compare windy Iowa with data-center Virginia. State effects remove fixed differences such as wind and sun, size and policy history.

It becomes a problem in four ways:

- **It keeps only within-state change.** After state and year effects, 1.9% of the jobs measure's variance and 3.4% of the postings variance remain. Noise is a larger share of what is left, which pulls estimates toward zero.
- **With year effects, it drops the national channel** (point 1 above).
- **It does not remove state-specific trends,** and the placebos show those trends matter.
- **Two-way fixed effects can mis-weight effects that differ by state and timing** (Goodman-Bacon; de Chaisemartin and D'Haultfœuille).

Better designs: event studies around large campus openings at county or utility level, as Meeks et al. (2026) do for prices; a synthetic control for Virginia and Georgia; and a grid-region panel.

## Policy-uncertainty controls: methods and verdict

**The five policy-uncertainty rows are computed correctly: I re-estimated each one independently and matched it to four decimals. None can close the gap to Fang's +0.0531, because in Fang's model the index mostly stands in for the 2020 shock.**

### How the variables were built

1. **Source.** Baker, Davis and Levy's state Economic Policy Uncertainty file (policyuncertainty.com, `State_Policy_Uncertainty.xlsx`, Last-Modified Jan 20, 2026, monthly through December 2025). Each state has three newspaper-based series. EPU-S counts state and local policy terms. EPU-N counts national policy terms in local papers. The composite counts either.
2. **Which one Fang used.** Fang et al.'s section 4.1.3 names the composite as "EPU", and their column 6 controls for EPU. Their footnote says each index is normalized by the state's own average. The project's base therefore uses the composite, which is correct. One older note in `EXPERIMENTS.md` (§0 item 10) says Fang used EPU-S; that note is wrong and should be fixed.
3. **Months to years.** The 12 monthly values for each state and year are averaged (`data/epu_state_annual.csv`). All 12 months exist for every state-year in 2015–2025. Fang do not say how they aggregated, so this step is the project's choice.
4. **Transform and timing.** Natural log, measured in the same year as AI postings, as in Fang's model.

### The model

```latex
\ln ET_{it} = \alpha_i + \beta \ln AI_{it} + \gamma' \ln EPU_{it} + \delta_1 \ln EP_{it} + \delta_2 \ln GDP_{it} + \delta_3 \ln POP_{it} + \delta_4 \ln EDU_{it} + \varepsilon_{it}
```

Here ET is total renewable energy use from the June 2023 SEDS release and AI is Stanford AI Index job postings. EP is energy price, GDP is real GDP, POP is population in thousands and EDU is bachelor's degrees per 1,000 people. The term α is a state effect; there are no year effects. The sample is 50 states plus DC over 2018–2021 (N = 204), with conventional standard errors (`code/R/12_finalize.R`, section 16.1). Only the EPU term changes between rows.

| EPU term in the model | β on ln AI postings | SE | p | Share of gap to +0.0531 closed | Reproduced in audit |
| --- | --- | --- | --- | --- | --- |
| Composite (Fang's choice; base) | +0.0348 | 0.0182 | 0.057 | 0% | Yes, exact |
| None | +0.0320 | 0.0163 | 0.052 | −15% | Yes, exact |
| State (EPU-S) | +0.0304 | 0.0181 | 0.096 | −24% | Yes, exact |
| National (EPU-N) | +0.0370 | 0.0177 | 0.038 | +12% | Yes, exact |
| State and national together | +0.0314 | 0.0180 | 0.084 | −19% | Yes, exact |

On current SEDS the same rows give −0.0188 to −0.0205 with any EPU term, and −0.0393 (p 0.023) with none.

### Why the EPU choice moves β a little and can't move it more

- **The index is mostly the 2020 spike.** The national average of the composite was 146 in 2018, 170 in 2019, 511 in 2020 and 224 in 2021. Each ln EPU series correlates 0.71–0.77 with a 2020 indicator. Of each series' within-state movement in 2018–2021, 74–86% is common to all states.
- **Fang's model has no year effects,** so the EPU term acts as a partial 2020 control. Swapping series changes how well it soaks up that shock, which moves β by at most 0.0066, under 0.4 of a standard error.
- **The level gap is irrelevant.** Fang's mean ln EPU is 6.09 and the project's composite is 5.38, a factor of about 2. Any constant rescaling, even a different one for each state, is absorbed by the state effects and leaves β unchanged. Only a different time pattern could matter.
- **EPU-S and EPU-N are highly collinear** (correlation 0.83), so entering both adds noise, not information.

### Verdict: is it modeled correctly?

- **Implementation:** yes. The code matches Fang's definition, and the numbers reproduce exactly.
- **Specification:** in Fang's model, no choice of EPU series is "perfect", because the model lacks year effects. The correct fix is year effects, which the project's own design adds. With them, EPU-N is almost fully absorbed and EPU-S keeps only state-specific swings.
- **Still unchecked:** whether Fang's EPU vintage has a different time pattern (newspaper archives are revised), and whether a different monthly-to-annual rule changes β. Both are in the Claude Code prompt below.

## Causal claims: overstated and understated

**The replication claims hold. The general claims read stronger than the evidence, and three findings that matter to an investor are missing.** The project already uses "associated with" throughout; the issue is what readers will infer.

| Claim (where it appears) | Verdict | Why | Suggested wording |
| --- | --- | --- | --- |
| Fang's positive association does not hold up (headline) | Supported | It needs both no year effects and the June 2023 data; current data give −0.019, rebuilt old accounting +0.014 | Keep |
| 61% of the move comes from EIA's accounting change | Supported | The formula and inputs reproduce | Keep |
| Estimator choice is the least likely reason for the null | Supported | TWFE, first differences, state trends, spatial models and DML agree | Keep |
| No AI measure shows a robust association with renewables | Overstated | True as written, but it reads as "no effect". The design cannot see national effects and cannot detect a wind-and-solar effect below about 2.5-fold in Virginia | "We cannot detect a state-level association through 2024; national and smaller effects are untested" |
| Ruled out an effect as large as Fang's | Overstated | True for total renewable use, which is mostly wood and biofuels; not true for wind and solar | Name the outcome every time |
| Timing is the most likely reason | Overstated | Plausible but untested; measurement and the absorbed national effect are equally strong candidates | List three candidates without ranking, or test timing with queue data |
| Georgia: AI explains at most 25% of solar's rise | Overstated | Uses a coefficient estimated on other states and Georgia's office-based jobs measure | "Our models cannot attribute Georgia's solar growth to AI in either direction" |
| Data-center growth goes to states whose renewable share is falling | Understated or missing | Treated only as a reason to reject a causal reading; it is also a siting pattern investors care about | Report it as a descriptive finding |
| The 2022 NAICS break and the 17-jurisdiction sample loss | Understated or missing | Not disclosed anywhere I found | Add to limitations, with a test that drops or adjusts 2022 |
| Big Tech's power contracts and the gas surge in grid queues | Understated or missing | The national channel the design cannot see | One paragraph of context, clearly labeled as outside the regressions |

## Investor pushback

**An investor should not read this study as "AI won't help renewables". Outside evidence shows AI buyers pulling clean power forward through contracts, and utilities adding gas, at the same time.** The state panel can see neither.

- **AI firms are the market for clean-power contracts.** BloombergNEF counts a record 29.5 GW of U.S. corporate clean-power deals in 2025. Meta, Amazon, Google and Microsoft signed 49% of global volume ([BNEF, Feb 19, 2026](https://about.bnef.com/?p=16674)). These are national buyers, so year effects absorb them.
- **But the marginal new build is tilting to gas.** In 2025, gas capacity in U.S. grid queues rose 86% to 253 GW, while solar fell 19%, storage 16% and wind 19% ([LBNL Queued Up 2026](https://emp.lbl.gov/publications/queued-2026-edition-characteristics)). Georgia's utility plans to serve most new data-center load with gas.
- **The demand shock is mostly ahead of the data.** U.S. data centers used 176 TWh (4.4%) in 2023, projected at 325–580 TWh (6.7–12%) by 2028 ([Berkeley Lab](https://newscenter.lbl.gov/2025/01/15/berkeley-lab-report-evaluates-increase-in-electricity-demand-from-data-centers/)).
- **More renewable MWh and a lower renewable share can both be true.** If AI load is met partly by gas, renewable output can grow while its share falls. The study's negative signs on share fit that story, but they fail the timing test, so they are not evidence for it.
- **Contract volumes are not proof of new projects.** Much of 2025's growth was nuclear, hydro and geothermal, often from existing plants. Whether a contract caused a new project is the question an investor needs answered, and no public dataset answers it cleanly.

The net position: the study is a credible negative on one published paper and an honest "can't tell yet" on the bigger question. It is not evidence against an investment thesis built on hyperscaler procurement.

## Better models, and an investor's early-warning map

**Difference-in-differences is worth trying if the treatment is a real event, such as a large campus opening. A triple difference by fuel is the best fit for "which energy grows with AI".** The question shifts from "did AI raise renewables in a state" to "when AI load arrives, which kinds of power get planned first".

### Is Fang et al. accurate?

Their data were right for their time: the AI series matches their Table A1, and the June 2023 EIA release gives two-thirds of their estimate. Their model can't carry a causal claim. With state effects only, pet-care jobs "predict" renewables just as strongly (+0.298, p 0.003), and adding year effects or using current data removes the result.

### Design options

| Design | What it compares | Worth trying? | What it needs |
| --- | --- | --- | --- |
| Triple difference (DDD) by fuel | Renewables vs gas, in high- vs low-exposure places, before vs after AI load arrives | Yes; the best fit for "which energy" | Outcomes stacked by fuel: queue requests, planned MW, MW added |
| Staggered DiD (Callaway and Sant'Anna) | Places before vs after a large campus opens, against places not yet treated | Yes, at county or utility level | Campus opening dates and MW from utility filings, Epoch or PNNL |
| Event study on queue requests | Requests by fuel in the quarters around a large-load announcement | Yes; the fastest signal | LBNL Queued Up request dates |
| Synthetic control | Virginia or Georgia against a weighted mix of similar states | Yes, for the two case studies | A long pre-period and donors without big campuses |
| Continuous-dose DiD (current A5) | States by 2023 data-center share, before vs after 2022 | Already run; weak | More post years |
| Shift-share instrument | National data-center growth × each state's starting share | Tried; first stage too weak (F 2.81) | A stronger national driver |
| More flexible controls (DML) | The same comparison with machine-learned controls | No; it does not fix the measure | — |

The triple difference, for state s, fuel f and year t:

```latex
Y_{sft} = \theta \,(\text{Exposure}_s \times \text{Post}_t \times \text{Renewable}_f) + \mu_{st} + \lambda_{sf} + \tau_{ft} + \varepsilon_{sft}
```

The state-year effects soak up anything that hits every fuel in a state-year, such as the economy, total demand and state policy. The fuel-year effects soak up national trends for each fuel, such as tax credits and panel prices. θ is then the extra renewable response, relative to gas, in high-exposure states after AI load arrived.

### AI's energy effects, in the order they appear

1. **Campus announcements and AI capital spending** (first year). Georgia Power's signed large-load commitments grew from 3.6 GW in its October 2023 plan to 15.6 GW in Q2 2026.
2. **Data-center electricity demand** (1–3 years). The project's relevance check finds AI tied to commercial electricity use in Virginia, Texas and Georgia.
3. **Utility plans and approvals** (1–2 years). Georgia's plan serves new load mostly with gas.
4. **Power contracts** (1–2 years). Big Tech signs about half of global corporate clean-power contracts.
5. **Grid-connection requests** (within a year of load news). Gas requests rose 86% in 2025 while solar fell 19%.
6. **Construction and operation** (3–5+ years). Solar and battery additions surged; planned gas rises after 2027 (EIA-860M).
7. **Generation mix** (5+ years). This is the only stage the project's outcomes measure.

For an investor, the early signal sits in steps 1–5, which the project did not measure. Read together, today's indicators point to more gas, batteries and contracted clean power first, and new grid-connected renewables later. That reading is descriptive, not tested here, and is not investment advice.

### Advanced tests on the same variables

**The main unexplained problem is shared trends that hit states by different amounts. The placebos prove those trends exist. These methods model them directly instead of hoping state and year effects remove them.** All use the existing panel; none needs new data.

| Method | Problem it handles | How to run it here | R package |
| --- | --- | --- | --- |
| Interactive fixed effects (Bai) | Hidden national shocks, like the IRA or gas prices, that hit each state with its own strength | Add 1–3 estimated factors with state-specific loadings to the TWFE model; pick the number by information criterion | `phtt`, or `fixest` with an iterative factor step |
| Generalized synthetic control (Xu) or matrix completion (Athey et al.) | The same, plus effects that differ by state | Treat high-EPRI-share states after 2022 as treated; impute their untreated path from the factor model | `gsynth`, `fect` |
| Synthetic difference-in-differences (Arkhangelsky et al.) | Pre-trends that differ between treated and control states | Same treatment; weights both states and years to match pre-2023 paths | `synthdid` |
| Common correlated effects (Pesaran) | Unobserved common factors, without estimating them | Add cross-state averages of the outcome and AI measure, each with a state-specific slope | `plm::pcce` |
| Negative-control adjustment | The shared trend that makes pet care "predict" renewables | Enter the placebo industries' growth as controls, or report AI's coefficient minus the placebo's | `fixest` |
| Region-by-year effects | Regional shocks such as grid-market rules | Replace year effects with census-division × year or RTO × year effects | `fixest` |
| Honest DiD (Rambachan and Roth) | Failed timing tests | Report how large a pre-trend violation would erase each estimate, instead of a pass or fail | `HonestDiD` |
| Heterogeneity-robust event study (Sun and Abraham; Borusyak, Jaravel and Spiess) | Bad weighting when effects differ by state and timing | Event time from each state's first large-campus year | `fixest::sunab`, `didimputation` |
| Local projections (Jordà) | Effects that build up over several years | Estimate the response at 0–5 years ahead, one regression per horizon | `fixest` |
| Errors-in-variables IV (Gillen, Snowberg and Yariv) | Noise in each AI proxy pulling estimates to zero | Instrument jobs with postings and postings with jobs, then stack | `fixest` |
| Bayesian partial pooling | Effects that may exist in a few states only | Random state-specific AI slopes shrunk toward a common mean; show which states stand out | `brms` |
| Wild cluster bootstrap and Conley errors | Too few clusters and spatially correlated errors | Recompute p-values for P1–P3 and H1 | `fwildclusterboot`, `fixest` (Conley) |

Run them as one pre-registered robustness family with its own multiple-testing correction. The likely payoff is cleaner nulls and honest bounds, not a hidden positive effect: none of these fixes a measure that tracks offices, or a window that ends in 2024.

## What is missing and what I'd want to see

**The fixes are about what is measured, not how it is modeled.** In order of value to an investor:

1. **The grid queue as the outcome.** LBNL's Queued Up data (CC BY 4.0) gives requests by state, fuel and year. Developers respond to load within a year, so this outcome reacts before generation does.
2. **A power-based AI measure that changes every year.** Options: campus megawatts from utility large-load filings, Meta's and Google's per-campus electricity in their sustainability reports, or Epoch's campus list.
3. **Contracts by project.** Link hyperscaler contracts to project location and start date (BNEF, S&P, company reports) to test whether contracts create new wind and solar.
4. **Grid regions, not only states.** A panel by RTO or balancing area matches where power is bought and sold.
5. **Event studies around big campus openings,** with a staggered design (Callaway and Sant'Anna), as Meeks et al. (2026) do for electricity prices. A synthetic control for Virginia and Georgia fits the two case states.
6. **A clean jobs series.** Restrict to campus counties, or test the 2022 code change directly (drop 2022, or add a 2022 level-shift term per state).
7. **Restore the dropped states.** Run the primary tests without the gas-price control, or with a regional gas-price index, so OR, WA, WY, CO, OK and MN come back.
8. **Investor units.** Report megawatts added and contract prices, not only logs and shares.
9. **A power statement up front.** Put the smallest detectable effect next to a plausible effect size (for example, what Virginia's 2023–2028 load growth would imply).
10. **More years.** Re-run the same pre-registered tests when 2026–2028 data arrive.

## The interactive explorer: what works, what misled, what changed

**The explorer is accurate and traceable, but it carried the same blind spots as the paper. I fixed the ones that mislead and added a data browser.** [Open the explorer](https://claude.ai/artifact/4Pq8hDxrn3JXzVhACCQ4PF).

**What works**

- Every number is read from `paper_numbers.md` or a repo export, with the source row shown on click.
- The scorecard applies both rules (multiple testing and timing) in the open, so readers see why nothing counts as a finding.
- The Fang ladder and the accounting-change bars explain the replication better than any table.

**What misled, and the fix now live**

| Issue | Fix |
| --- | --- |
| Georgia headline "AI explains at most 25%" rested on an office-based jobs measure | Caveat added to the headline card and the Georgia intro |
| Scorecard rows on 32–33 states with no word on which were dropped | Note listing the 17 dropped jurisdictions |
| "Why no effect" implied renewables weren't growing | New chart: plants coming online by fuel, built 2015–2026 and planned 2026–2030, for the U.S., VA, GA and TX |
| Lead times missing the agreement stage | New row: request to agreement, over 3 years |
| The jobs measure's problems were invisible | Two charts: the 2022 jump and office vs campus counties |
| Georgia's mix showed only fuels | Toggle for renewable vs non-renewable, and a line of total renewable share |
| No way to see the underlying rows | New "Look at the data" section: pick any of eight datasets and a state |
| No pointer to earlier signals | Card listing grid requests, planned units, contracts and utility plans |

**Still to do if you keep using it:** a Virginia version of the Georgia section, and a link from each scorecard row to its code file.

**Added after the first audit pass:**

- **"Methods in pictures":** a clickable map from 14 data sources to variables, models and checks; a step-through of what state effects, year effects and first differences do to real data; the machine-learning (DML) steps as a flow next to its estimates; and the decision rule as a funnel.
- **"What stock markets priced":** sector index paths since ChatGPT's launch, index moves on four AI news days, how closely each sector moves with chip stocks before and after 2022, and physical change next to index change. All of it is descriptive, from FRED, with no recommendations. The raw files and their receipt are now in `data/raw/markets/`, and the audit tables are in `data/audit_2026-12-02/`.

## What the data look like

**Virginia and Georgia rows from the analysis panel (`data/ff_panel.csv`) show the three measurement issues side by side.** The postings column jumps with each report edition, the EPRI share never changes, and the SEDS renewables are mostly biomass. The explorer's "Look at the data" section shows any state and all 561 rows.

| State | Year | Data-center jobs | Jobs per 1,000 workers | AI postings (edition) | EPRI share 2023 (%) | Solar (MWh) | Renewable share of generation (%) | SEDS renewables (BBtu) | Biomass share of SEDS (%) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| VA | 2021 | 15,024 | 3.91 | 19,387 (ed2022) | 25.59 | 3,267,494 | 8.79 | 174,602 | 89 |
| VA | 2022 | 17,358 | 4.38 | 34,221 (ed2023) | 25.59 | 4,625,769 | 10.57 | 189,319 | 88 |
| VA | 2023 | 18,440 | 4.55 | 24,417 (ed2024) | 25.59 | 5,421,243 | 11.22 | 187,921 | 85 |
| VA | 2024 | 19,506 | 4.75 | 31,186 (ed2025) | 25.59 | 6,998,366 | 11.38 | 192,177 | 82 |
| VA | 2025 | 20,163 | 4.86 | 41,950 (ed2026) | 25.59 | 8,875,449 | 12.54 | not yet released | — |
| GA | 2021 | 19,295 | 4.31 | 14,283 (ed2022) | 4.26 | 4,868,365 | 11.57 | 289,105 | 89 |
| GA | 2022 | 23,111 | 4.91 | 26,620 (ed2023) | 4.26 | 6,947,061 | 12.53 | 300,920 | 88 |
| GA | 2023 | 24,726 | 5.14 | 14,325 (ed2024) | 4.26 | 7,549,786 | 11.90 | 299,782 | 87 |
| GA | 2024 | 24,526 | 5.04 | 20,260 (ed2025) | 4.26 | 9,184,669 | 12.51 | 298,104 | 85 |
| GA | 2025 | 24,620 | 5.03 | 30,415 (ed2026) | 4.26 | 11,186,761 | 12.87 | not yet released | — |

A sample of EIA's generator inventory (EIA-860M, September 2026), U.S. totals in MW, as the explorer's new chart uses it:

```csv
area,year,fuel,status,mw
U.S.,2022,Solar,online,11301.5
U.S.,2022,Battery storage,online,4307.0
U.S.,2022,Natural gas,online,7052.3
U.S.,2025,Solar,online,29709.2
U.S.,2025,Battery storage,online,16372.5
U.S.,2025,Natural gas,online,5258.3
```

## Wooldridge checks: what was worth running

**Two of the Wooldridge methods earn a place in prompt 13: a measurement-error (attenuation) table for every AI measure, and Poisson PPML for outcomes with zero years.** The rest repeat checks the project already ran, or produce results that fail the lead rule. None of the new estimates is a finding under the project's rule (BH q < 0.10 and the lead rule). First, the runs reproduced paper\_numbers rows 22 (−0.0496, p 0.094, N 306) and 26 (−0.0259, p 0.664, N 357) exactly.

| Method (Wooldridge ch.) | What it found here | Worth it? | Keep? |
| --- | --- | --- | --- |
| Measurement-error attenuation (9.4) | Postings: 13% of within-state variance is left after year effects and controls, so noise equal to 10% of it shrinks a true effect to 25% of its size. Jobs: 51% left; 10% noise keeps 80%; the NAICS 2022 step alone keeps 89% | Yes: it shows how weak the nulls are as evidence of no effect | Keep, for every AI measure (F13-H) |
| Poisson PPML for levels with zeros (17.3) | Postings → solar MWh +0.384 (p 0.005, q 0.04 of 8), but the lead is +0.259, so it fails timing. Logs drop 55 zero wind state-years | Yes, as the estimator | Keep as the main estimator for MW added, battery MW and queue MW |
| Quantile regression on yearly changes (9.6) | 25th percentile: postings −0.087 \[−0.176, −0.007\], p 0.028; lead +0.014 (p 0.60) passes; q 0.17 across 6, so not a finding. Median, 75th percentile and jobs are null | Partly: the only new row that passes timing | Keep one row, labeled "seen in the audit before registration" |
| Correlated random effects, Mundlak (14.3) | β equals the two-way FE estimate; the between-minus-within gap has p 0.30–0.93 with wide CIs | Low | Drop; one sentence in the defense of state effects |
| Mundlak moderators: AI × state traits (14.3) | 4 of 10 pass BH (q 0.02–0.04); all 7 with p < 0.10 fail the lead rule, with leads as large and as significant | Useful only as a negative | Drop; same pattern as F3 (rows 85–86) |
| Long-run propensity (10.2) | Sums match the single lag; jobs → wind+solar +0.48, p 0.059 | No: F1 (row 82) already does this | Drop |
| Lagged outcome with Anderson–Hsiao IV (15) | Not run: 6–7 years per state | No | Drop |
| Second-measure IV (15.4) | Not run: postings and jobs measure different things, so the exclusion fails | No | Demote the errors-in-variables IV in Part 4 to an appendix note |
| DiD on state tax breaks (13) | Not run: the coding is low-confidence and F13-E covers the design | No | Drop |
| Simultaneity (16); trends and spurious regression (10.5, 18) | Wording only | Yes, no cost | Keep in the limitations |

One baseline row stands out but is not new. Data-center jobs → ln wind+solar is +0.474 (p 0.029); its lead (+0.216) is just under half the lag (0.234), and q is 0.116 among the four baseline rows. It is the same signal as row 82 (q 0.558), and the NAICS 2022 break may produce it. Prompt 13 now re-tests it with the corrected jobs variants.

These are exploratory audit runs in Python (pyfixest 0.70, statsmodels 0.15) on `data/ff_panel.csv`, 2018–2024, with Fang's controls and errors clustered by state. They are not registered tests. The pre-specification was written before they ran, and it is saved with the results in `data/audit_2026-12-02/wooldridge/`.

&#91;embedded content: Audit runs on data/ff\_panel.csv, 2018–2024, Fang controls, state and year effects (quantile rows: yearly changes with year dummies, 499 state-cluster bootstrap draws). File: data/audit\_2026-12-02/wooldridge/wooldridge\_checks\_results.csv\]

The methods mostly agree with the baseline: postings sit near zero and jobs sit positive with wide intervals. The three intervals that exclude zero each fail one of the two rules.

## Claude Code prompt to finalize

**One prompt covers the fixes, the final tests and the reporting.** Paste it into Claude Code from the project folder. It keeps the project rules: register every test before running it, label everything post hoc, and report all results.

```markdown
# Prompt 13: audit fixes and final tests (post hoc)

You are working in the ECON 499R project ("AI impact on Renewables"). The project was declared final on 2026-12-02 (tag `v1.0-final`). Everything in this prompt is **post hoc**.

**Purpose.** Measure and test the relationships between AI growth and the energy sector, with renewables first and energy as a whole second, using advanced but reasonable methods for the data we have. Report every result, significant or not. Write about relationships only: no investment language, no recommendations, no "opportunities". Read `CLAUDE.md`, `EXPERIMENTS.md` (§15–§16), `results/2026-12-02/finalize/paper_numbers.md`, `12_summary.md` and `data/audit_2026-12-02/README.md` before you start. The audit folder holds the audit's tables, and `data/raw/markets/` holds the FRED market series downloaded on 2026-12-02, with its receipt in `data/receipts/markets_fred.md`.

## Ground rules (from CLAUDE.md; do not break them)
- `data/raw/` is read-only. Never edit or overwrite a raw file. New downloads go in new `data/raw/<source>/` folders, each with a receipt in `data/receipts/` (URL, date, bytes, SHA-256).
- No invented or imputed data. Missing stays NA, with a reason.
- Write **`EXPERIMENTS.md` §17 before running any model**: each test's equation, sample, outcome, AI measure, controls, fixed effects, SEs, family, multiple-testing rule and lead rule. Label every row "post hoc (13)".
- R 4.6.2 at `/opt/homebrew/bin/R`. New drivers: `code/R/13a_fixes.R`, `code/R/13b_final_tests.R`, `code/R/13c_advanced.R`, `code/R/13d_wooldridge.R`. Each takes a required `--date YYYY-MM-DD`, fail-fast-checks its inputs, and loads data through `code/R/load_panel.R` or `code/R/09_common.R`.
- Results go to `results/<date>/final_tests/`, append-only. Every row carries a parseable method tag and `status` (ok / FAILED).
- Use "associated with", never "causes".
- Don't commit journal PDFs, the interview transcript, licensed data or `.env`. Don't push, make anything public, rewrite git history or add collaborators without asking Shunji.
- After any data change, rerun `code/python/build_master_workbook.py --date <date>` and its companion scripts (see `data/receipts/master_workbook.md`).
- A finding still needs **both** BH q < 0.10 within its family **and** the lead rule (|lead| < 0.5·|lag| and lead p ≥ 0.10). Report every test, significant or not, with its 95% CI, N, number of states and the minimum detectable effect (80% power, from the CI).

## Part 1: verify and correct (no new models)
1. Re-verify the audit's checks and write `results/<date>/final_tests/verify.csv`:
   - All non-suppressed `dc_jobs` cells vs `data/raw/bls/qcew_*_518210.csv` (expect 557 of 557 to match).
   - Generation cells vs `data/eia/eia_generation_state_annual.xlsx` for GA 2025, VA 2024, TX 2023, IA 2020, CA 2019 and ND 2022.
   - Fang column 6 on June 2023 SEDS under each EPU variant. Expect composite +0.0348, none +0.0320, state +0.0304, national +0.0370, state + national +0.0314.
2. Fix the `EXPERIMENTS.md` §0 item 10 note that says Fang used EPU-S. Fang et al. §4.1.3 calls the composite "EPU", and their column 6 uses it.
3. Write `docs/<date>/epu-methods.md` covering the policy-uncertainty variables in full:
   - Source file, vintage and SHA-256.
   - The three series and what each counts.
   - Monthly-to-annual averaging and the log.
   - Timing.
   - The exact column-6 equation, sample (N = 204, 51 areas, 2018–2021) and SEs.
   - The five-row table.
   - Why constant rescaling (Fang's ln mean 6.09 vs ours 5.38) cannot change β under state effects.
   - That 74–86% of each series' within-state variance in 2018–2021 is common to all states (the 2020 spike), so in Fang's model EPU works as a partial year control.
4. Add one post hoc check: Fang column 6 with EPU aggregated three other ways (annual median, December value, mean of monthly logs). Report how far β moves.

## Part 2: data fixes and new outcomes (receipts for each)
1. **NAICS 2022 break in the jobs measure.** QCEW moved to NAICS 2022 with 2022 data. U.S. private 518210 jobs rose 20.1% in 2022, against 1.5–7.5% in 2015–2021.
   - Build `dc_break22` = each state's log change 2021→2022 minus the national log change.
   - Build three jobs variants: (a) 2022 dropped; (b) a state-specific post-2021 level shift partialled out; (c) campus-county jobs, summing 518210 private jobs in counties with large data-center campuses (Loudoun, Prince William, Douglas, etc.). For (c), document the county list and its source before building, and keep suppressed cells as NA.
2. **Postings consistency.** Each year of AI postings comes from a different AI Index edition (2018 ed2019, 2019–21 ed2022, 2022 ed2023, 2023 ed2024, 2024 ed2025, 2025 ed2026). Check whether any edition in `data/raw/aiindex/` reports several years by state. If one does, build a within-edition series and compare it with the stitched one.
3. **Restore the dropped states.** The "all controls" set loses AR, CO, DC, DE, HI, KY, ME, MN, MO, MS, MT, NH, OK, OR, VT, WA and WY because EIA withholds the gas price to power plants. Build a census-division average gas price from the reported states, flagged as derived, and keep the state value where it exists.
4. **Batteries and fuels.** From `data/eia/eia_generators_sep2026.xlsx` (Operating sheet, by Operating Year) and the EIA-860 annual files, build by state and year: MW added for solar, wind, batteries and gas; cumulative battery MW. Note that retired units are missing from the Operating sheet.
5. **Leading indicators.**
   - **Grid queue:** download LBNL Queued Up (2026 edition data file, CC BY 4.0, https://emp.lbl.gov/queues). Build state × fuel × year counts and MW of new interconnection requests, plus withdrawals.
   - **Planned capacity:** from EIA-860M, build planned MW by state, fuel and planned year from the current file. If archived monthly EIA-860M files can be downloaded, build planned MW by state × fuel × month back to 2018.
6. **Energy as a whole.** From existing files, assemble: total and commercial electricity sales per person, total generation, gas and coal generation, retail prices by sector, power-sector CO2, and net imports.

7. **Market series (already downloaded, do not re-download unless a file fails its SHA-256 check).** `data/raw/markets/fred_*.csv` holds daily Nasdaq US Benchmark sector indexes (technology, semiconductors, software, utilities, conventional and alternative electricity, gas utilities, energy, oil-gas-coal, pipelines, coal, electrical components, industrial machinery, infrastructure REITs), Nasdaq Clean Edge Green Energy, PHLX Semiconductor, Henry Hub gas, utility industrial production and electricity CPI. Check from Nasdaq's methodology pages whether each index is price or total return, and record it in the receipt.

## Part 3: final tests (EXPERIMENTS.md §17; one BH family per block)
Use **AI job postings from the Stanford AI Index (A1)** as the primary AI measure, because it is Fang's measure. Use data-center jobs (variants a–c), the EPRI share × post (A5) and A7 as secondaries. Main design throughout: two-way FE, AI(t−1), errors clustered by state, all states that the data allow, with the gas-price fix from Part 2.3. Also report the old gas-price sample.

- **F13-A, by fuel:** wind, solar, hydro, biomass and geothermal (share, log generation and MW added per 1,000 MW of 2015 capacity), plus batteries (log cumulative MW and MW added). Re-run the Nov 7 row "postings → ln wind generation −0.0477 (q 0.086)" with state trends and with campus-county jobs. For outcomes in levels that have zero years (MW added, wind or solar MWh in small states, battery MW, queue MW in F13-C and F13-D), use Poisson PPML with state and year effects (`fixest::fepois`, clustered by state) as the main estimator, and report log-OLS on the positive values beside it. Logs drop the zero years: 55 wind state-years in 2018–2024 have zero generation. Also re-test data-center jobs(t−1) → ln wind+solar (Fang controls) with jobs variants a–c. The audit's run of the unadjusted version gave +0.474, p 0.029, lead +0.216 (p 0.192). That is the same signal as paper_numbers row 82 (q 0.558), and the NAICS 2022 break could produce it.
- **F13-B, energy as a whole:** commercial sales per person, total sales, total generation, gas generation, gas and coal shares, prices by sector, CO2 and net imports. Report the relevance check (AI → commercial sales) pooled and with VA, TX and GA slopes, now with the lead rule.
- **F13-C, leading indicators:** queue requests by fuel (MW and counts), withdrawals, and planned MW. Include a pre-2022 placebo window.
- **F13-D, triple difference by fuel:** a state × fuel × year panel, where fuel is renewable (solar, wind, batteries) vs gas, with outcomes queue MW requested and MW added:
  `Y_sft = θ·(Exposure_s × Post_t × Renewable_f) + μ_st + λ_sf + τ_ft + ε_sft`
  Exposure = EPRI 2023 share (and A1 postings growth 2018–2021 as a check); Post = year ≥ 2023. Cluster by state. Add an event-study version with leads.
- **F13-E, staggered DiD:** treatment = first year a state (and, where data allow, a county or utility) gets a large AI campus. Source the dates from Epoch, the PNNL atlas or utility filings, documented before running. Use Callaway–Sant'Anna (`did`) and Sun–Abraham (`fixest::sunab`) for queue requests, MW added and generation by fuel. Never-treated units are the control.

- **F13-G, market signals (descriptive and event study; no causal claim about the economy):**
  - Event study of sector index returns on AI news days (Nov 30, 2022; May 25, 2023; Sep 20, 2024; Jan 27, 2025; add others only if listed in §17 before running). Use a market model estimated on the 250 trading days ending 30 days before each event. Report abnormal returns and cumulative abnormal returns for [0], [0,+1] and [−1,+1], with t-statistics and BH across sectors.
  - Rolling and split-sample loadings of each sector on (semiconductors − market), before vs after Nov 30, 2022, with a Chow test for the break.
  - Lead-lag between monthly sector index changes and the physical series (capacity added by fuel, queue requests by fuel, utility output, electricity CPI). These are descriptive correlations with HAC standard errors.
  - Start from the audit's tables in `data/audit_2026-12-02/` and reproduce them first.

- **F13-H, Wooldridge checks (kept after the audit's trial run; see `data/audit_2026-12-02/wooldridge/`):** first reproduce the audit's Python numbers in R (`code/R/13d_wooldridge.R`).
  - **H1, attenuation table (Wooldridge 9.4, eq. 9.36).** For A1, A2 (each variant a–c), A5 and A7: the variance of AI(t−1) left after state FE, year FE and the controls (r*), as a share of its within-state variance. Then the implied attenuation factor λ = 1 − σ²_e/σ²_r* for noise equal to 10%, 25% and 50% of the within variance, and for the measured NAICS 2022 step. Divide each family's MDE by λ to show the smallest true effect the test could detect. The audit found that 13% of the postings variance survives (λ 0.25 at 10% noise) and 51% of the jobs variance survives (λ 0.80; NAICS step alone 0.89). This table is a measurement statement, not a test, so it has no BH.
  - **H2, quantile regression on yearly changes (Wooldridge 9.6).** Δ ln wind+solar on ΔAI(t−1), Δcontrols and year dummies, at τ = 0.25, 0.50 and 0.75. Use a state-cluster bootstrap with 999 draws and seed 499, and count non-converged draws. BH runs across the 6 rows (A1, A2). Label the τ = 0.25 postings row **"seen in the audit before registration"** (audit: −0.087 [−0.176, −0.007], lead +0.014 p 0.60, q 0.17). It cannot count as a confirmation of itself. Run the lead on the same sample as the lag; the audit's lead sample was larger (N 355 vs 255).
  - **Dropped after the trial run (write one line each in §17, do not run):** the long-run propensity (it duplicates F1, paper_numbers row 82); the Mundlak/CRE model (β equals the FE estimate, and γ has p 0.30–0.93); AI × time-constant moderators (4 of 10 passed BH but all failed the lead rule, the same pattern as F3 rows 85–86); a lagged outcome with Anderson–Hsiao IV (T = 6–7); and the tax-break DiD (low-confidence coding; F13-E covers the design).

## Part 4: advanced robustness on the same variables (§17, family F13-F)
For P1–P3 and the H1 baseline:
- interactive fixed effects (`fect` / `gsynth`, 1–3 factors chosen by cross-validation);
- synthetic DiD for Virginia and for Georgia (`synthdid`);
- common correlated effects (`plm::pcce`);
- negative-control adjustment, with pet-care and distillery growth entered as controls and AI minus the placebo coefficient reported;
- census-division × year and RTO × year fixed effects;
- HonestDiD bounds on every event study;
- local projections at horizons 0–5;
- errors-in-variables IV (instrumenting jobs with postings and the reverse) is **demoted to an appendix note**: it is valid only if both proxies measure the same thing with independent errors (Wooldridge 15.4). Postings track hiring and jobs track hosting payroll, so the exclusion fails. Don't run it unless §17 argues otherwise first;
- Bayesian partial pooling of state slopes (`brms`), listing the states whose posterior slope excludes zero;
- wild cluster bootstrap p-values (`fwildclusterboot`) and Conley SEs.

## Part 5: reporting
1. Append every cited estimate to `results/2026-12-02/finalize/paper_numbers.md` as new rows from 211 on, via `code/python/paper_numbers.py`. Do not renumber rows 1–210.
2. Write `results/<date>/final_tests/13_summary.md` with one table per family: estimate, CI, p, q, lead, N, states, MDE and pass/fail. Report everything; don't search for significance.
3. Apply the audit's wording fixes in the report builders and notebook:
   - "cannot detect a state-level association through 2024" in place of "no robust association";
   - name the outcome whenever Fang's effect is "ruled out";
   - Georgia: "cannot attribute in either direction";
   - list timing, measurement and the absorbed national effect as candidates without ranking them;
   - add the NAICS 2022 break and the gas-price sample loss to the limitations;
   - report the descriptive finding that data-center growth goes to states whose renewable share is falling;
   - add a simultaneity paragraph (Wooldridge Ch 16): siting responds to cheap, available power, and renewable supply responds to load. Identifying the system needs one variable that shifts siting but not renewables and one that does the reverse; none is in hand. This is a candidate reading of why leads match lags, not a proven one;
   - add one sentence on trends (Wooldridge 10.5, 18.3): when AI and renewables both trend upward, a model without year effects can show a positive slope with no link between them. Present it beside the SEDS accounting change as a second reason Fang's +0.0531 does not hold, not as a replacement;
   - report each family's MDE together with the F13-H attenuation factor, so that a null reads as "a test this weak could miss an effect of size X".
4. Export for the interactive explorer: `final_tests_scorecard.csv` (family, test, estimate, CI, p, q, lead, lead_p, N, states, finding), `capacity_and_queue_by_state.csv`, `market_event_study.csv` and `ddd_by_fuel.csv`.
5. Make the results visual rather than textual. For every family, save one figure to `results/<date>/final_tests/figures/` with Fira Sans, 16:9 and 150 dpi, a grey-first palette and one accent, and the finding stated in the title:
   - coefficient plots with 95% CIs and the lead beside the lag;
   - an event-study plot for each DiD;
   - the DDD estimate by fuel;
   - market event bars;
   - a methods diagram showing which dataset feeds which variable and model.
6. Update `CLAUDE.md` §5 with a dated "Prompt 13" block, and write `docs/<date>/final-tests-run-log.md`.
7. Stop and ask before any git push.

## Done when
- `verify.csv` shows every check matching.
- §17 was written before the first 13* driver ran.
- Every family has its BH q-values, lead checks and MDEs, and `13_summary.md` lists all tests.
- F13-H reproduces the audit's Python baseline (rows 22 and 26) and its attenuation shares to 3 decimals before any new row is run.
- The master workbook rebuilds without errors.
```

## Sources

**Outside sources opened for this audit**

- BLS, QCEW industry classification: [NAICS 2022 revision](https://www.bls.gov/cew/classifications/industry/naics-2022.htm) and [which NAICS version applies to which years](https://www.bls.gov/cew/classifications/industry)
- [NAICS 2022 code 518210 description and index entries](https://www.naics.com/naics-code-description/?v=2022&code=518210)
- BloombergNEF, [corporate clean-energy buying fell in 2025 (Feb 19, 2026)](https://about.bnef.com/?p=16674)
- Berkeley Lab, [Queued Up: 2026 Edition](https://emp.lbl.gov/publications/queued-2026-edition-characteristics) and [July 1, 2026 release](https://emp.lbl.gov/news/backlog-power-plants-seeking-transmission-grid-connection-eased-somewhat-2025-amidst)
- Berkeley Lab, [2024 U.S. Data Center Energy Usage Report summary](https://newscenter.lbl.gov/2025/01/15/berkeley-lab-report-evaluates-increase-in-electricity-demand-from-data-centers/)
- Fang, Lee and Li (2025), section 4.1.3 on the EPU variables (the project's local copy, `data/raw/_to_delete/Fang Supplement.pdf`)

**Project files checked**

- `data/raw/bls/qcew_2014–2025_518210.csv`, `data/out/state_panel_2015_2025.csv`, `data/ff_panel.csv`, `data/fang_panel.csv`, `data/seds_old_basis.csv`
- `data/eia/eia_generation_state_annual.xlsx` (2025 Final), `data/eia/eia_generators_sep2026.xlsx` (EIA-860M), `data/ff_epri_2023.csv`, `data/receipts/epu.md`
- `results/2026-12-02/finalize/paper_numbers.md`, `results/2026-11-07/extend/` (by-fuel, impact and relevance tables), `results/2026-11-26/fang_focus/tables/ff_analysis_panel_11b.csv`
- `code/R/12_finalize.R`, `code/R/04b_step1_twfe.R`, `code/R/11b_fang_focus.R`, `EXPERIMENTS.md`, `CLAUDE.md`

Audit calculations (job-cell matching, county series, variance shares, gas-price coverage, EPU re-estimation, EIA-860M additions) were run as recorded analysis cells and are available on request.
