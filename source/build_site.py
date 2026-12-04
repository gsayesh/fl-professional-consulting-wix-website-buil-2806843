#!/usr/bin/env python3
"""Sesson Strategic Solutions — static site generator.

The site needs no build step to run: this script only writes the committed HTML, so the header, footer and copy have
one source of truth.      python3 build/source/build_site.py
"""
from site_parts import (AUDIENCES, BUILD, CITY, EMAIL, FONTS, NAME, PDF, PHONE, SUBNAV, TAGLINE, TEL, crumbs, header, ico, marks,
                        page, MARK)

# ------------------------------------------------------------------ content: three practice areas, fifteen services
PRACTICES = [
    dict(
        key="military-training", no="01", name="Military Training", href="military-training.html", img="plan-view.jpg",
        alt="Plan view of a terrain model: contour lines, a planning grid and a gold route marked to the objective",
        cap="Mission planning: the route to the objective",
        card="Leader, staff and unit training built around your mission-essential tasks and delivered by people who have done the job.",
        lead="Leader, staff and unit training designed around your mission-essential tasks and delivered by practitioners who have served in the roles they teach.",
        over_h="Training that holds up on the day it is tested.",
        over=["Readiness is built before the event, not during it. We design and deliver training that mirrors the conditions your people will face: realistic scenarios, clear standards and honest feedback.",
              "Every program is tailored to your organization, aligned with the doctrine and policy that apply to you, and documented so the results can be reported up the chain."],
        who="Military units, Department of Defense organizations, federal agencies and the prime contractors that support them.",
        items=[
            ("Leadership Development", "Programs that grow confident, accountable leaders at every level, from first-line supervisors to senior staff.",
             ["Leader workshops and coaching", "Decision-making under pressure", "Counseling and feedback skills"]),
            ("Mission Planning", "Instruction and facilitated practice in structured planning, so staffs produce clear, executable plans on time.",
             ["Planning process instruction", "Facilitated planning sessions", "Course-of-action development and wargaming"]),
            ("Readiness Training", "Task-focused training that closes the gap between current performance and the required standard.",
             ["Training needs assessment", "Individual and collective task training", "Readiness tracking and reporting"]),
            ("Staff Training", "Building staff sections that communicate, synchronize and support the commander's decisions.",
             ["Staff roles and processes", "Briefing and orders production", "Battle rhythm and information flow"]),
            ("Exercise Development", "Design, control and evaluation of exercises, from tabletop discussions to command post events.",
             ["Scenario and events list design", "Exercise control and observer support", "After-action review and report"]),
            ("Workforce Development", "Structured programs that prepare military and civilian personnel for the roles they hold and the ones ahead.",
             ["Competency mapping", "Career-path training plans", "Transition and upskilling programs"]),
        ],
        outcomes=[("Clear standards", "Every event is tied to defined tasks, conditions and standards."),
                  ("Realistic practice", "Scenarios reflect your mission, your environment and your constraints."),
                  ("Documented results", "After-action reports your leadership can act on."),
                  ("Lasting capability", "Train-the-trainer options keep the standard inside the unit.")],
        title="Military Training | Sesson Strategic Solutions",
        desc="Leadership development, mission planning, readiness and staff training, exercise development and workforce development from a veteran-owned firm.",
    ),
    dict(
        key="section-508-compliance", no="02", name="Section 508 Compliance", href="section-508-compliance.html", img="braille.jpg",
        alt="Braille embossed on dark paper, with the word accessible picked out in gold",
        cap="Braille: the word “accessible” in gold",
        card="Documents, websites and training brought into conformance with Section 508 and WCAG, so every user can reach the information.",
        lead="Remediation, reviews, training and consulting that bring your documents, websites and learning content into conformance with Section 508 and WCAG 2.1 Level AA.",
        over_h="Accessible to everyone it is meant to serve.",
        over=["Section 508 of the Rehabilitation Act requires federal agencies, and the contractors that supply them, to make electronic information accessible to people with disabilities. We help you meet that obligation and show the evidence.",
              "Our work combines automated checks with manual review and assistive-technology testing, and every finding comes with a practical fix your team can apply."],
        who="Federal agencies, prime contractors, state and local government, educational institutions and commercial organizations.",
        items=[
            ("Document Remediation", "PDF, Word, PowerPoint and Excel files tagged, structured and verified so they work with screen readers.",
             ["Tags, reading order and alt text", "Accessible forms and tables", "Conformance report for each file"]),
            ("Compliance Training", "Practical instruction that teaches authors, developers and acquisition staff to build accessibility in from the start.",
             ["Creating accessible documents", "Section 508 for acquisition teams", "Role-based workshops"]),
            ("Website Accessibility Reviews", "Page-by-page evaluation against Section 508 and WCAG 2.1 AA, with prioritized, developer-ready findings.",
             ["Automated and manual testing", "Screen reader and keyboard testing", "Support for your conformance report (VPAT)"]),
            ("Accessibility Consulting", "Policy, process and procurement guidance that makes accessibility a routine part of how you work.",
             ["Program assessment and roadmap", "Procurement language and vendor review", "On-call subject-matter support"]),
        ],
        outcomes=[("Evidence you can file", "Conformance reports and documented test results for every deliverable."),
                  ("Fewer rework cycles", "Problems fixed at the source, not at release."),
                  ("Capable teams", "Staff who can author accessible content on their own."),
                  ("Lower risk", "Less exposure to complaints, findings and procurement delays.")],
        title="Section 508 Compliance | Sesson Strategic Solutions",
        desc="Section 508 document remediation, compliance training, website accessibility reviews and accessibility consulting for agencies and contractors.",
    ),
    dict(
        key="professional-seminars", no="03", name="Professional Seminars", href="professional-seminars.html", img="formation.jpg",
        alt="Game pieces arranged in a wedge formation, with a single gold piece leading at the point",
        cap="Leadership: one standard, set from the front",
        card="Facilitator-led seminars that strengthen how leaders and teams lead, communicate and work together.",
        lead="Facilitator-led seminars that give leaders and teams practical tools they can use the next morning.",
        over_h="Short, focused and built for working professionals.",
        over=["Our seminars are designed for busy organizations: clear objectives, practical exercises and material tailored to your people and your sector.",
              "Sessions run from a half day to multi-day programs, on site or virtually, for groups from a single team to an entire department."],
        who="Government agencies, educational institutions and commercial organizations.",
        items=[
            ("Leadership Development", "Core skills for new and experienced leaders: setting direction, building trust and holding the standard.",
             ["New supervisor seminar", "Leading through change", "Executive roundtables"]),
            ("Team Building", "Structured, purposeful sessions that strengthen trust, roles and collaboration inside and across teams.",
             ["Team charter workshops", "Problem-solving exercises", "Cross-team alignment"]),
            ("Communication", "Clear writing, confident briefing and productive conversations: the skills that move work forward.",
             ["Briefing skills", "Professional writing", "Difficult conversations"]),
            ("Workforce Readiness", "Preparing people for the demands of their roles with the professional skills employers ask for most.",
             ["Professional skills fundamentals", "Time and priority management", "Onboarding programs"]),
            ("Organizational Effectiveness", "Helping leaders align structure, process and people behind the mission.",
             ["Strategic planning sessions", "Process improvement workshops", "After-action review facilitation"]),
        ],
        outcomes=[("Practical tools", "Frameworks participants apply the next working day."),
                  ("Tailored content", "Scenarios drawn from your organization's own work."),
                  ("Engaged participants", "Discussion and exercises, not lecture."),
                  ("Measured follow-through", "Feedback summaries and recommended next steps.")],
        title="Professional Seminars | Sesson Strategic Solutions",
        desc="Professional seminars in leadership development, team building, communication, workforce readiness and organizational effectiveness, on site or virtual.",
    ),
]
STEPS = [("Assess", "We start with your requirement, your people and your constraints, and define what ready looks like."),
         ("Plan", "A written approach with scope, schedule, deliverables and measures you approve before work begins."),
         ("Deliver", "Training, remediation or seminars delivered on site or virtually by experienced practitioners."),
         ("Sustain", "An after-action review, documented results and a plan to keep the standard in place.")]
