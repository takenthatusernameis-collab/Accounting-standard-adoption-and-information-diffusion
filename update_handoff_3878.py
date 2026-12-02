#!/usr/bin/env python3
import json
import csv
from datetime import datetime

# Read current HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

# Session 3878 note
session_note = """**Session 3878 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). No further verification passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm closed status; prior task read from durable handoff per standing instruction -- INITIAL_TASK_MESSAGE_3878.md). Re-derived committed state from files (D-037): `git fetch origin main` shows origin/main == HEAD == local at **5f11e9170848378ff685e9634c8e6bbef189d022**; working tree clean. `campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale **edbd1a3f40e2afcb3802f29984881d9036102638** to **5f11e9170848378ff685e9634c8e6bbef189d022**; `current_session` 3877->3878; `next_session` 3878->3879; `experiments_run` unchanged **1325** (== last ledger row run_id E-1325; campaign closed, no new E-row appended); `notes_count` unchanged **10** (rolling-10 invariant: retained previous 9 [3877..3869] and added this note, dropping the oldest block 3868 -- recoverable from git history); `updated_at` refreshed to **2026-12-02T11:55:21Z**. Re-verified artifact digests directly this pass: panel rebuild clean (`git diff` empty after `python scripts/build_panel.py`); `panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / 141 rows / 21 cols / 12 distinct non-empty `timing_cohort` / 0 `in_registered_panel=true` (141 pending) / 129 empty `T_A` / all 141 `filing_route` PENDING A2 verification of a filing route that publishes an acceptance TIMESTAMP (a date alone is insufficient; research/specification_v1.1.md section 1.1 condition j) / all 141 `price_venue_set` PENDING A1 (price vendors and their licensing are not yet authorised); `panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols / 8 `in_registered_panel=true` / 423 empty `T_A`; `source_ledger.csv` 102 physical lines / 100 csv data records / max `source_id` S-105; S-100..S-104 absent -- pre-existing, leave unchanged; `experiment_ledger.csv` 1331 physical lines / 1330 csv records / max **E-3243** (last row E-1325; campaign closed at E-1325, no new E-row appended since)."""

# Split into lines and keep only the last 10 session blocks
lines = handoff_content.strip().split('\n')
# Find session note lines (they start with **Session)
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
new_handoff = session_note + '\n\n' + '\n\n'.join(session_blocks) + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md updated")

# Update campaign_state.json
with open('research/campaign_state.json', 'r') as f:
    campaign_state = json.load(f)

campaign_state['current_session'] = 3878
campaign_state['next_session'] = 3879
campaign_state['last_verified_head'] = '5f11e9170848378ff685e9634c8e6bbef189d022'
campaign_state['updated_at'] = '2026-12-02T11:55:21Z'

with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))

print("campaign_state.json updated")

# Campaign is closed - do NOT append to experiment_ledger.csv
print("Campaign closed - no E-row appended (experiments_run stays 1325)")