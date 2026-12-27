#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_NovoNordisk_ProjectManagerFacility.py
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

OUT = os.path.join("output", "Shahram_Ajloo_NovoNordisk_ProjectManagerFacility.docx")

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
    for line in ("Novo Nordisk A/S",
                 "Project Manager, Facility & Technical Projects",
                 "NPI & PE, Device Manufacturing & New Product Introduction (DMN)",
                 "Hiller\u00f8d"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Anne Elmose,", space_after=8)

    para(doc,
         "Production has to keep running while the building around it changes. "
         "A ventilation upgrade, a cooling modification or a new electrical "
         "installation cannot wait for an empty factory. Projects in a live "
         "plant therefore succeed on two tracks at once: the technical work "
         "gets finished properly, and the operation notices as little as "
         "possible. Initiation fixes the boundaries, execution keeps people, "
         "materials and shutdown windows in order, and handover returns a "
         "facility that production can trust.")

    h1(doc, "Initiation with production in the room")

    para(doc,
         "A facility project starts with the people who have to run the "
         "building afterwards. Requirements are agreed with production "
         "operations, DMN Facility and Corporate Facilities before drawings "
         "harden. Scope, budgets, milestones, risks and dependencies go into "
         "one project plan with named owners. Changing priorities get handled "
         "in that plan, not in corridor conversations. Contractors, external suppliers and external technical partners join "
         "the planning early, where practical knowledge can "
         "still move a solution. Renovation and building modification projects "
         "have been led as overall coordinator, with plans, budgets, "
         "contractors and handover held in one structure. At Novo Nordisk, 37 "
         "concurrent CAPEX projects were followed on progress, economy, risks "
         "and resources across engineering, procurement and construction, with "
         "monthly reporting to management.")

    h1(doc, "Execution without stopping the line")

    para(doc,
         "Work in a live plant is planned backwards from the production "
         "calendar. Shutdown windows are booked before contractors arrive, "
         "work areas are physically demarcated, and noisy or dusty steps sit "
         "inside the agreed windows. Production areas for new equipment have "
         "been prepared ahead of installation, with utilities, power "
         "connections, floor load, access route and safety demarcation checked "
         "before the equipment arrives. Ventilation and cooling work has run "
         "through Ventek-Air plant projects and ELOHVAC installations, and "
         "electrical installations through an authorised LV/MV/HV practice "
         "covering tendering, execution, testing and handover. Daily "
         "coordination with shift teams keeps small conflicts from becoming "
         "stoppages. Technical disagreements get settled with drawings and "
         "measurements on the table, and personal friction gets named early "
         "before it reaches the schedule. Optimisation proposals start from "
         "measured consumption per ventilation and cooling area, with "
         "follow-up after changes instead of promised savings. Fewer emergency "
         "callouts and less rework also cut transport and wasted material, "
         "effects worth counting per project.")

    h1(doc, "Handover into reliable operation")

    para(doc,
         "Handover is finished when production can run the facility without "
         "calling the project team. Testing results, drawings, operating "
         "instructions and open points with owners belong in the handover "
         "pack. Operators and technicians walk the installation with the "
         "project manager before sign-off, so surprises surface while "
         "contractors are still on site. Commissioning at Novo Nordisk closed "
         "with zero critical deviations under GMP because documentation was "
         "written while the work happened. Budget follow-up closes with the "
         "same discipline: agreed timelines and deliverables against final "
         "accounts, variances explained in plain figures. Quality and safety "
         "stay visible through the whole chain, from risk assessment and LOTO "
         "routines to near-miss reporting on changing sites.")

    h1(doc, "The first 90 days")

    para(doc,
         "Days 1 to 30: I map the current project portfolio with DMN Facility, "
         "production operations and Corporate Facilities colleagues. Plans, "
         "budgets, milestones, risks and shutdown windows go into one overview, "
         "and site walks show where facility work touches running production "
         "first. Days 31 to 60: the execution rhythm runs weekly with "
         "contractors and engineering specialists. Demarcation and shutdown "
         "window calendars are agreed per work area, and readiness lists for "
         "production areas ahead of new equipment are checked before delivery "
         "dates lock. Days 61 to 90: handovers close with complete packs, "
         "final accounts are explained, and lessons from the first projects "
         "enter standard routines for the next ones. At day 90 the measures "
         "are plain: milestones held, budget variance explained, production "
         "disruption kept inside agreed windows, and open risks carrying "
         "owners instead of hope.")

    para(doc,
         "Three artefacts make that rhythm checkable: a portfolio overview "
         "with plan, budget and milestone status per project, a window "
         "calendar for shutdowns and noisy work across production areas, and "
         "a handover pack template covering tests, drawings and open points. "
         "A new contractor coordinator also shadows one execution "
         "week and one handover in the first month, so routines become habits "
         "instead of paper intentions.")

    para(doc,
         "From M\u00e5l\u00f8v, Hiller\u00f8d is a short trip. Danish is my native "
         "language, and English is a working language in international teams. "
         "I would welcome a conversation about the portfolio and what needs "
         "drive first.")

    para(doc, "Kind regards", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profile")

    para(doc,
         "Project manager for facility and technical projects in live "
         "production environments, from initiation through execution to "
         "handover. Documented delivery includes 37 concurrent CAPEX projects "
         "at Novo Nordisk under GMP, ventilation plant projects at Ventek-Air "
         "and electrical, ventilation and climate installations at ELOHVAC. "
         "Daily work coordinates contractors, engineering specialists, "
         "suppliers and production teams with focus on quality, safety, "
         "timelines and budgets. The base is a bachelor's degree in "
         "engineering from a marine engineering programme (EQF6).")

    h1(doc, "Priorities and Approach")

    bullet(doc,
           "Lead and coordinate technical projects from initiation to "
           "completion, ensuring effective planning, execution, and handover. "
           "One project plan carries scope, budgets, milestones, timelines and "
           "deliverables with named owners. Renovation and building "
           "modification projects have been led as overall coordinator across "
           "contractors and internal stakeholders.")
    bullet(doc,
           "Manage projects involving facility improvements, building "
           "modifications, technical installations, and production "
           "infrastructure. Ventilation and cooling systems, electrical "
           "installations and infrastructure improvements form the technical "
           "core. Preparing production areas for new equipment is planned "
           "before installation, with utilities, power, access and "
           "demarcation checked per milestone.")
    bullet(doc,
           "Develop project plans, manage budgets, monitor milestones, and "
           "ensure progress against agreed timelines and deliverables. At Novo "
           "Nordisk, 37 concurrent CAPEX projects were followed on progress, "
           "economy, risks and resources in one structure. PRINCE2 provides "
           "the structure, and MS Project carries the schedule with owners per "
           "milestone.")
    bullet(doc,
           "Collaborate closely with internal stakeholders, engineering "
           "specialists, contractors, and external suppliers to identify and "
           "implement practical technical solutions. Subcontractors, agreement "
           "basis and safety documentation share one weekly rhythm. Input "
           "from production operations and facility colleagues is gathered at "
           "initiation, where changes are still cheap.")
    bullet(doc,
           "Identify and manage project risks, dependencies, and changing "
           "priorities while minimising disruption to ongoing production "
           "activities. Work in live production has been planned with shutdown "
           "windows and physical demarcation. Risks carry an owner and a date "
           "in one log, reviewed weekly with the project team.")
    bullet(doc,
           "Bring solid technical understanding to collaboration with "
           "engineers, technical specialists, and contractors. Electrical "
           "authorisation (LV/MV/HV), ventilation and cooling installations "
           "and BMS/SCADA operation support practical decisions on site. "
           "Drawings, measurements and test results settle disagreements with "
           "facts instead of opinions.")
    bullet(doc,
           "Combine structured project management with a practical, hands-on "
           "approach, engaging directly with stakeholders and specialists on "
           "site. A structured, proactive way of working keeps ownership "
           "visible when priorities change, and a solution-oriented approach "
           "keeps focus on practical fixes during execution. Ownership means following conflicts and deviations through "
           "to closure, technically and personally. Optimisation proposals "
           "are measured against baseline consumption in ventilation and "
           "cooling areas and followed up with operations after handover.")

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
         "Facility and technical projects: facility upgrades, building "
         "renovations, building modifications, technical installations, "
         "infrastructure projects, ventilation systems, cooling systems, "
         "electrical installations, technical building installations, "
         "production area preparation, facility operations and handover "
         "into operation.")
    para(doc,
         "Project planning and management: PRINCE2 (certified), project plans, "
         "budgets, "
         "milestones, timelines and deliverables, stakeholder coordination, "
         "risk and dependency logs, RACI, MS Project, SAP ERP, CMMS and "
         "Dalux FM.")
    para(doc,
         "Execution in live production: contractor and supplier coordination, "
         "shutdown window planning, demarcation and safety routines (LOTO, "
         "APV, near-miss reporting), BMS/CTS and SCADA operation, testing and "
         "commissioning documentation under GMP.")
    para(doc,
         "Languages and base: Danish (native), English (professional), "
         "Persian (native). Based in M\u00e5l\u00f8v with Hiller\u00f8d as "
         "workplace.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Project Manager, Facility & Technical Projects, Novo Nordisk: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
