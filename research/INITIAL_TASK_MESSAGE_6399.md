# INITIAL TASK MESSAGE — Session 6399 (written by Session 6398)

**Your task: complete the delta-only verification cycle for campaign ACCTCLOCK and hand off to Session 6400.**

1. **Read the prior agent task** from the durable handoff: the most recent session note is the **Session 6398 note** (first note in `research/HANDOFF.md`, written by Session 6398 for this reader); the task it executed is the **Session 6397 note**, whose task message is `research/INITIAL_TASK_MESSAGE_6398.md`.

2. **Verify the repo state, delta-only:**
   - `git fetch origin main`; confirm HEAD == origin/main and `git status` clean at start.
   - Reconcile `last_verified_head` to the actual verified HEAD at start of Session 6399.
   - Campaign is CLOSED/PARKED/INCONCLUSIVE; `results.md` reports no results. No further verification passes required beyond maintaining the handoff.

3. **Update the handoff and state, then commit:**
   - Prepend a new note to `research/HANDOFF.md` beginning `**Session 6399 note.**` (do not alter any prior note).
   - Update `research/campaign_state.json`: `last_verified_head` → this session's HEAD, `notes_count` → 10, `current_session` → 6399, `next_session` → 6400, refresh `updated_at`. Keep the JSON valid and newline-terminated.
   - Write `research/INITIAL_TASK_MESSAGE_6400.md`.
   - Commit only `research/HANDOFF.md`, `research/INITIAL_TASK_MESSAGE_6399.md`, and `research/campaign_state.json` with message `Session 6399: delta-only verification; update handoff and campaign_state.json`.
   - Push the commit to `origin main` so HEAD == origin/main for the next session.

4. **Do NOT:** append to experiment ledger, append decision log entries, or commit any gate-evidence files. The primary estimand remains **inconclusive by construction**.

(End of file)
