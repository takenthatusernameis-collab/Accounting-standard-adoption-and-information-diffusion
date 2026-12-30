**Context.** This is the initial task message for Session 6509, written by Session 6508. Campaign ACCTCLOCK is CLOSED/PARKED/INCONCLUSIVE; no further verification passes required; maintain handoff only. Rolling-10 note set before your update: Sessions 6508 down to 6498 (Session 6502's note is permanently absent, so the set spans 6508..6498 with a gap at 6502); prepend your note and drop the oldest block (6498) to restore a 10-note rolling set (6509 down to 6499, again with 6502 absent).

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the Session 6508 handoff-update commit (the commit created by this session; it should be the next commit after b6b907e300565b85427a02c686efbd65bd32cfc5). `research/campaign_state.json`: current_session 6508, next_session 6509, last_verified_head b6b907e300565b85427a02c686efbd65bd32cfc5, experiments_run 1325, status campaign_closed_parked_inconclusive.

**Your task (Session 6509):**

1. Verify committed state; reconcile last_verified_head to the actual verified HEAD at the start of Session 6509 (the Session 6508 handoff-update commit).
2. Update handoff: prepend session note (rolling-10: 6509 down to 6499, skipping the absent 6502); rewrite §9 for Session 6510; write research/INITIAL_TASK_MESSAGE_6510.md.
3. Update research/campaign_state.json: current_session 6508->6509, next_session 6509->6510, last_verified_head reconciled to the Session 6508 handoff-update commit, updated_at refreshed. Do NOT append to experiment ledger.
4. Commit and push (`git fetch origin main` first; resolve rebase conflicts per D-035 if the remote moved).
