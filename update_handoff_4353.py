#!/usr/bin/env python3
import json
from datetime import datetime, timezone

# Read current HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

# Session 4353 note
session_note = """**Session 4353 note.** Read prior task (§9, Session 4352 -> written for Session 4353; `research/INITIAL_TASK_MESSAGE_4353.md`) and completed cycle. `git fetch origin main` shows origin/main == HEAD == local at **b8ec5e3fc4f96fd2291c10b715fdc5fdb4b3e00f**; `git status` clean. Delta a0fed2d2..HEAD is checkpoint/helper-scripts only (fix_handoff*.py, update_handoff_4352.py) — no gate-evidence mutation. `research/campaign_state.json` parsed with `json.load`; reconciled `last_verified_head` 05b07459->b8ec5e3f (consistent with verified HEAD). `current_session` 4352->4353; `next_session` 4353->4354; `experiments_run` unchanged **1325**; `notes_count` **10**; `updated_at` refreshed to 2026-12-09T10:33:45Z. Gates unchanged: cohort gate **MET (12>=12)**; admitted treatment-firm count **still 0 < 200 (FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**. Campaign remains **CLOSED/PARKED/INCONCLUSIVE**; no E-row appended. Re-derived committed state (D-037): `panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / **141** data rows / **21** cols / **12** distinct non-empty `timing_cohort` (cohort gate MET 12>=12) / **0** `in_registered_panel=true` (141 pending) / **12** non-empty `T_A` / **129** empty `T_A`; byte-identical rebuild via `scripts/build_panel.py`. `panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / **431** data rows / **19** cols / **8** `in_registered_panel=true` / **423** empty `T_A`. `source_ledger.csv` **100** data rows, max source_id **S-99**. `experiment_ledger.csv` **1298** non-blank data rows (via `csv.reader`), last sequential row in file order **E-1325**; pre-existing out-of-sequence `E-3243` anomaly at index 1021 left unmodified (append-only ledger)."""

# Split into session blocks: a new block starts at each line beginning with '**Session '
lines = handoff_content.strip().split('\n')
session_blocks = []
current_block = []
for line in lines:
    if line.startswith('**Session '):
        if current_block:
            session_blocks.append('\n'.join(current_block))
        current_block = [line]
    else:
        current_block.append(line)
if current_block:
    session_blocks.append('\n'.join(current_block))

# Keep last 9 most-recent (file is newest-first, so keep first 9); drop oldest (Session 4343)
session_blocks = session_blocks[:9]

# Prepend new session note
new_handoff = session_note + '\n\n' + '\n\n'.join(session_blocks) + '\n\n'

# Add the §9 section for Session 4354
section_9 = """## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 4354)

**Context.** Campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close). No further verification passes are required; maintain the handoff only.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at **b8ec5e3fc4f96fd2291c10b715fdc5fdb4b3e00f**. `git status` clean. `research/campaign_state.json`: current_session 4353, next_session 4354, experiments_run 1325, notes_count 10, last_verified_head b8ec5e3fc4f96fd2291c10b715fdc5fdb4b3e00f, status campaign_closed_parked_inconclusive.

**Your task (Session 4354):** verify committed state; report park honestly; update handoff (rolling-10); bump campaign_state current 4353->4354, next 4354->4355, last_verified_head b8ec5e3fc4f96fd2291c10b715fdc5fdb4b3e00f, updated_at now; write INITIAL_TASK_MESSAGE_4354.md; commit & push. Do not append E-row."""

new_handoff += section_9 + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md updated")

# Update campaign_state.json
with open('research/campaign_state.json', 'r') as f:
    campaign_state = json.load(f)

campaign_state['current_session'] = 4353
campaign_state['next_session'] = 4354
campaign_state['last_verified_head'] = 'b8ec5e3fc4f96fd2291c10b715fdc5fdb4b3e00f'
campaign_state['updated_at'] = '2026-12-09T10:33:45Z'

with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))

print("campaign_state.json updated")

# Write INITIAL_TASK_MESSAGE_4354.md
initial_task = """# Initial Task Message for Session 4354

**Context.** This is the initial task message for Session 4354, written by Session 4353 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at **b8ec5e3fc4f96fd2291c10b715fdc5fdb4b3e00f**. `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:
- `current_session`: 4353
- `next_session`: 4354
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: `b8ec5e3fc4f96fd2291c10b715fdc5fdb4b3e00f`
- `status`: `campaign_closed_parked_inconclusive`
- `primary_estimand`: `inconclusive_by_construction`

**Re-derive panel counts (D-037).** Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module. Confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:
```bash
python3 scripts/build_panel.py --out /tmp/panel_rebuild_4354.csv
cmp /tmp/panel_rebuild_4354.csv research/panel_v1.2.csv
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

**Experiment ledger:** `research/experiment_ledger.csv` — 1298 non-blank data rows (via `csv.reader`, not `DictReader` — embedded newlines in quoted fields). Last sequential row in file order: **E-1325**. Pre-existing out-of-sequence anomaly **E-3243** at index 1021 — do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger). `experiments_run` 1325 == last E-row holds.

**Gates (frozen, no change):**
- Cohort gate: **MET (12>=12)**
- Admitted treatment-firm count: **still 0 < 200 (FAIL)**
- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**
- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows

**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand **inconclusive by construction**. **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

**Constraints:**
- Only advance gates via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
- FCA root navigation (D-098) — closed, do not repeat unless the environment changes. No working RNS/filing path publishing an acceptance TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

**Your task (Session 4354):**
1. Verify committed state as described above.
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session 4355, write `research/INITIAL_TASK_MESSAGE_4354.md`.
4. Update `research/campaign_state.json`: `current_session` 4353->4354, `next_session` 4354->4355, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035."""

with open('research/INITIAL_TASK_MESSAGE_4354.md', 'w') as f:
    f.write(initial_task)

print("INITIAL_TASK_MESSAGE_4354.md written")
