# Prompt 11b (follow-up to EXPERIMENTS.md §15), received 2026-11-26

Log each item as a deviation (X8, X9, ...) before running. Same rules as prompt 11: raw data untouched, never impute, BH + lead rule, N on every row, and a plain-English reading under each table. Append everything to 11_summary.md under a "11b" heading.

1. Power measure: rerun P1-P3 with A5 (EPRI 2023 data-center share x 1[year >= 2023], in levels) in place of A7. Keep the A7 rows unchanged; label the A5 rows "post-hoc fix".
2. Sample: replace D4 (state gas price to power) with the 09d term (2015 gas share x Henry Hub), so the all-controls runs keep every state.
3. Influence: leave-one-state-out for P1-P3 (with A5 and with A1). Save a dot plot of beta with each state dropped; label any state that moves beta by more than 1 SE.
4. Positive control: parse the LBNL "RPS & CES Targets and Demand" file back to its earliest year. Rerun wind and wind+solar generation on rps_target at lags 0-5, 2005-latest, two-way FE, clustered by state. Say plainly whether it recovers a positive delayed wind effect.
5. Tax-break file: move dc_incentives_coded.csv to data/hand_coded/ (not gitignored). Set dc_incentive to missing (not "in force") for the 16 low-confidence states, and rerun only the rows that use D6.
6. PDF exports to results/<run date>/fang_focus/: map_data.csv (one row per state, 50 + DC: state, abbr, census_region, census_division, iso, ai_postings_2018, ai_postings_latest, ai_postings_growth_pct, dc_jobs_per1000_2018, dc_jobs_per1000_latest, commercial_sales_growth_pct_2018_latest, epri_dc_share_2023, renew_share_2018, renew_share_latest, wind_solar_gen_growth_pct, gas_gen_growth_pct, battery_mw_latest, rps_target_latest, p1_beta_drop_state) and national_trends.csv (one row per year 2015-latest: U.S. totals for AI postings, data-center jobs, commercial sales, wind+solar generation, gas generation, battery MW). Leave missing values blank.
7. Commit: results, code, notebook, the §15.9 deviation entries and SOURCES.md.

Then, if everything looks good: update the PDF with more images, detailed graphs and visuals, and cite all sources and information, especially those related to the confounding-factors theory.
