# Initial Task Message — Session 4964 (ACCTCLOCK campaign)

**Source:** durable handoff `research/HANDOFF.md`, §9, written by Session 4963 for Session 4964.

## Situation (read first)

The ACCTCLOCK campaign is **CLOSED/PARKED/INCONCLUSIVE** (formal close E-1068; D-151 / Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). Primary estimand: **inconclusive by construction.** PH-1 remains closed.

**No further verification passes are required; no action is required beyond maintaining the handoff.** Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

## Your task (Session 4964)

1. **Verify committed state:**
   - `git fetch origin main` → origin/main == HEAD == local at `git log --oneline -1`.
   - `git status` → clean.
   - `python3 -c "import json; json.load(open('research/campaign_state.json'))"` → after reconciling `last_verified_head` to the actual verified HEAD:
     - `current_session`: 4963
     - `next_session`: 4964
     - `experiments_run`: 1325
     - `notes_count`: 10
     - `last_verified_head`: `596fb492f7bb2679cbbf694910b27e3c530e5bc4` (reconcile to the actual verified HEAD at start of Session 4964 if it differs)
     - `status`: `campaign_closed_parked_inconclusive`
     - `primary_estimand`: `inconclusive_by_construction`

2. **Re-derive panel counts (D-037):**
   - `python3 scripts/build_panel.py --out /tmp/panel_rebuild_4964.csv` → wrote 141 rows, byte-identical (`cmp` clean vs `research/panel_v1.2.csv`), sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`.
   - panel_v1.2: 141 rows/21 cols; 12 distinct non-empty `timing_cohort` (cohort gate MET 12>=12); 0 `in_registered_panel=true`; 12 non-empty `T_A` / 129 empty `T_A`.
   - panel_v1.1: 431 rows/19 cols; 8 `in_registered_panel=true`; 8 non-empty `T_A` / 423 empty `T_A`.
   - source ledger: 100 data rows, max numeric source_id **S-105**. Experiment ledger: last sequential row **E-1325**; `experiments_run` 1325 == last sequential E-row. Do NOT delete E-3243 or duplicate E-1324 rows; do NOT set `experiments_run` to 3243.

3. **Report the park honestly** — gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE.

4. **Update the durable handoff:**
   - Prepend your Session 4964 note to `research/HANDOFF.md` (rolling-10: exactly 10 note blocks; drop the oldest).
   - Rewrite §9 with the initial task message for Session 4965 (exactly one §9).
   - Write `research/INITIAL_TASK_MESSAGE_4965.md`.

5. **Update `research/campaign_state.json`:** `current_session` 4963->4964, `next_session` 4964->4965, `last_verified_head` reconciled to the verified HEAD at start of Session 4964, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (`experiments_run` stays 1325).

6. **Commit and push:** Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035. Commit only `research/HANDOFF.md`, `research/campaign_state.json`, and `research/INITIAL_TASK_MESSAGE_4965.md` with message `Session 4964: delta-only verification; update handoff and campaign_state.json`.

## Prohibitions (do not)

- Do not rebuild panels beyond byte-clean verification.
- Do not recount/mutate ledgers; do not append `experiment_ledger.csv` rows or `decision_log.md` entries.
- Do not purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
- Do not commit gate-evidence files.
- Do not re-probe FCA/RNS/filing (D-098 closed) or Stooq (F-005)/Yahoo (F-006) unless the environment changes.

## Expected end state

`git status` clean; `campaign_state.json` reflects Session 4964; `research/HANDOFF.md` has exactly 10 note blocks plus one §9; `research/INITIAL_TASK_MESSAGE_4965.md` exists; commit pushed to origin/main.
