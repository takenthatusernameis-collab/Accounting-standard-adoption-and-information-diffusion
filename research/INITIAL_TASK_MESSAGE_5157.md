# INITIAL TASK MESSAGE — Session 5157

Written by Session 5156 as part of the durable handoff protocol (§9 of research/HANDOFF.md).

## Context

Campaign ACCTCLOCK is CLOSED/PARKED/INCONCLUSIVE. Gates are unchanged:
- admitted_treatment_firm: met=false, threshold=200, value=0
- cohort: met=true, threshold=12, value=12 (per D-037)
- free_delisted_terminal_return_price_coverage: met=false, established=false (D-042/E-047)

`research/results.md` reports no results; no data purchased, no results computed; PH-1 remains closed; primary estimand is inconclusive_by_construction.
Do not compute outcome-period returns or inspect outcome data.

Verified HEAD at the start of Session 5156: `3b5cf899a3e749592f47ed05be6f7fa5829e72a7` (Session 5155 commit).
Reconcile `last_verified_head` to whatever `git fetch origin main` shows at the start of Session 5157.

## Your task (Session 5157)

1. **Verify committed state:** `git fetch origin main` → origin/main == HEAD == local; `git status` clean; `research/campaign_state.json` parses and shows `current_session` 5156, `next_session` 5157, `experiments_run` 1325, `notes_count` 10, `last_verified_head` `3b5cf899a3e749592f47ed05be6f7fa5829e72a7` (stale; reconcile to the actual verified HEAD at start of Session 5157 if it differs), `status` campaign_closed_parked_inconclusive, `primary_estimand` inconclusive_by_construction.

2. **Report the park honestly:** gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE.

3. **Update the durable handoff:** prepend your Session 5157 note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 Session note blocks; drop the oldest, Session 5147), rewrite/update §9 with the initial task message for Session 5158 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_5158.md`.

4. **Update `research/campaign_state.json`:** `current_session` 5156->5157, `next_session` 5157->5158, `last_verified_head` `3b5cf899a3e749592f47ed05be6f7fa5829e72a7` -> actual verified HEAD at start of Session 5157, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).

5. **Commit and push.** Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035. Commit only `research/HANDOFF.md` and `research/campaign_state.json` plus `research/INITIAL_TASK_MESSAGE_5158.md` with message `Session 5157: delta-only verification; update handoff and campaign_state.json`.

## Prohibitions

Do NOT rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files.

## Re-derive panel counts (D-037)

parse `research/panel_v1.1.csv` (431 rows/19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A`) and `research/panel_v1.2.csv` (141 rows/21 cols, 12 distinct non-empty `timing_cohort` values, 39 non-empty cohort rows, 0 `in_registered_panel=true`, 12 non-empty `T_A`), rebuild to `/tmp/panel_rebuild_5157.csv`, and confirm `cmp` clean with sha256 d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb. Source ledger: 100 data rows, max numeric source_id S-105. Experiment ledger: last sequential row E-1325, with the pre-existing E-3243 anomaly and pre-existing duplicate E-1324 rows intact (3 E-1324 rows); `experiments_run` stays 1325.
