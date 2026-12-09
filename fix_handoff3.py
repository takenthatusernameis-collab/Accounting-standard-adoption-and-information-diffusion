#!/usr/bin/env python3

# Read current HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    content = f.read()

# Find all session note blocks
import re
session_pattern = r'(\*\*Session \d+ note\.\*\*.*?)(?=\*\*Session \d+ note\.\*\*|## §9|$)'
matches = list(re.finditer(session_pattern, content, re.DOTALL))

# Take only the first 10 session blocks
session_blocks = [m.group(1).strip() for m in matches[:10]]

# Find the §9 section
section_9_match = re.search(r'(## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT \(Session \d+\).*?)(?=## §9|$)', content, re.DOTALL)
if section_9_match:
    section_9 = section_9_match.group(1).strip()
else:
    section_9 = ""

# Reconstruct
new_content = '\n\n'.join(session_blocks) + '\n\n' + section_9 + '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_content)

print("HANDOFF.md fixed - now has 10 session blocks (4352..4343) and single §9")