**Context.** This is the initial task message for Session 6487, written by Session 6486 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE**; gates are unchanged (cohort MET (12 >= 12); admitted treatment-firm count 12 < 200 (FAIL); free delisted/terminal-return price coverage not established (FAIL, D-042/E-047)), and `research/results.md` reports no results. No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD at the Session 6486 handoff-update commit. `research/campaign_state.json` should show `current_session`: 6486, `next_session`: 6487, `last_verified_head`: `15c671faf8b70458fc0fdb9b4f23f208153cc164` (the Session 6485 handoff-update commit; reconcile to actual verified HEAD at start of Session 6487, i.e. the Session 6486 handoff-update commit), `experiments_run`: 1325, `status`: `campaign_closed_parked_inconclusive`.

**Your task (Session 6487):**
1. Verify committed state and reconcile `last_verified_head`.
2. Report the park honestly.
3. Update the durable handoff: prepend your session note, rewrite §9 for Session 6488, write `research/INITIAL_TASK_MESSAGE_6488.md`.
4. Update `research/campaign_state.json`: current_session 6486->6487, next_session 6487->6488, last_verified_head reconciled, updated_at refreshed. Do NOT append to experiment ledger.
5. Commit and push.
