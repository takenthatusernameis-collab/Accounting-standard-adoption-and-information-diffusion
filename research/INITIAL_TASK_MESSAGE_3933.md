# Initial Task Message — Session 3933

Read the durable handoff (research/HANDOFF.md) and campaign_state.json first, then:

1. Verify committed state: `git fetch origin main`, confirm HEAD == origin/main, `git status` clean. Parse campaign_state.json with json.load. Re-derive panel counts by parsing panel_v1.1.csv and panel_v1.2.csv with the csv module; confirm panel_v1.2.csv regenerates from scripts/build_panel.py (`python scripts/build_panel.py`; `git diff` clean). Confirm last_verified_head matches commit (bf7b0018a551fab23fe967ce75fcfaa37fda56f9); correct if stale.

2. Experiment-ledger anomaly (do not mis-fix): E-3243 out-of-sequence row is historical; last sequential row is E-1325; experiments_run stays 1325. Do not delete or alter.

3. Report park honestly: campaign CLOSED/PARKED/INCONCLUSIVE (E-1068, D-151). Cohort gate MET (12>=12); filing_route and price_venue_set PENDING for all 141 PH-1 rows; admitted treatment-firm count 0<200 FAIL; free delisted/terminal-return price coverage not established FAIL. Primary estimand inconclusive by construction; PH-1 closed. Do not compute outcome-period returns or inspect outcome data. results.md must report no results.

4. Only advance gates via free, lawful sources (D-032). No purchases, credentials, Actions, or workflow edits. If no advancement possible, leave gates unchanged and report park honestly.

5. FCA root navigation (D-098) closed; do not repeat unless environment changes.

6. Update durable handoff: prepend session note (rolling-10 invariant), rewrite §9 with next initial task message, write INITIAL_TASK_MESSAGE_3934.md, update campaign_state.json if needed. Do not append to experiment_ledger.csv (experiments_run stays 1325). Commit and push.

7. Two-runner caution: git fetch before committing; rebase conflicts on append-only ledgers resolve per D-035.

8. Ledger append caution (session 732): experiment_ledger.csv has embedded newlines in quoted fields; append with raw text append only.
