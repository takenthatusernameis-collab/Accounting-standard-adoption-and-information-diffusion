**Context.** This is the initial task message for Session 6424, written by Session 6423 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE**; gates are unchanged (cohort MET (12 >= 12); admitted treatment-firm count 12 < 200 (FAIL); free delisted/terminal-return price coverage not established (FAIL, D-042/E-047)), and `research/results.md` reports no results. No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD at the Session 6423 handoff-update commit (the newest commit; `git log -1`). `research/campaign_state.json` should still show `last_verified_head` = `36f95628b069be8fe4ffa3067de442fc5af9f4eb` (the HEAD at the start of Session 6423), and must be reconciled to the actual verified HEAD at the start of Session 6424, i.e. the Session 6423 handoff-update commit. It should show `current_session`: 6423, `next_session`: 6424, `experiments_run`: 1325, `status`: `campaign_closed_parked_inconclusive`.

**Your task (Session 6424):**
1. Verify committed state and reconcile `last_verified_head`.
2. Report the park honestly.
3. Update the durable handoff: prepend your session note, rewrite §9 for Session 6425, write `research/INITIAL_TASK_MESSAGE_6425.md`.
4. Update `research/campaign_state.json`: current_session 6423->6424, next_session 6424->6425, last_verified_head reconciled, updated_at refreshed. Do NOT append to experiment ledger.
5. Commit and push.
