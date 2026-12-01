# INITIAL TASK MESSAGE FOR SESSION 3861

## Campaign Status: CLOSED / PARKED / INCONCLUSIVE

**Do not attempt to reopen or advance the campaign.** The campaign was formally closed at E-1068 (Session 3275, decision D-151). All subsequent sessions (3276–3860) have been verification-only passes confirming the park.

## Your Task

1. **Verify committed state first.**
   - `git fetch origin main` and confirm state vs origin.
   - Check `git status` (should be clean).
   - Parse `research/campaign_state.json` with `json.load`.
   - Re-derive panel counts by parsing `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module.
   - Confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py` (`python -m scripts.build_panel`; `git diff` clean after rebuild).
   - Parse source/decision/experiment ledgers and count their rows live.
   - Do not quote the handoff's own ledger counts as verified state — re-derive them.
   - Confirm `campaign_state.json` `last_verified_head` matches the commit you verify (**9a1dfda6008b761517e2cc520cba4879e0639f13**); correct it if stale.

2. **Report the park honestly.**
   - The campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md).
   - Frozen gates:
     - Cohort gate **MET (12≥12)**.
     - `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows.
     - Admitted treatment-firm count **still 0 < 200 (FAIL)**.
     - Free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**.
   - Primary estimand remains **inconclusive by construction**; **PH-1 remains closed**.
   - Do **not** compute outcome-period returns or inspect outcome data.
   - `research/results.md` must continue to report no results.

3. **Only advance gates via free, lawful sources.**
   - Use only free public sources per D-032.
   - Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
   - If no advancement possible, leave gates unchanged and report park honestly.

4. **FCA root navigation (D-098) — closed, do not repeat unless the environment changes.**
   - No working RNS/filing path publishing an acceptance TIMESTAMP exists in this environment; F-003 stays `not_retrieved`; `filing_route` stays PENDING.
   - Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`.
   - Do not re-probe unless the environment changes.

5. **Update the durable handoff.**
   - Prepend your session note to top of `research/HANDOFF.md` (keep the rolling-10 invariant: drop the oldest note block when adding yours).
   - Rewrite/update §9 with a clear initial task message for the next agent, and also write `research/INITIAL_TASK_MESSAGE_<current_session+1>.md` (filename and body number = the session that will READ it, i.e. current_session + 1).
   - Update `research/campaign_state.json` if needed.
   - Campaign is closed — do **not** append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
   - Commit and push.

6. **Two-runner caution (from §0).**
   - Before committing, run `git fetch origin main`.
   - If remote moved and you also append to the three append-only ledgers, `git rebase origin/main` **will conflict** — resolve as D-035.
   - Do not let rebase conflict become retry loop.

7. **Ledger append caution (learned session 732).**
   - `research/experiment_ledger.csv` contains embedded newlines inside quoted fields.
   - Append new rows with a raw text append (`open(...).read() + "\n" + row`), never with `csv.writer`.

## Verified State (Session 3860 re-derivation)

- **HEAD / origin/main**: `9a1dfda6008b761517e2cc520cba4879e0639f13` (working tree clean)
- **panel_v1.2.csv**: 141 rows, 21 cols, sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`, 12 distinct non-empty `timing_cohort`, 0 `in_registered_panel=true` (141 pending), 129 empty `T_A`, all 141 `filing_route` PENDING A2, all 141 `price_venue_set` PENDING A1. Rebuilds cleanly from `scripts/build_panel.py`.
- **panel_v1.1.csv**: 431 rows, 19 cols, sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df`, 8 `in_registered_panel=true`, 423 empty `T_A`.
- **source_ledger.csv**: 100 data records, sha256 `314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57`, max `source_id` S-105 (S-100..S-104 absent).
- **experiment_ledger.csv**: last run_id E-1325.
- **campaign_state.json**: `current_session` 3860, `next_session` 3861, `experiments_run` 1325, `last_verified_head` `9a1dfda6008b761517e2cc520cba4879e0639f13`, `notes_count` 10, `updated_at` `2026-12-01T16:47:50Z`, `status` `campaign_closed_parked_inconclusive`.