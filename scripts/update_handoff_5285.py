#!/usr/bin/env python3
import json
import csv
from datetime import datetime, timezone

REPO = '/home/runner/work/Accounting-standard-adoption-and-information-diffusion/Accounting-standard-adoption-and-information-diffusion'
HANDOFF = REPO + '/research/HANDOFF.md'
CAMPAIGN = REPO + '/research/campaign_state.json'

VERIFIED_HEAD = '74ef3d59'  # Session 5284 commit; HEAD at start of Session 5285
STALE_HEAD = 'ddeec9c46de8c88142309ef5c50b8ed5ad0ed809'  # start of Session 5284
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

# ---- Read current HANDOFF.md ----
with open(HANDOFF) as f:
    lines = f.read().rstrip('\n').split('\n')

# Session note lines are odd-numbered (1,3,5,...): 5284..5275 (10 blocks)
# Keep sessions 5284..5276 = lines 1..18 (9 note lines + 8 blank lines between + trailing blank)
# Line indices 0..17 correspond to lines 1..18
kept_lines = lines[0:18]  # Sessions 5284 down to 5276, with blank separators

# ---- Build Session 5285 note ----
panel_v12_sha = 'd075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb'
panel_v11_sha = '40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df'

s5285_note = (
    f"**Session 5285 note.** Read the prior agent task from the durable handoff (§9, Session 5284 -> written for Session 5285) and completed the delta-only verification cycle. "
    f"`git fetch origin main` shows origin/main == HEAD == local at **{VERIFIED_HEAD}** (HEAD at start of Session 5285); `git status` clean. pytest not required; campaign closed. "
    f"`research/campaign_state.json` parsed with `json.load`; `last_verified_head` reconciled from stale **{STALE_HEAD}** (Session 5284 commit) to **{VERIFIED_HEAD}** (actual verified HEAD at start of Session 5285); "
    f"`current_session` 5284->5285; `next_session` 5285->5286; `experiments_run` unchanged **1325**; `notes_count` **10** (rolling-10 invariant maintained: retained the 9 newest existing blocks and added this note, dropping the oldest block 5275 -- recoverable from git history); "
    f"`updated_at` refreshed to **{NOW}**. Re-derived committed state from files (D-037): `panel_v1.2.csv` sha256 **{panel_v12_sha}** / **141** data rows / **21** cols / **12** distinct non-empty `timing_cohort` (cohort gate MET 12>=12) / **0** `in_registered_panel=true` (141 pending) / **12** non-empty `T_A` / `filing_route` and `price_venue_set` PENDING; "
    f"`panel_v1.1.csv` sha256 **{panel_v11_sha}** / **431** data rows / **19** cols / **8** `in_registered_panel=true` / **8** non-empty `T_A`. "
    f"Rebuild of `panel_v1.2.csv` via `scripts/build_panel.py` byte-identical (git diff clean, same sha). Ledger counts re-derived live: `experiment_ledger.csv` 1297 data records via csv.DictReader, last run_id **E-1325** (`experiments_run` 1325 == last E-row holds; pre-existing `E-3243` anomaly left unmodified, append-only ledger, 1 occurrence; duplicate `E-1324` rows intact, 3 occurrences); `source_ledger.csv` **100** data rows, max numeric source_id **S-105**. "
    f"Gates unchanged: cohort gate **MET (12>=12)**; admitted_treatment_firm **not met (0<200)**; free_delisted_terminal_return_price_coverage **not established (ref D-042/E-047)**. Campaign status: **campaign_closed_parked_inconclusive**; primary estimand **inconclusive_by_construction**."
)

