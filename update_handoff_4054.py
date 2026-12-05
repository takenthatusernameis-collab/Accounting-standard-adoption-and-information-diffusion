import re, json, datetime

HP = "research/HANDOFF.md"
CS = "research/campaign_state.json"
ITM = "research/INITIAL_TASK_MESSAGE_4055.md"

HEAD = "144ff6759bd8a08f8467cc5b72ea371899d1c0c9"  # Session 4053 handoff-update commit (origin/main == HEAD == local)
STALE = "fa62c4510cd7d4a02551595ca47127076236669e"  # prior last_verified_head (Session 4052 commit)
NOW = datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")

# ---------------------------------------------------------------------------
# 1. campaign_state.json
# ---------------------------------------------------------------------------
cs = json.load(open(CS))
assert cs["current_session"] == 4053, cs["current_session"]
assert cs["next_session"] == 4054, cs["next_session"]
assert cs["last_verified_head"] == STALE, cs["last_verified_head"]
cs["last_verified_head"] = HEAD
cs["current_session"] = 4054
cs["next_session"] = 4055
cs["experiments_run"] = 1325
cs["notes_count"] = 10
cs["updated_at"] = NOW
open(CS, "w").write(json.dumps(cs, indent=2) + "\n")
print("updated", CS)

# ---------------------------------------------------------------------------
# 2. HANDOFF.md -- prepend Session 4054 note, keep rolling-10, replace §9
# ---------------------------------------------------------------------------
text = open(HP).read()
lines = text.split("\n")

note_start_re = re.compile(r"^\*\*Session (\d+) note\.\*\*")
starts = [i for i, l in enumerate(lines) if note_start_re.match(l)]
assert starts, "no note blocks found"
first = starts[0]

sec9_idx = None
for i, l in enumerate(lines):
    if l.startswith("## §9"):
        sec9_idx = i
        break
assert sec9_idx is not None, "no §9 header"

blocks = []
for k, s in enumerate(starts):
    end = starts[k + 1] if k + 1 < len(starts) else sec9_idx
    block_lines = lines[s:end]
    while block_lines and block_lines[-1].strip() == "":
        block_lines.pop()
    blocks.append((int(note_start_re.match(lines[s]).group(1)), "\n".join(block_lines)))

print("existing blocks:", [b[0] for b in blocks])

new_note = (
"**Session 4054 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close; "
"D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; "
"D-151 at line 2646). No further verification passes; no action required. Acknowledged prior task "
"(read HANDOFF/campaign_state and confirm closed status; prior task read from durable handoff per standing "
"instruction -- INITIAL_TASK_MESSAGE_4054.md / HANDOFF §9 for Session 4054). Re-derived committed state from "
"files (D-037): `git fetch origin main` shows origin/main == HEAD == local at "
"`144ff6759bd8a08f8467cc5b72ea371899d1c0c9` (Session 4053 handoff-update commit); working tree clean "
"(`git diff` empty after `python scripts/build_panel.py` -- rebuilt file byte-identical, 141 rows, sha256 "
"`d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`). `campaign_state.json` parsed with "
"`json.load`; `last_verified_head` corrected from stale `fa62c4510cd7d4a02551595ca47127076236669e` to "
"**`144ff6759bd8a08f8467cc5b72ea371899d1c0c9`**; `current_session` 4053->4054; `next_session` 4054->4055; "
"`experiments_run` unchanged **1325**; `notes_count` **10** (rolling-10 invariant maintained: added this note "
"and dropped the oldest block 4044 -- recoverable from git history); `updated_at` refreshed to "
f"`{NOW}`. Re-verified artifact digests directly this pass: `panel_v1.2.csv` sha256 "
"`d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / **141** data rows / **21** cols / "
"**12** distinct non-empty `timing_cohort` / **0** `in_registered_panel=true` (141 `pending`) / **12** non-empty "
"`T_A` / **129** empty `T_A`; `panel_v1.1.csv` sha256 "
"`40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / **431** data rows; ledger counts "
"re-derived live: `experiment_ledger.csv` **1330** data rows (csv-reader), last sequential row in file order "
"`E-1325` (`experiments_run` 1325 holds; pre-existing out-of-sequence row `E-3243` mid-file is a historical "
"typo, not a regression -- left untouched); `source_ledger.csv` **100** data rows; `decision_log.md` D-151 at "
"line 2646, Formal close at line 2663. Gates unchanged: cohort gate MET (12>=12); `filing_route` & "
"`price_venue_set` PENDING for all 141 PH-1 rows; admitted treatment-firm 0 < 200 (FAIL); free "
"delisted/terminal-return price coverage not established (FAIL, D-042/E-047). `research/results.md` reports no "
"results. No ledger append."
)

