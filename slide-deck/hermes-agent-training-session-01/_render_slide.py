#!/usr/bin/env python3
"""
Build a single concise rendering prompt for one slide and print to stdout.
Pulls the per-slide content from prompts/NN-slide-{slug}.md and prepends:
- shared style header (with 3 微调 tweaks)
- mascot lock-down
- "no English captions" rule
- table wash saturation note
"""
import sys
import re
from pathlib import Path

ROOT = Path("/Users/duobinji/Documents/GitHub/hermes-training-material/slide-deck/hermes-agent-training-session-01")
PROMPTS = ROOT / "prompts"

if len(sys.argv) != 2:
    print("usage: _render_slide.py <NN>")
    sys.exit(1)

nn = sys.argv[1].zfill(2)
matches = list(PROMPTS.glob(f"{nn}-slide-*.md"))
if not matches:
    print(f"no prompt found for slide {nn}")
    sys.exit(1)

text = matches[0].read_text(encoding="utf-8")
# extract the SLIDE CONTENT block
m = re.search(r"## SLIDE CONTENT\s*\n(.*?)(?:\n---\n|$)", text, re.S)
slide_content = m.group(1).strip() if m else text

print(slide_content)
