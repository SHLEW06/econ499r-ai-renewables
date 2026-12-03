# Prompt 13b: fixes before any push (post hoc)

You are on branch `prompt13-final-tests` (last commit `1eda796`). An audit of the prompt 13 run found the problems below. Fix them in this order. **Do not push, open a pull request or make anything public.** Before running anything, log each new rule or check in `EXPERIMENTS.md` §17.11 as a post hoc deviation (X13-5 onward). Say plainly that it was written after seeing the results.

## 1. PPML rows without enough data (X13-5)
Some PPML rows rest on a handful of states or come from fits that separated:
- geothermal generation and MW added: 2–6 states, N 12–42, estimates up to |38.8|;
- the F13-C-pre cancelled-MW rows: estimates of 101 to −261 with p ≈ 0;
- `new_canceled_mw-battery` in F13-C (+12.6) and A7 `biomass-mwadded` (−14.1).

For every PPML row, record three things: the number of states with a nonzero outcome, the number of nonzero observations, and whether `fixest` dropped observations for separation or failed to converge. Mark a row `insufficient_support` (it stays in the CSV and in the summary, but `finding = FALSE`) when any of these holds:
- fewer than 10 states have a nonzero outcome;
- fewer than 30 observations are nonzero;
- `fixest` reports separation or non-convergence.

List every row with |estimate| > 10 for review even if it passes. Report how many findings this removes.

## 2. Planned wind is not specific to the AI period (X13-6)
F13-C `new_planned_mw-wind` (A1) is +1.09 (q 0.085). Its pre-2022 placebo is almost the same size: +0.99 (p 0.43, N 93). Add the placebo beside it in `13_summary.md`. Then run one pooled 2019–2024 model with AI(t−1) × post-2021, clustered by state, and report the interaction. If the interaction isn't significant, word the row as "an association present before the AI period, not specific to it".

## 3. Global multiple-testing view (display only, not a new rule)
Run one BH across all eligible main rows: `role == main`, `status == ok`, excluding display, LP and F13-G families, and excluding rows from step 1. Report which rows pass this global BH (q < 0.10) and the lead rule. The audit's count, before step 1, was 6 of 206. Two of those were degenerate F13-C-pre placebo rows, two were geothermal, one was A7 wind and one was A2b solar.

## 4. Rewrite the findings paragraph in `13_summary.md`
Base it on steps 1–3. The expected reading, to confirm or correct from the numbers:
- **Primary measure (A1 postings):** no finding.
- **A7 rows:** wind generation −0.084 and gas generation −0.090. Name A7 as the commercial-load index (it failed validation, X7), not an AI measure.
- **Data-center jobs, NAICS-adjusted (A2b):** solar generation +1.11 (q 0.004), total generation +0.111 (q 0.083) and power-sector CO2 +0.117 (q 0.105). The solar share is unchanged (+0.002, p 0.71) and gas generation is unchanged. Read this as states adding data-center jobs growing total generation, solar included, with no shift in the mix. It is an association on a secondary measure. Also note the following:
  - the campus-county variant (A2c, 12 states) is −0.276 (p 0.38);
  - the R2-A2b lead has p 0.061, so that row fails the lead rule;
  - the retail-price rows (+1.04 residential, +1.01 commercial) fail the lead rule.

## 5. Keep two kinds of file out of the public repository
- **Index levels.** Two files hold monthly rebased levels of the Nasdaq indexes from FRED, which carry Nasdaq copyright notices:
  - `data/audit_2026-12-02/index_paths_monthly.csv`;
  - `docs/2026-12-02/audit/explorer_data/market_paths.json`.

  Search for any other committed file that holds index levels or index paths. Event-study returns, loadings and Chow tests can stay. Move the level files to a new gitignored folder, `data/local_only/`, and say so in `data/receipts/markets_fred.md`.
- **Interview content.** `notes/econ499r_context_handoff_2026-12-02.md` names the interviewee and paraphrases what he said. Your consent rule says not to publish that before he agrees. Move it to `data/local_only/` as well.

These files already sit in this branch's unpushed commits. Don't rewrite history. Commit the moves on the branch. Then, on `master`, run `git merge --squash prompt13-final-tests` and make one commit, so `master` never contains the files. Leave the branch unpushed, and don't delete it.

## 6. Records
- Append any changed or new cited numbers to `results/2026-12-02/finalize/paper_numbers.md` (rows from 574 on; don't renumber).
- Update the `CLAUDE.md` §5 Prompt 13 block and the run log.
- Rebuild the explainer or report only if a number they cite changed.

## 7. Final message
Report:
- the findings count before and after step 1;
- the step 2 interaction;
- the step 3 list;
- the files moved to `data/local_only/`;
- the squash commit's hash on `master`;
- `git status`.

Then stop. I'll decide about pushing.
