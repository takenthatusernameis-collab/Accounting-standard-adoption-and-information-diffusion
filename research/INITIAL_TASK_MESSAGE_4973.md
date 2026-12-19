# Initial Task Message — Session 4973

**Campaign:** ACCTCLOCK — **CLOSED/PARKED/INCONCLUSIVE** (primary estimand inconclusive by construction; PH-1 remains closed).

**Your task (Session 4973):**
1. Verify committed state at the start of Session 4973: `git fetch origin main` (origin/main == HEAD == local), `git status` clean, and `research/campaign_state.json` parses with `current_session` 4972, `next_session` 4973, `experiments_run` 1325, `notes_count` 10, `status` `campaign_closed_parked_inconclusive`, `primary_estimand` `inconclusive_by_construction`. Reconcile `last_verified_head` to the actual verified HEAD (the Session 4972 handoff-update commit, shown by `git log --oneline -1`) if it differs.
2. Re-derive panel counts (D-037): `panel_v1.2.csv` 141 rows/21 cols, byte-identical rebuild via `scripts/build_panel.py`, sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`; 12 distinct non-empty `timing_cohort` (39 rows non-empty; cohort gate MET 12>=12); 0 `in_registered_panel=true`; 12 non-empty `T_A`. `panel_v1.1.csv` 431 rows/19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A`. Source ledger 100 data rows, last S-105. Experiment ledger last sequential row E-1325; `experiments_run` 1325 == last sequential E-row. Do not change `experiments_run` or delete historical rows.
3. Report the park honestly: gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE. Do not compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.
4. Update the durable handoff: prepend your Session 4973 note to `research/HANDOFF.md` (rolling-10: exactly 10 note blocks; drop the oldest), rewrite §9 with the initial task message for Session 4974 (exactly one §9), and write `research/INITIAL_TASK_MESSAGE_4974.md`.
5. Update `research/campaign_state.json`: `current_session` 4972->4973, `next_session` 4973->4974, `last_verified_head` reconciled to actual verified HEAD, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv`.
6. Commit and push: `research/HANDOFF.md`, `research/campaign_state.json`, `research/INITIAL_TASK_MESSAGE_4974.md` with message `Session 4973: delta-only verification; update handoff and campaign_state.json`. Run `git fetch origin main` before committing; resolve rebase conflicts per D-035 if remote moved.

**Prohibitions:** Do not purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, rebuild panels beyond byte-clean verification, append ledger rows, or commit gate-evidence files.
