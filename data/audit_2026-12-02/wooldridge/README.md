# Wooldridge Ch 9–18 checks (audit, 2026-12-02)

These are exploratory audit runs, post hoc and **not** registered in `EXPERIMENTS.md`. They change nothing in `results/`. Prompt 13 family F13-H registers the methods kept here so that they can be re-run in R.

- Data: `data/ff_panel.csv` (51 areas, 2018–2024 for estimation), Fang's controls (ln EPU composite, ln energy price, ln real GDP, ln population, ln bachelor's per 1,000), state and year effects, AI lagged one year, errors clustered by state.
- Software: Python with pyfixest 0.70 and statsmodels 0.15. Quantile bootstraps use 499 state-cluster draws with seed 499.
- Baseline check: paper_numbers rows 22 (−0.0496, p 0.094, N 306) and 26 (−0.0259, p 0.664, N 357) reproduce exactly.

| File | Contents |
|---|---|
| `00_prespecification.md` | What would run and the keep/drop rule, written before any model ran |
| `wooldridge_checks_results.csv` | Every estimate: baseline, long-run sum, CRE, moderators (with BH q), PPML, quantile |
| `wooldridge_lead_checks.csv` | Lead rule for every row with p < 0.10 |
| `wooldridge_attenuation.csv` | Share of AI variance left after FE + controls, and the implied attenuation factors |

## Verdicts

| Method | Keep? | Why |
|---|---|---|
| Attenuation table (9.4) | Keep (F13-H1) | Only 13% of the postings variance survives FE and controls, so 10% noise shrinks an effect to 25% of its size. For jobs, 51% survives (λ 0.80 at 10% noise) |
| Poisson PPML (17.3) | Keep as the estimator for level outcomes with zeros | Logs drop 55 zero wind state-years. Postings → solar MWh +0.384 (q 0.04) fails the lead rule (lead +0.259) |
| Quantile on yearly changes (9.6) | Keep one row (F13-H2), labeled "seen in the audit before registration" | τ 0.25 postings −0.087 [−0.176, −0.007] passes the lead rule (lead +0.014, p 0.60) but has q 0.17 across 6 |
| CRE / Mundlak (14.3) | Drop | β equals the FE estimate; γ has p 0.30–0.93 |
| AI × state moderators (14.3) | Drop | 4 of 10 pass BH, but every row with p < 0.10 fails the lead rule |
| Long-run propensity (10.2) | Drop | Duplicates F1 (row 82) |
| Lagged DV + IV, second-measure IV, tax-break DiD | Drop or demote | Not run: T too short, the exclusion fails, or F13-E covers it |
| Simultaneity (16), trends (10.5, 18.3) | Keep as wording | Limitations paragraph; no model |

The jobs → ln wind+solar baseline (+0.474, p 0.029) passes the lead rule narrowly (lead +0.216 against a limit of 0.234). It has q 0.116 among the 4 baseline rows and repeats row 82. F13-A re-tests it with the NAICS-corrected jobs variants.
