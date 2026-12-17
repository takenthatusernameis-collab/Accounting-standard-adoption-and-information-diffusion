#!/usr/bin/env python3
import json
import re
from datetime import datetime, timezone
from pathlib import Path

SESSION = 4741
NEXT = 4742
ACTUAL_HEAD = "10b6432a6052326159d8476c71e600b39e71f8a7"
OLD_HEAD = "07460d4ccfbe96d6224df1f19f6cec1369b73bfc"
NOW = datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')
SHA = "d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb"

note = (
    f"**Session {SESSION} note.** Verified committed state. `git fetch origin main` shows origin/main == HEAD == local at "
    f"**{ACTUAL_HEAD[:7]}** (full `{ACTUAL_HEAD}`; verified HEAD at the start of Session {SESSION}; reconciled "
    f"`last_verified_head` {OLD_HEAD}->**{ACTUAL_HEAD}**). `git status` clean. `research/campaign_state.json` parsed with "
    f"`json.load`; `current_session` 4740->{SESSION}; `next_session` {SESSION}->{NEXT}; `last_verified_head` reconciled "
    f"{OLD_HEAD}->**{ACTUAL_HEAD}**; `updated_at` refreshed to {NOW}. Gates unchanged; panel/ledger counts re-derived "
    f"unchanged (panel_v1.2 141 rows/21 cols, 12 distinct non-empty timing_cohort values, 39 of 141 rows have non-empty "
    f"timing_cohort (cohort gate MET 12>=12 per D-037), 0 `in_registered_panel=true` (141 pending), sha256 `{SHA}` and "
    f"byte-identical rebuild via `scripts/build_panel.py` to /tmp/panel_rebuild_{SESSION}.csv; panel_v1.1 431 rows/19 cols, "
    f"8 `in_registered_panel=true`, 8 non-empty `T_A`/423 empty `T_A`; source ledger 100 data records last S-105, numeric "
    f"max S-105 (S-100..S-104 absent); experiment ledger 1330 non-header csv rows / 1297 non-blank DictReader records "
    f"last sequential E-1325, max E-id 3243 with pre-existing out-of-sequence anomaly E-3243 at DictReader zero-based "
    f"index 1020, `experiments_run` 1325 == last sequential E-row holds). Campaign remains **CLOSED/PARKED/INCONCLUSIVE**. "
    f"Rolling-10: prepended this note and dropped Sessions 4731 and 4730 (the prior handoff still contained 11 blocks; "
    f"the 10-block invariant is enforced here, blocks now 4741, 4740, 4739, 4738, 4737, 4736, 4735, 4734, 4733, 4732); "
    f"exactly one §9 (now for Session {NEXT}); no E-row appended. `campaign_state.json`: `current_session` 4740 -> "
    f"**{SESSION}**; `next_session` {SESSION} -> **{NEXT}**; `experiments_run` 1325; `notes_count` 10; "
    f"`last_verified_head` reconciled to **{ACTUAL_HEAD}**; `updated_at` refreshed to {NOW}; status "
    f"`campaign_closed_parked_inconclusive`."
)

