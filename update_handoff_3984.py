#!/usr/bin/env python3
import json, re
from datetime import datetime, timezone

SESSION = 3984
NEXT_SESSION = 3985
HEAD = "daee35a31eb5de9fbac67f66dc69867ebab844b4"
PREV_HEAD = "870a03b9e4707affa2d342bf8d8f819a8b918825"
UPDATED_AT = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

session_note = f"""**Session {SESSION} note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). No further verification passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm closed status; prior task read from durable handoff per standing instruction -- INITIAL_TASK_MESSAGE_{SESSION}.md / HANDOFF §9 for Session {SESSION}). Re-derived committed state from files (D-037): `git fetch origin main` shows origin/main == HEAD == local at **{HEAD}** (Session {SESSION-1} handoff-update commit on top of {PREV_HEAD}); working tree clean (and `git diff` empty after `python scripts/build_panel.py` -- rebuilt file byte-identical, sha unchanged). `campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale **{PREV_HEAD}** to **{HEAD}**; `current_session` {SESSION-1}->{SESSION}; `next_session` {SESSION}->{NEXT_SESSION}; `experiments_run` unchanged **1325**; `notes_count` **10** (rolling-10 invariant maintained: retained the 9 newest existing blocks [{SESSION-1}..{SESSION-9}] and added this note, dropping the oldest block {SESSION-10} -- recoverable from git history); `updated_at` refreshed to {UPDATED_AT}. Re-verified artifact digests directly this pass: panel rebuild clean. `panel_v1.2.csv` sha256 d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb / **141** data rows / **21** cols / **12** distinct non-empty `timing_cohort` (cohort gate MET 12>=12) / **0** `in_registered_panel=true` (141 `pending`) / **12** non-empty `T_A` / **129** empty `T_A` / **141** long-form `filing_route` PENDING A2 verification / **141** long-form `price_venue_set` PENDING A1; `panel_v1.1.csv` **431** data rows / **19** cols / sha256 40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df / **8** `in_registered_panel=true` / **423** empty `T_A`. `source_ledger.csv` **100** data records (csv module). `experiment_ledger.csv` re-derived with `csv` module: **1330** csv data rows / **1331** incl. header / last sequential row `E-1325`; pre-existing out-of-sequence `E-3243` anomaly left intact (max-numeric-id surfaces E-3243, not a regression). `decision_log.md` **2665** physical lines; formal-close section at line 2663, D-151 at line 2646. Gates unchanged: cohort MET (12>=12); `filing_route` & `price_venue_set` PENDING for all 141 PH-1 rows; admitted treatment-firm count **0 < 200 (FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**. Primary estimand **inconclusive by construction**; PH-1 closed. No outcome-period returns computed; `research/results.md` reports no results (line 3: "Status: no test has been run. There are no results."). No ledger append (campaign closed; `experiments_run` stays 1325)."""

with open('research/HANDOFF.md') as f:
    handoff = f.read()

parts = handoff.split('## §9 — INITIAL TASK MESSAGE')
session_blocks_part = parts[0].strip()
blocks = re.split(r'\n\n(?=\*\*Session \d+ note\.\*\*)', session_blocks_part)
blocks = [b.strip() for b in blocks if b.strip()]
kept_blocks = blocks[:9]
new_blocks = [session_note] + kept_blocks

new_section9 = f"""## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session {NEXT_SESSION})

1. **Verify committed state first.** `git fetch origin main` and confirm state vs origin. Check `git status`. Parse `research/campaign_state.json` with `json.load`. Re-derive panel counts by parsing `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py` (`python scripts/build_panel.py`; `git diff` clean after rebuild). Parse source/decision/experiment ledgers and count their rows live (use the `csv` module for `experiment_ledger.csv` -- quoted fields contain embedded newlines, so a physical-line count is wrong). Do not quote the handoff's own ledger counts as verified state -- re-derive them. Confirm `campaign_state.json` `last_verified_head` matches the commit you verify (`{HEAD}`); correct it if stale.

2. **Experiment-ledger anomaly (do not mis-fix).** `research/experiment_ledger.csv` contains a pre-existing out-of-sequence row `E-3243` mid-file (an old Session 3243 verification pass that used the session number as the run_id). A naive max-by-numeric-id will surface `E-3243` and look like a regression -- it is not. The last sequential row in file order is `E-1325`, and `experiments_run` 1325 == last E-row holds. Do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger).

3. **Report the park honestly.** The campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). Frozen gates: cohort gate **MET (12>=12)**; `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows; admitted treatment-firm count **still 0 < 200 (FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**. Primary estimand remains **inconclusive by construction**; **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

4. **Only advance gates via free, lawful sources.** Use only free public sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`. If no advancement possible, leave gates unchanged and report park honestly.

5. **FCA root navigation (D-098) -- closed, do not repeat unless the environment changes.** No working RNS/filing path publishing an acceptance TIMESTAMP exists in this environment; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

6. **Update the durable handoff.** Prepend your session note to top of `research/HANDOFF.md` (keep the rolling-10 invariant: the file must hold exactly 10 note blocks -- drop the oldest note block(s) when adding yours so the count stays 10). Rewrite/update §9 with a clear initial task message for the next agent, and also write `research/INITIAL_TASK_MESSAGE_<current_session+1>.md` (filename and body number = the session that will READ it, i.e. current_session + 1). Update `research/campaign_state.json` if needed. Campaign is closed -- do **not** append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325). Commit and push.

7. **Two-runner caution (from §0).** Before committing, run `git fetch origin main`. If remote moved and you also append to the three append-only ledgers, `git rebase origin/main` **will conflict** -- resolve as D-035. Do not let rebase conflict become retry loop.

8. **Ledger append caution (learned session 732).** `research/experiment_ledger.csv` contains embedded newlines inside quoted fields. Append new rows with a raw text append (`open(...).read() + "\\n" + row`), never with `csv.writer`.
"""

new_handoff = '\n\n'.join(new_blocks) + '\n\n' + new_section9 + '\n'
with open('research/HANDOFF.md','w') as f:
    f.write(new_handoff)

with open('research/campaign_state.json') as f:
    state = json.load(f)
state['current_session'] = SESSION
state['next_session'] = NEXT_SESSION
state['last_verified_head'] = HEAD
state['updated_at'] = UPDATED_AT
with open('research/campaign_state.json','w') as f:
    json.dump(state, f, indent=2)
    f.write('\n')

with open(f'research/INITIAL_TASK_MESSAGE_{NEXT_SESSION}.md','w') as f:
    f.write(new_section9)

print("done", SESSION, NEXT_SESSION)
print("blocks:", len(new_blocks))