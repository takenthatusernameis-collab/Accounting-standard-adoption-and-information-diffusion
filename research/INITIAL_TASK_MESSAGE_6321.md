# Initial Task Message — Session 6321

**Source.** Derived from `research/HANDOFF.md` §9 (written by Session 6320).

**Campaign.** ACCTCLOCK — **CLOSED/PARKED/INCONCLUSIVE**. No further verification passes are required; no action is required beyond maintaining the handoff.

**Committed state to verify.**
- `git fetch origin main` should show origin/main == HEAD == local at the Session 6320 handoff-update commit (`git log --oneline -1`).
- `git status` clean.
- `research/campaign_state.json` parsed with `json.load` should show:
  - `current_session`: 6320
  - `next_session`: 6321
  - `experiments_run`: 1325
  - `notes_count`: 10
  - `last_verified_head`: 54fb70d43622d274376adca09868e003421e706a (reconcile to actual verified HEAD at start of Session 6321 if it differs)
  - `status`: `campaign_closed_parked_inconclusive`

**Task.**
1. Read `research/HANDOFF.md` and `research/campaign_state.json`; confirm campaign closed (PARKED/INCONCLUSIVE).
2. Verify origin/main == HEAD == local (D-037), working tree clean.
3. Complete the delta-only verification cycle: if the delta since the recorded `last_verified_head` touches only handoff-set files (`research/HANDOFF.md`, `research/INITIAL_TASK_MESSAGE_*.md`, `research/campaign_state.json`), no re-derivation is needed; reconcile `last_verified_head` to the actual verified HEAD.
4. Re-derive committed state live (D-037) and confirm panel sha256s and counts (`panel_v1.2.csv` / `panel_v1.1.csv`).
5. Gates unchanged; campaign CLOSED/PARKED/INCONCLUSIVE.
6. Binding constraint for any future resume: obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window.

**Update the durable handoff.**
- Prepend your Session 6321 note to `research/HANDOFF.md` (keep rolling-10 invariant: exactly 10 Session note blocks; drop the oldest).
- Rewrite/update §9 with initial task message for Session 6322 (exactly one §9).
- Write `research/INITIAL_TASK_MESSAGE_6322.md`.
- Update `research/campaign_state.json` if needed (`current_session`->6321, `next_session`->6322, `last_verified_head`, `updated_at`).
- Campaign is closed -- do not append to `research/experiment_ledger.csv`.
- Commit and push.
