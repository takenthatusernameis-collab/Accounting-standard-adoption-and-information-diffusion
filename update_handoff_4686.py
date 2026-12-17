import json
import re
from datetime import datetime, timezone

old_head = "c7a9519ca73b7ccdeaa4b9c77aa10f9317ba4ab5"
new_head = "5c723b2570940abeb122251da2b989de35f22d9a"
short_new = new_head[:8]
session = 4686
next_session = 4687
exp = 1325
ts = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

# ---- Read current handoff ----
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

session_note = (
    "**Session %d note.** Verified committed state. `git fetch origin main` shows origin/main == HEAD == local at **%s** (full `%s`; verified HEAD at the start of Session %d; reconciled `last_verified_head` %s->**%s**). `git status` clean. `research/campaign_state.json` parsed with `json.load`; `current_session` %d->%d; `next_session` %d->%d; `last_verified_head` reconciled %s->**%s**; `updated_at` refreshed to %s. Gates unchanged; panel/ledger counts re-derived unchanged (panel_v1.2 141 rows/21 cols, 12 distinct non-empty timing_cohort values, 39 of 141 rows have non-empty timing_cohort (cohort gate MET 12>=12 per D-037), 0 `in_registered_panel=true` (141 pending), sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` and byte-identical rebuild via `scripts/build_panel.py` to /tmp/panel_rebuild_%d.csv; panel_v1.1 431 rows/19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A`/423 empty `T_A`; source ledger 100 data records last S-105; experiment ledger 1297 non-blank DictReader records last sequential row in file order E-1325 with pre-existing E-3243 anomaly at DictReader zero-based index 1020 intact). Campaign remains **CLOSED/PARKED/INCONCLUSIVE**. Rolling-10: prepended this note and dropped Session 4675 (blocks now %d, %d, %d, %d, %d, %d, %d, %d, %d, %d); exactly one §9 (now for Session %d); no E-row appended. `campaign_state.json`: `current_session` %d -> **%d**; `next_session` %d -> **%d**; `experiments_run` %d; `notes_count` 10; `last_verified_head` reconciled to %s; `updated_at` refreshed to %s; status `campaign_closed_parked_inconclusive`. No code changed. Gates unchanged. Campaign remains CLOSED/PARKED/INCONCLUSIVE - not validated, not rejected. Prior agent task complete; no gate advanced."
    % (session, short_new, new_head, session, old_head, new_head,
       session - 1, session, session, next_session, old_head, new_head, ts,
       session,
       session, session - 1, session - 2, session - 3, session - 4,
       session - 5, session - 6, session - 7, session - 8, session - 9,
       next_session,
       session - 1, session, session, next_session, exp, new_head, ts)
)

# ---- Parse into session blocks ----
lines = handoff_content.split('\n')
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

new_handoff = '\n\n'.join(clean(blk) for blk in session_blocks) + '\n'
with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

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

# ---- Rewrite §9 initial task message for next session (in HANDOFF.md) ----
with open('research/HANDOFF.md', 'r') as f:
    handoff = f.read()

sec9_marker = '## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT'
idx = handoff.find(sec9_marker)
if idx == -1:
    raise SystemExit('§9 marker not found in HANDOFF.md')
head = handoff[:idx]

sec9 = (
    '## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session %d)\n\n'
    '**Context.** This is the initial task message for Session %d, written by Session %d as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). No further verification passes are required; no action is required beyond maintaining the handoff.\n\n'
    '**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the Session %d handoff-update commit (see `git log --oneline -1`; reconcile `last_verified_head` to the actual verified HEAD at the start of Session %d, which should be that commit, if it differs). `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:\n'
    '- `current_session`: %d\n'
    '- `next_session`: %d\n'
    '- `experiments_run`: %d\n'
    '- `notes_count`: 10\n'
    '- `last_verified_head`: `%s` (reconcile to actual verified HEAD at start of Session %d if it differs)\n'
    '- `status`: `campaign_closed_parked_inconclusive`\n'
    '- `primary_estimand`: `inconclusive_by_construction`\n\n'
    '**Re-derive panel counts (D-037).** Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:\n\n'
    '```\n'
    'python3 scripts/build_panel.py --out /tmp/panel_rebuild_%d.csv\n'
    '# wrote 141 rows to /tmp/panel_rebuild_%d.csv\n'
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
    '**Source ledger:** `research/source_ledger.csv` — 100 data rows (csv.reader / DictReader records), last in file order and numeric max source_id **S-105** (S-01..S-99, S-105; S-100..S-104 absent).\n\n'
    '**Experiment ledger:** `research/experiment_ledger.csv` — last sequential row in file order: **E-1325**. 1330 non-header csv rows / 1297 non-blank records via `csv.DictReader` (33 blank rows are skipped by DictReader). Pre-existing out-of-sequence anomaly **E-3243** at DictReader zero-based index **1020** (equivalently csv.reader non-header index 1049; verified by direct re-derivation in Session 4668). Do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger). `experiments_run` 1325 == last sequential E-row holds.\n\n'
    '**Gates (frozen, no change):**\n'
    '- Cohort gate: **MET (12>=12 per D-037)**\n'
    '- Admitted treatment-firm count: **still 0 < 200 (FAIL)**\n'
    '- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**\n'
    '- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows\n\n'
    '**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand **inconclusive by construction**. **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.\n\n'
    '**Constraints:**\n'
    '- Only advance gates via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.\n'
    '- FCA root navigation (D-098) — closed, do not repeat unless the environment changes. No working RNS/filing path publishing an acceptance TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.\n\n'
    '**Your task (Session %d):**\n'
    '1. Verify committed state as described above (reconcile `last_verified_head` to the actual verified HEAD at the start of Session %d if it differs from `%s`).\n'
    '2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).\n'
    '3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session %d (exactly one §9), write `research/INITIAL_TASK_MESSAGE_%d.md` for the agent after you.\n'
    '4. Update `research/campaign_state.json`: `current_session` %d->%d, `next_session` %d->%d, `last_verified_head` `%s`->actual verified HEAD at start of Session %d (reconciled), `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays %d).\n'
    '5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035.\n'
    % (next_session, next_session, session,
       session, next_session,
       session, next_session, exp, new_head, next_session,
       next_session,
       next_session, next_session,
       next_session,
       next_session, next_session, next_session, session - 1, session,
       session, next_session, next_session - 1, next_session, next_session,
       new_head, next_session, next_session,
       next_session + 1, next_session + 1,
       session, next_session, next_session, next_session,
       next_session, new_head, next_session, exp)
)

new_handoff = head + sec9 + '\n'
with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

# ---- Write initial task message for next session ----
msg = (
    '# Initial Task Message — Session %d\n\n'
    'Campaign ACCTCLOCK is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close). No further verification passes are required; maintain the handoff only.\n\n'
    'Committed state to verify: `git fetch origin main` should show origin/main == HEAD == local at %s. `git status` clean. `research/campaign_state.json`: current_session %d, next_session %d, experiments_run %d, notes_count 10, last_verified_head %s, status campaign_closed_parked_inconclusive.\n\n'
    'Your task (Session %d): verify committed state; report park honestly; update handoff (rolling-10); bump campaign_state current %d->%d, next %d->%d, last_verified_head %s, updated_at now; write INITIAL_TASK_MESSAGE_%d.md; commit & push. Do not append E-row.\n'
    % (next_session, new_head, session, next_session, exp, new_head,
       next_session, session, next_session, session, next_session, new_head,
       next_session + 1)
)
with open('research/INITIAL_TASK_MESSAGE_%d.md' % next_session, 'w') as f:
    f.write(msg)

print("done; ts =", ts)
