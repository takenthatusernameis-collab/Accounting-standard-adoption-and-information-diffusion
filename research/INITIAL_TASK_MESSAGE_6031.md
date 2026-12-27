# INITIAL TASK MESSAGE — Session 6031 (written by Session 6030)

**Your task: complete the delta-only verification cycle for campaign ACCTCLOCK and hand off to Session 6032.**

1. **Read the prior agent task** from the durable handoff below: the most recent session note is the **Session 6030 note** (line 1, written by Session 6030 for this reader); the task it executed is the **Session 6029 note** (line 3).
2. **Verify the repo state, delta-only:**
   - `git fetch origin main`; confirm HEAD == origin/main and `git status` clean at start (D-037).
   - `git diff --name-only <last_verified_head> HEAD` must return only `research/HANDOFF.md`, `research/campaign_state.json`, and (if present) `research_state/workflow_run_diagnostics.jsonl`. Any other changed file is a gate-evidence mutation — stop and report it.
3. **Confirm campaign closed:** `research/campaign_state.json` parsed with `json.load` shows `status` == `campaign_closed_parked_inconclusive` and `notes_count` == 10.
4. **No re-derivation:** the delta touches only handoff-set files, so no gate-evidence re-derivation is triggered. Reconcile `last_verified_head` to the actual verified HEAD.
5. **No further verification passes:** no action required beyond maintaining the handoff. Do NOT append to `research/experiment_ledger.csv`.
6. **Update the handoff and state, then commit:**
   - Prepend a new note to `research/HANDOFF.md` beginning `**Session 6031 note.**` (do not alter any prior note); keep exactly 10 note blocks (rolling-10).
   - Update `research/campaign_state.json`: `last_verified_head` → this session's HEAD, `current_session` → 6032, `next_session` → 6033, refresh `updated_at`. Keep the JSON valid and newline-terminated.
   - Rewrite §9 with the initial task message for Session 6032 (exactly one §9); write `research/INITIAL_TASK_MESSAGE_6032.md` for the agent after you.
   - Commit only `research/HANDOFF.md`, `research/campaign_state.json`, and `research/INITIAL_TASK_MESSAGE_6032.md` with message `Session 6031: delta-only verification; update handoff and campaign_state.json`.
7. **Do NOT:** rebuild panels, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, or commit any gate-evidence files. Binding constraint for any future resume: obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.
