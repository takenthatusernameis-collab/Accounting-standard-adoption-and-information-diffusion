# INITIAL TASK MESSAGE — Session 5214 (written by Session 5213)

**Your task: complete the delta-only verification cycle for campaign ACCTCLOCK and hand off to Session 5215.**

1. **Read the prior agent task** from the durable handoff below: the most recent session note is the **Session 5213 note** (line 2, written by Session 5213 for this reader); the task it executed is the **Session 5212 note** (line 4).

2. **Verify the repo state, delta-only:**
   - `git fetch origin main`; confirm HEAD == origin/main and `git status` clean at start.
   - `research/campaign_state.json` parses and shows `current_session` 5213, `next_session` 5214, `experiments_run` 1325, `notes_count` 10, `last_verified_head` (whatever Session 5213 set; reconcile to the actual verified HEAD at start of Session 5214 if it differs), `status` campaign_closed_parked_inconclusive, `primary_estimand` inconclusive_by_construction.
   - Re-derive read-only (csv module, no writes): `panel_v1.2.csv` 141 rows / 21 cols / 12 distinct non-empty `timing_cohort` / 39 non-empty cohort rows / 12 rows with non-empty `T_A` / 0 `in_registered_panel=true` / 1 distinct `filing_route` / 1 distinct `price_venue_set`; `panel_v1.1.csv` 431 rows / 19 cols / 8 `in_registered_panel=true` / 8 non-empty `T_A`; source ledger 100 data rows, max numeric source_id S-105; experiment ledger 1297 data rows, last run_id E-1325, pre-existing E-3243 anomaly (1 row) intact and 3 pre-existing E-1324 rows intact.
   - `.github/workflows/main.yml` unmodified; `research/results.md` reports no results.
   - Rebuild `panel_v1.2.csv` from `scripts/build_panel.py` and confirm byte-clean (sha256 d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb).

3. **Report the park honestly:** gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE. Do not compute outcome-period returns or inspect outcome data.

4. **Update the handoff and state, then commit:**
   - Prepend a new note to `research/HANDOFF.md` beginning `**Session 5214 note.**` (do not alter any prior note block; keep exactly 10 note blocks, dropping the oldest, Session 5204).
   - Rewrite §9 with the initial task message for Session 5215 (exactly one §9) and write `research/INITIAL_TASK_MESSAGE_5215.md`.
   - Update `research/campaign_state.json`: `current_session` 5213->5214, `next_session` 5214->5215, `last_verified_head` -> actual verified HEAD at start of Session 5214, `updated_at` to current ISO timestamp. Keep the JSON valid and newline-terminated.
   - Commit only `research/HANDOFF.md`, `research/campaign_state.json`, and `research/INITIAL_TASK_MESSAGE_5215.md` with message `Session 5214: delta-only verification; update handoff and campaign_state.json`.

5. **Do NOT:** rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files.
