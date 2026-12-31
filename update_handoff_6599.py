import json
import re
import subprocess
from datetime import datetime, timezone

session = 6599
next_session = 6600
old_head = "006d8ba8cb4de581c8df42f4804568de4cff2cdb"
new_head = "b013806b65aa4e806397050e76ad9e0f754112cb"
delta_commit = new_head
exp = 1325
ts = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

# --- Preconditions: committed state is as expected at the start of Session 6599 ---
head = subprocess.run(['git', 'rev-parse', 'HEAD'], check=True, capture_output=True, text=True).stdout.strip()
origin = subprocess.run(['git', 'rev-parse', 'origin/main'], check=True, capture_output=True, text=True).stdout.strip()
assert head == origin == new_head, (head, origin, new_head)
status = subprocess.run(['git', 'status', '--porcelain'], check=True, capture_output=True, text=True).stdout
untracked = [l for l in status.splitlines() if l.startswith('??')]
assert untracked == [f'?? {__file__.split("/")[-1]}'], repr(untracked)
with open('research/campaign_state.json', encoding='utf-8') as f:
    cs = json.load(f)
assert cs['current_session'] == 6598, cs['current_session']
assert cs['next_session'] == 6599, cs['next_session']
assert cs['last_verified_head'] == old_head, cs['last_verified_head']
assert cs['experiments_run'] == exp, cs['experiments_run']
assert cs['notes_count'] == 10, cs['notes_count']

# --- Read current handoff and split its existing note blocks ---
with open('research/HANDOFF.md', 'r', encoding='utf-8') as f:
    handoff_content = f.read()

sec9_marker = '## §9'
idx = handoff_content.find(sec9_marker)
if idx == -1:
    raise SystemExit('§9 marker not found in HANDOFF.md')
before_sec9 = handoff_content[:idx].rstrip()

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
print('existing session blocks (oldest->newest):', existing_ids)
print('existing count:', len(session_blocks))

# Deduplicate by session id (keep newest/first occurrence), then take the 10 newest.
seen = set()
unique_blocks = []
for blk in session_blocks:
    m = re.match(r'\*\*Session (\d+) note', blk[0])
    sid = m.group(1) if m else None
    if sid is not None and sid in seen:
        continue
    seen.add(sid)
    unique_blocks.append(blk)
session_blocks = unique_blocks
print('deduped session blocks (newest->oldest):', [re.match(r'\*\*Session (\d+) note', b[0]).group(1) for b in session_blocks])

# --- Build Session 6599 note ---
block_parts = []
block_parts.append(f'**Session {session} note.** Read the prior agent task from the durable handoff (§9, Session {session-1} -> written for Session {session}) and completed the delta-only verification cycle.')
block_parts.append(f'`git fetch origin main` shows origin/main == HEAD == local at **{new_head[:8]}** (full `{new_head}`; the Session {session-1} handoff-update commit); `git status` clean.')
block_parts.append(f'Delta since prior `last_verified_head` **{old_head[:8]}** (commit `{delta_commit[:8]}`, the Session {session-1} handoff-update commit) touches only handoff-set files (`research/HANDOFF.md`, `research/INITIAL_TASK_MESSAGE_{session}.md`, `research/campaign_state.json`); no data artifacts touched; no re-derivation was triggered by the delta itself.')
block_parts.append(f'`research/campaign_state.json` parsed with `json.load`; reconciled stale `last_verified_head` **{old_head}** to **{new_head}** (actual verified HEAD at start of Session {session}); `current_session` {session-1}->{session}; `next_session` {session}->{next_session}; `experiments_run` unchanged **{exp}**;')
block_parts.append(f'`notes_count` **10** (rolling-10 invariant maintained: retained the 9 newest existing blocks [{session-1}, {session-2}, {session-3}, {session-4}, {session-5}, {session-6}, {session-7}, {session-8}, {session-9}] and added this note, dropping the oldest block {session-10} -- recoverable from git history); `updated_at` refreshed to **{ts}**.')
block_parts.append('Campaign CLOSED/PARKED/INCONCLUSIVE. Gates unchanged (binding constraint still unmet: >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window not obtained).')

