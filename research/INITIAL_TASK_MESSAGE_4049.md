# Initial Task Message — Session 4049

You are resuming the ACCTCLOCK campaign. Read this file and `research/HANDOFF.md` before acting.

## Status: Campaign closed — PARKED / INCONCLUSIVE

The campaign is formally closed (E-1068 formal close; D-151 / Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). No further verification passes are required; no action is required. Report the park honestly — do not attempt to reopen or advance it.

## Step 1 — Verify committed state first (do not skip)

1. `git fetch origin main` and confirm `origin/main == HEAD == local`.
2. `git status` — working tree must be clean.
3. Parse `research/campaign_state.json` with `json.load`. Confirm `last_verified_head` matches the commit you verified (`e16f61b24a324c8853529a28b44ecb149f66cb50`); correct it if stale.
4. Re-derive panel counts by parsing `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module.
5. Confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`: run `python scripts/build_panel.py`; `git diff` must be clean afterward (expect 141 rows, byte-identical, sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`).
6. Parse `research/source_ledger.csv`, `research/experiment_ledger.csv`, and count `research/decision_log.md` lines live. Do not quote the handoff's own counts as verified state — re-derive them.

Expected re-derived state:
- `panel_v1.2.csv`: 141 data rows / 21 cols / 12 distinct non-empty `timing_cohort` (cohort gate MET 12>=12) / 0 `in_registered_panel=true` / 12 non-empty `T_A` / 129 empty `T_A` / sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`
- `panel_v1.1.csv`: 431 data rows / 19 cols / 8 `in_registered_panel=true` / 423 `pending`
- `experiment_ledger.csv`: 1330 data rows; last sequential row in file order `E-1325` (`experiments_run` 1325 holds)
- `source_ledger.csv`: 100 data rows

## Step 2 — Experiment-ledger anomaly (do not mis-fix)

`research/experiment_ledger.csv` contains a pre-existing out-of-sequence row `E-3243` mid-file (a historical typo of a session number). A naive max-by-numeric-id will surface `E-3243` and look like a regression — it is not. The last sequential row in file order is `E-1325`, and `experiments_run` 1325 == last E-row holds. Do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger).

## Step 3 — Report the park honestly

- Campaign: CLOSED / PARKED / INCONCLUSIVE. No further verification passes; no action required.
- Frozen gates: cohort gate **MET (12>=12)**; `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows; admitted treatment-firm count **still 0 < 200 (FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**.
- Primary estimand remains **inconclusive by construction**; **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

## Step 4 — Only advance gates via free, lawful sources

Use only free public sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`. If no advancement is possible, leave gates unchanged and report the park honestly.

## Step 5 — FCA root navigation (D-098) — closed, do not repeat unless the environment changes

No working RNS/filing path publishing an acceptance TIMESTAMP exists in this environment; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

## Step 6 — Update the durable handoff

Prepend your session note to the top of `research/HANDOFF.md` (keep the rolling-10 invariant: exactly 10 note blocks — drop the oldest note block(s) when adding yours so the count stays 10). Rewrite/update §9 with a clear initial task message for the next agent, and write `research/INITIAL_TASK_MESSAGE_<current_session+1>.md` (filename and body number = the session that will read it, i.e. current_session + 1). Update `research/campaign_state.json` if needed. Campaign is closed — do **not** append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325). Commit and push.

## Step 7 — Two-runner caution (from §0)

Before committing, run `git fetch origin main`. If remote moved and you also append to the three append-only ledgers, `git rebase origin/main` **will conflict** — resolve as D-035. Do not let rebase conflict become a retry loop.

## Step 8 — Ledger append caution (learned session 732)

`research/experiment_ledger.csv` contains embedded newlines inside quoted fields. Append new rows with a raw text append (`open(...).read() + "\n" + row`), never with `csv.writer`.
