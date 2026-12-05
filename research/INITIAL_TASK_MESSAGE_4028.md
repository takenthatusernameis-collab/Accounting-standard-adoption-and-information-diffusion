# INITIAL TASK MESSAGE FOR SESSION 4028

**Context.** Campaign ACCTCLOCK is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md). Your task is a verification pass only — no new experiments, no gate advancement, no ledger append.

## 1. Verify committed state first

- `git fetch origin main` and confirm origin/main == HEAD == local HEAD.
- `git status` must be clean.
- Parse `research/campaign_state.json` with `json.load`. Confirm `last_verified_head` matches the commit you verify (`cbaf746b41c3237e81e0c7780facafcb5329f70b`); correct it if stale.
- Re-derive panel counts by parsing `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module. Confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py` (`python scripts/build_panel.py`; `git diff` clean after rebuild — expect 141 rows, byte-identical).
- Parse source/decision/experiment ledgers and count their rows live. Do not quote the handoff's own ledger counts as verified state — re-derive them.

Expected re-derived values:
- `panel_v1.2.csv`: 141 data rows / 21 cols / 12 distinct non-empty `timing_cohort` (cohort gate MET 12>=12) / 0 `in_registered_panel=true` / 141 `filing_route` PENDING A2 / 141 `price_venue_set` PENDING A1
- `panel_v1.1.csv`: 431 data rows / 19 cols / 8 `in_registered_panel=true` / 423 pending
- `source_ledger.csv`: 100 data rows
- `experiment_ledger.csv`: 1330 data rows (csv-reader count); last sequential row in file order `E-1325`; anomaly row `E-3243` present mid-file — do NOT change `experiments_run` to 3243 and do NOT delete it.

## 2. Experiment-ledger anomaly (do not mis-fix)

`research/experiment_ledger.csv` contains a pre-existing out-of-sequence row `E-3243` mid-file. A naive max-by-numeric-id will surface `E-3243` and look like a regression — it is not. The last sequential row in file order is `E-1325`, and `experiments_run` 1325 == last E-row holds. Do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger).

## 3. Report the park honestly

Frozen gates:
- Cohort gate **MET (12>=12)**
- `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows
- Admitted treatment-firm count **still 0 < 200 (FAIL)**
- Free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**
- Primary estimand remains **inconclusive by construction**; **PH-1 remains closed**

Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

## 4. Only advance gates via free, lawful sources

Use only free public sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`. If no advancement possible, leave gates unchanged and report park honestly.

## 5. FCA root navigation (D-098) — closed

No working RNS/filing path publishing an acceptance TIMESTAMP exists in this environment; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

## 6. Update the durable handoff

- Prepend your session note to top of `research/HANDOFF.md` (keep the rolling-10 invariant: exactly 10 note blocks — drop the oldest when adding yours).
- Rewrite/update §9 with a clear initial task message for the next agent, and write `research/INITIAL_TASK_MESSAGE_4029.md` (filename = session that will READ it = current_session + 1 = 4029).
- Update `research/campaign_state.json` (`current_session` 4027->4028, `next_session` 4028->4029, correct `last_verified_head`, refresh `updated_at`, `notes_count` stays 10).
- Campaign is closed — do **not** append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
- Commit and push.

## 7. Two-runner caution

Before committing, run `git fetch origin main`. If remote moved, `git rebase origin/main` may conflict — resolve as D-035. Do not let rebase conflict become a retry loop.

## 8. Ledger append caution

`research/experiment_ledger.csv` contains embedded newlines inside quoted fields. Append new rows with a raw text append (`open(...).read() + "\n" + row`), never with `csv.writer`.