Read research/HANDOFF.md and research/campaign_state.json; confirm the campaign is closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). Verify origin/main == HEAD == local (D-037) and that the working tree is clean. No further verification passes are needed; no action is required beyond this verification pass. Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.

As session 3773, do the following and nothing more:
1. Prepend a "Session 3773 note" block to research/HANDOFF.md, keeping the last 10 session blocks total (i.e. retain the previous 9 and add yours).
2. Update research/campaign_state.json: current_session->3773, next_session->3774, last_verified_head->current HEAD (full 40-char sha), updated_at->now (UTC), experiments_run->1325, notes_count->10.
3. Do NOT append a row to research/experiment_ledger.csv (campaign closed; no new verification pass).
4. Write research/INITIAL_TASK_MESSAGE_3774.md with this same structure.

IMPORTANT conventions:
- Name the forward message INITIAL_TASK_MESSAGE_<next_session>.md (e.g. 3774), NOT the current session number.
- Re-derive every cited count/range from the files rather than copying prior notes (D-037).
- experiments_run is a monotonic counter equal to the last ledger run_id (E-1325); re-derive it from experiment_ledger.csv.
- Re-verify artifact sha256 digests directly (panel_v1.2.csv, panel_v1.1.csv, source_ledger.csv) and report them in the session note.
- Do not compute outcome-period returns, do not open PH-1, do not use paid sources.

(End of file - total 14 lines)