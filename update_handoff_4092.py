#!/usr/bin/env python3
import json
import re
from datetime import datetime, timezone

HANDOFF = 'research/HANDOFF.md'
STATE = 'research/campaign_state.json'

HEAD = '5d2b00503f0e667b67e61f40e5014ff4c5e411e8'
STALE_HEAD = '60393f3500875b2504641f280e04e475f7f8e9df'
TS = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

# ---- Read current handoff and split into note blocks + §9 ----
with open(HANDOFF) as f:
    content = f.read()

marker = '## \u00a79 — INITIAL TASK MESSAGE'
idx = content.find(marker)
assert idx != -1, '§9 marker not found'
pre = content[:idx].rstrip('\n')
section9_tail = content[idx:]

blocks = [b for b in pre.split('\n\n') if b.strip()]
assert len(blocks) == 10, f'expected 10 note blocks, got {len(blocks)}'
# blocks[0] is newest (4091), blocks[9] is oldest (4082). Drop oldest, keep 9 newest.
kept = blocks[:9]  # 4091..4083

session4092_note = (
    f"**Session 4092 note.** Read the prior agent task from the durable handoff (§9, Session 4091 -> written for Session 4092) and completed the cycle. "
    f"`git fetch origin main` shows origin/main == HEAD == local at **{HEAD}**; `git status` clean. pytest not required; campaign closed. "
    f"`research/campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale **{STALE_HEAD}** to **{HEAD}**; "
    f"`current_session` 4091->4092; `next_session` 4092->4093; `experiments_run` unchanged **1325**; `notes_count` **10** "
    f"(rolling-10 invariant maintained: retained the 9 newest existing blocks [4091..4083] and added this note, dropping the oldest block 4082 -- recoverable from git history); "
    f"`updated_at` refreshed to {TS}. Re-derived committed state from files (D-037): "
    f"`panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / **141** data rows / **21** cols / "
    f"**12** distinct non-empty `timing_cohort` (cohort gate MET 12>=12) / **0** `in_registered_panel=true` (141 pending) / **12** non-empty `T_A` / **129** empty `T_A` / "
    f"`filing_route` and `price_venue_set` PENDING; `panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / **431** data rows / **19** cols / "
    f"**8** `in_registered_panel=true` / **423** empty `T_A`. Rebuild of `panel_v1.2.csv` via `scripts/build_panel.py` byte-identical (git diff clean, same sha). "
    f"Ledger counts re-derived live: `experiment_ledger.csv` last sequential row **E-1325** (`experiments_run` 1325 == last E-row holds; "
    f"pre-existing out-of-sequence `E-3243` anomaly left unmodified, append-only ledger, 1 occurrence); "
    f"`source_ledger.csv` **100** data rows, max source_id **S-105** (S-100..S-104 absent). "
    f"Gates unchanged: cohort gate **MET (12>=12)**; `filing_route` and `price_venue_set` PENDING; admitted treatment-firm count **still 0 < 200 (FAIL)**; "
    f"free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**. Campaign CLOSED/PARKED/INCONCLUSIVE "
    f"(E-1068 formal close; D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md). "
    f"No further verification passes; no action required. No ledger append."
)

new_blocks = [session4092_note] + kept  # 4092, 4091..4083 = 10 blocks
assert len(new_blocks) == 10

section9 = (
    f"## \u00a79 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 4093)\n\n"
    f"1. **Verify committed state first.** `git fetch origin main` and confirm state vs origin. Check `git status`. Parse `research/campaign_state.json` with `json.load`. "
    f"Re-derive panel counts by parsing `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py` "
    f"(`python scripts/build_panel.py`; `git diff` clean after rebuild -- expect 141 rows, byte-identical, sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`). "
    f"Parse source/decision/experiment ledgers and count their rows live. Do not quote the handoff's own ledger counts as verified state -- re-derive them. "
    f"Confirm `campaign_state.json` `last_verified_head` matches the commit you verify (`{HEAD}`); correct it if stale (the actual HEAD when you run will be this session's commit).\n\n"
    f"2. **Experiment-ledger anomaly (do not mis-fix).** `research/experiment_ledger.csv` contains a pre-existing out-of-sequence row `E-3243` mid-file (a historical typo of a session number). "
    f"A naive max-by-numeric-id will surface `E-3243` and look like a regression -- it is not. The last sequential row in file order is `E-1325`, and `experiments_run` 1325 == last E-row holds. "
    f"Do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger).\n\n"
    f"3. **Report the park honestly.** The campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md). "
    f"No further verification passes; no action required. Frozen gates: cohort gate **MET (12>=12)**; `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows; "
    f"admitted treatment-firm count **still 0 < 200 (FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**. "
    f"Primary estimand remains **inconclusive by construction**; **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. "
    f"`research/results.md` must continue to report no results.\n\n"
    f"4. **Only advance gates via free, lawful sources.** Use only free public sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, "
    f"or modify `.github/workflows/main.yml`. If no advancement possible, leave gates unchanged and report park honestly.\n\n"
    f"5. **FCA root navigation (D-098) -- closed, do not repeat unless the environment changes.** No working RNS/filing path publishing an acceptance TIMESTAMP exists in this environment; "
    f"F-003 stays `not_retrieved`; `filing_route` stays PENDING. Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.\n\n"
    f"6. **Update the durable handoff.** Prepend your session note to top of `research/HANDOFF.md` (keep the rolling-10 invariant: the file must hold exactly 10 note blocks -- "
    f"drop the oldest note block(s) when adding yours so the count stays 10). Rewrite/update §9 with a clear initial task message for the next agent, "
    f"and also write `research/INITIAL_TASK_MESSAGE_<current_session+1>.md` (filename and body number = the session that will READ it, i.e. current_session + 1). "
    f"Update `research/campaign_state.json` if needed. Campaign is closed -- do **not** append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325). Commit and push.\n\n"
    f"7. **Two-runner caution (from §0).** Before committing, run `git fetch origin main`. If remote moved and you also append to the three append-only ledgers, "
    f"`git rebase origin/main` **will conflict** -- resolve as D-035. Do not let rebase conflict become retry loop.\n\n"
    f"8. **Ledger append caution (learned session 732).** `research/experiment_ledger.csv` contains embedded newlines inside quoted fields. "
    f"Append new rows with a raw text append (`open(...).read() + \"\\n\" + row`), never with `csv.writer`."
)

