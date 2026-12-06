"""Session 4121 durable-handoff update.

Drops the oldest note block (Session 4111) to keep the rolling-10 invariant,
prepends the Session 4121 note, and rewrites §9 for Session 4122.
"""
import re

PATH = "research/HANDOFF.md"
SESSION = 4121
NEXT = 4122
HEAD = "d7e107f240340ad91f333833a1147011b64c942d"
UPDATED_AT = "2026-12-06T08:37:48Z"

NOTE = (
    "**Session 4121 note.** Read the prior agent task from the durable handoff "
    "(\u00a79, Session 4120 -> written for Session 4121) and completed the cycle. "
    "`git fetch origin main` shows origin/main == HEAD == local at **" + HEAD + "** "
    "(Session 4120 handoff-update commit); `git status` clean. pytest not required; "
    "campaign closed. `research/campaign_state.json` parsed with `json.load`; "
    "`last_verified_head` corrected from stale **22386b2b** to **" + HEAD + "**; "
    "`current_session` 4120->4121; `next_session` 4121->4122; `experiments_run` "
    "unchanged **1325**; `notes_count` **10** (rolling-10 invariant maintained: "
    "retained the 9 newest existing blocks [4120..4112] and added this note, dropping "
    "the oldest block 4111 -- recoverable from git history); `updated_at` refreshed to "
    + UPDATED_AT + ". Re-derived committed state from files (D-037): `panel_v1.2.csv` "
    "sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / **141** "
    "data rows / **21** cols / **12** distinct non-empty `timing_cohort` (cohort gate "
    "MET 12>=12) / **0** `in_registered_panel=true` (141 pending) / **12** non-empty "
    "`T_A` / **129** empty `T_A` / **141** `filing_route` PENDING A2 verification / "
    "**141** `price_venue_set` PENDING A1; `panel_v1.1.csv` sha256 "
    "`40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / **431** data "
    "rows / **19** cols / **8** `in_registered_panel=true` / **423** empty `T_A`. "
    "Rebuild of `panel_v1.2.csv` via `scripts/build_panel.py` byte-identical (`git diff` "
    "clean, same sha). Ledger counts re-derived live: `experiment_ledger.csv` last "
    "sequential row **E-1325** in file order (`experiments_run` 1325 == last E-row "
    "holds; pre-existing out-of-sequence `E-3243` anomaly left unmodified, append-only "
    "ledger, 1 occurrence; logical data record count **1330** via `csv.reader`, **1331** "
    "physical incl header; **1297** E-rows); `source_ledger.csv` **100** data rows, "
    "numeric max source_id **S-105** (S-100..S-104 absent), min **S-1**. Gates "
    "unchanged: cohort gate **MET (12>=12)**; `filing_route` and `price_venue_set` "
    "PENDING for all 141 PH-1 rows; admitted treatment-firm count **still 0 < 200 "
    "(FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, "
    "D-042/E-047)**. Primary estimand remains **inconclusive by construction**; "
    "**PH-1 remains closed**. `research/results.md` continues to report no results. "
    "Campaign CLOSED/PARKED/INCONCLUSIVE; no E-row appended; `experiments_run` stays "
    "1325."
)

with open(PATH) as f:
    lines = f.read().split("\n")

# Identify note-block line indices (paragraph lines beginning with **Session).
note_idx = [i for i, l in enumerate(lines) if l.startswith("**Session")]
sec9_idx = next(i for i, l in enumerate(lines) if l.startswith("## \u00a79"))

note_blocks = [lines[i] for i in note_idx]
section9 = "\n".join(lines[sec9_idx:]).rstrip("\n")

assert len(note_blocks) == 10, "expected 10 note blocks, got %d" % len(note_blocks)
# Drop oldest (last in file order) to keep rolling-10 after adding ours.
kept = note_blocks[:-1]
assert len(kept) == 9
assert kept[0].startswith("**Session 4120"), kept[0][:40]
assert kept[-1].startswith("**Session 4112"), kept[-1][:40]

# Rewrite §9 for the next session.
section9 = section9.replace(
    "## \u00a79 \u2014 INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 4121)",
    "## \u00a79 \u2014 INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 4122)",
)
section9 = section9.replace(
    "this session verified HEAD **22386b2b** and corrected `last_verified_head` "
    "from stale **8f5e8dec** to it",
    "this session verified HEAD **" + HEAD + "** and corrected `last_verified_head` "
    "from stale **22386b2b** to it",
)
assert "(Session 4122)" in section9
assert "**" + HEAD + "**" in section9
assert "22386b2b" in section9

new_notes = [NOTE] + kept
out = "\n\n".join(new_notes) + "\n\n\n" + section9 + "\n"

with open(PATH, "w") as f:
    f.write(out)

print("wrote", PATH)
print("note blocks now:", 1 + len(kept))