session_note = ' '.join(block_parts)

new_block_lines = session_note.split('\n')
session_blocks = [new_block_lines] + session_blocks
session_blocks = session_blocks[:10]
kept = []
for blk in session_blocks:
    m = re.match(r'\*\*Session (\d+) note', blk[0])
    kept.append(m.group(1) if m else '?')
print('kept session blocks (newest->oldest):', kept)
assert kept[0] == str(session), kept


def clean(block_lines):
    text = '\n'.join(block_lines).strip('\n')
    return text


session_blocks_text = '\n\n'.join(clean(blk) for blk in session_blocks) + '\n\n'

# --- Build new handoff with session blocks + new §9 for the next agent ---
sec9_parts = []
sec9_parts.append(f'## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session {next_session})\n')
sec9_parts.append('\n')
sec9_parts.append('**Context.** This is the initial task message for Session ' + str(next_session) + ', written by Session ' + str(session) + ' as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close). No further verification passes are required; no action is required beyond maintaining the handoff.\n')
sec9_parts.append('\n')
sec9_parts.append('**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the commit that was HEAD at the start of Session ' + str(session) + ' (`' + new_head[:8] + '`, the Session ' + str(session - 1) + ' handoff-update commit; see `git log --oneline -1`). Reconcile `last_verified_head` to the actual verified HEAD at the start of Session ' + str(next_session) + ', which should be the Session ' + str(session) + ' handoff-update commit created by this session (the commit after `' + new_head[:8] + '`), if it differs. `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:\n')
sec9_parts.append(f'- `current_session`: {session}\n')
sec9_parts.append(f'- `next_session`: {next_session}\n')
sec9_parts.append(f'- `experiments_run`: {exp}\n')
sec9_parts.append('- `notes_count`: 10\n')
sec9_parts.append(f'- `last_verified_head`: `{new_head}` (reconcile to actual verified HEAD at start of Session {next_session} if it differs)\n')
sec9_parts.append('- `status`: `campaign_closed_parked_inconclusive`\n')
sec9_parts.append('\n')
sec9_parts.append('**Gates (frozen, no change):**\n')
sec9_parts.append('- Cohort gate: **MET (12>=12 per D-037)**\n')
sec9_parts.append('- Admitted treatment-firm count: **still 0 < 200 (FAIL)**\n')
sec9_parts.append('- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**\n')
sec9_parts.append('- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows\n')
sec9_parts.append('\n')
sec9_parts.append('**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand **inconclusive by construction.** **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.\n')
sec9_parts.append('\n')
sec9_parts.append('**Constraints:**\n')
sec9_parts.append('- Only advance gates via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.\n')
sec9_parts.append('- FCA root navigation (D-098) — closed, do not repeat unless the environment changes. No working RNS/filing path publishing an acceptance TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.\n')
sec9_parts.append('\n')
sec9_parts.append('**Your task (Session ' + str(next_session) + '):**\n')
sec9_parts.append('1. Verify committed state as described above (reconcile `last_verified_head` to the actual verified HEAD at the start of Session ' + str(next_session) + ' if it differs from `' + new_head + '`; the Session ' + str(session) + ' handoff-update commit is the expected HEAD).\n')
sec9_parts.append('2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).\n')
sec9_parts.append('3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session ' + str(next_session + 1) + ' (exactly one §9), write `research/INITIAL_TASK_MESSAGE_' + str(next_session + 1) + '.md` for the agent after you. Do NOT overwrite `research/INITIAL_TASK_MESSAGE_' + str(session) + '.md`, `research/INITIAL_TASK_MESSAGE_' + str(session - 1) + '.md`, or `research/INITIAL_TASK_MESSAGE_' + str(session - 2) + '.md`.\n')
sec9_parts.append('4. Update `research/campaign_state.json`: `current_session` ' + str(session) + '->' + str(next_session) + ', `next_session` ' + str(next_session) + '->' + str(next_session + 1) + ', `last_verified_head` `' + new_head + '`->actual verified HEAD at start of Session ' + str(next_session) + ' (reconciled), `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays ' + str(exp) + ').\n')
sec9_parts.append('5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035.\n')
sec9_parts.append('\n')
sec9_parts.append('**Binding constraint for any future resume (unchanged):** obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.\n')

