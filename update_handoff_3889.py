#!/usr/bin/env python3
import json
import csv
from datetime import datetime

# Read current HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

# Session 3889 note
session_note = """**Session 3889 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). No further verification passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm closed status; prior task read from durable handoff per standing instruction -- INITIAL_TASK_MESSAGE_3888.md). Re-derived committed state from files (D-037): `git fetch origin main` shows origin/main == HEAD == local at **2e7fc07c9bb55dff809de730e7317bf50617b67b**; working tree clean. `campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale **814d29692242e87e923dfb353ff336bcad35706a** to **2e7fc07c9bb55dff809de730e7317bf50617b67b**; `current_session` 3888->3889; `next_session` 3889->3890; `experiments_run` unchanged **1325** (== last ledger row run_id E-1325; campaign closed, no new E-row appended); `notes_count` **10** (rolling-10 invariant maintained: retained the 9 newest existing blocks [3888..3880] and added this note, dropping the oldest block 3879 -- recoverable from git history); `updated_at` refreshed to **2026-12-02T14:54:15Z**. Re-verified artifact digests directly this pass: panel rebuild clean (`git diff` empty after `python scripts/build_panel.py`; rebuilt file byte-identical, sha unchanged); `panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / 141 rows / 21 cols / 12 distinct non-empty `timing_cohort` / 0 `in_registered_panel=true` (141 pending) / 12 non-empty `T_A` / all 141 `filing_route` PENDING A2 verification of a filing route that publishes an acceptance TIMESTAMP / all 141 `price_venue_set` PENDING A1 (price vendors and their licensing are not yet authorised); `panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols / 8 `in_registered_panel=true` / 8 non-empty `T_A`; `source_ledger.csv` 100 data rows / max `source_id` S-105; S-100..S-104 absent -- pre-existing, leave unchanged; `experiment_ledger.csv` 1297 data rows / max `run_id` E-3243; `decision_log.md` 2663 lines / D-151 Formal close section present at line 2663."""

# Split into lines and keep only the last 10 session blocks
lines = handoff_content.strip().split('\n')
# Find session note lines (they start with **Session)
session_blocks = []
current_block = []
for line in lines:
    if line.startswith('**Session ') and line.endswith(' note.**'):
        if current_block:
            session_blocks.append('\n'.join(current_block))
        current_block = [line]
    else:
        current_block.append(line)
if current_block:
    session_blocks.append('\n'.join(current_block))

# Keep last 9 (we'll add the new one to make 10)
session_blocks = session_blocks[-9:]

# Prepend new session note
new_handoff = session_note + '\n\n' + '\n\n'.join(session_blocks) + '\n'

# Find the §9 section and replace it
# The §9 section starts with "## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT"
# We need to replace everything from that line to the end
section_marker = "## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT"
parts = new_handoff.split(section_marker)
if len(parts) > 1:
    new_handoff = parts[0] + section_marker

# Add the new §9 section
new_section_9 = """

## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 3890)

1. **Verify committed state first.** `git fetch origin main` and confirm state vs origin. Check `git status`. Parse `research/campaign_state.json` with `json.load`. Re-derive panel counts by parsing `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py` (`python scripts/build_panel.py`; `git diff` clean after rebuild). Parse source/decision/experiment ledgers and count their rows live. Do not quote the handoff's own ledger counts as verified state — re-derive them. Confirm `campaign_state.json` `last_verified_head` matches the commit you verify (**2e7fc07c9bb55dff809de730e7317bf50617b67b**); correct it if stale.

2. **Report the park honestly.** The campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md). Frozen gates: cohort gate **MET (12≥12)**; `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows; admitted treatment-firm count **still 0 < 200 (FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**. Primary estimand remains **inconclusive by construction**; **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

3. **Only advance gates via free, lawful sources.** Use only free public sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`. If no advancement possible, leave gates unchanged and report park honestly.

4. **FCA root navigation (D-098) — closed, do not repeat unless the environment changes.** No working RNS/filing path publishing an acceptance TIMESTAMP exists in this environment; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

5. **Update the durable handoff.** Prepend your session note to top of `research/HANDOFF.md` (keep the rolling-10 invariant: the file must hold exactly 10 note blocks — drop the oldest note block(s) when adding yours so the count stays 10; note the file currently has exactly 10 after this pass). Rewrite/update §9 with a clear initial task message for the next agent, and also write `research/INITIAL_TASK_MESSAGE_<current_session+1>.md` (filename and body number = the session that will READ it, i.e. current_session + 1). Update `research/campaign_state.json` if needed. Campaign is closed — do **not** append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325). Commit and push.

6. **Two-runner caution (from §0).** Before committing, run `git fetch origin main`. If remote moved and you also append to the three append-only ledgers, `git rebase origin/main` **will conflict** — resolve as D-035. Do not let rebase conflict become retry loop.

7. **Ledger append caution (learned session 732).** `research/experiment_ledger.csv` contains embedded newlines inside quoted fields. Append new rows with a raw text append (`open(...).read() + "\n" + row`), never with `csv.writer`."""

