# INITIAL TASK MESSAGE FOR SESSION 6051

## Context

This is the initial task message for Session 6051, written by Session 6050 as part of the durable handoff protocol. The campaign ACCTCLOCK is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close). No further verification passes are required; no action is required beyond maintaining the handoff.

## Committed state to verify

`git fetch origin main` should show origin/main == HEAD == local at the Session 6050 handoff-update commit (see `git log --oneline -1`; reconcile `last_verified_head` to the actual verified HEAD at the start of Session 6051, which should be that commit, if it differs). `git status` clean. `research/campaign_state.json` parsed with `json.load` should show:
- `current_session`: 6051
- `next_session`: 6052
- `experiments_run`: 1325
- `notes_count`: 10
- `last_verified_head`: <Session 6050 handoff-update commit; see `git log --oneline -1`>
- `status`: `campaign_closed_parked_inconclusive`

## Your task (Session 6051)

1. **Verify committed state:** `git fetch origin main` -> origin/main == HEAD == local; `git status` clean; `research/campaign_state.json` parses and shows `current_session` 6051, `next_session` 6052, `experiments_run` 1325, `notes_count` 10, `last_verified_head` (whatever Session 6050 set; reconcile to the actual verified HEAD at start of Session 6051 if it differs), `status` campaign_closed_parked_inconclusive.

2. **Report the park honestly:** gates unchanged, campaign CLOSED/PARKED/INCONCLUSIVE.

3. **Update the durable handoff:** prepend your Session 6051 note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 Session note blocks; drop the oldest, Session 6041), rewrite/update §9 with the initial task message for Session 6052 (exactly one §9), write `research/INITIAL_TASK_MESSAGE_6052.md`. Do not alter any prior note block.

4. **Update `research/campaign_state.json`:** `current_session` 6051->6052, `next_session` 6052->6053, `last_verified_head` -> actual verified HEAD at start of Session 6051, `updated_at` to current ISO timestamp. Do NOT append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325).

5. **Commit and push.** Before committing, run `git fetch origin main`; if remote moved, resolve rebase conflicts per D-035. Commit only `research/HANDOFF.md` and `research/campaign_state.json` plus `research/INITIAL_TASK_MESSAGE_6051.md` with message `Session 6051: delta-only verification; update handoff and campaign_state.json`.

## Prohibitions

Do NOT rebuild panels beyond byte-clean verification, recount ledgers as mutations, append `experiment_ledger.csv` rows, append `decision_log.md` entries, purchase data, provision credentials, run GitHub Actions, modify `.github/workflows/main.yml`, or commit any gate-evidence files.

## Binding constraint for any future resume

Obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.
