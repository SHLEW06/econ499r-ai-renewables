# Dec 2, 2026 audit: document index

This folder holds everything the Dec 2 audit and final report produced. The live versions stay online; the files here are snapshots exported on 2026-12-02. The PDFs are gitignored by the project's `.gitignore` and stay on this computer only.

## Documents in this folder (`docs/2026-12-02/audit/`)

| File | What it is | Live version |
|---|---|---|
| `investor_audit_2026-12-02.md` | Full audit: data checks, measurement flaws, the EPU methods, causal claims, design options, advanced tests, Wooldridge checks, and the Prompt 13 text (charts appear as placeholders) | https://claude.ai/artifact/PQ9ta6ZWSNZsbaR1KaoWG5 |
| `investor_audit_2026-12-02.pdf` | The same audit with its charts, 36 pages | same |
| `final_report_2026-12-02.md` | Plain-language final report for presenting (figure slots marked by captions) | https://claude.ai/artifact/Vuh9Ui8cdHBdQuf4th3MMM |
| `final_report_2026-12-02.pdf` | The same report with its 14 figures, 26 pages | same |
| `explorer_data/` | The data behind the interactive explorer, plus `build_explorer_data.py` | https://claude.ai/artifact/4Pq8hDxrn3JXzVhACCQ4PF |

## Related files elsewhere in the project

| Path | What it is |
|---|---|
| `prompts/13_final_tests.md` | **The task**: Prompt 13, the audit fixes and final tests (families F13-A to F13-H) |
| `prompts/13_RUN.md` | Run sheet: the order to run Prompt 13 in, with stop points |
| `data/local_only/econ499r_context_handoff_2026-12-02.md` (not in git) | Project handoff as of Dec 2 (replaces the Nov 1 handoff). Kept local because it names the interviewee and paraphrases the interview; consent not yet given (prompt 13b) |
| `notes/econ499r_wooldridge_ch9-18_methods_2026-12-02.md` | Wooldridge Ch 9–18 summary and the methods it suggests (background for F13-H) |
| `data/audit_2026-12-02/` | The audit's tables: QCEW checks, county jobs, Fang EPU replication, EIA-860M capacity, market index paths and event days |
| `data/audit_2026-12-02/wooldridge/` | Wooldridge trial runs: pre-specification, results, lead checks, attenuation, verdicts |
| `data/raw/markets/` + `data/receipts/markets_fred.md` | FRED market series downloaded Dec 2 (keep out of git; see the receipt) |
| `final_report/figures/` + `final_report/make_figures.py` | The final report's 14 slide-ready figures and the script that builds them |
| `Claude outputs/13_final_tests_prompt.md` | Copy of Prompt 13 for pasting; `prompts/13_final_tests.md` is the master (identical copy removed 2026-12-03) |

## Status on Dec 2

- None of the audit's runs changed `results/`, `EXPERIMENTS.md` or `paper_numbers.md`.
- Everything new is post hoc and must be registered in `EXPERIMENTS.md` §17 before it runs (Prompt 13 says how).
