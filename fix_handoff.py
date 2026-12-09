#!/usr/bin/env python3
import re

# Read current HANDOFF.md
with open('research/HANDOFF.md', 'r') as f:
    handoff_content = f.read()

# Remove all §9 sections except the last one
# Split by §9 sections and keep only the session notes + the last §9
sections = re.split(r'(## §9 — INITIAL TASK MESSAGE FOR THE NEXT AGENT \(Session \d+\))', handoff_content)

# The sections array will have: [session_notes, §9_header_1, §9_content_1, §9_header_2, §9_content_2, ...]
# We want to keep session_notes + the last §9_header + last §9_content
session_notes = sections[0]
# Find the last §9 section
last_section_9_header = None
last_section_9_content = None
for i in range(1, len(sections), 2):
    if i + 1 < len(sections):
        last_section_9_header = sections[i]
        last_section_9_content = sections[i + 1]

# Reconstruct with only the last §9
new_handoff = session_notes.strip() + '\n\n' + last_section_9_header + last_section_9_content

# Ensure it ends with newline
if not new_handoff.endswith('\n'):
    new_handoff += '\n'

with open('research/HANDOFF.md', 'w') as f:
    f.write(new_handoff)

print("HANDOFF.md fixed - removed old §9 sections")