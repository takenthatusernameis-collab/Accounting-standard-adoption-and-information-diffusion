import csv
import hashlib
import io
import json
import re
import subprocess
import sys
from datetime import datetime, timezone

session = 6299
next_session = 6300
old_head = "ef8c26846ead981088536715158d05da2f1bd999"
new_head = "cf30710f7dcb5e3da4b201f8d5a94ea03eddfc63"
delta_commit = new_head
exp = 1325
ts = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

PANEL_V12_SHA = "d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb"
PANEL_V11_SHA = "40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df"


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def read_nonblank(path):
    with open(path, newline='', encoding='utf-8') as f:
        raw = f.read()
    rows = list(csv.DictReader(io.StringIO(raw)))
    nb = [r for r in rows if any((v or '').strip() for v in r.values())]
    return raw, rows, nb


def assert_panel(path, expected_rows, expected_cols, expected_sha):
    raw, rows, nb = read_nonblank(path)
    assert len(nb) == expected_rows, (path, 'rows', len(nb), expected_rows)
    assert len(rows[0]) == expected_cols, (path, 'cols', len(rows[0]), expected_cols)
    assert sha256(path) == expected_sha, (path, sha256(path), expected_sha)
    return nb


# --- D-037 re-derivation assertions (fails loudly rather than writing a false handoff) ---
nb11 = assert_panel('research/panel_v1.1.csv', 431, 19, PANEL_V11_SHA)
nb12 = assert_panel('research/panel_v1.2.csv', 141, 21, PANEL_V12_SHA)

tc12 = [r.get('timing_cohort') for r in nb12]
tc12_nonempty = [x for x in tc12 if x and x.strip()]
assert len(set(x.strip() for x in tc12_nonempty)) == 12
assert len(tc12_nonempty) == 39
assert sum(1 for r in nb12 if r.get('in_registered_panel') == 'true') == 0
ta12 = [r.get('T_A') for r in nb12]
assert sum(1 for x in ta12 if x and x.strip()) == 12
assert sum(1 for x in ta12 if not x or not x.strip()) == 129

ta11 = [r.get('T_A') for r in nb11]
assert sum(1 for r in nb11 if r.get('in_registered_panel') == 'true') == 8
assert sum(1 for x in ta11 if x and x.strip()) == 8
assert sum(1 for x in ta11 if not x or not x.strip()) == 423

rebuild = subprocess.run(
    [sys.executable, 'scripts/build_panel.py', '--out', f'/tmp/panel_rebuild_{session}.csv'],
    check=True, capture_output=True, text=True,
)
assert f'wrote 141 rows' in rebuild.stdout, rebuild.stdout
with open(f'/tmp/panel_rebuild_{session}.csv', 'rb') as f:
    rebuilt = f.read()
with open('research/panel_v1.2.csv', 'rb') as f:
    committed = f.read()
assert rebuilt == committed, 'rebuild is not byte-identical'

# --- Experiment ledger assertions ---
raw_e, rows_e, nb_e = read_nonblank('research/experiment_ledger.csv')
assert len(raw_e.splitlines()) == 1333
assert len(rows_e) == 1297
assert len(nb_e) == 1297
assert len([r for r in nb_e if (r.get('run_id') or '').startswith('E-')]) == 1297
assert nb_e[-1].get('run_id') == 'E-1325'
e3243 = [i for i, r in enumerate(nb_e) if r.get('run_id') == 'E-3243']
e1324 = [i for i, r in enumerate(nb_e) if r.get('run_id') == 'E-1324']
e1325 = [i for i, r in enumerate(nb_e) if r.get('run_id') == 'E-1325']
assert e3243 == [1020], e3243
assert e1324 == [1293, 1294, 1295], e1324
assert e1325 == [1296], e1325

# --- Source ledger assertions ---
raw_s, rows_s, nb_s = read_nonblank('research/source_ledger.csv')
assert len(nb_s) == 100
def numeric_sid(r):
    m = re.match(r'S-(\d+)', r.get('source_id') or '')
    return int(m.group(1)) if m else None
assert max(numeric_sid(r) for r in nb_s) == 105
assert nb_s[-1].get('source_id') == 'S-105'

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

