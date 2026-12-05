# INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 4024)

This campaign is CLOSED / PARKED / INCONCLUSIVE (E-1068 formal close; D-151 / Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). There is no further work to advance the primary estimand.

**Your task:** Re-derive committed state from files (do not trust the handoff's quoted counts), report the park honestly, update the durable handoff, and write the next initial task message. Do not compute outcome-period returns or append to the experiment ledger.

**Steps:**
1. `git fetch origin main`; check `git status`. Parse `research/campaign_state.json` with `json.load`. Confirm `last_verified_head` matches the verified commit (`1a8d1213f4649bcd20eb507eaf4b0ea4e1cb906c`); correct it if stale.
2. Re-derive panel counts from `research/panel_v1.1.csv` and `research/panel_v1.2.csv` with the `csv` module; confirm `panel_v1.2.csv` rebuilds byte-identical via `python scripts/build_panel.py` (`git diff` clean, expect 141 rows).
3. Parse `research/experiment_ledger.csv` live: 1330 data rows (csv-reader count; raw line count higher due to embedded newlines), last sequential row in file order is `E-1325`, anomaly row `E-3243` present mid-file (do NOT change `experiments_run` to 3243, do NOT delete the row).
4. Report the park: cohort gate MET (12>=12); `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows; admitted treatment-firm count 0 < 200 (FAIL); free delisted/terminal-return price coverage not established (FAIL, D-042/E-047). Primary estimand inconclusive by construction; PH-1 closed. `research/results.md` reports no results.
5. Do not purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`. No gate advancement is expected; report the park honestly.
6. Prepend your session note to `research/HANDOFF.md` keeping exactly 10 note blocks (drop the oldest). Rewrite §9 for Session 4025 and write `research/INITIAL_TASK_MESSAGE_4025.md`. Update `research/campaign_state.json` (`current_session` 4023->4024, `next_session` 4024->4025, correct `last_verified_head`, refresh `updated_at`). Do not append to the experiment ledger (`experiments_run` stays 1325). Commit and push.
