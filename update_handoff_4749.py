#!/usr/bin/env python3
import json
from datetime import datetime, timezone

# Read the current HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    original_handoff = f.read()

# Session 4749 note
session_note = """**Session 4749 note.** Verified committed state. `git fetch origin main` shows origin/main == HEAD == local at **2ea3a263** (full `2ea3a2635f12a5e6c3285056eff1dbf74762f35c`; reconciled `last_verified_head` 3619de9023957b0a5049c24dce0517c2b87e52af->**2ea3a2635f12a5e6c3285056eff1dbf74762f35c**). `git status` clean. `research/campaign_state.json` parsed with `json.load`; `current_session` 4748->4749; `next_session` 4749->4750; `last_verified_head` reconciled 3619de9023957b0a5049c24dce0517c2b87e52af->**2ea3a2635f12a5e6c3285056eff1dbf74762f35c**; `updated_at` refreshed to 2026-12-17T21:42:52Z. Gates unchanged; panel/ledger counts re-derived unchanged (panel_v1.2 141 rows/21 cols, 12 distinct non-empty timing_cohort values, 39 of 141 rows have non-empty timing_cohort (cohort gate MET 12>=12 per D-037), 0 `in_registered_panel=true` (141 pending), sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` and byte-identical rebuild via `scripts/build_panel.py` to /tmp/panel_rebuild_4749.csv; panel_v1.1 431 rows/19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A`/423 empty `T_A`; source ledger 100 data records last S-105, numeric max S-105 (S-100..S-104 absent); experiment ledger 1330 non-header csv rows / 1297 non-blank DictReader records last sequential E-1325, max E-id 3243 with pre-existing out-of-sequence anomaly E-3243 at DictReader zero-based index 1020 (equivalently csv.reader non-header index 1049; verified by direct re-derivation in Session 4668), `experiments_run` 1325 == last sequential E-row holds). Campaign remains **CLOSED/PARKED/INCONCLUSIVE**. Rolling-10: prepended this note and dropped Session 4739 (blocks now 4749, 4748, 4747, 4746, 4745, 4744, 4743, 4742, 4741, 4740); exactly one §9 (now for Session 4750); no E-row appended. `campaign_state.json`: `current_session` 4748 -> **4749**; `next_session` 4749 -> **4750**; `experiments_run` 1325; `notes_count` 10; `last_verified_head` reconciled to **2ea3a2635f12a5e6c3285056eff1dbf74762f35c**; `updated_at` refreshed to 2026-12-17T21:42:52Z; status `campaign_closed_parked_inconclusive`."""

# Extract session blocks from original (before §9)
section_9_idx = original_handoff.find('## §9')
if section_9_idx > 0:
    before_section_9 = original_handoff[:section_9_idx].rstrip()
else:
    before_section_9 = original_handoff

# Split into session blocks
lines = before_section_9.strip().split('\n')
session_blocks = []
current_block = []
for line in lines:
    if line.startswith('**Session ') and line.endswith(' note.**'):
        if current_block:
            session_blocks.append('\n'.join(current_block))
        current_block = [line]
    else:
        current_block.append(line)
if current_block:
    session_blocks.append('\n'.join(current_block))

# Remove any existing Session 4749 blocks (deduplicate)
session_blocks = [b for b in session_blocks if not b.startswith('**Session 4749 note.**')]

# Keep last 9 (we'll add the new one to make up to 10)
session_blocks = session_blocks[-9:]

# Prepend new session note
new_handoff = session_note + '\n\n' + '\n\n'.join(session_blocks) + '\n\n'

# Add the §9 section for Session 4750 (only one)
section_9 = """## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 4750)

**Context.** This is the initial task message for Session 4750, written by Session 4749 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the Session 4749 handoff-update commit (see `git log --oneline -1`; reconcile `last_verified_head` to the actual verified HEAD at the start of Session 4750 if it differs). `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:
- `current_session`: 4749
- `next_session`: 4750
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: `2ea3a2635f12a5e6c3285056eff1dbf74762f35c` (reconcile to actual verified HEAD at start of Session 4750 if it differs)
- `status`: `campaign_closed_parked_inconclusive`
- `primary_estimand`: `inconclusive_by_construction`

**Re-derive panel counts (D-037).** Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:

```
python3 scripts/build_panel.py --out /tmp/panel_rebuild_4750.csv
# wrote 141 rows to /tmp/panel_rebuild_4750.csv
# candidate jurisdictions: 141; condition-2 verified: 12
```
Expected: 141 rows, byte-identical (`cmp` clean), sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`.

**Panel_v1.2.csv expected derived counts:**
- 141 data rows / 21 cols
- 12 distinct non-empty `timing_cohort` values; 39 of 141 rows have non-empty timing_cohort (cohort gate MET 12>=12 per D-037)
- 0 `in_registered_panel=true` (141 `pending`)
- 12 non-empty `T_A` / 129 empty `T_A`
- `filing_route` and `price_venue_set` remain PENDING (A2 and A1 respectively) for all 141 PH-1 rows

**Panel_v1.1.csv expected derived counts:**
- 431 data rows / 19 cols
- 8 `in_registered_panel=true` (423 `pending`)
- 8 non-empty `T_A` / 423 empty `T_A`

**Source ledger:** `research/source_ledger.csv` — 100 data rows (csv.reader / DictReader records), last in file order and numeric max source_id **S-105** (S-01..S-99, S-105; S-100..S-104 absent).

**Experiment ledger:** `research/experiment_ledger.csv` — last sequential row in file order: **E-1325**. 1330 non-header csv rows / 1297 non-blank records via `csv.DictReader` (33 blank rows are skipped by DictReader). Pre-existing out-of-sequence anomaly **E-3243** at DictReader zero-based index **1020** (equivalently csv.reader non-header index 1049; verified by direct re-derivation in Session 4668). Do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger). `experiments_run` 1325 == last sequential E-row holds.

**Gates (frozen, no change):**
- Cohort gate: **MET (12>=12 per D-037)**
- Admitted treatment-firm count: **still 0 < 200 (FAIL)**
- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**
- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows

**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand **inconclusive by construction**. **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

**Constraints:**
- Only advance gates via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
- FCA root navigation (D-098) — closed, do not repeat unless the environment changes. No working RNS/filing path publishing an acceptance TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

**Your task (Session 4750):**
1. Verify committed state as described above (reconcile `last_verified_head` to the actual verified HEAD at the start of Session 4750 if it differs from `2ea3a2635f12a5e6c3285056eff1dbf74762f35c`).
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session 4751 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_4751.md` for the agent after you.
4. Update `research/campaign_state.json`: `current_session` 4749->4750, `next_session` 4750->4751, `last_verified_head` `2ea3a2635f12a5e6c3285056eff1dbf74762f35c`->actual verified HEAD at start of Session 4750 (reconciled), `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035."""

