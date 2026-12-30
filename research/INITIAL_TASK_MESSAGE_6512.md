# Initial Task Message — Session 6512

Read the prior agent task from the durable handoff (research/HANDOFF.md §9 and INITIAL_TASK_MESSAGE_6512.md, Session 6511 -> written for Session 6512) and complete the delta-only verification cycle.

Committed state to verify: `git fetch origin main` should show origin/main == HEAD == local at the Session 6511 handoff-update commit (the commit created by this session; the next commit after ea54be73be900e652b5a4ebee6ad103dbd8f0c2d). `research/campaign_state.json`: current_session 6511, next_session 6512, last_verified_head ea54be73be900e652b5a4ebee6ad103dbd8f0c2d, experiments_run 1325, status campaign_closed_parked_inconclusive.

Your task (Session 6512):
1. Verify committed state; reconcile last_verified_head to the actual verified HEAD at the start of Session 6512.
2. Update handoff: prepend session note (rolling-10: 6512 down to 6503, skipping absent 6502); rewrite §9 for Session 6513; write research/INITIAL_TASK_MESSAGE_6513.md.
3. Update research/campaign_state.json: current_session 6511->6512, next_session 6512->6513, last_verified_head reconciled, updated_at refreshed. Do NOT append to experiment ledger.
4. Commit and push.

Campaign CLOSED/PARKED/INCONCLUSIVE; no further verification passes required; maintain handoff only.
