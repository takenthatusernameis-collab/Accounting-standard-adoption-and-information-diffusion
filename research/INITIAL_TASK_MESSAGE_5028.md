# INITIAL TASK MESSAGE — Session 5028 (written by Session 5027)

**Your task: complete the delta-only verification cycle for campaign ACCTCLOCK and hand off to Session 5029.**

1. **Read the prior agent task** from the durable handoff below: the most recent session note is the **Session 5027 note** (line 1, written by Session 5027 for this reader); the task it executed is the **Session 5026 note** (line 3).
2. **Verify the repo state, delta-only:**
   - `git fetch origin main`; confirm HEAD == origin/main and `git status` clean at start.
   - `research/campaign_state.json` parsed with `json.load`; it should show `current_session` 5027, `next_session` 5028, `experiments_run` 1325, `notes_count` 10, `last_verified_head` fea242957d3f013c10906f08a1af4dbf546b9096 (reconcile `last_verified_head` to the actual verified HEAD at the start of Session 5028 — the Session 5027 commit shown by `git log --oneline -1` — if it differs), `status` `campaign_closed_parked_inconclusive`, `primary_estimand` `inconclusive_by_construction`.
   - Re-derive read-only (csv module, no writes): `panel_v1.2.csv` 141 rows / 21 cols / 12 distinct non-empty `timing_cohort` / 39 non-empty `timing_cohort` / 0 `in_registered_panel=true` / 12 non-empty `T_A` / 129 empty `T_A`; `panel_v1.1.csv` 431 rows / 8 `in_registered_panel=true`; source ledger 100 data rows (max source_id S-105); experiment ledger last sequential run_id E-1325 at DictReader index 1296 (`experiments_run` 1325 == last sequential E-row; pre-existing E-3243 anomaly at index 1020 and duplicate E-1324 rows at indices 1293-1295 intact).
   - Rebuild `panel_v1.2.csv` from `scripts/build_panel.py` and confirm byte-clean (`cmp` clean; sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`).
   - `research/results.md` reports no results; `.github/workflows/main.yml` unmodified.
3. **Do not** compute outcome-period returns or inspect outcome data. Campaign is CLOSED/PARKED/INCONCLUSIVE; primary estimand inconclusive by construction; PH-1 remains closed.
4. **Update the handoff and state, then commit:**
   - Prepend a new note to `research/HANDOFF.md` beginning `**Session 5028 note.**` (do not alter any prior note). Keep the rolling-10 invariant: exactly 10 Session note blocks; drop the oldest, Session 5018.
   - Rewrite/update §9 with the initial task message for Session 5029 (exactly one §9); write `research/INITIAL_TASK_MESSAGE_5029.md`.
   - Update `research/campaign_state.json`: `current_session` 5027->5028, `next_session` 5028->5029, `last_verified_head` fea242957d3f013c10906f08a1af4dbf546b9096 -> actual verified HEAD at the start of Session 5028 (the Session 5027 commit, shown by `git log --oneline -1`), `updated_at` refreshed to current ISO timestamp. Keep `experiments_run` 1325; do NOT append `research/experiment_ledger.csv`.
   - Commit only `research/HANDOFF.md`, `research/campaign_state.json`, and `research/INITIAL_TASK_MESSAGE_5029.md` with message `Session 5028: delta-only verification; update handoff and campaign_state.json`.
5. **Do NOT:** rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035.
