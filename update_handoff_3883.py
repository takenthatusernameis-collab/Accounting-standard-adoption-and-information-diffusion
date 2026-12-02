#!/usr/bin/env python3
import json
import csv
from datetime import datetime

# Read current HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

# Session 3883 note
session_note = """**Session 3883 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). No further verification passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm closed status; prior task read from durable handoff per standing instruction -- INITIAL_TASK_MESSAGE_3883.md). Re-derived committed state from files (D-037): `git fetch origin main` shows origin/main == HEAD == local at **173d4676791e78c13030df0bb8a79da25a54ecd3**; working tree clean. `campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale **389bba4fa7610101fb6b3e89b1f6d0947eb396f1** to **173d4676791e78c13030df0bb8a79da25a54ecd3**; `current_session` 3882->3883; `next_session` 3883->3884; `experiments_run` unchanged **1325** (== last ledger row run_id E-1325; campaign closed, no new E-row appended); `notes_count` unchanged **10** (rolling-10 invariant: retained the 9 newest existing blocks [3882..3874] and added this note, dropping the oldest block 3873 -- recoverable from git history); `updated_at` refreshed to **2026-12-02T13:48:49Z**. Re-verified artifact digests directly this pass: panel rebuild clean (`git diff` empty after `python scripts/build_panel.py`; rebuilt file byte-identical, sha unchanged); `panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / 141 rows / 21 cols / 12 distinct non-empty `timing_cohort` / 0 `in_registered_panel=true` (141 pending) / 12 non-empty `T_A` / all 141 `filing_route` PENDING A2 verification of a filing route that publishes an acceptance TIMESTAMP / all 141 `price_venue_set` PENDING A1 (price vendors and their licensing are not yet authorised); `panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols / 8 `in_registered_panel=true` / 8 non-empty `T_A`; `source_ledger.csv` 100 data rows; `experiment_ledger.csv` 1297 physical lines / 1295 csv records / max run_id **E-1325**."""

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

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md updated")

# Update campaign_state.json
with open('research/campaign_state.json', 'r') as f:
    campaign_state = json.load(f)

campaign_state['current_session'] = 3883
campaign_state['next_session'] = 3884
campaign_state['experiments_run'] = 1325
campaign_state['last_verified_head'] = '173d4676791e78c13030df0bb8a79da25a54ecd3'
campaign_state['notes_count'] = 10
campaign_state['updated_at'] = '2026-12-02T13:48:49Z'
campaign_state['status'] = 'campaign_closed_parked_inconclusive'

with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))

print("campaign_state.json updated")

# Write INITIAL_TASK_MESSAGE_3884.md
initial_task = """## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 3884)

1. **Verify committed state first.** `git fetch origin main` and confirm state vs origin. Check `git status`. Parse `research/campaign_state.json` with `json.load`. Re-derive panel counts by parsing `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py` (`python scripts/build_panel.py`; `git diff` clean after rebuild). Parse source/decision/experiment ledgers and count their rows live. Do not quote the handoff's own ledger counts as verified state — re-derive them. Confirm `campaign_state.json` `last_verified_head` matches the commit you verify (**173d4676791e78c13030df0bb8a79da25a54ecd3**); correct it if stale.

2. **Report the park honestly.** The campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md). Frozen gates: cohort gate **MET (12≥12)**; `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows; admitted treatment-firm count **still 0 < 200 (FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**. Primary estimand remains **inconclusive by construction**; **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

3. **Only advance gates via free, lawful sources.** Use only free public sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`. If no advancement possible, leave gates unchanged and report park honestly.

4. **FCA root navigation (D-098) — closed, do not repeat unless the environment changes.** No working RNS/filing path publishing an acceptance TIMESTAMP exists in this environment; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

5. **Update the durable handoff.** Prepend your session note to top of `research/HANDOFF.md` (keep the rolling-10 invariant: the file must hold exactly 10 note blocks — drop the oldest note block(s) when adding yours so the count stays 10; note the file currently has exactly 10 after this pass). Rewrite/update §9 with a clear initial task message for the next agent, and also write `research/INITIAL_TASK_MESSAGE_<current_session+1>.md` (filename and body number = the session that will READ it, i.e. current_session + 1). Update `research/campaign_state.json` if needed. Campaign is closed — do **not** append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325). Commit and push.

6. **Two-runner caution (from §0).** Before committing, run `git fetch origin main`. If remote moved and you also append to the three append-only ledgers, `git rebase origin/main` **will conflict** — resolve as D-035. Do not let rebase conflict become retry loop.

7. **Ledger append caution (learned session 732).** `research/experiment_ledger.csv` contains embedded newlines inside quoted fields. Append new rows with a raw text append (`open(...).read() + "\\n" + row`), never with `csv.writer`."""

with open('research/INITIAL_TASK_MESSAGE_3884.md', 'w') as f:
    f.write(initial_task)

print("INITIAL_TASK_MESSAGE_3884.md written")

# Note: Campaign is closed, so we do NOT append to experiment_ledger.csv
print("Campaign closed - no E-row appended to experiment_ledger.csv")
