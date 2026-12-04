#!/usr/bin/env python3
"""Headless-Chrome captures of the site (Playwright).

    python capture.py cap                  capability statement -> PDF + preview image
    python capture.py shots                full-page and device captures used by the presentation boards
    python capture.py board <html> <out.jpg> <w> <h> [scale]   render one board
    python capture.py review <page> ...    quick review sheets in ../../renders/review
"""
import json
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

BUILD = Path(__file__).resolve().parents[1]
SHOTS = BUILD / "entries" / "shots"
REVIEW = BUILD.parent / "renders" / "review"
PAGES = ["index", "about", "services", "contact", "military-training", "section-508-compliance", "professional-seminars"]
READY = """async () => {
  document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; });
  await document.fonts.ready;
  await Promise.all([...document.images].map(i => i.decode().catch(() => {})));
}"""
BOUNDS = """() => [...document.querySelectorAll('main > section, main > nav, footer')].map(e => Math.round(e.getBoundingClientRect().top + scrollY))
  .concat([document.documentElement.scrollHeight])"""


def chrome():
    for c in sorted(Path.home().glob(".cache/ms-playwright/chromium-*/chrome-linux*/chrome"), reverse=True):
        return str(c)


def open_page(browser, name, width, height, dsf):
    ctx = browser.new_context(viewport={"width": width, "height": height}, device_scale_factor=dsf, reduced_motion="reduce")
    page = ctx.new_page()
    page.goto((BUILD / (name + ".html")).as_uri(), wait_until="networkidle")
    page.evaluate(READY)
    page.wait_for_timeout(250)
    return ctx, page


def full(browser, name, out, width=1440, dsf=1.0):
    ctx, page = open_page(browser, name, width, 1000, dsf)
    bounds = page.evaluate(BOUNDS)
    page.screenshot(path=str(out), full_page=True)
    ctx.close()
    return bounds


def view(browser, name, out, width, height, dsf, y=0, selector=None):
    """One viewport, scrolled to y (or to a selector), with the sticky header where a visitor would see it."""
    ctx, page = open_page(browser, name, width, height, dsf)
    if selector:
        y = page.evaluate("s => Math.round(document.querySelector(s).getBoundingClientRect().top + scrollY)", selector) + y
    page.evaluate("y => window.scrollTo(0, y)", y)
    page.wait_for_timeout(200)
    page.screenshot(path=str(out))
    ctx.close()


def main():
    cmd = sys.argv[1]
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=chrome(), args=["--no-sandbox", "--allow-file-access-from-files", "--hide-scrollbars"])
        if cmd == "cap":
            ctx, page = open_page(b, "capability-statement", 816, 1056, 1.5)
            (BUILD / "assets" / "docs").mkdir(parents=True, exist_ok=True)
            tmp = BUILD.parent / "renders" / "cap.png"
            page.screenshot(path=str(tmp))
            Image.open(tmp).convert("RGB").save(BUILD / "assets/img/capability-statement.jpg", quality=90, optimize=True)
            page.pdf(path=str(BUILD / "assets/docs/Sesson-Strategic-Solutions-Capability-Statement.pdf"), width="8.5in", height="11in",
                     print_background=True, tagged=True, outline=False)
            ctx.close()
            print("capability statement: pdf + jpg")
        elif cmd == "review":
            REVIEW.mkdir(parents=True, exist_ok=True)
            for name in sys.argv[2:]:
                mobile = name.endswith("@m")
                name = name.replace("@m", "")
                png = REVIEW / (name + ("-m" if mobile else "") + ".png")
                bounds = full(b, name, png, 390 if mobile else 1440, 2.0 if mobile else 1.0)
                im = Image.open(png).convert("RGB")
                w, h = im.size
                ch = 4200 if mobile else 2000                       # chunk height in capture pixels
                tw = 400 if mobile else 800                         # chunk width on the sheet
                per = 4 if mobile else 2
                chunks = [im.crop((0, y, w, min(h, y + ch))) for y in range(0, h, ch)]
                for s in range(0, len(chunks), per):
                    sheet = Image.new("RGB", (tw * per, int(ch * tw / w)), (200, 60, 60))
                    for k, c in enumerate(chunks[s:s + per]):
                        sheet.paste(c.resize((tw, int(c.height * tw / w)), Image.LANCZOS), (k * tw, 0))
                    out = REVIEW / ("%s%s-%d.jpg" % (name, "-m" if mobile else "", s // per + 1))
                    sheet.save(out, quality=86)
                    print(out.name, sheet.size, "page height", bounds[-1])
        elif cmd == "shots":
            SHOTS.mkdir(parents=True, exist_ok=True)
            for f in SHOTS.glob("*.*"):
                f.unlink()
            meta = {}
            for name in PAGES:
                ctx, page = open_page(b, name, 1440, 1000, 1)
                bounds = page.evaluate(BOUNDS)
                ctx.close()
                h = bounds[-1]
                cut = min(bounds[1:-2], key=lambda y: abs(y - h / 2))          # section boundary nearest the middle
                s = min(1140 / 1440, 2250 / max(cut, h - cut))                    # two columns must fit a 2400 px board
                colw = int(1440 * s)
                s = colw / 1440
                full(b, name, SHOTS / (name + "-page.png"), 1440, s)             # shown 1:1 on the page boards
                meta[name] = {"h": h, "cut": cut, "scale": s, "colw": colw}
                if name in PAGES[:4]:
                    full(b, name, SHOTS / (name + "-680.png"), 1440, 680 / 1440)  # shown 1:1 (at 2x) on the overview board
                else:
                    view(b, name, SHOTS / (name + "-top.png"), 1440, 900, 920 / 1440)
            # devices, 1:1: phone 390 x 844, tablet 820 x 1180
            view(b, "index", SHOTS / "m-home.png", 390, 844, 1)
            view(b, "services", SHOTS / "m-services.png", 390, 844, 1, selector="#section-508-compliance", y=-76)
            view(b, "contact", SHOTS / "m-contact.png", 390, 844, 1, selector=".form-card", y=-92)
            view(b, "index", SHOTS / "t-home.png", 820, 1180, 1)
            view(b, "index", SHOTS / "hero-1440.png", 1440, 900, 1)
            (SHOTS / "meta.json").write_text(json.dumps(meta, indent=1))
            for f in sorted(SHOTS.glob("*.png")):                                 # JPEG keeps the repository small
                Image.open(f).convert("RGB").save(f.with_suffix(".jpg"), quality=93, subsampling=0, optimize=True)
                f.unlink()
            print(json.dumps(meta))
        elif cmd == "board":                                                      # capture.py board <html> <out.jpg> <width> <height>
            src, out, w, h = Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(), int(sys.argv[4]), int(sys.argv[5])
            ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=float(sys.argv[6]) if len(sys.argv) > 6 else 1)
            page = ctx.new_page()
            page.goto(src.as_uri(), wait_until="networkidle")
            page.evaluate(READY)
            page.wait_for_timeout(300)
            tmp = out.with_suffix(".tmp.png")
            page.screenshot(path=str(tmp))
            Image.open(tmp).convert("RGB").save(out, quality=92, subsampling=0, optimize=True)
            tmp.unlink()
            ctx.close()
            print("board", out.name, Image.open(out).size, out.stat().st_size // 1024, "KB")
        b.close()


if __name__ == "__main__":
    main()