ARROW, DL = ico("arrow"), ico("download")


def pct(v):
    return ("%.2f" % (v * 100)).rstrip("0").rstrip(".") + "%"


# ------------------------------------------------------------------ home
def hero():
    m = marks("hero", {"start": {"x": .5237, "y": .6717}, "plan": {"x": .6561, "y": .5039}, "train": {"x": .7085, "y": .28},
                       "summit": {"x": .747, "y": .1355}})
    wp = "".join('<span class="wp w%d" style="left:%s;top:%s"><b><i>0%d</i>%s</b></span>'
                 % (i, pct(m[k]["x"]), pct(m[k]["y"]), i, STEPS[i - 1][0]) for i, k in enumerate(("start", "plan", "train"), 1))
    wp += ('<span class="wp right obj" style="left:%s;top:%s"><b><i>04</i>Mission-ready</b></span>'
           % (pct(m["summit"]["x"] + .036), pct(m["summit"]["y"] + .016)))
    return f'''<section class="hero" aria-labelledby="hero-h">
  <div class="hero-media">
    <img src="assets/img/hero-terrain.jpg" width="2880" height="1440" fetchpriority="high"
         alt="A terrain model on a planning table: a gold route climbs past three waypoints to a pennant on the summit">
    <div aria-hidden="true">{wp}</div>
  </div>
  <div class="wrap">
    <div class="hero-copy">
      <p class="eyebrow light">{TAGLINE}</p>
      <h1 id="hero-h">Mission-Ready Training and Compliance Solutions</h1>
      <p class="lead">We prepare leaders, staffs and workforces to perform when it counts, and we make the information they rely on accessible to everyone.</p>
      <div class="hero-actions">
        <a class="btn btn-gold" href="contact.html">Request Consultation {ARROW}</a>
        <a class="btn btn-line" href="{PDF}" download>{DL} Capability Statement</a>
      </div>
    </div>
    <div class="hero-foot"><span>Military Training</span><span>Section 508 Compliance</span><span>Professional Seminars</span></div>
  </div>
</section>
<section class="serve" aria-label="Who we serve">
  <div class="wrap">
    <p class="serve-title">Serving decision-makers in government and industry</p>
    <ul>{"".join("<li>%s%s</li>" % (ico(i), n.replace("Department of Defense", "Dept. of Defense")) for i, n, _ in AUDIENCES)}</ul>
  </div>
</section>'''


