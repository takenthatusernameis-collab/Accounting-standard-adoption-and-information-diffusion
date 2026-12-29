import json
import re
from datetime import datetime, timezone

session = 6277
next_session = 6278
old_head = "7e508517f62993a7bec4573ce9e0f766b3654d0c"
new_head = "861c96eef41e7ea722f0fa0960724c67430c5c8c"
exp = 1325
ts = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

# ---- Read current handoff ----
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

existing_ids = []
for blk in session_blocks:
    m = re.match(r'\*\*Session (\d+) note', blk[0])
    existing_ids.append(m.group(1) if m else '?')
print("existing session blocks (oldest->newest):", existing_ids)
print("existing count:", len(session_blocks))

# ---- Build Session 6277 note ----
session_note = (
    f'**Session {session} note.** Read the prior agent task from the durable handoff (§9, Session {session-1} -> written for Session {session}) and completed the delta-only verification cycle. `git fetch origin main` shows origin/main == HEAD == local at **{new_head[:8]}** (full `{new_head}`; Session {session-1} handoff-update commit); `git status` clean. Delta since prior `last_verified_head` **{old_head[:8]}** touches only handoff-set files (`research/HANDOFF.md`, `research/INITIAL_TASK_MESSAGE_{session}.md`, `research/campaign_state.json`); no data artifacts touched; no re-derivation was triggered. `research/campaign_state.json` parsed with `json.load`; reconciled stale `last_verified_head` **{old_head}** to **{new_head}** (actual verified HEAD at start of Session {session}); `current_session` {session-1}->{session}; `next_session` {session}->{next_session}; `experiments_run` unchanged **{exp}**; `notes_count` **10** (rolling-10 invariant maintained: retained the 9 newest existing blocks [6276, 6275, 6274, 6273, 6272, 6271, 6270, 6269, 6268] and added this note, dropping the oldest block 6267 -- recoverable from git history); `updated_at` refreshed to **{ts}**. Campaign CLOSED/PARKED/INCONCLUSIVE. Re-derived committed state live (D-037): `panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / **141** data rows / **21** cols / **12** distinct non-empty `timing_cohort` (**39** rows non-empty; cohort gate MET 12>=12) / **0** `in_registered_panel=true` / **12** non-empty `T_A` (**129** empty); `panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / **431** data rows / **19** cols / **8** `in_registered_panel=true` / **423** empty `T_A`; `experiment_ledger.csv` **1333** raw lines / **1330** non-header csv rows / **1298** non-blank records incl. header / **1297** E-rows / last sequential row E-1325 (DictReader index 1296) with pre-existing out-of-sequence `E-3243` at DictReader index **1020** (csv.reader non-header index 1050) and three pre-existing duplicate `E-1324` rows at DictReader indices **1293-1295** left unmodified (append-only ledger); `source_ledger.csv` **100** data rows, numeric max source_id **S-105** (S-01..S-99, S-105; S-100..S-104 absent). Campaign CLOSED/PARKED/INCONCLUSIVE.'
)

def clean(block_lines):
    text = '\n'.join(block_lines).strip('\n')
    return text

new_block_lines = session_note.split('\n')
session_blocks = [new_block_lines] + session_blocks
session_blocks = session_blocks[:10]
kept = []
for blk in session_blocks:
    m = re.match(r'\*\*Session (\d+) note', blk[0])
    kept.append(m.group(1) if m else '?')
print("kept session blocks (newest->oldest):", kept)

# ---- Build new handoff with session blocks + new §9 ----
session_blocks_text = '\n\n'.join(clean(blk) for blk in session_blocks) + '\n\n'

