**Context.** This is the initial task message for Session 6493, written by Session 6492 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE**; gates are unchanged (cohort MET (12 >= 12); admitted treatment-firm count 12 < 200 (FAIL); free delisted/terminal-return price coverage not established (FAIL, D-042/E-047)), and `research/results.md` reports no results. No further verification passes are required; no action is required beyond maintaining the handoff. The handoff currently carries a rolling-10 note set (Sessions 6492 down to 6483); prepend your note and drop the oldest block (6483) to restore the invariant.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD at the Session 6492 handoff-update commit. `research/campaign_state.json` should show `current_session`: 6492, `next_session`: 6493, `last_verified_head`: `b32e928fadea230310b445cf29f12e0855e85270` (the Session 6491 handoff-update commit; reconcile to actual verified HEAD at start of Session 6493, i.e., the Session 6492 handoff-update commit), `experiments_run`: 1325, `status`: `campaign_closed_parked_inconclusive`.

**Your task (Session 6493):**
1. Verify committed state and reconcile `last_verified_head`.
2. Report the park honestly.
3. Update the durable handoff: prepend your session note (restore rolling-10: keep Sessions 6493 down to 6484), rewrite §9 for Session 6494, write `research/INITIAL_TASK_MESSAGE_6494.md`.
4. Update `research/campaign_state.json`: current_session 6492->6493, next_session 6493->6494, last_verified_head reconciled, updated_at refreshed. Do NOT append to experiment ledger.
5. Commit and push.
