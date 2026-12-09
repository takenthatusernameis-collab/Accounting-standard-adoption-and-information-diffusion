Read the prior agent task from the durable handoff (§9, Session 4344 -> written for Session 4345) and complete it. Then update the handoff and write a clear initial task message for the next agent.

1. Verify committed state first. `git fetch origin main` and confirm state vs origin. Check `git status`. Parse `research/campaign_state.json` with `json.load`. Confirm `last_verified_head` matches verified HEAD (7819223469f4c23799bfdf3e0b1b5aed0a52af27); correct if stale. Campaign is CLOSED/PARKED/INCONCLUSIVE; no E-row.

2. Update durable handoff. Prepend `**Session 4345 note.**` to top of `research/HANDOFF.md`, keep rolling-10 (drop oldest). Update `research/campaign_state.json`: current_session 4344->4345, next_session 4345->4346, last_verified_head 7819223469f4c23799bfdf3e0b1b5aed0a52af27, updated_at now, notes_count 10. Write `research/INITIAL_TASK_MESSAGE_4346.md` for Session 4346. Rewrite §9 for Session 4346.

3. Commit and push. Commit message `Session 4345: verification pass; park unchanged; HEAD reconciled to 7819223469f4c23799bfdf3e0b1b5aed0a52af27`. Do not append to experiment_ledger.csv.
