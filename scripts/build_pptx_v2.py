#!/usr/bin/env python3
"""Build a new PPTX from PNG images, preferring v2 versions."""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

BASE = "/Users/duobinji/Documents/GitHub/hermes-training-material/slide-deck/hermes-agent-training-session-03"
OUTPUT = os.path.join(BASE, "hermes-agent-training-session-03-v2.pptx")

# Slide number -> filename mapping (prefer v2 if exists)
slide_files = []
for n in range(1, 34):
    v2 = os.path.join(BASE, f"{n:02d}-slide-*-v2.png")
    import glob
    v2_matches = glob.glob(v2)
    if v2_matches:
        slide_files.append(sorted(v2_matches)[0])  # pick v2
    else:
        # find original by pattern matching
        orig = glob.glob(os.path.join(BASE, f"{n:02d}-slide-*.png"))
        # exclude v2 files
        orig = [f for f in orig if "-v2.png" not in f]
        if orig:
            slide_files.append(sorted(orig)[0])
        else:
            slide_files.append(None)

print(f"Total slides: {len([f for f in slide_files if f])}")
for i, f in enumerate(slide_files, 1):
    if f:
        print(f"  {i:02d}: {os.path.basename(f)}")
    else:
        print(f"  {i:02d}: MISSING!")

# Create presentation with 16:9 aspect ratio (1376x768 pixels at 96dpi)
# Inches = pixels / 96
pr = Presentation()
pr.slide_width = Inches(1376 / 96)
pr.slide_height = Inches(768 / 96)

blank_layout = pr.slide_layouts[6]  # blank layout

for img_path in slide_files:
    if not img_path or not os.path.exists(img_path):
        continue
    slide = pr.slides.add_slide(blank_layout)
    # Full-bleed image
    slide.shapes.add_picture(
        img_path,
        Inches(0), Inches(0),
        width=pr.slide_width,
        height=pr.slide_height
    )

pr.save(OUTPUT)
print(f"\nSaved: {OUTPUT}")
print(f"Size: {os.path.getsize(OUTPUT):,} bytes")
