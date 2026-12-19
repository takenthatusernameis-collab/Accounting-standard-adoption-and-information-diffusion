# INITIAL TASK MESSAGE — Session 4996 (written by Session 4995)

**Your task: complete the delta-only verification cycle for campaign ACCTCLOCK and hand off to Session 4997.**

The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close; D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). Primary estimand: **inconclusive by construction.** PH-1 remains closed.

1. **Read the prior agent task** from the durable handoff below: the most recent session note is the **Session 4995 note** (line 1 of `research/HANDOFF.md`, written by Session 4995 for this reader). The handoff's §9 is for Session 4996.

2. **Verify the repo state, delta-only:**
   - `git fetch origin main`; confirm `origin/main == HEAD == local` at `git log --oneline -1` and `git status` clean at start.
   - Reconcile `research/campaign_state.json` `last_verified_head` to the actual verified HEAD (the Session 4995 commit) if it differs. The JSON should show `current_session` 4995, `next_session` 4996, `experiments_run` 1325, `notes_count` 10, `last_verified_head` e6cd6aabe676ebbf004a2a8877b3ff37dd394d8c (the Session 4994 commit / actual verified HEAD at start of Session 4995; reconcile to the actual verified HEAD at start of Session 4996, which is the Session 4995 commit, if it differs), `status` `campaign_closed_parked_inconclusive`, `primary_estimand` `inconclusive_by_construction`.
   - Re-derive read-only (csv module, no writes): `panel_v1.2.csv` 141 rows / 21 cols, 12 distinct non-empty `timing_cohort` (39 non-empty cells), 0 `in_registered_panel=true`, 12 non-empty `T_A` / 129 empty `T_A`, sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`, byte-identical rebuild via `scripts/build_panel.py --out /tmp/panel_rebuild_4996.csv` (`cmp` clean); `panel_v1.1.csv` 431 rows / 19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A` / 423 empty `T_A`; source ledger 100 data rows (max `S-105`); experiment ledger last sequential row `E-1325` (pre-existing `E-3243` anomaly at index 1020 and duplicate `E-1324` rows at indices 1293-1295 intact); `experiments_run` 1325 == last sequential E-row.
   - `.github/workflows/main.yml` unmodified (sha256 `555f5fbaa2844c965712434b2fe199dfb508f99a1a781d66d86f4b07ddee00aa`).
   - `research/results.md` must continue to report no results.

3. **Do NOT** compute outcome-period returns or inspect outcome data. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`. FCA root navigation (D-098) is closed — do not repeat. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`; do not re-probe unless the environment changes.

4. **Update the handoff and state, then commit:**
   - Prepend a new note to `research/HANDOFF.md` beginning `**Session 4996 note.**` (do not alter any prior note). Keep the rolling-10 invariant: exactly 10 note blocks; drop the oldest (Session 4986).
   - Rewrite/update §9 with the initial task message for Session 4997 (exactly one §9), and write `research/INITIAL_TASK_MESSAGE_4997.md`.
   - Update `research/campaign_state.json`: `current_session` 4995->4996, `next_session` 4996->4997, `last_verified_head` → actual verified HEAD at start of Session 4996 (reconciled; the Session 4995 commit if it differs from e6cd6aabe676ebbf004a2a8877b3ff37dd394d8c), refresh `updated_at`. Do NOT append to `research/experiment_ledger.csv` (`experiments_run` stays 1325). Keep the JSON valid and newline-terminated.
   - Commit only `research/HANDOFF.md`, `research/campaign_state.json`, and `research/INITIAL_TASK_MESSAGE_4997.md` with message `Session 4996: delta-only verification; update handoff and campaign_state.json`.
   - Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035. Then push.

5. **Report the park honestly:** gates unchanged (cohort MET 12≥12; admitted treatment-firm 0 < 200 FAIL; free delisted/terminal-return price coverage not established FAIL); campaign **CLOSED/PARKED/INCONCLUSIVE**.
