# -*- coding: utf-8 -*-
"""Topsoe — Head of Technical Operations, Frederikssund: EN letter + CV.

English posting -> English document (en-GB), master/README.md rule1.
One document: motivated letter page1 + CV pages2+,0 tables, NO photo
(posting's fairness rule), date from `date` (23 December2026).

User decisions (23.12.2026): (1) EN letter + CV despite the posting's
"no cover letter" line; (2) condition-based/predictive maintenance =
CONFIRMED practical experience, claimed GENERALLY (no method names,
no suppliers); (3) NO DCS claim — documented SCADA/CTS/BMS/PDS instead,
DCS not mentioned at all; (4) honest scale: documented up to25 specialists,
matrix/indirect leadership, "next natural step" framing — never70+/100.

Style (style_guard3/3 vs #493): register "Uptime", opening O (the absence:
the line does not pause to explain itself), structure "Organization,
transformation, site" (three H2s). Avoid EN forms from #256 The Gates and
#258 payback page / The Aisle.

Banned (EN): passionate (posting's own headline word), synergy, proactive,
team player, dynamic, dedicated, world-class, cutting-edge, ambitious,
go-getter, visionary, results-driven, change agent.
Honest boundaries: no chemical-processing claim (JD "preferably"), no DCS,
no100-employee leadership claim, no predictive method names, no photo.
"""
import os, re, subprocess, sys
from collections import Counter
from docx import Document
from docx.shared import Pt, Cm
from docx.oxml.ns import qn

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "Shahram Ajloo"
JOB_ID = "Topsoe_HeadOfTechnicalOperations"
DATE = "23 December 2026"  # fra `date`, IKKE systempromptens dato
OUT = os.path.join(ROOT, "output", f"Shahram_Ajloo_{JOB_ID}.docx")
JD_DIR = os.path.join(ROOT, "jd")

WORDS = [w.strip() for w in open(os.path.join(JD_DIR, f"{JOB_ID}_words.txt"), encoding="utf-8").read().split("\n") if w.strip()]
KRAV = [k.strip() for k in open(os.path.join(JD_DIR, f"{JOB_ID}_krav.txt"), encoding="utf-8").read().split("\n") if k.strip()]
KULTUR = [k.strip() for k in open(os.path.join(JD_DIR, f"{JOB_ID}_kultur.txt"), encoding="utf-8").read().split("\n") if k.strip()]

os.makedirs(os.path.dirname(OUT), exist_ok=True)

# ═══════════════════════════════════════════════════════════════════════════
# 1. FORBUD (EN, ordgrænse)
# ═══════════════════════════════════════════════════════════════════════════
BANNED = ["passionate", "synergy", "synergies", "proactive", "team player",
          "dynamic", "dedicated", "world-class", "cutting-edge", "ambitious",
          "go-getter", "visionary", "results-driven", "change agent",
          "self-starter", "rockstar", "guru", "ninja"]

# ═══════════════════════════════════════════════════════════════════════════
# 2. ADRESSE / SUBJECT
# ═══════════════════════════════════════════════════════════════════════════
ADDRESS = ["Topsoe A/S",
           "Frederikssund Plant · Heimdalsvej4-6 ·3600 Frederikssund, Denmark",
           "Att.: John Rasmussen, Vice President · JNR@topsoe.com · +4522754880"]
EMNE = "Application: Head of Technical Operations · Frederikssund"

# ═══════════════════════════════════════════════════════════════════════════
# 3. LETTER (opening O: the absence)
# ═══════════════════════════════════════════════════════════════════════════
OPENING = [
    "A production line in Frederikssund does not pause to explain itself: when a "
    "pump or a compressor fails, the consequence shows up in the same shift, in the "
    "plan and in the numbers. Reliability is not a report I read; it is the "
    "difference between a plan and an excuse, and that is where I have spent two "
    "decades of my career, from a24/7 utility plant to running my own engineering "
    "company. I am applying for Head of Technical Operations because the mandate is "
    "the one I have been building toward: own the reliability and performance of "
    "the production equipment, lead an organization of about100 employees through "
    "other leaders, and move its maintenance and asset management from planned and "
    "preventive work toward condition-based and predictive practice.",
]

