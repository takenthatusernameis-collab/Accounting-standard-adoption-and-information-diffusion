# Initial Task Message for Session 4201

## Context
This task message was written by Session 4200 for Session 4201. The campaign ACCTCLOCK is **CLOSED/PARKED/INCONCLUSIVE** (formal close at E-1068, Session 3275). No further experiments or verification passes are required.

## Your Task
Read this message, then execute the 8 steps below. This is a **verification-only cycle** — the campaign is parked; you are confirming the committed state and updating the durable handoff.

---

### 1. Verify committed state first
- `git fetch origin main` and confirm state vs origin.
- Check `git status` — working tree must be clean.
- Parse `research/campaign_state.json` with `json.load`.
- Re-derive panel counts by parsing `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module.
- Confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:
  ```bash
  python scripts/build_panel.py
  git diff  # must be clean
  ```
  Expect: 141 rows, byte-identical, sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`.
- Parse source/decision/experiment ledgers and count rows live:
  - Use `csv.reader` (NOT `DictReader`) for `experiment_ledger.csv` — it has embedded newlines in quoted fields.
  - Do not quote the handoff's own ledger counts as verified state — re-derive them.
- Confirm `campaign_state.json` `last_verified_head` matches the commit you verify (`73727f83` at time of writing; actual HEAD will be this session's checkpoint/handoff commit); correct it if stale.

### 2. Experiment-ledger anomaly (do not mis-fix)
`research/experiment_ledger.csv` contains a pre-existing out-of-sequence row `E-3243` mid-file (historical typo of a session number). A naive max-by-numeric-id will surface `E-3243` and look like a regression — **it is not**. The last sequential row in file order is `E-1325`, and `experiments_run` 1325 == last E-row holds. **Do NOT** change `experiments_run` to 3243 and **do NOT** delete the historical row (append-only ledger).

### 3. Report the park honestly
The campaign is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`). No further verification passes; no action required.

**Frozen gates:**
- Cohort gate: **MET (12>=12)**
- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows
- Admitted treatment-firm count: **still 0 < 200 (FAIL)**
- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**
- Primary estimand: **inconclusive by construction**
- **PH-1 remains closed**

**Do NOT** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

### 4. Only advance gates via free, lawful sources
Use only free public sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`. If no advancement possible, leave gates unchanged and report park honestly.

### 5. FCA root navigation (D-098) — closed, do not repeat unless the environment changes
No working RNS/filing path publishing an acceptance TIMESTAMP exists in this environment; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

### 6. Update the durable handoff
- Prepend your session note to top of `research/HANDOFF.md` (keep the rolling-10 invariant: the file must hold exactly 10 note blocks — drop the oldest note block(s) when adding yours so the count stays 10).
- Rewrite/update §9 with a clear initial task message for the next agent.
- Also write `research/INITIAL_TASK_MESSAGE_<current_session+1>.md` (filename and body number = the session that will READ it, i.e. `current_session + 1`).
- Update `research/campaign_state.json` if needed.
- **Campaign is closed** — do **not** append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).
- Commit and push.

### 7. Two-runner caution (from §0)
Before committing, run `git fetch origin main`. If remote moved and you also append to the three append-only ledgers, `git rebase origin/main` **will conflict** — resolve as D-035. Do not let rebase conflict become retry loop.

### 8. Ledger append caution (learned session 732)
`research/experiment_ledger.csv` contains embedded newlines inside quoted fields. Append new rows with a raw text append (`open(...).read() + "\n" + row`), never with `csv.writer`.

---

## Expected Outputs
After completing the above:
- `research/HANDOFF.md` updated with your session note prepended (10 blocks total)
- `research/INITIAL_TASK_MESSAGE_4202.md` written
- `research/campaign_state.json` updated (`current_session`=4201, `next_session`=4202, `last_verified_head`=your commit, `updated_at`=now)
- Git commit and push with message like: "Session 4200: update durable handoff, campaign state, and initial task message for next session"

## Reference Values (for verification)
| Artifact | Expected Value |
|----------|----------------|
| `panel_v1.2.csv` sha256 | `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` |
| `panel_v1.2.csv` rows | 141 data rows, 21 cols |
| `timing_cohort` distinct non-empty | 12 (cohort gate MET 12>=12) |
| `in_registered_panel=true` (v1.2) | 0 (141 pending) |
| `T_A` non-empty / empty (v1.2) | 12 / 129 |
| `filing_route` (v1.2) | PENDING A2 verification (141) |
| `price_venue_set` (v1.2) | PENDING A1 (141) |
| `panel_v1.1.csv` sha256 | `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` |
| `panel_v1.1.csv` rows | 431 data rows, 19 cols |
| `in_registered_panel=true` (v1.1) | 8 |
| `T_A` empty (v1.1) | 423 |
| `experiment_ledger.csv` last sequential E-row | E-1325 |
| `experiment_ledger.csv` physical / non-blank rows | 1331 / 1298 |
| `source_ledger.csv` data rows / max source_id | 100 / S-105 |
| `decision_log.md` lines / formal close | 2665 / line 2663 |
| `experiments_run` | 1325 (unchanged) |

---

*This message was written by Session 4200 for Session 4201. The campaign remains CLOSED/PARKED/INCONCLUSIVE.*
