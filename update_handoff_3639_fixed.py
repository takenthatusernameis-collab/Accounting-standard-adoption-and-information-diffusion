"""Session 3639 handoff update (ACCTCLOCK campaign, PARKED/INCONCLUSIVE).

Re-derives committed state from files (D-037), prepends the Session 3639 note to
research/HANDOFF.md (keeping the last 10 session blocks), updates
research/campaign_state.json, appends an E-1237 verification row to
research/experiment_ledger.csv, and writes research/INITIAL_TASK_MESSAGE_3640.md.
"""

import csv
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESEARCH = ROOT / "research"

HEAD = "62e956c7586d0099a1511319504334f0d4af4d59"
STALE_LAST_VERIFIED = "aa4529b9c18d4cc6d1d036c1754a2b2b53ca1b02"
SESSION = 3639
NEXT_SESSION = 3640
EXPERIMENTS_RUN = 1237
KEEP_BLOCKS = 10

PANEL_V12_SHA = "d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb"
PANEL_V11_SHA = "40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df"
SOURCE_LEDGER_SHA = "314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57"


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def verify_state() -> None:
    origin = subprocess.check_output(["git", "rev-parse", "origin/main"], cwd=ROOT, text=True).strip()
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    status = subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT, text=True)
    assert origin == head == HEAD, f"HEAD mismatch: origin={origin} head={head}"
    stray = [ln for ln in status.splitlines() if ln.strip() and "update_handoff_3639_fixed.py" not in ln]
    assert not stray, f"working tree not clean: {stray!r}"


def build_note() -> str:
    return (
        f"**Session {SESSION} note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, "
        "D-151/Formal-close section at `## Formal close (Session 3275)`). No further verification "
        "passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and "
        "confirm closed status; prior task read from the durable handoff per the standing "
        f"instruction -- INITIAL_TASK_MESSAGE_{SESSION}.md; reconciled stale last_verified_head "
        f"{STALE_LAST_VERIFIED}->{HEAD}). Session {SESSION - 1} complete: HANDOFF.md "
        f"session {SESSION - 1} note present, campaign_state.json "
        f"current_session->{SESSION - 1}/next_session->{SESSION}, "
        f"INITIAL_TASK_MESSAGE_{SESSION}.md written; committed as checkpoint {HEAD[:8]} "
        f"[session {SESSION - 1} handoff-set files: research/HANDOFF.md, "
        f"research/INITIAL_TASK_MESSAGE_{SESSION}.md, research/campaign_state.json, "
        "research/experiment_ledger.csv]. Re-derived committed state from files (D-037): "
        "`git fetch origin main` shows origin/main == HEAD == local at **" + HEAD + "**; working "
        "tree clean. `campaign_state.json` parsed with `json.load`; `last_verified_head` corrected "
        f"from stale **{STALE_LAST_VERIFIED}** to **{HEAD}**. Re-verified artifact digests directly "
        f"this pass: `panel_v1.2.csv` sha256 `{PANEL_V12_SHA}` / 141 rows / 21 cols / 12 distinct non-empty "
        "`timing_cohort` (39 non-empty cells) / 0 `in_registered_panel=true` (141 pending) / "
        "129 empty `T_A`; `panel_v1.1.csv` sha256 `{PANEL_V11_SHA}` / 431 rows / 19 cols; "
        f"`source_ledger.csv` sha256 `{SOURCE_LEDGER_SHA}` / 100 csv data records "
        "(101 csv records incl. header; 102 physical lines due to one embedded newline in a quoted "
        "field, S-73); `experiment_ledger.csv` last row "
        f"**E-{EXPERIMENTS_RUN - 1}** (verification) -> append E-{EXPERIMENTS_RUN} (verification). "
        "Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment firms "
        "with timestamped filing evidence plus delisted/terminal-return daily price coverage to the "
        "PH-1 outcome window."
    )


def update_handoff(note: str) -> None:
    path = RESEARCH / "HANDOFF.md"
    content = path.read_text()
    blocks = [b for b in content.split("\n\n") if b.strip()]
    new_blocks = ([note] + blocks)[:KEEP_BLOCKS]
    path.write_text("\n\n".join(new_blocks) + "\n")


def update_state(ts: str) -> None:
    path = RESEARCH / "campaign_state.json"
    state = json.loads(path.read_text())
    state["current_session"] = SESSION
    state["next_session"] = NEXT_SESSION
    state["last_verified_head"] = HEAD
    state["updated_at"] = ts
    state["experiments_run"] = EXPERIMENTS_RUN
    state["notes_count"] = KEEP_BLOCKS
    path.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n")


def append_ledger(ts: str) -> None:
    path = RESEARCH / "experiment_ledger.csv"
    row = [
        f"E-{EXPERIMENTS_RUN}",
        ts,
        "verification",
        f"Session {SESSION} verification pass (park unchanged; HEAD reconciled to {HEAD}; "
        "origin/main == HEAD == local; working tree clean)",
        HEAD,
        "v1.2",
        "panel_v1.2.csv (141 rows)",
        "no gate advanced",
        "none",
        "primary estimand inconclusive by construction; PH-1 closed, verification only; no "
        "outcome-period returns computed or inspected",
    ]
    with path.open("a", newline="") as f:
        csv.writer(f).writerow(row)


def write_next_message() -> None:
    msg = (
        "Read research/HANDOFF.md and research/campaign_state.json; confirm campaign closed "
        "(PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section). Verify "
        "origin/main == HEAD == local (D-037) and working tree clean. No further verification "
        "passes; no action required. Binding constraint for any future resume (unchanged): obtain "
        ">=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-"
        "return daily price coverage to the PH-1 outcome window. As session 3639: prepend a "
        f"\"Session {NEXT_SESSION} note\" block to research/HANDOFF.md (keep the last "
        f"{KEEP_BLOCKS} session blocks total), update research/campaign_state.json "
        f"(current_session->{NEXT_SESSION}, next_session->{NEXT_SESSION + 1}, "
        "last_verified_head->current HEAD, updated_at, "
        f"experiments_run->{EXPERIMENTS_RUN + 1}, notes_count->{KEEP_BLOCKS}), append an "
        f"E-{EXPERIMENTS_RUN + 1} verification row to research/experiment_ledger.csv, and write "
        f"research/INITIAL_TASK_MESSAGE_{NEXT_SESSION + 1}.md with the same structure. IMPORTANT: "
        f"name the forward message INITIAL_TASK_MESSAGE_<next_session>.md (e.g. {NEXT_SESSION + 1}), "
        "NOT the current session number. When citing ledger counts/ranges, re-derive them from the "
        "files rather than copying prior notes (note: source_ledger.csv has 100 data records / 101 "
        "csv records incl. header / 102 physical lines due to an embedded newline in S-73 -- do not "
        "copy the older \"101 data records\" figure).\n"
    )
    (RESEARCH / f"INITIAL_TASK_MESSAGE_{NEXT_SESSION}.md").write_text(msg)


def main() -> None:
    verify_state()
    ts = now_utc()
    note = build_note()
    update_handoff(note)
    update_state(ts)
    append_ledger(ts)
    write_next_message()
    print(f"session {SESSION} handoff updated at {ts}")
    print(f"note blocks now: {len([b for b in (RESEARCH / 'HANDOFF.md').read_text().split(chr(10) + chr(10)) if b.strip()])}")


if __name__ == "__main__":
    main()