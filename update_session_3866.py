#!/usr/bin/env python3
import json
from datetime import datetime, timezone

NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
HEAD = 'db025d19987863aff16a3c834068f8d52ca9a0af'

# --- Read HANDOFF.md ---
with open('research/HANDOFF.md') as f:
    content = f.read()

# Split into blocks (separated by blank lines)
blocks = [b.strip() for b in content.strip().split('\n\n') if b.strip()]

# Extract session blocks (first 10 are session notes)
session_blocks = [b for b in blocks if b.startswith('**Session')]
print(f'Current session blocks: {len(session_blocks)}')
sessions = [b.split()[1].rstrip('.') for b in session_blocks]
print(f'Current sessions (newest first): {sessions}')

# Find the §9 section and everything after it
section9_idx = next(i for i, b in enumerate(blocks) if b.startswith('## §9'))
section9_and_after = blocks[section9_idx:]

new_note = (
    '**Session 3866 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). No further verification passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm closed status; prior task read from durable handoff per standing instruction -- INITIAL_TASK_MESSAGE_3866.md). Re-derived committed state from files (D-037): `git fetch origin main` shows origin/main == HEAD == local at **db025d19987863aff16a3c834068f8d52ca9a0af**; working tree clean. `campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale **54e8063494fc445fa059d9cdecf963640a9aede4** to **db025d19987863aff16a3c834068f8d52ca9a0af**; `current_session` 3865->3866; `next_session` 3866->3867; `experiments_run` unchanged **1325** (== last ledger run_id E-1325; campaign closed, no new E-row appended); `notes_count` unchanged **10** (rolling-10 invariant: retained previous 9 [3865..3857] and added this note, dropping the oldest block 3856 -- recoverable from git history); `updated_at` refreshed to **' + NOW + '**. Re-verified artifact digests directly this pass: panel rebuild clean (`git diff` empty); `panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / 141 rows / 21 cols / 12 distinct non-empty `timing_cohort` / 0 `in_registered_panel=true` (141 pending) / 129 empty `T_A` / all 141 `filing_route` PENDING A2 verification of a filing route that publishes an acceptance TIMESTAMP (a date alone is insufficient; research/specification_v1.1.md section 1.1 condition j) / all 141 `price_venue_set` PENDING A1 (price vendors and their licensing are not yet authorised); `panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols / 8 `in_registered_panel=true` / 423 empty `T_A`; `source_ledger.csv` sha256 `314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57` / 100 data records / 101 csv records incl. header / 102 physical lines (one embedded newline in quoted field S-73); `experiment_ledger.csv` last run_id E-1325.'
)

# Keep the newest 9 session blocks (3865..3857) and add the new one at the top
new_session_blocks = [new_note] + session_blocks[:9]
print(f'New sessions (newest first): {[b.split()[1].rstrip(".") for b in new_session_blocks]}')

# Reconstruct HANDOFF.md: new session blocks + §9 section (rewritten)
new_handoff = '\n\n'.join(new_session_blocks) + '\n\n' + '\n\n'.join(section9_and_after)

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff + '\n')
print('HANDOFF.md updated')

# --- Update campaign_state.json ---
with open('research/campaign_state.json') as f:
    state = json.load(f)

state['current_session'] = 3866
state['next_session'] = 3867
state['last_verified_head'] = HEAD
state['updated_at'] = NOW
state['experiments_run'] = 1325
state['notes_count'] = 10

with open('research/campaign_state.json', 'w') as f:
    json.dump(state, f, indent=2)
    f.write('\n')
print('campaign_state.json updated')

# --- Write INITIAL_TASK_MESSAGE_3867.md ---
msg = (
    'Read research/HANDOFF.md and research/campaign_state.json; confirm the campaign is closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). Verify origin/main == HEAD == local (D-037) and that the working tree is clean. No further verification passes are needed; no action is required beyond this verification pass. Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.\n\n'
    'As session 3867, do the following and nothing more:\n'
    '1. Prepend a "Session 3867 note" block to research/HANDOFF.md, keeping the last 10 session blocks total (i.e. retain the previous 9 and add yours).\n'
    '2. Update research/campaign_state.json: current_session->3867, next_session->3868, last_verified_head->current HEAD (full 40-char sha), updated_at->now (UTC), experiments_run->1325, notes_count->10.\n'
    '3. Do NOT append a row to research/experiment_ledger.csv (campaign closed; no new verification pass).\n'
    '4. Write research/INITIAL_TASK_MESSAGE_3868.md with this same structure.\n\n'
    'IMPORTANT conventions:\n'
    '- Name the forward message INITIAL_TASK_MESSAGE_<next_session>.md (e.g. 3868), NOT the current session number. The authoritative current session is campaign_state.json `current_session`; the forward message is named for `current_session + 1`, and its body uses that same number (the body "As session <n>" equals the filename number, i.e. the session that will READ the message -- do not let the body number lag the filename by one).\n'
    '- Re-derive every cited count/range from the files rather than copying prior notes (D-037). Specifically: source_ledger.csv has 100 data records / 101 csv records incl. header / 102 physical lines (one embedded newline in quoted field S-73) -- do not copy any older "101 data records" figure.\n'
    '- experiments_run is a monotonic counter equal to the last ledger run_id (E-1325); re-derive it from experiment_ledger.csv rather than copying the prior value. The last ledger row is E-1325; the persistent duplicate anomaly E-1324 (typo of E-1037 from Session 3243) remains in the append-only ledger and is left unmodified.\n'
    '- Re-verify artifact sha256 digests directly (panel_v1.2.csv, panel_v1.1.csv, source_ledger.csv) and report them in the session note.\n'
    '- HANDOFF.md session notes are single physical lines beginning with `**Session <n> note.**`; when trimming to 10 blocks, drop the OLDEST (last) block and keep the newest (first) -- do not drop the newly prepended note. The canonical layout is one physical line per block with a single blank line between blocks and no trailing blank line (19 physical lines for 10 blocks).\n'
    '- Do not compute outcome-period returns, do not open PH-1, do not use paid sources.'
)

with open('research/INITIAL_TASK_MESSAGE_3867.md', 'w') as f:
    f.write(msg + '\n')
print('INITIAL_TASK_MESSAGE_3867.md written')