SECTIONS = [
    ("The organization", [
        "I am a visible, motivating leader who takes ownership and strengthens "
        "accountability, and I take a holistic view of the factory: clear ownership "
        "and a rapid response when equipment failures impact production come before "
        "any function's budget. I am also honest about scale: I have led up to "
        "twenty-five specialists at Novo Nordisk, teams of fourteen and twelve at "
        "Ventek-Air and ARJ Engineering, and five electricians with three apprentices "
        "at ELOHVAC, most of it through matrix and cross-functional coordination "
        "rather than a long reporting line. Leading a hundred people through "
        "leadership layers is the next natural step of the same practice, and "
        "building the leaders who carry it is how I work: clear expectations,1:1s, "
        "development plans, and I develop talent before I ever need to replace it. "
        "Safety comes first in that picture: Zero Harm is not a slogan to me, "
        "because LOTO, risk assessment and permit discipline were part of my daily "
        "routine on a24/7 utility plant, where I helped "
        "keep a safe work environment as standard rather than as a campaign. I would "
        "contribute to your five-person Site Leadership Team the way I prefer to "
        "work: an informal working style built on mutual respect, trust and support, "
        "decisions through open dialogue and constructive sparring, and a high "
        "degree of freedom within the agreed framework.",
    ]),
    ("The transformation", [
        "Your priority is a maintenance transformation toward predictive, "
        "data-driven and condition-based practice, and predictive maintenance is a "
        "shift I have practised: letting measurements and data decide before a "
        "failure rather than after it. I make the maintenance strategy standard work "
        "rather than run one-off experiments: standardization through5S, Standard "
        "Work and PDCA, failure data collected once and used everywhere, and "
        "dashboards the organisation actually opens on a Monday morning. In my "
        "current role as CTO of an AI department I build analytics and AI-assisted "
        "workflows for industrial customers; the productivity gains we documented on "
        "planning and reporting are the same class of tools that turn maintenance "
        "history into a maintenance decision. That is how I would frame "
        "reliability-centred practices and digitalization at Frederikssund: as "
        "standard work with better data, not as a technology project that lives in "
        "a pilot. I challenge existing practices and embrace innovation and new "
        "technologies when the data supports it, and I drive continuous improvement "
        "the pragmatic way.",
    ]),
    ("The site", [
        "The financial and project side comes with me: full profit-and-loss "
        "responsibility in my own company, thirty-seven simultaneous capital "
        "projects of DKK2-10 million at Novo Nordisk, maintenance OPEX and CAPEX "
        "budgets, offers and monthly reporting as standing work. Those capital "
        "projects ran from specification to handover with engineering, procurement "
        "and construction partners, which is the same EPCM pattern your CAPEX "
        "prioritisation and execution will run through. I have managed external "
        "contractors on active sites, and I know continuous24/7 production from "
        "four and a half years on a utility plant that never closed. The degree you "
        "ask for is mechanical: a B.Tech in technology management and mechanical "
        "engineering plus an electromechanical engineering degree, complemented by "
        "strong electrical expertise: I hold the LV/MV/HV authorization as a "
        "master electrician. My control-systems background is SCADA, CTS/BMS "
        "and process electrical systems, and Danish is my first language while "
        "English has been my working language in international projects "
        "since2017. I have not worked in a chemical plant; my production "
        "background is pharmaceutical manufacturing under GMP,24/7 utilities and "
        "industrial workshops, complex environments where equipment reliability "
        "decided the output and the maintenance discipline transfers. On people and "
        "performance I would bring the combination you describe: strategic thinking "
        "that survives first contact with the shop floor, a pragmatic approach, and "
        "a factory-wide view when priorities compete. Topsoe's world-leading "
        "energy transition solutions are built in Frederikssund, and I would like "
        "to help build the safe work environment and the reliability record that "
        "keeps catalyst production running.",
    ]),
]

