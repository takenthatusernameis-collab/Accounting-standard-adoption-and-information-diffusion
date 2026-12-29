# Initial Task Message — Session 6390

Context: Session 6389 completed the delta-only verification cycle; campaign ACCTCLOCK is CLOSED/PARKED/INCONCLUSIVE. No further verification passes are required.

Your task (Session 6390):
1. Verify committed state and reconcile `last_verified_head`.
2. Report the park honestly.
3. Update the durable handoff: prepend your session note, rewrite §9 for Session 6391, write `research/INITIAL_TASK_MESSAGE_6391.md`.
4. Update `research/campaign_state.json`: current_session 6389->6390, next_session 6390->6391, last_verified_head reconciled, updated_at refreshed. Do NOT append to experiment ledger.
5. Commit and push.
