import json
from datetime import datetime, timezone

ROOT = "/home/runner/work/Accounting-standard-adoption-and-information-diffusion/Accounting-standard-adoption-and-information-diffusion"
HANDOFF = f"{ROOT}/research/HANDOFF.md"
STATE = f"{ROOT}/research/campaign_state.json"
NEXT_MSG = f"{ROOT}/research/INITIAL_TASK_MESSAGE_3899.md"

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

note = (
    "**Session 3898 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, "
    "D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, "
    "line 2663; D-151 at line 2646). No further verification passes; no action required. "
    "Acknowledged prior task (read HANDOFF/campaign_state and confirm closed status; prior task read "
    "from durable handoff per standing instruction -- INITIAL_TASK_MESSAGE_3898.md / HANDOFF §9 for "
    "Session 3898). Re-derived committed state from files (D-037): `git fetch origin main` shows "
    "origin/main == HEAD == local at **eb956e1ff3830af4a8d75a602f4cb41eb3fd6769**; working tree clean "
    "(and `git diff` empty after `python scripts/build_panel.py` -- rebuilt file byte-identical, sha "
    "unchanged). HEAD moved from the **347ad62bf70faa6be97e5095d9ecebe228712299** recorded in the 3897 "
    "handoff to **eb956e1ff3830af4a8d75a602f4cb41eb3fd6769** via one commit, eb956e1f `Session 3897: "
    "verification pass; update handoff and campaign_state; write INITIAL_TASK_MESSAGE_3898`, which "
    "touched only the handoff-set files `research/HANDOFF.md`, `research/campaign_state.json`, "
    "`research/INITIAL_TASK_MESSAGE_3898.md` (plus the `update_handoff_3896.py` generator script). "
    "`campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale "
    "**347ad62bf70faa6be97e5095d9ecebe228712299** to **eb956e1ff3830af4a8d75a602f4cb41eb3fd6769**; "
    "`current_session` 3897->3898; `next_session` 3898->3899; `experiments_run` unchanged **1325** "
    "(== last ledger row run_id E-1325; campaign closed, no new E-row appended); `notes_count` **10** "
    "(rolling-10 invariant maintained: retained the 9 newest existing blocks [3897..3889] and added "
    "this note, dropping the oldest block 3888 -- recoverable from git history); `updated_at` refreshed "
    f"to **{now}**. Re-verified artifact digests directly this pass: panel rebuild clean (`git diff` "
    "empty after `python scripts/build_panel.py`; rebuilt file byte-identical, sha unchanged); "
    "`panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / "
    "141 rows / 21 cols / 12 distinct non-empty `timing_cohort` / 0 `in_registered_panel=true` "
    "(141 pending) / 12 non-empty `T_A` / all 141 `filing_route` PENDING A2 verification of a filing "
    "route that publishes an acceptance TIMESTAMP / all 141 `price_venue_set` PENDING A1 (price vendors "
    "and their licensing are not yet authorised); `panel_v1.1.csv` sha256 "
    "`40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols / "
    "8 `in_registered_panel=true` / 8 non-empty `T_A`; `source_ledger.csv` sha256 "
    "`314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57` / 101 data rows; "
    "`experiment_ledger.csv` last row run_id E-1325 (1325 total). No gate advanced.\n\n"
)

with open(HANDOFF) as fh:
    text = fh.read()

# Split off the §9 section so we can rewrite it independently.
marker = "## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT"
idx = text.index(marker)
body = text[:idx]
section9 = text[idx:]

# Drop the oldest note block (Session 3888) to keep the rolling-10 invariant.
oldest = "**Session 3888 note.**"
oi = body.index(oldest)
# The block runs until the next blank line separating it from §9 (end of body).
body = body[:oi].rstrip() + "\n\n"

# Prepend the new note.
body = note + body

