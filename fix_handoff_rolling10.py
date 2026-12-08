#!/usr/bin/env python3

# Read current HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

# Split into lines and keep only the last 10 session blocks
lines = handoff_content.strip().split('\n')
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

print(f"Found {len(session_blocks)} session blocks")

# Keep last 10 (rolling-10 invariant)
session_blocks = session_blocks[-10:]

print(f"Keeping last {len(session_blocks)} session blocks:")
for i, block in enumerate(session_blocks):
    session_num = block.split('**Session ')[1].split(' note.**')[0]
    print(f"  {i+1}. Session {session_num}")

# Rebuild handoff with the §9 section
new_handoff = '\n\n'.join(session_blocks) + '\n\n'

# Add the §9 section for Session 4308
section_9 = """## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 4308)

**Context.** This is the initial task message for Session 4308, written by Session 4307 as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at **96e7099a657ce2ec8dd558d4f861982490dfab06**. `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:
- `current_session`: 4307
- `next_session`: 4308
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: `96e7099a657ce2ec8dd558d4f861982490dfab06`
- `status`: `campaign_closed_parked_inconclusive`
- `primary_estimand`: `inconclusive_by_construction`

**Re-derive panel counts (D-037).** Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module. Confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:
```bash
python3 scripts/build_panel.py --out /tmp/panel_rebuild_4308.csv
cmp /tmp/panel_rebuild_4308.csv research/panel_v1.2.csv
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

**Experiment ledger:** `research/experiment_ledger.csv` — 1298 non-blank data rows (via `csv.reader`, not `DictReader` — embedded newlines in quoted fields). Last sequential row in file order: **E-1325**. Pre-existing out-of-sequence anomaly **E-3243** at index 1020 — do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger). `experiments_run` 1325 == last E-row holds.

**Gates (frozen, no change):**
- Cohort gate: **MET (12>=12)**
- Admitted treatment-firm count: **still 0 < 200 (FAIL)**
- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**
- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows

**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand **inconclusive by construction**. **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

**Constraints:**
- Only advance gates via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
- FCA root navigation (D-098) — closed, do not repeat unless the environment changes. No working RNS/filing path publishing an acceptance TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

**Your task (Session 4308):**
1. Verify committed state as described above.
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session 4309, write `research/INITIAL_TASK_MESSAGE_4308.md`.
4. Update `research/campaign_state.json`: `current_session` 4307->4308, `next_session` 4308->4309, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035."""

new_handoff += section_9 + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md updated with rolling-10 invariant")