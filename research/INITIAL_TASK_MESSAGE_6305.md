# Initial Task Message — Session 6305

**Written by:** Session 6304 (durable handoff protocol)
**Campaign:** ACCTCLOCK — **CLOSED/PARKED/INCONCLUSIVE**

## Your task
1. Verify committed state: `git fetch origin main` should show origin/main == HEAD == local at `9f6bc226` (the Session 6303 handoff-update commit; see `git log --oneline -1`). Reconcile `last_verified_head` in `research/campaign_state.json` to the actual verified HEAD at the start of Session 6305 if it differs from `9f6bc226118ba081fff7c8ebf8ee5813a683ac14`. `git status` must be clean.
2. Report the park honestly: gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE. Primary estimand inconclusive by construction; PH-1 remains closed; `research/results.md` reports no results.
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (rolling-10 invariant: exactly 10 note blocks), rewrite §9 with the initial task message for Session 6306 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_6306.md`.
4. Update `research/campaign_state.json`: `current_session` 6304->6305, `next_session` 6305->6306, `last_verified_head` reconciled to actual verified HEAD at start of Session 6305, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (`experiments_run` stays 1325).
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035.

## Committed state to verify (`research/campaign_state.json` via `json.load`)
- `current_session`: 6304
- `next_session`: 6305
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: `9f6bc226118ba081fff7c8ebf8ee5813a683ac14` (reconcile if it differs)
- `status`: `campaign_closed_parked_inconclusive`

## Re-derive panel counts (D-037)
Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` with the `csv` module and confirm `panel_v1.2.csv` regenerates:
```
python3 scripts/build_panel.py --out /tmp/panel_rebuild_6305.csv
# wrote 141 rows to /tmp/panel_rebuild_6305.csv
# candidate jurisdictions: 141; condition-2 verified: 12
```
Expected: 141 rows, byte-identical (`cmp` clean), sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`.

**Panel_v1.2.csv:** 141 data rows / 21 cols / 12 distinct non-empty `timing_cohort` (39 non-empty rows; cohort gate MET 12>=12) / 0 `in_registered_panel=true` / 12 non-empty `T_A` / 129 empty `T_A`.
**Panel_v1.1.csv:** 431 data rows / 19 cols / 8 `in_registered_panel=true` / 8 non-empty `T_A` / 423 empty `T_A`.
**Source ledger:** 100 data rows, max source_id **S-105**.
**Experiment ledger:** last sequential row **E-1325**; `experiments_run` 1325 == last sequential E-row. Do NOT change to 3243; do NOT delete historical rows.

## Gates (frozen)
- Cohort gate: **MET (12>=12)**
- Admitted treatment-firm count: **0 < 200 (FAIL)**
- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**
- `filing_route` / `price_venue_set`: PENDING for all 141 PH-1 rows

## Constraints
- Advance gates only via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
- FCA root navigation (D-098) — closed. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`; do not re-probe unless the environment changes.
