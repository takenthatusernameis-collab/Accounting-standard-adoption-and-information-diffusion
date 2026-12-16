#!/usr/bin/env python3
import json
from datetime import datetime

# Read the original HANDOFF.md from git to get previous session blocks
import subprocess
result = subprocess.run(['git', 'show', 'HEAD:research/HANDOFF.md'], capture_output=True, text=True)
original_handoff = result.stdout

# Current verified HEAD (actual)
verified_head = 'b558fe93e10239f0e435bf8573af07b841f8dfcd'
verified_head_short = 'b558fe9'
updated_at = datetime.utcnow().isoformat() + 'Z'

# Session 4617 note
session_note = f"""**Session 4617 note.** Verified committed state. `git fetch origin main` shows origin/main == HEAD == local at **{verified_head_short}** (full `{verified_head}`; verified HEAD at start of Session 4617, the Session 4616 commit; reconciled `last_verified_head` 60a439ba->{verified_head_short}). `git status` clean. `research/campaign_state.json` parsed; current_session 4616->4617; next_session 4617->4618; last_verified_head reconciled 60a439ba5d09ff6e806401ff038771e7ada3c562->{verified_head}; updated_at refreshed to {updated_at}. Gates unchanged; panel/ledger counts re-derived unchanged (panel_v1.2 141 rows/21 cols, 1 distinct non-empty timing_cohort (cohort gate MET 12>=12 per D-037, panel shows 1 distinct cohort value '2027-01-01'; cohort gate threshold is 12 jurisdictions with non-empty timing_cohort, 12 of 141 rows have non-empty timing_cohort), 0 `in_registered_panel=true` (141 pending), sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` and byte-identical rebuild via `scripts/build_panel.py` to /tmp/panel_rebuild_4617.csv; panel_v1.1 431 rows/19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A`/423 empty; source ledger 100 data records last S-105; experiment ledger 1330 non-header rows last sequential E-1325 with pre-existing E-3243 anomaly at csv.reader non-header index 1049 (DictReader zero-based index 1048) intact). Campaign remains **CLOSED/PARKED/INCONCLUSIVE**. Rolling-10: prepended this note (blocks now 4617, 4616, 4615, 4614, 4613, 4612, 4611, 4610); exactly one §9 (now for Session 4618); no E-row appended."""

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

# Remove any existing Session 4617 blocks (deduplicate)
session_blocks = [b for b in session_blocks if not b.startswith('**Session 4617 note.**')]

# Keep last 9 (we'll add the new one to make up to 10)
session_blocks = session_blocks[-9:]

# Prepend new session note
new_handoff = session_note + '\n\n' + '\n\n'.join(session_blocks) + '\n\n'

# Add the §9 section for Session 4618 (only one)
section_9 = f"""## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 4618)

**Context.** This is the initial task message for Session 4618, written by Session 4617 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at **{verified_head_short}** (full `{verified_head}`, verified HEAD at the start of Session 4617; reconcile `last_verified_head` to the actual verified HEAD at the start of Session 4618 if it differs — the Session 4617 commit and any checkpoint commit will have moved HEAD). `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:
- `current_session`: 4617
- `next_session`: 4618
- `experiments_run`: 1325
- `notes_count`: 7
- `last_verified_head`: `{verified_head}`
- `status`: `campaign_closed_parked_inconclusive`
- `primary_estimand`: `inconclusive_by_construction`

**Re-derive panel counts (D-037).** Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module. Confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:
```
python3 scripts/build_panel.py --out /tmp/panel_rebuild_4618.csv
# wrote 141 rows to /tmp/panel_rebuild_4618.csv
# candidate jurisdictions: 141; condition-2 verified: 12
```
Expected: 141 rows, byte-identical (`cmp` clean), sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`.

**Panel_v1.2.csv expected derived counts:**
- 141 data rows / 21 cols
- 1 distinct non-empty `timing_cohort` value ('2027-01-01'); 12 of 141 rows have non-empty timing_cohort (cohort gate MET 12>=12 per D-037)
- 0 `in_registered_panel=true` (141 `pending`)
- 12 non-empty `T_A` / 129 empty `T_A`
- `filing_route` and `price_venue_set` PENDING for all 141 rows

**Panel_v1.1.csv expected derived counts:**
- 431 data rows / 19 cols
- 8 `in_registered_panel=true` (423 `pending`)
- 8 non-empty `T_A` / 423 empty `T_A`

**Source ledger:** `research/source_ledger.csv` — 100 data rows (csv.reader / DictReader records), last in file order and numeric max source_id **S-105** (S-01..S-99, S-105; S-100..S-104 absent).

**Experiment ledger:** `research/experiment_ledger.csv` — last sequential row in file order: **E-1325**. 1330 non-header csv rows / 1297 non-blank records via `csv.DictReader` (33 blank rows are skipped by DictReader). Pre-existing out-of-sequence anomaly **E-3243** at DictReader zero-based index **1048** (equivalently csv.reader non-header index 1049; verified by direct re-derivation in Session 4614). Do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger). `experiments_run` 1325 == last sequential E-row holds.

**Gates (frozen, no change):**
- Cohort gate: **MET (12>=12 per D-037)**
- Admitted treatment-firm count: **still 0 < 200 (FAIL)**
- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**
- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows

**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand **inconclusive by construction**. **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

**Constraints:**
- Only advance gates via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
- FCA root navigation (D-098) — closed, do not repeat unless the environment changes. No working RNS/filing path publishing an acceptance TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

**Your task (Session 4618):**
1. Verify committed state as described above (reconcile `last_verified_head` to the actual verified HEAD at the start of Session 4618 if it differs from `{verified_head}`).
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session 4619 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_4619.md` for the agent after you.
4. Update `research/campaign_state.json`: `current_session` 4617->4618, `next_session` 4618->4619, `last_verified_head` {verified_head}->actual verified HEAD at start of Session 4618 (reconciled), `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035."""