def cards():
    out = []
    for p in PRACTICES:
        ticks = "".join("<li>%s</li>" % it[0] for it in p["items"])
        out.append(f'''<article class="card">
      <div class="card-img"><img src="assets/img/{p["img"]}" alt="{p["alt"]}" loading="lazy"><span class="card-no">{p["no"]}</span></div>
      <div class="card-body">
        <h3>{p["name"]}</h3>
        <p>{p["card"]}</p>
        <ul class="ticks">{ticks}</ul>
        <a class="link" href="{p["href"]}">Explore {p["name"]} {ARROW}</a>
      </div>
    </article>''')
    return "\n    ".join(out)


def approach_map():
    m = marks("top", {"start": {"x": .3061, "y": .7694}, "plan": {"x": .5265, "y": .4102}, "train": {"x": .6408, "y": .2143},
                      "summit": {"x": .7114, "y": .1386}})
    k = 2 / (7 / 5)                                   # image is 2:1 and fills the height of a 7:5 frame
    off = .5 - (m["start"]["x"] + m["summit"]["x"]) / 2 * k
    dots = "".join('<span class="dot" style="left:%s;top:%s">%d</span>' % (pct(m[key]["x"] * k + off), pct(m[key]["y"]), i)
                   for i, key in enumerate(("start", "plan", "train", "summit"), 1))
    return (f'<div class="approach-map"><img src="assets/img/plan-view.jpg" style="left:{pct(off)}" loading="lazy" '
            f'alt="Plan view of the terrain model with the route and its four waypoints"><div aria-hidden="true">{dots}</div>'
            f'<span class="map-tag">Plan view &middot; Route to the objective</span></div>')


def cap_section(bg="bg-gray"):
    return f'''<section class="section {bg}" id="capability-statement" aria-labelledby="cap-h">
  <div class="wrap cap">
    <div class="cap-doc">
      <div class="sheet"><img src="assets/img/capability-statement.jpg" width="1224" height="1584" loading="lazy" alt="Preview of the one-page Sesson Strategic Solutions capability statement"></div>
      <span class="cap-tab">Capability Statement &middot; PDF &middot; 1 page</span>
    </div>
    <div class="cap-copy">
      <p class="eyebrow">For contracting officers</p>
      <h2 class="h-lg" id="cap-h">Capability statement</h2>
      <p class="lead">One page with what an evaluator needs to begin market research or open a teaming conversation.</p>
      <ul class="cap-list">
        <li>Core competencies</li><li>Differentiators</li><li>NAICS codes</li><li>UEI and CAGE code</li><li>Past performance</li><li>Points of contact</li>
      </ul>
      <div class="cap-actions">
        <a class="btn btn-navy" href="{PDF}" download>{DL} Download Capability Statement</a>
        <p class="file-meta"><b>PDF, 1 page</b><br>Tagged for Section 508 accessibility</p>
      </div>
    </div>
  </div>
</section>'''