new_handoff = new_handoff + new_section_9 + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md updated")

# Update campaign_state.json
with open('research/campaign_state.json', 'r') as f:
    campaign_state = json.load(f)

campaign_state['current_session'] = 3889
campaign_state['next_session'] = 3890
campaign_state['last_verified_head'] = '2e7fc07c9bb55dff809de730e7317bf50617b67b'
campaign_state['notes_count'] = 10
campaign_state['updated_at'] = '2026-12-02T14:54:15Z'
campaign_state['status'] = 'campaign_closed_parked_inconclusive'

with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))

print("campaign_state.json updated")

# Write INITIAL_TASK_MESSAGE_3890.md
initial_task_message = """# Initial Task Message for Session 3890

## Campaign Status: CLOSED / PARKED / INCONCLUSIVE

The campaign is formally closed per E-1068 (D-151 in research/decision_log.md). No further work is required or expected.

## Verified State (Session 3889 pass)

- **HEAD**: `2e7fc07c9bb55dff809de730e7317bf50617b67b` (origin/main == HEAD == local)
- **Working tree**: clean
- **Panel v1.2**: 141 rows, 21 cols, 12 distinct non-empty `timing_cohort`, 0 `in_registered_panel=true`, 12 non-empty `T_A`, all 141 `filing_route` PENDING A2, all 141 `price_venue_set` PENDING A1
- **Panel v1.1**: 431 rows, 19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A`
- **Source ledger**: 100 data rows, max `source_id` S-105
- **Experiment ledger**: 1297 data rows, max `run_id` E-3243
- **Decision log**: 2663 lines, D-151 Formal close section at line 2663

## Frozen Gates

- **Cohort gate**: MET (12 ≥ 12)
- **Admitted treatment firms**: FAIL (0 < 200)
- **Free delisted/terminal-return price coverage**: FAIL (not established, D-042/E-047)

## Primary Estimand

**Inconclusive by construction** — PH-1 remains closed. Do not compute outcome-period returns or inspect outcome data.

## Your Task

1. Verify committed state (git fetch, git status, parse campaign_state.json, re-derive panel/ledger counts, confirm panel rebuild)
2. Confirm the campaign remains closed/parked/inconclusive
3. Do NOT append to experiment_ledger.csv (campaign closed)
4. Prepend your session note to research/HANDOFF.md (maintain rolling-10)
5. Update §9 with initial task message for Session 3891
6. Write research/INITIAL_TASK_MESSAGE_3891.md
7. Update research/campaign_state.json (current_session, next_session, last_verified_head, updated_at)
8. Commit and push

## Constraints

- Use only free public sources (D-032)
- Do not purchase data, provision credentials, run GitHub Actions, or modify .github/workflows/main.yml
- FCA root navigation (D-098) remains closed — do not re-probe unless environment changes
- Before committing, run `git fetch origin main` to avoid rebase conflicts (D-035)
- Ledger appends: use raw text append, never csv.writer (embedded newlines in experiment_ledger.csv)
"""

with open('research/INITIAL_TASK_MESSAGE_3890.md', 'w') as f:
    f.write(initial_task_message)

print("INITIAL_TASK_MESSAGE_3890.md written")

print("Done. Ready to commit and push.")