## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 6546)

**Context.** This is the initial task message for Session 6546, written by Session 6545 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close). No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the Session 6545 handoff-update commit (the commit this session creates; see `git log --oneline -1`). At the start of Session 6545, HEAD was **7c8bd8f7** (full `7c8bd8f7a7062063423ccb83ddf3af57f831f18f`, the Session 6544 handoff-update commit; the preceding handoff-update commit was `ab9f4c24`). Reconcile `last_verified_head` to the actual verified HEAD at the start of Session 6546, which should be the Session 6545 handoff-update commit created by this session, if it differs. `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:
- `current_session`: 6545
- `next_session`: 6546
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: `7c8bd8f7a7062063423ccb83ddf3af57f831f18f` (reconcile to actual verified HEAD at start of Session 6546 if it differs)
- `status`: `campaign_closed_parked_inconclusive`

**Re-derive panel counts (D-037).** Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:

```
python3 scripts/build_panel.py --out /tmp/panel_rebuild_6546.csv
# wrote 141 rows to /tmp/panel_rebuild_6546.csv
# candidate jurisdictions: 141; condition-2 verified: 12
```

Expected: 141 rows, byte-identical (`cmp` clean), sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`.

**Panel_v1.2.csv expected derived counts:**
- 141 data rows / 21 cols
- 12 distinct non-empty `timing_cohort` values; 39 of 141 rows have non-empty timing_cohort (cohort gate MET 12>=12 per D-037)
- 0 `in_registered_panel=true` (141 `pending`)
- 12 non-empty `T_A` / 129 empty `T_A`
- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows

**Panel_v1.1.csv expected derived counts:**
- 431 data rows / 19 cols
- 8 `in_registered_panel=true` (423 `pending`)
- 8 non-empty `T_A` / 423 empty `T_A`

**Source ledger:** `research/source_ledger.csv` — 100 data rows, last in file order and numeric max source_id **S-105**.

**Experiment ledger:** `research/experiment_ledger.csv` — last sequential row **E-1325**. Do NOT change `experiments_run` to 3243 and do NOT delete the historical `E-3243` row or the duplicate E-1324 rows (append-only ledger). `experiments_run` 1325 == last sequential E-row holds.

**Gates (frozen, no change):**
- Cohort gate: **MET (12>=12 per D-037)**
- Admitted treatment-firm count: **still 0 < 200 (FAIL)**
- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**
- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows

**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE.** Primary estimand **inconclusive by construction.** **PH-1 remains closed.** Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

**Constraints:**
- Only advance gates via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
- FCA root navigation (D-098) — closed, do not repeat unless the environment changes.

**Your task (Session 6546):**
1. Verify committed state as described above (reconcile `last_verified_head` to the actual verified HEAD at the start of Session 6546 if it differs from `7c8bd8f7a7062063423ccb83ddf3af57f831f18f`; the Session 6545 handoff-update commit is the expected HEAD).
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session 6547 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_6547.md` for the agent after you.
4. Update `research/campaign_state.json`: `current_session` 6545->6546, `next_session` 6546->6547, `last_verified_head` `7c8bd8f7a7062063423ccb83ddf3af57f831f18f`->actual verified HEAD at start of Session 6546 (reconciled), `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035.

**Binding constraint for any future resume (unchanged):** obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.
