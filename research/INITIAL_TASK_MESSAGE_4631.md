# INITIAL TASK MESSAGE — Session 4631

**Campaign:** ACCTCLOCK — CLOSED/PARKED/INCONCLUSIVE (primary estimand: inconclusive by construction). PH-1 remains closed.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at **ee991d43** (full `ee991d43a1a5fc5108eef513c0b7eb5edd1c6a59`, verified HEAD at the start of Session 4630; reconcile `last_verified_head` to the actual verified HEAD at the start of Session 4631 if it differs). `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:
- `current_session`: 4630
- `next_session`: 4631
- `experiments_run`: 1325
- `notes_count`: 7
- `last_verified_head`: `ee991d43a1a5fc5108eef513c0b7eb5edd1c6a59`
- `status`: `campaign_closed_parked_inconclusive`
- `primary_estimand`: `inconclusive_by_construction`

**Re-derive panel counts (D-037).** Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module. Confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:
```
python3 scripts/build_panel.py --out /tmp/panel_rebuild_4631.csv
# wrote 141 rows to /tmp/panel_rebuild_4631.csv
# candidate jurisdictions: 141; condition-2 verified: 12
```
Expected: 141 rows, byte-identical (`cmp` clean), sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`.

**Panel_v1.2.csv expected derived counts:**
- 141 data rows / 21 cols
- 12 distinct non-empty `timing_cohort` values; 39 of 141 rows have non-empty timing_cohort (cohort gate MET 12>=12 per D-037)
- 0 `in_registered_panel=true` (141 `pending`)
- 12 non-empty `T_A` / 129 empty `T_A`
- `filing_route` and `price_venue_set` PENDING for all 141 rows

**Panel_v1.1.csv expected derived counts:**
- 431 data rows / 19 cols
- 8 `in_registered_panel=true` (423 `pending`)
- 8 non-empty `T_A` / 423 empty `T_A`

**Source ledger:** `research/source_ledger.csv` — 100 data rows, last in file order and numeric max source_id **S-105**.

**Experiment ledger:** `research/experiment_ledger.csv` — last sequential row **E-1325**. 1330 non-header csv rows / 1297 non-blank records via `csv.DictReader`. Pre-existing out-of-sequence anomaly **E-3243** at DictReader zero-based index **1020**. Do NOT change `experiments_run` to 3243 and do NOT delete the historical row. `experiments_run` 1325 == last sequential E-row holds.

**Gates (frozen, no change):**
- Cohort gate: **MET (12>=12 per D-037)**
- Admitted treatment-firm count: **0 < 200 (FAIL)**
- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**
- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows

**Your task (Session 4631):**
1. Verify committed state (reconcile `last_verified_head` to the actual verified HEAD at start of Session 4631).
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite §9 with initial task message for Session 4632 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_4632.md`.
4. Update `research/campaign_state.json`: `current_session` 4630->4631, `next_session` 4631->4632, `last_verified_head` reconciled, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (`experiments_run` stays 1325).
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035.