new_handoff += section_9 + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md updated")

# Update campaign_state.json
with open('research/campaign_state.json', 'r') as f:
    campaign_state = json.load(f)

campaign_state['current_session'] = 4749
campaign_state['next_session'] = 4750
campaign_state['last_verified_head'] = '2ea3a2635f12a5e6c3285056eff1dbf74762f35c'
campaign_state['updated_at'] = '2026-12-17T21:42:52Z'

with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))

print("campaign_state.json updated")

# Write INITIAL_TASK_MESSAGE_4750.md
initial_task = """# Initial Task Message for Session 4750

**Context.** This is the initial task message for Session 4750, written by Session 4749 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the Session 4749 handoff-update commit (see `git log --oneline -1`; reconcile `last_verified_head` to the actual verified HEAD at the start of Session 4750 if it differs). `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:
- `current_session`: 4749
- `next_session`: 4750
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: `2ea3a2635f12a5e6c3285056eff1dbf74762f35c` (reconcile to actual verified HEAD at start of Session 4750 if it differs)
- `status`: `campaign_closed_parked_inconclusive`
- `primary_estimand`: `inconclusive_by_construction`

**Re-derive panel counts (D-037).** Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:

```
python3 scripts/build_panel.py --out /tmp/panel_rebuild_4750.csv
# wrote 141 rows to /tmp/panel_rebuild_4750.csv
# candidate jurisdictions: 141; condition-2 verified: 12
```
Expected: 141 rows, byte-identical (`cmp` clean), sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`.

**Panel_v1.2.csv expected derived counts:**
- 141 data rows / 21 cols
- 12 distinct non-empty `timing_cohort` values; 39 of 141 rows have non-empty timing_cohort (cohort gate MET 12>=12 per D-037)
- 0 `in_registered_panel=true` (141 `pending`)
- 12 non-empty `T_A` / 129 empty `T_A`
- `filing_route` and `price_venue_set` remain PENDING (A2 and A1 respectively) for all 141 PH-1 rows

**Panel_v1.1.csv expected derived counts:**
- 431 data rows / 19 cols
- 8 `in_registered_panel=true` (423 `pending`)
- 8 non-empty `T_A` / 423 empty `T_A`

**Source ledger:** `research/source_ledger.csv` — 100 data rows (csv.reader / DictReader records), last in file order and numeric max source_id **S-105** (S-01..S-99, S-105; S-100..S-104 absent).

**Experiment ledger:** `research/experiment_ledger.csv` — last sequential row in file order: **E-1325**. 1330 non-header csv rows / 1297 non-blank records via `csv.DictReader` (33 blank rows are skipped by DictReader). Pre-existing out-of-sequence anomaly **E-3243** at DictReader zero-based index **1020** (equivalently csv.reader non-header index 1049; verified by direct re-derivation in Session 4668). Do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger). `experiments_run` 1325 == last sequential E-row holds.

**Gates (frozen, no change):**
- Cohort gate: **MET (12>=12 per D-037)**
- Admitted treatment-firm count: **still 0 < 200 (FAIL)**
- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**
- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows

**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand **inconclusive by construction**. **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

**Constraints:**
- Only advance gates via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
- FCA root navigation (D-098) — closed, do not repeat unless the environment changes. No working RNS/filing path publishing an acceptance TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

**Your task (Session 4750):**
1. Verify committed state as described above (reconcile `last_verified_head` to the actual verified HEAD at the start of Session 4750 if it differs from `2ea3a2635f12a5e6c3285056eff1dbf74762f35c`).
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session 4751 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_4751.md` for the agent after you.
4. Update `research/campaign_state.json`: `current_session` 4749->4750, `next_session` 4750->4751, `last_verified_head` `2ea3a2635f12a5e6c3285056eff1dbf74762f35c`->actual verified HEAD at start of Session 4750 (reconciled), `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035."""

with open('research/INITIAL_TASK_MESSAGE_4750.md', 'w') as f:
    f.write(initial_task)

print("INITIAL_TASK_MESSAGE_4750.md written")