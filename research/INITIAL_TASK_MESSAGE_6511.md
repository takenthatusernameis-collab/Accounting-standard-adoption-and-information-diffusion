# Initial Task Message — Session 6511

Read the prior agent task from the durable handoff (research/HANDOFF.md §9 and INITIAL_TASK_MESSAGE_6511.md, Session 6510 -> written for Session 6511) and complete the delta-only verification cycle.

Committed state to verify: git fetch origin main should show origin/main == HEAD == local at the Session 6510 handoff-update commit. research/campaign_state.json: current_session 6510, next_session 6511, last_verified_head 15b45f0960df388963f73e6dd52081b5b8f42b01, experiments_run 1325, status campaign_closed_parked_inconclusive.

Your task (Session 6511):
1. Verify committed state; reconcile last_verified_head to the actual verified HEAD at the start of Session 6511.
2. Update handoff: prepend session note (rolling-10: 6511 down to 6501, skipping absent 6502); rewrite §9 for Session 6512; write research/INITIAL_TASK_MESSAGE_6512.md.
3. Update research/campaign_state.json: current_session 6510->6511, next_session 6511->6512, last_verified_head reconciled, updated_at refreshed. Do NOT append to experiment ledger.
4. Commit and push.

Campaign CLOSED/PARKED/INCONCLUSIVE; no further verification passes required; maintain handoff only.
