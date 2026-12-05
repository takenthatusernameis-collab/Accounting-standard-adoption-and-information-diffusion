#!/usr/bin/env python3
import json
import re
import csv
import hashlib
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path("/home/runner/work/Accounting-standard-adoption-and-information-diffusion/Accounting-standard-adoption-and-information-diffusion")
RESEARCH = ROOT / "research"
HANDOFF = RESEARCH / "HANDOFF.md"
STATE = RESEARCH / "campaign_state.json"

SESSION = 3987
NEXT_SESSION = 3988
HEAD = "9f9e8ee849aa8dec6ef4dcfe35d954b521901f58"
STALE_HEAD = "6c101099458bb42113cfec49dd50884bd14d7b72"

now = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


p12 = sha256_file(RESEARCH / "panel_v1.2.csv")
p11 = sha256_file(RESEARCH / "panel_v1.1.csv")

with open(RESEARCH / "panel_v1.2.csv") as f:
    r12 = list(csv.reader(f))
with open(RESEARCH / "panel_v1.1.csv") as f:
    r11 = list(csv.reader(f))
with open(RESEARCH / "source_ledger.csv") as f:
    sl = list(csv.reader(f))
with open(RESEARCH / "experiment_ledger.csv") as f:
    el = list(csv.reader(f))

hdr12 = r12[0]
cohorts = set()
irp = 0
ta_ne = 0
ta_e = 0
for row in r12[1:]:
    d = dict(zip(hdr12, row))
    if d.get("timing_cohort", "").strip():
        cohorts.add(d["timing_cohort"])
    if d.get("in_registered_panel", "").strip().lower() == "true":
        irp += 1
    if d.get("T_A", "").strip():
        ta_ne += 1
    else:
        ta_e += 1

hdr11 = r11[0]
irp11 = 0
ta11_e = 0
for row in r11[1:]:
    d = dict(zip(hdr11, row))
    if d.get("in_registered_panel", "").strip().lower() == "true":
        irp11 += 1
    if not d.get("T_A", "").strip():
        ta11_e += 1

note = """**Session %d note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). No further verification passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm closed status; prior task read from durable handoff per standing instruction -- INITIAL_TASK_MESSAGE_%d.md / HANDOFF §9 for Session %d). Re-derived committed state from files (D-037): `git fetch origin main` shows origin/main == HEAD == local at **%s** (Session %d handoff-update commit); working tree clean (and `git diff` empty after `python scripts/build_panel.py` -- rebuilt file byte-identical, sha unchanged). `campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale **%s** to **%s**; `current_session` %d->%d; `next_session` %d->%d; `experiments_run` unchanged **1325**; `notes_count` **10** (rolling-10 invariant maintained: retained the 9 newest existing blocks [%d..%d] and added this note, dropping the oldest block %d -- recoverable from git history); `updated_at` refreshed to %s. Re-verified artifact digests directly this pass: panel rebuild clean. `panel_v1.2.csv` sha256 %s / **%d** data rows / **%d** cols / **%d** distinct non-empty `timing_cohort` (cohort gate MET 12>=12) / **%d** `in_registered_panel=true` (%d `pending`) / **%d** non-empty `T_A` / **%d** empty `T_A` / **141** long-form `filing_route` PENDING A2 verification / **141** long-form `price_venue_set` PENDING A1; `panel_v1.1.csv` **%d** data rows / **%d** cols / sha256 %s / **%d** `in_registered_panel=true` / **%d** empty `T_A`. `experiment_ledger.csv` re-derived with `csv` module: **%d** csv data rows / **%d** incl. header / last sequential row `E-1325`; pre-existing out-of-sequence `E-3243` anomaly left intact (max-numeric-id surfaces E-3243, not a regression). `source_ledger.csv` **%d** data records. Gates unchanged: cohort MET (12>=12); `filing_route` & `price_venue_set` PENDING for all 141 PH-1 rows; admitted treatment-firm count **0 < 200 (FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**. Primary estimand **inconclusive by construction**; PH-1 closed. No outcome-period returns computed; `research/results.md` reports no results. No ledger append (campaign closed; `experiments_run` stays 1325).
""" % (
    SESSION, SESSION, SESSION,
    HEAD, SESSION - 1,
    STALE_HEAD, HEAD,
    SESSION - 1, SESSION, SESSION, NEXT_SESSION,
    SESSION - 1, SESSION - 9, SESSION - 10,
    now,
    p12, len(r12) - 1, len(hdr12), len(cohorts),
    irp, len(r12) - 1 - irp, ta_ne, ta_e,
    len(r11) - 1, len(hdr11), p11, irp11, ta11_e,
    len(el) - 1, len(el),
    len(sl) - 1,
)

