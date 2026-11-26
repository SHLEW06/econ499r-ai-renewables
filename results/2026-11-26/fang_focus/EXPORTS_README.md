# Exports for the PDF (prompt 11b, X15)

Built by `code/python/11b_exports.py 2026-11-26` from `tables/ff_analysis_panel_11b.csv`, `data/ff11b_iso.csv` and `tables/x12_leave_one_state_out.csv`. Missing values are blank; nothing is imputed.

## map_data.csv (51 rows: 50 states + DC)
| Column | Definition | Source |
|---|---|---|
| state, abbr | Name and USPS code | |
| census_region, census_division | Census Bureau regions and divisions | `fang_panel.csv`, build script division map |
| iso | ISO/RTO by the X15 capacity rule (EIA-860 2025): ISO with most operable nameplate if ISO share >= 50%; else SERC-other if SERC is the largest NERC region; else none | EIA-860 2025 (`2___Plant`, `3_1_Generator`) |
| ai_postings_2018, ai_postings_latest | AI job postings, 2018 and 2025 | Stanford AI Index (Burning Glass / Lightcast) |
| ai_postings_growth_pct | (latest / 2018 - 1) x 100 | |
| dc_jobs_per1000_2018, dc_jobs_per1000_latest | Private NAICS 518210 jobs per 1,000 workers; 2025 blank where BLS suppresses (AK, ND, SD, WY) | BLS QCEW |
| commercial_sales_growth_pct_2018_latest | Commercial retail electricity sales, % change 2018-2025 | EIA-861 / state panel |
| epri_dc_share_2023 | Data centers' share of state electricity, 2023 (%); blank for AK, AR, DE, MS, VT, WV, DC (not in EPRI's table) | EPRI (2024) Table A1 |
| renew_share_2018, renew_share_latest | Renewable share of in-state utility-scale generation (0-1), 2018 and 2025 | EIA state generation file |
| wind_solar_gen_growth_pct, gas_gen_growth_pct | % change 2018-2025; blank if the 2018 base is 0 | EIA state generation file |
| battery_mw_latest | Operable battery MW (prime mover BA), 2025 | EIA-860 2025 |
| rps_target_latest | LBNL current RPS/CES schedule, larger of RPS and CES (%), 2025 | LBNL (June 2026) |
| p1_beta_drop_state | P1 coefficient (A5, ALL-11b-noD6, wind + solar) with this state left out; blank for states not in that sample (AK, HI, DC) | `tables/x12_leave_one_state_out.csv` |

## national_trends.csv (2015-2025)
Sums over the 51 areas. A total is blank in any year where a state is missing; `n_states_*` gives how many reported. AI postings start in 2018; data-center jobs are blank for 2025 (4 states suppressed).
