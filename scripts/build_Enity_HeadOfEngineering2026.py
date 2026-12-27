#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Enity_HeadOfEngineering2026.py
Novo Nordisk - Project Manager, Facility & Technical Projects,
NPI & PE (DMN), Hillerod (req 349826). English document, cover letter plus CV,
one DOCX. Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #525):
  register : Paa gulvet klokken 06.30
  aabning  : C (Stedet: 06.30 ved shop floor board)
  struktur : Diagnose, gennemfoerelse, forankring

Targeted in parallel with the Senior Project Manager, Operations
application delivered 25.12.2026 (PR #665, #495), adjusted to this
PM-level posting.

Confirmations carried over from 25.12.2026 (profil.md): travel up to
50% globally including longer stays around start-up/ramp-up, capacity
models built in Excel/Python, consulting-like customer deliveries,
master's handling (degree level not claimed in letter, two EQF6
educations stated truthfully in CV).

User confirmations 27.12.2026 (ask_user): parallel targeting,
ramp-up driven personally towards stable target performance,
cross-functional transformation assignments led as main responsible,
no automotive experience (not claimed). Ramp-up and transformation
points are written as general experience, no employer tied.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Enity_HeadOfEngineering.docx")

NAME = "Shahram Ajloo"
CONTACT = "+45 93 99 95 14 | ajlooshahram@gmail.com | M\u00e5l\u00f8v, Denmark | linkedin.com/in/shahramajloo"
CONTACT_CV = "M\u00e5l\u00f8v, Denmark \u00b7 ajlooshahram@gmail.com \u00b7 +45 93 99 95 14 \u00b7 linkedin.com/in/shahramajloo"