def home():
    standards = [("Trust", "Clear scope, straight answers and work you can put in front of your leadership."),
                 ("Leadership", "Veteran-led, and focused on developing the leaders inside your organization."),
                 ("Readiness", "Training and compliance that hold up on the day they are tested."),
                 ("Professionalism", "Prepared facilitators, clean documentation and deadlines met."),
                 ("Results", "Defined outcomes, measured at close-out and reported in plain language.")]
    body = f'''{hero()}
<section class="section intro" aria-labelledby="intro-h">
  <div class="wrap grid">
    <p class="eyebrow" style="grid-column:1/-1">Who we are</p>
    <h2 class="statement" id="intro-h">A veteran-owned firm that trains people to lead, plan and perform, and makes digital information usable by <em>everyone</em> it is meant to serve.</h2>
    <div class="intro-side">
      <p>{NAME} supports federal, defense, state, education and commercial clients to one standard: ready.</p>
      <a class="link" href="about.html">About Sesson {ARROW}</a>
    </div>
    <div class="facts">
      <div class="fact"><b class="num">3</b><span>practice areas: military training, Section 508 compliance and professional seminars</span></div>
      <div class="fact"><b class="num">15</b><span>services, each scoped to your requirement and your schedule</span></div>
      <div class="fact"><b class="num">7</b><span>sectors served, from federal agencies to commercial organizations</span></div>
      <div class="fact"><b class="num">1</b><span>point of contact, from the first call to the after-action review</span></div>
    </div>
  </div>
</section>
<section class="section bg-gray" aria-labelledby="svc-h">
  <div class="wrap">
    <div class="section-head">
      <div><p class="eyebrow">What we do</p><h2 class="h-lg" id="svc-h">Three practice areas. One standard of delivery.</h2></div>
      <div><p>Every engagement is scoped to your requirement, delivered by practitioners and closed out with a documented review.</p></div>
    </div>
    <div class="cards">
    {cards()}
    </div>
    <div class="cross">
      <a href="services.html#military-training"><span><b>Leadership Development</b><span>Offered as unit training and as an open seminar</span></span>{ARROW}</a>
      <a href="services.html#professional-seminars"><span><b>Workforce Development</b><span>Programs that prepare people for the roles ahead</span></span>{ARROW}</a>
    </div>
  </div>
</section>
<section class="section bg-navy on-navy" aria-labelledby="std-h">
  <div class="wrap">
    <div class="section-head">
      <div><p class="eyebrow">Our standard</p><h2 class="h-lg" id="std-h">Five commitments behind every engagement.</h2></div>
      <div><p>What government and industry clients should expect from a training and compliance partner, and what we hold ourselves to.</p></div>
    </div>
    <div class="standards">
      {"".join('<div class="standard"><i class="num">0%d</i><h3>%s</h3><p>%s</p></div>' % (i, t, d) for i, (t, d) in enumerate(standards, 1))}
    </div>
  </div>
</section>
<section class="section" aria-labelledby="how-h">
  <div class="wrap">
    <div class="section-head">
      <div><p class="eyebrow">How we work</p><h2 class="h-lg" id="how-h">A planned route from requirement to result.</h2></div>
      <div><p>The same four steps guide a single seminar and a year-long training program.</p></div>
    </div>
    <div class="approach">
      {approach_map()}
      <ol class="steps">
        {"".join('<li class="step"><i class="num">%d</i><h3>%s</h3><p>%s</p></li>' % (i, t, d) for i, (t, d) in enumerate(STEPS, 1))}
      </ol>
    </div>
  </div>
</section>
{cap_section()}'''
    ld = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": NAME, "slogan": TAGLINE,
          "description": "Veteran-owned business providing military training, leadership development, Section 508 compliance, workforce development and professional seminars.",
          "telephone": TEL, "email": EMAIL,
          "address": {"@type": "PostalAddress", "addressLocality": "Dallas", "addressRegion": "TX", "addressCountry": "US"},
          "areaServed": "US", "knowsAbout": ["Military training", "Leadership development", "Section 508 compliance", "Workforce development", "Professional seminars"]}
    return page("index.html", "home", "Sesson Strategic Solutions | Mission-Ready Training",
                "Veteran-owned military training, Section 508 compliance, leadership development and professional seminars for government and industry.", body, ld=ld)


