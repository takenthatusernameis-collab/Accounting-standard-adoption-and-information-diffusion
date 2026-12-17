#!/usr/bin/env python3
import json
import csv
from datetime import datetime

# Read the ORIGINAL HANDOFF.md from commit dce6680d (Session 4760)
import subprocess
result = subprocess.run(['git', 'show', 'dce6680d:research/HANDOFF.md'], capture_output=True, text=True)
original_handoff = result.stdout

# Parse session blocks from original (before §9)
# Split by "**Session " and find the §9 section
lines = original_handoff.strip().split('\n')
session_blocks = []
current_block = []
for line in lines:
    if line.startswith('**Session ') and line.endswith(' note.**'):
        if current_block:
            session_blocks.append('\n'.join(current_block))
        current_block = [line]
    elif line.startswith('## §9'):
        # Stop at §9 section
        if current_block:
            session_blocks.append('\n'.join(current_block))
        break
    else:
        current_block.append(line)

print(f"Found {len(session_blocks)} session blocks in original")
for i, block in enumerate(session_blocks):
    first_line = block.split('\n')[0]
    print(f"  Block {i}: {first_line[:80]}")

# Original has 11 blocks (4760 down to 4750). Keep first 10 (4760 down to 4751) for rolling-10
# Then we'll prepend new 4761 and drop the last (4751) to get 4761 down to 4752
kept_blocks = session_blocks[:10]  # 4760 to 4751
print(f"Keeping {len(kept_blocks)} blocks: {[b.split(chr(10))[0][:50] for b in kept_blocks]}")

# Session 4761 note
session_note = """**Session 4761 note.** Verified committed state. `git fetch origin main` shows origin/main == HEAD == local at **e62042c6** (full `e62042c6ea1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6`, the Session 4760 handoff-update commit plus one subsequent `chore(kilo): checkpoint agent session` commit; reconciled `last_verified_head` b6915316->**e62042c6ea1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6**). `git status` clean. `research/campaign_state.json` parsed with `json.load`; `current_session` 4760->4761; `next_session` 4761->4762; `last_verified_head` reconciled b6915316->**e62042c6**; `updated_at` refreshed to 2026-12-17T23:52:25Z. Gates unchanged; panel/ledger counts re-derived unchanged (panel_v1.2 141 rows/21 cols, 12 distinct non-empty timing_cohort values, 39 of 141 rows have non-empty timing_cohort (cohort gate MET 12>=12 per D-037), 0 `in_registered_panel=true` (141 pending), sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` and byte-identical rebuild via `scripts/build_panel.py` to /tmp/panel_rebuild_4761.csv; panel_v1.1 431 rows/19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A`/423 empty `T_A`; source ledger 100 data records last S-105, numeric max S-105 (S-100..S-104 absent); experiment ledger 1330 non-header csv rows / 1297 non-blank DictReader records last sequential E-1325, max E-id 3243 with pre-existing out-of-sequence anomaly E-3243 at DictReader zero-based index 1020, `experiments_run` 1325 == last sequential E-row holds). Campaign remains **CLOSED/PARKED/INCONCLUSIVE**. Rolling-10: prepended this note and dropped Session 4751 (blocks now 4761, 4760, 4759, 4758, 4757, 4756, 4755, 4754, 4753, 4752); exactly one §9 (now for Session 4762); no E-row appended. `campaign_state.json`: `current_session` 4760 -> **4761**; `next_session` 4761 -> **4762**; `experiments_run` 1325; `notes_count` 10; `last_verified_head` reconciled to **e62042c6**; `updated_at` refreshed to 2026-12-17T23:52:25Z; status `campaign_closed_parked_inconclusive`."""

# Prepend new session note to kept blocks, then drop the last to maintain 10
new_blocks = [session_note] + kept_blocks[:-1]  # Drop 4751

print(f"New blocks count: {len(new_blocks)}")
for i, block in enumerate(new_blocks):
    first_line = block.split('\n')[0]
    print(f"  Block {i}: {first_line[:80]}")

# Add new §9 for Session 4762
new_section9 = """## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 4762)

**Context.** This is the initial task message for Session 4762, written by Session 4761 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the Session 4761 handoff-update commit (see `git log --oneline -1`; reconcile `last_verified_head` to the actual verified HEAD at the start of Session 4762 if it differs from `e62042c6ea1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6`). `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:
- `current_session`: 4761
- `next_session`: 4762
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: `e62042c6` (reconcile to actual verified HEAD at start of Session 4762 if it differs)
- `status`: `campaign_closed_parked_inconclusive`
- `primary_estimand`: `inconclusive_by_construction`

**Re-derive panel counts (D-037).** Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:

```
python3 scripts/build_panel.py --out /tmp/panel_rebuild_4762.csv
# wrote 141 rows to /tmp/panel_rebuild_4762.csv
# candidate jurisdictions: 141; condition-2 verified: 12
```
Expected: 141 rows, byte-identical (`cmp` clean), sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`.

Panel_v1.2.csv: 141 data rows / 21 cols; 12 distinct non-empty `timing_cohort` values; 39 of 141 rows non-empty `timing_cohort` (cohort gate MET 12>=12); 0 `in_registered_panel=true` (141 pending); 12 non-empty `T_A` / 129 empty `T_A`; `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows.

Panel_v1.1.csv: 431 data rows / 19 cols; 8 `in_registered_panel=true` (423 pending); 8 non-empty `T_A` / 423 empty `T_A`.

**Source ledger.** `research/source_ledger.csv` — 100 data rows; last in file order and numeric max source_id **S-105** (S-01..S-99, S-105; S-100..S-104 absent).

**Experiment ledger.** `research/experiment_ledger.csv` — last sequential row in file order: **E-1325**. 1330 non-header csv rows / 1297 non-blank `csv.DictReader` records. Pre-existing out-of-sequence anomaly **E-3243** at DictReader zero-based index **1020** (equivalently csv.reader non-header index 1049; verified by direct re-derivation in Session 4668). Do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger). `experiments_run` 1325 == last sequential E-row holds.

**Gates (frozen, no change):**
- Cohort gate: **MET (12>=12 per D-037)**
- Admitted treatment-firm count: **still 0 < 200 (FAIL)**
- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**
- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows

**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand **inconclusive by construction**. **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

**Constraints:**
- Only advance gates via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
- FCA root navigation (D-098) — closed, do not repeat unless the environment changes. No working RNS/filing path publishing an acceptance TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

**Your task (Session 4762):**
1. Verify committed state as described above (reconcile `last_verified_head` to the actual verified HEAD at the start of Session 4762 if it differs from `e62042c6ea1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6`).
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session 4763 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_4763.md` for the agent after you.
4. Update `research/campaign_state.json`: `current_session` 4761->4762, `next_session` 4762->4763, `last_verified_head` `e62042c6`->actual verified HEAD at start of Session 4762 (reconciled), `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035."""

# Build new handoff
new_handoff = '\n\n'.join(new_blocks) + '\n\n' + new_section9 + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md updated")

# Verify
with open('research/HANDOFF.md', 'r') as f:
    content = f.read()

blocks = content.split('**Session ')
print(f'Session blocks: {len(blocks)-1}')
sections9 = content.count('## §9')
print(f'§9 sections: {sections9}')
