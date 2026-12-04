#!/usr/bin/env python3
"""Presentation boards of the Sesson website concept, built from the captures in build/entries/shots.

    python boards.py        writes build/entries/entry-1-detail.html and build/pages/src/*.html
(then  capture.py board <html> <jpg> <w> <h>  renders each page board to build/pages/*.jpg)
"""
import json
from pathlib import Path

from site_parts import FONTS, MARK

BUILD = Path(__file__).resolve().parents[1]
SHOTS = BUILD / "entries" / "shots"
SRC = BUILD / "pages" / "src"
META = json.loads((SHOTS / "meta.json").read_text())
TITLES = {"index": ("Home", "index.html"), "about": ("About Us", "about.html"), "services": ("Services", "services.html"),
          "contact": ("Contact", "contact.html"), "military-training": ("Military Training", "military-training.html"),
          "section-508-compliance": ("Section 508 Compliance", "section-508-compliance.html"),
          "professional-seminars": ("Professional Seminars", "professional-seminars.html")}
ORDER = list(TITLES)

BASE = '''*{box-sizing:border-box}html,body{margin:0;padding:0}
body{font-family:"Public Sans",Arial,sans-serif;color:#3B4A60;-webkit-font-smoothing:antialiased;overflow:hidden;position:relative}
h1,h2,h3,p,ul,ol,dl,dd,figure{margin:0;padding:0}ul,ol{list-style:none}img,svg{display:block}
.eyebrow{display:flex;align-items:center;gap:14px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#004E92;line-height:1.3}
.eyebrow::before{content:"";width:30px;height:2px;background:#C89B3C;flex:none}
.brand{display:flex;align-items:center;gap:14px;color:#0B1F3A}
.brand b{display:block;font-weight:800;letter-spacing:.15em;line-height:1}
.brand span{display:block;font-weight:600;letter-spacing:.235em;text-transform:uppercase;color:#5B6A80;line-height:1}
.serif{font-family:"Source Serif 4",Georgia,serif;font-style:italic;font-weight:400}
'''


