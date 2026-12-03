# Run sheet for Prompt 13 (paste-in for Claude Code, from the project root)

This sheet says the order to run `prompts/13_final_tests.md` in and where to stop. Prompt 13 is the master. Where this sheet and Prompt 13 differ, Prompt 13 wins, except for the stop points below, which always apply.

## Step 0: read first, run nothing
Read these, in order:
1. `CLAUDE.md`
2. `notes/econ499r_context_handoff_2026-12-02.md`
3. `docs/2026-12-02/audit/INDEX.md`, then `docs/2026-12-02/audit/investor_audit_2026-12-02.md`
4. `data/audit_2026-12-02/README.md` and `data/audit_2026-12-02/wooldridge/README.md`
5. `notes/econ499r_wooldridge_ch9-18_methods_2026-12-02.md` (background for F13-H)
6. `prompts/13_final_tests.md` (the task)

Then start `docs/<run date>/final-tests-run-log.md` with:
- the run date (`date +%F`);
- the git commit you start from;
- the R version and the packages that are missing;
- a one-paragraph plan.

## Step 1: preflight
- **Run date.** Every driver gets `--date <run date>`, and results go to `results/<run date>/final_tests/`.
- **Git.** Make a branch `prompt13-final-tests` from `master`. Commit at the end of each step below. Never push.
- **First commit.** It holds the files added on Dec 2 that are still untracked:
  - `data/audit_2026-12-02/`
  - `data/receipts/markets_fred.md`
  - `final_report/`
  - `prompts/13_final_tests.md` and `prompts/13_RUN.md`
  - `docs/2026-12-02/audit/` (its PDFs stay ignored)
  - the two Dec 2 notes in `notes/`
  - `Claude outputs/`

  Before committing, check the following:
  - `data/raw/markets/` must stay out of git. The Nasdaq series on FRED carry Nasdaq copyright notices. Read the receipt, and add the folder to `.gitignore` if it isn't already ignored.
  - No `.env`, journal PDF, interview transcript or licensed file is staged.
- **R packages** (R 4.6.2 at `/opt/homebrew/bin/R`, through `renv`). Check and install: `fixest`, `did`, `synthdid`, `fect`, `gsynth`, `HonestDiD`, `plm`, `quantreg`, `brms`, `fwildclusterboot`.
  - If CRAN has archived `fwildclusterboot`, install it from r-universe.
  - `brms` needs a Stan backend. If it can't be installed in about 15 minutes, its rows get `status = FAILED` with the reason.
  - Don't swap in a different method for a missing package unless §17 says so first.

## Step 2: Part 1, verify (STOP POINT A)
Run Prompt 13 Part 1. **If `verify.csv` shows any mismatch, stop and report.** Don't go on to new models on data that doesn't verify.

## Step 3: Part 2, data
Build the data in Prompt 13 Part 2, with a receipt for each item. Downloads need network access:
- **LBNL Queued Up.** If the download is blocked, write a receipt saying "not obtained" with the error. Drop the queue outcomes from F13-C and F13-D, and keep MW added.
- **Archived EIA-860M files.** Same rule as Queued Up.

Then rebuild the master workbook (`data/receipts/master_workbook.md` has the commands). Commit.

## Step 4: register before running
Write `EXPERIMENTS.md` §17 for **every** family (F13-A to F13-H, plus F13-F) before any model runs. List the dropped Wooldridge items as one line each. Commit, and put that commit's hash in the run log: it is the pre-registration record.

## Step 5: run the families
Run them in this order, committing after each one:
1. **F13-H first (STOP POINT B).** It reproduces the audit's Python numbers in R:
   - rows 22 and 26: −0.0496 (p 0.094, N 306) and −0.0259 (p 0.664, N 357);
   - the attenuation shares: 0.134 for postings and 0.510 for jobs.

   If either of these is off at 3 decimals, stop and report, because the pipeline differs from the audit's.
2. F13-A, F13-B, F13-C, F13-D, F13-E, F13-G.
3. F13-F (advanced robustness) last. It is the slowest.

For every family, report:
- the BH q-values;
- the lead rule;
- the 95% CIs, N and number of states;
- the MDE, and the MDE divided by the F13-H attenuation factor;
- a `status` of ok or FAILED, with the reason when FAILED.

Report every test. Don't add tests that §17 doesn't list. Don't search for significance.

## Step 6: Part 5, reporting
Do everything in Prompt 13 Part 5:
- `paper_numbers.md` rows from 211 on (rows 1–210 unchanged);
- `13_summary.md`;
- one figure per family;
- the explorer exports;
- the wording fixes in the report builders and notebook;
- the `CLAUDE.md` §5 "Prompt 13" block;
- the run log.

## Step 7: your final message to me
- A table with one row per family: tests run, tests FAILED (with reasons), and findings, meaning rows that pass both BH q < 0.10 and the lead rule.
- Which audit numbers reproduced and which didn't.
- Any download that failed, and what it removed from the tests.
- Then stop. Don't push, make anything public or rewrite history; ask me first.

If the session runs low on context, write where you are in the run log, commit, and tell me which step to resume from.
