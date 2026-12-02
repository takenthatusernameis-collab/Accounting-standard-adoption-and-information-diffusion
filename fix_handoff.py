#!/usr/bin/env python3
import re

with open('research/HANDOFF.md', 'r') as f:
    content = f.read()

# Split into session blocks and §9 section
# Find all session block boundaries
pattern = r'(\*\*Session \d+ note\.\*\*.*?)(?=\n\*\*Session \d+ note\.\*\*|\n## §9|\Z)'
matches = list(re.finditer(pattern, content, re.DOTALL))

session_blocks = [m.group(1).rstrip() for m in matches]

# Find §9 section
section9_match = re.search(r'(## §9.*)', content, re.DOTALL)
section9 = section9_match.group(1).rstrip() if section9_match else ""

print(f"Found {len(session_blocks)} session blocks")
for i, block in enumerate(session_blocks):
    session_num = re.search(r'Session (\d+)', block)
    print(f"  Block {i}: Session {session_num.group(1) if session_num else '?'}")

# Keep only the 10 newest (drop oldest)
if len(session_blocks) > 10:
    session_blocks = session_blocks[:10]  # Already in newest-first order
    print(f"Dropped {len(matches) - 10} oldest block(s)")

# Rebuild HANDOFF.md
new_content = '\n\n'.join(session_blocks) + '\n\n' + section9 + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_content)

print(f"HANDOFF.md fixed; now has {len(session_blocks)} session blocks")

# Verify campaign_state.json notes_count
import json
with open('research/campaign_state.json', 'r') as f:
    state = json.load(f)
print(f"campaign_state.json notes_count: {state['notes_count']}")
if state['notes_count'] != len(session_blocks):
    state['notes_count'] = len(session_blocks)
    with open('research/campaign_state.json', 'w') as f:
        json.dump(state, f, separators=(', ', ': '))
    print(f"Updated notes_count to {len(session_blocks)}")