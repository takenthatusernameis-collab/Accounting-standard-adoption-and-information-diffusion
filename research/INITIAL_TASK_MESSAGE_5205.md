## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 5205)

**Context.** This is the initial task message for Session 5205, written by Session 5204 as part of the durable handoff protocol. No further verification passes are required; no action is required beyond maintaining the handoff. Do not compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results. Campaign is CLOSED/PARKED/INCONCLUSIVE; gates unchanged. The verified HEAD at the start of Session 5204 was **72b7560ea71deda102ec11d1ac6b7bcfd09ff216**; reconcile `last_verified_head` to whatever `git fetch origin main` shows at the start of Session 5205 (it will normally be the Session 5204 commit created after this message, unless the remote moved).

**Your task (Session 5205)**

1. **Verify committed state:** `git fetch origin main` -> origin/main == HEAD == local; `git status` clean; `research/campaign_state.json` parses and shows `current_session` 5204, `next_session` 5205, `experiments_run` 1325, `notes_count` 10, `last_verified_head` (whatever Session 5204 set; reconcile to the actual verified HEAD at start of Session 5205 if it differs), `status` campaign_closed_parked_inconclusive, `primary_estimand` inconclusive_by_construction.

2. **Report the park honestly:** gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE.

3. **Update the durable handoff:** prepend your Session 5205 note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 Session note blocks; drop the oldest, Session 5195), rewrite/update §9 with the initial task message for Session 5206 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_5206.md`. Do not alter any prior note block.

4. **Update `research/campaign_state.json`:** `current_session` 5204->5205, `next_session` 5205->5206, `last_verified_head` -> actual verified HEAD at start of Session 5205, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).

5. **Commit and push.** Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035. Commit only `research/HANDOFF.md` and `research/campaign_state.json` plus `research/INITIAL_TASK_MESSAGE_5206.md` with message `Session 5205: delta-only verification; update handoff and campaign_state.json`.

**Prohibitions**

Do NOT rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files.

**Re-derive panel counts (D-037)**

- `research/panel_v1.1.csv`: 431 data rows/19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A`, sha256 40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df.
- `research/panel_v1.2.csv`: 141 data rows/21 cols, 12 distinct non-empty `timing_cohort`, 39 non-empty cohort rows, 0 `in_registered_panel=true`, 12 non-empty `T_A`, sha256 d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb.
- Regenerate v1.2 with `python3 scripts/build_panel.py --out /tmp/panel_rebuild_5205.csv`, then `cmp` with `research/panel_v1.2.csv`, and confirm sha256 d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb.
- `research/source_ledger.csv`: 100 data rows, max numeric source_id S-105.
- `research/experiment_ledger.csv`: last `run_id` E-1325, with the pre-existing E-3243 anomaly (1 row) and 3 pre-existing E-1324 rows intact; `experiments_run` stays 1325 (campaign counter, not the ledger row count). Live re-derivation at Session 5204 found 1297 non-blank data rows per csv.DictReader, last run_id E-1325, pre-existing E-3243 anomaly (1 row) and 3 pre-existing E-1324 rows intact. Re-derive the data-row count live with the `csv` module; do not treat any quoted count as verified state.
- `filing_route` and `price_venue_set`: each has exactly one distinct value across all 141 rows — a PENDING A2 filing-route verification string and a PENDING A1 price-venue string, respectively — i.e., the two single PENDING status strings, not the literal token `PENDING`. Re-derive live.
- Re-run every check live; do not quote this message's counts as verified state. If any value differs, report the actual re-derived value and leave prior note blocks untouched.
