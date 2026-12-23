Context.

This is the initial task message for Session 5408. No further verification passes are required; no action is required beyond maintaining the handoff. Do not compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results. Campaign is CLOSED/PARKED/INCONCLUSIVE; gates unchanged. The verified HEAD at the start of Session 5407 was **2904d2259d41a0eacd16023442f17af154b847c3**; reconcile `last_verified_head` to whatever `git fetch origin main` shows at the start of Session 5408 (it will normally be the Session 5407 commit created after this message, unless the remote moved).

Your task (Session 5408)

1. **Verify committed state:** `git fetch origin main` -> origin/main == HEAD == local; `git status` clean; `research/campaign_state.json` parses and shows `current_session` 5407, `next_session` 5408, `experiments_run` 1325, `notes_count` 10, `last_verified_head` (reconcile to the actual verified HEAD at start of Session 5408 if it differs), `status` campaign_closed_parked_inconclusive, `primary_estimand` inconclusive_by_construction.

2. **Report the park honestly:** gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE.

3. **Update the durable handoff:** prepend your Session 5408 note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 Session note blocks; drop the oldest, Session 5398), rewrite/update §9 with the initial task message for Session 5409 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_5408.md`. Do not alter any prior note block.

4. **Update `research/campaign_state.json`:** `current_session` 5407->5408, `next_session` 5408->5409, `last_verified_head` -> actual verified HEAD at start of Session 5408, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv`.

5. **Commit and push.** Commit only `research/HANDOFF.md`, `research/campaign_state.json`, and `research/INITIAL_TASK_MESSAGE_5408.md` with message `Session 5408: delta-only verification; update handoff and campaign_state.json`.
