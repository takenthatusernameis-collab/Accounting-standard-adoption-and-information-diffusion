#!/usr/bin/env python3
import json
from datetime import datetime, timezone

with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

session_note = (
    "**Session 3787 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, "
    "D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, "
    "line 2663; D-151 at line 2646). No further verification passes; no action required. "
    "Acknowledged prior task (read HANDOFF/campaign_state and confirm closed status; prior task "
    "read from durable handoff per standing instruction -- INITIAL_TASK_MESSAGE_3787.md). "
    "Re-derived committed state from files (D-037): `git fetch origin main` shows "
    "origin/main == HEAD == local at **91979d1724f2051e739218f99cc9bad6870106b0**; working tree clean. "
    "Delta since the stale last_verified_head (`git diff --name-only "
    "1cc90362a7fd3633a958bb7dd1dfe70250f573f9 91979d1724f2051e739218f99cc9bad6870106b0`) "
    "is limited to handoff bookkeeping only: `research/HANDOFF.md`, "
    "`research/INITIAL_TASK_MESSAGE_3787.md`, `research/campaign_state.json`. "
    "`campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale "
    "1cc90362a7fd3633a958bb7dd1dfe70250f573f9 to **91979d1724f2051e739218f99cc9bad6870106b0**; "
    "`current_session` 3786->3787; `next_session` 3787->3788; `experiments_run` unchanged **1325** "
    "(== last ledger run_id E-1325; campaign closed, no new E-row appended); `notes_count` unchanged "
    "**10**; `updated_at` refreshed to **" + now + "**. Re-verified artifact digests directly this pass: "
    "`panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / "
    "141 rows / 21 cols / 12 distinct non-empty `timing_cohort` (39 non-empty cells) / "
    "0 `in_registered_panel=true` (141 pending) / 129 empty `T_A` / all 141 `filing_route` PENDING A2 "
    "verification of a filing route that publishes an acceptance TIMESTAMP (a date alone is insufficient; "
    "research/specification_v1.1.md section 1.1 condition j) / all 141 `price_venue_set` PENDING A1 "
    "(price vendors and their licensing are not yet authorised); `panel_v1.1.csv` sha256 "
    "`40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols / "
    "8 `in_registered_panel=true` / 423 empty `T_A`; `source_ledger.csv` sha256 "
    "`314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57` / 100 csv data records "
    "(101 csv records incl. header; 102 physical lines due to one embedded newline in quoted field S-73) / "
    "max `source_id` S-105; S-100..S-104 absent -- pre-existing, leave unchanged; "
    "`experiment_ledger.csv` last row E-1325. Gates unchanged: cohort MET (12>=12); "
    "admitted treatment-firm 0<200 FAIL."
)

# Split into lines and keep only the last 10 session blocks
lines = handoff_content.strip().split('\n')
session_blocks = []
current_block = []
for line in lines:
    if line.startswith('**Session '):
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

campaign_state['current_session'] = 3787
campaign_state['next_session'] = 3788
campaign_state['experiments_run'] = 1325
campaign_state['last_verified_head'] = '91979d1724f2051e739218f99cc9bad6870106b0'
campaign_state['notes_count'] = 10
campaign_state['updated_at'] = now
campaign_state['status'] = 'campaign_closed_parked_inconclusive'

with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))

print("campaign_state.json updated")

# Do NOT append to experiment_ledger.csv (campaign closed; no new verification pass)
print("experiment_ledger.csv NOT updated (campaign closed)")