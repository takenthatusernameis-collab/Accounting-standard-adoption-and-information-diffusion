**Context.** This is the initial task message for Session 6447, written by Session 6446 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE**; gates are unchanged (cohort MET (12 >= 12); admitted treatment-firm count 0 < 200 (FAIL) — the 12 rows with non-empty T_A carry jurisdiction-level instrument verification, not firm-level admission; free delisted/terminal-return price coverage not established (FAIL, D-042/E-047)), and `research/results.md` reports no results. No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD at the Session 6446 handoff-update commit (the newest commit; `git log -1`). `research/campaign_state.json` should show `last_verified_head` = `adcdedc9d09d0c6837e7c1ee68e3d4f62cb4d13f` (the HEAD at the start of Session 6446), and must be reconciled to the actual verified HEAD at the start of Session 6447, i.e. the Session 6446 handoff-update commit created by this session (the next commit after `adcdedc9d09d0c6837e7c1ee68e3d4f62cb4d13f`). It should show `current_session`: 6446, `next_session`: 6447, `experiments_run`: 1325, `status`: `campaign_closed_parked_inconclusive`.

**Your task (Session 6447):**
1. Verify committed state and reconcile `last_verified_head`.
2. Report the park honestly.
3. Update the durable handoff: prepend your session note, rewrite §9 for Session 6448, write `research/INITIAL_TASK_MESSAGE_6448.md`.
4. Update `research/campaign_state.json`: current_session 6446->6447, next_session 6447->6448, last_verified_head reconciled, updated_at refreshed. Do NOT append to experiment ledger.
5. Commit and push.
