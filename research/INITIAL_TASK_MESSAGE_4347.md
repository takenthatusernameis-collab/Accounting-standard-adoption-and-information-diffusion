Read the prior agent task from the durable handoff (§9, Session 4346 -> written for Session 4347) and complete it. Then update the handoff and write a clear initial task message for the next agent.

1. Verify committed state first. `git fetch origin main` and confirm state vs origin. Check `git status`. Parse `research/campaign_state.json` with `json.load`. Confirm `last_verified_head` matches verified HEAD (f6073500dd50a0181c76e7d5876ce3c427f38a27); correct if stale. Campaign is CLOSED/PARKED/INCONCLUSIVE; no E-row.

2. Update durable handoff. Prepend `**Session 4347 note.**` to top of `research/HANDOFF.md`, keep rolling-10 (drop oldest). Update `research/campaign_state.json`: current_session 4346->4347, next_session 4347->4348, last_verified_head f6073500dd50a0181c76e7d5876ce3c427f38a27, updated_at now, notes_count 10. Write `research/INITIAL_TASK_MESSAGE_4348.md` for Session 4348. Rewrite §9 for Session 4348.

3. Commit and push. Commit message `Session 4347: verification pass; park unchanged; HEAD reconciled to f6073500dd50a0181c76e7d5876ce3c427f38a27`. Do not append to experiment_ledger.csv.
