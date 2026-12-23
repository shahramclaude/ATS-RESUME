# -*- coding: utf-8 -*-
"""NOVENCO Building & Industry — Quality Control Lead, Næstved: EN letter + CV.

English posting -> English document (en-GB), master/README.md rule1.
One document: motivated letter page1 + CV pages2+,0 tables,0 photos,
date from `date` (23 December2026). NOVENCO rules (master, #377/#379):
salutation "Dear Hiring Team," (no contact name in posting); 'proven' =
BANNED even as JD-citation; no adjective stacks even in JD quotes; no
'the opportunity to' opener; Næstved = commute_ok (stated practically in
the closing); international/cross-cultural leadership = REEL (no portfolio
claims); avoid prior NOVENCO forms BT (governance over heroics) and BV
(product life after launch).

User decisions (23.12.2026): (1) EN letter + CV (as Topsoe); (2) ISO9001 =
YES (user + master line112: audits + ISO9001-based QMS written confidently);
(3) Næstved = daily commute OK; (4) developing/standardising QC = YES,
grounded generally in ITP/inspection and test plans + calibration (NOV,
05.12), project and process audits (master) and5S/Standard Work/PDCA
standardisation — no numbers, employers or periods.

Style (style_guard3/3 vs #493): register "Traceability", opening M (the day
a life-safety fan does not deliver), structure "Incoming, in-process, final"
(three H2s). Banned EN (+NOVENCO): proven, enthusiastic, passionate,
synergy, proactive, team player, dynamic, dedicated, world-class,
cutting-edge, ambitious, go-getter, visionary, results-driven, change agent.
Honest boundaries: no vaccine/analytical-method or FDA/EMA inspection
claims (Bavarian rule), no four-country portfolio, no line-management claim.
"""
import os, re, subprocess, sys
from collections import Counter
from docx import Document
from docx.shared import Pt, Cm
from docx.oxml.ns import qn

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "Shahram Ajloo"
JOB_ID = "NOVENCO_QualityControlLead"
DATE = "23 December 2026"  # fra `date`, IKKE systempromptens dato
OUT = os.path.join(ROOT, "output", f"Shahram_Ajloo_{JOB_ID}.docx")
JD_DIR = os.path.join(ROOT, "jd")

WORDS = [w.strip() for w in open(os.path.join(JD_DIR, f"{JOB_ID}_words.txt"), encoding="utf-8").read().split("\n") if w.strip()]
KRAV = [k.strip() for k in open(os.path.join(JD_DIR, f"{JOB_ID}_krav.txt"), encoding="utf-8").read().split("\n") if k.strip()]
KULTUR = [k.strip() for k in open(os.path.join(JD_DIR, f"{JOB_ID}_kultur.txt"), encoding="utf-8").read().split("\n") if k.strip()]

os.makedirs(os.path.dirname(OUT), exist_ok=True)

# ═══════════════════════════════════════════════════════════════════════════
# 1. FORBUD (EN + NOVENCO-regler, ordgrænse)
# ═══════════════════════════════════════════════════════════════════════════
BANNED = ["proven", "enthusiastic", "passionate", "synergy", "synergies",
          "proactive", "team player", "dynamic", "dedicated", "world-class",
          "cutting-edge", "ambitious", "go-getter", "visionary",
          "results-driven", "change agent", "self-starter", "holistic"]

# ═══════════════════════════════════════════════════════════════════════════
# 2. ADRESSE / SUBJECT (intet kontaktnavn i opslaget)
# ═══════════════════════════════════════════════════════════════════════════
ADDRESS = ["NOVENCO Building & Industry A/S",
           "Quality & Sustainability · Næstved, Denmark"]
EMNE = "Application: Quality Control Lead · Næstved"

# ═══════════════════════════════════════════════════════════════════════════
# 3. LETTER (opening M: the consequence)
# ═══════════════════════════════════════════════════════════════════════════
OPENING = [
    "A life-safety fan has one bad day: the day a critical application depends on "
    "it and it does not deliver. Everything upstream of that day is the work I "
    "have done for two decades: the incoming check, the in-process measurement, "
    "the final test, and the record that shows what was measured, by which method "
    "and against which requirement. NOVENCO builds ventilation for exactly those "
    "moments, and I am applying for Quality Control Lead because inspection "
    "processes, an ISO9001-based quality system, and turning nonconformity data "
    "into fixes that production can actually run are the work I know best.",
]

