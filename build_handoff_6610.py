#!/usr/bin/env python3
import json, datetime

head_sha = '922c7f857ca9731e04beb3ba034ac09bfcea38d3'
stale_head = 'b975e09dfa87e95e59506593e705e3c8701740b4'
updated_at = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

# Read full HANDOFF.md content
with open('research/HANDOFF.md') as f:
    content = f.read()

# Split into blocks section and section9
if '\n## §9' in content:
    blocks_section, _ = content.split('\n## §9', 1)
else:
    blocks_section = content

# Split into individual note blocks
raw_blocks = [b for b in blocks_section.strip().split('\n\n') if b.strip()]
print(f'Total blocks found: {len(raw_blocks)}')
for i, b in enumerate(raw_blocks):
    print(f'  Block {i}: {b.splitlines()[0][:70]}...')

# Keep 9 newest (drop oldest = last block), prepend new Session 6610 block
kept_blocks = raw_blocks[:9]

new_note = (
    '**Session 6610 note.** Read the prior agent task from the durable handoff '
    '(§9, Session 6609 -> written for Session 6610) and completed the '
    'delta-only verification cycle. `git fetch origin main` shows origin/main '
    '== HEAD == local at **' + head_sha + '** (Session 6609 handoff-update '
    'commit); `git status` clean. Delta since prior `last_verified_head` '
    '**' + stale_head + '** touches only the Session 6609 handoff-update '
    'commit (handoff-set files only: `research/HANDOFF.md`, '
    '`research/INITIAL_TASK_MESSAGE_6610.md`, `research/campaign_state.json`); '
    'no data artifacts touched; no re-derivation triggered by the delta '
    'itself. `research/campaign_state.json` parsed with `json.load`; '
    'reconciled stale `last_verified_head` **' + stale_head + '** to **' +
    head_sha + '** (actual verified HEAD at start of Session 6610); '
    '`current_session` 6609->6610; `next_session` 6610->6611; '
    '`experiments_run` unchanged **1325**; `notes_count` **10** '
    '(rolling-10 invariant maintained: retained the 9 newest existing blocks '
    '[6609, 6608, 6607, 6606, 6605, 6604, 6603, 6602, 6601] and added this '
    'note, dropping the oldest block 6600 -- recoverable from git history); '
    '`updated_at` refreshed to **' + updated_at + '**. Ledger sanity '
    '(actual): `research/experiment_ledger.csv` has **1333 physical lines** '
    'and **1297 parsed data records** (36 embedded newlines inside quoted '
    'description fields), numeric max run_id **E-3243**, tail **E-1325**, and '
    '**17 duplicated run_ids** (notably E-1324 x3 from checkpoint appends); '
    'no append made, `experiments_run` stays 1325; do not treat 1331/1330 as '
    'current. `research/source_ledger.csv` has 100 data rows (102 physical '
    'lines incl header/multiline fields). Campaign CLOSED/PARKED/'
    'INCONCLUSIVE. Gates unchanged (binding constraint still unmatched: '
    '>=200 admitted treatment firms with timestamped filing evidence plus '
    'delisted/terminal-return daily price coverage to the PH-1 outcome window '
    'not obtained).'
)

