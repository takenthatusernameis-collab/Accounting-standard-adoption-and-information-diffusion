**Context.**

This is the initial task message for Session 5837, written by Session 5836 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close). No further verification passes are required; no action is required beyond maintaining the handoff. Do not compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results. Campaign is CLOSED/PARKED/INCONCLUSIVE; gates unchanged. The verified HEAD at the start of Session 5836 was **cd8770928abcc32f51cdcd3915e82446b3299a93**; reconcile `last_verified_head` to whatever `git fetch origin main` shows at the start of Session 5837.

**Your task (Session 5837)**

1. **Verify committed state:** `git fetch origin main` -> origin/main == HEAD == local; `git status` clean; `research/campaign_state.json` parses and shows `current_session` 5837, `next_session` 5838, `experiments_run` 1325, `notes_count` 10, `last_verified_head` (reconcile to actual verified HEAD at start of Session 5837 if it differs), `status` campaign_closed_parked_inconclusive, `primary_estimand` inconclusive_by_construction.
2. **Report the park honestly:** gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE.
3. **Update the durable handoff:** prepend your Session 5837 note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 Session note blocks; drop the oldest), rewrite §9 with the initial task message for Session 5838 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_5838.md`. Do not alter any prior note block.
4. **Update `research/campaign_state.json`:** `current_session` 5837->5838, `next_session` 5838->5839, `last_verified_head` -> actual verified HEAD at start of Session 5837, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv`.
5. **Commit and push.** Before committing, run `git fetch origin main`; if the remote moved, resolve rebase conflicts per D-035. Commit only `research/HANDOFF.md`, `research/campaign_state.json`, and `research/INITIAL_TASK_MESSAGE_5838.md` with message `Session 5837: delta-only verification; update handoff and campaign_state.json`

**Prohibitions**

Do NOT rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files.