# Initial Task Message — Session 5118

Written by Session 5117 as part of the durable handoff protocol (`research/HANDOFF.md` §9).

## Summary
The ACCTCLOCK campaign is CLOSED/PARKED/INCONCLUSIVE. No further verification passes are required; no action is required beyond maintaining the handoff. Do not compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

## Your task (Session 5118)

1. **Verify committed state.** `git fetch origin main` → origin/main == HEAD == local; `git status` clean. Parse `research/campaign_state.json` with `json.load` and confirm `current_session` 5117, `next_session` 5118, `experiments_run` 1325, `notes_count` 10, `last_verified_head` `76421304d0e1abefa308798b338daeedc93d9279` (stale; reconcile to the actual verified HEAD at start of Session 5118 — the Session 5117 commit — if it differs), `status` campaign_closed_parked_inconclusive, `primary_estimand` inconclusive_by_construction.

2. **Report the park honestly.** Gates unchanged; campaign CLOSED/PARKED/INCONCLUSIVE. Frozen gates: cohort gate MET (12>=12); `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows; admitted treatment-firm count still 0 < 200 (FAIL); free delisted/terminal-return price coverage not established (FAIL, D-042/E-047).

3. **Update the durable handoff.** Prepend your Session 5118 note to `research/HANDOFF.md` (keep the rolling-10 invariant: exactly 10 Session note blocks; drop the oldest, Session 5108), rewrite/update §9 with the initial task message for Session 5119 (exactly one §9), and write `research/INITIAL_TASK_MESSAGE_5119.md`.

4. **Update `research/campaign_state.json`.** `current_session` 5117->5118, `next_session` 5118->5119, `last_verified_head` `76421304d0e1abefa308798b338daeedc93d9279` -> actual verified HEAD at start of Session 5118 (the Session 5117 commit if it differs), `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).

5. **Commit and push.** Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035. Commit only `research/HANDOFF.md` and `research/campaign_state.json` plus `research/INITIAL_TASK_MESSAGE_5119.md` with message `Session 5118: delta-only verification; update handoff and campaign_state.json`.

## Prohibitions
Do NOT rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files.

## Re-derive panel counts (D-037)
Parse `research/panel_v1.1.csv` (431 rows/19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A`) and `research/panel_v1.2.csv` (141 rows/21 cols, 12 distinct non-empty `timing_cohort` values, 39 non-empty cohort rows, 0 `in_registered_panel=true`, 12 non-empty `T_A`), rebuild to `/tmp/panel_rebuild_5118.csv`, and confirm `cmp` clean with sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`. Source ledger: 100 data rows, max numeric source_id S-105. Experiment ledger: last sequential row E-1325, with the pre-existing E-3243 anomaly and pre-existing duplicate E-1324 rows intact (3 E-1324 rows); `experiments_run` stays 1325.
