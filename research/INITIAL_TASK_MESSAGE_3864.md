# INITIAL TASK MESSAGE FOR SESSION 3864

## Campaign Status: CLOSED / PARKED / INCONCLUSIVE

**Do not attempt to reopen or advance the campaign.** The campaign was formally closed at E-1068 (Session 3275, D-151). No further verification passes are required; no action is required beyond confirming the closed state.

---

## 1. Verify Committed State First

- Run `git fetch origin main` and confirm `origin/main == HEAD == local`.
- Check `git status` — working tree must be clean.
- Parse `research/campaign_state.json` with `json.load`.
- Re-derive panel counts by parsing `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module.
- Confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py` (`python scripts/build_panel.py`; `git diff` clean after rebuild).
- Parse source/decision/experiment ledgers and count their rows live. **Do not quote the handoff's own ledger counts as verified state — re-derive them.**
- Confirm `campaign_state.json` `last_verified_head` matches the commit you verify (**b4beb6442fa0c44c90fd62a407b6df5c03341392**); correct it if stale.

Expected verified state (Session 3863 re-derivation):
- `panel_v1.2.csv`: sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / 141 rows / 21 cols / 12 distinct non-empty `timing_cohort` / 0 `in_registered_panel=true` (141 pending) / 129 empty `T_A` / all 141 `filing_route` PENDING A2 / all 141 `price_venue_set` PENDING A1
- `panel_v1.1.csv`: sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols / 8 `in_registered_panel=true` / 423 empty `T_A`
- `source_ledger.csv`: sha256 `314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57` / 100 data records / max `source_id` S-99
- `experiment_ledger.csv`: last run_id **E-1325** (1299 E-rows)

---

## 2. Report the Park Honestly

The campaign is **CLOSED/PARKED/INCONCLUSIVE** (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in `research/decision_log.md`).

**Frozen gates:**
- Cohort gate: **MET (12≥12)**
- `filing_route` and `price_venue_set`: PENDING for all 141 PH-1 rows
- Admitted treatment-firm count: **still 0 < 200 (FAIL)**
- Free delisted/terminal-return price coverage: **not established (FAIL, D-042/E-047)**
- Primary estimand: **inconclusive by construction**
- **PH-1 remains closed**

**Do not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

---

## 3. Only Advance Gates via Free, Lawful Sources

- Use only free public sources per D-032.
- **Do not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
- If no advancement possible, leave gates unchanged and report park honestly.

---

## 4. FCA Root Navigation (D-098) — Closed, Do Not Repeat Unless the Environment Changes

- No working RNS/filing path publishing an acceptance TIMESTAMP exists in this environment; F-003 stays `not_retrieved`; `filing_route` stays PENDING.
- Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`.
- Do not re-probe unless the environment changes.

---

## 5. Update the Durable Handoff

- Prepend your session note to top of `research/HANDOFF.md` (keep the rolling-10 invariant: drop the oldest note block when adding yours).
- Rewrite/update §9 with a clear initial task message for the next agent.
- Also write `research/INITIAL_TASK_MESSAGE_<current_session+1>.md` (filename and body number = the session that will READ it, i.e. `current_session + 1`).
- Update `research/campaign_state.json` if needed.
- **Campaign is closed — do not append to `research/experiment_ledger.csv`** (no new E-row; `experiments_run` stays 1325).
- Commit and push.

---

## 6. Two-Runner Caution (from §0)

Before committing, run `git fetch origin main`. If remote moved and you also append to the three append-only ledgers, `git rebase origin/main` **will conflict** — resolve as D-035. Do not let rebase conflict become retry loop.

---

## 7. Ledger Append Caution (learned session 732)

`research/experiment_ledger.csv` contains embedded newlines inside quoted fields. Append new rows with a raw text append (`open(...).read() + "\n" + row`), never with `csv.writer`.