section9_new = (
    "## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 3899)\n\n"
    "1. **Verify committed state first.** `git fetch origin main` and confirm state vs origin. Check "
    "`git status`. Parse `research/campaign_state.json` with `json.load`. Re-derive panel counts. "
    "Confirm `campaign_state.json` `last_verified_head` matches the commit you verify "
    "(**eb956e1ff3830af4a8d75a602f4cb41eb3fd6769**); correct it if stale.\n\n"
    "2. **Report the park honestly.** The campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close, "
    "D-151). Frozen gates: cohort gate MET (12≥12); `filing_route` and `price_venue_set` PENDING for "
    "all 141 PH-1 rows; admitted treatment-firm count still 0 < 200 (FAIL); free "
    "delisted/terminal-return price coverage not established (FAIL, D-042/E-047). Primary estimand "
    "remains inconclusive by construction; PH-1 remains closed. Do not compute outcome-period returns "
    "or inspect outcome data. `research/results.md` must continue to report no results.\n\n"
    "3. **Only advance gates via free, lawful sources.** Use only free public sources per D-032. Do not "
    "purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`. "
    "If no advancement possible, leave gates unchanged and report park honestly.\n\n"
    "4. **FCA root navigation (D-098) -- closed.** No working RNS/filing path publishing an acceptance "
    "TIMESTAMP exists in this environment; F-003 stays `not_retrieved`; `filing_route` stays PENDING. "
    "Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the "
    "environment changes.\n\n"
    "5. **Update the durable handoff.** Prepend your session note to top of `research/HANDOFF.md` (keep "
    "rolling-10 invariant: exactly 10 note blocks). Rewrite §9 with a clear initial task message for the "
    "next agent, and also write `research/INITIAL_TASK_MESSAGE_<current_session+1>.md`. Update "
    "`research/campaign_state.json` if needed. Campaign is closed -- do not append to "
    "`research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325). Commit and push.\n\n"
    "6. **Two-runner caution (from §0).** Before committing, run `git fetch origin main`. If remote "
    "moved and you also append to the three append-only ledgers, `git rebase origin/main` will conflict "
    "-- resolve as D-035.\n\n"
    "7. **Ledger append caution (learned session 732).** `research/experiment_ledger.csv` contains "
    "embedded newlines inside quoted fields. Append new rows with raw text append, never with "
    "`csv.writer`.\n\n"
    "(End of file)\n"
)

with open(HANDOFF, "w") as fh:
    fh.write(body + section9_new)

# Update campaign_state.json
with open(STATE) as fh:
    state = json.load(fh)
state["current_session"] = 3898
state["next_session"] = 3899
state["last_verified_head"] = "eb956e1ff3830af4a8d75a602f4cb41eb3fd6769"
state["notes_count"] = 10
state["experiments_run"] = 1325
state["updated_at"] = now
with open(STATE, "w") as fh:
    json.dump(state, fh, indent=2, sort_keys=True)
    fh.write("\n")

# Write next initial task message
msg = f"""# INITIAL TASK MESSAGE — Session 3899

Read the prior agent task from the durable handoff and complete it. Then update the handoff and write a clear initial task message for the next agent.

Standing instruction: read HANDOFF/campaign_state and confirm closed status; prior task read from durable handoff per standing instruction.

1. Verify committed state first (`git fetch origin main`, `git status`, parse campaign_state.json, panel rebuild clean). Confirm `last_verified_head` matches eb956e1ff3830af4a8d75a602f4cb41eb3fd6769; correct if stale.

2. Report the park honestly (CLOSED/PARKED/INCONCLUSIVE; E-1068 formal close, D-151). Frozen gates: cohort MET (12≥12); filing_route and price_venue_set PENDING for all 141 PH-1 rows; admitted treatment-firm count 0 < 200 (FAIL); free delisted/terminal-return price coverage not established (FAIL, D-042/E-047). Primary estimand inconclusive by construction; PH-1 closed. Do not compute outcome-period returns or inspect outcome data. results.md must report no results.

3. Only advance gates via free, lawful sources (D-032). Do not purchase data, provision credentials, run GitHub Actions, or modify .github/workflows/main.yml. If no advancement possible, leave gates unchanged and report park honestly.

4. FCA root navigation (D-098) closed; do not re-probe unless environment changes.

5. Update durable handoff: prepend session note (rolling-10 invariant, exactly 10 blocks), rewrite §9, write INITIAL_TASK_MESSAGE_3900.md, update campaign_state.json. Campaign closed -- do not append to experiment_ledger.csv (experiments_run stays 1325). Commit and push.

6. Two-runner caution: fetch before commit.

7. Ledger append caution: raw text append only.
"""
with open(NEXT_MSG, "w") as fh:
    fh.write(msg)

print("OK", now)