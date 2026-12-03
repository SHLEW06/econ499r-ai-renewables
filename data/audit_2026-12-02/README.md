# Audit tables, 2026-12-02

Made in the investor-style audit (Claude Doc "Investor Audit of the ECON 499R AI-and-Renewables Study"). Every table was computed from project files or the FRED downloads in `data/raw/markets/`. Nothing in `data/raw/` was changed.

| File | What it holds | Built from |
|---|---|---|
| `audit_qcew518210_national.csv` | U.S. private NAICS 518210 jobs, establishments and BLS over-the-year % change, 2014-2025 (2022: +20.1%, first NAICS 2022 year) | `data/raw/bls/qcew_*_518210.csv` |
| `audit_county_jobs.csv` | 518210 private jobs in Fairfax and Loudoun (VA) and Fulton and Douglas (GA), 2014-2025; BLS-suppressed cells blank | same |
| `audit_fang_col6_epu_replication.csv` | Independent re-estimate of Fang column 6 under five EPU choices, on June 2023 and current SEDS; matches `results/2026-12-02/finalize/part2_fang_col6_epu.csv` | `data/fang_panel.csv`, `data/seds_old_basis.csv` |
| `capacity_additions_eia860m_sep2026.csv` | Nameplate MW coming online by fuel (solar, wind, batteries, gas) for U.S., VA, GA, TX: operating units by year 2015-2026 (2026 = Jan-Sep) and planned units 2026-2030 | `data/eia/eia_generators_sep2026.xlsx` |
| `index_paths_monthly.csv` | Month-end sector index levels, Nov 30, 2022 = 100. **Moved to `data/local_only/` (not in git; Nasdaq copyright), prompt 13b** | `data/raw/markets/` |
| `index_change.csv` | % change since Nov 30, 2022 and from 2018 to Nov 2022 | same |
| `ai_news_event_days.csv` | Sector return minus market return on four AI news days | same |
| `ai_factor_loadings.csv` | Daily loading on (semiconductors - market), 2018-Nov 2022 vs Dec 2022-2026 | same |
| `physical_vs_market.csv` | Physical change (capacity, prices, output, jobs) next to a related index change; pairings illustrative | EIA-860M, QCEW, FRED |

Descriptive only. Prompt 13 (`prompts/13_final_tests.md`) re-runs the formal versions with pre-registration in `EXPERIMENTS.md` §17.