section9 = (
    '## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 6611)\n\n'
    '**Context.** This is the initial task message for Session 6611, written '
    'by Session 6610 as part of the durable handoff protocol. The campaign '
    'ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close). No '
    'further verification passes are required; no action is required beyond '
    'maintaining the handoff.\n\n'
    '**Committed state to verify.** `git fetch origin main` should show '
    'origin/main == HEAD == local at the Session 6610 handoff-update commit '
    'created by this session (see `git log --oneline -1`; at the start of '
    'Session 6611, HEAD should be that commit). Reconcile `last_verified_head` '
    'to the actual verified HEAD at the start of Session 6611. `git status` '
    'clean. `research/campaign_state.json` parsed with `json.load` should show:\n'
    '- `current_session`: 6610\n'
    '- `next_session`: 6611\n'
    '- `experiments_run`: 1325\n'
    '- `notes_count`: 10\n'
    '- `last_verified_head`: actual verified HEAD at start of Session 6611 '
    '(reconcile if it differs from the Session 6610 handoff-update commit)\n'
    '- `status`: `campaign_closed_parked_inconclusive`\n\n'
    '**Gates (frozen, no change):**\n'
    '- Cohort gate: **MET (12>=12 per D-037)**\n'
    '- Admitted treatment-firm count: **still 0 < 200 (FAIL)**\n'
    '- Free delisted/terminal-return price coverage: **not established (FAIL, '
    'D-042/E-047)**\n'
    '- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows\n\n'
    '**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand '
    '**inconclusive by construction.** **PH-1 remains closed**. Do **not** '
    'compute outcome-period returns or inspect outcome data. '
    '`research/results.md` must continue to report no results.\n\n'
    '**Constraints:**\n'
    '- Only advance gates via free, lawful sources per D-032. Do **not** '
    'purchase data, provision credentials, run GitHub Actions, or modify '
    '`.github/workflows/main.yml`.\n'
    '- FCA root navigation (D-098) — closed, do not repeat unless the '
    'environment changes. No working RNS/filing path publishing an acceptance '
    'TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays '
    'PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. '
    'Do not re-probe unless the environment changes.\n\n'
    '**Your task (Session 6611):**\n'
    '1. Verify committed state as described above (reconcile '
    '`last_verified_head` to the actual verified HEAD at the start of Session '
    '6611).\n'
    '2. Report the park honestly (gates unchanged, campaign '
    'CLOSED/PARKED/INCONCLUSIVE).\n'
    '3. Update the durable handoff: prepend your session note to '
    '`research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note '
    'blocks), rewrite/update §9 with initial task message for Session 6612 '
    '(exactly one §9), write `research/INITIAL_TASK_MESSAGE_6612.md` for the '
    'agent after you. Do NOT overwrite '
    '`research/INITIAL_TASK_MESSAGE_6611.md`, '
    '`research/INITIAL_TASK_MESSAGE_6610.md`, `research/INITIAL_TASK_MESSAGE_'
    '6609.md`, `research/INITIAL_TASK_MESSAGE_6608.md`, '
    '`research/INITIAL_TASK_MESSAGE_6607.md`, `research/INITIAL_TASK_MESSAGE_'
    '6606.md`, `research/INITIAL_TASK_MESSAGE_6605.md`, '
    '`research/INITIAL_TASK_MESSAGE_6604.md`, `research/INITIAL_TASK_MESSAGE_'
    '6603.md`, `research/INITIAL_TASK_MESSAGE_6602.md`.\n'
    '4. Update `research/campaign_state.json`: `current_session` 6610->6611, '
    '`next_session` 6611->6612, `last_verified_head` to actual verified HEAD '
    'at start of Session 6611 (reconciled), `updated_at` to current ISO '
    'timestamp. Do NOT append to `research/experiment_ledger.csv` (no new '
    'E-row; `experiments_run` stays 1325). Live ledger sanity check: 1333 '
    'physical lines / 1297 parsed data records (quoted multiline description '
    'fields), numeric max run_id E-3243, tail E-1325, and 17 duplicated '
    'run_ids (E-1324 x3 from checkpoint appends); report the actual counts '
    'and do not treat the stale 1331/1330 figure as current. '
    '`research/source_ledger.csv` has 100 data rows (102 physical lines incl '
    'header/multiline fields).\n'
    '5. Commit and push. Before committing, run `git fetch origin main`; if '
    'remote moved, resolve rebase conflicts per D-035.\n\n'
    '**Binding constraint for any future resume (unchanged):** obtain >=200 '
    'admitted treatment firms with timestamped filing evidence plus '
    'delisted/terminal-return daily price coverage to the PH-1 outcome window.\n'
)

# Assemble new HANDOFF.md
new_blocks = [new_note] + kept_blocks
new_handoff = '\n\n'.join(new_blocks) + '\n\n' + section9 + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print(f'Wrote HANDOFF.md with {len(new_blocks)} note blocks + §9')

# Verify
verify_blocks = [b for b in new_handoff.split('\n\n## §9')[0].strip().split('\n\n') if b.strip()]
print(f'Verified note blocks: {len(verify_blocks)}')
for i, b in enumerate(verify_blocks):
    print(f'  Block {i}: {b.splitlines()[0][:70]}...')

# Update campaign_state.json
with open('research/campaign_state.json') as f:
    state = json.load(f)

state['current_session'] = 6610
state['next_session'] = 6611
state['last_verified_head'] = head_sha
state['updated_at'] = updated_at

with open('research/campaign_state.json', 'w') as f:
    json.dump(state, f)

print(f'Updated campaign_state.json: current_session={state["current_session"]}, '
      f'next_session={state["next_session"]}, last_verified_head={state["last_verified_head"][:12]}..., updated_at={state["updated_at"]}')

