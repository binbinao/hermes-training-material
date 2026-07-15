#!/usr/bin/env python3
"""
为 Hermes Agent 第1期 PPTX 的每一页生成生动有趣的演讲台词，直接写入 notes 部分。
"""

from pptx import Presentation

PPTX_PATH = "/Users/duobinji/Documents/GitHub/hermes-training-material/slide-deck/hermes-agent-training-session-01/hermes-agent-training-session-01.pptx"

NOTES_DIR = "/Users/duobinji/Documents/GitHub/hermes-training-material/slide-deck/hermes-agent-training-session-01/notes"

import os

def main():
    print(f"正在读取 PPTX: {PPTX_PATH}")
    prs = Presentation(PPTX_PATH)
    
    total_slides = len(prs.slides)
    print(f"总页数: {total_slides}")
    
    written = 0
    
    for i, slide in enumerate(prs.slides):
        slide_num = i + 1
        note_file = os.path.join(NOTES_DIR, f"{slide_num:02d}.md")
        
        if os.path.exists(note_file):
            with open(note_file, "r", encoding="utf-8") as f:
                note_text = f.read()
            
            notes_slide = slide.notes_slide
            text_frame = notes_slide.notes_text_frame
            text_frame.text = note_text
            
            written += 1
            print(f"  OK 第{slide_num:02d}页 ({len(note_text)} 字)")
        else:
            print(f"  -- 第{slide_num:02d}页 (无台词文件)")
    
    prs.save(PPTX_PATH)
    print(f"\n已保存: {PPTX_PATH}")
    print(f"   共 {written}/{total_slides} 页写入了演讲台词")

if __name__ == "__main__":
    main()
