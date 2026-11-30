#!/usr/bin/env python3
import json
from datetime import datetime, timezone

NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
HEAD = 'cfc9e2b858c038169b71e2b8ba4af6dd8bbc1da1'
STALE = '95e78cdcc45bfc24fea4d473f1bdbd4185219faf'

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
    '**Session 3797 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). No further verification passes; no action required. '
    'Acknowledged prior task (read HANDOFF/campaign_state and confirm closed status; prior task read from durable handoff per standing instruction -- INITIAL_TASK_MESSAGE_3796.md; the INITIAL_TASK_MESSAGE_3797.md forward message was absent at session start, so this pass proceeded from HANDOFF.md + campaign_state.json). '
    f'Re-derived committed state from files (D-037): `git fetch origin main` shows origin/main == HEAD == local at **{HEAD}**; working tree clean. '
    f'Delta since the stale last_verified_head (`git diff --name-only {STALE} {HEAD}`) is limited to handoff bookkeeping only: `research/HANDOFF.md`, `research/campaign_state.json`. '
    f'`campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale {STALE} to **{HEAD}**; `current_session` 3796->3797; `next_session` 3797->3798; `experiments_run` unchanged **1325** (== last ledger run_id E-1325; campaign closed, no new E-row appended); `notes_count` unchanged **10**; `updated_at` refreshed to **{NOW}**. '
    'Re-verified artifact digests directly this pass: `panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / 141 rows / 21 cols / 12 distinct non-empty `timing_cohort` (39 non-empty cells) / 0 `in_registered_panel=true` (141 pending) / 129 empty `T_A` / all 141 `filing_route` PENDING A2 verification of a filing route that publishes an acceptance TIMESTAMP (a date alone is insufficient; research/specification_v1.1.md section 1.1 condition j) / all 141 `price_venue_set` PENDING A1 (price vendors and their licensing are not yet authorised); '
    '`panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols / 8 `in_registered_panel=true` / 423 empty `T_A`; '
    '`source_ledger.csv` sha256 `314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57` / 100 data records / 101 csv records incl. header / 102 physical lines (one embedded newline in quoted field S-73).'
)

new_blocks = [new_note] + blocks[:9]
print(f'New sessions (newest first): {[b.split()[1].rstrip(".") for b in new_blocks]}')

with open('research/HANDOFF.md', 'w') as f:
    f.write('\n\n'.join(new_blocks) + '\n')
print('HANDOFF.md updated')

# --- Update campaign_state.json ---
with open('research/campaign_state.json') as f:
    state = json.load(f)

state['current_session'] = 3797
state['next_session'] = 3798
state['last_verified_head'] = HEAD
state['updated_at'] = NOW
state['experiments_run'] = 1325
state['notes_count'] = 10

with open('research/campaign_state.json', 'w') as f:
    json.dump(state, f, indent=2)
    f.write('\n')
print('campaign_state.json updated')

# --- Write INITIAL_TASK_MESSAGE_3798.md ---
msg = (
    'Read research/HANDOFF.md and research/campaign_state.json; confirm the campaign is closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). Verify origin/main == HEAD == local (D-037) and that the working tree is clean. No further verification passes are needed; no action is required beyond this verification pass. Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.\n\n'
    'As session 3798, do the following and nothing more:\n'
    '1. Prepend a "Session 3798 note" block to research/HANDOFF.md, keeping the last 10 session blocks total (i.e. retain the previous 9 and add yours).\n'
    '2. Update research/campaign_state.json: current_session->3798, next_session->3799, last_verified_head->current HEAD (full 40-char sha), updated_at->now (UTC), experiments_run->1325, notes_count->10.\n'
    '3. Do NOT append a row to research/experiment_ledger.csv (campaign closed; no new verification pass).\n'
    '4. Write research/INITIAL_TASK_MESSAGE_3799.md with this same structure.\n\n'
    'IMPORTANT conventions:\n'
    '- Name the forward message INITIAL_TASK_MESSAGE_<next_session>.md (e.g. 3799), NOT the current session number. The authoritative current session is campaign_state.json `current_session`; the forward message is named for `current_session + 1`, and its body uses that same number (the body "As session <n>" equals the filename number, i.e. the session that will READ the message -- do not let the body number lag the filename by one).\n'
    '- Re-derive every cited count/range from the files rather than copying prior notes (D-037). Specifically: source_ledger.csv has 100 data records / 101 csv records incl. header / 102 physical lines (one embedded newline in quoted field S-73) -- do not copy any older "101 data records" figure.\n'
    '- experiments_run is a monotonic counter equal to the last ledger run_id (E-1325); re-derive it from experiment_ledger.csv rather than copying the prior value. The last ledger row is E-1325; the persistent duplicate anomaly E-1324 (typo of E-1037 from Session 3243) remains in the append-only ledger and is left unmodified.\n'
    '- Re-verify artifact sha256 digests directly (panel_v1.2.csv, panel_v1.1.csv, source_ledger.csv) and report them in the session note.\n'
    '- HANDOFF.md session notes are single physical lines beginning with `**Session <n> note.**`; when trimming to 10 blocks, drop the OLDEST (last) block and keep the newest (first) -- do not drop the newly prepended note.\n'
    '- Do not compute outcome-period returns, do not open PH-1, do not use paid sources.'
)

with open('research/INITIAL_TASK_MESSAGE_3798.md', 'w') as f:
    f.write(msg + '\n')
print('INITIAL_TASK_MESSAGE_3798.md written')