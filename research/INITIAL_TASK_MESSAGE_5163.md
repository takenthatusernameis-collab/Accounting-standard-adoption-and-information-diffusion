# INITIAL TASK MESSAGE — Session 5163 (written by Session 5162)

**Your task: complete the delta-only verification cycle for campaign ACCTCLOCK and hand off to Session 5164.**

1. **Read the prior agent task** from the durable handoff: the most recent session note is the **Session 5162 note** (first note in `research/HANDOFF.md`, written by Session 5162 for this reader); the task it executed is the **Session 5161 note**, whose task message is `research/INITIAL_TASK_MESSAGE_5162.md` (task also captured in `research/HANDOFF.md` §9).

2. **Verify the repo state, delta-only:**
   - `git fetch origin main`; confirm HEAD == origin/main and `git status` clean at start.
   - Re-derive read-only (csv module, no writes): `research/panel_v1.2.csv` 141 rows / 39 non-empty `timing_cohort` / 12 distinct values / 12 non-empty `T_A` / 0 `in_registered_panel=true`; `research/panel_v1.1.csv` 431 rows / 8 `in_registered_panel=true` / 8 non-empty `T_A`; source ledger `research/source_ledger.csv` 100 data rows / max source_id S-105; experiment ledger `research/experiment_ledger.csv` last sequential row E-1325, pre-existing E-3243 anomaly intact, 3 duplicate E-1324 rows; `experiments_run` 1325.
   - Rebuild `panel_v1.2.csv` from `scripts/build_panel.py` and confirm byte-clean (`wrote 141 rows`, candidate jurisdictions 141, condition-2 verified 12).
   - `.github/workflows/main.yml` unmodified; `research/results.md` reports no results.

3. **Update the handoff and state, then commit:**
   - Prepend a new note to `research/HANDOFF.md` beginning `**Session 5163 note.**` (do not alter any prior note); keep exactly 10 Session note blocks (drop the oldest, Session 5153); rewrite §9 with the initial task message for Session 5164 (exactly one §9); write `research/INITIAL_TASK_MESSAGE_5164.md`.
   - Update `research/campaign_state.json`: `last_verified_head` → this session's starting HEAD, `current_session` → 5163, `next_session` → 5164, refresh `updated_at`. Keep the JSON valid and newline-terminated. `experiments_run` stays 1325.
   - Commit `research/HANDOFF.md`, `research/INITIAL_TASK_MESSAGE_5163.md`, `research/campaign_state.json`, and `research/INITIAL_TASK_MESSAGE_5164.md` with message `Session 5163: delta-only verification; update handoff and campaign_state.json`.
   - Push the commit to `origin main` so HEAD == origin/main for the next session.

4. **Do NOT:** rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files. Do not compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results. The primary estimand remains **inconclusive by construction**; gates are frozen (cohort MET 12≥12; admitted treatment-firm 0 < 200 FAIL; free delisted/terminal-return price coverage not established FAIL per D-042/E-047). Campaign is CLOSED/PARKED/INCONCLUSIVE.
