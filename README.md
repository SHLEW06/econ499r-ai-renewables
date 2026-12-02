# Artificial Intelligence and Renewable Energy in U.S. States, 2015–2025

**ECON 499R · Emory University · Fall 2026**
Shunji Lewandowski (modeling) and Alexander Hendricks (data and finance) · Advisor: Prof. Fohlin

> Every result here is an **association**. Nothing in this repository shows that AI causes a change in energy use or renewable energy.

**Status: final (v1.0, 2026-12-02).** The last round of changes answers an external replication review (prompt 12; [`results/2026-12-02/finalize/12_summary.md`](results/2026-12-02/finalize/12_summary.md)).

## The question

Do U.S. states where AI-related activity grows faster use more renewable energy? Fang, Lee and Li (2025, *Renewable Energy* 246, 122969) report that states with more AI job postings consumed more renewable energy in 2018–2021. Zhang et al. (2026, *Applied Economics*) report that AI goes with lower energy use, higher efficiency and a cleaner energy mix across 261 Chinese cities. We re-test Fang et al.'s result on 50 states, and test Zhang et al.'s three hypotheses on the same state panel.

## The answer, in three sentences

Fang et al.'s positive association needs both the 2018–2021 window on EIA's June 2023 SEDS release and the absence of year effects: on current SEDS the same model gives −0.019 (p 0.317), and extended to 2018–2024 it gives −0.025 (p 0.048). No AI measure we tried (job postings, data-center jobs, EPRI's data-center electricity share, a commercial-load index) shows a robust association with wind and solar, total renewables or gas once year effects and timing are handled; leads predict as well as lags, and unrelated industries (pet care, distilleries) "predict" renewables in the same models. We read this as a null for 2015–2024 with weak AI proxies and a short post-boom window, not as proof that AI has no effect.

## Where things are

| Path | Contents |
|---|---|
| [`outputs/ECON499R_Explained_2026-12-02.pdf`](outputs/ECON499R_Explained_2026-12-02.pdf) | Plain-English walkthrough of every model, every number traced to a result file |
| [`outputs/ECON499R_FangFocus_Report_2026-12-02.pdf`](outputs/ECON499R_FangFocus_Report_2026-12-02.pdf) | The Fang-focused retest (prompts 11 and 11b) |
| [`results/2026-12-02/finalize/paper_numbers.md`](results/2026-12-02/finalize/paper_numbers.md) | Every estimate the paper cites, with source file and row |
| [`results/2026-11-25/fang_focus/11_summary.md`](results/2026-11-25/fang_focus/11_summary.md) | Summary of the Fang-focused retest, with corrections |
| [`EXPERIMENTS.md`](EXPERIMENTS.md) | Pre-registered specifications and every deviation (post hoc rows labeled) |
| `code/R/` | Model drivers; each takes `--date YYYY-MM-DD` and writes to `results/<date>/` |
| `code/python/` | Tables, reports, notebook builders, data checks |
| `econ499r_starter/scripts/` | Download and panel-build scripts |
| `data/` | Variable registry, dictionary, receipts, manifest; raw data come separately |
| `results/<date>/` | Model output, append-only; every row has a method tag and status |
| `notebooks/` | One notebook per phase; `ECON499R_explained.ipynb`; `11_fang_focus.ipynb` |
| `docs/<date>/` | Handoffs and run logs |
| `prompts/` | The task prompts each phase ran from |

## Getting started

1. **Clone** (public repository; release [`v1.0-final`](https://github.com/SHLEW06/econ499r-ai-renewables/releases/tag/v1.0-final)).
   ```bash
   git clone https://github.com/SHLEW06/econ499r-ai-renewables.git && cd econ499r-ai-renewables
   ```
2. **Add the data.** Download `data_bundle_2026-12-02.zip` from the team's Google Drive folder and unzip it in the repository root, then check it against [`data/MANIFEST.csv`](data/MANIFEST.csv):
   ```bash
   unzip ~/Downloads/data_bundle_2026-12-02.zip -d . && python3 -I code/python/verify_data.py   # ends with RESULT: PASS
   ```
3. **Install packages.** Python 3.13 and R 4.6.2: `python3 -m pip install -r requirements.txt` and `Rscript code/R/packages.R`.
4. **Census key (optional)**, only to re-download the ACS broadband table: copy `.env.example` to `.env` and add your own key. Never commit `.env`.

## Reproducing the results

Each driver appends to `results/<date>/`; use a new date. Run from the repository root, in this order.

```bash
D=$(date +%F)
# 1. Panel and side tables
python3 -I econ499r_starter/scripts/build_panel.py data/raw data/out
# 2. Zhang test (H1-H3) and robustness
Rscript code/R/04b_step1_twfe_ctrl4.R --date $D     # H1 baseline (ctrl4)
Rscript code/R/04c_step2_mediation.R --date $D
Rscript code/R/04d_step3_spatial.R --date $D && Rscript code/R/04d2_sdm_mainspec.R --date $D
Rscript code/R/04e_robustness.R --date $D && Rscript code/R/04e2_spillover_placebo.R --date $D
# 3. Fang test, first stage
Rscript code/R/04h_fang_test.R --date $D && Rscript code/R/04h2_fang_net_producer.R --date $D && Rscript code/R/04h3_fang_finalize.R --date $D
Rscript code/R/09a_fang_crosscheck.R --date $D && Rscript code/R/09h_fang_supplement.R --date $D && Rscript code/R/09i_fang_supplement_b.R --date $D
# 4. Fang-focused retest (prompt 11 and 11b)
python3 -I econ499r_starter/scripts/build_fang_focus_tables.py data/raw data logs/$D
Rscript code/R/11a_step0.R --date $D && Rscript code/R/11b_fang_focus.R --date $D
python3 code/python/11_dml.py $D && python3 code/python/11_fang_focus_tables.py $D
Rscript code/R/11c_followup.R --date $D
# 5. Finalize (prompt 12): post hoc checks, reporting tables, paper numbers
Rscript code/R/12_finalize.R --date $D
python3 code/python/12_part3_tables.py $D
python3 code/python/paper_numbers.py results/$D/finalize/paper_numbers.md
# 6. Notebooks and reports
python3 code/python/build_explained_notebook.py $D
python3 code/python/11_build_notebook.py <date_11> <date_11b>
python3 code/python/11b_pdf_report.py <date_11> <date_11b> $D
```

Some later scripts read earlier results by their original dates (for example `results/2026-11-07/`); the dates are set at the top of each script. The full side-table order and the master workbook are in [`data/receipts/README.md`](data/receipts/README.md) and [`data/receipts/master_workbook.md`](data/receipts/master_workbook.md).

## Data sources

Every variable, with source, coverage, validation rating and limitations, is in [`data/variable_registry.csv`](data/variable_registry.csv) and [`data/DATA_DICTIONARY.md`](data/DATA_DICTIONARY.md). Provenance is in [`data/receipts/`](data/receipts/) (one file per source) and, from prompt 11 on, in [`SOURCES.md`](SOURCES.md) (URL, download date, bytes and SHA-256 for every raw file).

| Source | Used for |
|---|---|
| Stanford AI Index (state AI job postings) | Fang et al.'s AI measure |
| BLS QCEW, NAICS 518210 (from 2014) | Data-center jobs, our AI measure; placebo industries |
| EIA SEDS (current and the June 2023 archive) | Renewable energy use, Fang et al.'s outcome |
| EIA electricity data (generation, capacity, sales, prices; Form 860) | Zhang outcomes, wind + solar, gas, batteries |
| EPRI *Powering Intelligence* (2024) | 2023 data-center share of state electricity |
| BEA; Census Bureau; NCSES; NSF | GDP, income, population, education, R&D |
| Baker, Davis and Levy | State and national economic policy uncertainty |
| LBNL (RPS/CES targets, solar and wind costs); CRS; NOAA | Policy, cost and weather controls |
| Epoch AI; PNNL data-center atlas | Context and validation only |
| Georgia PSC filings | Georgia case study |

## What is not in this repository, and why

| Item | Why | Where it is |
|---|---|---|
| Raw data (`data/raw/`, `data/out/`) and derived side tables | Size; rebuilt by script | `data_bundle_2026-12-02.zip` on the team Drive |
| Journal articles and publisher supplements (including Fang et al.'s supplement, accessed through Emory Libraries) | Copyright and library license | `literature/` on the team's machines; see [`docs/DATA_ACCESS.md`](docs/DATA_ACCESS.md) |
| The interview transcript and recordings | Private; consent to quote not yet confirmed | Team only |
| Licensed data (Bloomberg) and SEC caches | License terms | Not distributed |
| `.env` (Census API key) | Secret | Each user's own key |
| Saved chats (`archive/`), packages (`release/`) | Private or rebuilt by script | Local only |

Not run, by design: GDP in chained 2012 dollars for Fang et al.'s column 6 (the archived BEA file was not provided), and LBNL *Queued Up* interconnection-queue data (not obtained; listed under limitations and future work).

## References

Fang, Y., Lee, C.-C., and Li, X. (2025). Assessing the impact of artificial intelligence on the transition to renewable energy? Analysis of U.S. states under policy uncertainty. *Renewable Energy* 246, 122969. https://doi.org/10.1016/j.renene.2025.122969

Iqbal, Moharrak, Ahmed and Khurshaid (2026). Beyond the AI energy hype? Data-center-related establishment growth, electricity demand, and emissions across U.S. states. *Frontiers in Environmental Science* 14.

Zhang, S., Ji, R., Dou, W., and Hao, Y. (2026). Blessing or peril? The impact of artificial intelligence on the energy transition: evidence from China. *Applied Economics* 58(32), 6495–6513. https://doi.org/10.1080/00036846.2025.2521038
