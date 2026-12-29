## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 6309)

**Context.** This is the initial task message for Session 6309, written by Session 6308 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE**. No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the commit that was HEAD at the start of Session 6308 (`e49fa2bd`, the Session 6307 handoff-update commit; see `git log --oneline -1`). Reconcile `last_verified_head` to the actual verified HEAD at the start of Session 6309, which should be the Session 6308 handoff-update commit created by this session (the next commit after `e49fa2bd`), if it differs. `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:
- `current_session`: 6308
- `next_session`: 6309
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: `e49fa2bd5a647d664b0ec0594e5273b085e75a96` (reconcile to actual verified HEAD at start of Session 6309 if it differs)
- `status`: `campaign_closed_parked_inconclusive`

**Re-derive panel counts (D-037).** Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:
```
python3 scripts/build_panel.py --out /tmp/panel_rebuild_6309.csv
# wrote 141 rows to /tmp/panel_rebuild_6309.csv
# candidate jurisdictions: 141; condition-2 verified: 12
```
Expected: 141 rows, byte-identical (`cmp` clean), sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`.

**Panel_v1.2.csv expected derived counts:**
- 141 data rows / 21 cols
- 12 distinct non-empty `timing_cohort` values; 39 of 141 rows have non-empty timing_cohort (cohort gate MET 12>=12 per D-037)
- 0 `in_registered_panel=true` (141 `pending`)
- 12 non-empty `T_A` / 129 empty `T_A`

**Panel_v1.1.csv expected derived counts:**
- 431 data rows / 19 cols
- 8 `in_registered_panel=true` (423 `pending`)
- 8 non-empty `T_A` / 423 empty `T_A`

**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand **inconclusive by construction.** **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data.

**Your task (Session 6309):**
1. Verify committed state as described above.
2. Report the park honestly.
3. Update the durable handoff: prepend your session note, rewrite §9 with initial task message for Session 6310, write `research/INITIAL_TASK_MESSAGE_6310.md`.
4. Update `research/campaign_state.json`: `current_session` 6308->6309, `next_session` 6309->6310, `last_verified_head` reconciled, `updated_at` to current ISO timestamp.
5. Commit and push.
