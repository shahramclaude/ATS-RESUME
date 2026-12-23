# -*- coding: utf-8 -*-
"""Frontmatec (Fortifi) — Service Manager, BU Instruments, Smørum: EN letter + CV.

English posting -> English document (en-GB), master/README.md rule1.
One document: motivated letter page1 + CV pages2+,0 tables,0 photos, date from
`date` (23 December2026). Rolling review, no deadline, no contact name ->
"Dear Hiring Team,".

User decisions (23.12.2026): (1) travel = "ja60" — around60 travel days a year
stated positively in the closing; (2) German = custom "Jeg kan kun dansk og
engelsk" — German NEVER mentioned (advantage, not requirement; no claim, no
gap-dwelling; Persian stays in the CV per master line18); (3) Linux = "kun
elektronik/automation" — the word "Linux" is EXCLUDED from krav/words/document
(same technique as the DCS omission at NNE); electronics and automation covered
honestly (panels, control, SCADA/CTS, troubleshooting).

Format = EN letter + CV (user's3/3 precedent for "CV + a few lines" postings:
Topsoe, NOVENCO, NNE). Style (style_guard3/3 vs #493): register "Downtime",
opening F (the consequence: the system stops, the line waits, yield and quality
suffer), structure "The team, the standard, the field" (three H2s). Avoids
pending openings O/M/N/H and log window E/AC.

Banned EN: proven, passion/passionate, ambitious, synergy, proactive, team
player, dynamic, dedicated, visionary, world-class, cutting-edge, go-getter,
results-driven, change agent, self-starter, holistic, enthusiastic ("renowned"
only about Frontmatec, never self). Max2 adjectives (H4), max3 identical
sentence openers ("I" used x3), em-dash0. No food-industry/meat-experience
claim (JD "plus" only); measurement plus = instrumentation/calibration/ITP
(NOV05.12, unattributed).
"""
import os, re, subprocess, sys
from collections import Counter
from docx import Document
from docx.shared import Pt, Cm
from docx.oxml.ns import qn

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "Shahram Ajloo"
JOB_ID = "Frontmatec_ServiceManagerBUInstruments"
DATE = "23 December2026"  # fra `date`, IKKE systempromptens dato
OUT = os.path.join(ROOT, "output", f"Shahram_Ajloo_{JOB_ID}.docx")
JD_DIR = os.path.join(ROOT, "jd")

WORDS = [w.strip() for w in open(os.path.join(JD_DIR, f"{JOB_ID}_words.txt"), encoding="utf-8").read().split("\n") if w.strip()]
KRAV = [k.strip() for k in open(os.path.join(JD_DIR, f"{JOB_ID}_krav.txt"), encoding="utf-8").read().split("\n") if k.strip()]
KULTUR = [k.strip() for k in open(os.path.join(JD_DIR, f"{JOB_ID}_kultur.txt"), encoding="utf-8").read().split("\n") if k.strip()]

os.makedirs(os.path.dirname(OUT), exist_ok=True)

# ═══════════════════════════════════════════════════════════════════════════
# 1. FORBUD (EN — JD's egne klicheer spejles aldrig)
# ═══════════════════════════════════════════════════════════════════════════
BANNED = ["proven", "passion", "passionate", "ambitious", "synergy",
          "synergies", "proactive", "team player", "dynamic", "dedicated",
          "world-class", "cutting-edge", "visionary", "go-getter",
          "results-driven", "change agent", "self-starter", "holistic",
          "enthusiastic"]

# ═══════════════════════════════════════════════════════════════════════════
# 2. ADRESSE / SUBJECT (intet kontaktnavn i opslaget)
# ═══════════════════════════════════════════════════════════════════════════
ADDRESS = ["Frontmatec",
           "BU Instruments · Smørum, Denmark"]
EMNE = "Application: Service Manager, BU Instruments"

