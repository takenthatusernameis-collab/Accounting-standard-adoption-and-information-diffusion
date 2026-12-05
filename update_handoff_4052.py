import re, json, datetime

HP = "research/HANDOFF.md"
text = open(HP).read()
lines = text.split("\n")

# Identify note blocks: a block starts with '**Session NNNN note.**' and runs until the next blank line.
# Split into segments preserving structure.
# Find indices of note-start lines.
note_start_re = re.compile(r"^\*\*Session (\d+) note\.\*\*")
starts = [i for i, l in enumerate(lines) if note_start_re.match(l)]
assert starts, "no note blocks found"

# The region before the first note (should be empty) and the section from the §9 header onward.
first = starts[0]
preamble = lines[:first]

# Find §9 header line index
sec9_idx = None
for i, l in enumerate(lines):
    if l.startswith("## §9"):
        sec9_idx = i
        break
assert sec9_idx is not None, "no §9 header"

# Build blocks: each block is the note line plus following lines until (but not including) next note start or sec9.
blocks = []
for k, s in enumerate(starts):
    end = starts[k+1] if k+1 < len(starts) else sec9_idx
    block_lines = lines[s:end]
    # strip trailing blank lines from block
    while block_lines and block_lines[-1].strip() == "":
        block_lines.pop()
    blocks.append((int(note_start_re.match(lines[s]).group(1)), "\n".join(block_lines)))

print("existing blocks:", [b[0] for b in blocks])

new_note = (
"**Session 4052 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close; "
"D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; "
"D-151 at line 2646). No further verification passes; no action required. Acknowledged prior task "
"(read HANDOFF/campaign_state and confirm closed status; prior task read from durable handoff per standing "
"instruction -- INITIAL_TASK_MESSAGE_4052.md / HANDOFF §9 for Session 4052). Re-derived committed state from "
"files (D-037): `git fetch origin main` shows origin/main == HEAD == local at "
"`0395dd93e4643efd9ae57192ca764217826c4817` (Session 4051 handoff-update commit); working tree clean "
"(`git diff` empty after `python scripts/build_panel.py` -- rebuilt file byte-identical, 141 rows, sha256 "
"`d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`). `campaign_state.json` parsed with "
"`json.load`; `last_verified_head` corrected from stale `3d0458ad3cd6a7e7225baef43cb10062426ec790` to "
"**`0395dd93e4643efd9ae57192ca764217826c4817`**; `current_session` 4051->4052; `next_session` 4052->4053; "
"`experiments_run` unchanged **1325**; `notes_count` **10** (rolling-10 invariant restored: file had drifted to "
"11 blocks [4051..4041]; kept the 10 newest [4052..4043] and dropped the 2 oldest blocks 4042/4041 -- recoverable "
"from git history); `updated_at` refreshed to `2026-12-05T16:56:41Z`. Re-verified artifact digests directly this "
"pass: `panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / **141** data "
"rows / **21** cols / **12** distinct non-empty `timing_cohort` / **0** `in_registered_panel=true` (141 `pending`) / "
"**12** non-empty `T_A` / **129** empty `T_A`; ledger counts re-derived live: `experiment_ledger.csv` **1330** data "
"rows (csv-reader), last sequential row in file order `E-1325` (`experiments_run` 1325 holds; pre-existing "
"out-of-sequence row `E-3243` mid-file is a historical typo, not a regression -- left untouched); `source_ledger.csv` "
"**100** data rows; `decision_log.md` 2665 lines (D-151 at 2646, Formal close at 2663). Gates unchanged: cohort gate "
"MET (12>=12); `filing_route` & `price_venue_set` PENDING for all 141 PH-1 rows; admitted treatment-firm 0 < 200 "
"(FAIL); free delisted/terminal-return price coverage not established (FAIL, D-042/E-047). `research/results.md` "
"reports no results. No ledger append."
)

# Assemble: new note + selected existing blocks (keep 10 newest total => new + 9 newest existing)
selected = [new_note] + [b[1] for b in blocks[:9]]
# blocks[:9] = 4051..4043 (9 blocks). total 10.
assert len(selected) == 10, len(selected)

new_note_block = "\n\n".join(selected)

sec9 = "\n".join(lines[sec9_idx:])

new_text = new_note_block + "\n\n" + sec9
if not new_text.endswith("\n"):
    new_text += "\n"

open(HP, "w").write(new_text)
print("wrote", HP)

# verify block count
cnt = len(re.findall(r"(?m)^\*\*Session \d+ note\.\*\*", new_text))
print("note blocks now:", cnt)
print("session ids:", re.findall(r"(?m)^\*\*Session (\d+) note\.\*\*", new_text))