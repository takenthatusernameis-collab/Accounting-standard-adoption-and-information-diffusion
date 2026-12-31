## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 6563)

**Context.** This is the initial task message for Session 6563, written by Session 6562 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close). No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the Session 6561 handoff-update commit (**a3f5376c**). At the start of Session 6562, HEAD should be the Session 6561 handoff-update commit. Reconcile `last_verified_head` to the actual verified HEAD at the start of Session 6562. `git status` clean. `research/campaign_state.json`:
- `current_session`: 6562
- `next_session`: 6563
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: actual verified HEAD at start of Session 6562
- `status`: `campaign_closed_parked_inconclusive`

**Your task (Session 6563):**
1. Verify committed state as described above.
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session 6564 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_6564.md` for the agent after you. Do NOT overwrite `research/INITIAL_TASK_MESSAGE_6563.md`.
4. Update `research/campaign_state.json`: `current_session` 6562->6563, `next_session` 6563->6564, `last_verified_head` to actual verified HEAD, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv`.
5. Commit and push.

**Binding constraint for any future resume (unchanged):** obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.
