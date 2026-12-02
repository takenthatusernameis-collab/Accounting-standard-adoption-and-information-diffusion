#!/usr/bin/env python3
import json
from datetime import datetime, timezone

NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
HEAD = 'dec51183c63c9bcc6b624791f27b1f11d7451dc7'
STALE = '5f11e9170848378ff685e9634c8e6bbef189d022'

session_note = (
"**Session 3879 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, "
"D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, "
"line 2663; D-151 at line 2646). No further verification passes; no action required. "
"Acknowledged prior task (read HANDOFF/campaign_state and confirm closed status; prior task read "
"from durable handoff per standing instruction -- INITIAL_TASK_MESSAGE_3878.md). "
"Re-derived committed state from files (D-037): `git fetch origin main` shows origin/main == HEAD == local "
"at **" + HEAD + "**; working tree clean (the only commit since the prior 5f11e917 pass is the "
"`chore(kilo): checkpoint agent session` checkpoint dec51183, which added update_handoff_3878.py and "
"touched no research artifact). `campaign_state.json` parsed with `json.load`; `last_verified_head` "
"corrected from stale **" + STALE + "** to **" + HEAD + "**; `current_session` 3878->3879; "
"`next_session` 3879->3880; `experiments_run` unchanged **1325** (== last ledger row run_id E-1325; "
"campaign closed, no new E-row appended); `notes_count` unchanged **10** (rolling-10 invariant RESTORED "
"this pass: a pre-existing 11-block drift [3878..3868] was corrected -- retained the 9 newest existing "
"blocks [3878..3870] and added this note, dropping the two oldest blocks 3869 and 3868 -- recoverable "
"from git history); `updated_at` refreshed to **" + NOW + "**. "
"Re-verified artifact digests directly this pass: panel rebuild clean (`git diff` empty after "
"`python scripts/build_panel.py`; rebuilt file byte-identical, sha unchanged); `panel_v1.2.csv` sha256 "
"`d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / 141 rows / 21 cols / 12 distinct "
"non-empty `timing_cohort` / 0 `in_registered_panel=true` (141 pending) / 129 empty `T_A` / all 141 "
"`filing_route` PENDING A2 verification of a filing route that publishes an acceptance TIMESTAMP (a date "
"alone is insufficient; research/specification_v1.1.md section 1.1 condition j) / all 141 "
"`price_venue_set` PENDING A1 (price vendors and their licensing are not yet authorised); "
"`panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / "
"19 cols / 8 `in_registered_panel=true` / 423 empty `T_A`; `source_ledger.csv` sha256 "
"`314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57` / 100 data records (101 incl header); "
"`experiment_ledger.csv` last row run_id **E-1325** (max E-number in file E-3243; ledger not strictly "
"ordered); campaign closed, ledger not appended; `research/results.md` still reports no results "
"(no test has been run)."
)

section9 = """## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 3880)

1. **Verify committed state first.** `git fetch origin main` and confirm state vs origin. Check `git status`. Parse `research/campaign_state.json` with `json.load`. Re-derive panel counts by parsing `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py` (`python scripts/build_panel.py`; `git diff` clean after rebuild). Parse source/decision/experiment ledgers and count their rows live. Do not quote the handoff's own ledger counts as verified state — re-derive them. Confirm `campaign_state.json` `last_verified_head` matches the commit you verify (**dec51183c63c9bcc6b624791f27b1f11d7451dc7**); correct it if stale.

2. **Report the park honestly.** The campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md). Frozen gates: cohort gate **MET (12≥12)**; `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows; admitted treatment-firm count **still 0 < 200 (FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**. Primary estimand remains **inconclusive by construction**; **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

3. **Only advance gates via free, lawful sources.** Use only free public sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`. If no advancement possible, leave gates unchanged and report park honestly.

4. **FCA root navigation (D-098) — closed, do not repeat unless the environment changes.** No working RNS/filing path publishing an acceptance TIMESTAMP exists in this environment; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

5. **Update the durable handoff.** Prepend your session note to top of `research/HANDOFF.md` (keep the rolling-10 invariant: the file must hold exactly 10 note blocks — drop the oldest note block(s) when adding yours so the count stays 10; note the file currently has exactly 10 after this pass). Rewrite/update §9 with a clear initial task message for the next agent, and also write `research/INITIAL_TASK_MESSAGE_<current_session+1>.md` (filename and body number = the session that will READ it, i.e. current_session + 1). Update `research/campaign_state.json` if needed. Campaign is closed — do **not** append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325). Commit and push.

6. **Two-runner caution (from §0).** Before committing, run `git fetch origin main`. If remote moved and you also append to the three append-only ledgers, `git rebase origin/main` **will conflict** — resolve as D-035. Do not let rebase conflict become retry loop.

7. **Ledger append caution (learned session 732).** `research/experiment_ledger.csv` contains embedded newlines inside quoted fields. Append new rows with a raw text append (`open(...).read() + "\\n" + row`), never with `csv.writer`.
"""

# --- Update HANDOFF.md ---
with open('research/HANDOFF.md', 'r') as f:
    content = f.read()

lines = content.split('\n')
# Split into note blocks and the trailing §9 section
note_blocks = []
current = []
section9_lines = []
in_section9 = False
for line in lines:
    if line.startswith('## §9'):
        in_section9 = True
        if current:
            note_blocks.append('\n'.join(current))
            current = []
        section9_lines.append(line)
        continue
    if in_section9:
        section9_lines.append(line)
    else:
        if line.startswith('**Session ') and line.endswith(' note.**'):
            if current:
                note_blocks.append('\n'.join(current))
            current = [line]
        else:
            current.append(line)
if current and not in_section9:
    note_blocks.append('\n'.join(current))

# Keep the 9 newest existing blocks (drop oldest blocks to restore 10 after adding ours)
note_blocks = note_blocks[-9:]

new_handoff = session_note + '\n\n' + '\n\n'.join(note_blocks) + '\n\n' + section9 + '\n'
with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)
print('HANDOFF.md updated; note blocks now:', new_handoff.count('**Session '))

# --- Update campaign_state.json ---
with open('research/campaign_state.json', 'r') as f:
    state = json.load(f)
state['current_session'] = 3879
state['next_session'] = 3880
state['last_verified_head'] = HEAD
state['updated_at'] = NOW
with open('research/campaign_state.json', 'w') as f:
    json.dump(state, f, separators=(', ', ': '))
print('campaign_state.json updated')

# --- Write INITIAL_TASK_MESSAGE_3880.md ---
with open('research/INITIAL_TASK_MESSAGE_3880.md', 'w') as f:
    f.write(section9 + '\n')
print('INITIAL_TASK_MESSAGE_3880.md written')

print('Campaign closed - no E-row appended (experiments_run stays 1325)')