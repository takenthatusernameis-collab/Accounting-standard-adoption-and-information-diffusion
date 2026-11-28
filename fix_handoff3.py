#!/usr/bin/env python3

# Read current HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

# Split by double newline (blank line separator between session blocks)
session_blocks = [block.strip() for block in handoff_content.strip().split('\n\n') if block.strip()]

print(f"Found {len(session_blocks)} session blocks")
sessions = [b.split()[1] for b in session_blocks]
print(f"Current order (oldest first): {sessions}")

# The blocks are in chronological order (oldest first). We want newest first.
# So reverse to get newest first, take first 10, then reverse back for storage (newest first)
session_blocks_reversed = list(reversed(session_blocks))
session_blocks_reversed = session_blocks_reversed[:10]  # Keep newest 10

sessions_kept = [b.split()[1] for b in session_blocks_reversed]
print(f"Keeping (newest first): {sessions_kept}")

# Rebuild handoff with newest first
new_handoff = '\n\n'.join(session_blocks_reversed) + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md fixed")