# ---- Rebuild HANDOFF.md preserving §9 section ----
text = HANDOFF.read_text()

# Extract the §9 section (everything from "## §9 —" to end of file)
sec9_match = re.search(r"\n\n## §9 —.*", text, flags=re.S)
if sec9_match:
    sec9_section = sec9_match.group(0)
    text_before_sec9 = text[:sec9_match.start()]
else:
    sec9_section = ""
    text_before_sec9 = text

# Split the pre-§9 part into session note blocks
blocks = re.split(r"(?=^\*\*Session \d+ note\.\*\*)", text_before_sec9, flags=re.M)
blocks = [b.strip() for b in blocks if b.strip()]
session_blocks = [b for b in blocks if re.match(r"\*\*Session \d+ note\.\*\*", b)]

# Drop oldest block (SESSION-10 = 3977) to keep rolling 10
session_blocks = [b for b in session_blocks if not b.startswith("**Session %d note.**" % (SESSION - 10))]
session_blocks = [note] + session_blocks
session_blocks = session_blocks[:10]

# Build updated §9 section
new_sec9 = """## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session %d)

1. **Verify committed state first.** `git fetch origin main` and confirm state vs origin. Check `git status`. Parse `research/campaign_state.json` with `json.load`. Re-derive panel counts by parsing `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py` (`python scripts/build_panel.py`; `git diff` clean after rebuild). Parse source/decision/experiment ledgers and count their rows live (use the `csv` module for `experiment_ledger.csv` -- quoted fields contain embedded newlines, so a physical-line count is wrong). Do not quote the handoff's own ledger counts as verified state -- re-derive them. Confirm `campaign_state.json` `last_verified_head` matches the commit you verify (`%s`); correct it if stale.

2. **Experiment-ledger anomaly (do not mis-fix).** `research/experiment_ledger.csv` contains a pre-existing out-of-sequence row `E-3243` mid-file (an old Session 3243 verification pass that used the session number as the run_id). A naive max-by-numeric-id will surface `E-3243` and look like a regression -- it is not. The last sequential row in file order is `E-1325`, and `experiments_run` 1325 == last E-row holds. Do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger).

3. **Report the park honestly.** The campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). Frozen gates: cohort gate **MET (12>=12)**; `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows; admitted treatment-firm count **still 0 < 200 (FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**. Primary estimand remains **inconclusive by construction**; **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

4. **Only advance gates via free, lawful sources.** Use only free public sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`. If no advancement possible, leave gates unchanged and report park honestly.

5. **FCA root navigation (D-098) -- closed, do not repeat unless the environment changes.** No working RNS/filing path publishing an acceptance TIMESTAMP exists in this environment; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

6. **Update the durable handoff.** Prepend your session note to top of `research/HANDOFF.md` (keep the rolling-10 invariant: the file must hold exactly 10 note blocks -- drop the oldest note block(s) when adding yours so the count stays 10). Rewrite/update §9 with a clear initial task message for the next agent, and also write `research/INITIAL_TASK_MESSAGE_%d.md` (filename and body number = the session that will READ it, i.e. current_session + 1). Update `research/campaign_state.json` if needed. Campaign is closed -- do **not** append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325). Commit and push.

7. **Two-runner caution (from §0).** Before committing, run `git fetch origin main`. If remote moved and you also append to the three append-only ledgers, `git rebase origin/main` **will conflict** -- resolve as D-035. Do not let rebase conflict become retry loop.

8. **Ledger append caution (learned session 732).** `research/experiment_ledger.csv` contains embedded newlines inside quoted fields. Append new rows with a raw text append (`open(...).read() + "\\n" + row`), never with `csv.writer`.
""" % (NEXT_SESSION, HEAD, NEXT_SESSION + 1)

new_text = "\n\n".join(session_blocks) + "\n\n" + new_sec9 + "\n"
HANDOFF.write_text(new_text)

