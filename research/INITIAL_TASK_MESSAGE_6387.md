## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 6387)

**Context.** This is the initial task message for Session 6387, written by Session 6386. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE**. No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD at the Session 6386 handoff-update commit. `research/campaign_state.json` should show `current_session`: 6386, `next_session`: 6387, `last_verified_head`: `97379d8f4c48dfe9bbadb0321493a53a548ddfca` (reconcile to actual verified HEAD at start of Session 6387), `experiments_run`: 1325, `status`: `campaign_closed_parked_inconclusive`.

**Your task (Session 6387):**
1. Verify committed state and reconcile `last_verified_head`.
2. Report the park honestly.
3. Update the durable handoff: prepend your session note, rewrite §9 for Session 6388, write `research/INITIAL_TASK_MESSAGE_6388.md`.
4. Update `research/campaign_state.json`: current_session 6386->6387, next_session 6387->6388, last_verified_head reconciled, updated_at refreshed. Do NOT append to experiment ledger.
5. Commit and push.
