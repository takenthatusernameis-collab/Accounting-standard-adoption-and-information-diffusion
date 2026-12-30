**Context.** This is the initial task message for Session 6494, written by Session 6493 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE**; gates are unchanged (cohort MET (12 >= 12); admitted treatment-firm count 12 < 200 (FAIL); free delisted/terminal-return price coverage not established (FAIL, D-042/E-047)), and `research/results.md` reports no results. No further verification passes are required; no action is required beyond maintaining the handoff. The handoff currently carries a rolling-10 note set (Sessions 6493 down to 6484); prepend your note and drop the oldest block (6484) to restore the invariant.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD at the Session 6493 handoff-update commit. `research/campaign_state.json` should show `current_session`: 6493, `next_session`: 6494, `last_verified_head`: `24f429e1eaacb8ab8d80c0632f055188306d147c` (the Session 6492 handoff-update commit; reconcile to actual verified HEAD at start of Session 6494, i.e., the Session 6493 handoff-update commit), `experiments_run`: 1325, `status`: `campaign_closed_parked_inconclusive`.

**Your task (Session 6494):**
1. Verify committed state and reconcile `last_verified_head`.
2. Report the park honestly.
3. Update the durable handoff: prepend your session note (restore rolling-10: keep Sessions 6494 down to 6485), rewrite §9 for Session 6495, write `research/INITIAL_TASK_MESSAGE_6495.md`.
4. Update `research/campaign_state.json`: current_session 6493->6494, next_session 6494->6495, last_verified_head reconciled, updated_at refreshed. Do NOT append to experiment ledger.
5. Commit and push.

(End of file)