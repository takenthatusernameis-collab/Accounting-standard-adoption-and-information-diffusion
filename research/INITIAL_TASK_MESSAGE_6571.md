# Initial Task Message — Session 6571

**Context.** This is the initial task message for Session 6571, written by Session 6570 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close). No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the Session 6570 handoff-update commit (see `git log --oneline -1`; at the start of Session 6571, HEAD should be that commit). Reconcile `last_verified_head` to the actual verified HEAD at the start of Session 6571, which should be that commit if it differs. `git status` clean. `research/campaign_state.json`:
- `current_session`: 6570
- `next_session`: 6571
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: `9b19a3f894142d8eac7f5d7af836b939748523fa` (reconcile to the actual verified HEAD at start of Session 6571 if it differs)
- `status`: `campaign_closed_parked_inconclusive`

**Your task (Session 6571):**
1. Verify committed state as described above.
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session 6572 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_6572.md` for the agent after you. Do NOT overwrite `research/INITIAL_TASK_MESSAGE_6571.md` or `research/INITIAL_TASK_MESSAGE_6570.md`.
4. Update `research/campaign_state.json`: `current_session` 6570->6571, `next_session` 6571->6572, `last_verified_head` to actual verified HEAD at start of Session 6571, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv`.
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035.

**Binding constraint for any future resume (unchanged):** obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.