# ------------------------------------------------------------------ about
def about():
    expert = [("Military training and readiness", "Leader, staff and collective training built on defined tasks and standards."),
              ("Mission planning and exercises", "Structured planning instruction and exercises from tabletop to command post."),
              ("Leadership development", "Programs for first-line supervisors through senior leaders."),
              ("Section 508 and accessibility", "Remediation, reviews and training to Section 508 and WCAG 2.1 AA."),
              ("Workforce development", "Competency-based programs for military and civilian personnel."),
              ("Seminar design and facilitation", "Objective-driven sessions tailored to each audience.")]
    values = [("Professional", "Prepared, punctual and precise in everything we deliver."),
              ("Mission-Focused", "Your objective sets the plan, the schedule and the measure of success."),
              ("Strategic", "We connect each engagement to the outcome your organization needs."),
              ("Trustworthy", "Straight answers, protected information and commitments kept."),
              ("Dependable", "The same standard on the first day of a contract and the last."),
              ("Results-Driven", "Every engagement ends with documented results you can act on.")]
    aud = "".join("<li>%s<h3>%s</h3><p>%s</p></li>" % (ico(i), n, d) for i, n, d in AUDIENCES)
    body = f'''<section class="page-hero" aria-labelledby="page-h">
  <div class="wrap">
    <div class="page-hero-copy">
      {crumbs(("about.html", "About Us"))}
      <p class="eyebrow">About us</p>
      <h1 id="page-h">Led by veterans. Measured by results.</h1>
      <p class="lead">{NAME} is a veteran-owned business that helps government and commercial organizations train their people, develop their leaders and meet their accessibility obligations.</p>
      <div class="page-hero-actions">
        <a class="btn btn-navy" href="contact.html">Request Consultation {ARROW}</a>
        <a class="btn btn-line-navy" href="{PDF}" download>{DL} Capability Statement</a>
      </div>
    </div>
    <figure class="page-hero-img"><img src="assets/img/formation.jpg" alt="Game pieces in a wedge formation, with a single gold piece leading at the point"><figcaption>Leadership: one standard, set from the front</figcaption></figure>
  </div>
</section>
<section class="section bg-navy on-navy mission" aria-labelledby="mission-h">
  <div class="wrap">
    <h2 class="eyebrow" id="mission-h">Our mission</h2>
    <blockquote>To prepare people and organizations to perform when it counts, and to make the information they depend on accessible to <b>everyone</b>.</blockquote>
    <p class="mission-foot">{TAGLINE}</p>
  </div>
</section>
<section class="section" aria-labelledby="story-h">
  <div class="wrap story">
    <div class="story-head"><p class="eyebrow">Our story</p><h2 class="h-lg" id="story-h">A business built on the habits of service.</h2></div>
    <div class="story-body">
      <p>Sesson Strategic Solutions was founded on a lesson from military service: the organizations that plan in detail, rehearse honestly and learn from every outcome are the ones that are ready when it matters.</p>
      <p>We bring that discipline to every client. Whether the task is preparing a staff for a major exercise, developing first-line leaders or bringing a library of documents into Section 508 conformance, the approach is the same: understand the requirement, plan the work, deliver to standard and review the result.</p>
      <p>As a veteran-owned business we understand the pace, the language and the accountability of public service, and we bring the same rigor to our commercial clients.</p>
      <ul class="habits">
        <li><i class="num">01</i><b>Plan in detail</b>Every engagement starts with a written approach you approve.</li>
        <li><i class="num">02</i><b>Rehearse to standard</b>We train the way the work will actually be done.</li>
        <li><i class="num">03</i><b>Review honestly</b>After-action reviews turn each result into the next improvement.</li>
      </ul>
    </div>
  </div>
</section>
<section class="section bg-gray" aria-labelledby="lead-h">
  <div class="wrap">
    <div class="section-head">
      <div><p class="eyebrow">Leadership and expertise</p><h2 class="h-lg" id="lead-h">Veteran leadership. Practitioner depth.</h2></div>
      <div><p>Our team is led by a military veteran and staffed by practitioners who have done the work they now teach and deliver.</p></div>
    </div>
    <div class="lead-grid">
      <figure class="founder">
        {MARK.replace('fill="#0B1F3A"', 'fill="#12305A"')}
        <blockquote>We hold our work to the standard we were trained to: be prepared, be accountable, and leave every organization better than we found it.</blockquote>
        <footer><b>Founder and Principal Consultant</b>{NAME} &middot; Veteran-Owned Business</footer>
      </figure>
      <ul class="expert">
        {"".join("<li><h3>%s</h3><p>%s</p></li>" % e for e in expert)}
      </ul>
    </div>
  </div>
</section>
<section class="section" aria-labelledby="val-h">
  <div class="wrap">
    <div class="section-head">
      <div><p class="eyebrow">Our values</p><h2 class="h-lg" id="val-h">What clients can count on.</h2></div>
      <div><p>Six values that describe how we work with contracting officers, program managers and the people we train.</p></div>
    </div>
    <ul class="values">
      {"".join('<li><i class="num">0%d</i><h3>%s</h3><p>%s</p></li>' % (i, t, d) for i, (t, d) in enumerate(values, 1))}
    </ul>
  </div>
</section>
<section class="section bg-gray" aria-labelledby="aud-h">
  <div class="wrap">
    <div class="section-head">
      <div><p class="eyebrow">Who we serve</p><h2 class="h-lg" id="aud-h">Built for decision-makers in government and industry.</h2></div>
      <div><p>Seven sectors, one way of working.</p></div>
    </div>
    <ul class="aud">
      {aud}
      <li class="aud-cta on-navy"><h3>Not sure where your requirement fits?</h3><a class="link" href="contact.html">Talk to our team {ARROW}</a></li>
    </ul>
  </div>
</section>'''
    return page("about.html", "about", "About Us | Sesson Strategic Solutions LLC",
                "Sesson Strategic Solutions LLC is a veteran-owned business: our mission, our story, and the leadership and expertise behind our work.", body)


