# Prompt 11: Fang-focused retest (full, standalone)

Saved 2026-11-25 as received. Use this prompt instead of the earlier `prompt_11_confounders_policies_batteries.md` and `prompt_11_v2_fang_focus.md`. Neither of those has been run.

## 0. Context
Fang's model: ln ET_st = b0 + b1 ln AI_st + b2 ln EPU_st + g' ln X_st + a_s + e_st. ET = SEDS total renewable consumption (billion Btu); AI = AI job postings (AI Index / Lightcast); EPU = state EPU (Baker, Davis & Levy); X = total energy price (SEDS), real GDP, population, EDU (bachelor's per 1,000 aged 18-24, NCSES). State FE, no year FE. 50 states + DC, 2018-2021, N = 204, conventional SEs.

Goals: (1) extend Fang in time to test delays; (2) AI measures of scale (power use, not headcount); (3) add uncontrolled time-varying factors; (4) test "why no effect" stories; (5) DML and Oster as robustness. Learn whether a real link exists once these are handled; don't hunt for significance.

Already done (reuse): 09a Fang cross-check (June 2023 SEDS main old basis; col. 6 = 0.0348 p 0.057 on June 2023, -0.0188 p 0.317 current; trend -0.0419 p 0.121; pet-care placebo 0.298 p 0.003; distillery placebo survives state trends; gap decomposition, bridge). 09b by type (postings -> ln wind exploratory; biomass/biofuels null). 09c impact family null (gas share null). 09d drivers (RPS/CES; resource x LBNL LCOE; resource x ITC/PTC; 2015 gas share x Henry Hub) reused as controls. 09f index null; relevance slope ranks VA 3, TX 7, GA 21; postings and DC jobs barely co-move (2SLS F 0.5, 1.5). Groupings and land moderator null. Queued Up not run (refuses scripted download). Reuse any prompt 10 / earlier prompt 11 results if they exist.

## 1. Rules
Pre-register a new EXPERIMENTS.md section (after 14) with every model, family and decision rule; later changes as deviations (X6+, F28+); post-hoc rows labeled. Finding = BH q < 0.10 within family AND |lead| < 0.5 x |lag| and lead p >= 0.10. Everything is an association. Raw downloads to data/raw/<source>/ with download date in filename + a SOURCES.md line (URL, date). Never edit raw; never impute; every table reports N; re-run comparison spec on reduced samples. Public downloads only; keys in .env never printed; never delete (move to _to_delete/). Code code/R/11*.R (fixest) and code/python/11_*_tables.py; results results/<run date>/fang_focus/{tables,figures}/; notebook notebooks/11_fang_focus.ipynb in 09 style (Question / What we ran / tables / Reading); dated change log in docs/<run date>/; no binaries committed. Unreachable sources: say so, use fallback, continue.

## 2. Step 0
Reproduce: Fang col. 6 June 2023 0.0348 (0.057); current -0.0188 (0.317); + linear trend (June 2023) -0.0419 (0.121); pet-care placebo 0.298 (0.003). Stop if different. Then write predictions before anything else: P1 and P2 near zero, possibly slightly positive at lags 2-3; P3 (ln gas generation) null or small positive; batteries complement solar; postings correlate weakly with EPRI data-center power, commercial load strongly.

## 3. Part A: extend Fang's sample
Panel 2018 -> latest year per variable: AI postings (check AI Index/Lightcast definition across report years, flag breaks); ET and energy price current SEDS; EPU annual mean of monthly state index; real GDP current BEA vintage (note base year); population; EDU NCSES (unpublished years missing); every main spec also without EDU. Specs: Fang col. 6; bridge + linear trend -> + year FE -> AI t-1 -> clustered by state; lead check ln AI(t+1) added to the year-FE, t-1, clustered spec. Distributed lags t..t-3 in the year-FE clustered spec: coefficients, sum with delta-method SE, joint F; for postings, DC jobs and the AI power index.

## 4. Part B: outcomes
Y1 ln ET (SEDS). Y2 ln(wind + solar + geothermal consumption). Y3 ln(wind + solar generation MWh) (EIA-923 / EDB). Y4 renewable share of in-state generation. Y5 ln(gas generation MWh), level. Y6 coal capacity retired (MW) and count of delayed coal retirements by state-year (EIA-860 retired and proposed). Y7 optional LBNL Queued Up new requests (MW) only if downloaded by hand into data/raw/lbnl_queued_up/.

## 5. Part C: AI measures
A1 ln AI postings (tool). A2 ln NAICS 518210 jobs (power user, weak). A3 ln commercial sales MWh (load). A4 ln commercial - ln residential sales. A5 EPRI 2023 data-center share of state electricity x 1(year >= 2023), levels only (EPRI Powering Intelligence 2024 state table, typed with source column). A6 AI tool index: PC1 of standardized A1 and postings per 1,000 workers (report loadings). A7 AI power index: PC1 of standardized DC jobs per 1,000, commercial sales per capita, A4. Caution: A3/A7 contain commercial sales; Y4 results for them are "mechanical risk". Validation (2023 cross-section, Spearman) of A1-A7 against EPRI 2023 DC MWh; PNNL IM3 Data Center Atlas (OSTI 2550666) facility count and footprint; Anthropic Economic Index state AUI (2025); Census BTOS state AI-use 2023-2025 mean (before Nov 2025 wording change). Report 10 states with largest A1 vs EPRI rank gaps.

## 6. Part D: controls
Reuse 09d: rps_target; solar and wind resource x LCOE; resource x ITC/PTC; 2015 gas share x Henry Hub. Add: D3 CDD, HDD, PDSI annual mean (NOAA nClimDiv; drop block if unreachable). D4 gas price to electric power by state (EIA; withheld stay missing). D5 governor party; Democratic and Republican trifecta (NCSL). D6 data-center sales-tax break in force (hand-coded data/raw/dc_incentives/dc_incentives_coded.csv: state, enacted_year, first_effective_year, statute, source_url, confidence, notes; anchors VA 2008, MN 2012, IN 2012, AZ 2013, TX 2013, MI 2015, GA 2018; flag uncertain). D7 retail choice x linear trend. Coverage table by variable and year. Energy price is a possible bad control: every primary spec with and without it.

## 7. Part E: primary tests (family "primary")
Extended sample, year FE, AI t-1, Fang controls + 09d drivers + D3-D7, clustered by state. P1 A7 -> Y3; P2 A7 -> Y1; P3 A7 -> Y5. Report beta, SE, p, 95% CI, lead check, BH q within family. Each three ways: (a) all controls, (b) Fang's controls only, (c) without energy price. Also P1-P3 with A1 in place of A7, side by side.

## 8. Part F: why no effect (exploratory; one BH family each)
F1 delays: Part A distributed lags (A1, A2, A7 on Y1, Y3, Y5). F2 tool vs power user: A6 and A7 in the same regression on Y1, Y3, Y5. F3 saturation: AI x 1(2018 renewable share above median); AI x 1(mostly CAISO or ERCOT); outcomes Y1, Y3. F4 batteries: EIA-860 3_4 Energy Storage (2015-2024) + 860M 2025; battery_per1000 and new_solar_mw (per 1,000 MW); (i) A7 -> batteries; (ii) new_solar_mw_t on battery_per1000_t-1 and reverse; (iii) AI x battery size on Y3. F5 policy channel: rps_target t+1, t+2 on A1 and A7 at t; positive control: wind generation and Y3 on rps_target lags 0-5 (benchmark Deschenes, Malloy & McDonald NBER w31568: RPS raises wind, not solar, mostly ~5 years later). F6 out-of-state buying: 9 census divisions (sum MWh and postings; population-weight controls); P1 and P2 at division-year; exploratory. F7 tax-break first stage: event study of A2 and A3 around adoption; F-statistic; no IV.

## 9. Part G: robustness
G1 state trends on P1-P3. G2 placebos: pet-care and distillery jobs in place of A7 (09 suppression handling). G3 DML (DoubleML, partially linear, first-differenced, grouped 5-fold by state; lasso, RF, GBM, ensemble; controls Fang + 09d + D3-D7 + first lags + year dummies); P1-P3; theta, SE, CI per learner next to FD OLS; caveats ~400 obs, no fix for unmeasured confounders or reverse timing. G4 Oster delta for P1, P2: Fang controls vs all controls; R_max = 1.3 x R-tilde (within R2); formula coded directly. G5 coefficient plot (P1): Fang -> + trend -> + year FE -> + t-1 -> + controls -> + state trends -> DML; 95% CIs; blue #2a78d6 points, grey zero line; N per row.

## 10. Part H: Georgia
Using P1 and P2, Georgia's implied change with CI vs actual change in Y1 and Y3, as in 09 s2_georgia_implied_vs_actual. Georgia profile row for A1, A3, A5, A7: level and rank, 2018 and latest year.

## 11. Deliverables
Notebook notebooks/11_fang_focus.ipynb (Step 0 and predictions; extended Fang, bridge, lead; AI-measure validation; P1-P3; why-no-effect families; robustness; Georgia). Summary results/<run date>/fang_focus/11_summary.md with a 3-5 line reading under every table, number of tests per family, and "Is there a real link?": (a) any AI measure linked to renewables once year effects and delays handled? (b) AI linked to gas or coal instead? (c) which why-no-effect story is best supported? (d) what did DML and Oster add?

Priority: Step 0; Part A; Y1, Y3, Y5; A1, A3, A7 + validation; P1-P3; F1, F2; G1, G2; DML on P1-P3. Then D3-D7, rest of F, Oster, Georgia.