# Write INITIAL_TASK_MESSAGE_6611.md
itm = (
    '## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 6611)\n\n'
    '**Context.** This is the initial task message for Session 6611, written '
    'by Session 6610 as part of the durable handoff protocol. The campaign '
    'ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close). No '
    'further verification passes are required; no action is required beyond '
    'maintaining the handoff.\n\n'
    '**Committed state to verify.** `git fetch origin main` should show '
    'origin/main == HEAD == local at the Session 6610 handoff-update commit '
    'created by this session (see `git log --oneline -1`; at the start of '
    'Session 6611, HEAD should be that commit). Reconcile `last_verified_head` '
    'to the actual verified HEAD at the start of Session 6611. `git status` '
    'clean. `research/campaign_state.json` parsed with `json.load` should show:\n'
    '- `current_session`: 6610\n'
    '- `next_session`: 6611\n'
    '- `experiments_run`: 1325\n'
    '- `notes_count`: 10\n'
    '- `last_verified_head`: actual verified HEAD at start of Session 6611 '
    '(reconcile if it differs from the Session 6610 handoff-update commit)\n'
    '- `status`: `campaign_closed_parked_inconclusive`\n\n'
    '**Gates (frozen, no change):**\n'
    '- Cohort gate: **MET (12>=12 per D-037)**\n'
    '- Admitted treatment-firm count: **still 0 < 200 (FAIL)**\n'
    '- Free delisted/terminal-return price coverage: **not established (FAIL, '
    'D-042/E-047)**\n'
    '- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows\n\n'
    '**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand '
    '**inconclusive by construction.** **PH-1 remains closed**. Do **not** '
    'compute outcome-period returns or inspect outcome data. '
    '`research/results.md` must continue to report no results.\n\n'
    '**Constraints:**\n'
    '- Only advance gates via free, lawful sources per D-032. Do **not** '
    'purchase data, provision credentials, run GitHub Actions, or modify '
    '`.github/workflows/main.yml`.\n'
    '- FCA root navigation (D-098) — closed, do not repeat unless the '
    'environment changes. No working RNS/filing path publishing an acceptance '
    'TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays '
    'PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. '
    'Do not re-probe unless the environment changes.\n\n'
    '**Your task (Session 6611):**\n'
    '1. Verify committed state as described above (reconcile '
    '`last_verified_head` to the actual verified HEAD at the start of Session '
    '6611).\n'
    '2. Report the park honestly (gates unchanged, campaign '
    'CLOSED/PARKED/INCONCLUSIVE).\n'
    '3. Update the durable handoff: prepend your session note to '
    '`research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note '
    'blocks), rewrite/update §9 with initial task message for Session 6612 '
    '(exactly one §9), write `research/INITIAL_TASK_MESSAGE_6612.md` for the '
    'agent after you. Do NOT overwrite '
    '`research/INITIAL_TASK_MESSAGE_6611.md`, '
    '`research/INITIAL_TASK_MESSAGE_6610.md`, `research/INITIAL_TASK_MESSAGE_'
    '6609.md`, `research/INITIAL_TASK_MESSAGE_6608.md`, '
    '`research/INITIAL_TASK_MESSAGE_6607.md`, `research/INITIAL_TASK_MESSAGE_'
    '6606.md`, `research/INITIAL_TASK_MESSAGE_6605.md`, '
    '`research/INITIAL_TASK_MESSAGE_6604.md`, `research/INITIAL_TASK_MESSAGE_'
    '6603.md`, `research/INITIAL_TASK_MESSAGE_6602.md`.\n'
    '4. Update `research/campaign_state.json`: `current_session` 6610->6611, '
    '`next_session` 6611->6612, `last_verified_head` to actual verified HEAD '
    'at start of Session 6611 (reconciled), `updated_at` to current ISO '
    'timestamp. Do NOT append to `research/experiment_ledger.csv` (no new '
    'E-row; `experiments_run` stays 1325). Live ledger sanity check: 1333 '
    'physical lines / 1297 parsed data records (quoted multiline description '
    'fields), numeric max run_id E-3243, tail E-1325, and 17 duplicated '
    'run_ids (E-1324 x3 from checkpoint appends); report the actual counts '
    'and do not treat the stale 1331/1330 figure as current. '
    '`research/source_ledger.csv` has 100 data rows (102 physical lines incl '
    'header/multiline fields).\n'
    '5. Commit and push. Before committing, run `git fetch origin main`; if '
    'remote moved, resolve rebase conflicts per D-035.\n\n'
    '**Binding constraint for any future resume (unchanged):** obtain >=200 '
    'admitted treatment firms with timestamped filing evidence plus '
    'delisted/terminal-return daily price coverage to the PH-1 outcome window.\n'
)

with open('research/INITIAL_TASK_MESSAGE_6611.md', 'w') as f:
    f.write(itm)

print('Wrote research/INITIAL_TASK_MESSAGE_6611.md')
print('Done.')