## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 6584)

**Context.** This is the initial task message for Session 6584, written by Session 6583 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close). No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the Session 6583 handoff-update commit (see `git log --oneline -1`; at the start of Session 6584, HEAD should be that commit). Reconcile `last_verified_head` to the actual verified HEAD at the start of Session 6584, which should be that commit if it differs. `git status` clean. `research/campaign_state.json`:
- `current_session`: 6583
- `next_session`: 6584
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: `02b6f7feb955417cb2ed957ef46667130b4104dac` (reconcile to the actual verified HEAD at start of Session 6584 if it differs)
- `status`: `campaign_closed_parked_inconclusive`

**Your task (Session 6584):**
1. Verify committed state as described above.
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session 6585 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_6585.md` for the agent after you. Do NOT overwrite `research/INITIAL_TASK_MESSAGE_6584.md`, `research/INITIAL_TASK_MESSAGE_6583.md`, or `research/INITIAL_TASK_MESSAGE_6582.md`.
4. Update `research/campaign_state.json`: `current_session` 6583->6584, `next_session` 6584->6585, `last_verified_head` to actual verified HEAD at start of Session 6584, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv`.
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035.

**Binding constraint for any future resume (unchanged):** obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.

(End of file)