# --- Build Session 6299 note ---
block_parts = []
block_parts.append(f'**Session {session} note.** Read the prior agent task from the durable handoff (§9, Session {session-1} -> written for Session {session}) and completed the delta-only verification cycle.')
block_parts.append(f'`git fetch origin main` shows origin/main == HEAD == local at **{new_head[:8]}** (full `{new_head}`; the Session {session-1} handoff-update commit); `git status` clean.')
block_parts.append(f'Delta since prior `last_verified_head` **{old_head[:8]}** (commit `{delta_commit[:8]}`, the Session {session-1} handoff-update commit) touches only handoff-set/script files (`research/HANDOFF.md`, `research/INITIAL_TASK_MESSAGE_{session}.md`, `research/campaign_state.json`, `update_handoff_{session-1}.py`); no data artifacts touched; no re-derivation was triggered by the delta itself. This session nonetheless re-derived the committed state live per D-037.')
block_parts.append(f'`research/campaign_state.json` parsed with `json.load`; reconciled stale `last_verified_head` **{old_head}** to **{new_head}** (actual verified HEAD at start of Session {session}); `current_session` {session-1}->{session}; `next_session` {session}->{next_session}; `experiments_run` unchanged **{exp}**;')
block_parts.append(f'`notes_count` **10** (rolling-10 invariant maintained: retained the 9 newest existing blocks [{session-1}, {session-2}, {session-3}, {session-4}, {session-5}, {session-6}, {session-7}, {session-8}, {session-9}] and added this note, dropping the oldest block {session-10} -- recoverable from git history); `updated_at` refreshed to **{ts}**.')
block_parts.append('Campaign CLOSED/PARKED/INCONCLUSIVE. Re-derived committed state live (D-037): `panel_v1.2.csv` sha256 `' + PANEL_V12_SHA + '` / **141** data rows / **21** cols / **12** distinct non-empty `timing_cohort` (**39** rows non-empty; cohort gate MET 12>=12) / **0** `in_registered_panel=true` / **12** non-empty `T_A` (**129** empty); `panel_v1.1.csv` sha256 `' + PANEL_V11_SHA + '` / **431** data rows / **19** cols / **8** `in_registered_panel=true` / **8** non-empty `T_A` (**423** empty);')
block_parts.append(f'`scripts/build_panel.py --out /tmp/panel_rebuild_{session}.csv` wrote 141 rows, byte-identical to committed `panel_v1.2.csv` (`cmp` clean), sha256 `' + PANEL_V12_SHA + '`.')
block_parts.append(f'`experiment_ledger.csv` **1333** raw lines / **1330** non-header csv rows / **1297** non-blank data records (**1298** incl. header) / **1297** E-rows / last sequential row E-1325 (DictReader index 1296) with pre-existing out-of-sequence `E-3243` at DictReader zero-based index **1020** (the corresponding csv.reader non-header index is **1050**). Pre-existing duplicate E-1324 rows at DictReader indices **1293-1295** (three rows, all run_id E-1324) precede E-1325 at index 1296. `research/results.md` reports no results. `source_ledger.csv` **100** data rows, numeric max source_id **S-105** (S-01..S-99, S-105; S-100..S-104 absent). Campaign CLOSED/PARKED/INCONCLUSIVE.')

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
sec9_parts.append('**Context.** This is the initial task message for Session ' + str(next_session) + ', written by Session ' + str(session) + ' as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE**. No further verification passes are required; no action is required beyond maintaining the handoff.\n')
sec9_parts.append('\n')
sec9_parts.append('**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the commit that was HEAD at the start of Session ' + str(session) + ' (`' + new_head[:8] + '`, the Session ' + str(session - 1) + ' handoff-update commit; see `git log --oneline -1`). Reconcile `last_verified_head` to the actual verified HEAD at the start of Session ' + str(next_session) + ', which should be the Session ' + str(session) + ' handoff-update commit created by this session (the next commit after `' + new_head[:8] + '`), if it differs. `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:\n')
sec9_parts.append(f'- `current_session`: {session}\n')
sec9_parts.append(f'- `next_session`: {next_session}\n')
sec9_parts.append(f'- `experiments_run`: {exp}\n')
sec9_parts.append('- `notes_count`: 10\n')
sec9_parts.append(f'- `last_verified_head`: `{new_head}` (reconcile to actual verified HEAD at start of Session {next_session} if it differs)\n')
sec9_parts.append('- `status`: `campaign_closed_parked_inconclusive`\n')
sec9_parts.append('\n')
sec9_parts.append('**Re-derive panel counts (D-037).** Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:\n')
sec9_parts.append('\n')
sec9_parts.append('```\n')
sec9_parts.append(f'python3 scripts/build_panel.py --out /tmp/panel_rebuild_{next_session}.csv\n')
sec9_parts.append(f'# wrote 141 rows to /tmp/panel_rebuild_{next_session}.csv\n')
sec9_parts.append('# candidate jurisdictions: 141; condition-2 verified: 12\n')
sec9_parts.append('```\n')
sec9_parts.append('\n')
sec9_parts.append('Expected: 141 rows, byte-identical (`cmp` clean), sha256 `' + PANEL_V12_SHA + '`.\n')
sec9_parts.append('\n')
sec9_parts.append('**Panel_v1.2.csv expected derived counts:**\n')
sec9_parts.append('- 141 data rows / 21 cols\n')
sec9_parts.append('- 12 distinct non-empty `timing_cohort` values; 39 of 141 rows have non-empty timing_cohort (cohort gate MET 12>=12 per D-037)\n')
sec9_parts.append('- 0 `in_registered_panel=true` (141 `pending`)\n')
sec9_parts.append('- 12 non-empty `T_A` / 129 empty `T_A`\n')
sec9_parts.append('- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows (values are "PENDING A2 verification..." and "PENDING A1 (price vendors...)" status strings, not empty cells)\n')
sec9_parts.append('\n')
sec9_parts.append('**Panel_v1.1.csv expected derived counts:**\n')
sec9_parts.append('- 431 data rows / 19 cols\n')
sec9_parts.append('- 8 `in_registered_panel=true` (423 `pending`)\n')
sec9_parts.append('- 8 non-empty `T_A` / 423 empty `T_A`\n')
sec9_parts.append('\n')
sec9_parts.append('**Source ledger:** `research/source_ledger.csv` — 100 data rows (csv.reader / DictReader records), last in file order and numeric max source_id **S-105** (S-01..S-99, S-105; S-100..S-104 absent). S-01..S-99 are two-digit zero-padded and all present.\n')
sec9_parts.append('\n')
sec9_parts.append('**Experiment ledger:** `research/experiment_ledger.csv` — last sequential row in file order: **E-1325** (DictReader zero-based index 1296). 1333 physical lines / 1330 non-header csv rows / **1297** non-blank data records (**1298** incl. header) / **1297** E-rows (33 blank rows skipped by DictReader). Pre-existing out-of-sequence anomaly **E-3243** at DictReader zero-based index **1020** (the corresponding csv.reader non-header index is **1050**). Pre-existing duplicate E-1324 rows at DictReader indices **1293-1295** (three rows, all run_id E-1324) precede E-1325 at index 1296. Do NOT change `experiments_run` to 3243 and do NOT delete the historical `E-3243` row or the duplicate E-1324 rows (append-only ledger). `experiments_run` 1325 == last sequential E-row holds.\n')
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
sec9_parts.append('3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session ' + str(next_session + 1) + ' (exactly one §9), write `research/INITIAL_TASK_MESSAGE_' + str(next_session + 1) + '.md` for the agent after you.\n')
sec9_parts.append('4. Update `research/campaign_state.json`: `current_session` ' + str(session) + '->' + str(next_session) + ', `next_session` ' + str(next_session) + '->' + str(next_session + 1) + ', `last_verified_head` `' + new_head + '`->actual verified HEAD at start of Session ' + str(next_session) + ' (reconciled), `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays ' + str(exp) + ').\n')
sec9_parts.append('5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035.\n')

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
msg_parts.append('Campaign ACCTCLOCK is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close). No further verification passes are required; maintain the handoff only.\n')
msg_parts.append('\n')
msg_parts.append(f'Committed state to verify: `git fetch origin main` should show origin/main == HEAD == local at the commit that was HEAD at the start of Session {session} (`{new_head[:8]}`, the Session {session-1} handoff-update commit). Reconcile `last_verified_head` to the actual verified HEAD at the start of Session {next_session} (the Session {session} handoff-update commit created by this session), if it differs. `git status` clean. `research/campaign_state.json`: current_session {session}, next_session {next_session}, experiments_run {exp}, notes_count 10, last_verified_head {new_head}, status campaign_closed_parked_inconclusive.\n')
msg_parts.append('\n')
msg_parts.append(f'Your task (Session {next_session}): verify committed state; reconcile last_verified_head to the actual verified HEAD at start of Session {next_session}; report park honestly; update handoff (rolling-10); bump campaign_state current {session}->{next_session}, next {next_session}->{next_session+1}, last_verified_head reconciled, updated_at now; write INITIAL_TASK_MESSAGE_{next_session+1}.md; commit & push. Do not append E-row. D-037 panel re-derivation: panel_v1.2.csv 141 rows, byte-identical, sha256 {PANEL_V12_SHA}; cohort gate MET (12>=12); all gates otherwise FAIL/frozen; PH-1 closed; results.md reports no results.\n')
msg = ''.join(msg_parts)
with open(f'research/INITIAL_TASK_MESSAGE_{next_session}.md', 'w', encoding='utf-8') as f:
    f.write(msg)

print('INITIAL_TASK_MESSAGE_' + str(next_session) + '.md written')
print('done; ts =', ts)
