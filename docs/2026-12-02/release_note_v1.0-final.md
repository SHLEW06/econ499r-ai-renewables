# GitHub release note for `v1.0-final` (published 2026-12-02 without the "Before publishing" line: https://github.com/SHLEW06/econ499r-ai-renewables/releases/tag/v1.0-final)

**AI and renewable energy in U.S. states, 2015-2025: final version (ECON 499R, Emory, Fall 2026)**

This release freezes the code, results and reports for the final paper.

**Finding.** Fang, Lee and Li's (2025) positive association between AI job postings and state renewable energy use needs both the 2018-2021 window on EIA's June 2023 SEDS release and the absence of year effects. On current SEDS the same model gives −0.019 (p 0.317). No AI measure we tried shows a robust association with renewables once year effects and timing are handled; the results are associations, not causal effects.

**What's in it**
- Plain-English walkthrough with every number traced to a result file: `outputs/ECON499R_Explained_2026-12-02.pdf`
- Fang-focused retest report: `outputs/ECON499R_FangFocus_Report_2026-12-02.pdf`
- Every cited estimate with its source: `results/2026-12-02/finalize/paper_numbers.md`
- Pre-registered specifications and all deviations: `EXPERIMENTS.md`
- Response to the external replication review: `results/2026-12-02/finalize/12_summary.md`

**Data.** Raw and derived data are not in the repository. Collaborators get `data_bundle_2026-12-02.zip` from the team Drive and check it with `python3 -I code/python/verify_data.py` against `data/MANIFEST.csv`. Journal articles, publisher supplements, licensed data and interview material are not distributed (see README, "What is not in this repository").

**Reproduce.** See README, "Reproducing the results" (R 4.6.2, Python 3.13).

**Before publishing (team decisions):** whether the repository goes public; whether to rewrite history to remove files committed before they were ignored (see `12_summary.md`, audit); collaborator access.