# ------------------------------------------------------------------ services hub
def services():
    blocks = []
    for n, p in enumerate(PRACTICES):
        offer = "".join('<li><i class="num">%02d</i><div><h3>%s</h3><p>%s</p></div></li>' % (i, it[0], it[1]) for i, it in enumerate(p["items"], 1))
        blocks.append(f'''<section class="section{" bg-gray" if n == 1 else ""}" id="{p["key"]}" aria-labelledby="{p["key"]}-h">
  <div class="wrap svc{" flip" if n == 1 else ""}">
    <div class="svc-media"><figure><img src="assets/img/{p["img"]}" alt="{p["alt"]}" loading="lazy"><figcaption>{p["no"]}</figcaption></figure></div>
    <div class="svc-copy">
      <p class="eyebrow">Practice area {p["no"]}</p>
      <h2 class="h-lg" id="{p["key"]}-h">{p["name"]}</h2>
      <p class="lead">{p["card"]}</p>
      <ul class="offer">{offer}</ul>
      <div class="svc-actions">
        <a class="btn btn-navy" href="{p["href"]}">Explore {p["name"]} {ARROW}</a>
        <a class="link" href="contact.html">Request a consultation {ARROW}</a>
      </div>
    </div>
  </div>
</section>''')
    sub = "".join('<li><a href="#%s"><i class="num">%s</i>%s</a></li>' % (p["key"], p["no"], p["name"]) for p in PRACTICES)
    rows = [("On site", "At your installation, agency or office, with materials prepared for your audience."),
            ("Virtual", "Live, instructor-led sessions for distributed teams, recorded when you need them."),
            ("Blended", "Self-paced preparation followed by facilitated practice, in person or online."),
            ("As a prime", "Direct engagements with agencies, institutions and commercial organizations."),
            ("As a subcontractor", "Training and Section 508 support on your team, to your schedule and reporting.")]
    body = f'''<section class="page-hero" aria-labelledby="page-h">
  <div class="wrap">
    <div class="page-hero-copy">
      {crumbs(("services.html", "Services"))}
      <p class="eyebrow">Services</p>
      <h1 id="page-h">Training, compliance and seminars built around your mission.</h1>
      <p class="lead">Three practice areas, fifteen services and one way of working. Choose a starting point below, or tell us the requirement and we will recommend an approach.</p>
      <div class="page-hero-actions">
        <a class="btn btn-navy" href="contact.html">Request Consultation {ARROW}</a>
        <a class="btn btn-line-navy" href="{PDF}" download>{DL} Capability Statement</a>
      </div>
    </div>
    <figure class="page-hero-img"><img src="assets/img/plan-view.jpg" alt="{PRACTICES[0]["alt"]}"><figcaption>Every engagement follows a planned route</figcaption></figure>
  </div>
</section>
<nav class="subnav" aria-label="Practice areas">
  <div class="wrap"><ul>{sub}<li class="end"><a class="btn btn-gold btn-sm" href="contact.html" style="height:46px;border:0">Request Consultation</a></li></ul></div>
</nav>
{"".join(blocks)}
<section class="section bg-gray" aria-labelledby="deliver-h">
  <div class="wrap split">
    <div class="split-head"><p class="eyebrow">How we deliver</p><h2 class="h-lg" id="deliver-h">Where your people are. The way you buy.</h2>
      <p>Flexible delivery and contracting, with one named point of contact throughout.</p></div>
    <div class="split-body"><ul class="rows">{"".join("<li><b>%s</b><span>%s</span></li>" % r for r in rows)}</ul></div>
  </div>
</section>'''
    return page("services.html", "services", "Services | Sesson Strategic Solutions LLC",
                "Military training, Section 508 compliance and professional seminars: fifteen services delivered on site or virtually by a veteran-owned firm.", body)


