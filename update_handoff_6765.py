import csv
import json
import re
from collections import Counter
from datetime import datetime, timezone

old_head = "4460af5414eb90100e1a10a0479526642b1a78d1"
new_head = "f561ed7fd5cf4045ea7973c94aef6a82cf49ed92"
short_new = new_head[:8]
session = 6765
next_session = 6766
prior_session = 6764
prior_msg = 6765
exp = 1325
ts = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def ledger_stats(path):
    raw = open(path, newline='').read()
    lines = raw.splitlines()
    rows = list(csv.reader(open(path, newline='')))
    data = [r for r in rows[1:] if any(c.strip() for c in r)]
    nums = []
    ids = []
    for r in data:
        if not r:
            continue
        m = re.search(r'E-(\d+)$', r[0])
        if m:
            nums.append(int(m.group(1)))
        ids.append(r[0])
    c = Counter(ids)
    return {
        'physical': len(lines),
        'nonblank_lines': sum(1 for l in lines if l.strip()),
        'csv_rows': len(rows),
        'blank_csv_rows': sum(1 for r in rows if len(r) == 0 or all(not x.strip() for x in r)),
        'nonblank_csv_rows': sum(1 for r in rows if any(x.strip() for x in r)),
        'data_records': len(data),
        'max_num': max(nums) if nums else None,
        'tail': data[-1][0] if data else None,
        'dup_ids': sum(1 for v in c.values() if v > 1),
        'extra_occurrences': sum(v - 1 for v in c.values() if v > 1),
    }


es = ledger_stats('research/experiment_ledger.csv')
ss = ledger_stats('research/source_ledger.csv')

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


def clean(block_lines):
    return '\n'.join(block_lines).strip('\n')


session_note = (
    f"**Session {session} note.** Read prior task from durable handoff (§9, Session {session-1} -> written for Session {session}) and from `research/INITIAL_TASK_MESSAGE_{session}.md`, then completed the Session {session} task (delta-only verification cycle; campaign CLOSED/PARKED/INCONCLUSIVE, no new research work). "
    f"`git fetch origin main` shows origin/main == HEAD == local at **{short_new}** (full `{new_head}`, the Session {prior_session} handoff-update commit; verified HEAD at the start of Session {session}); reconciled stale `last_verified_head` **{old_head[:8]}** to **{short_new}**. "
    f"`git status` clean. Delta since `last_verified_head` **{old_head[:8]}** consists of `{new_head}` (Session {prior_session} handoff update: `research/HANDOFF.md`, `research/INITIAL_TASK_MESSAGE_{prior_msg}.md`, `research/campaign_state.json`) plus this Session {session} update (handoff-set files only: `research/HANDOFF.md`, `research/INITIAL_TASK_MESSAGE_{next_session}.md`, `research/campaign_state.json`, `update_handoff_{session}.py`); no data artifacts touched; no new E-row. "
    f"Reconciliation: the prior note (Session {prior_session}) cited an `update_handoff_{prior_session}.py`; no such file exists in git history, and commit `{new_head}` touched only the three files listed. "
    f"`research/campaign_state.json` parsed with `json.load`; `current_session` {session-1}->{session}; `next_session` {session}->{next_session}; `last_verified_head` reconciled to `{new_head}`; `experiments_run` unchanged **{exp}**; `notes_count` **10**. `updated_at` refreshed to **{ts}**. "
    f"No code changed; gates unchanged. Campaign remains **CLOSED/PARKED/INCONCLUSIVE**. "
    f"Ledger sanity (actual): `research/experiment_ledger.csv` has **{es['physical']} physical lines**, **{es['nonblank_lines']} non-blank lines**, **{es['csv_rows']} csv.reader rows incl header** ({es['nonblank_csv_rows']} non-blank csv rows; {es['blank_csv_rows']} blank rows), **{es['data_records']} parsed non-blank data records**, numeric max run_id **E-{es['max_num']}** (E-999 is a lower-numbered id format, not the max), tail **{es['tail']}**, and **{es['dup_ids']} duplicated run_ids** ({es['extra_occurrences']} extra occurrences); no append made, `experiments_run` stays {exp}. "
    f"`research/source_ledger.csv` has **{ss['physical']} physical lines**, **{ss['csv_rows']} csv.reader rows incl header**, **{ss['data_records']} data rows**. "
    f"Rolling-10: prepended this note and dropped Session {session-10} (blocks now {session}, {session-1}, {session-2}, {session-3}, {session-4}, {session-5}, {session-6}, {session-7}, {session-8}, {session-9}; {session}..{session-9}); exactly one §9 (now for Session {next_session}); no E-row appended."
)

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
assert dropped_id == str(session - 10), (dropped_id, session - 10)
assert len(kept) == 10
assert kept == [str(session), str(session-1), str(session-2), str(session-3), str(session-4), str(session-5), str(session-6), str(session-7), str(session-8), str(session-9)], kept

session_blocks_text = '\n\n'.join(clean(blk) for blk in session_blocks) + '\n\n'

sec9 = (
    f'## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session {next_session})\n\n'
    '**Context.** Campaign ACCTCLOCK is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close). No further verification passes are required; maintain the handoff only.\n\n'
    f'**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the Session {session} handoff-update commit. Reconcile `last_verified_head` to actual verified HEAD at start of Session {next_session} (which should be that commit). `git status` clean. `research/campaign_state.json`: current_session {session}, next_session {next_session}, experiments_run 1325, notes_count 10, last_verified_head actual verified HEAD, status campaign_closed_parked_inconclusive.\n\n'
    f'**Your task (Session {next_session}):** verify committed state and reconcile `last_verified_head` to the actual verified HEAD at the start of Session {next_session}; report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE); update the durable handoff (rolling-10: prepend your note, drop Session {session-9}, rewrite §9 for Session {next_session+1}, write INITIAL_TASK_MESSAGE_{next_session+1}.md, do not overwrite prior messages); update campaign_state current {session}->{next_session}, next {next_session}->{next_session+1}, last_verified_head to the actual verified HEAD at start of Session {next_session} (reconciled), updated_at now; commit & push. Do not append an E-row (experiments_run stays 1325).\n\n'
    '**Gates (frozen, no change):**\n'
    '- Cohort gate: **MET (12>=12 per D-037)**\n'
    '- Admitted treatment-firm count: **still 0 < 200 (FAIL)**\n'
    '- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**\n'
    '- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows\n\n'
    '**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand **inconclusive by construction.** **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.\n\n'
    '**Constraints:**\n'
    '- Only advance gates via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.\n'
    '- FCA root navigation (D-098) — closed, do not repeat unless the environment changes. No working RNS/filing path publishing an acceptance TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.\n\n'
    '**Binding constraint for any future resume (unchanged):** obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.\n\n'
    '(End of file)\n'
)

new_content = session_blocks_text + sec9
with open('research/HANDOFF.md', 'w') as f:
    f.write(new_content)

with open(f'research/INITIAL_TASK_MESSAGE_{next_session}.md', 'w') as f:
    f.write(sec9)

state = {
    "campaign_id": "ACCTCLOCK",
    "conflicts": [],
    "current_session": session,
    "next_session": next_session,
    "experiments_run": exp,
    "notes_count": 10,
    "last_verified_head": new_head,
    "status": "campaign_closed_parked_inconclusive",
    "updated_at": ts,
    "notes": []
}
with open('research/campaign_state.json', 'w') as f:
    json.dump(state, f, indent=2)
    f.write('\n')

print("done")