body = f"""**Context.** This is the initial task message for Session {NEXT}, written by Session {SESSION} as part of the durable handoff protocol. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.** `git fetch origin main` should show origin/main == HEAD == local at the Session {SESSION} handoff-update commit (see `git log --oneline -1`; reconcile `last_verified_head` to the actual verified HEAD at the start of Session {NEXT} if it differs). `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:
- `current_session`: 4741
- `next_session`: {NEXT}
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: `{ACTUAL_HEAD}` (reconcile to actual verified HEAD at start of Session {NEXT} if it differs)
- `status`: `campaign_closed_parked_inconclusive`
- `primary_estimand`: `inconclusive_by_construction`

**Re-derive panel counts (D-037).** Parse `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:

```
python3 scripts/build_panel.py --out /tmp/panel_rebuild_{NEXT}.csv
# wrote 141 rows to /tmp/panel_rebuild_{NEXT}.csv
# candidate jurisdictions: 141; condition-2 verified: 12
```
Expected: 141 rows, byte-identical (`cmp` clean), sha256 `{SHA}`.

**Panel_v1.2.csv expected derived counts:**
- 141 data rows / 21 cols
- 12 distinct non-empty `timing_cohort` values; 39 of 141 rows have non-empty timing_cohort (cohort gate MET 12>=12 per D-037)
- 0 `in_registered_panel=true` (141 `pending`)
- 12 non-empty `T_A` / 129 empty `T_A`
- `filing_route` and `price_venue_set` remain PENDING (A2 and A1 respectively) for all 141 PH-1 rows

**Panel_v1.1.csv expected derived counts:**
- 431 data rows / 19 cols
- 8 `in_registered_panel=true` (423 `pending`)
- 8 non-empty `T_A` / 423 empty `T_A`

**Source ledger:** `research/source_ledger.csv` — 100 data rows (csv.reader / DictReader records), last in file order and numeric max source_id **S-105** (S-01..S-99, S-105; S-100..S-104 absent).

**Experiment ledger:** `research/experiment_ledger.csv` — last sequential row in file order: **E-1325**. 1330 non-header csv rows / 1297 non-blank records via `csv.DictReader` (33 blank rows are skipped by DictReader). Pre-existing out-of-sequence anomaly **E-3243** at DictReader zero-based index **1020** (equivalently csv.reader non-header index 1049; verified by direct re-derivation in Session 4668). Do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger). `experiments_run` 1325 == last sequential E-row holds.

**Gates (frozen, no change):**
- Cohort gate: **MET (12>=12 per D-037)**
- Admitted treatment-firm count: **still 0 < 200 (FAIL)**
- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**
- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows

**Campaign status:** **CLOSED/PARKED/INCONCLUSIVE**. Primary estimand **inconclusive by construction**. **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

**Constraints:**
- Only advance gates via free, lawful sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
- FCA root navigation (D-098) — closed, do not repeat unless the environment changes. No working RNS/filing path publishing an acceptance TIMESTAMP exists; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

**Your task (Session {NEXT}):**
1. Verify committed state as described above (reconcile `last_verified_head` to the actual verified HEAD at the start of Session {NEXT} if it differs from `{ACTUAL_HEAD}`).
2. Report the park honestly (gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE).
3. Update the durable handoff: prepend your session note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 note blocks), rewrite/update §9 with initial task message for Session {NEXT+1} (exactly one §9), write `research/INITIAL_TASK_MESSAGE_{NEXT+1}.md` for the agent after you.
4. Update `research/campaign_state.json`: `current_session` 4741->{NEXT}, `next_session` {NEXT}->{NEXT+1}, `last_verified_head` `{ACTUAL_HEAD}`->actual verified HEAD at start of Session {NEXT} (reconciled), `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
5. Commit and push. Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035."""

section9 = f"## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session {NEXT})\n\n{body}"

handoff_path = Path('research/HANDOFF.md')
handoff = handoff_path.read_text()
sec9_idx = handoff.find('## §9')
before = handoff[:sec9_idx] if sec9_idx > 0 else handoff

def sess_num(line):
    m = re.match(r'\*\*Session (\d+) note\.\*\*', line)
    return int(m.group(1)) if m else None

notes = []
seen = {}
for line in before.splitlines():
    if line.startswith('**Session ') and ' note.**' in line[:40]:
        n = sess_num(line)
        if n is not None:
            seen[n] = line
notes = [line for _, line in sorted(seen.items(), reverse=True)]
kept = notes[:9]  # newest nine existing; new note makes ten

new_handoff = note + '\n\n' + '\n\n'.join(kept) + '\n\n' + section9 + '\n'
handoff_path.write_text(new_handoff)

Path(f'research/INITIAL_TASK_MESSAGE_{NEXT}.md').write_text(
    f"# Initial Task Message for Session {NEXT}\n\n{body}"
)

state = json.loads(Path('research/campaign_state.json').read_text())
state['current_session'] = SESSION
state['next_session'] = NEXT
state['last_verified_head'] = ACTUAL_HEAD
state['updated_at'] = NOW
Path('research/campaign_state.json').write_text(
    json.dumps(state, separators=(', ', ': ')) + '\n'
)

print('HANDOFF.md updated')
print('INITIAL_TASK_MESSAGE_%d.md written' % NEXT)
print('campaign_state.json updated')