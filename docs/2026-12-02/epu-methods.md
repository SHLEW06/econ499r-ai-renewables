# Policy-uncertainty (EPU) variables: methods (prompt 13, Part 1.3)

Written 2026-12-02. Numbers come from `results/2026-12-02/final_tests/verify.csv`, `part1_epu_aggregation.csv` and `part1_epu_common_share.csv` (driver `code/R/13a_fixes.R`), and from `results/2026-12-02/finalize/part2_fang_col6_epu.csv` (prompt 12).

## 1. Source file
- Baker, Davis and Levy, "Local and National Economic Policy Uncertainty in US States", hosted at https://www.policyuncertainty.com/state_epu.html.
- File: `data/raw/epu/State_Policy_Uncertainty.xlsx`, 837,999 bytes, SHA-256 `e244701f6830dfd2845cc6deb87817cfa4c12aefdf6194858e8ca201c2517d19` (re-hashed 2026-12-02; matches `data/receipts/epu.md`).
- Vintage: the publisher's server reported Last-Modified Jan 20, 2026. Monthly data run through December 2025. One sheet, 492 months (1985-2025) x 153 series (3 per state for 50 states + DC).

## 2. The three series
Each series counts local newspaper articles that mention economic terms, uncertainty terms and policy terms. Only the policy terms differ:
- **EPU-S (`epu_state`)**: state and local policy terms.
- **EPU-N (`epu_national`)**: national policy terms, in the state's local papers.
- **Composite (`epu_composite`)**: either set of terms.

Fang, Lee and Li (2025) §4.1.3 call the composite "EPU", and their column 6 controls for it. `EXPERIMENTS.md` §0 item 10 once said Fang used EPU-S; that was corrected on 2026-12-02. Their footnote says each index is normalized by the state's own average.

## 3. Months to years, and the log
- For each state, year and series, the 12 monthly values are averaged (`data/epu_state_annual.csv`). All 12 months exist for every state-year in 2015-2025. Fang do not say how they aggregated, so this is the project's choice.
- The model uses the natural log of the annual mean.

## 4. Timing
ln EPU enters in the same year as AI postings and the outcome (year t), as in Fang's model. In the project's own design (AI at t-1, year effects), EPU stays at t.

## 5. The column-6 equation
$$\ln ET_{it} = \alpha_i + \beta \ln AI_{it} + \gamma \ln EPU_{it} + \delta_1 \ln EP_{it} + \delta_2 \ln GDP_{it} + \delta_3 \ln POP_{it} + \delta_4 \ln EDU_{it} + \varepsilon_{it}$$

- ET: SEDS total renewable energy consumption (RETCB), June 2023 release (`RETCB_arch2021` in `data/seds_old_basis.csv`).
- AI: Stanford AI Index job postings. EP: SEDS total energy price (TETCD). GDP: real GDP, chained 2017 dollars (Fang use 2012 dollars; the 2012-dollar rerun was not possible, file not provided). POP: population in thousands. EDU: bachelor's degrees per 1,000 people aged 18-24 (NCSES).
- α_i: state effects. No year effects.
- Sample: 50 states + DC, 2018-2021, N = 204 (51 areas x 4 years).
- Standard errors: conventional (iid), as in Fang.

## 6. Five EPU choices (June 2023 SEDS)

| EPU term | β on ln AI postings | SE | p | Share of gap to +0.0531 closed |
|---|---|---|---|---|
| Composite (Fang's choice; base) | +0.0348 | 0.0182 | 0.057 | 0% |
| None | +0.0320 | 0.0163 | 0.052 | −15% |
| State (EPU-S) | +0.0304 | 0.0181 | 0.096 | −24% |
| National (EPU-N) | +0.0370 | 0.0177 | 0.038 | +12% |
| State and national together | +0.0314 | 0.0180 | 0.084 | −19% |

All five reproduce the audit's values to 4 decimals (`verify.csv`, check `fang_col6_epu`).

## 7. Other monthly-to-annual rules (post hoc check, Part 1.4)
Composite EPU, same equation and sample; only the aggregation changes.

| Aggregation | β | SE | p | Move vs annual mean | Share of gap closed |
|---|---|---|---|---|---|
| Annual mean (as run) | +0.0348 | 0.0182 | 0.057 | 0 | 0% |
| Annual median | +0.0360 | 0.0179 | 0.046 | +0.0012 | 7% |
| December value | +0.0364 | 0.0163 | 0.027 | +0.0017 | 9% |
| Mean of monthly logs | +0.0378 | 0.0181 | 0.038 | +0.0031 | 17% |

The aggregation rule moves β by at most 0.0031, about 0.17 of a standard error. None of the rules comes close to Fang's +0.0531.

## 8. Why a constant rescaling cannot change β
Fang's Table A1 gives a mean ln EPU of 6.09; ours (composite, 2018-2021) is 5.38. A rescaling EPU* = c_i × EPU, constant within a state (even a different c_i for each state), gives ln EPU* = ln c_i + ln EPU. The ln c_i term is constant within state, so the state effects α_i absorb it, and β and γ are unchanged. Only a different **time pattern** within a state could move β.

## 9. EPU works as a partial year control in Fang's model
Share of each series' within-state variance in 2018-2021 that is common to all states (1 − variance after state and year effects ÷ variance after state effects):

| Series | Within-state variance (ln) | Common to all states | Correlation with a 2020 indicator | National mean level, 2018/2019/2020/2021 |
|---|---|---|---|---|
| Composite | 0.281 | 82% | 0.77 | 146 / 170 / 511 / 224 |
| State (EPU-S) | 0.448 | 86% | 0.71 | 72 / 82 / 336 / 145 |
| National (EPU-N) | 0.230 | 74% | 0.76 | 105 / 119 / 304 / 136 |

74-86% of each series' movement within a state is shared by all states, mostly the 2020 spike. Fang's model has no year effects, so the EPU term soaks up part of that common shock: it acts as a partial year control. Swapping series changes how well it does that, which is why β moves by at most 0.0066 across the five choices (under 0.4 SE). With year effects (the project's design), the common part is absorbed by the year effects and EPU keeps only state-specific swings.