# ---- Build new HANDOFF.md content ----
new_lines = [s5285_note, ''] + kept_lines + [
    '',
    '## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 5286)',
    '',
    'Context.',
    '',
    'This is the initial task message for Session 5286. No further verification passes are required; no action is required beyond maintaining the handoff. Do not compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results. Campaign is CLOSED/PARKED/INCONCLUSIVE; gates unchanged. The verified HEAD at the start of Session 5285 was **{head}**; reconcile `last_verified_head` to whatever `git fetch origin main` shows at the start of Session 5286 (it will normally be the Session 5285 commit created after this message, unless the remote moved).'.format(head=VERIFIED_HEAD),
    '',
    'Your task (Session 5286)',
    '',
    '1. **Verify committed state:** `git fetch origin main` -> origin/main == HEAD == local; `git status` clean; `research/campaign_state.json` parses and shows `current_session` 5285, `next_session` 5286, `experiments_run` 1325, `notes_count` 10, `last_verified_head` (whatever Session 5285 set; reconcile to the actual verified HEAD at start of Session 5286 if it differs), `status` campaign_closed_parked_inconclusive, `primary_estimand` inconclusive_by_construction.',
    '',
    '2. **Report the park honestly:** gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE.',
    '',
    '3. **Update the durable handoff:** prepend your Session 5286 note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 Session note blocks; drop the oldest, Session 5276), rewrite/update §9 with the initial task message for Session 5287 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_5286.md`. Do not alter any prior note block.',
    '',
    '4. **Update `research/campaign_state.json`:** `current_session` 5285->5286, `next_session` 5286->5287, `last_verified_head` -> actual verified HEAD at start of Session 5286, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).',
    '',
    '5. **Commit and push.** Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035. Commit only `research/HANDOFF.md` and `research/campaign_state.json` plus `research/INITIAL_TASK_MESSAGE_5286.md` with message `Session 5286: delta-only verification; update handoff and campaign_state.json`.',
    '',
    'Prohibitions',
    '',
    'Do NOT rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files.',
    '',
    'Re-derive panel counts (D-037)',
    '',
    '- `research/panel_v1.1.csv`: 431 data rows/19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A`, sha256 40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df.',
    '',
    '- `research/panel_v1.2.csv`: 141 data rows/21 cols, 12 distinct non-empty `timing_cohort`, 0 `in_registered_panel=true`, 12 non-empty `T_A`, sha256 d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb.',
    '',
    '- Regenerate v1.2 with `python3 scripts/build_panel.py --out /tmp/panel_rebuild_5286.csv`, then `cmp` with `research/panel_v1.2.csv`, and confirm sha256 d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb.',
    '',
    '- `research/source_ledger.csv`: 100 data rows, max numeric source_id S-105.',
    '',
    '- `research/experiment_ledger.csv`: last `run_id` E-1325, with the pre-existing E-3243 anomaly (1 row) and 3 pre-existing E-1324 rows intact; `experiments_run` stays 1325 (campaign counter, not the ledger row count). Re-derive the data-row count live with the `csv` module; do not treat any quoted count as verified state.',
    '',
    '- `filing_route` and `price_venue_set`: each has exactly one distinct value across all 141 rows — a PENDING A2 filing-route verification string and a PENDING A1 price-venue string, respectively — i.e., the two single PENDING status strings, not the literal token `PENDING`. Re-derive live.',
    '',
    '- Re-run every check live; do not quote this message\'s counts as verified state. If any value differs, report the actual re-derived value and leave prior note blocks untouched.',
    '',
]

with open(HANDOFF, 'w') as f:
    f.write('\n'.join(new_lines) + '\n')

print('HANDOFF.md updated (Session 5285 note prepended, Session 5275 dropped, §9 rewritten for Session 5286)')

# ---- Update campaign_state.json ----
with open(CAMPAIGN) as f:
    cs = json.load(f)

cs['current_session'] = 5285
cs['next_session'] = 5286
cs['last_verified_head'] = VERIFIED_HEAD
cs['updated_at'] = NOW

with open(CAMPAIGN, 'w') as f:
    json.dump(cs, f, separators=(', ', ': '))

print('campaign_state.json updated')

