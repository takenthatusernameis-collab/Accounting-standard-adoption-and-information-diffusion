#!/usr/bin/env python3
import json
import re
from datetime import datetime, timezone

now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
HEAD = 'd9a3a2142be5a6dc65ffa4214ab0cf8e0cf3fa9e'
PRIOR_HEAD = 'aa8e53cf75d7376c3bb4b86423f278487248b4f0'

with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

session_note = (
    "**Session 3595 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, "
    "D-151/Formal-close section at `## Formal close (Session 3275)`). No further verification "
    "passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm "
    "closed status; prior task read from the durable handoff per the standing instruction -- "
    "INITIAL_TASK_MESSAGE_3595.md). Session 3594 complete: HANDOFF.md session 3594 note present, "
    "campaign_state.json current_session->3594/next_session->3595, INITIAL_TASK_MESSAGE_3595.md "
    "written; committed as checkpoint a6a5a8b6 [session 3594 handoff-set files] plus d9a3a214 "
    "[update_session_3594.py]. Re-derived committed state from files (D-037): `git fetch origin main` "
    "shows origin/main == HEAD == local at **" + HEAD + "**; working tree clean (HEAD advanced from "
    "prior session's `last_verified_head` **" + PRIOR_HEAD + "** to **" + HEAD + "** via checkpoints "
    "a6a5a8b6 [session 3594 handoff-set files: research/HANDOFF.md, research/campaign_state.json, "
    "research/INITIAL_TASK_MESSAGE_3595.md, research/experiment_ledger.csv] + d9a3a214 "
    "[update_session_3594.py]; no production code changed). `campaign_state.json` parsed with "
    "`json.load`; `last_verified_head` corrected from stale **" + PRIOR_HEAD + "** to **" + HEAD + "**. "
    "Re-verified artifact digests directly this pass: `panel_v1.2.csv` sha256 "
    "`d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / 141 rows / 21 cols / "
    "12 distinct non-empty `timing_cohort` (39 non-empty cells) / 0 `in_registered_panel=true` "
    "(141 `pending`) / 129 empty `T_A` / 141 long-form `filing_route` PENDING A2 verification / "
    "141 long-form `price_venue_set` PENDING A1 / rebuild byte-identical "
    "(`python3 scripts/build_panel.py --out /tmp/panel_rebuild_3595.csv` cmp clean, same sha); "
    "`panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / "
    "431 rows / 19 cols / 8 `in_registered_panel=true` (423 `pending`) / 423 empty `T_A`; "
    "`source_ledger.csv` sha256 `314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57` / "
    "100 csv data records (re-derived via csv.DictReader); `experiment_ledger.csv` 1194 physical "
    "lines / last row **E-1191** (verification) -> append E-1192 (verification). Binding constraint "
    "for any future resume (unchanged): obtain >=200 admitted treatment firms with timestamped filing "
    "evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window."
)

# Split existing content into session blocks (newest-first order preserved).
pattern = re.compile(r'(?m)^\*\*Session \d+ note\.\*\*')
matches = list(pattern.finditer(handoff_content))
blocks = []
for i, m in enumerate(matches):
    start = m.start()
    end = matches[i + 1].start() if i + 1 < len(matches) else len(handoff_content)
    blocks.append(handoff_content[start:end].strip())

# Prepend new note, keep the 10 most recent blocks total.
all_blocks = [session_note] + blocks
all_blocks = all_blocks[:10]
new_handoff = '\n\n'.join(all_blocks) + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)
print("HANDOFF.md updated; blocks kept:", len(all_blocks))

# Update campaign_state.json
with open('research/campaign_state.json', 'r') as f:
    campaign_state = json.load(f)

campaign_state['current_session'] = 3595
campaign_state['next_session'] = 3596
campaign_state['experiments_run'] = 1192
campaign_state['last_verified_head'] = HEAD
campaign_state['notes_count'] = 10
campaign_state['updated_at'] = now
campaign_state['status'] = 'campaign_closed_parked_inconclusive'

with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))
print("campaign_state.json updated")

# Append E-1192 verification row to experiment_ledger.csv
e1192_row = (
    "E-1192," + now + ",verification,Session 3595 verification pass (park unchanged; HEAD reconciled "
    "to " + HEAD + "; origin/main == HEAD == local; working tree clean)," + HEAD + ",v1.2,"
    "panel_v1.2.csv (141 rows),no gate advanced,none,primary estimand inconclusive by construction; "
    "PH-1 closed,verification only; no outcome-period returns computed or inspected\n"
)

with open('research/experiment_ledger.csv', 'r') as f:
    content = f.read()
content = content.rstrip('\n') + '\n' + e1192_row
with open('research/experiment_ledger.csv', 'w') as f:
    f.write(content)
print("experiment_ledger.csv updated (E-1192 appended)")

# Write INITIAL_TASK_MESSAGE_3596.md (forward message = next_session)
initial_task_message = (
    "Read research/HANDOFF.md and research/campaign_state.json; confirm campaign closed "
    "(PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section). Verify origin/main == "
    "HEAD == local (D-037) and working tree clean. No further verification passes; no action "
    "required. Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment "
    "firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the "
    "PH-1 outcome window. As session 3595: prepend a \"Session 3596 note\" block to research/HANDOFF.md "
    "(keep the last 10 session blocks total), update research/campaign_state.json "
    "(current_session->3596, next_session->3597, last_verified_head->current HEAD, updated_at, "
    "experiments_run->1193, notes_count->10), append an E-1193 verification row to "
    "research/experiment_ledger.csv, and write research/INITIAL_TASK_MESSAGE_3597.md with the same "
    "structure. IMPORTANT: name the forward message INITIAL_TASK_MESSAGE_<next_session>.md (e.g. "
    "3597), NOT the current session number. When citing ledger counts/ranges, re-derive them from the "
    "files rather than copying prior notes."
)

with open('research/INITIAL_TASK_MESSAGE_3596.md', 'w') as f:
    f.write(initial_task_message)
print("INITIAL_TASK_MESSAGE_3596.md written")