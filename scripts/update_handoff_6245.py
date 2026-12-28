#!/usr/bin/env python3
import json
from datetime import datetime, timezone

RESEARCH = 'research'
HANDOFF = f'{RESEARCH}/HANDOFF.md'
STATE = f'{RESEARCH}/campaign_state.json'

NEW_SESSION = 6245
NEXT_SESSION = 6246
HEAD = '734042c45de964e870e5ff676c18045f02947b80'
PREV_HEAD = '72a99c2e4aaddf9334ecf43051f35add28e081b0'
EXPERIMENTS_RUN = 1325
UPDATED_AT = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

panel_v1_2_sha = 'd075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb'
panel_v1_1_sha = '40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df'

with open(HANDOFF, 'r') as f:
    handoff_content = f.read()

# Split into session note blocks separated by blank lines.
raw_blocks = [b for b in handoff_content.split('\n\n') if b.strip()]

session_blocks = []
for b in raw_blocks:
    if b.startswith('**Session '):
        session_blocks.append(b)

# session_blocks[0] is newest (6244), [-1] is oldest (6235). Keep 9 newest: 6244..6236, drop 6235.
kept = session_blocks[:9]

# Build Session 6245 note
session_note = (
    f"**Session {NEW_SESSION} note.** Read the prior agent task from the durable handoff "
    f"(§9, Session {NEW_SESSION-1} -> written for Session {NEW_SESSION}) and completed the delta-only verification cycle. "
    f"`git fetch origin main` shows origin/main == HEAD == local at **{HEAD[:8]}** "
    f"(full `{HEAD}`; Session {NEW_SESSION-1} handoff-update commit); `git status` clean. "
    f"Delta since prior `last_verified_head` **{PREV_HEAD[:8]}** touches only handoff-set files "
    f"(`research/HANDOFF.md`, `research/INITIAL_TASK_MESSAGE_{NEW_SESSION}.md`, `research/campaign_state.json`, "
    f"`scripts/update_handoff_{NEW_SESSION-1}.py`); no data artifacts touched; no re-derivation was triggered. "
    f"`research/campaign_state.json` parsed with `json.load`; reconciled stale `last_verified_head` **{PREV_HEAD}** to **{HEAD}** "
    f"(actual verified HEAD at start of Session {NEW_SESSION}); "
    f"`current_session` {NEW_SESSION-1}->{NEW_SESSION}; "
    f"`next_session` {NEW_SESSION}->{NEXT_SESSION}; "
    f"`experiments_run` unchanged **{EXPERIMENTS_RUN}**; "
    f"`notes_count` **10** (rolling-10 invariant maintained: retained the 9 newest existing blocks "
    f"[{NEW_SESSION-1}..{NEW_SESSION-9}] and added this note, dropping the oldest block {NEW_SESSION-10} "
    f"-- recoverable from git history); `updated_at` refreshed to **{UPDATED_AT}**. "
    f"Campaign CLOSED/PARKED/INCONCLUSIVE. Re-derived committed state live (D-037): `panel_v1.2.csv` sha256 "
    f"`{panel_v1_2_sha}` / **141** data rows / **21** cols / "
    f"**12** distinct non-empty `timing_cohort` (cohort gate MET 12>=12) / **0** `in_registered_panel=true` / **12** non-empty `T_A` (129 empty); "
    f"`panel_v1.1.csv` sha256 `{panel_v1_1_sha}` / **431** data rows / **19** cols / **8** `in_registered_panel=true` / **423** empty `T_A`; "
    f"`experiment_ledger.csv` **1333** raw lines / **1300** non-blank / **1331** csv records incl. header (33 blank records) / **1297** E-rows / "
    f"last sequential row E-1325 with pre-existing out-of-sequence `E-3243` at physical line index 1052 "
    f"and three pre-existing duplicate `E-1324` rows left unmodified (append-only ledger); "
    f"`source_ledger.csv` **101** data rows, numeric max source_id S-105 (lexicographic max S-99). "
    f"No append to `research/experiment_ledger.csv`. "
    f"This session ({NEW_SESSION}) prepends this note, keeps rolling 10 session blocks ({NEW_SESSION}..{NEW_SESSION-9}; drop {NEW_SESSION-10}), "
    f"writes `research/INITIAL_TASK_MESSAGE_{NEXT_SESSION}.md` for Session {NEXT_SESSION}."
)

new_blocks = [session_note] + kept
new_handoff = '\n\n'.join(new_blocks) + '\n\n'

