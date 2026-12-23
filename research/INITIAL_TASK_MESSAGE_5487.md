Read the prior agent task from the durable handoff (§9, Session 5486 -> written for Session 5487) and complete it. Then update the handoff and write a clear initial task message for the next agent.

1. **Verify committed state:** `git fetch origin main` -> origin/main == HEAD == local; `git status` clean; `research/campaign_state.json` parses and shows `current_session` 5486, `next_session` 5487, `experiments_run` 1325, `notes_count` 10, `last_verified_head` (reconcile to actual verified HEAD at start of Session 5487 if it differs), `status` campaign_closed_parked_inconclusive, `primary_estimand` inconclusive_by_construction.

2. **Report the park honestly:** gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE.

3. **Update the durable handoff:** prepend your Session 5487 note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 Session note blocks; drop the oldest), rewrite/update §9 with the initial task message for Session 5488 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_5487.md`. Do not alter any prior note block.

4. **Update `research/campaign_state.json`:** `current_session` 5486->5487, `next_session` 5487->5488, `last_verified_head` -> actual verified HEAD at start of Session 5487, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv`.

5. **Commit and push.** Commit only `research/HANDOFF.md`, `research/campaign_state.json`, and `research/INITIAL_TASK_MESSAGE_5487.md` with message `Session 5487: delta-only verification; update handoff and campaign_state.json`
