# ECON 499R Final Report: Does AI Growth Change Renewable Energy?

Plain-language version for presenting · Dec 2, 2026 · @Shunji

## The question and the short answer

**Question.** When AI grows in a U.S. state (more data-center jobs, more AI job postings, more data-center electricity use), does that state use or build more renewable energy? What does that mean for Georgia?

**Short answer, in three sentences.**

1.  Across 50 states from 2015 to 2024, states where AI grew faster did **not** add renewable energy faster, and no AI measure passes both our significance test and our timing test.

2.  The one published positive result for U.S. states (Fang, Lee & Li, 2025) holds only in an older release of EIA's energy data and in a short 2018–2021 window; with current data or a longer window it turns slightly negative and insignificant.

3.  The data can rule out **large** effects on total renewable use, but not **moderate or slow** effects on wind and solar, or effects concentrated in a few states such as Virginia, because AI's power build-out mostly began after 2022 and renewables take years to connect.

**One line for a title slide:** AI and renewables are both growing fast, but they are not growing in the same states at the same time, at least not yet and not in data we can see.

Everything below is an *association*, not proof of cause, and every number comes from paper_numbers.md (the project's master list).

## What we measured

We follow the 50 states (plus DC where Fang et al. use it) every year from 2015 to 2024, and to 2025 where the data exist. The hard part is AI itself: **there is no meter that records "AI electricity" by state and year**, so every AI variable is a stand-in (a *proxy*).

**Outcomes: what AI might change**

- **Total renewable energy use** (EIA State Energy Data System, SEDS): wind, solar, hydro, geothermal and biomass. This is Fang et al.'s outcome.

- **Wind + solar generation** (EIA): the cleanest measure of *new* renewables.

- **Renewable share** of each state's in-state generation.

- **Gas generation**, to check whether AI load is met by gas instead.

**The AI stand-ins, and what each really counts**

| AI measure                                                     | What it really counts                                                                          | Years                                  | Matches data-center power?                                      |
|----------------------------------------------------------------|------------------------------------------------------------------------------------------------|----------------------------------------|-----------------------------------------------------------------|
| Data-center jobs per 1,000 workers (BLS QCEW, industry 518210) | Everyone working in hosting and data processing                                                | 2015–2024                              | Partly (rank correlation 0.62 with EPRI's 2023 data-center MWh) |
| AI job postings (Stanford AI Index / Lightcast)                | Demand for AI *talent*                                                                         | 2018–2025                              | Weakly (0.51)                                                   |
| "AI power index" (built from jobs and commercial electricity)  | In practice, commercial electricity use: data-center jobs got almost no weight (loading −0.08) | 2015–2025                              | No (0.16)                                                       |
| EPRI data-center share of state electricity                    | Actual data-center power, but for **2023 only**                                                | One year, used as "share × after 2022" | Yes, but one snapshot, driven by Virginia (25.6%)               |

The pattern in this table is the project's central problem: the measures that change over time don't track data-center power well, and the one that tracks power doesn't change over time.

**Controls** (other things that move renewables): energy prices, GDP, population, education, economic policy uncertainty, and national drivers such as state renewable mandates (RPS), falling wind and solar costs, federal tax credits and gas prices.



*Figure 2. Where data-center power is, and where wind and solar grew.*

## The model, explained simply

The model asks one question: **when a state's AI grows faster than usual, do its renewables also grow faster than usual?** Everything else is about making that comparison fair.

**Fang et al.'s model (the benchmark we test)**

\ln(\text{Renewables})\_{st} = \beta \ln(\text{AI})\_{st} + \gamma' \ln(\text{Controls})\_{st} + \alpha_s + \varepsilon\_{st}

- *s* is a state and *t* a year. The αₛ term (state fixed effects) compares each state **with itself** over time, so Iowa's wind and Virginia's data centers don't get compared head to head.

- Because both sides are in logs, β reads as a percentage: **β = 0.05 means a 10% rise in AI goes with a 0.5% rise in renewable use.**

**Our version adds three fair-comparison fixes**

\ln(\text{Renewables})\_{st} = \beta \ln(\text{AI})\_{s,t-1} + \gamma' \text{Controls}\_{st} + \alpha_s + \lambda_t + \varepsilon\_{st}

1.  **Year effects (λₜ).** Between 2018 and 2025, AI postings rose 5.3× and national wind + solar 2.3×. Anything that grows nationally will "predict" renewables. Year effects compare states *against each other in the same year*, which removes the shared national trend.

2.  **AI one year earlier (t−1).** A cause should come before its effect.

3.  **Errors grouped by state.** Years within one state aren't independent, so we don't count them as separate evidence.



*Figure 1. Everything rose together, which is why year effects are needed.*

**Two honesty checks**

- **The timing (lead) test.** Next year's AI can't cause this year's renewables. If *future* AI "predicts" renewables as strongly as *past* AI, the link reflects which states were already on a renewables path, not AI. Our rule: the lead must be less than half the lag and not significant.

- **Correcting for many tests (BH).** Run 20 tests and one will look significant by luck. We require a false-discovery-adjusted q \< 0.10 within each family of tests.

**Placebos** show why these checks matter. In Fang et al.'s setup, pet-care jobs "predict" renewables (+0.298, p 0.003), and distillery jobs do too. Anything that grows over time can look like a cause.

## Result 1: Fang et al.'s positive result, replicated, then fading

We rebuilt Fang et al.'s data and got about two-thirds of their headline number from the same EIA release. With current EIA data, or with more years, the number turns slightly negative and insignificant.



*Figure 4. The replication ladder: each step changes one thing.*

**What matched.** Our AI postings series matches Fang et al.'s Table A1 (mean 7.701 vs 7.700, SD 1.479 vs 1.480). Their simpler columns 1–2 come within 0.002–0.008 of ours.

**What didn't.** Their column 6 is +0.0531. On the June 2023 EIA release they used, we get +0.0348 (p 0.057, N = 204). On today's EIA data the same model gives −0.0188 (p 0.317).

**Why it moved: EIA changed its accounting in 2023.** EIA used to count each kWh of wind, solar, hydro and geothermal as if a fossil plant had made it (8,767–9,314 Btu per kWh over 2015–2021). It now counts the electricity's own energy (3,412 Btu per kWh), so those sources shrank by 61–63% while biomass didn't change. States with more wind and solar shrank more, so each state's growth path changed differently, and that is what moves the slope. About 61% of the move from +0.035 to −0.019 comes from this change; the other 39% comes from later data revisions.



*Figure 5. The accounting change, and how unevenly it hit states.*

**The part we can't explain.** A gap of 0.0183 remains between our +0.0348 and Fang et al.'s +0.0531. Swapping in each policy-uncertainty (EPU) series doesn't close it: the national series closes 12%, and the others move us further away. GDP in 2012 dollars (theirs) vs 2017 dollars (ours) is the one input left untested, because the archived BEA file was never obtained.

**Problems inside the paper itself.** Their supplement's Table B1 columns 1–2 are identical in every cell; their reported EPU mean (6.09) doesn't fit their own regression constants (which imply about 5.3); and their net-producer rule gives 76 producer state-years where ours gives 120.

**Fang et al.'s result needs two things at once:** no year effects, and the short 2018–2021 window on the old data. Extended to 2018–2024, their own model gives −0.025 (p 0.048), and that fails the timing test. Our design gives −0.048, with a 95% interval of −0.107 to +0.011. In plain words: a 10% rise in AI postings goes with somewhere between a 1.1% fall and a 0.1% rise in renewable use, and Fang et al.'s +0.5% lies outside that range.

## Result 2: better AI measures, still no effect

Across ten main tests, no AI measure passes both the multiple-testing check and the timing test. The one row that is significant fails the timing test.



*Figure 6. Scorecard of the main tests.*

**What each test shows**

- **Data-center jobs → renewable share (2015–2025, N = 550):** −0.0101 (p 0.100). Next year's jobs "predict" it more strongly (−0.021, p 0.007), and with both in the model last year's jobs drop to about zero. That pattern points to which states got data centers, not to data centers changing renewables.

- **"AI power index" → wind + solar, total renewables, gas (2018–2024):** +0.012, +0.011 and +0.016, all with q = 0.92. Only 33 states enter, because EIA withholds state gas prices paid by power plants. The wind + solar result is fragile: dropping North Dakota gives +0.36, dropping Virginia gives −0.11.

- **EPRI data-center share × after 2022:** all three outcomes null (q 0.54), and Virginia is the one state that moves the estimate by more than one standard error.

- **AI postings → total renewables, all controls:** −0.090 (q 0.037), the only significant row. Next year's postings give −0.111 (p 0.006), so it fails the timing test.

- **New renewable capacity:** +70.8 MW per unit of AI (p 0.033) in raw megawatts, but 1.00 (p 0.616) once scaled by state size. Big states have more of everything.

- **Controls measured a year earlier, or dropped** (a check the replication review asked for): nothing changes.

- **Placebos still "work" in the same setup:** pet-care jobs predict wind + solar (p 0.006) and distillery jobs predict total renewables (p \< 0.001). Our year effects remove the national trend, but not every state-specific trend.

**What the data can and cannot rule out**

| Question                                                    | Answer                                                                                                                                                            | Basis                                |
|-------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| Did data-center growth raise renewable *share* by a lot?    | **No.** A typical within-state rise in data-center jobs (0.52 per 1,000 workers) goes with −1.2 to +0.1 percentage points                                         | 95% interval, N = 550                |
| Did AI raise total renewable *use* by Fang et al.'s amount? | **No.** 10% more postings goes with −1.1% to +0.1% (Fang et al.: +0.5%)                                                                                           | 95% interval, N = 300                |
| Did AI raise *wind + solar* moderately?                     | **Can't tell.** Intervals are wide; for a Virginia-sized data-center share, only an effect near 0.9 log points (wind + solar roughly 2.5×) would reliably show up | Minimum detectable effect, 80% power |
| Is the effect concentrated in a few states?                 | **Can't tell.** Results swing when Virginia or North Dakota is dropped                                                                                            | Leave-one-state-out                  |

**Bottom line:** the design rules out large effects on total renewable use. It can't rule out moderate or slow effects on wind and solar, or effects concentrated in a few states.



*Figure 3. A descriptive picture of the null: Virginia, the top data-center state, gained little wind and solar.*

## Why we see no effect

The most likely reason is timing: AI's power build-out started in late 2022, and the renewables it might trigger take five or more years to plan and connect. A weak AI measure is the second reason. The statistical model is the least likely culprit.



*Figure 14. Three explanations, ranked.*

**1. Timing and design (most likely)**

- ChatGPT launched on November 30, 2022. Our outcome data end in 2025, and most AI-measure years end in 2024.

- Large AI data centers take about one to 3.6 years from construction to operation ([Epoch AI](https://epoch.ai/data/ai-data-centers)). New power plants take longer: for projects built in 2025, the median time from grid-connection request to operation was over five years ([LBNL Queued Up 2026](https://emp.lbl.gov/queues)).

- Even a policy we *know* works shows the same lag. Most renewable capacity driven by state renewable mandates (RPS) arrives about five years after adoption ([Deschenes, Malloy & McDonald, 2023](https://www.nber.org/papers/w31568)). Our design does not recover that known delayed wind effect, which tells us the design itself struggles with slow effects.

- The lead is about as large as the lag almost everywhere, and placebo industries "predict" renewables. Both point to selection: data centers go to states that were already on a path, not the other way round.



*Figure 8. Why 2015–2024 is probably too early.*



*Figure 7. The timing test, explained.*

**2. The AI measure (likely)**

- Nothing both tracks data-center power and changes every year (Figure 13). Data-center jobs don't even predict commercial electricity use per person (−0.00372, p 0.764), so jobs are a weak stand-in for power.

- Clean-power contracts cross state lines. A data center in Virginia can buy wind from Texas, so in-state renewables can miss AI's purchases entirely.

**3. The statistical model (least likely)**

- Two-way fixed effects, first differences, state trends, census divisions, spatial models and double machine learning (DML) all agree. One post-hoc DML signal on total renewables (+0.05 to +0.07, 32 states) was not confirmed by regular regression, so we treat it as noise.

- A fancier model can't fix a measure, or a time window, that misses the effect.

## Georgia

Georgia now ranks third in data-center jobs per worker, and its solar share rose from 0.1% to 7.7% of generation between 2015 and 2025, but our models attribute almost none of that rise to AI. Its utility plans to meet the new data-center load mostly with gas.



*Figure 9. Georgia's generation mix, 2015 vs 2025.*

**Demand is real, and mostly still ahead.** Data-center jobs rose from 2.01 to 5.04 per 1,000 workers (2015–2024), taking Georgia from 22nd to 3rd. Georgia Power's signed large-load commitments grew from 3,600 MW at the October 2023 plan update to 15,600 MW across 32 customers by June 30, 2026, with a pipeline of 84,800 MW including prospects. Only 8,700 MW of those commitments are scheduled by winter 2028/29.



*Figure 10. Georgia's data-center demand.*

**How Georgia Power plans to supply it.** The 2025 Integrated Resource Plan (approved July 15, 2025) forecasts about 8,200 MW of load growth, keeps about 1,100 MW of coal running longer, adds 1,323 MW of new gas and oil turbines, and asks for up to 4,000 MW of renewables by 2035. In December 2025 the Public Service Commission certified about 9,885 MW, roughly two-thirds gas.

**How much of solar's rise could AI explain?** At most about 25%, and probably far less. Data-center jobs rose 3.07 per 1,000 workers; the model's 95% interval allows AI to explain between −1.9 and +1.8 points of an actual +7.6-point rise. 1.8 ÷ 7.6 ≈ 25%, and that is the most AI-friendly end of the interval. The best estimate has the opposite sign.



*Figure 11. Georgia: actual solar rise vs. what AI could explain.*

**What drove solar instead.** Most likely the national forces that lifted solar everywhere: falling costs, federal tax credits and gas prices. Our national-drivers model built from those (plus state mandates, which Georgia lacks) reproduces the year-to-year national pattern with a correlation of 0.95. Utility-scale solar costs fall by about 24% for each doubling of global capacity; our central projection reaches about \$37/MWh by 2035 (range \$15–\$50 across 12 scenarios).



*Figure 12. Solar cost projection to 2035.*

**Two Georgia caveats.** Georgia Power's 2024 quarterly large-load reports were not obtained. Our expert interview (Georgia Tech) can be quoted only with the interviewee's consent; until then, paraphrase without a name, and use EIA's 7.7% solar figure rather than the 15% mentioned in conversation.

## What we saw, what it implies, and what we still don't know

The honest summary: we see no link *yet*, we can explain most of why, and the open question is whether a link appears once AI's power build-out has had time to reach the grid.

| What we saw                                                                  | What it implies                                                            | What we don't know                                                                        |
|------------------------------------------------------------------------------|----------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| No AI measure passes both checks (2015–2024)                                 | No large, fast effect on renewables at the state level                     | Whether a slow effect shows up after 2025                                                 |
| Fang et al.'s +0.053 depends on old EIA accounting and a short window        | Published AI-renewables links can be artifacts of data versions and trends | Why 0.0183 of their number still can't be reproduced                                      |
| Future AI "predicts" renewables as well as past AI                           | Data centers locate in states already building renewables (selection)      | How much of the siting choice is driven by cheap clean power                              |
| Data-center jobs don't predict commercial electricity use                    | Jobs and postings measure people, not power                                | Each state's true data-center MWh by year                                                 |
| Georgia: data-center load is met mostly by gas; solar rose for other reasons | Near-term AI load pulls gas first                                          | Whether Georgia's renewables requests (up to 4,000 MW by 2035) are driven by AI customers |

**Is there truly no relationship? Four possibilities, with where each idea comes from**

1.  **No relationship in the short run, because AI load is met with gas first.** This fits Georgia's plans (about two-thirds of the 9,885 MW certified in December 2025 is gas). Nationally, gas capacity waiting to connect jumped 86% in 2025 to 253 GW while solar, storage and wind in the queue fell ([LBNL Queued Up 2026](https://emp.lbl.gov/news/backlog-power-plants-seeking-transmission-grid-connection-eased-somewhat-2025-amidst)). Gas plants can be built and dispatched around the clock; a data center needs power every hour.

2.  **A real relationship that crosses state lines, through contracts.** Big AI companies buy renewable power on paper, often from projects in other states. Google has matched 100% of its annual electricity with renewable purchases since 2017 ([Google](https://sustainability.google/progress/)), and Meta reports doing the same since 2020 ([Trellis](https://trellis.net/article/meta-2026-sustainability-report/)). A state-level design credits those wind farms to Texas or Iowa, not to the data center's state. Annual matching also doesn't prove the renewables were *new* because of AI.

3.  **A real relationship that is just too recent.** See the timeline in Figure 8. If this is right, the same test run on data through about 2030 should show something.

4.  **A relationship our AI measures blur.** Measurement error works in both directions here:

    - *Overstating AI:* postings and data-center jobs include ordinary cloud hosting, and AI talent clusters in California, New York and Washington, not where the computing runs.

    - *Understating AI:* a giant campus draws huge power but employs relatively few people, BLS suppresses small cells, and some AI computing sits in firms classified under other industries.

    - Random noise in the AI variable pushes estimates *toward zero*. That makes a real but modest effect harder to see, which is why the measure matters more than the model.

**Our ranking:** possibility 3 (too recent) and possibility 4 (blurred measure) together are most likely; possibility 1 is likely true for Georgia right now; possibility 2 is plausible but our data can't test it.

## A better AI variable, DML, and the last tests worth running

If you run anything else, change *what you measure*, not *how you model it*: at most two short, pre-registered, exploratory tests, described below.



*Figure 13. Where each candidate AI measure sits.*

**Should we add DML or other machine learning? No.** Three reasons:

1.  We already ran it: double machine learning with four learners, first differences and folds grouped by state agrees with the regression nulls.

2.  DML makes the *controls* more flexible. It does nothing about an AI variable that measures the wrong thing, or a window that ends too early, which are our two real problems.

3.  With about 50 states and 7–11 years, the machine-learning step is noisy: in our own runs one learner gave p = 0.009 and another p = 0.106 on the same question. That adds noise and complexity, not insight. Keep the existing DML as one robustness line in the appendix.

**Should we use AI *usage* data (Anthropic, Google, search trends)? No, not for this question.** Usage shows where people *use* AI; the electricity is drawn where the AI is *computed*, often states away. Usage data are also recent snapshots, not a 2015–2024 panel. We already used the Anthropic Economic Index once, to check our postings measure (rank correlation 0.60); that is the right role for it.

**Should we combine several weak measures into one index? No.** We tried: the "AI power index" ended up measuring commercial electricity use, because data-center jobs got almost no weight. Averaging measures of the wrong thing doesn't make the right thing.

**The two tests worth running, if you have about a week**

|                 | Test A: change the outcome (recommended first)                                                                                | Test B: change the AI measure                                                                                     |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| Idea            | Use renewable projects *requesting* grid connection, which react within a year, instead of plants that operate 5+ years later | Use electricity that a hyperscaler reports for each of its campuses, a real power measure that changes every year |
| Data            | LBNL Queued Up data file (public, CC BY 4.0), state × year MW of solar, wind and gas requests                                 | Meta's sustainability data index, which lists MWh per data-center campus per year                                 |
| Model           | Same as ours: AI a year earlier, state and year effects, clustered errors, lead test, BH                                      | Same model; with few campus states, also show a simple before/after-opening chart                                 |
| What it answers | Did AI growth trigger *plans* for renewables (or gas) that our 2015–2025 generation data can't show yet?                      | Does a direct power measure tell a different story from jobs and postings?                                        |
| Main limits     | Most requests are later withdrawn; utilities outside organized markets (like Georgia Power) report less                       | One company only; only the states where it has campuses; campuses are sited where power is cheap (selection)      |

Register both in EXPERIMENTS.md before running, label them post hoc, and report them whatever they show. If both are null, that strengthens the "too early and blurred" explanation; if Test A is positive, it is the best lead for future work, not a finding.

## How this fits the literature

Papers that find AI *helps* renewables mostly use short panels, no year effects and no timing tests; the newest U.S. work that measures data centers directly finds no link, as we do.

| Strand                                    | Key papers                                                                                                                                                                                                                                                                              | What they find                                                                                                                                                       | Method and its weak spot                                                                                                                | How we use it                                                           |
|-------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| AI → energy transition                    | [Fang, Lee & Li (2025)](https://ideas.repec.org/a/eee/renene/v246y2025ics0960148125006317.html), *Renewable Energy* 246; [Zhang, Ji, Dou & Hao (2026)](https://pure.bit.edu.cn/en/publications/blessing-or-peril-the-impact-of-artificial-intelligence-on-the-en/), *Applied Economics* | Positive: AI raises renewable use (51 U.S. areas, 2018–2021) or the energy transition (261 Chinese cities)                                                           | State or city fixed effects, mediation and spatial models; short windows; no lead test or placebo                                       | Our benchmark (Fang) and the timing and spatial ideas we tested (Zhang) |
| Data centers → demand and emissions       | [Iqbal, Moharrak, Ahmed & Khurshaid (2026)](https://www.frontiersin.org/journals/environmental-science/articles/10.3389/fenvs.2026.1939591/full), *Frontiers in Environmental Science* 14                                                                                               | No positive link between data-center establishments and electricity demand or emissions (50 states, 2010–2023)                                                       | Two-way fixed effects on Census establishment counts in industry 518210; they flag the same proxy problem (counts ignore size and load) | Independent confirmation with a different data source                   |
| Data centers → prices and grid investment | Meeks et al. (2026), "Who pays for data center growth?" (MIT CEEPR); Watten, Bistline & Blanford (2026, EPRI)                                                                                                                                                                           | Meeks et al.: residential rates +2.1% after data-center entry, with effects that build over several years; EPRI: prices and data-center growth negatively correlated | Utility-level event studies built on facility entry dates from paid databases                                                           | Shows the right design (facility timing) and that effects arrive slowly |
| Sizing data-center power                  | [LBNL (2026), *Data Center Energy Usage Report: 2025 Update*](https://eta-publications.lbl.gov/publications/united-states-data-center-energy-2025); EPRI (2024); [Epoch AI](https://epoch.ai/data/ai-data-centers)                                                                      | Data centers could use 9.5–15.3% of U.S. electricity by 2030 (reference case 11.8%)                                                                                  | National bottom-up models; state shares for one year; large AI campuses only                                                            | Context, and the source of our EPRI measure                             |
| Slow policy effects and modern DiD        | [Deschenes, Malloy & McDonald (2023)](https://www.nber.org/papers/w31568), *Resource and Energy Economics* 75; Callaway & Sant'Anna (2021); Callaway, Goodman-Bacon & Sant'Anna (continuous-treatment DiD)                                                                              | Most RPS-driven capacity arrives about 5 years after adoption                                                                                                        | Staggered-adoption designs that handle effects that grow over time                                                                      | Why our design misses slow effects, and the fix for future work         |

**What this project adds**

1.  A re-test of the only U.S. state-level AI–renewables paper, showing its result depends on an EIA data version and a short window.

2.  Timing (lead) tests and placebos, which the positive papers skip and which flag selection.

3.  An accounting diagnostic: how EIA's 2023 change alone moves a published estimate.

4.  A plain statement of what can and can't be ruled out, plus a Georgia case built from utility filings.

## Limitations and future work

The biggest limits are the AI measure and the time window; the most useful next step is the same question rerun with facility-level power data around 2030.

**Limitations**

- **AI measure.** No public state-by-year measure of data-center electricity exists for 2015–2024; every proxy measures people, hosting or one year.

- **Window.** AI's power build-out began in late 2022; outcomes end in 2025.

- **Design check.** Our two-way fixed-effects setup doesn't recover the known delayed effect of state renewable mandates, so it may miss slow AI effects too.

- **Geography.** Clean-power contracts cross state lines; state boundaries are the wrong unit for contract-driven renewables.

- **Sample.** The all-controls tests use 32–33 states because EIA withholds state gas prices paid by power plants.

- **Replication gap.** 0.0183 of Fang et al.'s estimate is unexplained; the 2012-dollar GDP check was not run.

- **Missing documents.** Georgia Power's 2024 quarterly large-load reports, and the Queued Up data (not downloaded).

- **Everything is an association.** Nothing here is a causal estimate.

**Future work**

1.  Rerun this exact design around 2030, when post-2022 AI load and its contracts have had time to show up.

2.  Use the two tests in the previous section (grid-connection requests; campus-level electricity).

3.  Use hourly grid data (EIA-930 balancing-area demand and generation) to see what actually ramps up when a large data center comes online.

4.  Use facility entry dates with a staggered-adoption or continuous-treatment difference-in-differences design, as Meeks et al. do for prices and Deschenes et al. do for renewable mandates.

5.  Follow the contracts: link hyperscaler power purchase agreements to the projects they fund, wherever those projects are.

## Figure guide for the presentation

Thirteen slides, one figure each, carry the whole talk; the "say" column is notecard material, not slide text. All figures are 16:9 PNGs in final_report/figures/ and are rebuilt by final_report/make_figures.py.

| Slide                                 | Show            | Say (one line)                                                                                                   |
|---------------------------------------|-----------------|------------------------------------------------------------------------------------------------------------------|
| 1\. Question                          | Title only      | Does AI growth change how much renewable energy states use or build?                                             |
| 2\. Two booms                         | Fig. 1          | Both grew fast nationally, so a national chart can't show cause.                                                 |
| 3\. Where                             | Fig. 2          | Data-center power is concentrated; wind and solar grew where it's windy and sunny.                               |
| 4\. The comparison                    | Fig. 7          | We compare states with themselves, in the same year, and check that the future doesn't "predict" the past.       |
| 5\. The benchmark                     | Fig. 4          | Fang et al.'s +0.053 shrinks to +0.035 on their data and turns negative on today's data.                         |
| 6\. Why it moved                      | Fig. 5          | EIA's 2023 accounting change shrank wind and solar unevenly across states.                                       |
| 7\. Our results                       | Fig. 6          | No AI measure passes both checks.                                                                                |
| 8\. A picture of the null             | Fig. 3          | Virginia, the top data-center state, added little wind and solar.                                                |
| 9\. Why no effect                     | Fig. 14         | Timing first, measurement second, model last.                                                                    |
| 10\. Too early                        | Fig. 8          | Renewables triggered in 2023 would arrive around 2028.                                                           |
| 11\. The measure problem              | Fig. 13         | No public measure both tracks AI power and changes every year.                                                   |
| 12\. Georgia                          | Figs. 9 and 10  | Demand is real and growing; supply so far is mostly gas.                                                         |
| 13\. Georgia's solar, and what's next | Figs. 11 and 12 | AI explains at most a quarter of solar's rise; costs are the bigger story. Rerun around 2030 with facility data. |

The course rules say no speaker notes on slides and minimal slide text, so put each slide's title as its finding (as the figures already do) and keep the numbers on the notecards.

## What to keep and what to cut

Keep the Fang re-test, the timing diagnostics and Georgia; move everything from the Zhang-style extensions into an archive; and consider publishing the final version as a fresh, small repository. Nothing has been moved or deleted yet.

**In the final paper and talk**

| Keep (main text)                                   | Appendix, one line each                                | Drop from the story                                                  |
|----------------------------------------------------|--------------------------------------------------------|----------------------------------------------------------------------|
| Fang replication and bridge                        | Spatial Durbin spillover (not robust; not interpreted) | Mediation (H2): the index is built from AI itself                    |
| EIA accounting change                              | Instrumental variable (first stage too weak, F = 2.81) | U-shape test                                                         |
| Main tests with three AI measures, timing test, BH | DML and Oster checks                                   | Most of the 09 extension families (by type, impact, groupings, land) |
| What we can rule out (intervals and MDE)           | National-drivers model                                 |                                                                      |
| Why no effect (ranked)                             | Placebos and the RPS check                             |                                                                      |
| Georgia case and solar cost                        | Fang subgroup audit                                    |                                                                      |

**In the project folder (≈ 2.7 GB today, mostly data/ 1.6 GB and release/ 0.8 GB)**

| Keep                                                                    | Archive (move, don't delete)                                         |
|-------------------------------------------------------------------------|----------------------------------------------------------------------|
| README.md, SOURCES.md, EXPERIMENTS.md, CLAUDE.md                        | prompts/, logs/, docs/\<date\>/ run logs                             |
| results/2026-11-25/, 2026-11-26/, 2026-12-02/ (incl. paper_numbers.md)  | results/2026-11-02 to 2026-11-09 (superseded)                        |
| code/R/11\*.R, 12_finalize.R, load_panel.R, packages.R, 04h\*\_fang\*.R | code/R/04c_step2_mediation.R, 04d\*, 04e\*, 09\*                     |
| code/python/paper_numbers.py, 11\*, 12_part3_tables.py, data builders   | Older report builders and workbook scripts                           |
| notebooks/11_fang_focus.ipynb, the explainer                            | notebooks/04\*, 09_extend.ipynb                                      |
| final_report/ (figures and their script)                                | outputs/ reports dated before Dec 2, econ499r_starter/, \_to_delete/ |
| data/ processed panels + MANIFEST.csv                                   | release/ zips (the Dec 2 bundle lives on Drive)                      |

**Decision for you: the public repository.** The GitHub repo is public, and its history still contains the Grijalva interview transcript, the Zhang et al. PDF and the methods memo, even though the v1.0-final files don't. Consent to quote the interview isn't confirmed. The simplest fix that also gives you a slim project: start a **new repository** containing only the "keep" column (no old history), then make the old one private or delete it. People who already cloned the old one keep their copies either way.

## Sources

All estimates come from the project's results/2026-12-02/finalize/paper_numbers.md (210 rows, each traced to a result file), 12_summary.md and part3_reporting.csv. Outside sources used in this report:

**Papers**

- Fang, Y., Lee, C.-C. & Li, X. (2025). [Assessing the impact of artificial intelligence on the transition to renewable energy? Analysis of U.S. states under policy uncertainty](https://ideas.repec.org/a/eee/renene/v246y2025ics0960148125006317.html). *Renewable Energy* 246. doi:10.1016/j.renene.2025.122969

- Zhang, S., Ji, R., Dou, W. & Hao, Y. (2026). [Blessing or peril? The impact of artificial intelligence on the energy transition: evidence from China](https://pure.bit.edu.cn/en/publications/blessing-or-peril-the-impact-of-artificial-intelligence-on-the-en/). *Applied Economics*.

- Iqbal, K., Moharrak, M., Ahmed, A. & Khurshaid (2026). [Beyond the AI energy hype? Data-center-related establishment growth, electricity demand, and emissions across U.S. states](https://www.frontiersin.org/journals/environmental-science/articles/10.3389/fenvs.2026.1939591/full). *Frontiers in Environmental Science* 14, 1939591.

- Deschenes, O., Malloy, C. & McDonald, G. (2023). [Causal effects of renewable portfolio standards on renewable investments and generation](https://www.nber.org/papers/w31568). *Resource and Energy Economics* 75 (NBER WP 31568).

- Meeks et al. (2026). *Who pays for data center growth?* MIT CEEPR working paper (project file).

- Watten, Bistline & Blanford (2026). *Have data centers raised your electric bill? Causal evidence from the United States.* EPRI (project file).

**Data and reports**

- EIA, [Changes to the State Energy Data System](https://www.eia.gov/state/seds/seds-change/index.php) (captured-energy method, Oct 2023).

- LBNL, [United States Data Center Energy Usage Report: 2025 Update](https://eta-publications.lbl.gov/publications/united-states-data-center-energy-2025) (June 2026).

- LBNL, [Queued Up: 2026 Edition](https://emp.lbl.gov/queues) and [summary of 2025 queue changes](https://emp.lbl.gov/news/backlog-power-plants-seeking-transmission-grid-connection-eased-somewhat-2025-amidst).

- Epoch AI, [AI Data Centers hub](https://epoch.ai/data/ai-data-centers) and [Frontier Data Centers Hub announcement](https://epoch.ai/blog/introducing-the-frontier-data-centers-hub/).

- Google, [Sustainability progress](https://sustainability.google/progress/); Meta, [2025 Environmental Data Index](https://sustainability.atmeta.com/asset/2025-environmental-data-index); [Trellis on Meta's 2026 report](https://trellis.net/article/meta-2026-sustainability-report/); [DCD on Meta's per-campus electricity](https://direct.datacenterdynamics.com/en/news/meta-data-center-electricity-consumption-hits-14975gwh-leased-data-center-use-nearly-doubles).

- Georgia Power, Large Load Economic Development Report Q2 2026 (Georgia PSC Docket 55378) and 2025 Integrated Resource Plan (Docket 56002), in data/raw/georgia/.

- EIA net generation by state (1990–2025), BLS QCEW, Stanford AI Index / Lightcast, EPRI (2024) state data-center shares, as documented in SOURCES.md.
