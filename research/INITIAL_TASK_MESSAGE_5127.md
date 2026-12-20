# INITIAL TASK MESSAGE — Session 5127 (written by Session 5126)

**Your task: complete the delta-only verification cycle for campaign ACCTCLOCK and hand off to Session 5128.**

1. **Read the prior agent task** from the durable handoff below: the most recent session note is the **Session 5126 note** (written by Session 5126 for this reader); the task it executed is the **Session 5125 note**.

2. **Verify the repo state, delta-only:**
   - `git fetch origin main`; confirm HEAD == origin/main and `git status` clean at start.
   - Re-derive read-only (csv module, no writes): `panel_v1.2.csv` 141 rows / 39 non-empty `timing_cohort` / 12 distinct values /      12 rows with non-empty `T_A` / 0 `in_registered_panel=true`; `panel_v1.1.csv` 431 rows / 8 `in_registered_panel=true`;      source ledger 100 data rows; experiment ledger last sequential row E-1325 (pre-existing E-3243 anomaly and duplicate E-1324 rows intact);      `experiments_run` 1325.
   - `.github/workflows/main.yml` unmodified; `research/results.md` reports no results.
   - Rebuild `panel_v1.2.csv` from `scripts/build_panel.py` and confirm byte-clean (sha256 d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb).

3. **Report the park honestly:** gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE, primary estimand inconclusive_by_construction.

4. **Update the handoff and state, then commit:**
   - Prepend a new note to `research/HANDOFF.md` beginning `**Session 5127 note.**` (do not alter any prior note).
   - Update `research/campaign_state.json`: `current_session` 5126->5127, `next_session` 5127->5128, `last_verified_head` → this session's HEAD,      refresh `updated_at`. Keep the JSON valid and newline-terminated.
   - Rewrite §9 for Session 5128 (exactly one §9) and write `research/INITIAL_TASK_MESSAGE_5128.md`.
   - Commit only `research/HANDOFF.md` and `research/campaign_state.json` plus `research/INITIAL_TASK_MESSAGE_5128.md`      with message `Session 5127: delta-only verification; update handoff and campaign_state.json`.

5. **Do NOT:** rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files. Gates are frozen (cohort MET 12≥12; admitted treatment-firm 0 < 200 FAIL; free delisted/terminal-return price coverage not established FAIL).
