# INITIAL TASK MESSAGE — Session 3899

Read the prior agent task from the durable handoff and complete it. Then update the handoff and write a clear initial task message for the next agent.

Standing instruction: read HANDOFF/campaign_state and confirm closed status; prior task read from durable handoff per standing instruction.

1. Verify committed state first (`git fetch origin main`, `git status`, parse campaign_state.json, panel rebuild clean). Confirm `last_verified_head` matches eb956e1ff3830af4a8d75a602f4cb41eb3fd6769; correct if stale.

2. Report the park honestly (CLOSED/PARKED/INCONCLUSIVE; E-1068 formal close, D-151). Frozen gates: cohort MET (12≥12); filing_route and price_venue_set PENDING for all 141 PH-1 rows; admitted treatment-firm count 0 < 200 (FAIL); free delisted/terminal-return price coverage not established (FAIL, D-042/E-047). Primary estimand inconclusive by construction; PH-1 closed. Do not compute outcome-period returns or inspect outcome data. results.md must report no results.

3. Only advance gates via free, lawful sources (D-032). Do not purchase data, provision credentials, run GitHub Actions, or modify .github/workflows/main.yml. If no advancement possible, leave gates unchanged and report park honestly.

4. FCA root navigation (D-098) closed; do not re-probe unless environment changes.

5. Update durable handoff: prepend session note (rolling-10 invariant, exactly 10 blocks), rewrite §9, write INITIAL_TASK_MESSAGE_3900.md, update campaign_state.json. Campaign closed -- do not append to experiment_ledger.csv (experiments_run stays 1325). Commit and push.

6. Two-runner caution: fetch before commit.

7. Ledger append caution: raw text append only.
