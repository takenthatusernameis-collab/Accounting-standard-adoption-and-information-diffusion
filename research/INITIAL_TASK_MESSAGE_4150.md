# INITIAL TASK MESSAGE FOR SESSION 4150

## Campaign Status: CLOSED / PARKED / INCONCLUSIVE

This campaign has been formally closed (E-1068, D-151). No further verification passes or gate advancement actions are required. The primary estimand remains **inconclusive by construction**; PH-1 remains closed.

---

## Your Task (Standing Instruction)

1. **Verify committed state first.**
   - `git fetch origin main` and confirm state vs origin.
   - Check `git status` (should be clean).
   - Parse `research/campaign_state.json` with `json.load`.
   - Re-derive panel counts by parsing `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module.
   - Confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py` (`python scripts/build_panel.py`; `git diff` clean after rebuild — expect 141 rows, byte-identical, sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`).
   - Parse source/experiment ledgers and count their rows live. Do not quote the handoff's own ledger counts as verified state — re-derive them.
   - Confirm `campaign_state.json` `last_verified_head` matches the commit you verify (`a4cdfb6b7e8b3c2f1a9d4e5f6b7c8d9e0f1a2b3c4`); correct it if stale (the actual HEAD when you run will be this session's commit).

2. **Experiment-ledger anomaly (do not mis-fix).**
   - `research/experiment_ledger.csv` contains a pre-existing out-of-sequence row `E-3243` mid-file (a historical typo of a session number).
   - A naive max-by-numeric-id will surface `E-3243` and look like a regression — it is not.
   - The last sequential row in file order is `E-1325`, and `experiments_run` 1325 == last E-row holds.
   - Do **NOT** change `experiments_run` to 3243 and do **NOT** delete the historical row (append-only ledger).

3. **Report the park honestly.**
   - The campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md).
   - No further verification passes; no action required.
   - Frozen gates:
     - Cohort gate **MET (12>=12)**
     - `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows
     - Admitted treatment-firm count **still 0 < 200 (FAIL)**
     - Free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**
   - Primary estimand remains **inconclusive by construction**; **PH-1 remains closed**.
   - Do **not** compute outcome-period returns or inspect outcome data.
   - `research/results.md` must continue to report no results.

4. **Only advance gates via free, lawful sources.**
   - Use only free public sources per D-032.
   - Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
   - If no advancement possible, leave gates unchanged and report park honestly.

5. **FCA root navigation (D-098) — closed, do not repeat unless the environment changes.**
   - No working RNS/filing path publishing an acceptance TIMESTAMP exists in this environment; F-003 stays `not_retrieved`; `filing_route` stays PENDING.
   - Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`.
   - Do not re-probe unless the environment changes.

6. **Update the durable handoff.**
   - Prepend your session note to top of `research/HANDOFF.md` (keep the rolling-10 invariant: the file must hold exactly 10 note blocks — drop the oldest note block(s) when adding yours so the count stays 10).
   - Rewrite/update §9 with a clear initial task message for the next agent.
   - Also write `research/INITIAL_TASK_MESSAGE_<current_session+1>.md` (filename and body number = the session that will READ it, i.e. current_session + 1).
   - Update `research/campaign_state.json` if needed.
   - Campaign is closed — do **not** append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
   - Commit and push.

7. **Two-runner caution (from §0).**
   - Before committing, run `git fetch origin main`.
   - If remote moved and you also append to the three append-only ledgers, `git rebase origin/main` **will conflict** — resolve as D-035.
   - Do not let rebase conflict become retry loop.

8. **Ledger append caution (learned session 732).**
   - `research/experiment_ledger.csv` contains embedded newlines inside quoted fields.
   - Append new rows with a raw text append (`open(...).read() + "\n" + row`), never with `csv.writer`.

---

## Current Verified State (Session 4149)

- **HEAD (verified)**: `a4cdfb6b7e8b3c2f1a9d4e5f6b7c8d9e0f1a2b3c4`
- **Campaign**: ACCTCLOCK
- **Status**: `campaign_closed_parked_inconclusive`
- **Experiments run**: 1325 (last sequential E-row: E-1325)
- **Panel v1.2**: 141 rows, 21 cols, 12 distinct timing_cohorts (cohort gate MET), 0 registered, 12 non-empty T_A, 129 empty T_A, all 141 filing_route PENDING A2, all 141 price_venue_set PENDING A1
- **Panel v1.1**: 431 rows, 19 cols, 8 registered, 423 empty T_A
- **Experiment ledger**: 1330 data rows, last sequential E-1325, anomaly E-3243 present (1 occurrence)
- **Source ledger**: 100 data rows, max source_id S-105
- **Gates**: Cohort MET; Admitted treatment-firm FAIL (0/200); Free delisted/terminal-return price coverage FAIL

---

## Files to Read

- `research/HANDOFF.md` (this durable handoff, §9 contains these instructions)
- `research/campaign_state.json` (machine-readable state)
- `research/panel_v1.1.csv`, `research/panel_v1.2.csv`
- `research/experiment_ledger.csv`, `research/source_ledger.csv`
- `scripts/build_panel.py`
- `research/decision_log.md` (section `## Formal close (Session 3275)`)
- `research/results.md` (must report no results)

---

## Files to Write/Update

- `research/HANDOFF.md` (prepend session note, keep 10 blocks, update §9)
- `research/INITIAL_TASK_MESSAGE_4151.md` (this file's successor)
- `research/campaign_state.json` (update `last_verified_head`, `current_session`→4150, `next_session`→4151, `updated_at`)

---

## Commit Message Template

```
chore(kilo): handoff update Session 4150

- Verified committed state at HEAD a4cdfb6b7e8b3c2f1a9d4e5f6b7c8d9e0f1a2b3c4
- Campaign remains CLOSED/PARKED/INCONCLUSIVE (E-1068)
- Gates unchanged: cohort MET, admitted treatment-firm 0/200 FAIL, price coverage FAIL
- Rolling-10 HANDOFF.md invariant maintained
- campaign_state.json updated (last_verified_head, current_session=4150, next_session=4151)
```

---

**Do not take any action beyond verification and handoff maintenance.** The campaign is closed.