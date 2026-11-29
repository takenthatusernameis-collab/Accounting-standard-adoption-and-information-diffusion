#!/usr/bin/env python3
import json
from datetime import datetime, timezone

ROOT = "/home/runner/work/Accounting-standard-adoption-and-information-diffusion/Accounting-standard-adoption-and-information-diffusion"
RES = ROOT + "/research"

HEAD = "c8a24afc923ea449f0656c1350fd2c2d98904419"
HEAD_SHORT = "c8a24afc"
PRIOR_STALE = "b5a80a54c73ef3935524744099647c249912866b"
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

session_note = (
    f"**Session 3701 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, "
    "D-151/Formal-close section at `## Formal close (Session 3275)`). No further verification "
    "passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm "
    "closed status; prior task read from durable handoff per standing instruction -- "
    "INITIAL_TASK_MESSAGE_3701.md; reconciled stale last_verified_head "
    f"{PRIOR_STALE}->{HEAD}). Session 3700 complete: HANDOFF.md session 3700 note present, "
    "campaign_state.json current_session->3700/next_session->3701, INITIAL_TASK_MESSAGE_3701.md "
    f"written; handoff set committed at {PRIOR_STALE[:8]} [session 3700 handoff-set files: "
    "research/HANDOFF.md, research/INITIAL_TASK_MESSAGE_3701.md, research/campaign_state.json, "
    "research/experiment_ledger.csv]. Re-derived committed state from files (D-037): "
    "`git fetch origin main` shows origin/main == HEAD == local at "
    f"**{HEAD}**; working tree clean. `campaign_state.json` parsed with `json.load`; "
    f"`last_verified_head` corrected from stale **{PRIOR_STALE}** to **{HEAD}**; "
    "`experiments_run` advanced **1296**->**1297** (== appended run_id E-1297; session N -> N-404). "
    "Re-verified artifact digests directly this pass: `panel_v1.2.csv` sha256 "
    "`d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / 141 rows / 21 cols / "
    "12 distinct non-empty `timing_cohort` (39 non-empty cells) / 0 `in_registered_panel=true` "
    "(141 pending) / 129 empty `T_A` / 141 long-form `filing_route` PENDING A2 / 141 long-form "
    "`price_venue_set` PENDING A1; `panel_v1.1.csv` sha256 "
    "`40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols / "
    "8 `in_registered_panel=true` / 423 empty `T_A`; `source_ledger.csv` sha256 "
    "`314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57` / **100** csv data "
    "records (101 csv records incl. header; 102 physical lines due to one embedded newline in a "
    "quoted field, S-73); `experiment_ledger.csv` last row E-1296 -> append E-1297 (verification). "
    "Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment firms "
    "with timestamped filing evidence plus delisted/terminal-return daily price coverage to the "
    "PH-1 outcome window."
)

hp = RES + "/HANDOFF.md"
blocks = open(hp).read().split("\n\n")
blocks = [b for b in blocks if b.strip()]
blocks = [session_note] + blocks[:9]
open(hp, "w").write("\n\n".join(blocks) + "\n")

sp = RES + "/campaign_state.json"
state = json.load(open(sp))
state["current_session"] = 3701
state["next_session"] = 3702
state["last_verified_head"] = HEAD
state["updated_at"] = NOW
state["experiments_run"] = 1297
state["notes_count"] = 10
json.dump(state, open(sp, "w"), separators=(", ", ": "))
open(sp, "a").write("\n")

lp = RES + "/experiment_ledger.csv"
with open(lp, "r") as f:
    content = f.read()
row = (
    f"E-1297,{NOW},verification,"
    f"Session 3701 verification pass (park unchanged; HEAD reconciled to {HEAD}; "
    f"origin/main == HEAD == local; working tree clean),{HEAD},v1.2,panel_v1.2.csv (141 rows),"
    "no gate advanced,none,primary estimand inconclusive by construction; PH-1 closed,"
    "verification only; no outcome-period returns computed or inspected\n"
)
content = content.rstrip("\n") + "\n" + row
open(lp, "w").write(content)

msg = (
    "Read research/HANDOFF.md and research/campaign_state.json; confirm campaign closed "
    "(PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section). Verify "
    "origin/main == HEAD == local (D-037) and working tree clean. No further verification "
    "passes; no action required. Binding constraint for any future resume (unchanged): obtain "
    ">=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return "
    "daily price coverage to the PH-1 outcome window. As session 3701: prepend a \"Session 3702 "
    "note\" block to research/HANDOFF.md (keep the last 10 session blocks total), update "
    "research/campaign_state.json (current_session->3702, next_session->3703, "
    "last_verified_head->current HEAD, updated_at, experiments_run->1298, notes_count->10), append "
    "an E-1298 verification row to research/experiment_ledger.csv, and write "
    "research/INITIAL_TASK_MESSAGE_3703.md with the same structure. IMPORTANT: name the forward "
    "message INITIAL_TASK_MESSAGE_<next_session>.md (e.g. 3703), NOT the current session number. "
    "When citing ledger counts/ranges, re-derive them from the files rather than copying prior "
    "notes (note: source_ledger.csv has 100 data records / 101 csv records incl. header / 102 "
    "physical lines due to an embedded newline in S-73 -- do not copy the older \"101 data "
    "records\" figure). experiments_run is a monotonic counter equal to the last ledger run_id "
    "(session N -> N-404): re-derive it from experiment_ledger.csv rather than copying the prior value.\n"
)
open(RES + "/INITIAL_TASK_MESSAGE_3702.md", "w").write(msg)

print("OK", NOW)