# keep 10 newest total => new + 9 newest existing (drops oldest block 4044)
selected = [new_note] + [b[1] for b in blocks[:9]]
assert len(selected) == 10, len(selected)
new_note_block = "\n\n".join(selected)

# New §9 for the next agent (Session 4055)
sec9_lines = [
"## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session 4055)",
"",
"1. **Verify committed state first.** `git fetch origin main` and confirm state vs origin. Check `git status`. Parse `research/campaign_state.json` with `json.load`. Re-derive panel counts by parsing `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py` (`python scripts/build_panel.py`; `git diff` clean after rebuild -- expect 141 rows, byte-identical, sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb`). Parse source/decision/experiment ledgers and count their rows live. Do not quote the handoff's own ledger counts as verified state -- re-derive them. Confirm `campaign_state.json` `last_verified_head` matches the commit you verify (`144ff6759bd8a08f8467cc5b72ea371899d1c0c9`); correct it if stale.",
"",
"2. **Experiment-ledger anomaly (do not mis-fix).** `research/experiment_ledger.csv` contains a pre-existing out-of-sequence row `E-3243` mid-file (a historical typo of a session number). A naive max-by-numeric-id will surface `E-3243` and look like a regression -- it is not. The last sequential row in file order is `E-1325`, and `experiments_run` 1325 == last E-row holds. Do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger).",
"",
"3. **Report the park honestly.** The campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). No further verification passes; no action required. Frozen gates: cohort gate **MET (12>=12)**; `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows; admitted treatment-firm count **still 0 < 200 (FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**. Primary estimand remains **inconclusive by construction**; **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.",
"",
"4. **Only advance gates via free, lawful sources.** Use only free public sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`. If no advancement possible, leave gates unchanged and report park honestly.",
"",
"5. **FCA root navigation (D-098) -- closed, do not repeat unless the environment changes.** No working RNS/filing path publishing an acceptance TIMESTAMP exists in this environment; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.",
"",
"6. **Update the durable handoff.** Prepend your session note to top of `research/HANDOFF.md` (keep the rolling-10 invariant: the file must hold exactly 10 note blocks -- drop the oldest note block(s) when adding yours so the count stays 10). Rewrite/update §9 with a clear initial task message for the next agent, and also write `research/INITIAL_TASK_MESSAGE_<current_session+1>.md` (filename and body number = the session that will READ it, i.e. current_session + 1). Update `research/campaign_state.json` if needed. Campaign is closed -- do **not** append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325). Commit and push.",
"",
"7. **Two-runner caution (from §0).** Before committing, run `git fetch origin main`. If remote moved and you also append to the three append-only ledgers, `git rebase origin/main` **will conflict** -- resolve as D-035. Do not let rebase conflict become retry loop.",
"",
"8. **Ledger append caution (learned session 732).** `research/experiment_ledger.csv` contains embedded newlines inside quoted fields. Append new rows with a raw text append (`open(...).read() + \"\\n\" + row`), never with `csv.writer`.",
]
sec9 = "\n".join(sec9_lines)

new_text = new_note_block + "\n\n" + sec9
if not new_text.endswith("\n"):
    new_text += "\n"
open(HP, "w").write(new_text)
print("wrote", HP)

cnt = len(re.findall(r"(?m)^\*\*Session \d+ note\.\*\*", new_text))
print("note blocks now:", cnt)
print("session ids:", re.findall(r"(?m)^\*\*Session (\d+) note\.\*\*", new_text))

# ---------------------------------------------------------------------------
# 3. INITIAL_TASK_MESSAGE_4055.md -- body == §9 body (items only)
# ---------------------------------------------------------------------------
body = "\n".join(sec9_lines[1:])  # drop the '## §9 ...' header line
if not body.endswith("\n"):
    body += "\n"
open(ITM, "w").write(body)
print("wrote", ITM)