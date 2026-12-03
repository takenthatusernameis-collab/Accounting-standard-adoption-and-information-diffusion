#!/usr/bin/env python3
import json
import re
from datetime import datetime, timezone

HANDOFF = 'research/HANDOFF.md'
STATE = 'research/campaign_state.json'
HEAD = '67ac5aa30376f27db53460a1e43dcb8584b2f3e3'
STALE_HEAD = '291706a30357649995533d663e9f76216e911bf0'
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

with open(HANDOFF, 'r') as f:
    content = f.read()

# --- Split off the §9 section (everything from the marker to EOF is replaced) ---
marker = '## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT'
idx = content.find(marker)
assert idx != -1, 'section marker not found'
notes_region = content[:idx].rstrip('\n')

# --- Parse existing session note blocks (each note is a single line beginning with **Session N note.**) ---
lines = notes_region.split('\n')
blocks = []
cur = []
for line in lines:
    if re.match(r'^\*\*Session \d+ note\.\*\*', line):
        if cur:
            blocks.append('\n'.join(cur).strip('\n'))
        cur = [line]
    else:
        if line.strip() == '' and not cur:
            continue
        cur.append(line)
if cur:
    blocks.append('\n'.join(cur).strip('\n'))

# Drop empty blocks
blocks = [b for b in blocks if b.strip()]
print('existing note blocks before:', len(blocks))

# Keep the newest 9 existing blocks (file order is newest-first), prepend the new note -> 10 total.
kept = blocks[:9]
print('kept existing blocks:', len(kept), '->', re.findall(r'^\*\*Session (\d+) note', '\n'.join(kept), flags=re.M))

session_note = (
    "**Session 3903 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). No further verification passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm closed status; prior task read from durable handoff per standing instruction -- INITIAL_TASK_MESSAGE_3903.md / HANDOFF §9 for Session 3903). Re-derived committed state from files (D-037): `git fetch origin main` shows origin/main == HEAD == local at **" + HEAD + "**; working tree clean (and `git diff` empty after `python scripts/build_panel.py` -- rebuilt file byte-identical, sha unchanged). HEAD moved from the **" + STALE_HEAD + "** recorded in the 3902 handoff to **" + HEAD + "** via two commits: 549e5ef9 `Session 3902: verification pass; update handoff and campaign_state; write INITIAL_TASK_MESSAGE_3903` (touched `research/HANDOFF.md`, `research/campaign_state.json`, `research/INITIAL_TASK_MESSAGE_3903.md`) and 67ac5aa3 `chore(kilo): checkpoint agent session` (touched only the `update_handoff_3902.py` generator script). `campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale **" + STALE_HEAD + "** to **" + HEAD + "**; `current_session` 3902->3903; `next_session` 3903->3904; `experiments_run` unchanged **1325**; `notes_count` **10** (rolling-10 invariant maintained: retained the 9 newest existing blocks [3902..3894] and added this note, dropping the oldest block 3893 -- recoverable from git history); `updated_at` refreshed to **" + NOW + "**. Re-verified artifact digests directly this pass: panel rebuild clean (`git diff` empty after `python scripts/build_panel.py`; rebuilt file byte-identical, sha unchanged); `panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / 141 rows / 21 cols / 12 distinct non-empty `timing_cohort` / 0 `in_registered_panel=true` (141 pending) / 12 non-empty `T_A` (129 empty) / all 141 `filing_route` PENDING A2 / all 141 `price_venue_set` PENDING A1; `panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols / 8 `in_registered_panel=true` (423 pending) / 8 non-empty `T_A` (423 empty); `source_ledger.csv` sha256 `314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57` / 100 data rows / numeric max `source_id` S-105; `experiment_ledger.csv` csv-parsed = 1331 records incl header (1297 non-blank E-records + 33 blank separators; embedded newlines make a physical-line count wrong); `decision_log.md` 2665 physical lines (D-151 at 2646, Formal close at 2663); `results.md` still reports no results (no test run). Ledger-anomaly note for the next agent (re-derived, not quoted): the experiment ledger holds a pre-existing out-of-sequence row `E-3243` mid-file (data-index 1049, an old Session 3243 verification pass that used the session number as run_id); it is NOT the tail and does NOT change `experiments_run` -- the last sequential row in file order is `E-1325`, so `experiments_run` 1325 == last E-row still holds. Do not \"correct\" experiments_run to 3243."
)

