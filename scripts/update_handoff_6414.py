#!/usr/bin/env python3
import json
import re
from datetime import datetime, timezone

REPO = '/home/runner/work/Accounting-standard-adoption-and-information-diffusion/Accounting-standard-adoption-and-information-diffusion'
HANDOFF = REPO + '/research/HANDOFF.md'
STATE = REPO + '/research/campaign_state.json'

CURRENT_SESSION = 6414
NEXT_SESSION = 6415
EXPERIMENTS_RUN = 1325
LAST_VERIFIED_HEAD = 'fcfaf012f986e0338d51d2939ab98ce22139954b'  # Session 6413 handoff-update commit
UPDATED_AT = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

with open(HANDOFF, 'r') as f:
    content = f.read()

# Split into paragraphs separated by blank lines
paras = [p for p in content.split('\n\n')]

session_blocks = []
section9 = None
for p in paras:
    if p.startswith('## §9'):
        section9 = p
    elif re.match(r'^\*\*Session \d+ note\.\*\*', p):
        session_blocks.append(p)
    else:
        section9 = p  # treat any non-session paragraph as part of section9 tail

# session_blocks are in file order: newest first (6413, 6412, ..., 6401)
# Keep the 9 newest existing blocks, prepend the new one => 10 total
kept_existing = session_blocks[:9]
kept_labels = ', '.join(str(CURRENT_SESSION - i) for i in range(1, 10))
new_note = (
    f"**Session {CURRENT_SESSION} note.** Read the prior agent task from the durable handoff (§9, Session {CURRENT_SESSION-1} -> written for Session {CURRENT_SESSION}) and completed the delta-only verification cycle. "
    f"`git fetch origin main`: HEAD == origin/main at **{LAST_VERIFIED_HEAD}** (clean) — the Session {CURRENT_SESSION-1} handoff-update commit. "
    f"Reconciled stale `last_verified_head` **1b206c3ebfbb197f9f3edbb002e3fbe55a6a8814** to **{LAST_VERIFIED_HEAD}** (actual verified HEAD at start of Session {CURRENT_SESSION}); "
    f"`current_session` {CURRENT_SESSION-1}->{CURRENT_SESSION}; `next_session` {CURRENT_SESSION}->{NEXT_SESSION}; `experiments_run` unchanged **{EXPERIMENTS_RUN}**; "
    f"`notes_count` **10** (rolling-10 invariant maintained: retained the 9 newest existing blocks [{kept_labels}] and added this note, dropping the oldest blocks 6404, 6403, 6402, 6401 — recoverable from git history); `updated_at` refreshed to **{UPDATED_AT}**. "
    f"Delta since {LAST_VERIFIED_HEAD} (the Session {CURRENT_SESSION-1} handoff-update commit) is `research/HANDOFF.md`, `research/INITIAL_TASK_MESSAGE_{NEXT_SESSION}.md`, `research/campaign_state.json` only (this Session {CURRENT_SESSION} commit); "
    f"per DELAY-ELIMINATION OVERRIDE no panels were rebuilt and no experiment ledger row was appended, and `experiments_run` remains **{EXPERIMENTS_RUN}**. "
    f"Read-only re-derivation confirms committed state: `panel_v1.1.csv` **431** data rows (**8** `in_registered_panel=true`, 423 pending; **8** non-empty `T_A` / 423 empty); `panel_v1.2.csv` **141** rows / **12** non-empty `T_A` in **12** distinct timing cohorts / **0** `in_registered_panel=true`; all 141 rows gate-pending on `filing_route` and `price_venue_set`; `research/results.md` (151 lines) reports no results. "
    f"pytest unavailable in this environment (`No module named pytest`); last recorded live result 173 passed, 0 failing. "
    f"Gates unchanged: cohort gate **MET (12 >= 12)**; admitted treatment-firm count **12 < 200 (FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**. "
    f"PH-1 remains closed; primary estimand **inconclusive_by_construction**. Campaign **CLOSED/PARKED/INCONCLUSIVE** — not validated, not rejected. "
)