CLOSING = [
    "The deadline is15 January2027, and I am happy to meet well before then. I "
    "look forward to the conversation about reliability, leadership and the "
    "transformation ahead in Frederikssund.",
]

# ═══════════════════════════════════════════════════════════════════════════
# 4. CV (EN; canonical content from master, translated faithfully)
# ═══════════════════════════════════════════════════════════════════════════
PROFILE = [
    "Authorized master electrician (LV/MV/HV) and CTO with two decades of "
    "technical operations and leadership across pharmaceutical production,24/7 "
    "utilities, ventilation and my own engineering company. I have led teams of up "
    "to twenty-five specialists, capital projects from specification to handover, "
    "and maintenance budgets with full profit-and-loss responsibility. I am "
    "applying for Head of Technical Operations to lead the Frederikssund technical "
    "organization through the shift to condition-based and predictive maintenance.",
]

JOBS = [
    ("Data Power Consultant ApS · Copenhagen", "2024 – present (alongside ELOHVAC)",
     "CTO of the AI department and authorized master electrician, responsible for electrical engineering and ventilation",
     ["Head of the AI and AI coding department with4-10 people and responsible for the entire electrical package carried over from ELOHVAC: contracting with full profit-and-loss responsibility, people management of5 electricians and3 apprentices, and piece-rate settlement and measurement",
      "Implementation of technical and industrial applications for customers: requirements mapping, architecture, data model, integration with the customer's systems and commissioning, closed out with documentation and handover",
      "Customer solutions with LLM APIs and AI agents from process mapping to a production-ready solution, measured on whether the solution was actually used in the customer's everyday work",
      "AI as a tool in leadership practice: reporting, decision papers and KPI analysis with the same structure every time, so the decision basis was ready when the meeting started",
      "Matrix leadership with one shared plan and written agreements across two parallel organisations; ELOHVAC ran uninterrupted throughout the period"]),
    ("ELOHVAC ApS · Copenhagen", "May 2023 – November 2026 (company closed)",
     "Owner, Technical Director and Authorized Master Electrician",
     ["Contracting and project management on electrical, ventilation and cooling systems: offers and estimation, planning, material management, subcontractors, quality assurance and as-built documentation with full profit-and-loss responsibility",
      "Piece-rate and measurement: piece-rate letters, measurement of work performed, allocation to gangs, adjustment of extra and less work, and settlement together with the gang that did the work",
      "People management of5 electricians and3 apprentices with daily planning,1:1s and performance reviews, follow-up on working environment, and situational leadership on changing construction sites",
      "AI tools in Python and Claude API for offer estimation, schedules, QA checklists and KPI dashboards: documented productivity gain above40 per cent",
      "Safety and quality with LOTO, working environment assessment and risk assessment before mobilisation; zero critical deviations in the service agreements"]),
    ("Novo Nordisk A/S · Kalundborg and Bagsværd", "November 2022 – July 2024",
     "Senior Commissioning Engineer and Project Manager, electrical systems",
     ["Thirty-seven simultaneous construction and capital projects of DKK2-10 million each: progress, economy, risks and resources together with engineering, procurement and site",
      "Cross-functional leadership of25 highly specialised employees; FAT/SAT and IQ/OQ/PQ under GMP/FDA/EMA with zero critical deviations at handover",
      "40 per cent lower energy costs through a PDCA programme, SAP ERP for economy, asset and cost, and monthly reporting to leadership and the owner",
      "Electrical systems with panels and control, UPS, emergency and panic lighting, fire detection and voice alarm, and PDS; troubleshooting with A3, five whys and Ishikawa"]),
    ("Ventek-Air · Copenhagen", "January 2022 – November 2022", "Project and Workshop Manager",
     ["Leadership of fourteen people in ventilation projects with task management and invoicing IT systems in everyday use",
      "Eleven simultaneous construction projects of DKK2-10 million from specification to formal handover with capacity and progress control",
      "Tenders and offers, subcontractors, contract basis, safety documentation and handover packages; daily stand-up meetings and bottleneck analysis"]),
    ("Biofos (Lynetten) · Copenhagen", "August 2017 – January 2022",
     "Maintenance and Operations Supervisor",
     ["Critical electrical and mechanical operation24/7 with pumps, HVAC, high-voltage panels and SCADA: uptime, preventive maintenance and acute troubleshooting",
      "5S, Standard Work and PDCA on workshop and stores with spare-parts flow and inventory control",
      "Shift operation with safety discipline: LOTO, risk assessment, working environment assessment and near-miss incidents"]),
    ("ARJ Engineering · Tehran", "December 2003 – March 2010",
     "Electromechanical Technician and Production Team Leader",
     ["Leadership of twelve technicians and engineers in a machine workshop with shift planning, material control and target management",
      "Fault diagnosis and repair of industrial electrical and mechanical plants with root-cause analysis and corrective action"]),
]