new_section_9 = """

## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 3904)

1. **Verify committed state first.** `git fetch origin main` and confirm state vs origin. Check `git status`. Parse `research/campaign_state.json` with `json.load`. Re-derive panel counts by parsing `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py` (`python scripts/build_panel.py`; `git diff` clean after rebuild). Parse source/decision/experiment ledgers and count their rows live (use the `csv` module for `experiment_ledger.csv` -- quoted fields contain embedded newlines, so a physical-line count is wrong). Do not quote the handoff's own ledger counts as verified state -- re-derive them. Confirm `campaign_state.json` `last_verified_head` matches the commit you verify (**""" + HEAD + """**); correct it if stale.

2. **Experiment-ledger anomaly (do not mis-fix).** `research/experiment_ledger.csv` contains a pre-existing out-of-sequence row `E-3243` mid-file (an old Session 3243 verification pass that used the session number as the run_id). A naive max-by-numeric-id will surface `E-3243` and look like a regression -- it is not. The last sequential row in file order is `E-1325`, and `experiments_run` 1325 == last E-row holds. Do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger).

3. **Report the park honestly.** The campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md). Frozen gates: cohort gate **MET (12≥12)**; `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows; admitted treatment-firm count **still 0 < 200 (FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**. Primary estimand remains **inconclusive by construction**; **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

4. **Only advance gates via free, lawful sources.** Use only free public sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`. If no advancement possible, leave gates unchanged and report park honestly.

5. **FCA root navigation (D-098) -- closed, do not repeat unless the environment changes.** No working RNS/filing path publishing an acceptance TIMESTAMP exists in this environment; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

6. **Update the durable handoff.** Prepend your session note to top of `research/HANDOFF.md` (keep the rolling-10 invariant: the file must hold exactly 10 note blocks -- drop the oldest note block(s) when adding yours so the count stays 10; note the file currently has exactly 10 after this pass). Rewrite/update §9 with a clear initial task message for the next agent, and also write `research/INITIAL_TASK_MESSAGE_<current_session+1>.md` (filename and body number = the session that will READ it, i.e. current_session + 1). Update `research/campaign_state.json` if needed. Campaign is closed -- do **not** append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325). Commit and push.

7. **Two-runner caution (from §0).** Before committing, run `git fetch origin main`. If remote moved and you also append to the three append-only ledgers, `git rebase origin/main` **will conflict** -- resolve as D-035. Do not let rebase conflict become retry loop.

8. **Ledger append caution (learned session 732).** `research/experiment_ledger.csv` contains embedded newlines inside quoted fields. Append new rows with a raw text append (`open(...).read() + "\\n" + row`), never with `csv.writer`."""

new_content = session_note + '\n\n' + '\n\n'.join(kept) + new_section_9 + '\n'

with open(HANDOFF, 'w') as f:
    f.write(new_content)
print('HANDOFF.md updated')

# --- Update campaign_state.json ---
with open(STATE, 'r') as f:
    st = json.load(f)
st['current_session'] = 3903
st['next_session'] = 3904
st['last_verified_head'] = HEAD
st['notes_count'] = 10
st['updated_at'] = NOW
st['status'] = 'campaign_closed_parked_inconclusive'
with open(STATE, 'w') as f:
    json.dump(st, f, separators=(', ', ': '))
print('campaign_state.json updated:', json.dumps(st))

