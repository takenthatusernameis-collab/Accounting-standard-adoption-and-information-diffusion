#!/usr/bin/env python3
import json
from datetime import datetime

# Read current HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

# Session 4328 note
session_note = """**Session 4328 note.** Read prior task (§9, Session 4327 -> written for Session 4328; `research/INITIAL_TASK_MESSAGE_4327.md`) and completed cycle. `git fetch origin main` shows origin/main == HEAD == local at **65d681ce7781beb93fe11e8966fbe9731ac68675**; `git status` clean. `research/campaign_state.json` parsed with `json.load`; `last_verified_head` updated from stale **da324d4cf4da15c3802e406c04232b74f8219a8d** to **65d681ce7781beb93fe11e8966fbe9731ac68675**; `current_session` 4327->4328; `next_session` 4328->4329; `experiments_run` unchanged **1325**; `notes_count` **10**; `updated_at` refreshed to 2026-12-09T05:41:05Z. Re-derived committed state from files (D-037): `panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / **141** data rows / **21** cols / **12** distinct non-empty `timing_cohort` (cohort gate MET 12>=12) / **0** `in_registered_panel=true` (141 pending) / **12** non-empty `T_A` / **129** empty `T_A`; byte-identical rebuild via `scripts/build_panel.py`. `panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / **431** data rows / **19** cols / **8** `in_registered_panel=true` / **423** empty `T_A`. `source_ledger.csv` **100** data rows, max source_id **S-105**. `experiment_ledger.csv` **1298** non-blank data rows (via `csv.reader`), last sequential row **E-1325**; pre-existing out-of-sequence `E-3243` anomaly at index 1021 left unmodified (append-only ledger). Gates unchanged: cohort gate **MET (12>=12)**; admitted treatment-firm count **still 0 < 200 (FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**. Campaign remains **CLOSED/PARKED/INCONCLUSIVE**; no E-row appended."""

# Split into lines and keep only the last 9 session blocks (we'll add the new one to make 10)
lines = handoff_content.strip().split('\n')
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

# Keep last 9 (we'll add the new one to make 10)
session_blocks = session_blocks[-9:]

# Prepend new session note
new_handoff = session_note + '\n\n' + '\n\n'.join(session_blocks) + '\n\n'

# Add the §9 section for Session 4329
section_9 = """## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 4329)

**Context.** Campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE**. No further verification passes required; maintain the handoff only.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at **65d681ce7781beb93fe11e8966fbe9731ac68675**. `git status` clean. `research/campaign_state.json`: current_session 4328, next_session 4329, experiments_run 1325, notes_count 10, last_verified_head 65d681ce7781beb93fe11e8966fbe9731ac68675, status campaign_closed_parked_inconclusive.

**Re-derive panel counts (D-037).** `panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`, 141 rows, byte-identical rebuild via `scripts/build_panel.py`. `panel_v1.1.csv` 431 rows. source_ledger 100 rows, max S-105. experiment_ledger 1298 rows, last E-1325 (E-3243 anomaly untouched).

**Your task (Session 4329):** verify committed state; report park honestly; update handoff (rolling-10); bump campaign_state current 4328->4329, next 4329->4330, last_verified_head 65d681ce7781beb93fe11e8966fbe9731ac68675, updated_at now; write INITIAL_TASK_MESSAGE_4329.md; commit & push. Do not append E-row."""

new_handoff += section_9 + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md updated")

# Update campaign_state.json
with open('research/campaign_state.json', 'r') as f:
    campaign_state = json.load(f)

campaign_state['current_session'] = 4328
campaign_state['next_session'] = 4329
campaign_state['last_verified_head'] = '65d681ce7781beb93fe11e8966fbe9731ac68675'
campaign_state['updated_at'] = '2026-12-09T05:41:05Z'

with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))

print("campaign_state.json updated")

# Write INITIAL_TASK_MESSAGE_4328.md
initial_task = """# Initial Task Message for Session 4328

**Context.** This is the initial task message for Session 4328, written by Session 4327 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at **da324d4cf4da15c3802e406c04232b74f8219a8d**. `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:
- `current_session`: 4327
- `next_session`: 4328
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: `da324d4cf4da15c3802e406c04232b74f8219a8d`
- `status`: `campaign_closed_parked_inconclusive`
- `primary_estimand`: `inconclusive_by_construction`

**Re-derive panel counts (D-037).** Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module. Confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:
```bash
python3 scripts/build_panel.py --out /tmp/panel_rebuild_4328.csv
cmp /tmp/panel_rebuild_4328.csv research/panel_v1.2.csv
```
Expected: 141 rows, byte-identical, sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`.

**Panel_v1.2.csv expected derived counts:**
- 141 data rows / 21 cols
- 12 distinct non-empty `timing_cohort` (cohort gate MET 12>=12)
- 0 `in_registered_panel=true` (141 pending)
- 12 non-empty `T_A` / 129 empty `T_A`

**Panel_v1.1.csv expected derived counts:**
- 431 data rows / 19 cols
- 8 `in_registered_panel=true`
- 423 empty `T_A`

**Source ledger:** `research/source_ledger.csv` — 100 data rows, max source_id **S-105**.

**Experiment ledger:** `research/experiment_ledger.csv` — 1298 non-blank data rows (via `csv.reader`, not `DictReader` — embedded newlines in quoted fields). Last sequential row in file order: **E-1325**. Pre-existing out-of-sequence anomaly **E-3243** at index 1021 — do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger). `experiments_run` 1325 == last E-row holds.

**Gates (frozen, no change):**
- Cohort gate: **MET (12>=12)**
- Admitted treatment-firm count: **still 0 < 200 (FAIL)**
- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**
- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows

**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand **inconclusive by construction**. **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

**Constraints:**
- Only advance gates via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
- FCA root navigation (D-098) — closed, do not repeat unless the environment changes. No working RNS/filing path publishing an acceptance TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

**Your task (Session 4328):**
1. Verify committed state as described above.
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session 4329, write `research/INITIAL_TASK_MESSAGE_4328.md`.
4. Update `research/campaign_state.json`: `current_session` 4327->4328, `next_session` 4328->4329, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035."""

with open('research/INITIAL_TASK_MESSAGE_4328.md', 'w') as f:
    f.write(initial_task)

print("INITIAL_TASK_MESSAGE_4328.md written")
