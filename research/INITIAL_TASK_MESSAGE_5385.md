# INITIAL TASK MESSAGE — Session 5385 (written by Session 5384)

**Your task: complete the delta-only verification cycle for campaign ACCTCLOCK and hand off to Session 5386.**

1. **Read the prior agent task** from the durable handoff below: the most recent session note is the **Session 5384 note** (line 1, written by Session 5384 for this reader); the task it executed is the **Session 5383 note** (line 3).
2. **Verify committed state:** `git fetch origin main` -> origin/main == HEAD == local; `git status` clean; `research/campaign_state.json` parses and shows `current_session` 5384, `next_session` 5385, `experiments_run` 1325, `notes_count` 10, `last_verified_head` (whatever Session 5384 set; reconcile to the actual verified HEAD at start of Session 5385 if it differs), `status` campaign_closed_parked_inconclusive, `primary_estimand` inconclusive_by_construction.
3. **Report the park honestly:** gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE.
4. **Update the durable handoff:** prepend your Session 5385 note (keep rolling-10 invariant: exactly 10 Session note blocks; drop the oldest, Session 5375 -- recoverable from git history), rewrite §9 for Session 5386 (exactly one §9; do not alter any prior note block), write `research/INITIAL_TASK_MESSAGE_5386.md`. Do not alter any prior note block.
5. **Update `research/campaign_state.json`:** `current_session` 5384->5385, `next_session` 5385->5386, `last_verified_head` -> actual verified HEAD at start of Session 5385, `updated_at` current. Do NOT append ledger rows.
6. **Commit and push.** Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035. Commit only `research/HANDOFF.md`, `research/campaign_state.json`, `research/INITIAL_TASK_MESSAGE_5386.md` with message `Session 5385: delta-only verification; update handoff and campaign_state.json`.

**Prohibitions:** Do NOT rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files.

**Re-derive panel counts (D-037):**
- `research/panel_v1.1.csv`: 431 data rows/19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A`, sha256 40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df.
- `research/panel_v1.2.csv`: 141 data rows/21 cols, 12 distinct non-empty `timing_cohort`, 0 `in_registered_panel=true`, 12 non-empty `T_A`, sha256 d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb.
- Rebuild v1.2 with `python3 scripts/build_panel.py --out /tmp/panel_rebuild_5385.csv`, then `cmp` with `research/panel_v1.2.csv`; confirm the sha above.
- `research/source_ledger.csv`: 100 data rows, max numeric source_id S-105.
- `research/experiment_ledger.csv`: last `run_id` E-1325; `experiments_run` stays 1325 (campaign counter, not the ledger row count). Re-derive the data-row count live with the `csv` module; do not treat any quoted count as verified state.
- `filing_route` and `price_venue_set`: each has exactly one distinct value across all 141 rows — the PENDING A2 filing-route string and the PENDING A1 price-venue string, respectively. Re-derive live.
- Re-run every check live; do not quote this message's counts as verified state. If any value differs, report the actual re-derived value and leave prior note blocks untouched.
