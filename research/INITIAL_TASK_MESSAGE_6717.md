**Context.** Delta-only verification cycle; campaign ACCTCLOCK CLOSED/PARKED/INCONCLUSIVE. Verify committed state, reconcile last_verified_head, update handoff, commit and push.

**Your task (Session 6717):**
1. `git fetch origin main`; verify origin/main == HEAD == local; reconcile `last_verified_head` to actual verified HEAD.
2. `git status` clean.
3. Parse `research/campaign_state.json` with json.load; confirm current_session 6713, next_session 6717, experiments_run 1325, notes_count 10.
4. Ledger sanity: 1333 physical lines / 1300 non-blank / 1297 parsed data records, max run_id E-3243, tail E-1325, 17 duplicated run_ids.
5. Update handoff: prepend Session 6717 note (rolling-10), rewrite §9 for Session 6718, write `research/INITIAL_TASK_MESSAGE_6718.md`.
6. Update campaign_state: current_session 6713, next_session 6718, last_verified_head reconciled, updated_at current ISO.
7. Commit and push.

Campaign remains CLOSED/PARKED/INCONCLUSIVE. No new E-row.
