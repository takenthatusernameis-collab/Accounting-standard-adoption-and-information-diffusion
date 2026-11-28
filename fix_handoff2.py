#!/usr/bin/env python3

# Read current HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

# Split by double newline (blank line separator between session blocks)
session_blocks = [block.strip() for block in handoff_content.strip().split('\n\n') if block.strip()]

print(f"Found {len(session_blocks)} session blocks")

# Keep last 10 (drop the oldest)
session_blocks = session_blocks[-10:]

sessions = [b.split()[1] for b in session_blocks]
print(f"Keeping {len(session_blocks)} session blocks: sessions {sessions}")

# Rebuild handoff
new_handoff = '\n\n'.join(session_blocks) + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md fixed")
