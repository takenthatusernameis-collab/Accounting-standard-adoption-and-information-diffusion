#!/usr/bin/env python3
import re

with open('research/HANDOFF.md') as f:
    handoff = f.read()

parts = handoff.split('## §9 — INITIAL TASK MESSAGE')
session_blocks_part = parts[0].strip()
blocks = re.split(r'\n\n(?=\*\*Session \d+ note\.\*\*)', session_blocks_part)
blocks = [b.strip() for b in blocks if b.strip()]
print(f"Found {len(blocks)} blocks:")
for i, b in enumerate(blocks):
    # Extract session number
    match = re.search(r'\*\*Session (\d+) note', b)
    if match:
        print(f"  Block {i}: Session {match.group(1)}")
    else:
        print(f"  Block {i}: NO SESSION MATCH")

# Keep only the 10 newest (first 10)
kept_blocks = blocks[:10]
print(f"\nKeeping {len(kept_blocks)} blocks (dropping {len(blocks) - len(kept_blocks)} oldest)")

new_handoff = '\n\n'.join(kept_blocks) + '\n\n' + parts[1]
with open('research/HANDOFF.md','w') as f:
    f.write(new_handoff)

print("Fixed HANDOFF.md")