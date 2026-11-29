#!/usr/bin/env python3
import json
import csv
from datetime import datetime

# Read current HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

# Session 3710 note
session_note = """**Session 3710 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)`). No further verification passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm closed status; prior task read from durable handoff per standing instruction -- INITIAL_TASK_MESSAGE_3710.md; reconciled stale last_verified_head 35478eaf395c9adc94bffba3774fb3b8ee4f0e83->**3f4c08b4a5f7a5d6f168a1b16a4bfc58c9cc25c5**). Re-derived committed state from files (D-037): `git fetch origin main` shows origin/main == HEAD == local at **3f4c08b4a5f7a5d6f168a1b16a4bfc58c9cc25c5**; working tree clean. `campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale **35478eaf395c9adc94bffba3774fb3b8ee4f0e83** to **3f4c08b4a5f7a5d6f168a1b16a4bfc58c9cc25c5**; `experiments_run` advanced **1305**->**1306** (== appended run_id E-1306; session N -> N-404). Re-verified artifact digests directly this pass: `panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / 141 rows / 21 cols / 12 distinct non-empty `timing_cohort` (39 non-empty cells) / 0 `in_registered_panel=true` (141 pending) / 129 empty `T_A` / 141 long-form `filing_route` PENDING A2 / 141 long-form `price_venue_set` PENDING A1; `panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols / 8 `in_registered_panel=true` / 423 empty `T_A`; `source_ledger.csv` sha256 `314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57` / **100** csv data records (101 csv records incl. header; 102 physical lines due to one embedded newline in a quoted field, S-73); `experiment_ledger.csv` last row E-1305 -> appended E-1306. Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window."""

# Split into lines and keep only the last 10 session blocks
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

campaign_state['current_session'] = 3710
campaign_state['next_session'] = 3711
campaign_state['experiments_run'] = 1306
campaign_state['last_verified_head'] = '3f4c08b4a5f7a5d6f168a1b16a4bfc58c9cc25c5'
campaign_state['notes_count'] = 10
campaign_state['updated_at'] = '2026-11-29T18:52:05Z'
campaign_state['status'] = 'campaign_closed_parked_inconclusive'

with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))

print("campaign_state.json updated")

# Append to experiment_ledger.csv
e1306_row = 'E-1306,2026-11-29T18:52:05Z,verification,Session 3710 verification pass (park unchanged; HEAD reconciled to 35478eaf395c9adc94bffba3774fb3b8ee4f0e83->3f4c08b4a5f7a5d6f168a1b16a4bfc58c9cc25c5; origin/main == HEAD == local; working tree clean),3f4c08b4a5f7a5d6f168a1b16a4bfc58c9cc25c5,v1.2,panel_v1.2.csv (141 rows),no gate advanced,none,"primary estimand inconclusive by construction; PH-1 closed,verification only; no outcome-period returns computed or inspected"\n'

with open('research/experiment_ledger.csv', 'r') as f:
    content = f.read()

# Ensure exactly one newline before append
content = content.rstrip('\n') + '\n' + e1306_row

with open('research/experiment_ledger.csv', 'w') as f:
    f.write(content)

print("experiment_ledger.csv updated (E-1306 appended)")

# Write INITIAL_TASK_MESSAGE_3711.md
initial_task = """Read research/HANDOFF.md and research/campaign_state.json; confirm campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section). Verify origin/main == HEAD == local (D-037) and working tree clean. No further verification passes; no action required. Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window. As session 3711: prepend a "Session 3711 note" block to research/HANDOFF.md (keep the last 10 session blocks total), update research/campaign_state.json (current_session->3711, next_session->3712, last_verified_head->current HEAD, updated_at, experiments_run->1307, notes_count->10), append an E-1307 verification row to research/experiment_ledger.csv, and write research/INITIAL_TASK_MESSAGE_3712.md with the same structure. IMPORTANT: name the forward message INITIAL_TASK_MESSAGE_<next_session>.md (e.g. 3712), NOT the current session number. When citing ledger counts/ranges, re-derive them from the files rather than copying prior notes (note: source_ledger.csv has 100 data records / 101 csv records incl. header / 102 physical lines due to an embedded newline in S-73 -- do not copy the older "101 data records" figure). experiments_run is a monotonic counter equal to the last ledger run_id (session N -> N-404): re-derive it from experiment_ledger.csv rather than copying the prior value."""

with open('research/INITIAL_TASK_MESSAGE_3711.md', 'w') as f:
    f.write(initial_task)

print("INITIAL_TASK_MESSAGE_3711.md written")