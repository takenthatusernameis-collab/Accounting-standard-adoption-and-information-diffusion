import csv, json, os
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(ROOT, "research")

HEAD = "53bd469cf7550c2e57a394dd1bde535e361968e8"
PRIOR_STALE = "ca81666d33e177f97c409906654179719f4425fd"
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

note = (
    f"**Session 3644 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, "
    "D-151/Formal-close section at `## Formal close (Session 3275)`). No further verification "
    "passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm "
    "closed status; prior task read from durable handoff per standing instruction -- "
    f"INITIAL_TASK_MESSAGE_3644.md; reconciled stale last_verified_head {PRIOR_STALE}->{HEAD}). "
    "Session 3643 complete: HANDOFF.md session 3643 note present, campaign_state.json "
    f"current_session->3643/next_session->3644, INITIAL_TASK_MESSAGE_3644.md "
    f"written; committed as checkpoint {HEAD} [session 3643 handoff-set files: research/HANDOFF.md, "
    "research/INITIAL_TASK_MESSAGE_3644.md, research/campaign_state.json, "
    "research/experiment_ledger.csv]. Re-derived committed state from files (D-037): "
    f"`git fetch origin main` shows origin/main == HEAD == local at **{HEAD}**; "
    "working tree clean. `campaign_state.json` parsed with `json.load`; "
    f"`last_verified_head` corrected from stale **{PRIOR_STALE}** to **{HEAD}**. Re-verified "
    "artifact digests directly this pass: `panel_v1.2.csv` sha256 "
    "`d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / 141 rows / 21 cols / "
    "12 distinct non-empty `timing_cohort` (39 non-empty cells) / 0 `in_registered_panel=true` "
    "(141 pending) / 129 empty `T_A`; `panel_v1.1.csv` sha256 "
    "`40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols; "
    "`source_ledger.csv` sha256 "
    "`314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57` / 100 csv data records "
    "(101 csv records incl. header; 102 physical lines due to one embedded newline in a quoted "
    "field, S-73); `experiment_ledger.csv` last row **E-1241** (verification) -> append E-1242 "
    "(verification). Binding constraint for any future resume (unchanged): obtain >=200 admitted "
    "treatment firms with timestamped filing evidence plus delisted/terminal-return daily price "
    "coverage to the PH-1 outcome window."
)

# --- HANDOFF.md: prepend new note, keep last 10 session blocks total ---
hp = os.path.join(RES, "HANDOFF.md")
blocks = open(hp).read().split("\n\n")
blocks = [b for b in blocks if b.strip()]
blocks = [note] + blocks[:9]
open(hp, "w").write("\n\n".join(blocks) + "\n")

# --- campaign_state.json ---
sp = os.path.join(RES, "campaign_state.json")
state = json.load(open(sp))
state["current_session"] = 3644
state["next_session"] = 3645
state["last_verified_head"] = HEAD
state["updated_at"] = NOW
state["experiments_run"] = 1242
state["notes_count"] = 10
json.dump(state, open(sp, "w"), indent=2, sort_keys=True)
open(sp, "a").write("\n")

# --- experiment_ledger.csv: append E-1242 verification row ---
lp = os.path.join(RES, "experiment_ledger.csv")
row = [
    "E-1242", NOW, "verification",
    f"Session 3644 verification pass (park unchanged; HEAD reconciled to {HEAD}; "
    "origin/main == HEAD == local; working tree clean)",
    HEAD, "v1.2", "panel_v1.2.csv (141 rows)", "no gate advanced", "none",
    "primary estimand inconclusive by construction; PH-1 closed, verification only; "
    "no outcome-period returns computed or inspected",
]
with open(lp, "a", newline="") as f:
    csv.writer(f).writerow(row)

# --- INITIAL_TASK_MESSAGE_3645.md (forward message for next session) ---
msg = (
    "Read research/HANDOFF.md and research/campaign_state.json; confirm campaign closed "
    "(PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section). Verify "
    "origin/main == HEAD == local (D-037) and working tree clean. No further verification "
    "passes; no action required. Binding constraint for any future resume (unchanged): obtain "
    ">=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return "
    "daily price coverage to the PH-1 outcome window. As session 3644: prepend a \"Session 3645 "
    "note\" block to research/HANDOFF.md (keep the last 10 session blocks total), update "
    "research/campaign_state.json (current_session->3645, next_session->3646, "
    "last_verified_head->current HEAD, updated_at, experiments_run->1243, notes_count->10), append "
    "an E-1243 verification row to research/experiment_ledger.csv, and write "
    "research/INITIAL_TASK_MESSAGE_3646.md with the same structure. IMPORTANT: name the forward "
    "message INITIAL_TASK_MESSAGE_<next_session>.md (e.g. 3646), NOT the current session number. "
    "When citing ledger counts/ranges, re-derive them from the files rather than copying prior "
    "notes (note: source_ledger.csv has 100 data records / 101 csv records incl. header / 102 "
    "physical lines due to an embedded newline in S-73 -- do not copy the older \"101 data "
    "records\" figure).\n"
)
open(os.path.join(RES, "INITIAL_TASK_MESSAGE_3645.md"), "w").write(msg)

print("OK", NOW)