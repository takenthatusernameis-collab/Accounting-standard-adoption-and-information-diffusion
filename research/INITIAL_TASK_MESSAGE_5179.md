# INITIAL TASK MESSAGE — Session 5179 (written by Session 5178)

**Your task: complete the delta-only verification cycle for campaign ACCTCLOCK and hand off to Session 5180.**

**Context.** This is the initial task message for Session 5179, written by Session 5178 as part of the durable handoff protocol. No further verification passes are required; no action is required beyond maintaining the handoff. Do not compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results. Campaign is CLOSED/PARKED/INCONCLUSIVE; gates unchanged. The verified HEAD at the start of Session 5178 was `e0acee2a599884e4fbadb08e97ba341a5d34591c`; reconcile `last_verified_head` to whatever `git fetch origin main` shows at the start of Session 5179.

**Your task (Session 5179)**

  1. **Verify committed state:** `git fetch origin main` → origin/main == HEAD == local; `git status` clean; `research/campaign_state.json` parses and shows `current_session` 5178, `next_session` 5179, `experiments_run` 1325, `notes_count` 10, `last_verified_head` `e0acee2a599884e4fbadb08e97ba341a5d34591c` (stale; reconcile to the actual verified HEAD at start of Session 5179 if it differs), `status` campaign_closed_parked_inconclusive, `primary_estimand` inconclusive_by_construction.

  2. **Report the park honestly:** gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE.

  3. **Update the durable handoff:** prepend your Session 5179 note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 Session note blocks; drop the oldest, Session 5169), rewrite/update §9 with the initial task message for Session 5180 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_5180.md`. Do not alter any prior note block.

  4. **Update `research/campaign_state.json`:** `current_session` 5178->5179, `next_session` 5179->5180, `last_verified_head` `e0acee2a599884e4fbadb08e97ba341a5d34591c` -> actual verified HEAD at start of Session 5179, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).

  5. **Commit and push.** Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035. Commit only `research/HANDOFF.md` and `research/campaign_state.json` plus `research/INITIAL_TASK_MESSAGE_5180.md` with message `Session 5179: delta-only verification; update handoff and campaign_state.json`.

**Prohibitions**

  Do NOT rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files.

**Re-derive panel counts (D-037)**

  parse `research/panel_v1.1.csv` (431 rows/19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A`) and `research/panel_v1.2.csv` (141 rows/21 cols, 12 distinct non-empty `timing_cohort` values, 39 non-empty cohort rows, 0 `in_registered_panel=true`, 12 non-empty `T_A`), rebuild to `/tmp/panel_rebuild_5179.csv`, and confirm `cmp` clean with sha256 d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb. Source ledger: 100 data rows, max numeric source_id S-105. Experiment ledger: last sequential row E-1325, with the pre-existing E-3243 anomaly and pre-existing duplicate E-1324 rows intact (3 E-1324 rows); `experiments_run` stays 1325.
