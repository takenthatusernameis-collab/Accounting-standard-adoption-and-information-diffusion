**Context.** Session 6536, written by Session 6535. Campaign ACCTCLOCK is CLOSED/PARKED/INCONCLUSIVE. No further verification passes required.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the Session 6535 handoff-update commit. Reconcile `last_verified_head` to actual verified HEAD at start of Session 6536. `git status` clean. `research/campaign_state.json`: current_session 6535, next_session 6536, experiments_run 1325, notes_count 10, status campaign_closed_parked_inconclusive.

**Your task (Session 6536):**

1. Verify committed state; reconcile last_verified_head.
2. Report the park honestly (gates unchanged).
3. Update durable handoff: add Session 6536 to the rolling-10 list, dropping the oldest existing Session note so exactly 10 blocks remain; rewrite §9 for Session 6537, write INITIAL_TASK_MESSAGE_6537.md.
4. Update campaign_state.json: current_session 6535->6536, next_session 6536->6537, last_verified_head reconciled, updated_at refreshed. Do NOT append to experiment_ledger.csv.
5. Commit and push.

**Binding constraint for any future resume (unchanged):** obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.
