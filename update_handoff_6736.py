import json
import re
from datetime import datetime, timezone

old_head = "cfcd7961bb03060001272f5b2c9b6e3c43f61f27"
new_head = "e3e4e1751db941d526607a51a25669a41e04859e"
short_new = new_head[:8]
session = 6736
next_session = 6737
exp = 1325
ts = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

sec9_marker = '## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT'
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

session_note = (
    f"**Session {session} note.** Read the prior agent task from the durable handoff (§9, Session {session-1} -> written for Session {session}) and from `research/INITIAL_TASK_MESSAGE_{session-1}.md`, then completed the Session {session} task (delta-only verification cycle; campaign CLOSED/PARKED/INCONCLUSIVE, no new research work). "
    f"`git fetch origin main` shows origin/main == HEAD == local at **{short_new}** (full `{new_head}`, the Session {session-1} checkpoint commit; verified HEAD at the start of Session {session}); reconciled stale `last_verified_head` **{old_head[:8]}** to **{short_new}**. `git status` clean. "
    f"Discrepancy corrected: the Session {session-1} note's claimed `campaign_state.json` update (current_session {session-1}/next_session {session}, updated_at 2027-01-01T10:13:24Z) did NOT land -- the file remained at current_session {session-2}/next_session {session-1}, updated_at 2027-01-01T10:11:00Z and last_verified_head {old_head[:8]}, because commit {short_new} only added the Session {session-1} note to `research/HANDOFF.md`. This session therefore reconciled directly {session-2}/{session-1} -> {session}/{next_session} and last_verified_head {old_head[:8]} -> {short_new}, correcting the durable record. "
    f"Delta since prior last_verified_head **{old_head[:8]}** consists of `{new_head}` (Session {session-1} checkpoint: `research/HANDOFF.md` note only) plus this Session {session} update (handoff-set files only: `research/HANDOFF.md`, `research/INITIAL_TASK_MESSAGE_{next_session}.md`, `research/campaign_state.json`, `update_handoff_{session}.py`); no data artifacts touched; no new E-row; no re-derivation triggered by the delta itself. "
    f"`research/campaign_state.json` parsed with `json.load`; `current_session` {session-2}->{session}; `next_session` {session-1}->{next_session}; `experiments_run` unchanged **{exp}**; `notes_count` **10** (rolling-10 invariant maintained: retained the 9 newest existing blocks [{session-1}, {session-2}, {session-3}, {session-4}, {session-5}, {session-6}, {session-7}, {session-8}, {session-10}; Session 6727 is absent] and added this note, dropping the oldest block {session-11} -- recoverable from git history; note order normalised newest-first); `updated_at` refreshed to **{ts}**. "
    f"Ledger sanity (actual): `research/experiment_ledger.csv` has **1333 physical lines**, **1300 non-blank lines**, **1297 parsed non-blank data records** (33 blank lines; 1330 only if blank lines are counted as CSV rows), numeric max run_id **E-3243**, tail **E-1325**, and **17 duplicated run_ids** (E-1324 x3 from checkpoint appends; 18 duplicate occurrences); no append made, `experiments_run` stays {exp}. "
    f"`research/source_ledger.csv` has **100 data rows** (101 csv.reader rows incl header; 102 physical lines incl header/multiline field). "
    f"No code changed; gates unchanged. Campaign remains **CLOSED/PARKED/INCONCLUSIVE**. "
    f"Rolling-10: prepended this note and dropped Session {session-11} (blocks now {session}, {session-1}, {session-2}, {session-3}, {session-4}, {session-5}, {session-6}, {session-7}, {session-8}, {session-10}; Session 6727 is absent); exactly one §9 (now for Session {next_session}); no E-row appended."
)

def clean(block_lines):
    text = '\n'.join(block_lines).strip('\n')
    return text

new_block_lines = session_note.split('\n')
session_blocks = [new_block_lines] + session_blocks
dropped_id = None
if len(session_blocks) > 10:
    dropped_id = re.match(r'\*\*Session (\d+) note', session_blocks[10][0]).group(1)
session_blocks = session_blocks[:10]
kept = []
for blk in session_blocks:
    m = re.match(r'\*\*Session (\d+) note', blk[0])
    kept.append(m.group(1) if m else '?')
print("dropped block:", dropped_id)
print("kept session blocks (newest->oldest):", kept)
assert dropped_id == str(session - 11), (dropped_id, session - 11)
assert len(kept) == 10
assert kept == [str(session), str(session-1), str(session-2), str(session-3), str(session-4), str(session-5), str(session-6), str(session-7), str(session-8), str(session-10)], kept

session_blocks_text = '\n\n'.join(clean(blk) for blk in session_blocks) + '\n\n'

