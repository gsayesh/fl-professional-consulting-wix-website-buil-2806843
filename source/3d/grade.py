#!/usr/bin/env python3
"""Grade the Blender renders into the site images.

    python3 build/source/3d/grade.py <renders_dir>

Every image is screen-blended over the brand navy, so its darkest tone is exactly #0B1F3A and it sits seamlessly on
navy sections. The home hero and the summit close-up also fade to pure navy on the left, where the headline sits.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

SRC = Path(sys.argv[1])
OUT = Path(__file__).resolve().parents[2] / "assets" / "img"
HERE = Path(__file__).resolve().parent
NAVY = np.array([11, 31, 58], dtype=np.float32) / 255


def sstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def grade(name, out, fade_left=None, fade_top=None, size=None, quality=88):
    f = SRC / (name + ".png")
    if not f.exists():
        print("missing", f)
        return
    im = Image.open(f).convert("RGB")
    if size:
        im = im.resize(size, Image.LANCZOS)
    a = np.asarray(im, dtype=np.float32) / 255
    a = 1 - (1 - a) * (1 - NAVY)                                  # screen over navy
    h, w, _ = a.shape
    k = np.ones((h, w), dtype=np.float32)
    if fade_left:
        k *= sstep(fade_left[0], fade_left[1], np.linspace(0, 1, w, dtype=np.float32))[None, :]
    if fade_top:
        k *= sstep(fade_top[0], fade_top[1], np.linspace(0, 1, h, dtype=np.float32))[:, None]
    a = NAVY + (a - NAVY) * k[..., None]
    rng = np.random.default_rng(3)
    a += (rng.random((h, w, 1), dtype=np.float32) - .5) / 255     # 1-bit dither: no banding in the navy gradients
    Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)).save(OUT / out, quality=quality, subsampling=0, optimize=True, progressive=True)
    print(out, im.size, (OUT / out).stat().st_size // 1024, "KB")
    marks = SRC / (name + ".json")
    if marks.exists():
        return json.loads(marks.read_text())


OUT.mkdir(parents=True, exist_ok=True)
m = grade("terrain_hero", "hero-terrain.jpg", fade_left=(0.0, 0.30), fade_top=(0.0, 0.06))
if m:
    (HERE / "marks-hero.json").write_text(json.dumps(m, indent=1))
m = grade("terrain_top", "plan-view.jpg")
if m:
    (HERE / "marks-top.json").write_text(json.dumps(m, indent=1))
grade("terrain_summit", "summit.jpg", fade_left=(0.05, 0.42))
grade("braille", "braille.jpg")
grade("wedge", "formation.jpg")
if (OUT / "hero-terrain.jpg").exists():                           # social sharing image, 1200 x 630
    im = Image.open(OUT / "hero-terrain.jpg")
    w, h = im.size
    cw = int(h * 1200 / 630)
    im.crop((w - cw, 0, w, h)).resize((1200, 630), Image.LANCZOS).save(OUT / "og.jpg", quality=86, optimize=True)