# Build §9 for Session 6246
section9 = f"""## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session {NEXT_SESSION})

**Context.** This is the initial task message for Session {NEXT_SESSION}, written by Session {NEW_SESSION} as part of the durable handoff protocol. The campaign ACCTCLOCK is CLOSED/PARKED/INCONCLUSIVE. No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the Session {NEW_SESSION} handoff-update commit (see `git log --oneline -1`; reconcile `last_verified_head` to the actual verified HEAD at the start of Session {NEXT_SESSION}, which should be that commit, if it differs). `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:
- `current_session`: {NEXT_SESSION}
- `next_session`: {NEXT_SESSION + 1}
- `experiments_run`: {EXPERIMENTS_RUN}
- `notes_count`: 10
- `last_verified_head`: <Session {NEW_SESSION} handoff-update commit; see `git log --oneline -1`}}>
- `status`: `campaign_closed_parked_inconclusive`

**Task.** Read `research/HANDOFF.md` and `research/campaign_state.json`; confirm campaign closed (PARKED/INCONCLUSIVE). Verify origin/main == HEAD == local (D-037), working tree clean. Complete the delta-only verification cycle: if the delta since the recorded `last_verified_head` touches only handoff-set files, no re-derivation is needed; reconcile `last_verified_head` to the actual verified HEAD. Re-derive committed state live (D-037) and confirm stats unchanged: `panel_v1.2.csv` sha256 `{panel_v1_2_sha}` / **141** data rows / **21** cols / **12** distinct non-empty `timing_cohort` (cohort gate MET 12>=12) / **0** `in_registered_panel=true` / **12** non-empty `T_A` (**129** empty); `panel_v1.1.csv` sha256 `{panel_v1_1_sha}` / **431** data rows / **19** cols / **8** `in_registered_panel=true` / **423** empty `T_A`; `experiment_ledger.csv` **1333** raw lines / **1300** non-blank / **1331** csv records incl. header (33 blank records) / **1297** E-rows / last sequential row E-1325 with pre-existing out-of-sequence `E-3243` at physical line index 1052 (DictReader index 1020) and three pre-existing duplicate `E-1324` rows left unmodified (append-only ledger); `source_ledger.csv` **101** data rows, numeric max source_id S-105 (lexicographic max S-99). Campaign CLOSED/PARKED/INCONCLUSIVE. Do not append to `research/experiment_ledger.csv`. Commit and push.

**Update the durable handoff.** Prepend your Session {NEXT_SESSION} note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 Session note blocks; drop the oldest, Session {NEW_SESSION}), rewrite/update §9 with initial task message for Session {NEXT_SESSION + 1} (exactly one §9), write `research/INITIAL_TASK_MESSAGE_{NEXT_SESSION + 1}.md`. Update `research/campaign_state.json` if needed (current_session->{NEXT_SESSION + 1}, next_session->{NEXT_SESSION + 2}, last_verified_head, updated_at). Campaign is closed -- do not append to `research/experiment_ledger.csv`. Commit and push.

**Binding constraint for any future resume (unchanged):** obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.
"""

new_handoff += section9 + '\n'

with open(HANDOFF, 'w') as f:
    f.write(new_handoff)
print("HANDOFF.md updated")

# Write INITIAL_TASK_MESSAGE_6246.md
itm_path = f'{RESEARCH}/INITIAL_TASK_MESSAGE_{NEXT_SESSION}.md'
itm = f"""**Context.** This is the initial task message for Session {NEXT_SESSION}, written by Session {NEW_SESSION} as part of the durable handoff protocol. The campaign ACCTCLOCK is CLOSED/PARKED/INCONCLUSIVE. No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the Session {NEW_SESSION} handoff-update commit (see `git log --oneline -1`; reconcile `last_verified_head` to the actual verified HEAD at the start of Session {NEXT_SESSION}, which should be that commit, if it differs). `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:
- `current_session`: {NEXT_SESSION}
- `next_session`: {NEXT_SESSION + 1}
- `experiments_run`: {EXPERIMENTS_RUN}
- `notes_count`: 10
- `last_verified_head`: <Session {NEW_SESSION} handoff-update commit; see `git log --oneline -1`}}>
- `status`: `campaign_closed_parked_inconclusive`

**Task.** Read `research/HANDOFF.md` and `research/campaign_state.json`; confirm campaign closed (PARKED/INCONCLUSIVE). Verify origin/main == HEAD == local (D-037), working tree clean. Complete the delta-only verification cycle: reconcile `last_verified_head`. Re-derive committed state live (D-037) and confirm stats unchanged: `panel_v1.2.csv` sha256 `{panel_v1_2_sha}` / **141** data rows / **21** cols / **12** distinct non-empty `timing_cohort` (cohort gate MET 12>=12) / **0** `in_registered_panel=true` / **12** non-empty `T_A` (**129** empty); `panel_v1.1.csv` sha256 `{panel_v1_1_sha}` / **431** data rows / **19** cols / **8** `in_registered_panel=true` / **423** empty `T_A`; `experiment_ledger.csv` **1333** raw lines / **1300** non-blank / **1331** csv records incl. header (33 blank records) / **1297** E-rows / last sequential row E-1325 with pre-existing out-of-sequence `E-3243` at physical line index 1052 (DictReader index 1020) and three pre-existing duplicate `E-1324` rows left unmodified (append-only ledger); `source_ledger.csv` **101** data rows, numeric max source_id S-105 (lexicographic max S-99). Campaign CLOSED/PARKED/INCONCLUSIVE. Do not append to `research/experiment_ledger.csv`. Commit and push.

**Binding constraint for any future resume (unchanged):** obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.
"""
with open(itm_path, 'w') as f:
    f.write(itm)
print(itm_path + " written")

# Update campaign_state.json
with open(STATE, 'r') as f:
    campaign_state = json.load(f)

campaign_state['current_session'] = NEXT_SESSION
campaign_state['next_session'] = NEXT_SESSION + 1
campaign_state['experiments_run'] = EXPERIMENTS_RUN
campaign_state['last_verified_head'] = HEAD
campaign_state['notes_count'] = 10
campaign_state['updated_at'] = UPDATED_AT
campaign_state['status'] = 'campaign_closed_parked_inconclusive'

with open(STATE, 'w') as f:
    json.dump(campaign_state, f, separators=(', ', ': '))

print("campaign_state.json updated")
print("NOTE: experiment_ledger.csv NOT appended (campaign closed)")
