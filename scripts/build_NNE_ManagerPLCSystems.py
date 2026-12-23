# -*- coding: utf-8 -*-
"""Novo Nordisk Engineering (NNE) — Manager for PLC Systems, req5170: EN letter + CV.

English posting -> English document (en-GB), master/README.md rule1.
One document: motivated letter page1 + CV pages2+,0 tables,0 photos (fair
hiring: no photo), date from `date` (23 December2026). Deadline6 January2027.

User decisions (23.12.2026): (1) EN letter + CV (as Topsoe/NOVENCO — posting
says cover letter "not needed", not forbidden; same precedent as Novonesis #5
where the user instructed the standard format); (2) PLC = honest: SCADA/CTS/
BMS/PDS context, leading work on PLC-controlled installations (master), NO
PLC-programmering, NO DCS anywhere (word excluded from krav/words), IT/OT
bridge = the real AI-department record; (3) pharma = user-confirmed "more than
five years in pharma and biotech" written as fact, named evidence only Novo
Nordisk (documented) — no Bavarian attribution, no invented employers;
(4) leadership = documented envelope:14 direct +12 +5+3 +25 matrix, no line
management of15+ claimed (JD's15-25 answered with the record).

Salutation "Dear Thomas Sichmann," (named contact in posting). Style
(style_guard3/3 vs #493): register "Automation", opening N (Kalundborg),
structure "People, projects, direction" (three H2s).

Banned EN (+NNE): proven, passion/passionate, ambitious (JD uses all three —
never mirror), synergy, proactive, team player, dynamic, dedicated, visionary,
world-class, cutting-edge, go-getter, results-driven, change agent,
self-starter, holistic, enthusiastic. Max2 adjectives (H4), max3 identical
sentence openers (H6 — "I" used x2), em-dash0. No "strong industry network"
claim (not documented). No robotics claim beyond the JD's own department fact.
"""
import os, re, subprocess, sys
from collections import Counter
from docx import Document
from docx.shared import Pt, Cm
from docx.oxml.ns import qn

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "Shahram Ajloo"
JOB_ID = "NNE_ManagerPLCSystems"
DATE = "23 December2026"  # fra `date`, IKKE systempromptens dato
OUT = os.path.join(ROOT, "output", f"Shahram_Ajloo_{JOB_ID}.docx")
JD_DIR = os.path.join(ROOT, "jd")

WORDS = [w.strip() for w in open(os.path.join(JD_DIR, f"{JOB_ID}_words.txt"), encoding="utf-8").read().split("\n") if w.strip()]
KRAV = [k.strip() for k in open(os.path.join(JD_DIR, f"{JOB_ID}_krav.txt"), encoding="utf-8").read().split("\n") if k.strip()]
KULTUR = [k.strip() for k in open(os.path.join(JD_DIR, f"{JOB_ID}_kultur.txt"), encoding="utf-8").read().split("\n") if w.strip()] if False else [k.strip() for k in open(os.path.join(JD_DIR, f"{JOB_ID}_kultur.txt"), encoding="utf-8").read().split("\n") if k.strip()]

os.makedirs(os.path.dirname(OUT), exist_ok=True)

# ═══════════════════════════════════════════════════════════════════════════
# 1. FORBUD (EN + NNE: JD's passion/proven/ambitious spejles ALDRIG)
# ═══════════════════════════════════════════════════════════════════════════
BANNED = ["proven", "passion", "passionate", "ambitious", "synergy",
          "synergies", "proactive", "team player", "dynamic", "dedicated",
          "world-class", "cutting-edge", "visionary", "go-getter",
          "results-driven", "change agent", "self-starter", "holistic",
          "enthusiastic"]

# ═══════════════════════════════════════════════════════════════════════════
# 2. ADRESSE / SUBJECT (navngiven kontakt: Thomas Sichmann, EVP)
# ═══════════════════════════════════════════════════════════════════════════
ADDRESS = ["Novo Nordisk Engineering (NNE)",
           "PLC Systems · Virum / Kalundborg, Denmark"]
EMNE = "Application: Manager for PLC Systems department · req5170"

# ═══════════════════════════════════════════════════════════════════════════
# 3. LETTER (opening N: Kalundborg/sted)
# ═══════════════════════════════════════════════════════════════════════════
OPENING = [
    "I came to know Kalundborg the way engineers do: on site, where "
    "pharmaceutical production runs24/7 and every electrical system behind it "
    "has to work before anyone needs to check. My Novo Nordisk years, between "
    "Kalundborg and Bagsværd, gave me FAT and handover under GMP scrutiny,37 "
    "capital projects running at once, and a multidisciplinary team of25 "
    "specialists kept aligned when the schedule was not. For me, Manager for "
    "PLC Systems is where those pieces belong: leading engineers who deliver "
    "automation into pharmaceutical production inside one department, one "
    "direction and one culture.",
]

