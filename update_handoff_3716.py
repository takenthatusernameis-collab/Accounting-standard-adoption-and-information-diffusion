#!/usr/bin/env python3
import json
from datetime import datetime, timezone

NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
HEAD_FULL = '10837cf529b0f8bf0c23bc4a451db0d8a7b5afec'
HEAD_SHORT = '10837cf5'
PRIOR_HEAD = 'c4aaf158'
EXP_FROM = 1311
EXP_TO = 1312
RUN_ID = 'E-1312'
CUR = 3716
NEXT = 3717

# --- Read current HANDOFF.md ---
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

session_note = (
    "**Session 3716 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, "
    "D-151/Formal-close section at `## Formal close (Session 3275)`). No further verification "
    "passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm "
    "closed status; prior task read from durable handoff per standing instruction -- "
    "INITIAL_TASK_MESSAGE_3715.md, which was a degenerate one-line completion note "
    "'Session 3715 verification pass complete. Campaign closed/parked. Next session 3716.'; "
    "reconciled stale last_verified_head " + PRIOR_HEAD + "->**" + HEAD_FULL + "**). "
    "Re-derived committed state from files (D-037): `git fetch origin main` shows "
    "origin/main == HEAD == local at **" + HEAD_FULL + "**; working tree clean. "
    "`campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale "
    "**" + PRIOR_HEAD + "** to **" + HEAD_FULL + "**; `experiments_run` advanced **"
    + str(EXP_FROM) + "**->**" + str(EXP_TO) + "** (== appended run_id " + RUN_ID
    + "; session N -> N-404). Re-verified artifact digests directly this pass: "
    "`panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` "
    "/ 141 rows / 21 cols / 12 distinct non-empty `timing_cohort` (39 non-empty cells) / "
    "0 `in_registered_panel=true` (141 pending) / 129 empty `T_A` / 141 long-form `filing_route` "
    "PENDING A2 / 141 long-form `price_venue_set` PENDING A1; `panel_v1.1.csv` sha256 "
    "`40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols / "
    "8 `in_registered_panel=true` / 423 empty `T_A`; `source_ledger.csv` sha256 "
    "`314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57` / **100** csv data "
    "records (101 csv records incl. header; 102 physical lines due to one embedded newline in a "
    "quoted field, S-73); `experiment_ledger.csv` last row E-1311 -> appended " + RUN_ID
    + ". Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment "
    "firms with timestamped filing evidence plus delisted/terminal-return daily price coverage "
    "to the PH-1 outcome window."
)

# Split into session blocks (each note is a single line starting with '**Session ').
# Keep the 10 most recent blocks (new note is prepended at the top).
lines = handoff_content.strip().split('\n')
session_blocks = [l for l in lines if l.startswith('**Session ')]
session_blocks = session_blocks[-9:]
new_handoff = session_note + '\n\n' + '\n\n'.join(session_blocks) + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)
print("HANDOFF.md updated (Session 3716 note prepended; 10 blocks kept)")

# --- Update campaign_state.json ---
with open('research/campaign_state.json', 'r') as f:
    campaign_state = json.load(f)

campaign_state['current_session'] = CUR
campaign_state['next_session'] = NEXT
campaign_state['experiments_run'] = EXP_TO
campaign_state['last_verified_head'] = HEAD_FULL
campaign_state['notes_count'] = 10
campaign_state['updated_at'] = NOW
campaign_state['status'] = 'campaign_closed_parked_inconclusive'

with open('research/campaign_state.json', 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))
print("campaign_state.json updated")

# --- Append experiment_ledger.csv row ---
row = (
    RUN_ID + ',' + NOW + ',verification,'
    'Session 3716 verification pass (park unchanged; HEAD reconciled to ' + PRIOR_HEAD + '->'
    + HEAD_SHORT + '; origin/main == HEAD == local; working tree clean),'
    + HEAD_SHORT + ',v1.2,panel_v1.2.csv (141 rows),no gate advanced,none,'
    'primary estimand inconclusive by construction; PH-1 closed,verification only; '
    'no outcome-period returns computed or inspected\n'
)

with open('research/experiment_ledger.csv', 'r') as f:
    content = f.read()
content = content.rstrip('\n') + '\n' + row
with open('research/experiment_ledger.csv', 'w') as f:
    f.write(content)
print("experiment_ledger.csv updated (" + RUN_ID + " appended)")

# --- Write forward INITIAL_TASK_MESSAGE_3717.md ---
initial_task = (
    "Read research/HANDOFF.md and research/campaign_state.json; confirm the campaign is closed "
    "(PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at "
    "`## Formal close (Session 3275)` in research/decision_log.md). Verify origin/main == HEAD == "
    "local (D-037) and that the working tree is clean. No further verification passes are needed; "
    "no action is required beyond this verification pass. Binding constraint for any future resume "
    "(unchanged): obtain >=200 admitted treatment firms with timestamped filing evidence plus "
    "delisted/terminal-return daily price coverage to the PH-1 outcome window.\n\n"
    "As session 3717, do the following and nothing more:\n"
    "1. Prepend a \"Session 3717 note\" block to research/HANDOFF.md, keeping the last 10 session "
    "blocks total (i.e. retain the previous 9 and add yours).\n"
    "2. Update research/campaign_state.json: current_session->3717, next_session->3718, "
    "last_verified_head->current HEAD (full 40-char sha), updated_at->now (UTC), "
    "experiments_run->1313, notes_count->10.\n"
    "3. Append an E-1313 verification row to research/experiment_ledger.csv (same column format).\n"
    "4. Write research/INITIAL_TASK_MESSAGE_3718.md with this same structure.\n\n"
    "IMPORTANT conventions:\n"
    "- Name the forward message INITIAL_TASK_MESSAGE_<next_session>.md (e.g. 3718), NOT the current "
    "session number. Prior sessions 3714/3715 degenerated into one-line notes -- do not repeat that; "
    "write a full, clear message like this one.\n"
    "- Re-derive every cited count/range from the files rather than copying prior notes (D-037). "
    "Specifically: source_ledger.csv has 100 data records / 101 csv records incl. header / 102 "
    "physical lines (one embedded newline in quoted field S-73) -- do not copy any older "
    "\"101 data records\" figure.\n"
    "- experiments_run is a monotonic counter equal to the last ledger run_id (session N -> N-404): "
    "re-derive it from experiment_ledger.csv rather than copying the prior value.\n"
    "- Re-verify artifact sha256 digests directly (panel_v1.2.csv, panel_v1.1.csv, source_ledger.csv) "
    "and report them in the session note.\n"
    "- Do not compute outcome-period returns, do not open PH-1, do not use paid sources."
)

with open('research/INITIAL_TASK_MESSAGE_3717.md', 'w') as f:
    f.write(initial_task)
print("INITIAL_TASK_MESSAGE_3717.md written")