# ---- Write INITIAL_TASK_MESSAGE_5285.md ----
itm = (
    '# INITIAL TASK MESSAGE FOR SESSION 5285\n'
    '\n'
    '## Context\n'
    '\n'
    'This is the initial task message for Session 5285. No further verification passes are required; no action is required beyond maintaining the handoff. Do not compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results. Campaign is CLOSED/PARKED/INCONCLUSIVE; gates unchanged. The verified HEAD at the start of Session 5284 was **ddeec9c46de8c88142309ef5c50b8ed5ad0ed809**; reconcile `last_verified_head` to whatever `git fetch origin main` shows at the start of Session 5285 (it will normally be the Session 5284 commit created after this message, unless the remote moved).\n'
    '\n'
    '## Your task (Session 5285)\n'
    '\n'
    '1. **Verify committed state:** `git fetch origin main` -> origin/main == HEAD == local; `git status` clean; `research/campaign_state.json` parses and shows `current_session` 5284, `next_session` 5285, `experiments_run` 1325, `notes_count` 10, `last_verified_head` (whatever Session 5284 set; reconcile to the actual verified HEAD at start of Session 5285 if it differs), `status` campaign_closed_parked_inconclusive, `primary_estimand` inconclusive_by_construction.\n'
    '\n'
    '2. **Report the park honestly:** gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE.\n'
    '\n'
    '3. **Update the durable handoff:** prepend your Session 5285 note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 Session note blocks; drop the oldest, Session 5275), rewrite/update §9 with the initial task message for Session 5286 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_5285.md`. Do not alter any prior note block.\n'
    '\n'
    '4. **Update `research/campaign_state.json`:** `current_session` 5284->5285, `next_session` 5285->5286, `last_verified_head` -> actual verified HEAD at start of Session 5285, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).\n'
    '\n'
    '5. **Commit and push.** Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035. Commit only `research/HANDOFF.md` and `research/campaign_state.json` plus `research/INITIAL_TASK_MESSAGE_5285.md` with message `Session 5285: delta-only verification; update handoff and campaign_state.json`.\n'
    '\n'
    '## Prohibitions\n'
    '\n'
    'Do NOT rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files.\n'
    '\n'
    '## Re-derive panel counts (D-037)\n'
    '\n'
    '- `research/panel_v1.1.csv`: 431 data rows/19 cols, 8 `in_registered_panel=true`, 8 non-empty `T_A`, sha256 40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df.\n'
    '\n'
    '- `research/panel_v1.2.csv`: 141 data rows/21 cols, 12 distinct non-empty `timing_cohort`, 0 `in_registered_panel=true`, 12 non-empty `T_A`, sha256 d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb.\n'
    '\n'
    '- Regenerate v1.2 with `python3 scripts/build_panel.py --out /tmp/panel_rebuild_5285.csv`, then `cmp` with `research/panel_v1.2.csv`, and confirm sha256 d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb.\n'
    '\n'
    '- `research/source_ledger.csv`: 100 data rows, max numeric source_id S-105.\n'
    '\n'
    '- `research/experiment_ledger.csv`: last `run_id` E-1325, with the pre-existing E-3243 anomaly (1 row) and 3 pre-existing E-1324 rows intact; `experiments_run` stays 1325 (campaign counter, not the ledger row count). Re-derive the data-row count live with the `csv` module; do not treat any quoted count as verified state.\n'
    '\n'
    '- `filing_route` and `price_venue_set`: each has exactly one distinct value across all 141 rows — a PENDING A2 filing-route verification string and a PENDING A1 price-venue string, respectively — i.e., the two single PENDING status strings, not the literal token `PENDING`. Re-derive live.\n'
    '\n'
    '- Re-run every check live; do not quote this message\'s counts as verified state. If any value differs, report the actual re-derived value and leave prior note blocks untouched.\n'
)

with open(REPO + '/research/INITIAL_TASK_MESSAGE_5285.md', 'w') as f:
    f.write(itm)

print('research/INITIAL_TASK_MESSAGE_5285.md written')
