# Prompt 12 summary: finalize (response to the replication review), 2026-12-02

Prompt: `prompts/12_finalize.md` (every "Victor" read as Shunji). Review: `docs/reviews/Empirical_Replication_Review.pdf` (local only; PDFs are gitignored). Registration: `EXPERIMENTS.md` §16, committed before any run (a277377); run notes in §16.5. Everything new here is **post hoc**. Everything is "associated with".

## What changed, by part

**Part 1: text.** Fixed in the explainer (`code/python/explained_cells.txt` -> `outputs/ECON499R_Explained_2026-12-02.pdf`), the 11 notebook and both Fang-focus report builders (`notebooks/11_fang_focus.ipynb`, `outputs/ECON499R_FangFocus_Report_2026-12-02.pdf`), `11_summary.md` (new "Corrections (2026-12-02)" section), `paper_numbers.md`, CLAUDE.md and the README.
1. **SEDS change.** The exchange-rate / yardstick analogy is gone everywhere. The text now says that EIA moved wind, solar, hydro and geothermal from fossil-fuel-equivalent heat rates (8,767-9,314 Btu/kWh over 2015-2021, from `data/seds_old_basis.csv`) to captured energy (3,412 Btu/kWh). Those components shrank 61-63%; biomass and biofuels were unchanged. Each state's growth path therefore changed differently. The source list is now the same everywhere: "wind, solar, hydro and geothermal". Two builders still said "wind, solar and hydro", and both are fixed.
2. **H3.** The text now reads "The inverse-distance SDM spillover (−0.161, p 0.035) is not robust across weight matrices and windows, and a clean timing test for it is not available; we do not interpret it." The timing rows are now labeled SLX, without the own-state lead. The border lead (−0.0406, p 0.027; 48 states, 2015-2023) is shown next to the inverse-distance rows (past p 0.760, future p 0.868). Figure 4 is retitled; the "ripple before the stone" sentence is removed.
3. **Fang verdict.** It now uses the prompt's wording, with numbers read from files: Table A1 match; EPU mean 5.38 vs 6.09; chained 2017 vs 2012 dollars; 0.0348 (p 0.057), about two-thirds of 0.0531. The covariates of Fang et al.'s columns 1-6 are listed in section 5.1. The README and FAQ no longer say "most of the number"; they say "about two-thirds".
4. **Mediation.** The new sentence is in, the coupling-index formula ($HMA = \sqrt{UV}$, Zhang et al.'s equation 2) is defined, and the text says H2 belongs in an appendix line.
5. **Other wording.** The RPS line ("our TWFE specification does not recover the known delayed wind effect") now appears in the 11 notebook and both report builders. Fang et al. are referred to as "they", not "he".

**Part 2: checks (results below).** Driver `code/R/12_finalize.R`; outputs `part2_fang_col6_epu.csv` and `part2_lagged_controls.csv`. Gate: the as-run rows reproduce the logged values (0.0348; A5 P1 +0.0096; bridge −0.0479 and −0.0567; H1 −0.0016, +0.0022, −0.0101).

**Part 3: reporting, no new estimation.** `code/python/12_part3_tables.py` writes `part3_reporting.csv` and `part3_fang_subgroups.csv`. The explainer now has:
- **Bridge table:** years, N and errors per step for both measures. The note states that the controls and state fixed effects are the same at every step and when DC drops out.
- **EPU moderation:** sample, N, interaction lag (ln AI(t) × ln EPU(t) vs ln AI(t−1) × ln EPU(t), both centered), controls and errors. **By type:** N per design and the zero-use drop.
- **CIs:** added to the by-type, impact and relevance tables and to the state-trends row. The state-trends interval uses t(0.975, 49) × clustered SE.
- **BH family sizes:** by type m = 36 (18 outcomes × 2; the review's 42-43 counted lead-check rows); impact m = 30, with all 15 outcomes listed; index m = 136 (4 index versions × 34 outcomes).
- **SEDS decomposition:** the rebuild (k_t = HR_t/3.412 on electricity only, k_t 2.57-2.73) gives 0.0137, and the k = 2.6 check gives 0.0216. The arithmetic (0.0137 − (−0.0188)) / (0.0348 − (−0.0188)) = 61% is shown.
- **Fang subgroups:** both groups with N, split definitions and sources, and our 120 producer state-years vs Fang et al.'s 76.
- **Relevance:** per-state slope equation with T = 11; per-state slopes are descriptive, so they have no CIs.
- **National drivers:** 5 national series vs 6 state-varying terms (K = 11, T = 11). Figure 12's aggregation is stated (mean over states of the fitted driver terms, 2015 = 0). R² is 0.91; time-dimension adjusted R² is 0.90 (K = 1) and 0.82 (K = 5).
- **Georgia:** 2.01 -> 5.04 jobs per 1,000 (2015 -> 2024, verified). Lagged rise 3.07; coefficient 95% CI −0.0061 to +0.0059; implied −0.0186 to +0.0183 against an actual rise of +0.0758; at most 25%.
- **Variable table:** a "Logged?" column; education (NCSES), energy price, gas price, wind cost; RPS role stated; QCEW from 2014.
- **SDM:** β −0.0128 [−0.020, −0.0058], θ −0.0549 [−0.10, −0.0069], ρ 0.617 [0.47, 0.76]. β and θ CIs use SEs recovered from p-values, because SDPDm doesn't store them. Also added: the 48-state inverse-distance check (−0.159, p 0.037), SD of the spatial lag 0.086, and why the timing test ends in 2023 (BLS suppresses AK, ND, SD, WY in 2025).
- **IV:** the instrument is leave-one-out and a level index (not growth rates); F labeled Kleibergen-Paap, cluster-robust (2.81); Z subscript aligned; OLS electricity-use row and 0-1 label added.
- **Lind-Mehlum:** β₁, CIs for β₂, and x_min = 0.26 and x_max = 5.65 are shown; the file path is gone from the caption.
- **Learning curve:** 2035 global PV of 6,960 / 7,639 / 10,783 GW. "Twelve combinations" is kept because it is correct: 4 learning rates × 3 paths. The text now says so, and that the chart shows 3 of the rates.

**Part 4: typos.**
- **Table 1:** italics render; this needed a table-helper change (`explained_helpers.py`).
- **Subgroup table (Table 25; "Table 24" in the review):** rebuilt from numbers, so it uses true minus signs and no `p=`. The star legend is escaped.
- **Acronyms and glossary:** "LBNL's Queued Up" is spelled out; IRENA and OWID are removed from the glossary (unused); "SLX model model" is fixed; CO₂ now has a subscript; Moran's I is indexed by t.
- **Figures:** Figure 3 shows all 9 pairs; Figure 4 titles are shortened so they no longer overlap.
- **Numbers and labels:**
  - Table 12 has scale labels.
  - −0.00372 is shown to 3 significant figures.
  - Section 1's interval says "per extra data-center job per 1,000 workers".
  - "Fang et al." takes plural verbs.

**Part 5: literature and side data.**
- **Section 0:** gains "How this relates to other work". It cites Zhang et al. (2026) and Iqbal, Moharrak, Ahmed & Khurshaid (2026), *Frontiers in Environmental Science* 14, as given in the prompt; we did not re-check the citation online. Our contribution is framed as the timing and accounting diagnostics plus the Fang re-test.
- **Epoch:** a coverage paragraph was added: 77 U.S. sites in 28 states, 60 operating, about 12,580 MW of current IT power, mostly from 2024 on, about 45% of global AI compute. Epoch is context only.
- **Queued Up:** the data are not in `data/raw/`, so the row was not run. Queued Up is listed under limitations and future work.

**Part 6: packaging.**
- **Rebuilt:**
  - Explainer: 969 traced numbers, 0 failed. The only untraced decimals are the 3,412 Btu/kWh constant, 3 times.
  - 11 notebook: re-executed.
  - Fang-focus report: written as a new 2026-12-02 file; the 11-26 PDF is unchanged.
- **paper_numbers:** moved to `code/python/paper_numbers.py`, which writes `results/2026-12-02/finalize/paper_numbers.md` (210 rows). Rows 1-144 are identical to the 11-26 file. New rows cover Part 2 and the numbers the corrected text cites (SLX timing rows, SEDS rebuild and 61%, EPU means, SDM β/θ/ρ). The headline numbers in the README, CLAUDE.md, `11_summary.md` and the explainer match it.
- **README:** rewritten with the question, the answer in three sentences, a folder map, the run order, data sources (`SOURCES.md`) and what is not in the repo and why.
- **CLAUDE.md:** marked final, with what changed in prompt 12.
- **Data bundle:** `release/data_bundle_2026-12-02.zip` (612.6 MB, 341 files; 280 hash matches with receipts, 0 mismatches; Census-key scan clean). **This is the bundle to put on Drive**; it replaces `data_bundle_2026-11-09.zip`, which predates the prompt-11 data. `data/MANIFEST.csv` is updated.
- **Release note:** drafted in `docs/2026-12-02/release_note_v1.0-final.md`, not published.

## Part 2 results

### 2.1 Fang column 6 on the June 2023 SEDS: does EPU explain the 0.0183 gap?
Share closed = (estimate − 0.0348) / (0.0531 − 0.0348). State FE, conventional SEs, 2018-2021, N 204 (51 areas).

| Version | Estimate | p | Gap closed |
|---|---:|---:|---:|
| As run (composite EPU) | 0.0348 | 0.057 | 0% |
| (a) Without ln EPU | 0.0320 | 0.052 | −15% |
| (b) State EPU in place of composite | 0.0304 | 0.096 | −24% |
| (b) National EPU in place of composite | 0.0370 | 0.038 | +12% |
| (b) State + national EPU | 0.0314 | 0.084 | −18% |
| (c) GDP in chained 2012 dollars | not run: file not provided | | |

**Reading.** No EPU choice brings us to Fang et al.'s 0.0531: three versions move away from it, and the national series closes only 12%. So the EPU difference doesn't explain the gap, and the GDP base year is the one input left untested. On current SEDS every version stays negative (−0.020 to −0.039).

### 2.2 Lagged controls
Versions: (i) as run; (ii) every control at t−1; (iii) without contemporaneous GDP and energy price. BH runs within each block of 3 outcomes; the lead rule is applied on every row.

| Design | (i) as run | (ii) controls at t−1 | (iii) no GDP, no energy price |
|---|---|---|---|
| A5 EPRI -> wind + solar (P1) | +0.0096, p 0.439 | +0.0214, p 0.100, q 0.30 | +0.0089, p 0.498 |
| A5 -> ln ET (P2) | +0.0024, p 0.538 | +0.0021, p 0.498 | +0.0025, p 0.557 |
| A5 -> gas (P3) | −0.0058, p 0.353 | +0.0001, p 0.994 | −0.0059, p 0.356 |
| A1 postings -> wind + solar (P1) | +0.172, p 0.312 | +0.125, p 0.456 | +0.152, p 0.381 |
| A1 -> ln ET (P2) | −0.090, q 0.037 | −0.105, q 0.046; lead −0.123 (p 0.011): fails | −0.094, q 0.048; lead −0.109 (p 0.009): fails |
| A1 -> gas (P3) | +0.109, p 0.271 | +0.083, p 0.441 | +0.113, p 0.287 |
| Bridge s6, postings (N 300) | −0.048, p 0.109 | −0.053, p 0.072 | −0.052, p 0.088 |
| Bridge s6, DC jobs | −0.057, p 0.208 (N 500) | −0.065, p 0.142 (N 450) | −0.045, p 0.369 (N 500) |
| H1 ln_ec | −0.0016, p 0.795 | −0.0012, p 0.854 (N 500) | −0.0025, p 0.747 |
| H1 ln_ee | +0.0022, p 0.707 | +0.0004, p 0.954 | +0.0115, p 0.104 |
| H1 renew_share | −0.0101, p 0.100 | −0.0109, p 0.070; lead −0.027 (p < 0.001) | −0.0096, p 0.193 |

**Reading.** Measuring the controls a year earlier, or dropping GDP and energy price, leaves every reading as it was: no row has q < 0.10 *and* passes the lead rule. The only q < 0.10 rows are postings on renewable energy use, which already failed the lead rule in 11b and still do (the lead is larger than the lag). So "bad controls" absorbing an AI effect is not why the results are null. It closes none of Fang et al.'s gap (these designs have year effects, so they don't bear on the 0.0183 directly).

### 2.3 Placebo sample sizes
Pet care N 202 = 204 − 2 QCEW-suppressed cells (DC 2020, HI 2020). Distillery N 135 = 204 − 63 suppressed cells = 141, minus 6 single-year states (AL, AK, DE, GA, KS, RI) that fixest drops with state FE. No cell is a reported zero. A note sits under the explainer's placebo table and in `EXPERIMENTS.md` §16.3.

**Reading.** The smaller placebo samples come from BLS confidentiality rules, not from our choices.

## Whole-project audit
- **Numbers:** the explainer's number check passes (969/969). paper_numbers reads every row from its source file. The headline numbers in the README, CLAUDE.md and `11_summary.md` agree with it.
- **Stale text:**
  - No "Victor" outside the prompt note.
  - No "exchange rate", "yardstick", "fails the timing test" (H3) or "accurate for the version" in the current deliverables.
  - Older dated reports (Nov 4-26) keep their original wording as historical records; the current versions are the 2026-12-02 files.
- **Superseded pointers:** the Nov 4 "k = 2.3-2.9" note in CLAUDE.md is marked superseded by the rebuild, and the "pending" GDP rerun is closed as not run (`EXPERIMENTS.md`).
- **Repo hygiene:**
  - `.gitignore` covers `.env`, `data/raw/`, journal PDFs and supplements (`*.pdf`, `literature/*supplement*`), interview transcripts and recordings, Bloomberg and the SEC cache, `archive/` and `release/`. No tracked file matches an ignore rule.
  - **Already in git history and pushed to `origin/main`:**
    - `notes/Grijalva_interview_transcript_2026-10-28.txt` (added in 07673d4, untracked in 0ad12d0).
    - `econ499r_starter/reference/Zhang_et_al_2026.pdf` and `Methods_Memo.pdf` (from 07673d4).
  - **Not in history:** the Fang supplement and Bloomberg data. `.env.example` only has an empty key.
  - Removing the files above needs a history rewrite and force-push, which **has not been done**.
- **Not changed:**
  - The 11-25 PDF report (historical).
  - The Nov 7 `findings.md` and Nov 4 results report, which keep the old H3 wording and are superseded by the 12-02 explainer.

## Not done, and why
- **2.1(c), GDP in chained 2012 dollars:** not run, file not provided (`data/raw/bea_archive/` absent).
- **Queued Up row:** not run; the data are not in `data/raw/lbnl_queued_up/`.
- **Iqbal et al. (2026):** cited as given in the prompt; DOI and page numbers not checked.
- **Waiting on Shunji:** history rewrite, adding Alexander as a collaborator, making anything public, publishing the release, pushing.

## Commit and tag
- Work commit: **570b684** ("Prompt 12: finalize after the replication review (EXPERIMENTS §16)").
- Tag **`v1.0-final`** (annotated) is on the next commit, which only records this hash; `git show v1.0-final` gives its hash.
- **Shunji's decisions (2026-12-02):** push without rewriting history; no collaborator change; release public. `master` and `v1.0-final` were pushed to `origin/main` (fast-forward, c2dc420..198bbc6), and the GitHub release was published from the draft note: https://github.com/SHLEW06/econ499r-ai-renewables/releases/tag/v1.0-final. The repository was already public when checked after the push.
- **So the transcript and the two PDFs are publicly reachable in the commit history** (not in the `v1.0-final` tree). Removing them later would need a history rewrite and force-push.
