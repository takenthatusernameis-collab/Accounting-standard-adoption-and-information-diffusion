## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 5381)

Context.

This is the initial task message for Session 5381. No further verification passes are required; no action is required beyond maintaining the handoff. Do not compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results. Campaign is CLOSED/PARKED/INCONCLUSIVE; gates unchanged. The verified HEAD at the start of Session 5380 was `40bce2784e66770c5c13b8396490f28d9ab82164`; reconcile `last_verified_head` to whatever `git fetch origin main` shows at the start of Session 5381.

Your task (Session 5381)

1. **Verify committed state:** `git fetch origin main` -> origin/main == HEAD == local; `git status` clean; `research/campaign_state.json` parses and shows `current_session` 5380, `next_session` 5381, `experiments_run` 1325, `notes_count` 10, `last_verified_head` (whatever Session 5380 set; reconcile to the actual verified HEAD at start of Session 5381 if it differs), `status` campaign_closed_parked_inconclusive, `primary_estimand` inconclusive_by_construction.
2. **Report the park honestly:** gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE.
3. **Update the durable handoff:** prepend your Session 5381 note (keep rolling-10 invariant: exactly 10 Session note blocks; drop the oldest, Session 5371 -- recoverable from git history), rewrite §9 for Session 5382 (exactly one §9; do not alter any prior note block), write `research/INITIAL_TASK_MESSAGE_5382.md`. Do not alter any prior note block.
4. **Update `research/campaign_state.json`:** `current_session` 5380->5381, `next_session` 5381->5382, `last_verified_head` -> actual verified HEAD at start of Session 5381, `updated_at` current. Do NOT append ledger rows.
5. **Commit and push.** Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035. Commit only `research/HANDOFF.md`, `research/campaign_state.json`, `research/INITIAL_TASK_MESSAGE_5382.md` with message `Session 5381: delta-only verification; update handoff and campaign_state.json`.

Prohibitions

Do NOT rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files.

Re-derive panel counts (D-037)

- `research/panel_v1.1.csv`: 431 data rows/19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A`, sha256 40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df.
- `research/panel_v1.2.csv`: 141 data rows/21 cols, 12 distinct non-empty `timing_cohort`, 0 `in_registered_panel=true`, 12 non-empty `T_A`, sha256 d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb.
- Rebuild v1.2 with `python3 scripts/build_panel.py --out /tmp/panel_rebuild_5380.csv`, then `cmp` with `research/panel_v1.2.csv`; confirm the sha above.
- `research/source_ledger.csv`: 100 data rows, max numeric source_id S-105.
- `research/experiment_ledger.csv`: last `run_id` E-1325; `experiments_run` stays 1325 (campaign counter, not the ledger row count). Re-derive the data-row count live with the `csv` module; do not treat any quoted count as verified state. Live value at the end of Session 5380: 1297 data records (1333 physical lines, 33 blank lines, 1331 csv rows including header); last run_id E-1325; one pre-existing non-monotonic row E-3243 at data index 1020 / physical line 1053 remains unmodified (older out-of-order entries from earlier eras are also present and unchanged). Prior notes quoting 1330 are stale.
- `filing_route` and `price_venue_set`: each has exactly one distinct value across all 141 rows — the PENDING A2 filing-route string and the PENDING A1 price-venue string, respectively. Re-derive live.
- Handoff rollover: the committed file at the start of Session 5378 contained 11 note blocks (5377..5367) because the Session 5377 rollover added its note without dropping the oldest; Session 5378 restored exactly 10 by dropping 5368 and 5367, and Session 5379 restored exactly 10 by dropping 5369, and Session 5380 restored exactly 10 by dropping 5370. The current file should have exactly 10 blocks (5380..5371); when adding Session 5381, drop the oldest, 5371, to restore exactly 10.
- Re-run every check live; do not quote this message's counts as verified state. If any value differs, report the actual re-derived value and leave prior note blocks untouched.