SECTIONS = [
    ("Incoming", [
        "Incoming inspection sets the ceiling for everything after it: one method, "
        "one record, one standard for what passes and what does not, delivered as "
        "well-documented inspection processes, the same on every shift. I have set "
        "up instrumentation and calibrated measuring equipment, and I have "
        "prepared and followed inspection and test plans: knowing what was "
        "measured, with which equipment and against which requirement is the part "
        "I never delegate. I work from an ISO9001-based quality management system, "
        "and I have carried out well-documented project and process audits; the "
        "system is only real when the incoming check is identical on every shift "
        "and in every hall. Where a method is unclear, I write it down: test "
        "instructions and technical requirements a technician can follow without "
        "asking twice, revised together with R&D whenever the requirement itself "
        "needs to change.",
    ]),
    ("In-process", [
        "In the middle of production, quality control is a working relationship "
        "with Production: I identify, document and report nonconformities, and I "
        "stay on them until the improvement is verified rather than announced. "
        "Nonconformity management, root cause analysis and corrective actions are "
        "my daily practice: deviations, CAPA and change control, with the root "
        "cause found through five whys, Ishikawa and A3 before anything is "
        "closed. I monitor quality data for trends and turn it into the metrics "
        "and KPIs that tell Production where to act next: dashboards, monthly "
        "figures, and one shared definition of what a good number means. I give "
        "QC coordinators and test personnel professional direction through clear "
        "methods and competence requirements rather than a reporting line, and "
        "the guidance works precisely because it is technical, not "
        "administrative. Training in QC methods follows the same logic: define "
        "the competence, practise it on the real inspection, and let the data "
        "show whether it stuck, so the organisation can prevent errors and learn "
        "from experience.",
    ]),
    ("Final", [
        "Final inspection and testing are where documentation and traceability "
        "either hold or fall: the result, the method, the equipment and the "
        "acceptance criterion in one record that survives an audit and a customer "
        "question. I have "
        "prepared inspection and test plans for complex industrial equipment and "
        "know the final test as both paperwork and practice; FAT and handover "
        "documentation were part of my daily work on capital projects. The "
        "product itself is familiar ground: ventilation has followed me from "
        "Ventek-Air and ELOHVAC to my Køleteknik training, so the systems, the "
        "applications and the language of NOVENCO's customers are not new to me. "
        "I understand manufacturing processes from the inside, from a production "
        "workshop to a24/7 plant and my own factory floor, which is what makes "
        "the difference between a quality requirement on paper and one that "
        "survives a busy Tuesday afternoon. I combine cross-functional and "
        "cross-cultural collaboration with a methodical, independent way of "
        "working, and I keep the solution in view: quality requirements are only "
        "useful when they become practical solutions in an international "
        "manufacturing company. NOVENCO takes a systematic approach to quality "
        "management; its energy-efficient and life-safety ventilation solutions "
        "have been engineered since1947, and the working environment is built on "
        "collaboration, accountability and continuous improvement. That is the "
        "quality culture I want to strengthen, and I would grow with it through "
        "NOVENCollege.",
    ]),
]

CLOSING = [
    "Applications are reviewed on receipt, so mine arrives with the practical "
    "details in place: I am based in Måløv and on-site in Næstved daily, and I "
    "can interview at short notice. I look forward to showing how inspection, "
    "nonconformity follow-up and quality data become one traceable line at "
    "NOVENCO.",
]

# ═══════════════════════════════════════════════════════════════════════════
# 4. CV (EN; canonical content from master, translated faithfully)
# ═══════════════════════════════════════════════════════════════════════════
PROFILE = [
    "Quality-focused technical leader with two decades in manufacturing "
    "environments: pharmaceutical production under GMP, a24/7 utility plant, "
    "ventilation projects and my own engineering company, where inspection, "
    "documentation and root cause analysis decided whether the product left as "
    "planned. I bring an ISO9001-based quality system practice, well-documented "
    "project and process audits, and inspection and test plans with calibration "
    "of measuring equipment. I am applying for Quality Control Lead to build "
    "NOVENCO's inspection processes so that quality data becomes the improvement "
    "production runs on.",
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
    ("Quality and inspection",
     ["ISO9001-based quality management system with well-documented project and process audits",
      "Nonconformity management: deviations, CAPA and change control as daily practice",
      "Root cause analysis with five whys, Ishikawa, A3 and FMEA before closure",
      "Inspection and test plans (ITP), instrumentation and calibration of measuring equipment",
      "Documentation and traceability from specification to as-built handover",
      "5S, Standard Work and PDCA as standardisation methods"]),
    ("Leadership and methods",
     ["Matrix leadership across two parallel organisations with one shared plan",
      "Professional direction through methods and competence requirements rather than reporting lines",
      "People management of5 electricians and3 apprentices with1:1s and performance reviews",
      "Cross-functional leadership of25 specialists and day-to-day leadership of fourteen in ventilation projects"]),
    ("Production and operations",
     ["Continuous24/7 plant operation with uptime as the measure",
      "Ventilation and cooling systems: ELOHVAC, Ventek-Air and Køleteknik (AMU)",
      "Preventive maintenance, spare-parts flow and working environment discipline (LOTO, risk assessment)",
      "External contractors, piece-rate and measurement on active sites"]),
    ("Data and systems",
     ["KPI dashboards, quality trends and monthly reporting in Power BI",
      "SAP ERP · Python and Claude API for AI-assisted workflows",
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
para(doc, "Quality and technical leadership · inspection, documentation and continuous improvement",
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

para(doc, "Dear Hiring Team,", size=11, space_after=8)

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
para(doc, "Master electrician (LV/MV/HV) · project and department leader · ventilation and quality",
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

print("\n== banned (ordgrænse, EN + NOVENCO) ==")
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
print(run_gate("style_guard.py", "--register", "Traceability",
               "--opening", "M", "--structure", "Incoming, in-process, final").split("\n")[-1])
