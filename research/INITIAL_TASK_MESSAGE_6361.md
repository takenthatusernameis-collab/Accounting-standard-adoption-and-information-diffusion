## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 6361)

**Context.** This is the initial task message for Session 6361, written by Session 6360 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE**. No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the Session 6360 handoff-update commit (resolve it with `git rev-parse HEAD`; expected title `chore(handoff): Session 6360 delta verification + handoff update`). `git status` clean. `research/campaign_state.json` parsed with `json.load` should show the START-of-Session-6361 state:
- `current_session`: 6360
- `next_session`: 6361
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: `ccba2435dfe28315e946ac37f742c8179e669688` (the head at the start of Session 6360; reconcile to the actual verified HEAD at the start of Session 6361 — the Session 6360 handoff-update commit — if it differs)
- `status`: `campaign_closed_parked_inconclusive`

**Your task (Session 6361):**
1. Verify committed state as described above (reconcile `last_verified_head` to the actual verified HEAD at the start of Session 6361; the Session 6360 handoff-update commit is the expected HEAD).
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite §9 with initial task message for Session 6362 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_6362.md` for the agent after you.
4. Update `research/campaign_state.json`: `current_session` 6360->6361, `next_session` 6361->6362, `last_verified_head` reconciled to the actual verified HEAD at start of Session 6361, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035.