# ═══════════════════════════════════════════════════════════════════════════
# 3. LETTER (opening F: konsekvensen)
# ═══════════════════════════════════════════════════════════════════════════
OPENING = [
    "A measuring system that stops classifying carcasses does not just slow one "
    "machine: downtime means the line waits, and yield and quality, the two "
    "things Frontmatec's systems exist to protect, are exactly what suffer. "
    "Service is what stands between that minute and the next one, and I am "
    "applying for Service Manager, BU Instruments because reliable service for "
    "advanced measuring systems at customers across Europe is the kind of work "
    "I have done for years: preventive maintenance that prevents the call, fast "
    "response when it comes anyway, and root cause analysis that closes the "
    "case instead of reopening it. Behind it sits a service record: service "
    "agreements run on response time, quality and delivery capacity as KPIs "
    "with full profit-and-loss responsibility, acute troubleshooting around the "
    "clock, and an international team led across borders with one shared plan.",
]

SECTIONS = [
    ("The team", [
        "The team first: eight service colleagues in Denmark, Germany and "
        "Poland, many of them travelling technicians, with sixteen colleagues "
        "in Smørum as the daily base. Frontmatec builds automation for the "
        "food industry, and the service department is what customers meet when "
        "the line needs it. I have led teams of14 in ventilation projects,12 "
        "in a workshop,5 electricians with3 apprentices and25 specialists in "
        "matrix at Novo Nordisk, and I have done it with1:1s, MUS and clear "
        "expectations as the standing tools. Leading from a distance is a "
        "practice I know: two parallel organisations, one shared plan and "
        "written agreements about what comes first, with cross-cultural "
        "collaboration that has been part of every role since2017. I build "
        "accountability and continuous learning into the team: competence "
        "development for technicians and apprentices, feedback that travels "
        "both ways, and standards strong enough that good service first is a "
        "habit, not a slogan. Fluent English is my working language in "
        "international projects, and I communicate clearly in writing and in "
        "the room, in a structured way that leaves nothing ambiguous.",
    ]),
    ("The standard", [
        "The standard is what customers feel, and it runs on operational "
        "discipline: preventive maintenance planned and carried out, service "
        "requests and escalations handled professionally, and technicians "
        "balanced across regions so the map never decides who gets helped "
        "first. I have run preventive maintenance and acute troubleshooting "
        "in critical operation24/7 with high uptime as the measure, and I have "
        "balanced capacity across11 simultaneous projects so work never stood "
        "in queue. Standards, KPIs and procedures are my natural "
        "language: response time, quality and delivery capacity as the "
        "agreement KPIs, dashboards in Power BI that leadership reads every "
        "month, and root cause analysis with five whys, Ishikawa and A3 "
        "before anything is closed. Continuous improvement and more efficient "
        "ways of working come from the toolkit I already use:5S, Standard "
        "Work, PDCA and SMED, standardising workshop and stores until the "
        "improvement sits in the everyday.",
    ]),
    ("The field", [
        "The products in scope are industrial vision systems, ultrasound "
        "scanning systems and handheld measuring probes used for carcass "
        "classification; my part is the service that keeps them running. "
        "Service revenue grows through maintenance agreements, upgrades and "
        "customer support programmes that renew because the service was worth "
        "paying for, and field feedback travels back into product development "
        "with R&D and Product Management. On the commercial side sit service "
        "agreements with full profit-and-loss responsibility and contracting: "
        "customer requirements mapped from architecture through integration to "
        "commissioning, measured on whether the solution is actually used in "
        "the customer's everyday work, which is the same loop as technician "
        "feedback travelling to development. Troubleshooting complex "
        "electromechanical systems in production environments is familiar "
        "ground: motors, panels, protection, SCADA and building automation, "
        "diagnosed with A3 and five whys on sites where the line cannot wait. "
        "As an authorized master electrician, electronics and automation "
        "systems are my base, and measurement is too: instrumentation set up, "
        "measuring equipment calibrated, inspection and test plans followed to "
        "the letter. R&D, Product Management, Sales, Operations and Supply "
        "Chain are the partners I would work with the way I have worked with "
        "engineering, procurement and site: with the customer's interest in "
        "the middle.",
    ]),
]

