# INITIAL TASK MESSAGE — Session 5006


**Context.** This is the initial task message for Session 5006, written by Session 5005 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). Primary estimand: **inconclusive by construction.** PH-1 remains closed.

**No further verification passes are required; no action is required beyond maintaining the handoff.** Do not compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

**Reconciliation note.** The committed `research/campaign_state.json` at the start of Session 5005 showed the Session 5004 values (5004/5005) with `last_verified_head` 034a601fb741d2eebaa2b631ebdcc0fca9f6d855 (the Session 5003 commit -- stale; the actual verified HEAD at the start of Session 5005 was the Session 5004 commit **d2ab1f1182bbc9a3a0d22f20655f0247e7d86ec0**). Session 5005 reconciled it to the actual verified HEAD at the start of Session 5005 and then advanced it to 5005/5006. If a future checkpoint again omits `campaign_state.json`, reconcile `current_session`/`next_session` to the last completed session before advancing.

## Committed state to verify (start of Session 5006)

Run these checks and reconcile `last_verified_head` to the actual verified HEAD if it differs:

1. `git fetch origin main` → origin/main == HEAD == local at `git log --oneline -1`. That commit (created at the end of Session 5005) is the expected HEAD at the start of Session 5006; its hash is shown by `git log --oneline -1` and `git log --oneline -- research/HANDOFF.md`.
2. `git status` → clean.
3. `python3 -c "import json; json.load(open('research/campaign_state.json'))"` → should show (after reconciling `last_verified_head` to the actual verified HEAD):
     - `current_session`: 5005
     - `next_session`: 5006
     - `experiments_run`: 1325
     - `notes_count`: 10
     - `last_verified_head`: d2ab1f1182bbc9a3a0d22f20655f0247e7d86ec0 (the Session 5004 commit / actual verified HEAD at start of Session 5005; reconcile to the actual verified HEAD at the start of Session 5006, which is the Session 5005 commit, if it differs — its hash is shown by `git log --oneline -1`)
     - `status`: `campaign_closed_parked_inconclusive`
     - `primary_estimand`: `inconclusive_by_construction`

## Re-derive panel counts (D-037)

Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` with the `csv` module and confirm `panel_v1.2.csv` regenerates:

```
python3 scripts/build_panel.py --out /tmp/panel_rebuild_5006.csv
# wrote 141 rows to /tmp/panel_rebuild_5006.csv
# candidate jurisdictions: 141; condition-2 verified: 12
```

Expected: 141 rows, byte-identical (`cmp` clean), sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`.

**Panel_v1.2.csv expected derived counts:**
- 141 data rows / 21 cols
- 12 distinct non-empty `timing_cohort` values; 39 of 141 rows have non-empty timing_cohort (cohort gate MET 12>=12 per D-037)
- 0 `in_registered_panel=true` (141 pending)
- 12 non-empty `T_A` / 129 empty `T_A`
- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows (values are "PENDING A2 verification..." and "PENDING A1 (price vendors...)" status strings, not empty cells)

**Panel_v1.1.csv expected derived counts:**
- 431 data rows / 19 cols
- 8 `in_registered_panel=true` (423 pending)
- 8 non-empty `T_A` / 423 empty `T_A`

**Source ledger:** `research/source_ledger.csv` — 100 data rows (csv.reader / DictReader records), last in file order and numeric max source_id **S-105** (S-01..S-99, S-105; S-100..S-104 absent). S-01..S-99 are two-digit zero-padded and all present.

**Experiment ledger:** `research/experiment_ledger.csv` — last sequential row in file order: **E-1325** (DictReader zero-based index 1296). 1330 non-header csv rows / 1297 non-blank DictReader records (33 blank rows skipped by DictReader). Pre-existing out-of-sequence anomaly **E-3243** at DictReader zero-based index **1020** (the corresponding csv.reader non-header index is **1050**). Pre-existing duplicate E-1324 rows at DictReader indices **1293-1295** (three rows, all run_id E-1324) precede E-1325 at index 1296. Do NOT change `experiments_run` to 3243 and do NOT delete the historical E-3243 row or the duplicate E-1324 rows (append-only ledger). `experiments_run` 1325 == last sequential E-row holds.

**Gates (frozen, no change):**
- Cohort gate: **MET (12>=12 per D-037)**
- Admitted treatment-firm count: **still 0 < 200 (FAIL)**
- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**
- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows

**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand **inconclusive by construction.** **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

**Constraints:**
- Only advance gates via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
- FCA root navigation (D-098) — closed, do not repeat unless the environment changes. No working RNS/filing path publishing an acceptance TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

**Your task (Session 5006):**
1. Verify committed state as described above (reconcile `last_verified_head` to the actual verified HEAD at the start of Session 5006 if it differs from d2ab1f1182bbc9a3a0d22f20655f0247e7d86ec0 or the Session 5005 commit).
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 Session note blocks; drop the oldest, Session 4996), rewrite/update §9 with initial task message for Session 5006 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_5007.md` for the agent after you.
4. Update `research/campaign_state.json`: `current_session` 5005->5006, `next_session` 5006->5007, `last_verified_head` d2ab1f1182bbc9a3a0d22f20655f0247e7d86ec0->actual verified HEAD at start of Session 5006 (reconciled; the Session 5005 commit if it differs), `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035.

**Commit scope and prohibitions for Session 5006:**
- Commit only `research/HANDOFF.md` and `research/campaign_state.json` plus `research/INITIAL_TASK_MESSAGE_5007.md` with message `Session 5006: delta-only verification; update handoff and campaign_state.json`.
- Do NOT: rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files.