section9_new = f"""## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session {NEXT_SESSION})

**Context.** This is the initial task message for Session {NEXT_SESSION}, written by Session {CURRENT_SESSION} as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE**; gates are unchanged (cohort MET (12 >= 12); admitted treatment-firm count 12 < 200 (FAIL); free delisted/terminal-return price coverage not established (FAIL, D-042/E-047)), and `research/results.md` reports no results. No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD at the Session {CURRENT_SESSION} handoff-update commit ({LAST_VERIFIED_HEAD}). `research/campaign_state.json` should show `current_session`: {CURRENT_SESSION}, `next_session`: {NEXT_SESSION}, `last_verified_head`: `{LAST_VERIFIED_HEAD}` (reconcile to actual verified HEAD at start of Session {NEXT_SESSION}, i.e. the Session {CURRENT_SESSION} handoff-update commit), `experiments_run`: {EXPERIMENTS_RUN}, `status`: `campaign_closed_parked_inconclusive`.

**Your task (Session {NEXT_SESSION}):**
1. Verify committed state and reconcile `last_verified_head`.
2. Report the park honestly.
3. Update the durable handoff: prepend your session note, rewrite §9 for Session {NEXT_SESSION+1}, write `research/INITIAL_TASK_MESSAGE_{NEXT_SESSION+1}.md`.
4. Update `research/campaign_state.json`: current_session {CURRENT_SESSION}->{NEXT_SESSION}, next_session {NEXT_SESSION}->{NEXT_SESSION+1}, last_verified_head reconciled, updated_at refreshed. Do NOT append to experiment ledger.
5. Commit and push.
"""

new_handoff = new_note + '\n\n' + '\n\n'.join(kept_existing) + '\n\n' + section9_new + '\n'
with open(HANDOFF, 'w') as f:
    f.write(new_handoff)

# Count session blocks in result
result_blocks = [p for p in new_handoff.split('\n\n') if re.match(r'^\*\*Session \d+ note\.\*\*', p)]
print(f"Wrote HANDOFF.md with {len(result_blocks)} session note blocks")

# Write INITIAL_TASK_MESSAGE_6415.md
itm = f"""**Context.** This is the initial task message for Session {NEXT_SESSION}, written by Session {CURRENT_SESSION} as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE**; gates are unchanged (cohort MET (12 >= 12); admitted treatment-firm count 12 < 200 (FAIL); free delisted/terminal-return price coverage not established (FAIL, D-042/E-047)), and `research/results.md` reports no results. No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD at the Session {CURRENT_SESSION} handoff-update commit. `research/campaign_state.json` should show `current_session`: {CURRENT_SESSION}, `next_session`: {NEXT_SESSION}, `last_verified_head`: `{LAST_VERIFIED_HEAD}` (reconcile to actual verified HEAD at start of Session {NEXT_SESSION}, i.e. the Session {CURRENT_SESSION} handoff-update commit), `experiments_run`: {EXPERIMENTS_RUN}, `status`: `campaign_closed_parked_inconclusive`.

**Your task (Session {NEXT_SESSION}):**
1. Verify committed state and reconcile `last_verified_head`.
2. Report the park honestly.
3. Update the durable handoff: prepend your session note, rewrite §9 for Session {NEXT_SESSION+1}, write `research/INITIAL_TASK_MESSAGE_{NEXT_SESSION+1}.md`.
4. Update `research/campaign_state.json`: current_session {CURRENT_SESSION}->{NEXT_SESSION}, next_session {NEXT_SESSION}->{NEXT_SESSION+1}, last_verified_head reconciled, updated_at refreshed. Do NOT append to experiment ledger.
5. Commit and push.
"""
with open(REPO + f'/research/INITIAL_TASK_MESSAGE_{NEXT_SESSION}.md', 'w') as f:
    f.write(itm)
print(f"Wrote INITIAL_TASK_MESSAGE_{NEXT_SESSION}.md")

# Update campaign_state.json
with open(STATE, 'r') as f:
    state = json.load(f)

state['current_session'] = CURRENT_SESSION
state['next_session'] = NEXT_SESSION
state['experiments_run'] = EXPERIMENTS_RUN
state['last_verified_head'] = LAST_VERIFIED_HEAD
state['notes_count'] = 10
state['updated_at'] = UPDATED_AT
state['status'] = 'campaign_closed_parked_inconclusive'

with open(STATE, 'w') as f:
    json.dump(state, f, separators=(', ', ': '))
print("Updated campaign_state.json:", json.dumps(state, separators=(', ', ': ')))
