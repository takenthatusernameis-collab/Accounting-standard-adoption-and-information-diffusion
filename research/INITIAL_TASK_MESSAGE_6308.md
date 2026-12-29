## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 6308)

**Context.** This is the initial task message for Session 6308, written by Session 6307 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE**. No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the commit that was HEAD at the start of Session 6307 (`15efb63a`, the checkpoint commit). Reconcile `last_verified_head` to the actual verified HEAD at the start of Session 6308. `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:
- `current_session`: 6307
- `next_session`: 6308
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: `15efb63a7783ad604f68f0c891306d0ecfff91a1` (reconcile if differs)
- `status`: `campaign_closed_parked_inconclusive`

**Re-derive panel counts (D-037).** `research/panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`, 141 rows, byte-identical rebuild. `research/panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df`, 431 rows.

**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand **inconclusive by construction.** **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data.

**Your task (Session 6308):**
1. Verify committed state as described above.
2. Report the park honestly.
3. Update the durable handoff: prepend your session note, rewrite §9 with initial task message for Session 6309, write `research/INITIAL_TASK_MESSAGE_6309.md`.
4. Update `research/campaign_state.json`: `current_session` 6307->6308, `next_session` 6308->6309, `last_verified_head` reconciled, `updated_at` to current ISO timestamp.
5. Commit and push.