new_handoff = '\n\n'.join(new_blocks) + '\n\n' + section9 + '\n'
with open(HANDOFF, 'w') as f:
    f.write(new_handoff)
print(f'Wrote HANDOFF.md with {len(new_blocks)} note blocks (4092..4083) + §9 for Session 4093')

# ---- Update campaign_state.json ----
with open(STATE) as f:
    state = json.load(f)
state['current_session'] = 4092
state['next_session'] = 4093
state['last_verified_head'] = HEAD
state['updated_at'] = TS
# experiments_run, notes_count, gates unchanged
with open(STATE, 'w') as f:
    json.dump(state, f, indent=2)
    f.write('\n')
print(f'Wrote campaign_state.json: current_session={state["current_session"]}, next_session={state["next_session"]}, last_verified_head={HEAD}')

# ---- Write INITIAL_TASK_MESSAGE_4093.md ----
itm = (
    f'## \u00a79 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 4093)\n\n'
    f'1. **Verify committed state first.** `git fetch origin main` and confirm state vs origin. Check `git status`. Parse `research/campaign_state.json` with `json.load`. '
    f'Re-derive panel counts by parsing `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py` '
    f'(`python scripts/build_panel.py`; `git diff` clean after rebuild -- expect 141 rows, byte-identical, sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`). '
    f'Parse source/decision/experiment ledgers and count their rows live. Do not quote the handoff\'s own ledger counts as verified state -- re-derive them. '
    f'Confirm `campaign_state.json` `last_verified_head` matches the commit you verify (`{HEAD}`); correct it if stale (the actual HEAD when you run will be this session\'s commit).\n\n'
    f'2. **Experiment-ledger anomaly (do not mis-fix).** `research/experiment_ledger.csv` contains a pre-existing out-of-sequence row `E-3243` mid-file (a historical typo of a session number). '
    f'A naive max-by-numeric-id will surface `E-3243` and look like a regression -- it is not. The last sequential row in file order is `E-1325`, and `experiments_run` 1325 == last E-row holds. '
    f'Do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger).\n\n'
    f'3. **Report the park honestly.** The campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md). '
    f'No further verification passes; no action required. Frozen gates: cohort gate **MET (12>=12)**; `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows; '
    f'admitted treatment-firm count **still 0 < 200 (FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**. '
    f'Primary estimand remains **inconclusive by construction**; **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. '
    f'`research/results.md` must continue to report no results.\n\n'
    f'4. **Only advance gates via free, lawful sources.** Use only free public sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, '
    f'or modify `.github/workflows/main.yml`. If no advancement possible, leave gates unchanged and report park honestly.\n\n'
    f'5. **FCA root navigation (D-098) -- closed, do not repeat unless the environment changes.** No working RNS/filing path publishing an acceptance TIMESTAMP exists in this environment; '
    f'F-003 stays `not_retrieved`; `filing_route` stays PENDING. Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.\n\n'
    f'6. **Update the durable handoff.** Prepend your session note to top of `research/HANDOFF.md` (keep the rolling-10 invariant: the file must hold exactly 10 note blocks -- '
    f'drop the oldest note block(s) when adding yours so the count stays 10). Rewrite/update §9 with a clear initial task message for the next agent, '
    f'and also write `research/INITIAL_TASK_MESSAGE_<current_session+1>.md` (filename and body number = the session that will READ it, i.e. current_session + 1). '
    f'Update `research/campaign_state.json` if needed. Campaign is closed -- do **not** append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325). Commit and push.\n\n'
    f'7. **Two-runner caution (from §0).** Before committing, run `git fetch origin main`. If remote moved and you also append to the three append-only ledgers, '
    f'`git rebase origin/main` **will conflict** -- resolve as D-035. Do not let rebase conflict become retry loop.\n\n'
    f'8. **Ledger append caution (learned session 732).** `research/experiment_ledger.csv` contains embedded newlines inside quoted fields. '
    f'Append new rows with a raw text append (`open(...).read() + \"\\n\" + row`), never with `csv.writer`.\n'
)
with open('research/INITIAL_TASK_MESSAGE_4093.md', 'w') as f:
    f.write(itm)
print('Wrote research/INITIAL_TASK_MESSAGE_4093.md')
