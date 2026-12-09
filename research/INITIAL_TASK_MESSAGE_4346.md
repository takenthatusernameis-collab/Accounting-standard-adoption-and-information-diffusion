Read the prior agent task from the durable handoff (§9, Session 4345 -> written for Session 4346) and complete it. Then update the handoff and write a clear initial task message for the next agent.

1. Verify committed state first. `git fetch origin main` and confirm state vs origin. Check `git status`. Parse `research/campaign_state.json` with `json.load`. Confirm `last_verified_head` matches verified HEAD (e9d8617befb63c4ab0c8d4f32576d2baca7287cd); correct if stale. Campaign is CLOSED/PARKED/INCONCLUSIVE; no E-row.

2. Update durable handoff. Prepend `**Session 4346 note.**` to top of `research/HANDOFF.md`, keep rolling-10 (drop oldest). Update `research/campaign_state.json`: current_session 4345->4346, next_session 4346->4347, last_verified_head e9d8617befb63c4ab0c8d4f32576d2baca7287cd, updated_at now, notes_count 10. Write `research/INITIAL_TASK_MESSAGE_4347.md` for Session 4347. Rewrite §9 for Session 4347.

3. Commit and push. Commit message `Session 4346: verification pass; park unchanged; HEAD reconciled to e9d8617befb63c4ab0c8d4f32576d2baca7287cd`. Do not append to experiment_ledger.csv.
