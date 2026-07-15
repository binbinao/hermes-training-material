#!/usr/bin/env python3
"""Add speaker notes to PPTX using only Python standard library.
   Strategy: extract → modify existing notes XML → repack."""

import zipfile
import os
import re
import shutil
import tempfile
import subprocess

PPTX_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         'hermes-agent-training-session-01.pptx')
NOTES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'notes')


def load_note_text(slide_num):
    """Load speaker note text from markdown file."""
    md_path = os.path.join(NOTES_DIR, f'{slide_num:02d}.md')
    if not os.path.exists(md_path):
        return None
    with open(md_path, 'r', encoding='utf-8') as f:
        text = f.read().strip()
    # Strip leading # title if present
    text = re.sub(r'^#\s+.+\n+', '', text)
    return text.strip()


def escape_xml(text):
    return (text.replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def main():
    print(f'Processing: {PPTX_PATH}')

    tmpdir = tempfile.mkdtemp(prefix='pptx_notes_')
    try:
        # Step 1: Extract PPTX to temp dir
        print('  1/4 Extracting PPTX...')
        with zipfile.ZipFile(PPTX_PATH, 'r') as zf:
            zf.extractall(tmpdir)

        # Step 2: Find all notes slide files
        notes_dir = os.path.join(tmpdir, 'ppt', 'notesSlides')
        if not os.path.exists(notes_dir):
            print(f'  ERROR: No notesSlides directory found!')
            return

        notes_files = sorted([f for f in os.listdir(notes_dir) if f.startswith('notesSlide') and f.endswith('.xml')])
        print(f'  2/4 Found {len(notes_files)} existing notes slides')

        # Step 3: Replace note text in each notes slide XML
        updated = 0
        for nf in notes_files:
            # Extract slide number from filename like "notesSlide1.xml"
            m = re.search(r'notesSlide(\d+)\.xml', nf)
            if not m:
                continue
            slide_num = int(m.group(1))

            note_text = load_note_text(slide_num)
            if not note_text:
                continue

            nf_path = os.path.join(notes_dir, nf)
            with open(nf_path, 'r', encoding='utf-8') as f:
                xml_content = f.read()

            # Replace text inside <a:t>...</a:t> that contains note content
            # We look for the body text <a:t> tag and replace its content
            safe_text = escape_xml(note_text)

            # Pattern: find <a:t>...</a:t> in the txBody section (notes placeholder)
            # Replace the text content while preserving tags
            def replace_text(match):
                return f'<a:t>{safe_text}</a:t>'

            # Replace ALL <a:t>content</a:t> with our text
            # But be careful - only replace the one in the Notes Placeholder sp
            new_xml = re.sub(r'<a:t>[^<]*</a:t>', replace_text, xml_content, count=1)

            with open(nf_path, 'w', encoding='utf-8') as f:
                f.write(new_xml)

            preview = note_text[:35].replace('\n', ' ')
            print(f'    Slide {slide_num:2d}: ✅ "{preview}..."')
            updated += 1

        # Step 4: Repack into PPTX
        print(f'  3/4 Repacking PPTX ({updated} slides updated)...')
        output_pptx = PPTX_PATH.replace('.pptx', '-new.pptx')

        with zipfile.ZipFile(output_pptx, 'w', zipfile.ZIP_DEFLATED) as zf:
            for root, dirs, files in os.walk(tmpdir):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, tmpdir)
                    zf.write(file_path, arcname)

        # Replace original
        shutil.move(output_pptx, PPTX_PATH)
        print(f'  4/4 ✅ Done! {updated}/{len(notes_files)} slides updated')
        print(f'     Output: {PPTX_PATH}')

    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


if __name__ == '__main__':
    main()
