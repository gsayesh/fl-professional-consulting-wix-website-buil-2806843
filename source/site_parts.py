"""Shared pieces of the Sesson site: contact data, icons, logo, header, footer, page shell."""
import json
from pathlib import Path

BUILD = Path(__file__).resolve().parents[1]
SRC = Path(__file__).resolve().parent

NAME = "Sesson Strategic Solutions LLC"
TAGLINE = "Mission-Focused. Results-Driven."
PHONE, TEL = "(214) 555-0142", "+12145550142"          # placeholder until the client supplies the business line
EMAIL = "info@sessonstrategicsolutions.com"            # placeholder until the client supplies the business inbox
CITY = "Dallas, Texas"
PDF = "assets/docs/Sesson-Strategic-Solutions-Capability-Statement.pdf"
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;500;600;700;800'
         '&amp;family=Source+Serif+4:ital,opsz,wght@1,8..60,400&amp;display=swap" rel="stylesheet">')

ICONS = {
    "arrow": '<path d="M4 12h15M13 6l6 6-6 6"/>',
    "download": '<path d="M12 4v11M7 11l5 5 5-5M5 20h14"/>',
    "phone": '<path d="M6.6 3.5h2.9l1.5 4.1-2 1.5a12.4 12.4 0 0 0 5.9 5.9l1.5-2 4.1 1.5v2.9a2 2 0 0 1-2.1 2A16.2 16.2 0 0 1 4.6 5.6a2 2 0 0 1 2-2.1z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="m3.6 6.6 8.4 6.4 8.4-6.4"/>',
    "menu": '<path d="M3 6.5h18M3 12h18M3 17.5h18"/>',
    "pin": '<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    "federal": '<path d="M3 9.5 12 4l9 5.5M4.5 20h15M6 10v7.5M10 10v7.5M14 10v7.5M18 10v7.5"/>',
    "defense": '<path d="M12 3.5 5 6v5.5c0 4.3 2.9 7.6 7 9 4.1-1.4 7-4.7 7-9V6l-7-2.5z"/><path d="m9 12 2.2 2.2L15.2 10"/>',
    "units": '<circle cx="9" cy="8" r="3"/><path d="M3.5 19.5c.4-3.2 2.6-5 5.5-5s5.1 1.8 5.5 5M16 5.2a3 3 0 0 1 0 5.6M17.5 14.7c1.7.6 2.7 2.2 3 4.8"/>',
    "prime": '<path d="M12 4 3.5 8.5 12 13l8.5-4.5L12 4zM3.5 12.5 12 17l8.5-4.5M3.5 16.5 12 21l8.5-4.5"/>',
    "state": '<path d="M4 6.5 9 4.5l6 2 5-2v13l-5 2-6-2-5 2v-13zM9 4.5v13M15 6.5v13"/>',
    "education": '<path d="M2.5 9.5 12 5l9.5 4.5L12 14 2.5 9.5z"/><path d="M6.5 11.6v4.2c1.6 1.4 3.4 2.1 5.5 2.1s3.9-.7 5.5-2.1v-4.2M21.5 9.5v5"/>',
    "commercial": '<rect x="3.5" y="7.5" width="17" height="12" rx="1.5"/><path d="M9 7.5v-2a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2M3.5 12.5h17"/>',
    "onsite": '<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "virtual": '<rect x="3" y="4.5" width="18" height="12" rx="1.5"/><path d="M8.5 20h7M12 16.5V20"/>',
    "blended": '<circle cx="7.5" cy="12" r="3.5"/><circle cx="16.5" cy="12" r="3.5"/><path d="M11 12h2"/>',
}


def ico(name):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true" focusable="false">' + ICONS[name] + '</svg>')


CHEV = ('<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" '
        'stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M2 4.2 6 8l4-3.8"/></svg>')

