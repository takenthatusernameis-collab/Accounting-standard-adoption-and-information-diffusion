#!/usr/bin/env python3
import json
import re
from datetime import datetime

# Read current HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

# Session 3778 note (new, with current HEAD)
session_note = """**Session 3778 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). No further verification passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm closed status; prior task read from durable handoff per standing instruction -- INITIAL_TASK_MESSAGE_3778.md). Re-derived committed state from files (D-037): `git fetch origin main` shows origin/main == HEAD == local at d39d66e5dd51ba78c344a3a7222eead45d4ab1ea; working tree clean. Delta since the stale last_verified_head (`git diff --name-only 6696e01a3c7c472a2a2ed9e1c92c304427010b00 d39d66e5dd51ba78c344a3a7222eead45d4ab1ea`) is limited to handoff bookkeeping only: `research/HANDOFF.md`, `research/INITIAL_TASK_MESSAGE_3779.md`, `research/campaign_state.json`. `campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale 6696e01a3c7c472a2a2ed9e1c92c304427010b00 to **d39d66e5dd51ba78c344a3a7222eead45d4ab1ea**; `current_session` unchanged at **3778**; `next_session` unchanged at **3779**; `experiments_run` unchanged **1325** (== last ledger run_id E-1325; campaign closed, no new E-row appended); `notes_count` unchanged **10**; `updated_at` refreshed to **2026-11-30T09:50:01Z**. Re-verified artifact digests directly this pass: `panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / 141 rows / 21 cols / 12 distinct non-empty `timing_cohort` / 0 `in_registered_panel=true` (141 pending) / 129 empty `T_A` / all 141 `filing_route` PENDING A2 verification of a filing route that publishes an acceptance TIMESTAMP (a date alone is insufficient; research/specification_v1.1.md section 1.1 condition j) / all 141 `price_venue_set` PENDING A1 (price vendors and their licensing are not yet authorised); `panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols / 8 `in_registered_panel=true` / 423 empty `T_A`; `source_ledger.csv` sha256 `314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57` / **100** csv data records (101 csv records incl. header; 102 physical lines due to one embedded newline in a quoted field, S-73). `experiment_ledger.csv` last row E-1325 (max valid run_id 1325; persistent duplicate anomaly E-3243 = typo of E-1037 from Session 3243 remains in the append-only ledger and is left unmodified). Gates unchanged: cohort MET (12>=12); admitted treatment-firm 0<200 FAIL."""

# Split into session blocks
blocks = re.split(r'\n\n(?=\*\*Session )', handoff_content.strip())

# Keep last 9 blocks (the previous 9 sessions)
blocks = blocks[-9:]

# Prepend new session note
new_handoff = session_note + '\n\n' + '\n\n'.join(blocks) + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md updated")

# Update campaign_state.json
with open('research/campaign_state.json', 'r') as f:
    campaign_state = json.load(f)

campaign_state['last_verified_head'] = 'd39d66e5dd51ba78c344a3a7222eead45d4ab1ea'
campaign_state['updated_at'] = '2026-11-30T09:50:01Z'
# current_session, next_session, experiments_run, notes_count remain unchanged

with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))

print("campaign_state.json updated")

# Write INITIAL_TASK_MESSAGE_3779.md
initial_task = """Read research/HANDOFF.md and research/campaign_state.json; confirm the campaign is closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). Verify origin/main == HEAD == local (D-037) and that the working tree is clean. No further verification passes are needed; no action is required beyond this verification pass. Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.

As session 3779, do the following and nothing more:
1. Prepend a "Session 3779 note" block to research/HANDOFF.md, keeping the last 10 session blocks total (i.e. retain the previous 9 and add yours).
2. Update research/campaign_state.json: current_session->3779, next_session->3780, last_verified_head->current HEAD (full 40-char sha), updated_at->now (UTC), experiments_run->1325, notes_count->10.
3. Do NOT append a row to research/experiment_ledger.csv (campaign closed; no new verification pass).
4. Write research/INITIAL_TASK_MESSAGE_3780.md with this same structure.

IMPORTANT conventions:
- Name the forward message INITIAL_TASK_MESSAGE_<next_session>.md (e.g. 3780), NOT the current session number. The authoritative current session is campaign_state.json `current_session`; the forward message is named for `current_session + 1` and its body uses that same number.
- Re-derive every cited count/range from the files rather than copying prior notes (D-037). Specifically: source_ledger.csv has 100 data records / 101 csv records incl. header / 102 physical lines (one embedded newline in quoted field S-73) -- do not copy any older "101 data records" figure.
- experiments_run is a monotonic counter equal to the last ledger run_id (E-1325); re-derive it from experiment_ledger.csv rather than copying the prior value. The last ledger row is E-1325; the persistent duplicate anomaly E-3243 (typo of E-1037 from Session 3243) remains in the append-only ledger and is left unmodified.
- Re-verify artifact sha256 digests directly (panel_v1.2.csv, panel_v1.1.csv, source_ledger.csv) and report them in the session note.
- Do not compute outcome-period returns, do not open PH-1, do not use paid sources."""

with open('research/INITIAL_TASK_MESSAGE_3779.md', 'w') as f:
    f.write(initial_task)

print("INITIAL_TASK_MESSAGE_3779.md written")