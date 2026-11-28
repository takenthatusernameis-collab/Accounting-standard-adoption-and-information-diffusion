#!/usr/bin/env python3

# Read the current (broken) HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

# Split by double newline
session_blocks = [block.strip() for block in handoff_content.strip().split('\n\n') if block.strip()]
print(f"Current blocks: {len(session_blocks)}")
sessions = [b.split()[1] for b in session_blocks]
print(f"Current sessions (newest first): {sessions}")

# The session 3593 note content
session_3593 = """**Session 3593 note.** Campaign closed (PARKED/INCONCLUSIVE; E-1068 formal close, D-151/Formal-close section at `## Formal close (Session 3275)`). No further verification passes; no action required. Acknowledged prior task (read HANDOFF/campaign_state and confirm closed status; prior task read from the durable handoff per the standing instruction -- INITIAL_TASK_MESSAGE_3593.md). Session 3592 complete: HANDOFF.md session 3592 note present, campaign_state.json current_session->3592/next_session->3593, INITIAL_TASK_MESSAGE_3593.md written; committed as checkpoint eb4ff564. Re-derived committed state from files (D-037): `git fetch origin main` shows origin/main == HEAD == local at **eb4ff56418109abf689cc3c7babbc087c75dd34d**; working tree clean (HEAD advanced from prior session's `last_verified_head` **13478137de83c244886452a3c791f0c74b344d8e** to **eb4ff56418109abf689cc3c7babbc087c75dd34d** via checkpoint eb4ff564 [session 3592 handoff-set files]; delta limited to handoff-set files `research/HANDOFF.md`, `research/campaign_state.json`, `research/INITIAL_TASK_MESSAGE_3593.md`, `research/experiment_ledger.csv`; no production code changed). `campaign_state.json` parsed with `json.load`; `last_verified_head` corrected from stale **13478137de83c244886452a3c791f0c74b344d8e** to **eb4ff56418109abf689cc3c7babbc087c75dd34d**. Re-verified artifact digests directly this pass: `panel_v1.2.csv` sha256 `d075c3a77f7dac79f9aa82023d0b5a53252d5095a88a7761abeb471153c700eb` / 141 rows / 21 cols / 12 distinct non-empty `timing_cohort` (39 non-empty cells) / 0 `in_registered_panel=true` (141 `pending`) / 129 empty `T_A` / 141 long-form `filing_route` PENDING A2 / 141 long-form `price_venue_set` PENDING A1; `panel_v1.1.csv` sha256 `40f3c19f38c70810fe8984e36d18f9ddc4e973e68c537106d2d72b13efa899df` / 431 rows / 19 cols / 8 `in_registered_panel=true` / 423 empty `T_A`; `source_ledger.csv` sha256 `314afc2ab4936fe5b455784d7da317de772d185c2eafad95d1de85bd255edf57` / **100** csv data records (re-derived); `experiment_ledger.csv` 1193 physical lines / last row **E-1189** (verification) -> append E-1190 (verification). Binding constraint for any future resume (unchanged): obtain >=200 admitted treatment firms with timestamped filing evidence plus delisted/terminal-return daily price coverage to the PH-1 outcome window."""

# We need: 3593 (new) + 3592..3584 (9 previous) = 10 total
# Current has 3592..3583 (10 blocks, oldest first in storage but we reversed)
# We need to drop 3583 and prepend 3593

# Current blocks are in newest-first order: 3583, 3584, ..., 3592
# We want: 3593, 3592, 3591, ..., 3584

# Take the current blocks (which are 3583..3592 in that order), drop the first (3583), reverse to get 3592..3584, then prepend 3593
kept_blocks = session_blocks[1:]  # Drop 3583
kept_blocks_reversed = list(reversed(kept_blocks))  # Now 3592..3584
new_blocks = [session_3593] + kept_blocks_reversed

sessions_new = [b.split()[1] for b in new_blocks]
print(f"New sessions (newest first): {sessions_new}")

# Rebuild handoff
new_handoff = '\n\n'.join(new_blocks) + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md restored")
