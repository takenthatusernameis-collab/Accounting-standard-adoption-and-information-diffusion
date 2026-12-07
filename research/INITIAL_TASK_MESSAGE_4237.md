## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 4237)

1. **Verify committed state first.** `git fetch origin main` and confirm state vs origin. Check `git status`. Parse `research/campaign_state.json` with `json.load`. Re-derive panel counts. Confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`. Parse source/decision/experiment ledgers. Confirm `campaign_state.json` `last_verified_head` matches commit (1cffc15d206cf0d11be8e823e210843dfa7ceee2 at writing; actual HEAD when run will be this session's commit); correct if stale.

2. **Experiment-ledger anomaly (do not mis-fix).** Pre-existing out-of-sequence row `E-3243`; last sequential row `E-1325`; `experiments_run` 1325 holds. Do NOT change. Append-only.

3. **Report the park honestly.** Campaign CLOSED/PARKED/INCONCLUSIVE. Gates frozen. No outcome-period returns. results.md reports no results.

4. **Only advance gates via free, lawful sources.** No purchase/credentials/GHA/workflow changes.

5. **FCA root navigation (D-098) -- closed.** Do not re-probe unless environment changes.

6. **Update the durable handoff.** Prepend session note (rolling-10). Rewrite §9 + write `research/INITIAL_TASK_MESSAGE_4237.md`. Update campaign_state. No E-row. Commit and push.

7. **Two-runner caution.** `git fetch origin main` before commit; rebase conflicts resolve as D-035.

8. **Ledger append caution.** Raw text append only.

(End of file)
