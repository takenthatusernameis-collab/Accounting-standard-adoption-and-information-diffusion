#!/usr/bin/env python3
import json
from datetime import datetime

# Read current HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

# Session 3800 note
session_note = """**Session 3800 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). No further verification passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm closed status; prior task read from durable handoff per standing instruction -- INITIAL_TASK_MESSAGE_3799.md). Re-derived committed state from files (D-037): `git fetch origin main` shows origin/main == HEAD == local at **0d8e068ec9e685961f9d17625dffe7d4a8d1cde9**; working tree clean. Delta since the stale last_verified_head (`git diff --name-only a5244ca4f6487cceefbf42b28c7dcf8ba5121d73 0d8e068ec9e685961f9d17625dffe7d4a8d1cde9`) is limited to handoff bookkeeping only: `research/HANDOFF.md`, `research/INITIAL_TASK_MESSAGE_3800.md`, `research/campaign_state.json`, `update_handoff_3799.py`. `campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale a5244ca4f6487cceefbf42b28c7dcf8ba5121d73 to **0d8e068ec9e685961f9d17625dffe7d4a8d1cde9**; `current_session` 3799->3800; `next_session` 3800->3801; `experiments_run` unchanged **1325** (== last ledger run_id E-1325; campaign closed, no new E-row appended); `notes_count` unchanged **10**; `updated_at` refreshed to **2026-11-30T14:56:07Z**. Re-verified artifact digests directly this pass: `panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / 141 rows / 21 cols / 12 distinct non-empty `timing_cohort` (39 non-empty cells) / 0 `in_registered_panel=true` (141 pending) / 129 empty `T_A` / all 141 `filing_route` PENDING A2 verification of a filing route that publishes an acceptance TIMESTAMP (a date alone is insufficient; research/specification_v1.1.md section 1.1 condition j) / all 141 `price_venue_set` PENDING A1 (price vendors and their licensing are not yet authorised); `panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols / 8 `in_registered_panel=true` / 423 empty `T_A`; `source_ledger.csv` 102 physical lines / 100 csv data records / max `source_id` S-105; S-100..S-104 absent -- pre-existing, leave unchanged; `experiment_ledger.csv` 1333 physical lines / 1322 csv records / max **E-1325** before this session (campaign closed; no new E-row appended; persistent duplicate anomaly E-1324 typo of E-1037 from Session 3243 left unmodified in append-only ledger)."""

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

campaign_state['current_session'] = 3800
campaign_state['next_session'] = 3801
campaign_state['experiments_run'] = 1325
campaign_state['last_verified_head'] = '0d8e068ec9e685961f9d17625dffe7d4a8d1cde9'
campaign_state['notes_count'] = 10
campaign_state['updated_at'] = '2026-11-30T14:56:07Z'
campaign_state['status'] = 'campaign_closed_parked_inconclusive'

with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))

print("campaign_state.json updated")

# NOTE: Do NOT append to experiment_ledger.csv (campaign closed; no new verification pass)
print("experiment_ledger.csv NOT updated (campaign closed)")

# Write INITIAL_TASK_MESSAGE_3801.md
initial_task_message = """Read research/HANDOFF.md and research/campaign_state.json; confirm the campaign is closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). Verify origin/main == HEAD == local (D-037) and that the working tree is clean. No further verification passes are needed; no action is required beyond this verification pass. Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.

As session 3801, do the following and nothing more:
1. Prepend a "Session 3801 note" block to research/HANDOFF.md, keeping the last 10 session blocks total (i.e. retain the previous 9 and add yours).
2. Update research/campaign_state.json: current_session->3801, next_session->3802, last_verified_head->current HEAD (full 40-char sha), updated_at->now (UTC), experiments_run->1325, notes_count->10.
3. Do NOT append a row to research/experiment_ledger.csv (campaign closed; no new verification pass).
4. Write research/INITIAL_TASK_MESSAGE_3802.md with this same structure.

IMPORTANT conventions:
- Name the forward message INITIAL_TASK_MESSAGE_<next_session>.md (e.g. 3802), NOT the current session number. The authoritative current session is campaign_state.json `current_session`; the forward message is named for `current_session + 1`, and its body uses that same number (the body "As session <n>" equals the filename number, i.e. the session that will READ the message -- do not let the body number lag the filename by one).
- Re-derive every cited count/range from the files rather than copying prior notes (D-037). Specifically: source_ledger.csv has 100 data records / 101 csv records incl. header / 102 physical lines (one embedded newline in quoted field S-73) -- do not copy any older "101 data records" figure.
- experiments_run is a monotonic counter equal to the last ledger run_id (E-1325); re-derive it from experiment_ledger.csv rather than copying the prior value. The last ledger row is E-1325; the persistent duplicate anomaly E-1324 (typo of E-1037 from Session 3243) remains in the append-only ledger and is left unmodified.
- Re-verify artifact sha256 digests directly (panel_v1.2.csv, panel_v1.1.csv, source_ledger.csv) and report them in the session note.
- HANDOFF.md session notes are single physical lines beginning with `**Session <n> note.**`; when trimming to 10 blocks, drop the OLDEST (last) block and keep the newest (first) -- do not drop the newly prepended note.
- Do not compute outcome-period returns, do not open PH-1, do not use paid sources."""

with open('research/INITIAL_TASK_MESSAGE_3801.md', 'w') as f:
    f.write(initial_task_message)

print("INITIAL_TASK_MESSAGE_3801.md written")