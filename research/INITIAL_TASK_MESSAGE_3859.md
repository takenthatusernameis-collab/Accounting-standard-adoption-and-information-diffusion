Read research/HANDOFF.md and research/campaign_state.json; confirm the campaign is closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). Verify origin/main == HEAD == local (D-037) and that the working tree is clean. No further verification passes are needed; no action is required beyond this verification pass. Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.

As session 3859, do the following and nothing more:
1. Prepend a "Session 3859 note" block to research/HANDOFF.md, keeping the last 10 session blocks total (i.e. retain the previous 9 and add yours; drop the oldest block).
2. Update research/campaign_state.json: current_session->3859, next_session->3860, last_verified_head->current HEAD (full 40-char sha), updated_at->now (UTC), experiments_run->1325 (re-derive from experiment_ledger.csv last run_id, do not copy), notes_count->10.
3. Do NOT append a row to research/experiment_ledger.csv (campaign closed; no new verification pass).
4. Write research/INITIAL_TASK_MESSAGE_3860.md with this same structure.

IMPORTANT conventions:
- Name the forward message INITIAL_TASK_MESSAGE_<next_session>.md (e.g. 3860), NOT the current session number. The authoritative current session is campaign_state.json `current_session`; the forward message is named for `current_session + 1`, and its body uses that same number (the body "As session <n>" equals the filename number, i.e. the session that will READ the message -- do not let the body number lag the filename by one).
- Re-derive every cited count/range/digest from the files rather than copying prior notes (D-037).
- experiments_run is a monotonic counter equal to the last ledger run_id (E-1325); re-derive it from experiment_ledger.csv rather than copying the prior value.
- Re-verify artifact sha256 digests directly (panel_v1.2.csv, panel_v1.1.csv, source_ledger.csv) and report them in the session note.
- HANDOFF.md session notes are single physical lines beginning with `**Session <n> note.**`; when trimming to 10 blocks, drop the OLDEST (last) block and keep the newest (first) -- do not drop the newly prepended note.
- Do not compute outcome-period returns, do not open PH-1, do not use paid sources.
