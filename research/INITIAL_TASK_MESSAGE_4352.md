Read the prior agent task from the durable handoff (§9, Session 4351 -> written for Session 4352) and complete it. Then update the handoff and write a clear initial task message for the next agent.

1. Verify committed state first: `git fetch origin main`; confirm origin/main == HEAD == local. `git status` clean. Parse `research/campaign_state.json` with `json.load`. Confirm last_verified_head matches verified HEAD (05b07459b6dab9d27719514e44c53ab6ca57f5e9). Campaign CLOSED/PARKED/INCONCLUSIVE; no E-row.

2. Update handoff: prepend Session 4352 note (rolling-10, drop oldest so 4352..4343 remain). Rewrite §9 for Session 4353. Write research/INITIAL_TASK_MESSAGE_4353.md. Update campaign_state.json (current 4351->4352, next 4352->4353, last_verified_head 05b07459b6dab9d27719514e44c53ab6ca57f5e9, updated_at now). Commit & push. Do not append E-row.
