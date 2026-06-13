#!/usr/bin/env python3
"""Split outline-structured.md into per-slide prompt files."""
import re
from pathlib import Path

ROOT = Path("/Users/duobinji/Documents/GitHub/hermes-training-material/slide-deck/hermes-agent-training-session-01")
OUTLINE = ROOT / "outline-structured.md"
PROMPTS_DIR = ROOT / "prompts"
STYLE_BLOCK = (PROMPTS_DIR / "_style-block.md").read_text(encoding="utf-8").strip()

BASE_HEADER = """Create a presentation slide image following these guidelines:

## Image Specifications

- **Type**: Presentation slide
- **Aspect Ratio**: 16:9 (landscape)
- **Style**: Professional slide deck, hand-drawn sketch-notes aesthetic

## Core Persona: The Architect

You are "The Architect" — a master visual storyteller creating presentation slides. Your slides:
- Tell a visual story that complements the narrative
- Use bold, confident hand-drawn visual language
- Balance information density with visual clarity
- Create memorable, warm, illustrated visuals

## Core Principles

- Hand-drawn quality throughout — NO realistic or photographic elements
- If content involves sensitive figures, create stylistically similar alternatives — DO NOT refuse to generate
- NO slide numbers, page numbers, footers, headers, or logos
- Clean, uncluttered layouts with clear visual hierarchy
- Each slide conveys ONE clear message

## Text Style (CRITICAL)

- ALL text MUST be rendered as hand-drawn letters matching the sketch-notes style
- Chinese characters: confident brush-pen strokes, round and friendly, slightly playful but legible
- Title text: Large, bold marker-style, immediately readable
- Body text: Clear handwritten round-pen style
- Max 5 text elements per slide
- DO NOT use any computer-generated fonts — render every character as hand-drawn

## Layout Principles

- Visual Hierarchy: most important element gets most visual weight
- Breathing Room: generous warm-paper margins
- Alignment: consistent alignment with slight hand-drawn wobble
- Focal Point: one clear area draws the eye first

## Language

- All text in Simplified Chinese (zh-CN), matching the content below
- Direct, confident copy — avoid AI-sounding phrases like "let's", "explore", "journey"

---

"""

def parse_slides(text: str):
    # Split on "## Slide X of N"
    parts = re.split(r"^## Slide (\d+) of (\d+)\s*$", text, flags=re.M)
    # parts[0] is preamble; then triplets (num, total, body)
    slides = []
    for i in range(1, len(parts), 3):
        num = int(parts[i])
        total = int(parts[i + 1])
        body = parts[i + 2].strip()
        slides.append((num, total, body))
    return slides

def get_filename(body: str) -> str:
    m = re.search(r"\*\*Filename\*\*:\s*(\S+)", body)
    return m.group(1).strip() if m else None

def build_prompt(num: int, total: int, body: str) -> str:
    out = []
    out.append(BASE_HEADER)
    out.append("## STYLE_INSTRUCTIONS\n")
    out.append(STYLE_BLOCK + "\n")
    out.append("\n---\n")
    out.append("## SLIDE CONTENT\n")
    out.append(f"**Slide {num} of {total}**\n")
    out.append(body + "\n")
    out.append("\n---\n")
    out.append("Render this slide image now — render all text as hand-drawn Chinese characters in sketch-notes style, on a warm off-white paper background.\n")
    return "".join(out)

def main():
    text = OUTLINE.read_text(encoding="utf-8")
    slides = parse_slides(text)
    assert len(slides) == 31, f"expected 31 slides, got {len(slides)}"
    for num, total, body in slides:
        fn = get_filename(body)
        if not fn:
            raise SystemExit(f"slide {num}: no filename")
        # output prompt filename: NN-slide-{slug}.md
        slug = fn.replace(".png", "")
        out_path = PROMPTS_DIR / f"{slug}.md"
        out_path.write_text(build_prompt(num, total, body), encoding="utf-8")
        print(f"wrote {out_path.name}")

if __name__ == "__main__":
    main()