def shell(title, css, body, w, h):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
{FONTS}
<style>
{BASE}body{{width:{w}px;height:{h}px}}
{css}
</style>
</head>
<body>
{body}
</body>
</html>
'''


def brand(size=22):
    svg = MARK.replace("<svg ", '<svg style="width:%dpx;height:%dpx" ' % (size * 2, size * 2))
    return ('<div class="brand">%s<div><b style="font-size:%dpx">SESSON</b><span style="font-size:%.1fpx;margin-top:%dpx">Strategic Solutions</span></div></div>'
            % (svg, size, size * .5, round(size * .3)))


# ------------------------------------------------------------------ one board per page: the full page in two columns
def page_board(name, index):
    m = META[name]
    title, fname = TITLES[name]
    s, colw = m["scale"], m["colw"]
    h1, h2 = round(m["cut"] * s), round((m["h"] - m["cut"]) * s)
    top, gap, pad = 118, 56, 44
    W = 2400
    H = top + max(h1, h2) + pad
    left = (W - 2 * colw - gap) // 2
    css = f'''body{{background:#E6EAEF}}
.bar{{position:absolute;left:{left}px;right:{left}px;top:0;height:{top}px;display:flex;align-items:center;justify-content:space-between}}
.bar h1{{font-size:34px;letter-spacing:-.02em;color:#0B1F3A;font-weight:700;display:flex;align-items:baseline;gap:18px}}
.bar h1 i{{font-style:normal;font-size:17px;letter-spacing:.16em;color:#004E92}}
.bar p{{font-size:17px;letter-spacing:.14em;text-transform:uppercase;font-weight:600;color:#5B6A80}}
.bar p b{{color:#0B1F3A;font-weight:700}}
.col{{position:absolute;top:{top}px;width:{colw}px;overflow:hidden;background:#fff;box-shadow:0 0 0 1px #D3DAE3,0 30px 60px -30px rgba(11,31,58,.35)}}
.col img{{width:{colw}px;height:auto}}
.tag{{position:absolute;top:{top - 30}px;font-size:13px;letter-spacing:.16em;text-transform:uppercase;font-weight:700;color:#5B6A80}}'''
    body = f'''<div class="bar">
  <h1><i>{index:02d} / 07</i>{title}</h1>
  <p><b>Sesson Strategic Solutions</b> &nbsp;&middot;&nbsp; Website design for Wix &nbsp;&middot;&nbsp; {fname} &nbsp;&middot;&nbsp; desktop, 1440 px</p>
</div>
<div class="col" style="left:{left}px;height:{h1}px"><img src="../../entries/shots/{name}-page.jpg" alt=""></div>
<div class="col" style="left:{left + colw + gap}px;height:{h2}px"><img src="../../entries/shots/{name}-page.jpg" alt="" style="margin-top:-{h1}px"></div>'''
    (SRC / ("%02d-%s.html" % (index, name))).write_text(shell(title, css, body, W, H), encoding="utf-8")
    return W, H


# ------------------------------------------------------------------ responsive board
def device(img, w, h, kind, label, style=""):
    r = 44 if kind == "phone" else 30
    return (f'<figure class="dev {kind}" style="{style}"><div class="bezel" style="border-radius:{r + 12}px"><div class="screen" style="width:{w}px;height:{h}px;border-radius:{r}px">'
            f'<img src="../../entries/shots/{img}.jpg" width="{w}" height="{h}" alt=""></div></div><figcaption>{label}</figcaption></figure>')


def responsive_board():
    W, H = 2400, 1560
    css = '''body{background:#0B1F3A;color:#C9D3E0}
.head{position:absolute;left:90px;top:74px;right:90px;display:flex;justify-content:space-between;align-items:flex-end}
.head .eyebrow{color:#fff;font-size:15px}
.head h1{font-size:54px;letter-spacing:-.028em;line-height:1.04;color:#fff;font-weight:700;margin-top:20px}
.head p{font-size:20px;line-height:1.5;max-width:640px;text-align:right}
.row{position:absolute;left:0;right:0;top:268px;display:flex;justify-content:center;align-items:flex-end;gap:64px}
.bezel{padding:12px;background:#050E1B;box-shadow:0 0 0 1.5px #2B4468,0 50px 80px -30px rgba(0,0,0,.6)}
.screen{overflow:hidden;background:#fff}
.dev figcaption{margin-top:22px;font-size:14px;letter-spacing:.16em;text-transform:uppercase;font-weight:700;color:#fff;display:flex;gap:12px;align-items:center}
.dev figcaption i{font-style:normal;color:#C89B3C}'''
    body = f'''<div class="head">
  <div><p class="eyebrow">Fully mobile responsive</p><h1>Desktop, tablet and phone.<br>One design system.</h1></div>
  <p>Real captures of the responsive build at 820 px and 390 px: a menu drawer, stacked sections, full-width buttons and a form sized for thumbs.</p>
</div>
<div class="row">
  {device("t-home", 820, 1180, "tablet", "<i>Tablet</i>Home &middot; 820 px")}
  {device("m-home", 390, 844, "phone", "<i>Phone</i>Home &middot; 390 px")}
  {device("m-services", 390, 844, "phone", "<i>Phone</i>Services")}
  {device("m-contact", 390, 844, "phone", "<i>Phone</i>Enquiry form")}
</div>'''
    (SRC / "08-responsive.html").write_text(shell("Responsive", css, body, W, H), encoding="utf-8")
    return W, H


# ------------------------------------------------------------------ Wix build, SEO, accessibility and handover
def wix_board():
    W, H = 2400, 1680
    seo = [("Home", "/", "Sesson Strategic Solutions | Mission-Ready Training"),
           ("About Us", "/about", "About Us | Sesson Strategic Solutions LLC"),
           ("Services", "/services", "Services | Sesson Strategic Solutions LLC"),
           ("Military Training", "/military-training", "Military Training | Sesson Strategic Solutions"),
           ("Section 508 Compliance", "/section-508-compliance", "Section 508 Compliance | Sesson Strategic Solutions"),
           ("Professional Seminars", "/professional-seminars", "Professional Seminars | Sesson Strategic Solutions"),
           ("Contact", "/contact", "Contact | Request a Consultation | Sesson Strategic Solutions")]
    wix = [("Header and menu", "Wix header, horizontal menu with a Services dropdown, pinned on scroll"),
           ("Hero and photo bands", "Full-width strips with an image background, text and two buttons"),
           ("Service cards and lists", "Repeaters: add, remove or reorder a service in one place"),
           ("Capability statement", "Button linked to your PDF in the Media Manager: replace the file, the link stays"),
           ("Enquiry form", "Wix Forms with email notification to your business inbox, tested before handover"),
           ("Typography", "Public Sans and Source Serif 4 (open licence) uploaded as site fonts and saved as text themes"),
           ("Colours", "Your five colours saved as the site colour theme, so every new element matches")]
    pairs = [("#FFFFFF", "#0B1F3A", "White on navy", "16.5:1"), ("#0B1F3A", "#C89B3C", "Navy on gold", "6.5:1"),
             ("#004E92", "#FFFFFF", "Blue on white", "8.4:1"), ("#3B4A60", "#FFFFFF", "Body text on white", "9.0:1"),
             ("#C9D3E0", "#0B1F3A", "Body text on navy", "10.9:1"), ("#3B4A60", "#F3F5F7", "Body text on gray", "8.2:1")]
    steps = [("Build", "The design is rebuilt natively in Wix Editor with strips, repeaters and Wix Forms. No custom code to maintain."),
             ("Connect", "The enquiry form is connected to your business email and test messages are sent and confirmed."),
             ("Optimise", "Titles, descriptions, friendly URLs and image alt text are entered in the Wix SEO settings."),
             ("Check", "Every page is checked on desktop, tablet and mobile, and tested with keyboard and screen reader."),
             ("Transfer", "Site ownership is transferred to your Wix account, with a walkthrough for editing text and images.")]
    css = '''body{background:#F3F5F7}
.head{position:absolute;left:90px;top:70px;right:90px;display:flex;justify-content:space-between;align-items:flex-end}
.head .eyebrow{font-size:15px}
.head h1{font-size:54px;letter-spacing:-.028em;line-height:1.04;color:#0B1F3A;font-weight:700;margin-top:20px}
.head p{font-size:20px;line-height:1.5;max-width:700px;text-align:right}
.card{position:absolute;background:#fff;border-top:3px solid #C89B3C;box-shadow:0 1px 0 #DCE2E9,0 30px 50px -36px rgba(11,31,58,.3);padding:38px 40px}
.card h2{font-size:15px;letter-spacing:.16em;text-transform:uppercase;color:#004E92;font-weight:700;margin-bottom:22px}
.rows li{display:grid;grid-template-columns:270px 1fr;gap:24px;padding:15px 0;border-top:1px solid #DCE2E9;font-size:19px;line-height:1.4}
.rows b{color:#0B1F3A;font-weight:700}
.seo li{display:grid;grid-template-columns:230px 300px 1fr;gap:20px;padding:13.5px 0;border-top:1px solid #DCE2E9;font-size:18px;line-height:1.35;align-items:baseline}
.seo b{color:#0B1F3A}.seo code{font-family:inherit;font-weight:600;color:#004E92}
.seo .th{font-size:13px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:#5B6A80;border-top:0;padding-top:0}
.pairs{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.pair{height:124px;padding:18px 20px;display:flex;flex-direction:column;justify-content:space-between;border:1px solid #DCE2E9}
.pair b{font-size:30px;letter-spacing:-.02em;font-weight:700;line-height:1}
.pair span{font-size:15px;font-weight:600;display:flex;justify-content:space-between}
.checks{display:grid;grid-template-columns:1fr 1fr;gap:0 30px;margin-top:22px}
.checks li{font-size:18px;color:#0B1F3A;font-weight:600;padding:11px 0 11px 22px;border-top:1px solid #DCE2E9;position:relative}
.checks li::before{content:"";position:absolute;left:0;top:19px;width:8px;height:8px;background:#C89B3C;transform:rotate(45deg)}
.steps{position:absolute;left:90px;right:90px;top:1330px;height:260px;background:#0B1F3A;color:#C9D3E0;display:grid;grid-template-columns:repeat(5,1fr);padding:40px 16px}
.steps li{padding:0 28px;border-left:1px solid rgba(255,255,255,.16)}
.steps li:first-child{border-left:0}
.steps i{font-style:normal;font-size:15px;letter-spacing:.16em;font-weight:700;color:#C89B3C}
.steps h3{font-size:27px;color:#fff;letter-spacing:-.02em;margin:22px 0 10px}
.steps p{font-size:17.5px;line-height:1.45}
.note{position:absolute;left:90px;right:90px;top:1616px;font-size:16px;color:#5B6A80;display:flex;justify-content:space-between}'''
    body = f'''<div class="head">
  <div><p class="eyebrow">From design to your Wix dashboard</p><h1>Built for Wix. Easy for you to edit.</h1></div>
  <p>Every section in this design maps to a native Wix element, so the finished site is yours to update without a developer.</p>
</div>
<div class="card" style="left:90px;top:262px;width:1080px;height:540px"><h2>How each part is built in Wix</h2>
  <ul class="rows">{"".join("<li><b>%s</b><span>%s</span></li>" % r for r in wix)}</ul></div>
<div class="card" style="left:1230px;top:262px;width:1080px;height:540px"><h2>SEO settings, ready from day one</h2>
  <ul class="seo"><li class="th"><span>Page</span><span>Friendly URL</span><span>Title tag</span></li>{"".join("<li><b>%s</b><code>%s</code><span>%s</span></li>" % r for r in seo)}</ul></div>
<div class="card" style="left:90px;top:842px;width:1080px;height:448px"><h2>Section 508 and WCAG 2.1 AA: colour contrast</h2>
  <div class="pairs">{"".join('<div class="pair" style="background:%s;color:%s"><b>%s</b><span>%s<em style="font-style:normal">AA pass</em></span></div>' % (bg, fg, ratio, label) for fg, bg, label, ratio in pairs)}</div>
  <p style="margin-top:20px;font-size:17px;line-height:1.45">Measured with the WCAG formula. Gold is used for buttons, rules and accents, never for text on white.</p></div>
<div class="card" style="left:1230px;top:842px;width:1080px;height:448px"><h2>Accessible by design</h2>
  <ul class="checks"><li>Skip link and full keyboard access</li><li>Visible focus indicator</li><li>One H1 and ordered headings</li><li>Alternative text on every image</li>
  <li>Labelled form fields and errors</li><li>Text never set inside images</li><li>No autoplay, no flashing motion</li><li>Reduced-motion setting respected</li>
  <li>Unique title and description per page</li><li>Tagged, accessible PDF download</li></ul></div>
<ol class="steps">{"".join('<li><i>0%d</i><h3>%s</h3><p>%s</p></li>' % (i, t, d) for i, (t, d) in enumerate(steps, 1))}</ol>
<p class="note"><span>Phone, email, leadership details, UEI and CAGE are placeholders until you supply them. The logo mark is a placeholder emblem.</span><span>Sesson Strategic Solutions LLC &middot; Website design for Wix</span></p>'''
    (SRC / "09-wix-build.html").write_text(shell("Wix build", css, body, W, H), encoding="utf-8")
    return W, H


# ------------------------------------------------------------------ overview board (second image of the entry)
def detail_board():
    W, H = 1600, 2400
    cols = ORDER[:4]
    colw, gap = 340, 40
    left = (W - 4 * colw - 3 * gap) // 2
    top = 470
    tiles = []
    for i, name in enumerate(cols):
        h = round(META[name]["h"] * colw / 1440)
        x = left + i * (colw + gap)
        tiles.append(f'<div class="lab" style="left:{x}px;top:{top - 34}px"><i>0{i + 1}</i>{TITLES[name][0]}</div>'
                     f'<div class="pg" style="left:{x}px;top:{top}px;height:{h}px"><img src="shots/{name}-680.jpg" width="{colw}" alt=""></div>')
    hs = [round(META[n]["h"] * colw / 1440) for n in cols]
    bottom = top + max(hs)
    # under the shorter pages: the phone views, the capability statement and the three service pages
    x2, x3, x4 = (left + i * (colw + gap) for i in (1, 2, 3))
    y4 = top + hs[3] + 64
    ph_w = 160
    ph_h = round(844 * ph_w / 390)
    phones = "".join(f'<div class="ph" style="left:{x4 + k * (ph_w + 20)}px;top:{y4}px"><img src="shots/{im}.jpg" width="{ph_w}" height="{ph_h}" alt=""></div>'
                     for k, im in enumerate(("m-home", "m-contact")))
    y4b = y4 + ph_h + 24 + 52
    doc_h = bottom - y4b
    doc_w = round(doc_h * 8.5 / 11)
    extras = (f'<div class="lab" style="left:{x4}px;top:{y4 - 34}px"><i>+</i>Mobile, 390 px</div>{phones}'
              f'<div class="lab" style="left:{x4}px;top:{y4b - 34}px"><i>+</i>Capability statement, PDF</div>'
              f'<div class="pg" style="left:{x4}px;top:{y4b}px;width:{doc_w}px;height:{doc_h}px"><img src="../assets/img/capability-statement.jpg" width="{doc_w}" alt=""></div>')
    band_y = bottom + 96
    tw = (W - 2 * left - 2 * gap) // 3
    th = round(tw * 900 / 1440)
    tops = "".join(f'<div class="lab" style="left:{left + k * (tw + gap)}px;top:{band_y - 34}px"><i>0{k + 5}</i>{TITLES[n][0]}</div>'
                   f'<div class="pg" style="left:{left + k * (tw + gap)}px;top:{band_y}px;width:{tw}px;height:{th}px"><img src="shots/{n}-top.jpg" width="{tw}" alt=""></div>'
                   for k, n in enumerate(ORDER[4:]))
    H = band_y + th + 90
    sw = [("#0B1F3A", "Navy", "#fff"), ("#004E92", "Federal Blue", "#fff"), ("#C89B3C", "Gold", "#0B1F3A"), ("#F3F5F7", "Light Gray", "#0B1F3A"), ("#FFFFFF", "White", "#0B1F3A")]
    css = f'''body{{background:#E9EDF2}}
.top{{position:absolute;left:0;right:0;top:0;height:372px;background:#0B1F3A;color:#C9D3E0}}
.top .brand{{position:absolute;left:{left}px;top:58px;color:#fff}}
.top .brand span{{color:#C9D3E0}}
.top .eyebrow{{position:absolute;left:{left}px;top:150px;color:#fff;font-size:12.5px}}
.top h1{{position:absolute;left:{left}px;top:182px;font-size:50px;line-height:1.04;letter-spacing:-.03em;color:#fff;font-weight:700;width:800px}}
.top h1 em{{font-family:"Source Serif 4",Georgia,serif;font-style:italic;font-weight:400;color:#C89B3C;letter-spacing:-.015em}}
.top p.why{{position:absolute;left:{left}px;top:306px;width:800px;font-size:17px;line-height:1.5}}
.spec{{position:absolute;right:{left}px;top:58px;width:500px}}
.sw{{display:grid;grid-template-columns:repeat(5,1fr);height:92px;border:1px solid rgba(255,255,255,.2)}}
.sw div{{padding:10px 10px;font-size:10.5px;font-weight:700;letter-spacing:.04em;display:flex;flex-direction:column;justify-content:flex-end;line-height:1.35}}
.sw span{{font-weight:500;opacity:.85}}
.type{{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:26px;color:#fff}}
.type b{{display:block;font-size:34px;letter-spacing:-.025em;line-height:1}}
.type .serif{{font-size:36px;line-height:1;color:#C89B3C}}
.type small{{display:block;margin-top:10px;font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;font-weight:600;color:#C9D3E0}}
.facts{{display:flex;gap:26px;margin-top:30px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:#fff}}
.facts span{{display:flex;align-items:center;gap:9px}}.facts span::before{{content:"";width:6px;height:6px;background:#C89B3C;transform:rotate(45deg)}}
.lab{{position:absolute;font-size:12.5px;letter-spacing:.16em;text-transform:uppercase;font-weight:700;color:#0B1F3A;display:flex;gap:12px}}
.lab i{{font-style:normal;color:#004E92}}
.pg{{position:absolute;width:{colw}px;overflow:hidden;background:#fff;box-shadow:0 0 0 1px #D3DAE3,0 24px 44px -24px rgba(11,31,58,.38)}}
.pg img{{height:auto}}
.ph{{position:absolute;width:{ph_w}px;height:{ph_h}px;border-radius:20px;overflow:hidden;box-shadow:0 0 0 5px #0B1F3A,0 0 0 6px #2B4468,0 26px 40px -18px rgba(11,31,58,.5)}}
.foot{{position:absolute;left:{left}px;right:{left}px;top:{H - 56}px;display:flex;justify-content:space-between;font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:600;color:#5B6A80}}'''
    body = f'''<div class="top">
  {brand(21)}
  <p class="eyebrow">Website design for Wix &middot; 7 pages &middot; desktop, tablet, mobile</p>
  <h1>One idea on every page: <em>the route to the objective.</em></h1>
  <p class="why">Original 3D imagery replaces stock photography: a planning-table terrain model, Braille for Section 508 and a formation led from the front.</p>
  <div class="spec">
    <div class="sw">{"".join('<div style="background:%s;color:%s">%s<span>%s</span></div>' % (c, fg, n, c) for c, n, fg in sw)}</div>
    <div class="type"><div><b>Public Sans</b><small>Headings and text</small></div><div><span class="serif">Source Serif 4</span><small>Italic accents</small></div></div>
    <div class="facts"><span>WCAG 2.1 AA</span><span>SEO ready</span><span>Editable in Wix</span></div>
  </div>
</div>
{"".join(tiles)}
{extras}
{tops}
<div class="foot"><span>Sesson Strategic Solutions LLC &middot; Mission-Focused. Results-Driven.</span><span>Every page follows at full size</span></div>'''
    (BUILD / "entries" / "entry-1-detail.html").write_text(shell("Sesson Strategic Solutions: website overview", css, body, W, H), encoding="utf-8")
    return W, H


if __name__ == "__main__":
    SRC.mkdir(parents=True, exist_ok=True)
    out = {}
    for k, n in enumerate(ORDER, 1):
        out["%02d-%s" % (k, n)] = page_board(n, k)
    out["08-responsive"] = responsive_board()
    out["09-wix-build"] = wix_board()
    out["detail"] = detail_board()
    (SRC / "sizes.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out))