# Placeholder emblem (the client has no logo yet): a gold S-shaped route climbing through contour rings to its objective.
MARK = ('<svg class="mark" viewBox="0 0 48 48" aria-hidden="true" focusable="false"><rect width="48" height="48" rx="5" fill="#0B1F3A"/>'
        '<circle cx="24" cy="24" r="17.5" fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="1.2"/>'
        '<circle cx="24" cy="24" r="11" fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="1.2"/>'
        '<path d="M13.5 36C26 36 30.5 30.5 24 24S21.5 12 33 12" fill="none" stroke="#C89B3C" stroke-width="3.4" stroke-linecap="round"/>'
        '<circle cx="34.5" cy="12" r="3" fill="#fff"/></svg>')
MARK_LIGHT = MARK.replace('fill="#0B1F3A"', 'fill="#12305A"')
FAVICON = ("data:image/svg+xml," + MARK.replace(' class="mark"', ' xmlns="http://www.w3.org/2000/svg"').replace(' aria-hidden="true" focusable="false"', '')
           .replace("#", "%23").replace("<", "%3C").replace(">", "%3E").replace('"', "'"))

AUDIENCES = [
    ("federal", "Federal Government Agencies", "Training and accessibility support aligned with federal policy and reporting."),
    ("defense", "Department of Defense Organizations", "Leader, staff and readiness programs for commands and directorates."),
    ("units", "Military Units", "Mission planning, staff training and exercises built on your essential tasks."),
    ("prime", "Prime Contractors", "A dependable subcontractor and teaming partner for training and Section 508 work."),
    ("state", "State and Local Government", "Workforce programs and accessible public information for agencies and municipalities."),
    ("education", "Educational Institutions", "Accessible course content and professional development for faculty and staff."),
    ("commercial", "Commercial Organizations", "Leadership seminars and accessibility programs for teams of every size."),
]

SUBNAV = [
    ("military-training.html", "Military Training", "Leader, staff and unit readiness"),
    ("section-508-compliance.html", "Section 508 Compliance", "Accessible documents, websites and training"),
    ("professional-seminars.html", "Professional Seminars", "Leadership, teams and communication"),
]


def brand(href="index.html"):
    return ('<a class="brand" href="%s" aria-label="Sesson Strategic Solutions, home">%s<span><span class="brand-name">SESSON</span>'
            '<span class="brand-sub">Strategic Solutions</span></span></a>' % (href, MARK))


def header(cur):
    def item(href, label, key):
        return '<li><a href="%s"%s>%s</a></li>' % (href, ' aria-current="page"' if cur == key else "", label)

    sub = "".join('<a href="%s">%s<span>%s</span></a>' % s for s in SUBNAV)
    return f'''<a class="skip" href="#main">Skip to main content</a>
<div class="util">
  <div class="wrap">
    <div class="util-left"><b>Veteran-Owned Business</b><i></i><span class="long">{TAGLINE}</span></div>
    <div class="util-right">
      <a href="tel:{TEL}">{ico("phone")}<span class="t">{PHONE}</span><span class="sr"> (call us)</span></a>
      <a class="mail" href="mailto:{EMAIL}">{ico("mail")}<span>{EMAIL}</span></a>
    </div>
  </div>
</div>
<header class="header">
  <div class="wrap">
    {brand()}
    <button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav">{ico("menu")}</button>
    <nav class="nav" id="nav" aria-label="Primary">
      <ul>
        {item("index.html", "Home", "home")}
        {item("about.html", "About", "about")}
        <li class="has-sub"><a href="services.html"{' aria-current="page"' if cur == "services" else ""}>Services {CHEV}</a>
          <div class="sub">{sub}</div>
        </li>
        {item("contact.html", "Contact", "contact")}
        <li class="m-cta"><a class="btn btn-gold" href="contact.html">Request Consultation</a></li>
      </ul>
    </nav>
    <div class="header-cta">
      <a class="cap-link" href="{PDF}" download>{ico("download")}Capability Statement</a>
      <a class="btn btn-gold btn-sm" href="contact.html">Request Consultation</a>
    </div>
  </div>
</header>'''