sec9 = (
    f'## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session {next_session})\n\n'
    '**Context.** This is the initial task message for Session ' + str(next_session) + ', written by Session ' + str(session) + ' as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE**. No further verification passes are required; no action is required beyond maintaining the handoff.\n\n'
    '**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the commit that was HEAD at the start of Session ' + str(session) + ' (`' + new_head[:8] + '`, the Session ' + str(session - 1) + ' handoff-update commit; see `git log --oneline -1`). Reconcile `last_verified_head` to the actual verified HEAD at the start of Session ' + str(next_session) + ', which should be the Session ' + str(session) + ' handoff-update commit created by this session (the next commit after `' + new_head[:8] + '`), if it differs. `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:\n'
    f'- `current_session`: {session}\n'
    f'- `next_session`: {next_session}\n'
    f'- `experiments_run`: {exp}\n'
    '- `notes_count`: 10\n'
    f'- `last_verified_head`: `{new_head}` (reconcile to actual verified HEAD at start of Session {next_session} if it differs)\n'
    '- `status`: `campaign_closed_parked_inconclusive`\n\n'
    '**Re-derive panel counts (D-037).** Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:\n\n'
    '```\n'
    f'python3 scripts/build_panel.py --out /tmp/panel_rebuild_{next_session}.csv\n'
    f'# wrote 141 rows to /tmp/panel_rebuild_{next_session}.csv\n'
    '# candidate jurisdictions: 141; condition-2 verified: 12\n'
    '```\n\n'
    'Expected: 141 rows, byte-identical (`cmp` clean), sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`.\n\n'
    '**Panel_v1.2.csv expected derived counts:**\n'
    '- 141 data rows / 21 cols\n'
    '- 12 distinct non-empty `timing_cohort` values; 39 of 141 rows have non-empty timing_cohort (cohort gate MET 12>=12 per D-037)\n'
    '- 0 `in_registered_panel=true` (141 `pending`)\n'
    '- 12 non-empty `T_A` / 129 empty `T_A`\n'
    '- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows (values are "PENDING A2 verification..." and "PENDING A1 (price vendors...)" status strings, not empty cells)\n\n'
    '**Panel_v1.1.csv expected derived counts:**\n'
    '- 431 data rows / 19 cols\n'
    '- 8 `in_registered_panel=true` (423 `pending`)\n'
    '- 8 non-empty `T_A` / 423 empty `T_A`\n\n'
    '**Source ledger:** `research/source_ledger.csv` — 100 data rows (csv.reader / DictReader records), last in file order and numeric max source_id **S-105** (S-01..S-99, S-105; S-100..S-104 absent). S-01..S-99 are two-digit zero-padded and all present.\n\n'
    '**Experiment ledger:** `research/experiment_ledger.csv` — last sequential row in file order: **E-1325** (DictReader zero-based index 1296). 1333 physical lines / 1330 non-header csv rows / 1298 non-blank records incl. header / 1297 E-rows (33 blank rows skipped by DictReader). Pre-existing out-of-sequence anomaly **E-3243** at DictReader zero-based index **1020** (the corresponding csv.reader non-header index is **1050**). Pre-existing duplicate E-1324 rows at DictReader indices **1293-1295** (three rows, all run_id E-1324) precede E-1325 at index 1296. Do NOT change `experiments_run` to 3243 and do NOT delete the historical E-3243 row or the duplicate E-1324 rows (append-only ledger). `experiments_run` 1325 == last sequential E-row holds.\n\n'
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
    '1. Verify committed state as described above (reconcile `last_verified_head` to the actual verified HEAD at the start of Session ' + str(next_session) + ' if it differs from `' + new_head + '`; the Session ' + str(session) + ' handoff-update commit is the expected HEAD).\n'
    '2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).\n'
    '3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session ' + str(next_session + 1) + ' (exactly one §9), write `research/INITIAL_TASK_MESSAGE_' + str(next_session + 1) + '.md` for the agent after you.\n'
    '4. Update `research/campaign_state.json`: `current_session` ' + str(session) + '->' + str(next_session) + ', `next_session` ' + str(next_session) + '->' + str(next_session + 1) + ', `last_verified_head` `' + new_head + '`->actual verified HEAD at start of Session ' + str(next_session) + ' (reconciled), `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays ' + str(exp) + ').\n'
    '5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035.\n'
)

new_handoff = session_blocks_text + sec9 + '\n'
with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md updated")

# ---- Update campaign_state.json ----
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

# ---- Write initial task message for next session ----
msg = (
    f'# Initial Task Message — Session {next_session}\n\n'
    'Campaign ACCTCLOCK is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close). No further verification passes are required; maintain the handoff only.\n\n'
    f'Committed state to verify: `git fetch origin main` should show origin/main == HEAD == local at the commit that was HEAD at the start of Session {session} (`{new_head[:8]}`, the Session {session-1} handoff-update commit). Reconcile `last_verified_head` to the actual verified HEAD at the start of Session {next_session} (the Session {session} handoff-update commit created by this session), if it differs. `git status` clean. `research/campaign_state.json`: current_session {session}, next_session {next_session}, experiments_run {exp}, notes_count 10, last_verified_head {new_head}, status campaign_closed_parked_inconclusive.\n\n'
    f'Your task (Session {next_session}): verify committed state; reconcile last_verified_head to the actual verified HEAD at start of Session {next_session}; report park honestly; update handoff (rolling-10); bump campaign_state current {session}->{next_session}, next {next_session}->{next_session+1}, last_verified_head reconciled, updated_at now; write INITIAL_TASK_MESSAGE_{next_session+1}.md; commit & push. Do not append E-row. D-037 panel re-derivation: panel_v1.2.csv 141 rows, byte-identical, sha256 d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb; cohort gate MET (12>=12); all gates otherwise FAIL/frozen; PH-1 closed; results.md reports no results.\n'
)
with open(f'research/INITIAL_TASK_MESSAGE_{next_session}.md', 'w') as f:
    f.write(msg)

print("INITIAL_TASK_MESSAGE_" + str(next_session) + ".md written")
print("done; ts =", ts)