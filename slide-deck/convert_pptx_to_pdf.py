#!/usr/bin/env python3
"""Convert the v2 pptx to a PDF by extracting each slide's embedded image in order.
Since every slide is a single full-page image, this is a faithful 1:1 conversion.
Uses only PIL (python-pptx cannot render)."""
import os, re, zipfile, io
from PIL import Image

SRC = "/Users/duobinji/Documents/GitHub/hermes-training-material/slide-deck/hermes-agent-training-session-03/hermes-agent-training-session-03-v2.pptx"
OUT = "/Users/duobinji/Documents/GitHub/hermes-training-material/slide-deck/hermes-agent-training-session-03/hermes-agent-training-session-03-v2.pdf"

z = zipfile.ZipFile(SRC)
names = z.namelist()

# find slide xml files (slide1.xml ... order by number)
slide_re = re.compile(r"ppt/slides/slide(\d+)\.xml$")
slides = []
for n in names:
    m = slide_re.search(n)
    if m:
        slides.append((int(m.group(1)), n))
slides.sort()

def rels_for(slide_num):
    return f"ppt/slides/_rels/slide{slide_num}.xml.rels"

def get_image_target(relpath):
    data = z.read(relpath).decode("utf-8", "ignore")
    # find first relationship whose Type ends with /image
    m = re.search(r'Id="([^"]+)"\s+Type="[^"]*/(?:image|image\.\d+)">\s*Target="([^"]+)"', data)
    # more robust: any Relationship with image type
    rels = re.findall(r'<Relationship\s+[^>]*?Type="([^"]*/(?:image|image\.\d+))"[^>]*?Target="([^"]+)"', data)
    if not rels:
        # fallback generic
        rels = re.findall(r'Target="([^"]+\.(?:png|jpg|jpeg|jpeg))"', data)
    return rels

pages = []
for num, slxml in slides:
    relpath = rels_for(num)
    if relpath not in names:
        print(f"slide{num}: no rels file, skip")
        continue
    rels = get_image_target(relpath)
    if not rels:
        print(f"slide{num}: no image rel")
        continue
    # take first image relationship
    img_rel = rels[0][1] if isinstance(rels[0], tuple) else rels[0]
    # img_rel is like "../media/image15.png"
    if img_rel.startswith("../"):
        img_rel = img_rel[3:]
    elif img_rel.startswith("./"):
        img_rel = img_rel[2:]
    img_path = "ppt/slides/" + img_rel if not img_rel.startswith("ppt") else img_rel
    # normalize: relpath base is ppt/slides/_rels, target relative to ppt/slides/
    if not img_path.startswith("ppt/"):
        img_path = "ppt/slides/" + img_path
    img_path = img_path.replace("ppt/slides/ppt/slides/", "ppt/slides/")
    # actual media file
    if img_path not in names:
        # try resolving from ppt/media
        bn = os.path.basename(img_rel)
        cand = f"ppt/media/{bn}"
        if cand in names:
            img_path = cand
        else:
            print(f"slide{num}: image {img_path} ({cand}) not found")
            continue
    img_bytes = z.read(img_path)
    im = Image.open(io.BytesIO(img_bytes)).convert("RGB")
    pages.append(im)
    print(f"slide{num}: {img_path} -> {im.size}")

print(f"Total pages: {len(pages)}")
if pages:
    # save multipage pdf, first page save_all with append_images
    pages[0].save(OUT, "PDF", resolution=72.0, save_all=True, append_images=pages[1:])
    print(f"Saved -> {OUT}")
    print(f"PDF size: {os.path.getsize(OUT)/1024/1024:.1f} MB")
