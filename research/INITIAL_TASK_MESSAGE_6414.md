**Context.** This is the initial task message for Session 6414, written by Session 6413 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE**; gates are unchanged (cohort MET (12 >= 12); admitted treatment-firm count 12 < 200 (FAIL); free delisted/terminal-return price coverage not established (FAIL, D-042/E-047)), and `research/results.md` reports no results. No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD at the Session 6413 handoff-update commit. `research/campaign_state.json` should show `current_session`: 6413, `next_session`: 6414, `last_verified_head`: `1b206c3ebfbb197f9f3edbb002e3fbe55a6a8814` (reconcile to actual verified HEAD at start of Session 6414, i.e. the Session 6413 handoff-update commit), `experiments_run`: 1325, `status`: `campaign_closed_parked_inconclusive`.

**Your task (Session 6414):**
1. Verify committed state and reconcile `last_verified_head`.
2. Report the park honestly.
3. Update the durable handoff: prepend your session note, rewrite §9 for Session 6415, write `research/INITIAL_TASK_MESSAGE_6415.md`.
4. Update `research/campaign_state.json`: current_session 6413->6414, next_session 6414->6415, last_verified_head reconciled, updated_at refreshed. Do NOT append to experiment ledger.
5. Commit and push.