def configure(doc):
    st = doc.styles

    normal = st["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.line_spacing = 1.08

    rpr = normal.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for a in ("w:ascii", "w:hAnsi", "w:cs"):
        rfonts.set(qn(a), "Calibri")

    for hname, before, after in (("Heading 1", 12, 3), ("Heading 2", 10, 3)):
        h = st[hname]
        h.font.name = "Calibri"
        h.font.size = Pt(12)
        h.font.bold = True
        h.font.italic = False
        h.font.color.rgb = RGBColor(0, 0, 0)
        h.paragraph_format.space_before = Pt(before)
        h.paragraph_format.space_after = Pt(after)
        h.paragraph_format.keep_with_next = True
        h.paragraph_format.line_spacing = 1.0
        hrpr = h.element.get_or_add_rPr()
        hrfonts = hrpr.find(qn("w:rFonts"))
        if hrfonts is None:
            hrfonts = OxmlElement("w:rFonts")
            hrpr.append(hrfonts)
        for a in ("w:ascii", "w:hAnsi", "w:cs"):
            hrfonts.set(qn(a), "Calibri")
        for tag in ("w:color", "w:sz", "w:szCs", "w:u"):
            el = hrpr.find(qn(tag))
            if el is not None:
                h.element.get_or_add_rPr().remove(el)
                hrpr.append(el)

    lb = st["List Bullet"]
    lb.font.name = "Calibri"
    lb.font.size = Pt(10.5)
    lb.font.color.rgb = RGBColor(0, 0, 0)
    lb.paragraph_format.space_after = Pt(3)
    lb.paragraph_format.line_spacing = 1.05

    for section in doc.sections:
        section.top_margin = Cm(2)
        section.bottom_margin = Cm(2)
        section.left_margin = Cm(2)
        section.right_margin = Cm(2)


def para(doc, text, style=None, bold=False, size=None, align=None,
         space_after=None, keep_with_next=None):
    p = doc.add_paragraph(style=style)
    r = p.add_run(text)
    if bold:
        r.bold = True
    if size:
        r.font.size = Pt(size)
    if align is not None:
        p.alignment = align
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    if keep_with_next is not None:
        p.paragraph_format.keep_with_next = keep_with_next
    return p


def h1(doc, text):
    pg = doc.add_paragraph(text, style="Heading 1")
    pg.paragraph_format.keep_with_next = True
    return pg


def bullet(doc, text):
    return doc.add_paragraph(text, style="List Bullet")


def name_block(doc, contact=CONTACT):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(NAME)
    r.bold = True
    r.font.size = Pt(17)
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(10)
    r2 = p2.add_run(contact)
    r2.font.size = Pt(9.5)


def letter(doc):
    name_block(doc)

    para(doc, "27 December 2026", space_after=8)
    for line in ("Enity",
                 "Head of Engineering",
                 "Køge"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Hiring Manager,", space_after=8)

    para(doc,
         "Great platform leadership is not the longest feature list. It is "
         "the architecture decision that still works when the team has "
         "doubled, the meter count has tripled and the next integration "
         "arrives on a Friday. Enity needs exactly that judgement: "
         "simplify a proven platform, keep 90,000 meters reporting while "
         "the data and backend layers modernise, and lead about 12 "
         "engineers toward an AI-native Energy Intelligence Platform "
         "customers can trust with measurable savings.")

    h1(doc, "Platform and architecture")

    para(doc,
         "The background is AI-driven development and technical "
         "leadership rather than a classic software engineering career, "
         "and the position is stated plainly so the fit can be judged "
         "honestly. Building both software products and AI tools has "
         "been the work, leading an AI department: customer solutions "
         "with LLM "
         "APIs and agents moved from process mapping into production "
         "use, with architecture, data models and integrations against "
         "existing customer systems decided along the way, and ran in "
         "operation with follow-up on whether the solution earned its "
         "place in daily work. Platforms have been implemented with "
         "Python, SQL databases and API integrations on distributed "
         "systems, comparable technologies to TypeScript, Node.js, "
         "PostgreSQL and AWS SaaS platforms, with Claude "
         "used daily and every generated line critically reviewed.")
    para(doc,
         "Code remains a daily working surface: pull requests are read "
         "and reviewed, production problems are dug into with the team, "
         "and design discussions are followed at the level of detail "
         "engineers work at. Pragmatic architecture decisions follow the "
         "same pattern as two decades of engineering elsewhere: keep "
         "what carries load, simplify what duplicates, modernise what "
         "blocks delivery, replace only when the evidence is clear. "
         "Technical debt is addressed with the same discipline, named "
         "in plans and burned down where it slows releases, never by "
         "stopping a running service to admire a clean diagram.")

    h1(doc, "People and engineering practice")

    para(doc,
         "People leadership for developers has been carried personally "
         "across the full range: regular 1:1s, coaching, mentoring and "
         "career discussions, recruitment interviews, team placement and "
         "contracts, performance improvement and salary adjustments. "
         "Matrix leadership across two parallel organisations has "
         "carried an AI department of 4 to 10 people under one shared "
         "plan, and "
         "senior engineers are developed toward confidence and ownership "
         "rather than dependence on the leader in the room. Trust in "
         "technical judgement is earned the same way: by being present "
         "in real problems, challenging decisions constructively, and "
         "explaining trade-offs until the team can make the next call "
         "alone.")
    para(doc,
         "Execution strengthens through clear plans translated from "
         "product and business priorities, with automated testing, "
         "CI/CD pipelines, code reviews and operational ownership as "
         "fixed parts of delivery, and meaningful measures of "
         "engineering quality, reliability and delivery performance on "
         "the wall. Security and observability belong in that same "
         "daily practice, learned in regulated production where "
         "documentation and quality systems were not optional. DevOps "
         "discipline here means releases the team can explain and roll "
         "back, not ceremonies nobody believes in.")

    h1(doc, "Direction and customer outcomes")

    para(doc,
         "The domain fits unusually well. Energy management data has "
         "been worked with from the physical side for years: SCADA "
         "and PLC operation, sensors, telemetry, gateways and "
         "building systems as real "
         "extra points, and a PDCA programme at Novo Nordisk that cut "
         "energy costs by 40% measured against baseline. Customer "
         "value is therefore read from both ends of the platform: the "
         "meter in the building and the insight on the screen. Shorter "
         "time to connect new customers, faster paths from data to "
         "insight, and recommendations customers act on are engineering "
         "priorities with commercial consequences, worked through with "
         "Commercial Growth, Customer Success, energy experts and "
         "technicians in one cadence.")
    para(doc,
         "The first 6 to 12 months should show a clear architectural "
         "direction with the hardest technical challenges identified, "
         "prioritised and actively addressed: simpler and more consistent "
         "decisions, tangible reliability and delivery improvements, "
         "clear engineering principles and ownership, and an engaged "
         "team with stronger technical confidence. From Måløv, three "
         "office days in Køge are a straightforward commute of roughly "
         "35 to 45 minutes. I would welcome a conversation about the "
         "first architecture decision the team and I should revisit together.")

    para(doc, "Kind regards", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profile")

    para(doc,
         "Head of Engineering candidate with AI-driven development and "
         "technical leadership as the principal software background, "
         "rather than a classic software engineering career. Both "
         "software products and AI tools have been built by an AI "
         "department under this leadership, with customer solutions "
         "on LLM APIs and agents "
         "taken from process mapping into production use, architecture, "
         "data models and integrations decided with customers, and "
         "operation followed up on real usage. Code is read and pull "
         "requests reviewed daily, with Claude as a daily development "
         "partner under critical human review. TypeScript, Node.js, "
         "PostgreSQL and AWS are comparable technologies to the Python, "
         "SQL and API platforms delivered, stated openly rather than "
         "claimed as home ground. Twenty years of engineering "
         "judgement, energy domain depth from SCADA operation to a "
         "40% energy cost reduction programme, and full people "
         "management range for developers complete the profile.")

    h1(doc, "Priorities and Approach")

    bullet(doc,
           "Set technical direction and simplify architecture across "
           "backend architecture, the data platform, integrations and "
           "cloud "
           "infrastructure, with pragmatic keep, simplify, modernise or "
           "replace decisions and technical debt named in plans.")
    bullet(doc,
           "Lead software, data and IoT as one ecosystem, from meters, "
           "sensors and gateways through ingestion and time-series data "
           "to insights, recommendations and automated action.")
    bullet(doc,
           "Build high-performing engineering teams and an engineering "
           "organisation of about "
           "12 developers through direct people leadership, coaching and "
           "mentoring, and development of senior engineers into "
           "confident technical leaders with distributed ownership.")
    bullet(doc,
           "Strengthen execution with clear engineering plans, "
           "automated testing, CI/CD, code reviews and operational "
           "ownership, measured on engineering quality, reliability, "
           "security, observability and delivery performance.")
    bullet(doc,
           "Connect engineering to customer and business outcomes with "
           "Commercial Growth, Customer Success, energy experts and "
           "technicians, reducing time to connect customers and deliver "
           "measurable energy savings. Customer onboarding time is an "
           "engineering metric here, not a sales slogan.")

    h1(doc, "Experience")

    para(doc, "Data Power Consultant ApS \u00b7 Copenhagen \u00b7 CTO for the AI Department and authorised marine engineer, responsible for electrical engineering and ventilation",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 to present \u00b7 full P&L responsibility \u00b7 carried the electrical activities from ELOHVAC forward from November 2026",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Led an AI department of 4 to 10 people in a matrix across two parallel organisations, with one shared plan and written priorities.")
    bullet(doc,
           "Customer implementations ran from requirements and architecture to commissioning, documentation and handover into customer operation, with the receiving side involved from the start.")
    bullet(doc,
           "LLM APIs and AI agents moved from process mapping into production use, with follow-up on whether the solution earned its place in daily work.")
    bullet(doc,
           "Electrical engineering and ventilation continue inside Data Power with five electricians, three apprentices, tendering, contract measurement and quality documentation.")

    para(doc, "ELOHVAC ApS \u00b7 Copenhagen \u00b7 Owner, Technical Director and authorised marine engineer (LV/MV/HV)",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "May 2023 to November 2026 (company closed) \u00b7 full P&L responsibility",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Electrical, ventilation and climate installations for business customers, from urgent callouts to handed over plants.")
    bullet(doc,
           "Tenders, calculation, planning, materials and subcontractors sat under one plan, with quality checks and handover documentation at the end.")
    bullet(doc,
           "Five electricians and three apprentices led through daily planning, 1:1 talks, performance reviews, structured training and safety follow-up on changing sites.")
    bullet(doc,
           "Tender calculation, schedules, quality checklists and KPI dashboards ran with AI support and lifted productivity by more than 40%.")

    para(doc, "Novo Nordisk A/S \u00b7 Kalundborg and Bagsvaerd \u00b7 Senior Commissioning Engineer and Project Manager, Electrical Systems",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "November 2022 to July 2024 \u00b7 37 concurrent CAPEX projects, DKK 2-10 million each",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "CIP/SIP systems, tanks, process piping and instrumentation commissioned and tested in a GMP environment, with FAT/SAT inside IQ/OQ/PQ qualification.")
    bullet(doc,
           "37 projects followed on progress, economy, risks and resources across engineering, procurement and construction.")
    bullet(doc,
           "Zero critical deviations at handover, because documentation was written while the work happened.")
    bullet(doc,
           "Cross-functional leadership of 25 specialists held dependencies between projects in one plan.")
    bullet(doc,
           "Panels and control systems sat in scope, along with UPS, emergency lighting, ABA/ABV and PDS. Repeated faults were worked with A3, 5 Whys and Ishikawa.")
    bullet(doc,
           "Energy costs fell 40% through a PDCA programme, measured against the earlier baseline.")
    bullet(doc,
           "SAP covered economy, assets and costs, with monthly reporting to management and the client organisation.")

    para(doc, "Ventek-Air \u00b7 Copenhagen \u00b7 Project and Workshop Manager",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "January 2022 to November 2022 \u00b7 ventilation installations \u00b7 team of 14",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "11 concurrent plant projects from specification to formal handover, led in daily work with a team of 14.")
    bullet(doc,
           "Tenders, subcontractors, agreement basis and safety documentation shared one weekly rhythm with daily board meetings.")
    bullet(doc,
           "Standardised routines gave a marked lift in delivery capacity where bottlenecks had sat.")

    para(doc, "Biofos (Lynetten) \u00b7 Copenhagen \u00b7 Maintenance and Operations Manager / Workshop Technician",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "August 2017 to January 2022 \u00b7 24/7 operation",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Critical electrical and mechanical operation around the clock: pumps, HVAC, high voltage boards and SCADA.")
    bullet(doc,
           "Preventive maintenance, acute fault finding and spare parts flow kept the plant ready for the next shift.")
    bullet(doc,
           "5S, Standard Work and PDCA on workshop and stores. Shift discipline covered LOTO, risk assessment, workplace assessments and near-miss reporting.")

    para(doc, "ARJ Engineering \u00b7 Tehran \u00b7 Electromechanical Engineer and Production Team Leader",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "December 2003 to March 2010 \u00b7 machine workshop team of 12",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Production team leadership for technicians, fitters and engineers, with shift planning, materials and target follow-up.")
    bullet(doc,
           "Fault diagnosis and repair on industrial electrical and mechanical plant. Product portfolio work covered motors, pumps and submersible pumps across the product life cycle.")

    h1(doc, "Education and Certifications")

    para(doc, "B.Tech (EQF6), Technology Management and Mechanical Engineering, Copenhagen School of Marine Engineering and Technology Management, 2017-2022, GPA 7.6/12",
         space_after=3)
    para(doc, "Electromechanical Engineering (EQF6), Electrical and Mechanical Plant Design, Tehran Technical University, 1999-2003",
         space_after=3)
    para(doc, "Danish electrical authorisation (LV/MV/HV) as authorised marine engineer, Sikkerhedsstyrelsen, May 2023",
         space_after=3)
    para(doc, "PRINCE2 Certified Project Leader, AXELOS/PeopleCert",
         space_after=3)
    para(doc, "Refrigeration and Air Conditioning (AMU), Mercantec, 2021",
         space_after=3)
    para(doc, "HF, Mathematics and Physics, VUC, 2012-2017",
         space_after=3)
    para(doc, "STCW certificates (A-III/1, VI/5, VI/6, VI/6-1, V/1-1, V/1-2), Danish Maritime Authority, 2021-2023",
         space_after=3)

    h1(doc, "Skills")

    para(doc,
         "Platforms and architecture: software products and AI tools "
         "designed and built in an AI department, LLM APIs and agents "
         "in production with customers, architecture, data models and "
         "integrations decided against existing customer systems, and "
         "handover into operation with documentation. Implemented with "
         "Python, SQL and API integrations as comparable technologies "
         "to TypeScript, Node.js, PostgreSQL and AWS, with daily code "
         "reading, pull request reviews, production problem digging "
         "and critical review of AI-generated code.")
    para(doc,
         "Engineering practice and people: CI/CD pipelines and "
         "automated testing as fixed parts of delivery, code reviews, "
         "operational ownership, and measures of quality, reliability "
         "and delivery performance. Direct people management for "
         "developers across 1:1s, coaching, mentoring, career "
         "discussions, recruitment interviews, team placement, "
         "contracts, performance improvement and salary adjustments, "
         "with an AI department of 4 to 10 led in matrix across two "
         "organisations.")
    para(doc,
         "Energy, IoT and AI: SCADA and PLC operation, sensors, "
         "gateways and building-management systems as documented "
         "extra-points experience, a PDCA programme cutting energy "
         "costs 40% at Novo Nordisk, and customer solutions measured "
         "on real daily use. AI-native development with Claude Code "
         "and APIs daily, prompt and agent design, automated "
         "reporting, and Python and SQL for larger analyses. English "
         "and Danish as working languages. Based in Måløv, three "
         "office days in Køge within the confirmed commute. Ownership "
         "means staying with the problem when production calls at "
         "night, not delegating the uncomfortable part.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Head of Engineering, Enity: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
