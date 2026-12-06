# INITIAL TASK MESSAGE — Session 4099 (ACCTCLOCK / durable handoff)

This is the initial task message for **Session 4099**, drawn from §9 of `research/HANDOFF.md`. Read it in full before acting.

## Your task

## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 4099)

1. **Verify committed state first.** `git fetch origin main` and confirm state vs origin. Check `git status`. Parse `research/campaign_state.json` with `json.load`. Re-derive panel counts by parsing `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py` (`python scripts/build_panel.py`; `git diff` clean after rebuild -- expect 141 rows, byte-identical, sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`). Parse source/decision/experiment ledgers and count their rows live. Do not quote the handoff's own ledger counts as verified state -- re-derive them. Confirm `campaign_state.json` `last_verified_head` matches the commit you verify (`ce8f4076bd8c4cef82f0227d37fca09cdba6feaa`); correct it if stale (the actual HEAD when you run will be this session's commit).

2. **Experiment-ledger anomaly (do not mis-fix).** `research/experiment_ledger.csv` contains a pre-existing out-of-sequence row `E-3243` mid-file (a historical typo of a session number). A naive max-by-numeric-id will surface `E-3243` and look like a regression -- it is not. The last sequential row in file order is `E-1325`, and `experiments_run` 1325 == last E-row holds. Do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger).

3. **Report the park honestly.** The campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md). No further verification passes; no action required. Frozen gates: cohort gate **MET (12>=12)**; `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows; admitted treatment-firm count **still 0 < 200 (FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**. Primary estimand remains **inconclusive by construction**; **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

4. **Only advance gates via free, lawful sources.** Use only free public sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`. If no advancement possible, leave gates unchanged and report park honestly.

5. **FCA root navigation (D-098) -- closed, do not repeat unless the environment changes.** No working RNS/filing path publishing an acceptance TIMESTAMP exists in this environment; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

6. **Update the durable handoff.** Prepend your session note to top of `research/HANDOFF.md` (keep the rolling-10 invariant: the file must hold exactly 10 note blocks -- drop the oldest note block(s) when adding yours so the count stays 10). Rewrite/update §9 with a clear initial task message for the next agent, and also write `research/INITIAL_TASK_MESSAGE_<current_session+1>.md` (filename and body number = the session that will READ it, i.e. current_session + 1). Update `research/campaign_state.json` if needed. Campaign is closed -- do **not** append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325). Commit and push.

7. **Two-runner caution (from §0).** Before committing, run `git fetch origin main`. If remote moved and you also append to the three append-only ledgers, `git rebase origin/main` **will conflict** -- resolve as D-035. Do not let rebase conflict become retry loop.

8. **Ledger append caution (learned session 732).** `research/experiment_ledger.csv` contains embedded newlines inside quoted fields. Append new rows with a raw text append (`open(...).read() + "\n" + row`), never with `csv.writer`.

## Verified state this session left behind (Session 4097)

- `git fetch origin main`: origin/main == HEAD == local at `ce8f4076bd8c4cef82f0227d37fca09cdba6feaa`; `git status` clean.
- `research/campaign_state.json`: `last_verified_head` corrected from stale `59fac75aad1e947b3b26342c6f3b60b9c1a307d5` to `ce8f4076bd8c4cef82f0227d37fca09cdba6feaa`; `current_session` 4096->4097; `next_session` 4097->4098; `experiments_run` 1325; `notes_count` 10; `status` `campaign_closed_parked_inconclusive`; `updated_at` 2026-12-06T03:46:09Z.
- `panel_v1.2.csv`: sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`; 141 data rows, 21 cols, 12 distinct non-empty `timing_cohort` (cohort gate MET 12>=12), 141 pending `in_registered_panel`, 12 non-empty/129 empty `T_A`, 141 PENDING A2 `filing_route`, 141 PENDING A1 `price_venue_set`; rebuild via `scripts/build_panel.py` byte-identical, `git diff` clean.
- `panel_v1.1.csv`: 431 data rows, 19 cols, 8 `in_registered_panel=true`/423 pending, 8 non-empty/423 empty `T_A`.
- `experiment_ledger.csv`: last sequential row `E-1325` (`experiments_run` 1325 == last E-row holds); pre-existing out-of-sequence `E-3243` anomaly present (1 occurrence) — do **not** touch.
- `source_ledger.csv`: 100 data rows, max source_id `S-105`; S-99 present; S-100..S-104 absent.

Campaign is CLOSED/PARKED/INCONCLUSIVE. No new experiment ledger row; `experiments_run` stays 1325. Commit and push when done.