sec9 = (
    f'## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session {next_session})\n\n'
    '**Context.** This is the initial task message for Session ' + str(next_session) + ', written by Session ' + str(session) + ' as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close). No further verification passes are required; no action is required beyond maintaining the handoff.\n\n'
    '**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the Session ' + str(session) + ' handoff-update commit. Reconcile `last_verified_head` to the actual verified HEAD at the start of Session ' + str(next_session) + ' (which should be that commit). `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:\n'
    '- `current_session`: ' + str(session) + '\n'
    '- `next_session`: ' + str(next_session) + '\n'
    '- `experiments_run`: ' + str(exp) + '\n'
    '- `notes_count`: 10\n'
    '- `last_verified_head`: actual verified HEAD at start of Session ' + str(next_session) + ' (reconcile if it differs)\n'
    '- `status`: `campaign_closed_parked_inconclusive`\n\n'
    'Reconciliation note: Session 6735 claimed a campaign_state update to current 6735/next 6736 that did not land; Session 6736 set current 6736/next 6737 directly from 6734/6735. If this file instead reads 6735/6736, the late update landed; reconcile `last_verified_head` to the actual HEAD and proceed.\n\n'
    '**Gates (frozen, no change):**\n'
    '- Cohort gate: **MET (12>=12 per D-037)**\n'
    '- Admitted treatment-firm count: **still 0 < 200 (FAIL)**\n'
    '- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**\n'
    '- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows\n\n'
    '**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand **inconclusive by construction.** **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.\n\n'
    '**Constraints:**\n'
    '- Only advance gates via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.\n'
    '- FCA root navigation (D-098) — closed, do not repeat unless the environment changes. No working RNS/filing path publishing an acceptance TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.\n\n'
    '**Your task (Session ' + str(next_session) + '):**\n'
    '1. Verify committed state as described above (reconcile `last_verified_head` to the actual verified HEAD at the start of Session ' + str(next_session) + ').\n'
    '2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).\n'
    '3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session ' + str(next_session + 1) + ' (exactly one §9), write `research/INITIAL_TASK_MESSAGE_' + str(next_session + 1) + '.md` for the agent after you (Session ' + str(next_session + 1) + '). Do NOT overwrite prior `INITIAL_TASK_MESSAGE_*.md` files.\n'
    '4. Update `research/campaign_state.json`: `current_session` ' + str(session) + '->' + str(next_session) + ', `next_session` ' + str(next_session) + '->' + str(next_session + 1) + ', `last_verified_head` to actual verified HEAD at start of Session ' + str(next_session) + ' (reconciled), `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays ' + str(exp) + '). Live ledger sanity check: 1333 physical lines / 1300 non-blank lines / 1297 parsed non-blank data records (33 blank lines; 1330 only if blank lines are counted as CSV rows), numeric max run_id E-3243, tail E-1325, and 17 duplicated run_ids (E-1324 x3 from checkpoint appends); report the actual counts and do not treat 1330 as the data-record count. `research/source_ledger.csv` has 100 data rows.\n'
    '5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035.\n\n'
    '**Binding constraint for any future resume (unchanged):** obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.\n\n'
    '(End of file)'
)

new_handoff = session_blocks_text + sec9
with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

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

msg = (
    f'# Initial Task Message — Session {next_session}\n\n'
    'Campaign ACCTCLOCK is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close). No further verification passes are required; maintain the handoff only.\n\n'
    f'Committed state to verify: `git fetch origin main` should show origin/main == HEAD == local at the Session {session} handoff-update commit. Reconcile `last_verified_head` to the actual verified HEAD at the start of Session {next_session} (which should be that commit). `git status` clean. `research/campaign_state.json`: current_session {session}, next_session {next_session}, experiments_run {exp}, notes_count 10, last_verified_head actual verified HEAD at start of Session {next_session} (reconcile if it differs), status campaign_closed_parked_inconclusive.\n\n'
    f'Your task (Session {next_session}): verify committed state and reconcile `last_verified_head` to the actual verified HEAD at the start of Session {next_session}; report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE); update the durable handoff (rolling-10: prepend your note, drop Session {session-10}, rewrite §9 for Session {next_session+1}, write INITIAL_TASK_MESSAGE_{next_session+1}.md, do not overwrite prior messages); update campaign_state current {session}->{next_session}, next {next_session}->{next_session+1}, last_verified_head to the actual verified HEAD at start of Session {next_session} (reconciled), updated_at now; commit & push. Do not append an E-row (experiments_run stays {exp}).\n\n'
    f'**Binding constraint for any future resume (unchanged):** obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.\n'
)
with open(f'research/INITIAL_TASK_MESSAGE_{next_session}.md', 'w') as f:
    f.write(msg)

print("done; ts =", ts)
print("new_head =", new_head)