def cta(h2="Tell us the requirement. We will plan the route.",
        p="Start with a 30-minute consultation with a senior member of our team. No obligation, and a written approach if you want one."):
    return f'''<section class="cta on-navy" aria-labelledby="cta-h">
  <div class="cta-media"><img src="assets/img/summit.jpg" alt="" width="2400" height="1200" loading="lazy"></div>
  <div class="wrap">
    <p class="eyebrow">Start the conversation</p>
    <h2 class="h-lg" id="cta-h">{h2}</h2>
    <p>{p}</p>
    <div class="cta-actions">
      <a class="btn btn-gold" href="contact.html">Request Consultation {ico("arrow")}</a>
      <div class="cta-contact">
        <a href="tel:{TEL}">{ico("phone")}{PHONE}</a>
        <a href="mailto:{EMAIL}">{ico("mail")}{EMAIL}</a>
      </div>
    </div>
  </div>
</section>'''


def footer():
    svc = "".join('<li><a href="%s">%s</a></li>' % (h, n) for h, n, _ in SUBNAV)
    return f'''<footer class="footer">
  <div class="wrap">
    <div class="top">
      <div>
        {brand().replace(MARK, MARK_LIGHT)}
        <p>Veteran-owned training, compliance and professional development for government and industry.</p>
        <span class="vob"><i></i>Veteran-Owned Business</span>
      </div>
      <div>
        <h3>Company</h3>
        <ul>
          <li><a href="index.html">Home</a></li>
          <li><a href="about.html">About Us</a></li>
          <li><a href="services.html">Services</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>
      <div>
        <h3>Services</h3>
        <ul>{svc}
          <li><a href="{PDF}" download>Capability Statement (PDF)</a></li>
        </ul>
      </div>
      <div>
        <h3>Contact</h3>
        <ul>
          <li><a href="tel:{TEL}">{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>{CITY}<br>Serving clients nationwide</li>
        </ul>
      </div>
    </div>
    <div class="bottom">
      <span>&copy; 2026 {NAME}. All rights reserved.</span>
      <ul>
        <li><a href="section-508-compliance.html#accessibility-statement">Accessibility Statement</a></li>
        <li><a href="contact.html#privacy">Privacy</a></li>
        <li><a href="{PDF}" download>Capability Statement</a></li>
      </ul>
    </div>
  </div>
</footer>'''


def crumbs(*trail):
    out = ['<li><a href="index.html">Home</a></li>']
    for href, label in trail[:-1]:
        out.append('<li><a href="%s">%s</a></li>' % (href, label))
    out.append('<li aria-current="page">%s</li>' % trail[-1][1])
    return '<nav aria-label="Breadcrumb"><ol class="crumbs">%s</ol></nav>' % "".join(out)


def page(fname, cur, title, desc, body, with_cta=True, cta_args=None, ld=None):
    """Write one page. `title` and `desc` are the on-page SEO settings that go into Wix (SEO basics) one for one."""
    assert len(title) <= 62, (fname, len(title))
    assert 110 <= len(desc) <= 160, (fname, len(desc))
    ld_tag = '\n<script type="application/ld+json">%s</script>' % json.dumps(ld, separators=(",", ":")) if ld else ""
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Sesson Strategic Solutions">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/img/og.jpg">
<meta name="theme-color" content="#0B1F3A">
<link rel="icon" href="{FAVICON}">
{FONTS}
<link rel="stylesheet" href="assets/css/site.css">{ld_tag}
</head>
<body>
{header(cur)}
<main id="main">
{body}
{cta(**(cta_args or {})) if with_cta else ""}
</main>
{footer()}
<script src="assets/js/site.js" defer></script>
</body>
</html>
'''
    (BUILD / fname).write_text(html, encoding="utf-8")
    return html


def marks(name, fallback):
    f = SRC / "3d" / ("marks-%s.json" % name)
    return json.loads(f.read_text()) if f.exists() else fallback
