# Initial task message — Session 4074 (ACCTCLOCK campaign)

**Read this entire message before acting.** You are the next agent in the durable
handoff loop for the ACCTCLOCK campaign (`research/`).

## 1. Verify committed state first (do not trust the handoff's own counts)

- `git fetch origin main` and confirm `origin/main == HEAD == local`.
- Check `git status` (working tree must be clean before you start).
- Parse `research/campaign_state.json` with `json.load`.
- Re-derive panel counts by parsing `research/panel_v1.1.csv` and
  `research/panel_v1.2.csv` directly with the `csv` module.
- Confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py`:
  `python scripts/build_panel.py`; `git diff` clean after rebuild.
  Expect: 141 data rows, byte-identical,
  sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`.
- Parse `research/source_ledger.csv`, `research/experiment_ledger.csv`,
  `research/decision_log.md` and count rows live.
- Do **not** quote the handoff's own ledger counts as verified state -- re-derive them.
- Confirm `campaign_state.json` `last_verified_head` matches the commit you verify
  (`9e8d1b23dae8cc8d9e7a5fe6c0e3cc93a318be85`); correct it if stale.

## 2. Experiment-ledger anomaly (do not mis-fix)

`research/experiment_ledger.csv` contains a pre-existing out-of-sequence row
`E-3243` mid-file (a historical typo of a session number). A naive max-by-numeric-id
will surface `E-3243` and look like a regression -- it is not. The last sequential
row in file order is `E-1325`, and `experiments_run` 1325 == last E-row holds.
Do **NOT** change `experiments_run` to 3243 and do **NOT** delete the historical row
(append-only ledger).

## 3. Report the park honestly

The campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close,
D-151/Formal-close section at `## Formal close (Session 3275)` in
`research/decision_log.md`). No further verification passes; no action required.

Frozen gates:
- cohort gate **MET (12>=12)**
- `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows
- admitted treatment-firm count **still 0 < 200 (FAIL)**
- free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**

Primary estimand remains **inconclusive by construction**; **PH-1 remains closed**.
Do **not** compute outcome-period returns or inspect outcome data.
`research/results.md` must continue to report no results.

## 4. Only advance gates via free, lawful sources

Use only free public sources per D-032. Do **not** purchase data, provision
credentials, run GitHub Actions, or modify `.github/workflows/main.yml`.
If no advancement is possible, leave gates unchanged and report the park honestly.

## 5. FCA root navigation (D-098) -- closed, do not repeat unless the environment changes

No working RNS/filing path publishing an acceptance TIMESTAMP exists in this
environment; F-003 stays `not_retrieved`; `filing_route` stays PENDING.
Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`.
Do not re-probe unless the environment changes.

## 6. Update the durable handoff

- Prepend your session note to the top of `research/HANDOFF.md`.
- Keep the rolling-10 invariant: the file must hold exactly 10 note blocks --
  drop the oldest note block(s) when adding yours so the count stays 10.
- Rewrite/update §9 with a clear initial task message for the next agent, and
  also write `research/INITIAL_TASK_MESSAGE_<current_session+1>.md`
  (filename and body number = the session that will READ it).
- Update `research/campaign_state.json` if needed.
- Campaign is closed -- do **not** append to `research/experiment_ledger.csv`
  (no new E-row; `experiments_run` stays 1325).
- Commit and push.

## 7. Two-runner caution (from §0)

Before committing, run `git fetch origin main`. If the remote moved and you also
append to the three append-only ledgers, `git rebase origin/main` **will
conflict** -- resolve as D-035. Do not let a rebase conflict become a retry loop.

## 8. Ledger append caution (learned session 732)

`research/experiment_ledger.csv` contains embedded newlines inside quoted fields.
Append new rows with a raw text append
(`open(...).read() + "\n" + row`), never with `csv.writer`.
