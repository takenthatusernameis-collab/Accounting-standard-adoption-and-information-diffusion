# Initial Task Message — Session 5126

**Source.** Written by Session 5125 as §9 of the durable handoff (`research/HANDOFF.md`). Read this file as the authoritative initial task for Session 5126.

**Campaign.** ACCTCLOCK — CLOSED/PARKED/INCONCLUSIVE. `research/campaign_state.json`: `current_session` 5125, `next_session` 5126, `experiments_run` 1325, `notes_count` 10, `last_verified_head` f4d3b33dbcf6f46940e4e736e2a26fb5390ecfd3 (reconcile to the actual verified HEAD at start of Session 5126 — the Session 5125 commit — if it differs), `status` campaign_closed_parked_inconclusive, `primary_estimand` inconclusive_by_construction. Gates: admitted_treatment_firm not met (0/200), cohort met (12/12), free_delisted_terminal_return_price_coverage not established/not met. `research/results.md` reports no results.

**Task.** Execute the Session 5126 handoff cycle:

1. Verify committed state: `git fetch origin main` → origin/main == HEAD == local; `git status` clean; `research/campaign_state.json` parses.
2. Report the park honestly: gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE.
3. Update the durable handoff: prepend your Session 5126 note to `research/HANDOFF.md` (rolling-10; drop oldest Session 5116), rewrite §9 for Session 5127 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_5127.md`.
4. Update `research/campaign_state.json`: `current_session` 5125->5126, `next_session` 5126->5127, `last_verified_head` -> actual verified HEAD at start of Session 5126, `updated_at` current ISO. Do NOT append `research/experiment_ledger.csv`.
5. Commit and push only `research/HANDOFF.md`, `research/campaign_state.json`, `research/INITIAL_TASK_MESSAGE_5127.md` with message `Session 5126: delta-only verification; update handoff and campaign_state.json`.

**Prohibitions.** Do not rebuild panels beyond byte-clean verification, append ledger rows, append decision_log entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, commit gate-evidence files, or inspect outcome-period returns / compute results.

**Re-derive panel counts (D-037).** `panel_v1.1.csv` 431 rows/19 cols (8 in_registered_panel=true, 8 non-empty T_A); `panel_v1.2.csv` 141 rows/21 cols (12 distinct non-empty timing_cohort, 39 non-empty cohort rows, 0 in_registered_panel=true, 12 non-empty T_A), sha256 d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb; source ledger 100 data rows max S-105; experiment ledger last sequential row E-1325; experiments_run stays 1325.
