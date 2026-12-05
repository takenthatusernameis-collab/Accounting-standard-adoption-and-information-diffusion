# Initial task message — Session 3983

Campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close; D-151/Formal-close at `## Formal close (Session 3275)` in research/decision_log.md). No further verification passes; no action required unless the environment changes.

**Your standing task (read durable handoff first):**
1. Verify committed state: `git fetch origin main`, `git status`, parse `research/campaign_state.json` with `json.load`, re-derive panel counts from `research/panel_v1.1.csv`/`research/panel_v1.2.csv` with the `csv` module, confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py` (`git diff` clean after rebuild), re-derive ledger row counts live (embedded newlines in `experiment_ledger.csv` -- physical-line count is wrong). Confirm `campaign_state.json` `last_verified_head` matches the verified commit (`4a1af933592cfb6d874d2eb77b1da11fcba80afd`); correct it if stale.
2. Experiment-ledger anomaly: do NOT mis-fix. `experiment_ledger.csv` has pre-existing out-of-sequence row `E-3243`; last sequential row is `E-1325` and `experiments_run` 1325 == last E-row. Do NOT set `experiments_run` to 3243 and do NOT delete the historical row.
3. Report the park honestly: cohort gate MET (12>=12); `filing_route`/`price_venue_set` PENDING for all 141 PH-1 rows; admitted treatment-firm count 0 < 200 (FAIL); free delisted/terminal-return price coverage not established (FAIL, D-042/E-047). Primary estimand inconclusive by construction; PH-1 closed. Do not compute outcome-period returns or inspect outcome data. `research/results.md` reports no results.
4. Advance gates only via free, lawful sources (D-032). No purchased data, credentials, GitHub Actions, or `.github/workflows/main.yml` changes.
5. FCA root navigation (D-098) closed -- do not repeat unless environment changes.
6. Update durable handoff: prepend session note (rolling-10, exactly 10 blocks, drop oldest), rewrite §9 for the next agent, write `research/INITIAL_TASK_MESSAGE_<current_session+1>.md`, update `research/campaign_state.json` if needed. Campaign closed -- do NOT append `experiment_ledger.csv` (`experiments_run` stays 1325). Commit and push.
7. Two-runner caution: `git fetch origin main` before committing; rebase conflicts resolved per D-035, no retry loops.
8. Ledger append caution: raw text append for `experiment_ledger.csv` (embedded newlines), never `csv.writer`.