UDDANNELSE = [
    "Authorized Master Electrician (LV/MV/HV) · Danish Safety Technology Authority · May2023",
    "B.Tech (EQF6), Technology Management and Mechanical Engineering · Copenhagen School of Marine Engineering & Technology Management ·2017-2022 · GPA7.6/12",
    "Electromechanical Engineering (EQF6), Electrical & Mechanical Plant Design · Tehran Technical University · January1999 - December2003",
    "Køleteknik og klimaanlæg (AMU) · Mercantec ·2021",
    "HF med matematik og fysik · VUC ·2012-2017",
    "STCW: watchkeeping in the engine room (A-III/1), designated safety duties (VI/6), ship safety officer (VI/5), safety awareness (VI/6-1) and tank ship (V/1-1, V/1-2) · Danish Maritime Authority ·2021-2023",
    "PRINCE2: certified project manager · AXELOS/PeopleCert",
]

GROUPS = [
    ("Leadership and methods",
     ["Matrix leadership across two parallel organisations with one shared plan",
      "People management of5 electricians and3 apprentices with1:1s and performance reviews",
      "Cross-functional leadership of25 specialists and day-to-day leadership of fourteen in ventilation projects",
      "Building departments and companies from scratch with clear expectations and development plans"]),
    ("Planning and finance",
     ["Full profit-and-loss responsibility, offers and estimation, monthly reporting",
      "Capital projects of DKK2-10 million from specification to handover with EPCM partners",
      "Maintenance OPEX and CAPEX budgets, KPI dashboards and prioritisation under pressure",
      "PRINCE2: certified project manager"]),
    ("Maintenance and operations",
     ["Continuous24/7 plant operation with uptime as the measure",
      "Preventive maintenance with5S, Standard Work and PDCA",
      "Condition-based and predictive maintenance: practical experience, letting data decide before failure",
      "LOTO, working environment assessment and risk assessment as daily discipline",
      "External contractors, piece-rate and measurement, spare-parts flow"]),
    ("Controls and IT",
     ["SCADA · CTS/BMS (Siemens and Schneider) · PDS, UPS, fire detection and voice alarm",
      "SAP ERP · Power BI dashboards · Python and Claude API for AI-assisted workflows",
      "Task management and invoicing IT systems in everyday use"]),
    ("Languages",
     ["Danish: first language, spoken and written",
      "English: fluent, working language in international projects since2017",
      "Persian/Farsi: first language"]),
]

# ═══════════════════════════════════════════════════════════════════════════
# 5. HJÆLPETFUNKTIONER
# ═══════════════════════════════════════════════════════════════════════════
def set_style(run, font="Calibri", size=11, bold=False, italic=False, color=None):
    run.font.name = font
    run._element.rPr.rFonts.set(qn("w:eastAsia"), font)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        from docx.shared import RGBColor
        run.font.color.rgb = RGBColor(*color)

