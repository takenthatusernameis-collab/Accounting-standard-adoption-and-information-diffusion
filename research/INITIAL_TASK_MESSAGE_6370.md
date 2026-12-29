# Initial Task Message — Session 6370

Context: Session 6369 completed the delta-only verification cycle; campaign ACCTCLOCK is CLOSED/PARKED/INCONCLUSIVE. No further verification passes are required.

Your task (Session 6370):
1. Verify committed state and reconcile `last_verified_head`.
2. Report the park honestly.
3. Update the durable handoff: prepend your session note, rewrite §9 for Session 6371, write `research/INITIAL_TASK_MESSAGE_6371.md`.
4. Update `research/campaign_state.json`: current_session 6369->6370, next_session 6370->6371, last_verified_head reconciled, updated_at refreshed. Do NOT append to experiment ledger.
5. Commit and push.
