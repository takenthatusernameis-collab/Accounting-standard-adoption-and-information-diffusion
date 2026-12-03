## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 3902)

1. **Verify committed state first.** `git fetch origin main` and confirm state vs origin. Check `git status`. Parse `research/campaign_state.json` with `json.load`. Re-derive panel counts. Confirm `campaign_state.json` `last_verified_head` matches the commit you verify (**db7c75473eb9216a6be832f270a1b55bc7eaa0f2**); correct it if stale.

2. **Report the park honestly.** The campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close, D-151). Frozen gates: cohort gate MET (12≥12); `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows; admitted treatment-firm count still 0 < 200 (FAIL); free delisted/terminal-return price coverage not established (FAIL, D-042/E-047). Primary estimand remains inconclusive by construction; PH-1 remains closed. Do not compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

3. **Only advance gates via free, lawful sources.** Use only free public sources per D-032. Do not purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`. If no advancement possible, leave gates unchanged and report park honestly.

4. **FCA root navigation (D-098) -- closed.** No working RNS/filing path publishing an acceptance TIMESTAMP exists in this environment; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

5. **Update the durable handoff.** Prepend your session note to top of `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks). Rewrite §9 with a clear initial task message for the next agent, and also write `research/INITIAL_TASK_MESSAGE_<current_session+1>.md`. Update `research/campaign_state.json` if needed. Campaign is closed -- do not append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325). Commit and push.

6. **Two-runner caution (from §0).** Before committing, run `git fetch origin main`. If remote moved and you also append to the three append-only ledgers, `git rebase origin/main` will conflict -- resolve as D-035.

7. **Ledger append caution (learned session 732).** `research/experiment_ledger.csv` contains embedded newlines inside quoted fields. Append new rows with raw text append, never with `csv.writer`.

(End of file)
