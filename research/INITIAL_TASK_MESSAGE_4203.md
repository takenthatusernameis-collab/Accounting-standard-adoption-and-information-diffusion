Session 4204 task: verify committed state and report park (campaign closed).

Read the durable handoff `research/HANDOFF.md` and `research/campaign_state.json` (currently
`current_session` 4203, `next_session` 4204, `experiments_run` 1325,
`last_verified_head` 1983177bd9b69a3109ed40eea538bc25904bf3c1). Then:

1. Run `git fetch origin main`. Verify the working tree is clean and that `origin/main` == `HEAD` == local HEAD. If HEAD has advanced, record the new sha and reconcile `last_verified_head` (do not edit code).

2. Re-derive committed state (D-037) and compare against the handoff note:
   - `research/panel_v1.2.csv`: sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`, 141 data rows (142 incl header), 21 cols, 12 distinct non-empty `timing_cohort` (cohort gate MET 12>=12), 0 `in_registered_panel=true` (141 `pending`), 12 non-empty `T_A` (129 empty), 141 `filing_route` PENDING A2 verification of a filing route that publishes an acceptance TIMESTAMP (a date alone is insufficient; research/specification_v1.1.md section 1.1 condition j) / 141 `price_venue_set` PENDING A1 (price vendors and their licensing are not yet authorised).
   - Byte-identical rebuild: `python3 scripts/build_panel.py --out /tmp/panel_rebuild_4204.csv` then `cmp` against `research/panel_v1.2.csv` and compare sha256.
   - `research/panel_v1.1.csv`: sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df`, 431 data rows (432 incl header), 19 cols, 8 `in_registered_panel=true`, 423 empty `T_A`.
   - `research/source_ledger.csv`: 101 physical lines / 101 csv records incl header (100 data), max `source_id` **S-105** parsed numerically (S-100..S-104 absent by design, D-037).
   - `research/experiment_ledger.csv`: note this file contains a pre-existing out-of-sequence row `E-3243` mid-file; ignore it. Last sequential row in file order is **E-1325**; 1331 physical rows incl header / 1298 non-blank via `csv.reader`. `experiments_run` 1325 == last E-row holds. Do NOT append a new row (campaign closed; `experiments_run` stays 1325).

3. **Do not append to `research/experiment_ledger.csv`** (campaign closed; no new E-row; `experiments_run` stays 1325).

4. Update `research/campaign_state.json`: `current_session` 4204, `next_session` 4205, `experiments_run` 1325 (unchanged), `last_verified_head` = verified HEAD, `notes_count` 10, refreshed `updated_at`.

5. Prepend a Session 4204 note to `research/HANDOFF.md` keeping the rolling 10 session blocks (4204..4195), dropping 4194.

6. Write `research/INITIAL_TASK_MESSAGE_4204.md` for Session 4205.

Gates expected unchanged: cohort MET (12 >= 12); admitted treatment-firm 0 < 200 FAIL; free delisted/terminal-return price coverage not established FAIL. Primary estimand remains inconclusive by construction; PH-1 is closed. Do NOT compute or inspect outcome-period returns. `pytest` is unavailable (`ModuleNotFoundError: No module named pytest`). Report the park honestly; do not manufacture progress.