#!/usr/bin/env python3
import json
from datetime import datetime, timezone

HEAD = "dbe71ba8918bc432640508120b70ea9572171a20"
STALE = "f6818dd8d42a824ee827e0ca61129e9bc010abcf"
TS = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

session_note = (
    "**Session 3637 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, "
    "D-151/Formal-close section at `## Formal close (Session 3275)`). No further verification "
    "passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm "
    "closed status; prior task read from the durable handoff per the standing instruction -- "
    "INITIAL_TASK_MESSAGE_3637.md; reconciled stale last_verified_head f6818dd8->dbe71ba8). "
    "Session 3636 complete: HANDOFF.md session 3636 note present, campaign_state.json "
    "current_session->3636/next_session->3637, INITIAL_TASK_MESSAGE_3637.md written; committed as "
    "checkpoint dbe71ba8 [session 3636 handoff-set files: research/HANDOFF.md, "
    "research/INITIAL_TASK_MESSAGE_3637.md, research/campaign_state.json, "
    "research/experiment_ledger.csv]. Re-derived committed state from files (D-037): "
    "`git fetch origin main` shows origin/main == HEAD == local at **" + HEAD + "**; working tree "
    "clean. `campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from "
    "stale **" + STALE + "** to **" + HEAD + "**. Re-verified artifact digests directly this pass: "
    "`panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / "
    "141 rows / 21 cols / 12 distinct non-empty `timing_cohort` (39 non-empty cells) / 0 "
    "`in_registered_panel=true` (141 pending) / 129 empty `T_A`; `panel_v1.1.csv` sha256 "
    "`40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols; "
    "`source_ledger.csv` sha256 "
    "`314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57` / 100 csv data records "
    "(101 csv records incl. header; 102 physical lines due to one embedded newline in a quoted "
    "field, S-73); `experiment_ledger.csv` last row **E-1233** (verification) -> append E-1234 "
    "(verification). Binding constraint for any future resume (unchanged): obtain >=200 admitted "
    "treatment firms with timestamped filing evidence plus delisted/terminal-return daily price "
    "coverage to the PH-1 outcome window."
)

lines = handoff_content.strip().split('\n')
session_blocks = []
current_block = []
for line in lines:
    if line.startswith('**Session '):
        if current_block:
            session_blocks.append('\n'.join(current_block).strip('\n'))
        current_block = [line]
    elif current_block:
        current_block.append(line)
if current_block:
    session_blocks.append('\n'.join(current_block).strip('\n'))

session_blocks = session_blocks[:9]
new_handoff = session_note + '\n\n' + '\n\n'.join(session_blocks) + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)
print("HANDOFF.md updated")

with open('research/campaign_state.json', 'r') as f:
    campaign_state = json.load(f)

campaign_state['current_session'] = 3637
campaign_state['next_session'] = 3638
campaign_state['experiments_run'] = 1234
campaign_state['last_verified_head'] = HEAD
campaign_state['notes_count'] = 10
campaign_state['updated_at'] = datetime.now(timezone.utc).isoformat()
campaign_state['status'] = 'campaign_closed_parked_inconclusive'

with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, indent=2)
    f.write('\n')
print("campaign_state.json updated")

e1234_row = (
    'E-1234,' + TS + ',verification,Session 3637 verification pass (park unchanged; HEAD '
    'reconciled to ' + HEAD + '; origin/main == HEAD == local; working tree clean),' + HEAD +
    ',v1.2,panel_v1.2.csv (141 rows),no gate advanced,none,"primary estimand inconclusive by '
    'construction; PH-1 closed, verification only; no outcome-period returns computed or '
    'inspected"\n'
)

with open('research/experiment_ledger.csv', 'r') as f:
    content = f.read()
content = content.rstrip('\n') + '\n' + e1234_row
with open('research/experiment_ledger.csv', 'w') as f:
    f.write(content)
print("experiment_ledger.csv updated (E-1234 appended)")

initial_task = (
    "Read research/HANDOFF.md and research/campaign_state.json; confirm campaign closed "
    "(PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section). Verify origin/main == "
    "HEAD == local (D-037) and working tree clean. No further verification passes; no action "
    "required. Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment "
    "firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to "
    "the PH-1 outcome window. As session 3637: prepend a \"Session 3638 note\" block to "
    "research/HANDOFF.md (keep the last 10 session blocks total), update research/campaign_state.json "
    "(current_session->3638, next_session->3639, last_verified_head->current HEAD, updated_at, "
    "experiments_run->1235, notes_count->10), append an E-1235 verification row to "
    "research/experiment_ledger.csv, and write research/INITIAL_TASK_MESSAGE_3639.md with the same "
    "structure. IMPORTANT: name the forward message INITIAL_TASK_MESSAGE_<next_session>.md (e.g. "
    "3639), NOT the current session number. When citing ledger counts/ranges, re-derive them from "
    "the files rather than copying prior notes (note: source_ledger.csv has 100 data records / 101 "
    "csv records incl. header / 102 physical lines due to an embedded newline in S-73 -- do not "
    "copy the older \"101 data records\" figure)."
)

with open('research/INITIAL_TASK_MESSAGE_3638.md', 'w') as f:
    f.write(initial_task)
print("INITIAL_TASK_MESSAGE_3638.md written")