# --- Write INITIAL_TASK_MESSAGE_3904.md ---
msg = """# Initial Task Message for Session 3904

## Campaign Status: CLOSED / PARKED / INCONCLUSIVE

The campaign is formally closed per E-1068 (D-151 / Formal-close section in research/decision_log.md). No further work is required or expected.

## Verified State (Session 3903 pass)

- **HEAD**: `""" + HEAD + """` (origin/main == HEAD == local; working tree clean). HEAD advanced from `""" + STALE_HEAD + """` (recorded in the 3902 handoff) via two commits: `549e5ef9` `Session 3902: verification pass; update handoff and campaign_state; write INITIAL_TASK_MESSAGE_3903` (touched `research/HANDOFF.md`, `research/campaign_state.json`, `research/INITIAL_TASK_MESSAGE_3903.md`) and `67ac5aa3` `chore(kilo): checkpoint agent session` (touched only the `update_handoff_3902.py` generator script).
- **Panel v1.2**: 141 rows, 21 cols, 12 distinct non-empty `timing_cohort`, 0 `in_registered_panel=true` (141 pending), 12 non-empty `T_A` (129 empty), all 141 `filing_route` PENDING A2, all 141 `price_venue_set` PENDING A1; sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`
- **Panel v1.1**: 431 rows, 19 cols, 8 `in_registered_panel=true` (423 pending), 8 non-empty `T_A` (423 empty); sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df`
- **Source ledger**: 100 data rows, numeric max `source_id` **S-105** (string sort misleadingly yields S-99; file holds S-01..S-99 plus S-105); sha256 `314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57`
- **Experiment ledger**: csv-parsed 1331 records incl header (1297 non-blank E-records + 33 blank separators; embedded newlines make a physical-line count wrong); last sequential E-row `E-1325`; `experiments_run` 1325 == last E-row. **Anomaly:** a pre-existing out-of-sequence `E-3243` row sits mid-file (old Session 3243 pass, run_id = session number) -- it is NOT the tail and does NOT change `experiments_run`; do not "fix" 1325 -> 3243.
- **Decision log**: 2665 physical lines; D-151 at line 2646, Formal close (Session 3275) at line 2663
- **Results**: `research/results.md` reports no results (no test has been run)
- **Rolling-10 invariant**: maintained (exactly 10 blocks [3903..3894] after this pass)

## Frozen Gates

- **Cohort gate**: MET (12 ≥ 12)
- **Admitted treatment firms**: FAIL (0 < 200)
- **Free delisted/terminal-return price coverage**: FAIL (not established, D-042/E-047)

## Primary Estimand

**Inconclusive by construction** — PH-1 remains closed. Do not compute outcome-period returns or inspect outcome data.

## Your Task

1. Verify committed state (git fetch, git status, parse campaign_state.json, re-derive panel/ledger counts with the csv module, confirm panel rebuild, confirm last_verified_head == HEAD)
2. Confirm the campaign remains closed/parked/inconclusive
3. Do NOT append to experiment_ledger.csv (campaign closed; experiments_run stays 1325)
4. Prepend your session note to research/HANDOFF.md (maintain rolling-10: exactly 10 note blocks)
5. Update §9 with the initial task message for Session 3905
6. Write research/INITIAL_TASK_MESSAGE_3905.md
7. Update research/campaign_state.json (current_session 3903->3904, next_session 3904->3905, last_verified_head, updated_at)
8. Commit and push

## Constraints

- Use only free public sources (D-032)
- Do not purchase data, provision credentials, run GitHub Actions, or modify .github/workflows/main.yml
- FCA root navigation (D-098) remains closed — do not re-probe unless the environment changes
- Before committing, run `git fetch origin main` to avoid rebase conflicts (D-035)
- Ledger appends: use raw text append, never csv.writer (embedded newlines in experiment_ledger.csv)
"""
with open('research/INITIAL_TASK_MESSAGE_3904.md', 'w') as f:
    f.write(msg)
print('INITIAL_TASK_MESSAGE_3904.md written')
print('Done. Ready to commit and push.')