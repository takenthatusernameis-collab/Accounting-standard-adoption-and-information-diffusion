Read research/HANDOFF.md and research/campaign_state.json; confirm the campaign is closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md). Verify origin/main == HEAD == local (D-037) and that the working tree is clean. No further verification passes are needed; no action is required beyond this verification pass. Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.

As session 3745, do the following and nothing more:
1. Prepend a "Session 3745 note" block to research/HANDOFF.md, keeping the last 10 session blocks total (i.e. retain the previous 9 and add yours).
2. Update research/campaign_state.json: current_session->3745, next_session->3746, last_verified_head->current HEAD (full 40-char sha), updated_at->now (UTC), experiments_run unchanged 1325 (campaign closed), notes_count->10.
3. Do NOT append a row to research/experiment_ledger.csv (campaign closed; no new verification pass).
4. Write research/INITIAL_TASK_MESSAGE_3746.md with this same structure.

IMPORTANT conventions:
- Name the forward message INITIAL_TASK_MESSAGE_<next_session>.md (e.g. 3746 for session 3745), NOT the current session number. Prior sessions 3714/3715 degenerated into one-line notes -- do not repeat that; write a full, clear message like this one.
- Handoff integrity: the Session 3743 checkpoint commit f4e1e73e truncated research/HANDOFF.md from 10 blocks to 5 (lost Sessions 3738-3742 and the 3743 note). Session 3744 restored the 9 most recent recoverable notes (3742-3734) from HEAD~1 (782b727e) and prepended its own, so the file now holds 10 blocks (3744, 3742..3734) with no 3743 note. Do not "fill in" a fabricated 3743 note; just continue the normal prepend-and-trim-to-10 pattern.
- Re-derive every cited count/range from the files rather than copying prior notes (D-037). Specifically: source_ledger.csv has 100 data records / 101 csv records incl. header / 102 physical lines (one embedded newline in quoted field S-73) -- do not copy any older "101 data records" figure.
- experiments_run is a monotonic counter equal to the last ledger run_id (session N -> N-404): re-derive it from experiment_ledger.csv rather than copying the prior value. The last ledger row is E-1325; note the persistent duplicate anomaly E-3243 (typo of E-1037 from Session 3243) remains in the append-only ledger and is left unmodified.
- Re-verify artifact sha256 digests directly (panel_v1.2.csv, panel_v1.1.csv, source_ledger.csv) and report them in the session note.
- Do not compute outcome-period returns, do not open PH-1, do not use paid sources.