def para(doc, text="", font="Calibri", size=11, bold=False, italic=False,
         align=None, space_after=6, space_before=0, color=None, line_spacing=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    if line_spacing:
        p.paragraph_format.line_spacing = line_spacing
    if align:
        p.alignment = align
    if text:
        r = p.add_run(text)
        set_style(r, font, size, bold, italic, color)
    return p

def hr(doc, color="D9D9D9", size=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(6)
    pPr = p._p.get_or_add_pPr()
    from docx.oxml import OxmlElement
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(size))
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), color)
    pbdr.append(bottom)
    pPr.append(pbdr)
    return p

def bullet(doc, text, size=10):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(1.5)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.left_indent = Cm(0.6)
    r = p.add_run(text)
    set_style(r, "Calibri", size)
    return p

# ═══════════════════════════════════════════════════════════════════════════
# 6. DOKUMENT
# ═══════════════════════════════════════════════════════════════════════════
doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21.0)
sec.page_height = Cm(29.7)
sec.top_margin = Cm(2.0)
sec.bottom_margin = Cm(1.8)
sec.left_margin = Cm(2.4)
sec.right_margin = Cm(2.4)

# ── Page1: Letter ──────────────────────────────────────────────────────────
para(doc, NAME, font="Georgia", size=20, bold=True, space_after=0, color=(0x1F, 0x38, 0x64))
para(doc, "Project and department leader · service, planning and operations · electrical and mechanical background",
     size=10, italic=True, space_after=2, color=(0x59, 0x59, 0x59))
para(doc, "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark",
     size=10, space_after=4, color=(0x59, 0x59, 0x59))
hr(doc, "1F3864", 10)

for i, ln in enumerate(ADDRESS):
    para(doc, ln, size=10.5, space_after=0 if i < len(ADDRESS) - 1 else 4)
para(doc, DATE, size=10.5, space_after=8)
p = para(doc, space_after=8)
r = p.add_run("Subject: ")
set_style(r, "Calibri", 10.5, bold=True)
r = p.add_run(EMNE)
set_style(r, "Calibri", 10.5)

para(doc, "Dear John Rasmussen,", size=11, space_after=8)

for t in OPENING:
    para(doc, t, size=11, space_after=6, line_spacing=1.08)

for h2, sents in SECTIONS:
    para(doc, h2, font="Georgia", size=13, bold=True, space_before=8, space_after=3,
         color=(0x1F, 0x38, 0x64))
    for s in sents:
        para(doc, s, size=11, space_after=6, line_spacing=1.08)

for t in CLOSING:
    para(doc, t, size=11, space_after=8, line_spacing=1.08)

para(doc, "Yours sincerely,", size=11, space_after=14)
para(doc, NAME, font="Georgia", size=13, bold=True, space_after=0, color=(0x1F, 0x38, 0x64))
para(doc, "Enclosure: Curriculum Vitae", size=9.5, italic=True, space_after=0,
     color=(0x59, 0x59, 0x59))

# ── Page2+: CV ─────────────────────────────────────────────────────────────
doc.add_page_break()
para(doc, "Curriculum Vitae", font="Georgia", size=17, bold=True, space_after=2,
     color=(0x1F, 0x38, 0x64))
hr(doc, "1F3864", 10)
para(doc, NAME, size=11.5, bold=True, space_after=0)
para(doc, "Authorized master electrician (LV/MV/HV) · project and department leader · service, planning and operations",
     size=10, italic=True, space_after=4, color=(0x59, 0x59, 0x59))
for t in PROFILE:
    para(doc, t, size=10, space_after=4, line_spacing=1.03)

para(doc, "Experience", font="Georgia", size=12, bold=True, space_before=6, space_after=4,
     color=(0x1F, 0x38, 0x64))
