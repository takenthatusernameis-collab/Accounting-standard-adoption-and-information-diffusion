Read the prior agent task from the durable handoff (§9, Session 5338 -> written for Session 5339) and complete the cycle. Verify committed state first: git fetch origin main; git status; parse research/campaign_state.json; re-derive panel counts; rebuild panel_v1.2.csv via scripts/build_panel.py (expect byte-identical sha d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb). Campaign CLOSED/PARKED/INCONCLUSIVE; no E-row. Update handoff: prepend session note (rolling-10), rewrite §9 for Session 5340, write research/INITIAL_TASK_MESSAGE_5340.md, update campaign_state.json, commit and push.

**Context.** This is the initial task message for Session 5339, written by Session 5338 as part of the durable handoff protocol. The campaign ACCTCLOCK is CLOSED/PARKED/INCONCLUSIVE (no formal close E-row; gates unchanged; primary_estimand inconclusive_by_construction). No further verification passes are required; no action is required beyond maintaining the handoff. Do not compute outcome-period returns or inspect outcome data. research/results.md must continue to report no results. Gates unchanged (cohort MET 12>=12; admitted treatment-firm 0<200 FAIL; free delisted/terminal-return price coverage not established FAIL, D-042/E-047). The verified HEAD at the start of Session 5338 was a9fec0f95d7cfd0640350ddaa18348c7aa33f9c5; reconcile last_verified_head to whatever git fetch origin main shows at the start of Session 5339 (it will normally be the Session 5338 commit created after this message, unless the remote moved).

**Your task (Session 5339)**

1. **Verify committed state:** `git fetch origin main` -> origin/main == HEAD == local; `git status` clean; `research/campaign_state.json` parses with `json.load` and shows `current_session` 5338, `next_session` 5339, `experiments_run` 1325, `notes_count` 10, `last_verified_head` (whatever Session 5338 set; reconcile to the actual verified HEAD at start of Session 5339 if it differs), `status` campaign_closed_parked_inconclusive, `primary_estimand` inconclusive_by_construction.

2. **Report the park honestly:** gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE.

3. **Update the durable handoff:** prepend your Session 5339 note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 Session note blocks; drop the oldest, Session 5329), rewrite/update §9 with the initial task message for Session 5340 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_5340.md`. Do not alter any prior note block.

4. **Update `research/campaign_state.json`:** `current_session` 5338->5339, `next_session` 5339->5340, `last_verified_head` -> actual verified HEAD at start of Session 5339, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).

5. **Commit and push.** Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035. Commit only `research/HANDOFF.md` and `research/campaign_state.json` plus `research/INITIAL_TASK_MESSAGE_5340.md` with message `Session 5339: delta-only verification; update handoff and campaign_state.json`.

**Prohibitions**

Do NOT rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files.

**Re-derive panel counts (D-037)**

- `research/panel_v1.1.csv`: 431 data rows/19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A`, sha256 40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df.

- `research/panel_v1.2.csv`: 141 data rows/21 cols, 12 distinct non-empty `timing_cohort`, 0 `in_registered_panel=true`, 12 non-empty `T_A`, sha256 d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb.
- Regenerate v1.2 with `python3 scripts/build_panel.py --out /tmp/panel_rebuild_5339.csv`, then `cmp` with `research/panel_v1.2.csv`, and confirm sha256 d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb.

- `research/source_ledger.csv`: 100 data rows, max numeric source_id **S-105** (live re-derivation authoritative; the committed file holds ids 1–99 and 105).

- `research/experiment_ledger.csv`: last `run_id` E-1325, with the pre-existing E-3243 anomaly (1 row) and 3 pre-existing E-1324 rows intact; `experiments_run` stays 1325 (campaign counter, not the ledger row count). Re-derive the data-row count live with the `csv` module; do not treat any quoted count as verified state.

- `filing_route` and `price_venue_set`: each has exactly one distinct value across all 141 rows — a PENDING A2 filing-route verification string and a PENDING A1 price-venue string, respectively — i.e., the two single PENDING status strings, not the literal token `PENDING`. Re-derive live.

- Re-run every check live; do not quote this message's counts as verified state. If any value differs, report the actual re-derived value and leave prior note blocks untouched.
