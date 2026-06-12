"""HTML (Reveal.js) → PNG per slide → PPTX.

Renders each slide of the Reveal.js deck at 1920x1080, then builds a 16:9 pptx
with one slide per image. Output: hermes-intro.pptx in the same directory.
"""

from __future__ import annotations

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright
from pptx import Presentation
from pptx.util import Emu

BASE = Path(__file__).parent
HTML_FILE = BASE / "index.html"
OUT_DIR = BASE / "slides_png"
PPTX_OUT = BASE / "hermes-intro.pptx"

# 16:9 at 1920x1080 (high-DPI for crisp output)
SLIDE_W, SLIDE_H = 1920, 1080
TOTAL_SLIDES = 12


def render_slides() -> list[Path]:
    OUT_DIR.mkdir(exist_ok=True)
    images: list[Path] = []

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        ctx = browser.new_context(
            viewport={"width": SLIDE_W, "height": SLIDE_H},
            device_scale_factor=2,
        )
        page = ctx.new_page()

        for idx in range(1, TOTAL_SLIDES + 1):
            url = HTML_FILE.as_uri() + f"?print-pdf#/{idx - 1}"
            # use hash navigation to jump to specific slide
            target = HTML_FILE.as_uri() + f"#/{idx - 1}"
            page.goto(target, wait_until="domcontentloaded", timeout=60000)
            # give Reveal a beat to apply layout + fonts to load
            page.wait_for_timeout(2500)
            # ensure correct slide is shown
            page.evaluate(f"Reveal.slide({idx - 1})")
            page.wait_for_timeout(400)

            out = OUT_DIR / f"slide_{idx:02d}.png"
            # screenshot the .slides container so we don't capture the controls
            element = page.locator(f"section.present").first
            if element.count() > 0:
                element.screenshot(path=str(out), omit_background=False)
            else:
                page.screenshot(path=str(out), full_page=False)
            images.append(out)
            print(f"  rendered slide {idx:02d} -> {out.name}")

        browser.close()
    return images


def build_pptx(images: list[Path]) -> Path:
    prs = Presentation()
    # set 16:9 size: 13.333 x 7.5 inches
    prs.slide_width = Emu(12192000)   # 13.333 in
    prs.slide_height = Emu(6858000)   # 7.5 in

    blank = prs.slide_layouts[6]  # blank layout

    for img in images:
        slide = prs.slides.add_slide(blank)
        slide.shapes.add_picture(
            str(img),
            left=0,
            top=0,
            width=prs.slide_width,
            height=prs.slide_height,
        )

    prs.save(PPTX_OUT)
    return PPTX_OUT


def main() -> int:
    if not HTML_FILE.exists():
        print(f"❌ HTML not found: {HTML_FILE}", file=sys.stderr)
        return 1
    print(f"→ rendering {TOTAL_SLIDES} slides from {HTML_FILE.name}")
    images = render_slides()
    print(f"→ building pptx with {len(images)} slides")
    out = build_pptx(images)
    print(f"✅ done: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
