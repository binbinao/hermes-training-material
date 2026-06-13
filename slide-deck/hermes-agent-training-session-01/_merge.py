#!/usr/bin/env python3
"""Merge slide PNGs into PPTX and PDF."""
import sys
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Emu
import img2pdf

DIR = Path("/Users/duobinji/Documents/GitHub/hermes-training-material/slide-deck/hermes-agent-training-session-01")
TOPIC = "hermes-agent-training-session-01"

slides = sorted(DIR.glob("[0-9][0-9]-slide-*.png"))
print(f"Found {len(slides)} slides")
assert len(slides) == 31, f"expected 31 got {len(slides)}"

# === PPTX ===
prs = Presentation()
# 16:9 widescreen 13.333" x 7.5"
prs.slide_width = Emu(12192000)   # 13.333"
prs.slide_height = Emu(6858000)   # 7.5"

for png in slides:
    blank = prs.slide_layouts[6]  # blank
    s = prs.slides.add_slide(blank)
    s.shapes.add_picture(str(png), 0, 0, width=prs.slide_width, height=prs.slide_height)

pptx_path = DIR / f"{TOPIC}.pptx"
prs.save(pptx_path)
print(f"saved {pptx_path}")

# === PDF ===
pdf_path = DIR / f"{TOPIC}.pdf"
with open(pdf_path, "wb") as f:
    f.write(img2pdf.convert([str(p) for p in slides]))
print(f"saved {pdf_path}")