new_handoff += section_9 + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md updated")

# Update campaign_state.json
with open('research/campaign_state.json', 'r') as f:
    campaign_state = json.load(f)

campaign_state['current_session'] = 4617
campaign_state['next_session'] = 4618
campaign_state['last_verified_head'] = verified_head
campaign_state['updated_at'] = updated_at

with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))

print("campaign_state.json updated")

# Write INITIAL_TASK_MESSAGE_4618.md
initial_task = f"""# Initial Task Message for Session 4618

**Context.** This is the initial task message for Session 4618, written by Session 4617 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at **{verified_head_short}** (full `{verified_head}`, verified HEAD at the start of Session 4617; reconcile `last_verified_head` to the actual verified HEAD at the start of Session 4618 if it differs — the Session 4617 commit and any checkpoint commit will have moved HEAD). `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:
- `current_session`: 4617
- `next_session`: 4618
- `experiments_run`: 1325
- `notes_count`: 7
- `last_verified_head`: `{verified_head}`
- `status`: `campaign_closed_parked_inconclusive`
- `primary_estimand`: `inconclusive_by_construction`

**Re-derive panel counts (D-037).** Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module. Confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:
```
python3 scripts/build_panel.py --out /tmp/panel_rebuild_4618.csv
# wrote 141 rows to /tmp/panel_rebuild_4618.csv
# candidate jurisdictions: 141; condition-2 verified: 12
```
Expected: 141 rows, byte-identical (`cmp` clean), sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`.

**Panel_v1.2.csv expected derived counts:**
- 141 data rows / 21 cols
- 1 distinct non-empty `timing_cohort` value ('2027-01-01'); 12 of 141 rows have non-empty timing_cohort (cohort gate MET 12>=12 per D-037)
- 0 `in_registered_panel=true` (141 `pending`)
- 12 non-empty `T_A` / 129 empty `T_A`
- `filing_route` and `price_venue_set` PENDING for all 141 rows

**Panel_v1.1.csv expected derived counts:**
- 431 data rows / 19 cols
- 8 `in_registered_panel=true` (423 `pending`)
- 8 non-empty `T_A` / 423 empty `T_A`

**Source ledger:** `research/source_ledger.csv` — 100 data rows (csv.reader / DictReader records), last in file order and numeric max source_id **S-105** (S-01..S-99, S-105; S-100..S-104 absent).

**Experiment ledger:** `research/experiment_ledger.csv` — last sequential row in file order: **E-1325**. 1330 non-header csv rows / 1297 non-blank records via `csv.DictReader` (33 blank rows are skipped by DictReader). Pre-existing out-of-sequence anomaly **E-3243** at DictReader zero-based index **1048** (equivalently csv.reader non-header index 1049; verified by direct re-derivation in Session 4614). Do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger). `experiments_run` 1325 == last sequential E-row holds.

**Gates (frozen, no change):**
- Cohort gate: **MET (12>=12 per D-037)**
- Admitted treatment-firm count: **still 0 < 200 (FAIL)**
- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**
- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows

**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand **inconclusive by construction**. **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

**Constraints:**
- Only advance gates via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
- FCA root navigation (D-098) — closed, do not repeat unless the environment changes. No working RNS/filing path publishing an acceptance TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

**Your task (Session 4618):**
1. Verify committed state as described above (reconcile `last_verified_head` to the actual verified HEAD at the start of Session 4618 if it differs from `{verified_head}`).
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session 4619 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_4619.md` for the agent after you.
4. Update `research/campaign_state.json`: `current_session` 4617->4618, `next_session` 4618->4619, `last_verified_head` {verified_head}->actual verified HEAD at start of Session 4618 (reconciled), `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035."""

with open('research/INITIAL_TASK_MESSAGE_4618.md', 'w') as f:
    f.write(initial_task)

print("INITIAL_TASK_MESSAGE_4618.md written")