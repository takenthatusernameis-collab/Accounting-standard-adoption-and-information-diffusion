import json
import re
from datetime import datetime, timezone

# Current state
session = 4810
next_session = 4811
exp = 1325
old_head = '53a0d0c2'
new_head = '06886678'
full_new = '06886678e1fe8cea00c8ecf22843006e0f0bf131'
ts = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

# Read current handoff
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

# Split at §9 marker
sec9_marker = '## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT'
idx = handoff_content.find(sec9_marker)
if idx == -1:
    raise SystemExit('§9 marker not found in HANDOFF.md')
before_sec9 = handoff_content[:idx].rstrip()

# Parse session blocks from before §9
lines = before_sec9.split('\n')
session_blocks = []
current_block = []
for line in lines:
    if line.startswith('**Session '):
        if current_block:
            session_blocks.append(current_block)
        current_block = [line]
    else:
        if current_block:
            current_block.append(line)
if current_block:
    session_blocks.append(current_block)

existing_ids = []
for blk in session_blocks:
    m = re.match(r'\*\*Session (\d+) note', blk[0])
    existing_ids.append(m.group(1) if m else '?')
print("existing session blocks (oldest->newest):", existing_ids[::-1])
print("existing count:", len(session_blocks))


def clean(block_lines):
    text = '\n'.join(block_lines).strip('\n')
    return text


# Create new session note using concatenation to avoid f-string issues
s = str(session)
sp1 = str(session - 1)
sn = str(next_session)
s10 = str(session - 10)
session_note = (
    '**Session ' + s + ' note.** Verified committed state. `git fetch origin main` shows origin/main == HEAD == local at **' + new_head + '** (full `' + full_new + '`; the Session 4809 handoff-update commit, which contains the Session 4809 note; verified HEAD at the start of Session ' + s + '; reconciled `last_verified_head` ' + old_head + '->**' + new_head + '**). `git status` clean. `research/campaign_state.json` parsed with `json.load`; `current_session` ' + sp1 + '->' + s + '; `next_session` ' + s + '->' + sn + '; `last_verified_head` reconciled ' + old_head + '->**' + new_head + '**; `updated_at` refreshed to ' + ts + '. Gates unchanged; panel/ledger counts re-derived unchanged (panel_v1.2 141 rows/21 cols, 12 distinct non-empty timing_cohort values, 39 of 141 rows have non-empty timing_cohort (cohort gate MET 12>=12 per D-037), 0 `in_registered_panel=true` (141 pending), 12 non-empty `T_A`/129 empty `T_A`, sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` and byte-identical rebuild via `scripts/build_panel.py` to /tmp/panel_rebuild_' + s + '.csv; panel_v1.1 431 rows/19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A`/423 empty `T_A`; source ledger 100 data records last S-105 (S-01..S-99, S-105; S-100..S-104 absent; S-01..S-99 all present); experiment ledger 1330 non-header csv rows / 1297 non-blank DictReader records last sequential row in file order E-1325 with pre-existing E-3243 anomaly at DictReader zero-based index 1020 (the corresponding csv.reader non-header index is 1050) intact, and pre-existing duplicate E-1324 rows at DictReader indices 1293-1295 (three rows, all run_id E-1324) before E-1325 at index 1296 intact). Campaign remains **CLOSED/PARKED/INCONCLUSIVE**. Rolling-10: prepended this note and dropped Session ' + s10 + ' (blocks now ' + s + ', ' + str(session-1) + ', ' + str(session-2) + ', ' + str(session-3) + ', ' + str(session-4) + ', ' + str(session-5) + ', ' + str(session-6) + ', ' + str(session-7) + ', ' + str(session-8) + ', ' + str(session-9) + '); exactly one §9 (now for Session ' + sn + '); no E-row appended. `campaign_state.json`: `current_session` ' + sp1 + ' -> **' + s + '**; `next_session` ' + s + ' -> **' + sn + '**; `experiments_run` ' + str(exp) + '; `notes_count` 10; `last_verified_head` reconciled to ' + new_head + '; `updated_at` refreshed to ' + ts + '; status `campaign_closed_parked_inconclusive`. No campaign code changed. Gates unchanged. Campaign remains CLOSED/PARKED/INCONCLUSIVE.'
)

