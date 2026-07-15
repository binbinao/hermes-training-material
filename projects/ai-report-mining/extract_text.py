"""Extract all text content from pptx for content mining."""

from pathlib import Path
from pptx import Presentation
from pptx.util import Emu

SRC = Path("/Users/duobinji/Documents/GitHub/hermes-training-material/references/腾讯AI能力汇报0508.pptx")
OUT = Path("/Users/duobinji/Documents/GitHub/hermes-training-material/projects/ai-report-mining/raw_text.md")


def iter_text(shape, depth=0):
    """Recursively walk shape tree and yield text."""
    out = []
    # group shapes
    if shape.shape_type == 6:  # GROUP
        for sub in shape.shapes:
            out.extend(iter_text(sub, depth + 1))
        return out
    # tables
    if shape.has_table:
        for row in shape.table.rows:
            cells = [c.text.strip() for c in row.cells]
            line = " | ".join([c for c in cells if c])
            if line:
                out.append(("table", line))
        return out
    # text frame
    if shape.has_text_frame:
        for para in shape.text_frame.paragraphs:
            text = "".join(run.text for run in para.runs).strip()
            if not text:
                text = para.text.strip()
            if text:
                out.append(("para", text))
    return out


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    p = Presentation(SRC)
    lines = []
    lines.append(f"# 内容提取：{SRC.name}\n")
    lines.append(f"- 总页数：{len(p.slides)}")
    lines.append(f"- 文件大小：{SRC.stat().st_size / 1024 / 1024:.1f} MB\n")

    for i, slide in enumerate(p.slides, 1):
        lines.append(f"\n## Slide {i:03d}\n")
        items = []
        for sh in slide.shapes:
            items.extend(iter_text(sh))
        # slide notes
        if slide.has_notes_slide:
            note_text = slide.notes_slide.notes_text_frame.text.strip()
            if note_text:
                items.append(("note", note_text))
        if not items:
            lines.append("_(无文字内容，纯图片页)_\n")
            continue
        for kind, text in items:
            if kind == "table":
                lines.append(f"- 📊 {text}")
            elif kind == "note":
                lines.append(f"\n> 📝 备注：{text}\n")
            else:
                # quote multiline
                if "\n" in text:
                    for ln in text.split("\n"):
                        ln = ln.strip()
                        if ln:
                            lines.append(f"- {ln}")
                else:
                    lines.append(f"- {text}")
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"✅ 写入 {OUT} ({OUT.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
