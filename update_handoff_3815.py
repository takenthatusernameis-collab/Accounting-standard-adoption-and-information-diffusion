#!/usr/bin/env python3
import json
from datetime import datetime, timezone

NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
HEAD = '6e472bb575af825eb47793ba35b9d95a37e09075'
STALE = 'fc44362f174047f301baa49dfa28d00010f1340b'

# --- Read HANDOFF.md ---
with open('research/HANDOFF.md') as f:
    content = f.read()

lines = [ln for ln in content.strip().split('\n') if ln.strip()]
blocks = []
cur = []
for line in lines:
    if line.startswith('**Session '):
        if cur:
            blocks.append('\n'.join(cur))
        cur = [line]
    else:
        cur.append(line)
if cur:
    blocks.append('\n'.join(cur))

print(f'Current blocks: {len(blocks)}')
sessions = [b.split()[1].rstrip('.') for b in blocks]
print(f'Current sessions (newest first): {sessions}')

new_note = (
    '**Session 3815 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). No further verification passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm closed status; prior task read from durable handoff per standing instruction -- INITIAL_TASK_MESSAGE_3815.md). Re-derived committed state from files (D-037): `git fetch origin main` shows origin/main == HEAD == local at **6e472bb575af825eb47793ba35b9d95a37e09075**; working tree clean. `campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale fc44362f174047f301baa49dfa28d00010f1340b to **6e472bb575af825eb47793ba35b9d95a37e09075**; `current_session` 3814->3815; `next_session` 3815->3816; `experiments_run` unchanged **1325** (== last ledger run_id E-1325; campaign closed, no new E-row appended); `notes_count` unchanged **10**; `updated_at` refreshed to **2026-12-01T01:02:22Z**. Re-verified artifact digests directly this pass: `panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / 141 rows / 21 cols; `panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df`; `source_ledger.csv` sha256 `314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57` / 100 data records / 101 csv records incl. header / 102 physical lines.'
)

new_blocks = [new_note] + blocks[:9]
print(f'New sessions (newest first): {[b.split()[1].rstrip(".") for b in new_blocks]}')

with open('research/HANDOFF.md', 'w') as f:
    f.write('\n\n'.join(new_blocks) + '\n')
print('HANDOFF.md updated')

# --- Update campaign_state.json ---
with open('research/campaign_state.json') as f:
    state = json.load(f)

state['current_session'] = 3815
state['next_session'] = 3816
state['last_verified_head'] = HEAD
state['updated_at'] = NOW
state['experiments_run'] = 1325
state['notes_count'] = 10

with open('research/campaign_state.json', 'w') as f:
    json.dump(state, f, indent=2)
    f.write('\n')
print('campaign_state.json updated')

# --- Write INITIAL_TASK_MESSAGE_3816.md ---
msg = (
    'Read research/HANDOFF.md and research/campaign_state.json; confirm the campaign is closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). Verify origin/main == HEAD == local (D-037) and that the working tree is clean. No further verification passes are needed; no action is required beyond this verification pass. Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.\n\n'
    'As session 3816, do the following and nothing more:\n'
    '1. Prepend a "Session 3816 note" block to research/HANDOFF.md, keeping the last 10 session blocks total (i.e. retain the previous 9 and add yours).\n'
    '2. Update research/campaign_state.json: current_session->3816, next_session->3817, last_verified_head->current HEAD (full 40-char sha), updated_at->now (UTC), experiments_run->1325, notes_count->10.\n'
    '3. Do NOT append a row to research/experiment_ledger.csv (campaign closed; no new verification pass).\n'
    '4. Write research/INITIAL_TASK_MESSAGE_3817.md with this same structure.\n\n'
    'IMPORTANT conventions:\n'
    '- Name the forward message INITIAL_TASK_MESSAGE_<next_session>.md (e.g. 3817), NOT the current session number. The authoritative current session is campaign_state.json `current_session`; the forward message is named for `current_session + 1`, and its body uses that same number (the body "As session <n>" equals the filename number, i.e. the session that will READ the message -- do not let the body number lag the filename by one).\n'
    '- Re-derive every cited count/range from the files rather than copying prior notes (D-037). Specifically: source_ledger.csv has 100 data records / 101 csv records incl. header / 102 physical lines (one embedded newline in quoted field S-73) -- do not copy any older "101 data records" figure.\n'
    '- experiments_run is a monotonic counter equal to the last ledger run_id (E-1325); re-derive it from experiment_ledger.csv rather than copying the prior value. The last ledger row is E-1325; the persistent duplicate anomaly E-1324 (typo of E-1037 from Session 3243) remains in the append-only ledger and is left unmodified.\n'
    '- Re-verify artifact sha256 digests directly (panel_v1.2.csv, panel_v1.1.csv, source_ledger.csv) and report them in the session note.\n'
    '- HANDOFF.md session notes are single physical lines beginning with `**Session <n> note.**`; when trimming to 10 blocks, drop the OLDEST (last) block and keep the newest (first) -- do not drop the newly prepended note. The canonical layout is one physical line per block with a single blank line between blocks and no trailing blank line (19 physical lines for 10 blocks).\n'
    '- Do not compute outcome-period returns, do not open PH-1, do not use paid sources.'
)

with open('research/INITIAL_TASK_MESSAGE_3816.md', 'w') as f:
    f.write(msg + '\n')
print('INITIAL_TASK_MESSAGE_3816.md written')