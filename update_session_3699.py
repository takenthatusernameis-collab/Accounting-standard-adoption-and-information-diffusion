#!/usr/bin/env python3
import json
import csv
from datetime import datetime

# Current timestamp
timestamp = "2026-11-29T14:34:16Z"
current_head = "20eebe1f207bc2a94c1ede7b7ee8c98cd22e6a7e"
last_verified_head = "f3459c177aa1d1513bec87931f8249cd138288d7"

# Read current HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

# Session 3699 note
session_note = f"""**Session 3699 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)`). No further verification passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm closed status; prior task read from durable handoff per standing instruction -- INITIAL_TASK_MESSAGE_3699.md; reconciled stale last_verified_head {last_verified_head}->**{current_head}**). Re-derived committed state from files (D-037): `git fetch origin main` shows origin/main == HEAD == local at **{current_head}**; working tree clean. `campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale **{last_verified_head}** to **{current_head}**; `experiments_run` advanced **1294**->**1295** (== appended run_id E-1295; session N -> N-404). Re-verified artifact digests directly this pass: `panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / 141 rows / 21 cols / 12 distinct non-empty `timing_cohort` (39 non-empty cells) / 0 `in_registered_panel=true` (141 pending) / 129 empty `T_A` / 0 `filing_route`=PENDING A2 / 0 `price_venue_set`=PENDING A1; `panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols / 8 `in_registered_panel=true` / 423 empty `T_A`; `source_ledger.csv` sha256 `314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57` / **100** csv data records (101 csv records incl. header; 102 physical lines due to one embedded newline in a quoted field, S-73); `experiment_ledger.csv` last row E-1294 -> appended E-1295. Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window."""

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
new_handoff = session_note + '\n\n' + '\n\n'.join(session_blocks) + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md updated")

# Update campaign_state.json
with open('research/campaign_state.json', 'r') as f:
    campaign_state = json.load(f)

campaign_state['current_session'] = 3699
campaign_state['next_session'] = 3700
campaign_state['experiments_run'] = 1295
campaign_state['last_verified_head'] = current_head
campaign_state['notes_count'] = 10
campaign_state['updated_at'] = timestamp

with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))

print("campaign_state.json updated")

# Append to experiment_ledger.csv
e1295_row = f"E-1295,{timestamp},verification,Session 3699 verification pass (park unchanged; HEAD reconciled to {last_verified_head}->{current_head}; origin/main == HEAD == local; working tree clean),{current_head},v1.2,panel_v1.2.csv (141 rows),no gate advanced,none,primary estimand inconclusive by construction; PH-1 closed,verification only; no outcome-period returns computed or inspected\n"

with open('research/experiment_ledger.csv', 'r') as f:
    content = f.read()

# Ensure exactly one newline before append
content = content.rstrip('\n') + '\n' + e1295_row

with open('research/experiment_ledger.csv', 'w') as f:
    f.write(content)

print("experiment_ledger.csv updated (E-1295 appended)")

# Write INITIAL_TASK_MESSAGE_3700.md
initial_task = f"""Read research/HANDOFF.md and research/campaign_state.json; confirm campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section). Verify origin/main == HEAD == local (D-037) and working tree clean. No further verification passes; no action required. Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window. As session 3700: prepend a "Session 3700 note" block to research/HANDOFF.md (keep the last 10 session blocks total), update research/campaign_state.json (current_session->3700, next_session->3701, last_verified_head->current HEAD, updated_at, experiments_run->1296, notes_count->10), append an E-1296 verification row to research/experiment_ledger.csv, and write research/INITIAL_TASK_MESSAGE_3701.md with the same structure. IMPORTANT: name the forward message INITIAL_TASK_MESSAGE_<next_session>.md (e.g. 3701), NOT the current session number. When citing ledger counts/ranges, re-derive them from the files rather than copying prior notes (note: source_ledger.csv has 100 data records / 101 csv records incl. header / 102 physical lines due to an embedded newline in S-73 -- do not copy the older "101 data records" figure). experiments_run is a monotonic counter equal to the last ledger run_id (session N -> N-404): re-derive it from experiment_ledger.csv rather than copying the prior value."""

with open('research/INITIAL_TASK_MESSAGE_3700.md', 'w') as f:
    f.write(initial_task)

print("INITIAL_TASK_MESSAGE_3700.md written")