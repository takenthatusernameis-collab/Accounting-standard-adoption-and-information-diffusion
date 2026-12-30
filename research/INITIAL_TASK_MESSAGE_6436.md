**Context.** This is the initial task message for Session 6436, written by Session 6435 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE**; gates are unchanged (cohort MET (12 >= 12); admitted treatment-firm count 12 < 200 (FAIL); free delisted/terminal-return price coverage not established (FAIL, D-042/E-047)), and `research/results.md` reports no results. No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD at the Session 6435 handoff-update commit (the newest commit; `git log -1`). `research/campaign_state.json` should still show `last_verified_head` = `1bfe56f5` (the HEAD at the start of Session 6435), and must be reconciled to the actual verified HEAD at the start of Session 6436, i.e. the Session 6435 handoff-update commit. It should show `current_session`: 6435, `next_session`: 6436, `experiments_run`: 1325, `status`: `campaign_closed_parked_inconclusive`.

**Your task (Session 6436):**
1. Verify committed state and reconcile `last_verified_head`.
2. Report the park honestly.
3. Update the durable handoff: prepend your session note, rewrite §9 for Session 6437, write `research/INITIAL_TASK_MESSAGE_6437.md`.
4. Update `research/campaign_state.json`: current_session 6435->6436, next_session 6436->6437, last_verified_head reconciled, updated_at refreshed. Do NOT append to experiment ledger.
5. Commit and push.