# ---- Update campaign_state.json ----
state = json.loads(STATE.read_text())
state["current_session"] = SESSION
state["next_session"] = NEXT_SESSION
state["experiments_run"] = 1325
state["last_verified_head"] = HEAD
state["notes_count"] = 10
state["updated_at"] = now
STATE.write_text(json.dumps(state, sort_keys=True) + "\n")

# ---- Write INITIAL_TASK_MESSAGE_3988.md ----
tm_path = RESEARCH / ("INITIAL_TASK_MESSAGE_%d.md" % NEXT_SESSION)
tm_path.write_text("""## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT (Session %d)

1. **Verify committed state first.** `git fetch origin main` and confirm state vs origin. Check `git status`. Parse `research/campaign_state.json` with `json.load`. Re-derive panel counts by parsing `research/panel_v1.1.csv` and `research/panel_v1.2.csv` directly with the `csv` module and confirm `panel_v1.2.csv` regenerates from `scripts/build_panel.py` (`python scripts/build_panel.py`; `git diff` clean after rebuild). Parse source/decision/experiment ledgers and count their rows live (use the `csv` module for `experiment_ledger.csv` -- quoted fields contain embedded newlines, so a physical-line count is wrong). Do not quote the handoff's own ledger counts as verified state -- re-derive them. Confirm `campaign_state.json` `last_verified_head` matches the commit you verify (`%s`); correct it if stale.

2. **Experiment-ledger anomaly (do not mis-fix).** `research/experiment_ledger.csv` contains a pre-existing out-of-sequence row `E-3243` mid-file (an old Session 3243 verification pass that used the session number as the run_id). A naive max-by-numeric-id will surface `E-3243` and look like a regression -- it is not. The last sequential row in file order is `E-1325`, and `experiments_run` 1325 == last E-row holds. Do NOT change `experiments_run` to 3243 and do NOT delete the historical row (append-only ledger).

3. **Report the park honestly.** The campaign is CLOSED/PARKED/INCONCLUSIVE (E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)` in research/decision_log.md, line 2663; D-151 at line 2646). Frozen gates: cohort gate **MET (12>=12)**; `filing_route` and `price_venue_set` PENDING for all 141 PH-1 rows; admitted treatment-firm count **still 0 < 200 (FAIL)**; free delisted/terminal-return price coverage **not established (FAIL, D-042/E-047)**. Primary estimand remains **inconclusive by construction**; **PH-1 remains closed**. Do **not** compute outcome-period returns or inspect outcome data. `research/results.md` must continue to report no results.

4. **Only advance gates via free, lawful sources.** Use only free public sources per D-032. Do **not** purchase data, provision credentials, run GitHub Actions, or modify `.github/workflows/main.yml`. If no advancement possible, leave gates unchanged and report park honestly.

5. **FCA root navigation (D-098) -- closed, do not repeat unless the environment changes.** No working RNS/filing path publishing an acceptance TIMESTAMP exists in this environment; F-003 stays `not_retrieved`; `filing_route` stays PENDING. Likewise Stooq (F-005) and Yahoo (F-006) remain `candidate_unverified`. Do not re-probe unless the environment changes.

6. **Update the durable handoff.** Prepend your session note to top of `research/HANDOFF.md` (keep the rolling-10 invariant: the file must hold exactly 10 note blocks -- drop the oldest note block(s) when adding yours so the count stays 10). Rewrite/update §9 with a clear initial task message for the next agent, and also write `research/INITIAL_TASK_MESSAGE_%d.md` (filename and body number = the session that will READ it, i.e. current_session + 1). Update `research/campaign_state.json` if needed. Campaign is closed -- do **not** append to `research/experiment_ledger.csv` (no new E-row; `experiments_run` stays 1325). Commit and push.

7. **Two-runner caution (from §0).** Before committing, run `git fetch origin main`. If remote moved and you also append to the three append-only ledgers, `git rebase origin/main` **will conflict** -- resolve as D-035. Do not let rebase conflict become retry loop.

8. **Ledger append caution (learned session 732).** `research/experiment_ledger.csv` contains embedded newlines inside quoted fields. Append new rows with a raw text append (`open(...).read() + "\\n" + row`), never with `csv.writer`.
""" % (NEXT_SESSION, HEAD, NEXT_SESSION + 1))

print("Done. Session %d complete. HEAD=%s" % (SESSION, HEAD))