sec9 = ''.join(sec9_parts)
new_handoff = session_blocks_text + sec9 + '\n'
with open('research/HANDOFF.md', 'w', encoding='utf-8') as f:
    f.write(new_handoff)

print('HANDOFF.md updated')

# --- Update campaign_state.json ---
with open('research/campaign_state.json', 'r', encoding='utf-8') as f:
    campaign_state = json.load(f)
campaign_state['current_session'] = session
campaign_state['next_session'] = next_session
campaign_state['experiments_run'] = exp
campaign_state['last_verified_head'] = new_head
campaign_state['notes_count'] = 10
campaign_state['updated_at'] = ts
campaign_state['status'] = 'campaign_closed_parked_inconclusive'
with open('research/campaign_state.json', 'w', encoding='utf-8') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))

print('campaign_state.json updated')

# --- Write initial task message for next session ---
msg_parts = []
msg_parts.append(f'# Initial Task Message — Session {next_session}\n')
msg_parts.append('\n')
msg_parts.append('This is the initial task message for Session ' + str(next_session) + ', written by Session ' + str(session) + ' as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close). No further verification passes are required; no action is required beyond maintaining the handoff.\n')
msg_parts.append('\n')
msg_parts.append(f'**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the commit that was HEAD at the start of Session ' + str(session) + ' (`' + new_head[:8] + '`, the Session ' + str(session - 1) + ' handoff-update commit; see `git log --oneline -1`). Reconcile `last_verified_head` to the actual verified HEAD at the start of Session ' + str(next_session) + ', which should be the Session ' + str(session) + ' handoff-update commit created by this session (the commit after `' + new_head[:8] + '`), if it differs. `git status` clean. `research/campaign_state.json`:\n')
msg_parts.append(f'- `current_session`: {session}\n')
msg_parts.append(f'- `next_session`: {next_session}\n')
msg_parts.append(f'- `experiments_run`: {exp}\n')
msg_parts.append('- `notes_count`: 10\n')
msg_parts.append(f'- `last_verified_head`: `{new_head}` (reconcile to the actual verified HEAD at start of Session ' + str(next_session) + ' if it differs)\n')
msg_parts.append('- `status`: `campaign_closed_parked_inconclusive`\n')
msg_parts.append('\n')
msg_parts.append(f'**Your task (Session {next_session}):**\n')
msg_parts.append('1. Verify committed state as described above.\n')
msg_parts.append('2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).\n')
msg_parts.append('3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session ' + str(next_session + 1) + ' (exactly one §9), write `research/INITIAL_TASK_MESSAGE_' + str(next_session + 1) + '.md` for the agent after you. Do NOT overwrite `research/INITIAL_TASK_MESSAGE_' + str(session) + '.md`, `research/INITIAL_TASK_MESSAGE_' + str(session - 1) + '.md`, or `research/INITIAL_TASK_MESSAGE_' + str(session - 2) + '.md`.\n')
msg_parts.append(f'4. Update `research/campaign_state.json`: `current_session` {session}->{next_session}, `next_session` {next_session}->{next_session + 1}, `last_verified_head` to actual verified HEAD at start of Session {next_session}, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays {exp}).\n')
msg_parts.append('5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035.\n')
msg_parts.append('\n')
msg_parts.append('**Binding constraint for any future resume (unchanged):** obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.\n')
msg = ''.join(msg_parts)
with open(f'research/INITIAL_TASK_MESSAGE_{next_session}.md', 'w', encoding='utf-8') as f:
    f.write(msg)

print('INITIAL_TASK_MESSAGE_' + str(next_session) + '.md written')
print('done; ts =', ts)
