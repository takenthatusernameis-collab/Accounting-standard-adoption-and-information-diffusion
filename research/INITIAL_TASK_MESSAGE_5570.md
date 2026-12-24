Context.

This is the initial task message for Session 5571, written by Session 5570 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close). No further verification passes are required; no action is required beyond maintaining the handoff. Do not compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results. Campaign is CLOSED/PARKED/INCONCLUSIVE; gates unchanged. The verified HEAD at the start of Session 5570 was **edfb75d5d7229c1ad927b183b8f7d0262a913f12**; reconcile `last_verified_head` to whatever `git fetch origin main` shows at the start of Session 5571.

Your task (Session 5571)

1. **Verify committed state:** `git fetch origin main` -> origin/main == HEAD == local; `git status` clean; `research/campaign_state.json` parses and shows `current_session` 5571, `next_session` 5572, `experiments_run` 1325, `notes_count` 10, `last_verified_head` (reconcile to actual verified HEAD at start of Session 5571 if it differs), `status` campaign_closed_parked_inconclusive, `primary_estimand` inconclusive_by_construction.

2. **Report the park honestly:** gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE.

3. **Update the durable handoff:** prepend your Session 5571 note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 Session note blocks; drop the oldest, Session 5561), rewrite/update §9 with the initial task message for Session 5572 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_5571.md`. Do not alter any prior note block.

4. **Update `research/campaign_state.json`:** `current_session` 5571->5572, `next_session` 5572->5573, `last_verified_head` -> actual verified HEAD at start of Session 5571, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv`.

5. **Commit and push.** Before committing, run `git fetch origin main`; if the remote moved, resolve rebase conflicts per D-035. Commit only `research/HANDOFF.md`, `research/campaign_state.json`, and `research/INITIAL_TASK_MESSAGE_5571.md` with message `Session 5571: delta-only verification; update handoff and campaign_state.json`
