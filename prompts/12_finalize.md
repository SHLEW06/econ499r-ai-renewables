# Prompt 12: Finalize the project (replication review response and packaging), received 2026-12-02

Team note (2026-12-02): every mention of "Victor" below means Shunji. The user also asked for an audit of the whole project alongside this prompt.

The review it answers is `docs/reviews/Empirical_Replication_Review.pdf` (20 pages; local copy, PDFs are gitignored). It covers the explainer notebook, so section and table numbers refer to that document.

## Rules
Raw data untouched; never impute. Log every new model in EXPERIMENTS.md (new §16) before running it, labelled post hoc where it is. BH + lead decision rule. N on every row. Results to `results/<run date>/finalize/`. Commit at the end. Don't commit journal PDFs or supplements, the interview transcript, Emory-licensed data or `.env`.

## Part 1: correct wrong or too-strong claims (text only)
Fix wherever they appear (explainer notebook and PDF, `notebooks/11_fang_focus.ipynb`, the 11 and 11b summaries, `paper_numbers.md` notes, CLAUDE.md, README).
1. SEDS 2023 change: drop the "exchange rate / same wind, different yardstick" analogy (a constant rescale drops out of a log model). EIA moved noncombustible renewables (wind, solar, hydro, geothermal) from fossil-fuel-equivalent heat rates (about 8,800-9,500 Btu/kWh, varying by year) to captured energy (3,412 Btu/kWh); those components shrank about 60-65%, biomass and biofuels unchanged; states differ in mix, so each state's growth path changed differently. Same list of sources everywhere.
2. H3 "fails the lead test": replace with "The inverse-distance SDM spillover (−0.161, p 0.035) is not robust across weight matrices and windows, and a clean timing test for it is not available; we do not interpret it." (The border-weight lead, −0.0406 p 0.027, is 48 states, 2015-2023; the inverse-distance timing test has past p 0.760, future p 0.868.)
3. Fang verdict: replace "Fang's data were accurate for the version available then" with: our AI series matches Fang's Table A1; EPU mean 5.38 vs 6.09, gap varies by state-year; GDP chained 2017 vs 2012 dollars; on June 2023 SEDS we recover 0.0348 (p 0.057), about two-thirds of 0.0531; columns 1-2 within 0.002-0.008; remaining gap likely in these controls. List covariates in Fang's columns 1-6.
4. Mediation: the AI-tech coupling index is built from AI, so c′/b is not separately identified; economic density is absorbed by GDP per person, population and state FE by identity. Define the index; say if H2 is appendix-only.

## Part 2: quick checks (register first)
1. Fang column 6 on June 2023 SEDS: (a) without ln EPU; (b) each EPU series in the raw Baker-Davis-Levy file; (c) chained-2012 GDP only if Shunji has placed the archived BEA file in `data/raw/bea_archive/`, else "not run: file not provided". Report how much of the 0.0183 gap each closes.
2. Lagged controls: re-run the 11 primary tests (P1-P3, A5 and A1) and the final Fang-bridge spec with all controls at t−1; separately without contemporaneous GDP per person and energy price.
3. Placebo sample sizes: confirm N = 202 (pet care) and N = 135 (distillery) come from QCEW suppression or zero cells; add a note.

## Part 3: complete the reporting (existing result files only)
Bridge table (sample years, N, controls, clustering per step); "our design" columns for EPU moderation and by type (sample, N, controls, clustering, interaction lag); CI columns for by-type, impact and relevance tables and the state-trends row; BH family size m in every family caption (by type ≈ 42-43; impact 30, list all 15 outcomes; index/groupings 136, define); SEDS decomposition (how the rebuild 0.0137 and k = 2.6 check 0.0216 were built; (0.0137 − (−0.0188)) / (0.0348 − (−0.0188)) = 61%); Fang subgroup audit (N per subgroup, split definitions and sources, complementary groups, 120 vs 76 net-producer state-years); relevance test equation (T = 11 per state); national-drivers model (which drivers vary by state, how Figure 12 is aggregated, K vs T = 11, time-dimension adjusted R²); Georgia attribution (DC jobs per 1,000 in 2015 and 2024, upper CI of the solar-share coefficient, the "at most 25%" arithmetic); variable table (QCEW from 2014, logged variables marked, add education, gas price, wind cost, RPS role); SDM table if kept (β, θ, ρ with CI, SLX vs SDM timing rows, own-state leads, SD of spatial lag ≈ 0.086, why 2023, 48-state inverse-distance check or note); IV if kept (leave-one-out?, levels or rates, cluster-robust F label, Z subscript, OLS electricity row, 0-1 label); Lind-Mehlum if kept (β₁, x_min, x_max, CIs for β₂); learning curve (2035 capacities ≈ 6,959, 7,634, 10,795 GW; fix "twelve combinations" to 3 × 3 = 9 unless a fourth dimension exists).

## Part 4: typos and formatting
Table 1 asterisks; Table 24 star legend and minus signs / `p =` spacing; LBNL expansion; IRENA and OWID glossary entries; "SLX model model"; Moran's I t subscript; Figure 4 axis-title overlap; Figure 3 shows 8 of 9 pairs; Table 14 caption file path; Table 12 scale labels; "Fang" vs "Fang et al." verbs; CO₂ subscript; −0.00372 everywhere; Section 1's "−2.2 to 0.20" is per 1 job per 1,000 workers.

## Part 5: literature and side data
Cite Iqbal, Moharrak, Ahmed & Khurshaid (2026), Frontiers in Environmental Science 14 ("Beyond the AI energy hype? ..."; 50-state TWFE, 2010-2023, NAICS 518210 establishments, no significant link to demand or emissions) and Zhang et al. (2026). Position the contribution as the timing and accounting diagnostics plus the Fang re-test. Epoch AI: report coverage in one paragraph or remove. Queued Up: exploratory row if `data/raw/lbnl_queued_up/` exists, else limitations and future work.

## Part 6: final packaging
1. Rebuild every final notebook and PDF from code; check numbers against `paper_numbers.md`; re-run `code/python/paper_numbers.py` after Part 2.
2. README: question, final answer in three sentences, folder map, reproduction order, data sources (`SOURCES.md`), what's not in the repo and why.
3. Repo hygiene: `.gitignore` covers raw data, `.env`, journal PDFs and supplements, the interview transcript and Emory-licensed files; list any such file already in git history; don't rewrite history without asking Shunji.
4. CLAUDE.md: mark the project final, with the date and what changed in prompt 12.
5. Commit and tag `v1.0-final`; draft (don't publish) a GitHub release note; say which data bundle goes on Drive.
6. Ask Shunji before adding Alexander as a collaborator, making anything public or rewriting history.

## Send back
`results/<run date>/finalize/12_summary.md`: what changed in each part; Part 2 results, each with a 3-line plain reading and how much of Fang's gap it closes; anything not done and why; commit hash and tag.