new_block_lines = session_note.split('\n')
session_blocks = [new_block_lines] + session_blocks
session_blocks = session_blocks[:10]
kept = []
for blk in session_blocks:
    m = re.match(r'\*\*Session (\d+) note', blk[0])
    kept.append(m.group(1) if m else '?')
print("kept session blocks (newest->oldest):", kept)

# Build new handoff with session blocks + new §9
session_blocks_text = '\n\n'.join(clean(blk) for blk in session_blocks) + '\n\n'

# Build §9
sec9 = (
    '## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session ' + sn + ')\n\n'
    '**Context.** This is the initial task message for Session ' + sn + ', written by Session ' + s + ' as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). No further verification passes are required; no action is required beyond maintaining the handoff.\n\n'
    '**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the Session ' + s + ' handoff-update commit (the commit this session creates, which includes this §9). At the start of Session ' + s + ', HEAD was **' + new_head + '** (the Session 4809 handoff-update commit; the preceding handoff-update commit was 53a0d0c2). Reconcile `last_verified_head` to the actual verified HEAD at the start of Session ' + sn + ', which should be the Session ' + s + ' handoff-update commit, if it differs. `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:\n'
    '- `current_session`: ' + s + '\n'
    '- `next_session`: ' + sn + '\n'
    '- `experiments_run`: ' + str(exp) + '\n'
    '- `notes_count`: 10\n'
    '- `last_verified_head`: `' + new_head + '` (reconcile to actual verified HEAD at start of Session ' + sn + ' if it differs)\n'
    '- `status`: `campaign_closed_parked_inconclusive`\n'
    '- `primary_estimand`: `inconclusive_by_construction`\n\n'
    '**Re-derive panel counts (D-037).** Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:\n\n'
    '```\n'
    'python3 scripts/build_panel.py --out /tmp/panel_rebuild_' + sn + '.csv\n'
    '# wrote 141 rows to /tmp/panel_rebuild_' + sn + '.csv\n'
    '# candidate jurisdictions: 141; condition-2 verified: 12\n'
    '```\n\n'
    'Expected: 141 rows, byte-identical (`cmp` clean), sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`.\n\n'
    '**Panel_v1.2.csv expected derived counts:**\n'
    '- 141 data rows / 21 cols\n'
    '- 12 distinct non-empty `timing_cohort` values; 39 of 141 rows have non-empty timing_cohort (cohort gate MET 12>=12 per D-037)\n'
    '- 0 `in_registered_panel=true` (141 `pending`)\n'
    '- 12 non-empty `T_A` / 129 empty `T_A`\n'
    '- `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows (values are "PENDING A2 verification..." and "PENDING A1 (price vendors...)" status strings, not empty cells)\n\n'
    '**Panel_v1.1.csv expected derived counts:**\n'
    '- 431 data rows / 19 cols\n'
    '- 8 `in_registered_panel=true` (423 `pending`)\n'
    '- 8 non-empty `T_A` / 423 empty `T_A`\n\n'
    '**Source ledger:** `research/source_ledger.csv` — 100 data rows (csv.reader / DictReader records), last in file order and numeric max source_id **S-105 (S-01..S-99, S-105; S-100..S-104 absent). S-01..S-99 are two-digit zero-padded and all present.\n\n'
    '**Experiment ledger:** `research/experiment_ledger.csv` — last sequential row in file order: **E-1325** (DictReader zero-based index 1296). 1330 non-header csv rows / 1297 non-blank DictReader records (33 blank rows skipped by DictReader). Pre-existing out-of-sequence anomaly **E-3243** at DictReader zero-based index **1020** (the corresponding csv.reader non-header index is **1050**). Pre-existing duplicate E-1324 rows at DictReader indices **1293-1295** (three rows, all run_id E-1324) precede E-1325 at index 1296. Do NOT change `experiments_run` to 3243 and do NOT delete the historical E-3243 row or the duplicate E-1324 rows (append-only ledger). `experiments_run` 1325 == last sequential E-row holds.\n\n'
    '**Gates (frozen, no change):**\n'
    '- Cohort gate: **MET (12>=12 per D-037)**\n'
    '- Admitted treatment-firm count: **still 0 < 200 (FAIL)**\n'
    '- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**\n'
    '- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows\n\n'
    '**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE.** Primary estimand **inconclusive by construction.** **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.\n\n'
    '**Constraints:**\n'
    '- Only advance gates via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.\n'
    '- FCA root navigation (D-098) — closed, do not repeat unless the environment changes. No working RNS/filing path publishing an acceptance TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.\n\n'
    '**Your task (Session ' + sn + '):**\n'
    '1. Verify committed state as described above (reconcile `last_verified_head` to the actual verified HEAD at the start of Session ' + sn + ' if it differs from the Session ' + s + ' handoff-update commit).\n'
    '2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).\n'
    '3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session ' + str(next_session + 1) + ' (exactly one §9), write `research/INITIAL_TASK_MESSAGE_' + str(next_session + 1) + '.md` for the agent after you.\n'
    '4. Update `research/campaign_state.json`: `current_session` ' + s + '->' + sn + ', `next_session` ' + sn + '->' + str(next_session + 1) + ', `last_verified_head` `' + new_head + '`->actual verified HEAD at start of Session ' + sn + ' (reconciled), `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays ' + str(exp) + ').\n'
    '5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035.'
)

