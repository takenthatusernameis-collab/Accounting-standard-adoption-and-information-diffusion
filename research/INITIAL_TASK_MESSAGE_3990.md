## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 3990)

1. **Verify committed state first.** `git fetch origin main` and confirm state vs origin. Check `git status`. Parse `research/campaign_state.json` with `json.load`. Confirm `last_verified_head` matches commit (`45f78d9bf572c912b6e4e5c1ca9053f3d4dc5a61`); correct if stale.

2. **Report the park honestly.** Campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close, D-151). Frozen gates: cohort MET (12>=12); filing_route and price_venue_set PENDING for all 141 PH-1 rows; admitted treatment-firm count 0 < 200 (FAIL); free delisted/terminal-return price coverage not established (FAIL). Primary estimand inconclusive by construction; PH-1 closed. Do not compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

3. **Only advance gates via free, lawful sources.** Use only free public sources per D-032. Do not purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`. If no advancement possible, leave gates unchanged and report park honestly.

4. **Update the durable handoff.** Prepend your session note to top of `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks). Rewrite/update §9 with a clear initial task message for the next agent, and write `research/INITIAL_TASK_MESSAGE_3990.md`. Update `research/campaign_state.json` if needed. Campaign closed -- do not append to `research/experiment_ledger.csv`. Commit and push.

5. **Two-runner caution.** Before committing, run `git fetch origin main`. If remote moved, resolve as D-035.