CLOSING = [
    "The role fits my life as it is: Smørum is around the corner from Måløv, "
    "sixty travel days a year across Europe is a rhythm I welcome, and I am "
    "available for interviews on an ongoing basis. Fortifi's Ownership "
    "Programme caught my eye: employees become owners of the company, which is "
    "the kind of alignment I have worked with through full profit-and-loss "
    "responsibility. These lines are the short background and motivation you "
    "asked for; I look forward to showing how people, standards and the field "
    "become one service department at Frontmatec.",
]

# ═══════════════════════════════════════════════════════════════════════════
# 4. CV (EN; canonical content from master; why-lines per posting)
# ═══════════════════════════════════════════════════════════════════════════
PROFILE = [
    "Field service shaped my career: more than five years in technical service, field "
    "service and industrial support, from critical24/7 operation to "
    "ventilation and electrical contracting with service agreements run on "
    "response, quality and delivery KPIs. The toolkit: preventive "
    "maintenance, root cause analysis and KPI-driven standards, led "
    "internationally through matrix leadership with one shared plan. Why "
    "Frontmatec: leading an international service team of eight, setting the "
    "standard, growing the agreements and closing the loop with R&D is the "
    "work I have done in pieces, and Frontmatec's measuring systems across "
    "Europe are worth being on call for.",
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
      "Agreements and acute call-outs with preventive maintenance: response time, quality and delivery capacity as the agreement KPIs, with zero critical deviations",
      "Safety and quality with LOTO, working environment assessment and risk assessment before mobilisation"]),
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
    ("Service and field work",
     ["Service agreements with response time, quality and delivery capacity as KPIs, with full profit-and-loss responsibility",
      "Preventive maintenance and acute troubleshooting in critical operation24/7 with high uptime as the measure",
      "Zero critical deviations at handover; LOTO, risk assessment and working environment discipline",
      "Field service from own contracting company: customers, subcontractors and sites, from call-out to documented fix"]),
    ("Leadership across distance",
     ["Matrix leadership of25 specialists at Novo Nordisk with one shared plan and written agreements",
      "Direct leadership of14,12 and5+3 people across projects, workshop and service",
      "Cross-functional and cross-cultural collaboration; stakeholder communication with customers",
      "Competence development: apprenticeships,1:1s and performance reviews"]),
    ("Technical systems",
     ["Electrical and electromechanical systems: panels, control, protection, HVAC and high-voltage",
      "SCADA, CTS and building automation; fire detection and voice alarm",
      "Instrumentation, calibration of measuring equipment and inspection and test plans",
      "Root cause analysis: five whys, Ishikawa, A3 and FMEA"]),
    ("Standards and improvement",
     ["KPI dashboards in Power BI; monthly reporting to leadership and the owner",
      "Lean and Six Sigma in practice: DMAIC,5S, Standard Work, PDCA, SMED",
      "ISO9001-based quality management with project and process audits",
      "PRINCE2: certified project manager"]),
    ("Commercial",
     ["Full profit-and-loss responsibility, offers and contracting with subcontractors",
      "Capacity and progress control across11 simultaneous construction projects",
      "SAP ERP for economy, asset and cost; piece-rate settlement and measurement"]),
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
para(doc, "Uptime, response and international teams · field service leadership · master electrician (LV/MV/HV)",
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
para(doc, "Field service and operations leadership · preventive maintenance and uptime · master electrician (LV/MV/HV)",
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
print("\n".join(h.split("\n")[:8]))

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
    return sum(len(s) for s in SENTS
              if any(w in s.lower() for w in kw))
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

print("\n== Linux-udeladelse (brugerens svar) ==")
print(f"linux i dokumentet: {flat.count('linux')} (skal være0)")

print("\n== dash ==")
bad = []
for m in re.finditer(r"(?<![\w])[–—‒‑‐](?![\w])", text):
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
print(run_gate("style_guard.py", "--register", "Downtime",
               "--opening", "F", "--structure", "The team, the standard, the field").split("\n")[-1])