new_handoff = session_blocks_text + sec9 + '\n'
with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md updated")

# Update campaign_state.json
with open('research/campaign_state.json', 'r') as f:
    campaign_state = json.load(f)
campaign_state['current_session'] = session
campaign_state['next_session'] = next_session
campaign_state['experiments_run'] = exp
campaign_state['last_verified_head'] = new_head
campaign_state['notes_count'] = 10
campaign_state['updated_at'] = ts
campaign_state['status'] = 'campaign_closed_parked_inconclusive'
with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))

print("campaign_state.json updated")

# Write initial task message for next session
sn1 = str(next_session + 1)
msg = (
    '# Initial Task Message — Session ' + sn + '\n\n'
    'Campaign ACCTCLOCK is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close). No further verification passes are required; maintain the handoff only.\n\n'
    'Committed state to verify: `git fetch origin main` should show origin/main == HEAD == local at the Session ' + s + ' handoff-update commit (the commit this session creates). At the start of Session ' + s + ', HEAD was ' + new_head + ' (the Session 4809 handoff-update commit; the preceding handoff-update commit was 53a0d0c2). `git status` clean. `research/campaign_state.json`: current_session ' + s + ', next_session ' + sn + ', experiments_run ' + str(exp) + ', notes_count 10, last_verified_head ' + new_head + ', status campaign_closed_parked_inconclusive.\n\n'
    'Your task (Session ' + sn + '): verify committed state; reconcile last_verified_head to the actual verified HEAD at the start of Session ' + sn + ' if it differs; report park honestly; update handoff (rolling-10); bump campaign_state current ' + s + '->' + sn + ', next ' + sn + '->' + sn1 + ', last_verified_head, updated_at now; write INITIAL_TASK_MESSAGE_' + sn1 + '.md; commit & push. Do not append E-row.\n\n'
    'Known pre-existing ledger quirks (do not "fix"): E-3243 at DictReader index 1020 (csv.reader non-header index 1050), and three duplicate E-1324 rows at DictReader indices 1293-1295 with E-1325 at 1296.'
)
with open('research/INITIAL_TASK_MESSAGE_' + sn + '.md', 'w') as f:
    f.write(msg)

print('INITIAL_TASK_MESSAGE_' + sn + '.md written')
print('done; ts =', ts)