# ------------------------------------------------------------------ service detail pages
def detail(p):
    others = [o for o in PRACTICES if o is not p]
    items = "".join('<article class="detail"><i class="num">%02d</i><div><h3>%s</h3><p>%s</p><ul>%s</ul></div></article>'
                    % (i, it[0], it[1], "".join("<li>%s</li>" % b for b in it[2])) for i, it in enumerate(p["items"], 1))
    related = "".join(f'<a href="{o["href"]}"><img src="assets/img/{o["img"]}" alt="" loading="lazy"><div><span>Practice area {o["no"]}</span><b>{o["name"]} {ARROW}</b></div></a>'
                      for o in others)
    statement = ""
    if p["key"] == "section-508-compliance":
        statement = f'''<section class="section tight" id="accessibility-statement" aria-labelledby="acc-h">
  <div class="wrap split">
    <div class="split-head"><p class="eyebrow">Accessibility statement</p><h2 class="h-md" id="acc-h">We hold our own website to the standard we deliver.</h2></div>
    <div class="split-body">
      <p class="lead">This website is designed to conform to Section 508 and WCAG 2.1 Level AA: sufficient colour contrast, full keyboard access, descriptive alternative text, labelled form fields and a logical heading structure.</p>
      <p style="margin-top:20px">If any part of it is difficult to use, call <a href="tel:{TEL}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a> and we will provide the information in the format you need.</p>
    </div>
  </div>
</section>'''
    body = f'''<section class="page-hero" aria-labelledby="page-h">
  <div class="wrap">
    <div class="page-hero-copy">
      {crumbs(("services.html", "Services"), (p["href"], p["name"]))}
      <p class="eyebrow">Practice area {p["no"]}</p>
      <h1 id="page-h">{p["name"]}</h1>
      <p class="lead">{p["lead"]}</p>
      <div class="page-hero-actions">
        <a class="btn btn-navy" href="contact.html">Request Consultation {ARROW}</a>
        <a class="btn btn-line-navy" href="{PDF}" download>{DL} Capability Statement</a>
      </div>
    </div>
    <figure class="page-hero-img"><img src="assets/img/{p["img"]}" alt="{p["alt"]}"><figcaption>{p["cap"]}</figcaption></figure>
  </div>
</section>
<section class="section" aria-labelledby="over-h">
  <div class="wrap split">
    <div class="split-head"><p class="eyebrow">Overview</p><h2 class="h-lg" id="over-h">{p["over_h"]}</h2></div>
    <div class="split-body story-body">
      <p>{p["over"][0]}</p>
      <p>{p["over"][1]}</p>
      <ul class="rows" style="margin-top:40px"><li><b>Who it is for</b><span>{p["who"]}</span></li><li><b>How it is delivered</b><span>On site, virtual or blended, as a prime or as a subcontractor.</span></li></ul>
    </div>
  </div>
</section>
<section class="section bg-gray" aria-labelledby="what-h">
  <div class="wrap">
    <div class="section-head">
      <div><p class="eyebrow">Services</p><h2 class="h-lg" id="what-h">What we deliver</h2></div>
      <div><p>Each service can be contracted on its own or combined into a program built for your organization.</p></div>
    </div>
    <div class="detail-list">{items}</div>
  </div>
</section>
<section class="section bg-navy on-navy" aria-labelledby="out-h">
  <div class="wrap split">
    <div class="split-head"><p class="eyebrow">Outcomes</p><h2 class="h-lg" id="out-h">What you can expect.</h2></div>
    <div class="split-body"><ul class="rows">{"".join("<li><b>%s</b><span>%s</span></li>" % o for o in p["outcomes"])}</ul></div>
  </div>
</section>
{statement}
<section class="section{" bg-gray" if statement else ""}" aria-labelledby="rel-h">
  <div class="wrap">
    <div class="section-head" style="margin-bottom:44px"><div><p class="eyebrow">Related services</p><h2 class="h-md" id="rel-h">Other practice areas</h2></div><div></div></div>
    <div class="related">{related}</div>
  </div>
</section>'''
    return page(p["href"], "services", p["title"], p["desc"], body,
                cta_args={"h2": "Ready to scope your %s requirement?" % p["name"].replace("Professional Seminars", "seminar").replace("Military Training", "training").replace("Section 508 Compliance", "Section 508")})


