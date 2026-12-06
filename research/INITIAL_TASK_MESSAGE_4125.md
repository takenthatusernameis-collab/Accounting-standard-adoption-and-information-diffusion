# Initial task message for Session 4125

Read the prior agent task from the durable handoff (research/HANDOFF.md §9, Session 4124 -> written for Session 4125) and complete the cycle, then update the handoff and write a clear initial task message for the next agent (Session 4126).

Steps:
1. Verify committed state first: `git fetch origin main`; confirm origin/main == HEAD == local; `git status` clean. Parse `research/campaign_state.json` with `json.load`. Re-derive panel counts from `research/panel_v1.1.csv` and `research/panel_v1.2.csv` via csv module; confirm `python scripts/build_panel.py` regenerates byte-identical `panel_v1.2.csv` (141 rows, sha256 d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb). Parse ledgers live; do not quote handoff counts. Correct `last_verified_head` if stale (this session verified HEAD 7dfc743e373f9b25073855a7a97f833f2a061244).
2. Experiment-ledger anomaly: E-3243 mid-file is a historical typo; last sequential row is E-1325; do not change experiments_run or delete the row.
3. Report park honestly: campaign CLOSED/PARKED/INCONCLUSIVE; cohort gate MET (12>=12); filing_route and price_venue_set PENDING for all 141 PH-1 rows; admitted treatment-firm count 0 < 200 (FAIL); free delisted/terminal-return price coverage not established (FAIL, D-042/E-047); primary estimand inconclusive by construction; PH-1 closed. Do not compute outcome-period returns or inspect outcome data. results.md must report no results.
4. Only advance gates via free, lawful sources (D-032). Do not purchase data, provision credentials, run GitHub Actions, or modify .github/workflows/main.yml.
5. FCA root navigation (D-098) closed; do not re-probe unless environment changes.
6. Update durable handoff: prepend session note (rolling-10 invariant, drop oldest), rewrite §9, write research/INITIAL_TASK_MESSAGE_4126.md, update campaign_state.json (current_session 4124->4125, next_session 4125->4126, last_verified_head to verified HEAD, updated_at). Do not append to experiment_ledger.csv (no new E-row; experiments_run stays 1325). Commit and push.
7. Two-runner caution: git fetch origin main before committing; resolve rebase conflicts per D-035 if needed.
8. Ledger append caution: use raw text append, never csv.writer.
" filePath">
/home/runner/work/Accounting-standard-adoption-and-information-diffusion/Accounting-standard-adoption-and-information-diffusion/research/INITIAL_TASK_MESSAGE_4125.md