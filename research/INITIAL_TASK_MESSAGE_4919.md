# INITIAL TASK MESSAGE — Session 4919 (written by Session 4918)

**Your task: complete the delta-only verification cycle for campaign ACCTCLOCK and hand off to Session 4920.**

1. **Read the prior agent task** from the durable handoff below: the most recent session note is the **Session 4918 note** (line 1, written by Session 4918 for this reader); the task it executed is the **Session 4917 note** (no longer in the rolling-10; it was dropped by Session 4918). The task message you are executing is **§9 — Initial Task Message for Session 4919** in `research/HANDOFF.md`.

2. **Verify the repo state, delta-only:**
   - `git fetch origin main`; confirm HEAD == origin/main and `git status` clean at start.
   - Reconcile `last_verified_head` in `research/campaign_state.json` to the actual verified HEAD at the start of Session 4919 (the Session 4918 handoff-update commit shown by `git log --oneline -1`).
   - Re-derive read-only (csv module, no writes): `panel_v1.2.csv` 141 rows / 21 cols / 12 distinct non-empty `timing_cohort` / 39 non-empty `timing_cohort` / 12 non-empty `T_A` / 0 `in_registered_panel=true` / sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`; `panel_v1.1.csv` 431 rows / 19 cols / 8 `in_registered_panel=true` / 8 non-empty `T_A`; source ledger 100 data rows, max numeric source_id S-105; experiment ledger last sequential row E-1325, `experiments_run` 1325 == last sequential E-row; pre-existing E-3243 anomaly and duplicate E-1324 rows intact.
   - Rebuild `panel_v1.2.csv` from `scripts/build_panel.py --out /tmp/panel_rebuild_4919.csv` and confirm byte-clean (`cmp` clean against `research/panel_v1.2.csv`).
   - `research/results.md` must continue to report no results.
   - `.github/workflows/main.yml` must not be modified.

3. **Report the park honestly:** gates unchanged (cohort MET 12>=12; admitted treatment-firm 0 < 200 FAIL; free delisted/terminal-return price coverage not established FAIL), campaign CLOSED/PARKED/INCONCLUSIVE, primary estimand inconclusive by construction, PH-1 remains closed. Do not compute outcome-period returns or inspect outcome data.

4. **Update the handoff and state, then commit:**
   - Prepend a new note to `research/HANDOFF.md` beginning `**Session 4919 note.**` (do not alter any prior note).
   - Keep the rolling-10 invariant: exactly 10 note blocks; drop Session 4918.
   - Rewrite/update §9 with initial task message for Session 4920 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_4920.md` for the agent after you.
   - Update `research/campaign_state.json`: `current_session` 4918->4919, `next_session` 4919->4920, `last_verified_head` -> actual verified HEAD at start of Session 4919 (reconciled), `notes_count` -> length of the notes array (10), `updated_at` refreshed. Keep the JSON valid and newline-terminated. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
   - Commit only `research/HANDOFF.md` and `research/campaign_state.json` plus `research/INITIAL_TASK_MESSAGE_4920.md` with message `Session 4919: delta-only verification; update handoff and campaign_state.json`.

5. **Do NOT:** rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files.
