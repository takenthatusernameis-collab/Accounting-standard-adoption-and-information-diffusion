#!/usr/bin/env python3

# Read current HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

# Split into lines and extract session blocks
lines = handoff_content.strip().split('\n')
session_blocks = []
current_block = []
for line in lines:
    if line.startswith('**Session ') and line.endswith(' note.**'):
        if current_block:
            session_blocks.append('\n'.join(current_block))
        current_block = [line]
    else:
        current_block.append(line)
if current_block:
    session_blocks.append('\n'.join(current_block))

# Keep only the first 10 (which are 4352 down to 4343)
session_blocks = session_blocks[:10]

# The §9 section is after the session blocks
# Find the §9 section
section_9_start = handoff_content.find('## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT')
if section_9_start != -1:
    section_9 = handoff_content[section_9_start:]
else:
    section_9 = ""

# Reconstruct with only 10 session blocks + §9
new_handoff = '\n\n'.join(session_blocks) + '\n\n' + section_9.strip() + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md fixed - now has 10 session blocks (4352..4343)")