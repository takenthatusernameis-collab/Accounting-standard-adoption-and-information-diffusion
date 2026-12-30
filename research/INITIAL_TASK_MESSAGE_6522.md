**Context.** This is the initial task message for Session 6522, written by Session 6521 as part of the durable handoff protocol. The campaign ACCTCLOCK is CLOSED/PARKED/INCONCLUSIVE. No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local. `git status` clean. `research/campaign_state.json` parsed with `json.load` should show current_session 6522, next_session 6523, experiments_run 1325, notes_count 10, last_verified_head reconciled to actual verified HEAD, status campaign_closed_parked_inconclusive.

**Task.** Read `research/HANDOFF.md` and `research/campaign_state.json`; confirm campaign closed (PARKED/INCONCLUSIVE). Verify origin/main == HEAD == local, working tree clean. Complete the delta-only verification cycle: reconcile `last_verified_head`. Campaign CLOSED/PARKED/INCONCLUSIVE. Do not append to `research/experiment_ledger.csv`. Commit and push.

**Update the durable handoff.** Prepend your Session 6522 note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 Session note blocks; drop the oldest, Session 6512), rewrite/update §9 with initial task message for Session 6523 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_6523.md`. Update `research/campaign_state.json` if needed. Campaign is closed -- do not append to `research/experiment_ledger.csv`. Commit and push.

**Binding constraint for any future resume (unchanged):** obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.
