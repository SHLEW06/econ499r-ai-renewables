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