SECTIONS = [
    ("People", [
        "The first mandate is people: the department's PLC systems and "
        "robotics services reach pharmaceutical production through a "
        "project-based environment built on close day-to-day collaboration, "
        "and the manager's slice is a motivated, multidisciplinary team of"
        "15–25 delivering that work. My record behind those numbers is "
        "documented:14 in a ventilation project team,12 in a workshop,5 "
        "electricians with3 apprentices, and25 specialists in matrix at Novo "
        "Nordisk. Competence development is what I would bring to the "
        "management team across Denmark and India: I have run apprenticeships "
        "and specialist development for years, and priorities are set with the "
        "team, not handed down. What I offer is simple: I lead by example with "
        "a can-do mindset, and I am committed to continuously developing our "
        "people, because an engaged team is what turns a department's strategy "
        "into delivery.",
    ]),
    ("Projects", [
        "I stay close to the work, and the base shows it: FAT, SAT and "
        "IQ/OQ/PQ under GMP with zero critical deviations at handover, PDS and "
        "control panels, fire detection and voice alarm, and documentation "
        "that survives an audit. My automation background is the one I have "
        "actually worked in: SCADA, CTS, BMS and PDS, high-voltage and "
        "ventilation systems, control panels and their protection, including "
        "leading work on PLC-controlled installations. Programming depth sits "
        "with the specialists I would hire and develop, and my IT/OT bridge is "
        "concrete: I built an AI and data platform practice inside an "
        "engineering company, from process mapping to live use. Stakeholder "
        "work is equally hands-on, and strong communication in collaborative "
        "team efforts is how I have always done it: as an authorized master "
        "electrician with my own company I negotiated with customers, "
        "subcontractors and site management daily, and I would represent the "
        "department with customer representatives the same way: clear, "
        "technical, and without surprises.",
    ]),
    ("Direction", [
        "The third mandate is direction: helping define the department's "
        "strategic direction with the Director of the area and translating it "
        "into execution the business can measure. Digital transformation is "
        "not a slide in my deck: I built an AI department from nothing into a "
        "production practice, with Python and Claude API solutions taken from "
        "process mapping to live use, a documented productivity gain above40 "
        "per cent, and KPI dashboards in Power BI that leadership reads every "
        "month. New ways of working have my attention for the same reason: "
        "lean and Six Sigma in practice with5S, Standard Work, PDCA and DMAIC, "
        "because operational excellence is a habit before it is a target. "
        "NNE's culture of innovation is one I would build on: challenge the "
        "status quo with new initiatives, embrace an agile approach, and keep "
        "adopting emerging technologies where they earn their place.",
    ]),
]

CLOSING = [
    "The role is on-site five days a week in Virum or Kalundborg; I live in "
    "Måløv, and both locations fit my commute, with Kalundborg where I have "
    "worked before. An early conversation before the deadline of6 January2027 "
    "would be welcome, and I look forward to showing how people, projects and "
    "direction become one management practice at NNE.",
]

# ═══════════════════════════════════════════════════════════════════════════
# 4. CV (EN; canonical content from master; why-sentences per posting)
# ═══════════════════════════════════════════════════════════════════════════
PROFILE = [
    "More than five years in pharma and biotech environments, built on my "
    "Novo Nordisk years between Kalundborg and Bagsværd: FAT and handover "
    "under GMP,37 capital projects at once, and multidisciplinary teams up to"
    "25 specialists. Technical base: automation and electrical systems, from "
    "SCADA, CTS, BMS and PDS to control panels and high-voltage work, plus an "
    "AI department built inside an engineering company. Why NNE: this role "
    "puts people, projects and direction in one job, and that is exactly the "
    "management practice I have been building in pieces.",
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
      "Fault diagnosis and repair of industrial electrical and mechanical plants with root cause analysis and corrective action"]),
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
    ("Leadership",
     ["Matrix leadership of25 specialists at Novo Nordisk with one shared plan",
      "Direct leadership of14,12 and5+3 people across projects, workshop and service",
      "Competence development: apprenticeships,1:1s and performance reviews",
      "Cross-functional and cross-cultural collaboration; stakeholder communication with customers"]),
    ("Pharma projects",
     ["37 simultaneous capital projects of DKK2-10 million: progress, economy, risks and resources",
      "FAT/SAT and IQ/OQ/PQ under GMP/FDA/EMA with zero critical deviations at handover",
      "PDS, control panels, UPS, emergency lighting, fire detection and voice alarm",
      "SAP ERP for economy, asset and cost; monthly reporting to leadership and the owner"]),
    ("Automation and systems",
     ["SCADA, CTS, BMS and PDS in day-to-day operation and project work",
      "High-voltage panels, ventilation and cooling systems with ELOHVAC and Ventek-Air",
      "Leading work on PLC-controlled installations; instrumentation and calibration",
      "Fault diagnosis with root cause analysis: five whys, Ishikawa, A3"]),
    ("Digital and data",
     ["AI department built from process mapping to production-ready solutions",
      "Python and Claude API with documented productivity gain above40 per cent",
      "KPI dashboards and Power BI reporting for leadership and operations",
      "Task management and invoicing systems in everyday use"]),
    ("Methods and quality",
     ["Lean and Six Sigma in practice: DMAIC,5S, Standard Work, PDCA",
      "ISO9001-based quality management with project and process audits",
      "Risk assessment, working environment and safety discipline (LOTO, near-miss)",
      "SMED, stand-up meetings and bottleneck analysis for flow"]),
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
para(doc, "Pharma project and department leader · automation, electrical systems and digital transformation",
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

para(doc, "Dear Thomas Sichmann,", size=11, space_after=8)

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
para(doc, "People, projects and direction · pharma automation · master electrician (LV/MV/HV)",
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

print("\n== banned (ordgrænse, EN + NNE) ==")
hits = [b for b in BANNED if re.search(r"(?<![a-z])" + re.escape(b) + r"(?![a-z])", flat)]
print(f"banned hits: {hits}")

print("\n== DCS-udeladelse (stående regel) ==")
print(f"DCS i dokumentet: {flat.count('dcs')} (skal være0)")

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
print(run_gate("style_guard.py", "--register", "Automation",
               "--opening", "N", "--structure", "People, projects, direction").split("\n")[-1])
