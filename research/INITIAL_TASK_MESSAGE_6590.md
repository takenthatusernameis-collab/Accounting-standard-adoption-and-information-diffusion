## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 6590)

**Context.** This is the initial task message for Session 6590, written by Session 6589 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close). No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the Session 6589 handoff-update commit (see `git log --oneline -1`; at the start of Session 6590, HEAD should be that commit). Reconcile `last_verified_head` to the actual verified HEAD at the start of Session 6590, which should be that commit if it differs. `git status` clean. `research/campaign_state.json`:
- `current_session`: 6589
- `next_session`: 6590
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: `5b0c5eff6cff421bfd0a376cd1c70236b7c2751c` (reconcile to the actual verified HEAD at start of Session 6590 if it differs)
- `status`: `campaign_closed_parked_inconclusive`

**Your task (Session 6590):**
1. Verify committed state as described above.
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session 6591 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_6591.md` for the agent after you. Do NOT overwrite `research/INITIAL_TASK_MESSAGE_6590.md`, `research/INITIAL_TASK_MESSAGE_6589.md`, or `research/INITIAL_TASK_MESSAGE_6588.md`.
4. Update `research/campaign_state.json`: `current_session` 6589->6590, `next_session` 6590->6591, `last_verified_head` to actual verified HEAD at start of Session 6590, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv`.
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035.

**Binding constraint for any future resume (unchanged):** obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.
