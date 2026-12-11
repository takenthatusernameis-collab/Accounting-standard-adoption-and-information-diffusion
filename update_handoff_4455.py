#!/usr/bin/env python3
import json
import re
from datetime import datetime

# Read current HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

# Current HEAD (Session 4454 commit)
current_head = "53cb9d05a36f8424ae2c1afda9dc0df1d54708b0"
prev_verified_head = "8aceba5aa1766921bcea3e4865eb309280f0deb7"  # Session 4454 handoff commit
now_iso = datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')

# Session 4455 note
session_note = f"""**Session 4455 note.** Read prior task (§9, Session 4454 -> written for Session 4455; `research/INITIAL_TASK_MESSAGE_4455.md`) and completed cycle. `git fetch origin main` shows origin/main == HEAD == local at **{current_head}** (the Session 4454 commit; §9 referenced {prev_verified_head}, the stale pre-4455/Session 4454 HEAD reference; {current_head} is the actual verified HEAD on local main). `git status` clean. `research/campaign_state.json` parsed with `json.load`; `current_session` 4454->4455; `next_session` 4455->4456; `experiments_run` unchanged **1325**; `notes_count` **10**; `last_verified_head` reconciled **{prev_verified_head}->{current_head}** (consistent with verified HEAD at session start); `updated_at` refreshed to {now_iso}. Gates unchanged: cohort gate **MET (12>=12)**; admitted treatment-firm count **still 0 < 200 (FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**. Panel counts re-derived: `panel_v1.2.csv` 141 rows/21 cols, 12 cohorts (`timing_cohort`), 12 non-empty `T_A`/129 empty, 0 `in_registered_panel=true`; `panel_v1.1.csv` 431 rows/19 cols, 423 empty `T_A`; rebuild byte-identical sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`. Source ledger 100 data rows (101 non-blank lines incl. header; 100 logical CSV records) max S-99. Experiment ledger 1298 non-blank lines (incl. header), last E-1325, anomaly E-3243 first at non-blank index 1050. Campaign remains **CLOSED/PARKED/INCONCLUSIVE**; no E-row appended. Rolling-10 maintained at exactly 10 note blocks."""

# Split into session blocks only (stop at first §9)
section9_match = re.search(r'\n## §9', handoff_content)
if section9_match:
    session_content = handoff_content[:section9_match.start()]
else:
    session_content = handoff_content

# Extract session blocks using regex (each block starts with **Session XXXX note.**)
session_blocks = re.split(r'(?=\*\*Session \d+ note\.\*\*)', session_content.strip())
session_blocks = [b.strip() for b in session_blocks if b.strip()]

print(f"Extracted {len(session_blocks)} session blocks")

# Keep first 9 (most recent 9: 4454 down to 4446), drop oldest (4445)
session_blocks = session_blocks[:9]

# Prepend new session note (makes 10 total)
new_handoff = session_note + '\n\n' + '\n\n'.join(session_blocks) + '\n\n'

# Add the §9 section for Session 4456 (only one §9)
section_9 = f"""## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 4456)

**Context.** Campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close). No further verification passes are required; maintain the handoff only.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at **{current_head}** (the Session 4455 verified HEAD at the start of Session 4456; reconcile `last_verified_head` to the actual verified HEAD if it differs). `git status` clean. `research/campaign_state.json`: current_session 4455, next_session 4456, experiments_run 1325, notes_count 10, last_verified_head {current_head}, status campaign_closed_parked_inconclusive.

**Your task (Session 4456):** verify committed state; report park honestly; update handoff (rolling-10, exactly one §9); bump campaign_state current 4455->4456, next 4456->4457, last_verified_head {current_head}->actual verified HEAD at start of Session 4456 (reconciled), updated_at now; write INITIAL_TASK_MESSAGE_4457.md; commit & push. Do not append E-row.
"""

new_handoff += section_9 + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md updated")

# Update campaign_state.json
with open('research/campaign_state.json', 'r') as f:
    campaign_state = json.load(f)

campaign_state['current_session'] = 4455
campaign_state['next_session'] = 4456
campaign_state['last_verified_head'] = current_head
campaign_state['updated_at'] = now_iso

with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))

print("campaign_state.json updated")

# Write INITIAL_TASK_MESSAGE_4456.md
initial_task = f"""# Initial Task Message for Session 4456

**Context.** This is the initial task message for Session 4456, written by Session 4455 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at **{current_head}**. `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:
- `current_session`: 4455
- `next_session`: 4456
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: `{current_head}`
- `status`: `campaign_closed_parked_inconclusive`
- `primary_estimand`: `inconclusive_by_construction`

**Re-derive panel counts (D-037).** Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module. Confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:
```bash
python3 scripts/build_panel.py --out /tmp/panel_rebuild_4456.csv
cmp /tmp/panel_rebuild_4456.csv research/panel_v1.2.csv
```
Expected: 141 rows, byte-identical, sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`.

**Panel_v1.2.csv expected derived counts:**
- 141 data rows / 21 cols
- 12 distinct non-empty `timing_cohort` (cohort gate MET 12>=12)
- 0 `in_registered_panel=true` (141 pending)
- 12 non-empty `T_A` / 129 empty `T_A`

**Panel_v1.1.csv expected derived counts:**
- 431 data rows / 19 cols
- 8 `in_registered_panel=true`
- 423 empty `T_A`

**Source ledger:** `research/source_ledger.csv` — 100 data rows, max source_id **S-99**.

**Experiment ledger:** `research/experiment_ledger.csv` — 1297 non-blank data rows (via `csv.reader`, not `DictReader` — embedded newlines in quoted fields). Last sequential row in file order: **E-1325**. Pre-existing out-of-sequence anomaly **E-3243** at index 1050 — do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger). `experiments_run` 1325 == last E-row holds.

**Gates (frozen, no change):**
- Cohort gate: **MET (12>=12)**
- Admitted treatment-firm count: **still 0 < 200 (FAIL)**
- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**
- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows

**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand **inconclusive by construction**. **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

**Constraints:**
- Only advance gates via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
- FCA root navigation (D-098) — closed, do not repeat unless the environment changes. No working RNS/filing path publishing an acceptance TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

**Your task (Session 4456):**
1. Verify committed state as described above.
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session 4457, write `research/INITIAL_TASK_MESSAGE_4456.md`.
4. Update `research/campaign_state.json`: `current_session` 4455->4456, `next_session` 4456->4457, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035.
"""

with open('research/INITIAL_TASK_MESSAGE_4456.md', 'w') as f:
    f.write(initial_task)

print("INITIAL_TASK_MESSAGE_4456.md written")