# ------------------------------------------------------------------ contact
def contact():
    opts = "".join("<option>%s</option>" % n for _, n, _ in AUDIENCES)
    interests = [p["name"] for p in PRACTICES] + ["Leadership Development", "Workforce Development", "Teaming or subcontracting"]
    checks = "".join('<label class="check"><input type="checkbox" name="interest" value="%s">%s</label>' % (i, i) for i in interests)
    faq = [("Do you work as a subcontractor or teaming partner?", "Yes. We support prime contractors as a subcontractor or teaming partner, and we work directly with agencies, institutions and commercial clients. Our capability statement has the details an evaluator needs."),
           ("Can training be delivered at our location?", "Yes. We deliver at your installation, agency or office, and we offer live virtual and blended formats for distributed teams."),
           ("Can you meet a Section 508 deadline?", "Tell us the date. We scope reviews and remediation by volume and priority, and stage delivery so your most critical content is ready first."),
           ("Are your own materials accessible?", "Yes. Our training materials, reports and this website are produced to Section 508 and WCAG 2.1 Level AA.")]
    body = f'''<section class="section bg-gray" aria-labelledby="page-h" style="padding-top:72px">
  <div class="wrap contact">
    <div class="contact-info">
      {crumbs(("contact.html", "Contact"))}
      <p class="eyebrow">Contact</p>
      <h1 id="page-h">Request a consultation.</h1>
      <p class="lead">Tell us about your requirement. A senior member of our team will reply within one business day.</p>
      <ul class="channels">
        <li><span class="ico">{ico("phone")}</span><div><span>Phone</span><a href="tel:{TEL}">{PHONE}</a><small>Monday to Friday, 8:00 a.m. to 5:00 p.m. Central</small></div></li>
        <li><span class="ico">{ico("mail")}</span><div><span>Email</span><a href="mailto:{EMAIL}" style="font-size:18px">{EMAIL}</a><small>Enquiries are answered within one business day</small></div></li>
        <li><span class="ico">{ico("pin")}</span><div><span>Office</span><b>{CITY}</b><small>Serving clients nationwide, on site and virtually</small></div></li>
      </ul>
      <div class="cap-card">
        <div><b>Capability statement</b><span>PDF, 1 page. Core competencies, NAICS codes, UEI and CAGE.</span></div>
        <a class="btn btn-gold btn-sm" href="{PDF}" download>{DL} Download</a>
      </div>
    </div>
    <div class="form-card">
      <h2 id="form-h">Enquiry form</h2>
      <p>Fields marked <span aria-hidden="true">*</span><span class="sr">with an asterisk</span> are required.</p>
      <form id="enquiry" novalidate aria-labelledby="form-h">
        <div class="field"><label for="name">Full name <em>*</em></label><input id="name" name="name" type="text" autocomplete="name" required aria-describedby="e-name"><span class="err" id="e-name">Enter your full name.</span></div>
        <div class="field"><label for="org">Organization <em>*</em></label><input id="org" name="organization" type="text" autocomplete="organization" required aria-describedby="e-org"><span class="err" id="e-org">Enter your organization.</span></div>
        <div class="field"><label for="email">Work email <em>*</em></label><input id="email" name="email" type="email" autocomplete="email" placeholder="name@agency.gov" required aria-describedby="e-email"><span class="err" id="e-email">Enter a valid email address.</span></div>
        <div class="field"><label for="tel">Phone</label><input id="tel" name="phone" type="tel" autocomplete="tel"></div>
        <div class="field full"><label for="type">Organization type</label><select id="type" name="type"><option value="">Select one</option>{opts}</select></div>
        <fieldset class="field full"><legend>I am interested in</legend><div class="checks">{checks}</div></fieldset>
        <div class="field full"><label for="msg">How can we help? <em>*</em></label><textarea id="msg" name="message" required aria-describedby="e-msg" placeholder="Your requirement, timeline and number of participants or documents"></textarea><span class="err" id="e-msg">Tell us briefly about your requirement.</span></div>
        <p class="sent" id="sent" role="status" tabindex="-1">Thank you. Your request has been received, and a member of our team will reply within one business day.</p>
        <div class="form-foot">
          <p id="privacy">Your enquiry goes straight to our team inbox. We never share your details.</p>
          <button class="btn btn-gold" type="submit">Request Consultation {ARROW}</button>
        </div>
      </form>
    </div>
  </div>
</section>
<section class="section" aria-labelledby="next-h">
  <div class="wrap">
    <div class="section-head">
      <div><p class="eyebrow">What happens next</p><h2 class="h-lg" id="next-h">Three steps from enquiry to a written approach.</h2></div>
      <div></div>
    </div>
    <ol class="next">
      <li><i class="num">01</i><h3>We confirm</h3><p>You hear from a named point of contact within one business day.</p></li>
      <li><i class="num">02</i><h3>We listen</h3><p>A 30-minute call to understand the requirement, the timeline and the constraints.</p></li>
      <li><i class="num">03</i><h3>We propose</h3><p>A written approach with scope, schedule and pricing. No obligation.</p></li>
    </ol>
  </div>
</section>
<section class="section bg-gray" aria-labelledby="faq-h">
  <div class="wrap split">
    <div class="split-head"><p class="eyebrow">Common questions</p><h2 class="h-lg" id="faq-h">Before you write.</h2></div>
    <div class="faq">{"".join("<details%s><summary>%s</summary><p>%s</p></details>" % (" open" if i == 0 else "", q, a) for i, (q, a) in enumerate(faq))}</div>
  </div>
</section>'''
    return page("contact.html", "contact", "Contact | Request a Consultation | Sesson Strategic Solutions",
                "Request a consultation with Sesson Strategic Solutions LLC. Call, email or send the enquiry form and we will reply within one business day.", body, with_cta=False)


# ------------------------------------------------------------------ entry board: the home page above the fold
def board_hero(home_html):
    css = (BUILD / "assets/css/site.css").read_text()
    top = home_html[home_html.index('<a class="skip"'):home_html.index('<section class="section intro"')]
    top = top.replace('"assets/', '"../assets/').replace('<main id="main">', "")
    out = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Sesson Strategic Solutions — home page, above the fold</title>
{FONTS}
<style>
{css}
html, body {{ width: 1440px; height: 1000px; overflow: hidden; }}
.header {{ position: relative; }}
</style>
</head>
<body>
{top}
</body>
</html>
'''
    (BUILD / "entries").mkdir(exist_ok=True)
    (BUILD / "entries" / "entry-1.html").write_text(out, encoding="utf-8")


if __name__ == "__main__":
    h = home()
    about()
    services()
    for practice in PRACTICES:
        detail(practice)
    contact()
    board_hero(h)
    print("pages written:", ", ".join(sorted(f.name for f in BUILD.glob("*.html"))))
