# Initial Task Message — Session 6388

Context: Session 6387 completed the delta-only verification cycle; campaign ACCTCLOCK is CLOSED/PARKED/INCONCLUSIVE. No further verification passes are required.

Your task (Session 6388):
1. Verify committed state and reconcile `last_verified_head`.
2. Report the park honestly.
3. Update the durable handoff: prepend your session note, rewrite §9 for Session 6389, write `research/INITIAL_TASK_MESSAGE_6389.md`.
4. Update `research/campaign_state.json`: current_session 6387->6388, next_session 6388->6389, last_verified_head reconciled, updated_at refreshed. Do NOT append to experiment ledger.
5. Commit and push.
