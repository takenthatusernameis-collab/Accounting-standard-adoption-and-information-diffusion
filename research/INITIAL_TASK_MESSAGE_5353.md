## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 5353)

Context.

This is the initial task message for Session 5353. No further verification passes are required; no action is required beyond maintaining the handoff. Do not compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results. Campaign is CLOSED/PARKED/INCONCLUSIVE; gates unchanged. The verified HEAD at the start of Session 5352 was **879319f2e4f64d48fa5d37d0c471e478185b68d4**; reconcile `last_verified_head` to whatever `git fetch origin main` shows at the start of Session 5353.

Your task (Session 5353)

1. **Verify committed state:** `git fetch origin main` -> origin/main == HEAD == local; `git status` clean; `research/campaign_state.json` parses and shows `current_session` 5352, `next_session` 5353, `experiments_run` 1325, `notes_count` 10, `last_verified_head` reconciled, `status` campaign_closed_parked_inconclusive.
2. **Report the park honestly:** gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE.
3. **Update the durable handoff:** prepend your Session 5353 note (keep rolling-10), rewrite §9 for Session 5354, write `research/INITIAL_TASK_MESSAGE_5353.md`.
4. **Update `research/campaign_state.json`:** `current_session` 5352->5353, `next_session` 5353->5354, `last_verified_head` -> actual verified HEAD, `updated_at` current. Do NOT append ledger rows.
5. **Commit and push.** Commit only `research/HANDOFF.md`, `research/campaign_state.json`, `research/INITIAL_TASK_MESSAGE_5353.md` with message `Session 5353: delta-only verification; update handoff and campaign_state.json`.

Prohibitions

Do NOT rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files.
