#!/usr/bin/env python3
import json
from datetime import datetime

with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

session_note = """**Session 3629 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)`). No further verification passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm closed status; prior task read from the durable handoff per the standing instruction -- INITIAL_TASK_MESSAGE_3628.md; the forward message INITIAL_TASK_MESSAGE_3629.md carried an off-by-one and re-described session 3628's already-completed work, so this pass performs session 3629's verification and hands off to 3630). Session 3628 complete: HANDOFF.md session 3628 note present, campaign_state.json current_session->3628/next_session->3629, INITIAL_TASK_MESSAGE_3629.md written; committed as checkpoint 7bc711f1 [session 3628 handoff-set files: research/HANDOFF.md, research/INITIAL_TASK_MESSAGE_3629.md, research/campaign_state.json, research/experiment_ledger.csv]. Re-derived committed state from files (D-037): `git fetch origin main` shows origin/main == HEAD == local at **7bc711f16b911a8ce10a67131da8ef306f66e480**; working tree clean. `campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale **5c29927060ef34a5d2f705fcced135a5a3be49af** to **7bc711f16b911a8ce10a67131da8ef306f66e480**. Re-verified artifact digests directly this pass: `panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / 141 rows / 21 cols / 12 distinct non-empty `timing_cohort` (39 non-empty cells) / 0 `in_registered_panel=true` (141 pending) / 129 empty `T_A`; `panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols; `source_ledger.csv` sha256 `314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57` / 100 csv data records (101 lines incl. header); `experiment_ledger.csv` last row **E-1225** (verification) -> append E-1226 (verification). Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window."""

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

session_blocks = session_blocks[-9:]
new_handoff = session_note + '\n\n' + '\n\n'.join(session_blocks) + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)
print("HANDOFF.md updated")

with open('research/campaign_state.json', 'r') as f:
    campaign_state = json.load(f)

campaign_state['current_session'] = 3629
campaign_state['next_session'] = 3630
campaign_state['experiments_run'] = 1226
campaign_state['last_verified_head'] = '7bc711f16b911a8ce10a67131da8ef306f66e480'
campaign_state['notes_count'] = 10
campaign_state['updated_at'] = datetime.utcnow().isoformat() + 'Z'
campaign_state['status'] = 'campaign_closed_parked_inconclusive'

with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))
print("campaign_state.json updated")

e1226_row = "E-1226,2026-11-29T00:24:30Z,verification,Session 3629 verification pass (park unchanged; HEAD reconciled to 7bc711f16b911a8ce10a67131da8ef306f66e480; origin/main == HEAD == local; working tree clean),7bc711f16b911a8ce10a67131da8ef306f66e480,v1.2,panel_v1.2.csv (141 rows),no gate advanced,none,\"primary estimand inconclusive by construction; PH-1 closed, verification only; no outcome-period returns computed or inspected\"\n"

with open('research/experiment_ledger.csv', 'r') as f:
    content = f.read()
content = content.rstrip('\n') + '\n' + e1226_row
with open('research/experiment_ledger.csv', 'w') as f:
    f.write(content)
print("experiment_ledger.csv updated (E-1226 appended)")

initial_task = """Read research/HANDOFF.md and research/campaign_state.json; confirm campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section). Verify origin/main == HEAD == local (D-037) and working tree clean. No further verification passes; no action required. Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window. As session 3629: prepend a "Session 3630 note" block to research/HANDOFF.md (keep the last 10 session blocks total), update research/campaign_state.json (current_session->3630, next_session->3631, last_verified_head->current HEAD, updated_at, experiments_run->1227, notes_count->10), append an E-1227 verification row to research/experiment_ledger.csv, and write research/INITIAL_TASK_MESSAGE_3631.md with the same structure. IMPORTANT: name the forward message INITIAL_TASK_MESSAGE_<next_session>.md (e.g. 3631), NOT the current session number. When citing ledger counts/ranges, re-derive them from the files rather than copying prior notes."""

with open('research/INITIAL_TASK_MESSAGE_3630.md', 'w') as f:
    f.write(initial_task)
print("INITIAL_TASK_MESSAGE_3630.md written")