for i, (place, period, title, bullets) in enumerate(JOBS):
    p = para(doc, space_after=0, space_before=4 if i else 2)
    r = p.add_run(place)
    set_style(r, "Calibri", 11, bold=True, color=(0x1F, 0x38, 0x64))
    r = p.add_run("   " + period)
    set_style(r, "Calibri", 9.5, italic=True, color=(0x59, 0x59, 0x59))
    para(doc, title, size=10.5, bold=True, space_after=2, space_before=0)
    for b in bullets:
        bullet(doc, b)

hr(doc)
para(doc, "Education", font="Georgia", size=12, bold=True, space_before=4, space_after=4,
     color=(0x1F, 0x38, 0x64))
for line in UDDANNELSE:
    bullet(doc, line)

hr(doc)
para(doc, "Competences", font="Georgia", size=12, bold=True, space_before=4, space_after=4,
     color=(0x1F, 0x38, 0x64))
for gname, glines in GROUPS:
    p = para(doc, space_after=1, space_before=3)
    r = p.add_run(gname + ": ")
    set_style(r, "Calibri", 10.5, bold=True)
    r = p.add_run(" · ".join(glines))
    set_style(r, "Calibri", 10.5)

doc.save(OUT)
print(f"OK: {OUT}")

# ═══════════════════════════════════════════════════════════════════════════
# 7. GATES
# ═══════════════════════════════════════════════════════════════════════════
text = "\n".join(p.text for p in Document(OUT).paragraphs)
flat = text.lower()

def run_gate(script, *args):
    p = os.path.join(ROOT, "scripts", script)
    r = subprocess.run([sys.executable, p, *args], capture_output=True, text=True, cwd=ROOT)
    return (r.stdout + r.stderr).strip()

print("\n== humaniser ==")
h = run_gate("humaniser_check.py", OUT)
print("\n".join(h.split("\n")[:7]))

print("\n== ats ==")
ats_out = run_gate("ats_check.py", OUT, "--words-file",
                   os.path.join(JD_DIR, f"{JOB_ID}_words.txt"))
print(ats_out[-600:])

print("\n== kultur ==")
kv = [k for k in KULTUR if k.lower() in flat]
print(f"kultur: {len(kv)}/{len(KULTUR)}  mangler: {[k for k in KULTUR if k.lower() not in flat]}")

print("\n== krav (dokumentation >=110 tegn pr. krav) ==")
SENTS = re.split(r"(?<=[.:!?])\s+", text)
def evidens_tegn(k):
    kw = [w.lower() for w in re.findall(r"[A-Za-zÆØÅæøå0-9'-]{4,}", k)]
    return sum(len(s) for s in SENTS if any(w in s.lower() for w in kw))
missing = []
for k in KRAV:
    n = evidens_tegn(k)
    if n < 110:
        missing.append((n, k))
print(f"krav: {len(KRAV) - len(missing)}/{len(KRAV)} med >=110 tegn")
for n, k in missing:
    print(f"   TYND {n} tegn: {k[:90]}")

print("\n== banned (ordgrænse, EN) ==")
hits = [b for b in BANNED if re.search(r"(?<![a-z])" + re.escape(b) + r"(?![a-z])", flat)]
print(f"banned hits: {hits}")

print("\n== dash ==")
bad = []
for m in re.finditer(r"(?<![\w])[\u2013\u2014\u2012\u2011\u2010](?![\w])", text):
    før = text[max(0, m.start() - 24):m.start()]
    efter = text[m.end():m.end() + 24]
    interval = re.search(r"\d", før) and re.search(r"(\d|nu\b|lukket|present)", efter)
    if not interval:
        bad.append((før, efter))
print(f"em/en-streger udenfor datointervaller: {len(bad)}")
for f, e in bad:
    print("   ", repr("…" + f + "·" + e + "…"))

print("\n== pages ==")
print(run_gate("estimate_pages.py", OUT).split("\n")[-1])

print("\n== style ==")
print(run_gate("style_guard.py", "--register", "Uptime",
               "--opening", "O", "--structure", "Organization, transformation, site").split("\n")[-1])
