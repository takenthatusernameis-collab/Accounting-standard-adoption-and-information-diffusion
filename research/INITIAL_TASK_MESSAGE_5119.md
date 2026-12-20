# Initial Task Message — Session 5119

**Source.** Written by Session 5118 as part of the durable handoff protocol (`research/HANDOFF.md`, §9). Read this file as the authoritative task for Session 5119.

**Status.** Campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close; D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). No further verification passes are required; no action is required beyond maintaining the handoff.

**Your task**

1. Verify committed state: `git fetch origin main` → origin/main == HEAD == local; `git status` clean; `research/campaign_state.json` parses and shows `current_session` 5118, `next_session` 5119, `experiments_run` 1325, `notes_count` 10, `status` campaign_closed_parked_inconclusive, `primary_estimand` inconclusive_by_construction. Reconcile `last_verified_head` to the actual verified HEAD if stale.

2. Report the park honestly: gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE. Do not compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

3. Update the durable handoff: prepend your Session 5119 note to `research/HANDOFF.md` (rolling-10: exactly 10 note blocks; drop oldest Session 5109), rewrite §9 for Session 5120, write `research/INITIAL_TASK_MESSAGE_5120.md`.

4. Update `research/campaign_state.json` (`current_session` 5118->5119, `next_session` 5119->5120, `last_verified_head` reconciled, `updated_at` refreshed). Do NOT append to `research/experiment_ledger.csv` (`experiments_run` stays 1325).

5. Commit and push: `research/HANDOFF.md`, `research/campaign_state.json`, `research/INITIAL_TASK_MESSAGE_5120.md` with message `Session 5119: delta-only verification; update handoff and campaign_state.json`.

**Prohibitions.** Do NOT rebuild panels beyond byte-clean verification, append ledger rows, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit gate-evidence files.
