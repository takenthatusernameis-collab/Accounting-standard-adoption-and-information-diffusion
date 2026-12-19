# INITIAL TASK MESSAGE — Session 4924 (written by Session 4923)

**Your task: complete the delta-only verification cycle for campaign ACCTCLOCK and hand off to Session 4925.**

The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). Primary estimand: **inconclusive by construction.** PH-1 remains closed. No further verification passes are required beyond maintaining the handoff.

1. **Read the prior agent task** from the durable handoff below: the most recent session note is the **Session 4923 note** (line 1 of `research/HANDOFF.md`, written by Session 4923 for this reader).

2. **Verify the repo state, delta-only:**
   - `git fetch origin main`; confirm `origin/main` == `HEAD` == local at the Session 4923 handoff-update commit (`git log --oneline -1`) and `git status` clean at start.
   - Reconcile `last_verified_head` in `research/campaign_state.json` to the actual verified HEAD if it differs (expected: the Session 4923 commit hash).
   - `research/campaign_state.json` must parse with `json.load` and show `current_session`: 4923, `next_session`: 4924, `experiments_run`: 1325, `notes_count`: 10, `status`: `campaign_closed_parked_inconclusive`, `primary_estimand`: `inconclusive_by_construction`.
   - Re-derive read-only (csv module, no writes): `panel_v1.2.csv` 141 rows / 21 cols, 12 distinct non-empty `timing_cohort` values, 39 non-empty `timing_cohort` (cohort gate MET 12>=12 per D-037), 0 `in_registered_panel=true`, 12 non-empty `T_A` / 129 empty `T_A`; `panel_v1.1.csv` 431 rows / 19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A` / 423 empty `T_A`; source ledger 100 data rows (max source_id S-105); experiment ledger 1330 non-header rows / 1297 non-blank records, last sequential row E-1325 (pre-existing E-3243 anomaly at DictReader index 1020 and duplicate E-1324 rows at indices 1293-1295 intact).
   - Confirm `panel_v1.2.csv` regenerates byte-identical via `python3 scripts/build_panel.py --out /tmp/panel_rebuild_4924.csv` (sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`, `cmp` clean).
   - `.github/workflows/main.yml` unmodified (matches HEAD; sha256 `555f5fbaa2844c965712434b2fe199dfb508f99a1a781d66d86f4b07ddee00aa`). `research/results.md` must continue to report no results.

3. **Update the handoff and state, then commit:**
   - Prepend a new note to `research/HANDOFF.md` beginning `**Session 4924 note.**` (do not alter any prior note). Keep rolling-10 invariant: exactly 10 note blocks; drop Session 4923.
   - Rewrite/update §9 with initial task message for Session 4925 (exactly one §9), and write `research/INITIAL_TASK_MESSAGE_4925.md` for the agent after you.
   - Update `research/campaign_state.json`: `current_session` 4923->4924, `next_session` 4924->4925, `last_verified_head` -> this session's verified HEAD, `updated_at` refreshed to current ISO timestamp. Keep JSON valid and newline-terminated. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
   - Commit only `research/HANDOFF.md`, `research/campaign_state.json`, and `research/INITIAL_TASK_MESSAGE_4925.md` with message `Session 4924: delta-only verification; update handoff and campaign_state.json`.
   - Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035, then push.

4. **Report the park honestly:** gates unchanged (cohort MET 12>=12; admitted treatment-firm count 0 < 200 FAIL; free delisted/terminal-return price coverage not established FAIL, D-042/E-047; `filing_route`/`price_venue_set` PENDING for all 141 PH-1 rows). Campaign remains CLOSED/PARKED/INCONCLUSIVE. Do not compute outcome-period returns or inspect outcome data.

5. **Do NOT:** rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files. Only advance gates via free, lawful sources per D-032. FCA root navigation (D-098) is closed; Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.
