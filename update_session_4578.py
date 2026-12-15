#!/usr/bin/env python3
import json
import re
from datetime import datetime

# Read current HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

# Current verified HEAD at start of Session 4578
current_head = "0502180c6b47dc080152aff0a04b6cb1c822fd78"
prev_verified_head = "b3878776d36df6cdf6a254b5cf404786e24385b4"  # Session 4577 handoff HEAD
now_iso = datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')

# Session 4578 note
session_note = f"""**Session 4578 note.** Read prior task (§9, Session 4577 -> written for Session 4578; `research/INITIAL_TASK_MESSAGE_4578.md`) and completed cycle. `git fetch origin main` shows origin/main == HEAD == local at **0502180c** (full `0502180c6b47dc080152aff0a04b6cb1c822fd78`; verified HEAD at start of Session 4578; reconciled `last_verified_head` from {prev_verified_head[:8]} to 0502180c). `git status` clean. `research/campaign_state.json` parsed; current_session 4577->4578; next_session 4578->4579; last_verified_head reconciled {prev_verified_head[:8]}->0502180c; updated_at refreshed to {now_iso}. Gates unchanged; panel/ledger counts re-derived unchanged (panel_v1.2 141 rows/21 cols, 12 distinct non-empty timing_cohorts, 12 non-empty `T_A`/129 empty, 0 `in_registered_panel=true`, sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` and byte-identical rebuild via `scripts/build_panel.py`; panel_v1.1 431 rows/19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A`/423 empty; source ledger 100 data records last in file order S-105, experiment ledger 1330 non-header csv rows / 1297 non-blank DictReader records, last sequential E-1325 with pre-existing E-3243 anomaly at DictReader zero-based index 1049). Campaign remains **CLOSED/PARKED/INCONCLUSIVE**. Rolling-10 enforced: dropped oldest block (Session 4568) and added this note for exactly 10 (4578-4569); exactly one §9 (now for Session 4579); no E-row appended."""

# Split into session blocks only (stop at first §9)
section9_match = re.search(r'\n## §9', handoff_content)
if section9_match:
    session_content = handoff_content[:section9_match.start()]
else:
    session_content = handoff_content

# Extract session blocks using regex (each block starts with **Session XXXX note.**)
session_blocks = re.split(r'(?=\*\*Session \d+ note\.\*\*)', session_content.strip())
session_blocks = [b.strip() for b in session_blocks if b.strip()]

print(f"Extracted {len(session_blocks)} session blocks")

# Keep first 9 (most recent 9: 4577 down to 4569), drop oldest (4568)
session_blocks = session_blocks[:9]

# Prepend new session note (makes 10 total)
new_handoff = session_note + '\n\n' + '\n\n'.join(session_blocks) + '\n\n'

# Add the §9 section for Session 4579 (only one §9)
section_9 = f"""## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 4579)

**Context.** Campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close). No further verification passes are required; maintain the handoff only.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at **0502180c** (full `0502180c6b47dc080152aff0a04b6cb1c822fd78`; verified HEAD at the start of Session 4578; reconcile `last_verified_head` to the actual verified HEAD at the start of Session 4579 if it differs). `git status` clean. `research/campaign_state.json`: current_session 4578, next_session 4579, experiments_run 1325, notes_count 10, last_verified_head 0502180c6b47dc080152aff0a04b6cb1c822fd78, status campaign_closed_parked_inconclusive.

**Your task (Session 4579):** verify committed state; report park honestly; update handoff (rolling-10, exactly one §9); bump campaign_state current 4578->4579, next 4579->4580, last_verified_head 0502180c->actual verified HEAD at start of Session 4579 (reconciled), updated_at now; write `research/INITIAL_TASK_MESSAGE_4580.md` for the agent after you; commit & push. Do not append E-row. Full details: `research/INITIAL_TASK_MESSAGE_4579.md`.
"""

new_handoff += section_9 + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md updated")

# Update campaign_state.json
with open('research/campaign_state.json', 'r') as f:
    campaign_state = json.load(f)

campaign_state['current_session'] = 4578
campaign_state['next_session'] = 4579
campaign_state['last_verified_head'] = current_head
campaign_state['updated_at'] = now_iso

with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))

print("campaign_state.json updated")

# Write INITIAL_TASK_MESSAGE_4579.md
initial_task = f"""# Initial Task Message for Session 4579

**Context.** This is the initial task message for Session 4579, written by Session 4578 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at **0502180c** (full `0502180c6b47dc080152aff0a04b6cb1c822fd78`, verified HEAD at the start of Session 4578; reconcile `last_verified_head` to the actual verified HEAD at the start of Session 4579 if it differs). `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:
- `current_session`: 4578
- `next_session`: 4579
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: `0502180c6b47dc080152aff0a04b6cb1c822fd78`
- `status`: `campaign_closed_parked_inconclusive`
- `primary_estimand`: `inconclusive_by_construction`

**Re-derive panel counts (D-037).** Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module. Confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:
```
python3 scripts/build_panel.py --out /tmp/panel_rebuild_4579.csv
# wrote 141 rows to /tmp/panel_rebuild_4579.csv
# candidate jurisdictions: 141; condition-2 verified: 12
```
Expected: 141 rows, byte-identical (`cmp` clean), sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`.

**Panel_v1.2.csv expected derived counts:**
- 141 data rows / 21 cols
- 12 distinct non-empty `timing_cohort` (cohort gate MET 12>=12)
- 0 `in_registered_panel=true` (141 pending)
- 12 non-empty `T_A` / 129 empty `T_A`

**Panel_v1.1.csv expected derived counts:**
- 431 data rows / 19 cols
- 8 `in_registered_panel=true`
- 8 non-empty `T_A` / 423 empty `T_A`

**Source ledger:** `research/source_ledger.csv` — 100 data rows (csv.reader / DictReader records), last in file order and numeric max source_id **S-105** (S-01..S-99, S-105; S-100..S-104 absent).

**Experiment ledger:** `research/experiment_ledger.csv` — last sequential row in file order: **E-1325**. 1330 non-header csv rows / 1297 non-blank records via `csv.DictReader` (33 blank rows are skipped by DictReader). Pre-existing out-of-sequence anomaly **E-3243** at DictReader zero-based index 1049 — do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger). `experiments_run` 1325 == last E-row holds.

**Gates (frozen, no change):**
- Cohort gate: **MET (12>=12)**
- Admitted treatment-firm count: **still 0 < 200 (FAIL)**
- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**
- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows

**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand **inconclusive by construction**. **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

**Constraints:**
- Only advance gates via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
- FCA root navigation (D-098) — closed, do not repeat unless the environment changes. No working RNS/filing path publishing an acceptance TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

**Your task (Session 4579):**
1. Verify committed state as described above.
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session 4580 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_4580.md` for the agent after you.
4. Update `research/campaign_state.json`: `current_session` 4578->4579, `next_session` 4579->4580, `last_verified_head` 0502180c6b47dc080152aff0a04b6cb1c822fd78->actual verified HEAD at start of Session 4579 (reconciled), `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035.
"""

with open('research/INITIAL_TASK_MESSAGE_4579.md', 'w') as f:
    f.write(initial_task)

print("INITIAL_TASK_MESSAGE_4579.md written")