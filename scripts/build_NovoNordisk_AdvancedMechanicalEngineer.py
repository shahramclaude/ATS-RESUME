#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_NovoNordisk_AdvancedMechanicalEngineer.py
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

OUT = os.path.join("output", "Shahram_Ajloo_NovoNordisk_AdvancedMechanicalEngineer.docx")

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


def intro(doc):
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Why this role")

    para(doc,
         "The operator beside a stopped line does not need a report. He "
         "needs a colleague who can listen at the machine, measure what "
         "the data says, and fix the cause so the fault does not return "
         "next shift. That is the work described for Kalundborg, and it "
         "is the work that motivates most: hands-on mechanical support "
         "on the production floor, improvements from small adjustments "
         "to larger upgrades, and technical ownership until the result "
         "is verified in production. Twenty years of engineering, "
         "maintenance and commissioning stand behind that approach.")

    h1(doc, "Hands-on support and troubleshooting")

    bullet(doc,
           "Troubleshooting alongside skilled workers and operators is "
           "documented practice from 24/7 operation at Biofos/Lynetten, "
           "GMP commissioning at Novo Nordisk, and installation and "
           "service work on customer sites, with faults contained, "
           "impact assessed and the next step agreed from the "
           "information available.")
    bullet(doc,
           "Production equipment experience is adjacent to the lines in "
           "Kalundborg: filling machines and autoclaves worked with "
           "practically, CIP/SIP systems, tanks, process piping and "
           "instrumentation commissioned under GMP, and a manufacturing "
           "line for motors and pumps under product responsibility at "
           "ARJ Engineering. Assembly lines, blister lines and packaging "
           "lines at their primary-packaging edge are not claimed; "
           "automated packaging and comparable production equipment are "
           "the documented ground.")
    bullet(doc,
           "Drawings are daily tools: mechanical, electrical, "
           "instrument and P&ID documentation read and produced in "
           "projects and operations. Complex and recurring failures are "
           "led as technical investigations until cause replaces "
           "symptom, using "
           "A3, 5 Whys and Ishikawa diagrams with the people who run "
           "the equipment every day.")

    h1(doc, "Data, root cause and CAPA")

    bullet(doc,
           "Downtime data, fault trends and OEE follow-up in CMMS, "
           "with MTBF and MTTR, prioritise maintenance and improvement work on "
           "evidence rather than on whichever alarm rang loudest. "
           "Reject data and downtime trends feed the same "
           "prioritisation when lines run at capacity. Judgement calls "
           "affecting equipment reliability, safety, product quality "
           "and delivery use the same evidence on the table.")
    bullet(doc,
           "Technical corrective actions and preventive actions "
           "(CAPA) have been defined, implemented and verified for "
           "effectiveness in "
           "projects and operation, inside deviations, CAPA follow-up "
           "and change controls as daily practice in regulated "
           "production. Formal QA approval ownership is not claimed; "
           "mechanical actions and their verification are the owned part.")
    bullet(doc,
           "Change Requests carry impact assessments and risk "
           "assessments, technical documentation, implementation, and "
           "planned testing and "
           "validation for equipment changes. Thirty-seven CAPEX "
           "projects at Novo Nordisk closed with zero critical "
           "deviations at handover because documentation was written "
           "while the work happened.")

    h1(doc, "Improvements, suppliers and ramp-up")

    bullet(doc,
           "Equipment improvements run from targeted adjustments to "
           "larger mechanical upgrades, with trials under approved "
           "procedures and results verified together with production "
           "and maintenance. Ramp-up and commissioning of lines and "
           "plants toward stable target performance has been driven "
           "directly, including supplier testing, FAT/SAT and "
           "qualification inside IQ/OQ/PQ.")
    bullet(doc,
           "Requirements for mechanical equipment changes are defined "
           "with users and specialists, with technical input to supplier "
           "evaluations, testing, qualification and production ramp-up. "
           "Recurring failures are worked with maintenance to improve "
           "maintainability, and safety, quality, capacity and delivery "
           "risks are escalated to the right owner early.")
    bullet(doc,
           "For the Advanced Mechanical Engineering Professional "
           "role, qualifications cover both routes in the posting: a "
           "bachelor with mechanical engineering in the degree "
           "combination, and authorised marine engineer "
           "(maskinmester, LV/MV/HV) under the Danish Safety "
           "Technology Authority. English is professional, spoken and "
           "written, with Danish as native language for daily "
           "collaboration in Kalundborg teams.")


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)

    h1(doc, "Profile")

    para(doc,
         "Authorised marine (maskinmester) engineer with 20+ years "
         "across production equipment, plant "
         "maintenance, GMP commissioning and contracting. Hands-on "
         "troubleshooting alongside skilled workers and operators is "
         "documented practice from 24/7 operation, regulated "
         "commissioning and customer service sites. Downtime, fault and "
         "OEE data prioritise maintenance and improvements, root causes "
         "are closed with verified CAPA actions, and equipment changes "
         "are carried through impact assessment, documentation, testing "
         "and validation planning. Blister and primary packaging lines are a new surface "
         "to learn in Kalundborg, stated openly rather than claimed "
         "as running experience. Kalundborg production experience "
         "through Novo Nordisk commissioning grounds the GMP side, "
         "while Biofos operations ground the unplanned side: night "
         "faults, spare parts flow and handover discipline between "
         "shifts. Early conversations at the line keep priorities "
         "aligned before faults become downtime.")

    h1(doc, "Priorities and Approach")

    bullet(doc,
           "Daily hands-on mechanical support on production lines, "
           "working alongside skilled workers and operators, containing "
           "faults, assessing impact and leading investigations when "
           "issues are complex or recurring. Safety, quality, capacity "
           "and delivery risks are escalated to the right owner with "
           "facts attached.")
    bullet(doc,
           "Equipment improvements from targeted adjustments to larger "
           "mechanical upgrades, prioritised on downtime and reject "
           "data, trialled under approved procedures and verified with "
           "production and maintenance.")
    bullet(doc,
           "Root cause work on mechanical failures and deviations, with "
           "technical corrective and preventive actions defined, "
           "implemented and verified for effectiveness.")
    bullet(doc,
           "Change Requests get mechanical ownership: impact "
           "assessments and risk assessments, technical documentation, "
           "and planned, executed and documented testing and validation.")
    bullet(doc,
           "Requirements for changes and upgrades are defined "
           "mechanically, with technical input to supplier evaluations, "
           "testing, qualification and ramp-up, and maintainability "
           "work with maintenance on recurring failures. Maintainability "
           "is designed into the change, not inspected afterwards.")

    bullet(doc,
           "Escalation with evidence: safety, quality, capacity and "
           "delivery risks raised to the right owner with downtime data "
           "and root cause attached, so decisions are taken at the "
           "line, not after the shift.")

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
         "Support and improvement, mechanically grounded: hands-on "
         "troubleshooting with skilled workers and operators in 24/7 "
         "operation, GMP "
         "commissioning and service work, filling machines and "
         "autoclaves worked with practically, CIP/SIP systems, tanks, "
         "process piping and instrumentation, and a manufacturing line "
         "under product responsibility. Primary packaging such as "
         "blister is adjacent ground to build in the role, not claimed "
         "running experience. Learning that surface from operators "
         "and Equipment Responsible colleagues is part of the first "
         "months, with trials verifying each step.")
    para(doc,
         "Data, root cause and change: downtime, fault and OEE data "
         "with MTBF and MTTR in CMMS, structured root cause analysis "
         "with A3, 5 Whys and Ishikawa, CAPA actions defined, implemented "
         "and verified, Change Requests with impact and risk assessments, "
         "technical documentation, testing and validation planning, and "
         "FAT/SAT inside IQ/OQ/PQ qualification. Mechanical drawings "
         "daily, with electrical, instrument and P&ID documentation. "
         "Trials are documented under approved procedures, so results "
         "compare shift to shift without memory doing the work.")
    para(doc,
         "Suppliers, ramp-up and systems: technical input to supplier "
         "evaluations, testing and qualification, ramp-up of production "
         "equipment toward stable performance, maintainability work "
         "with maintenance on recurring failures, and escalation of "
         "safety, quality, capacity and delivery risks. CMMS, SAP ERP, "
         "Dalux FM, Microsoft Office and Microsoft 365 daily, Excel and "
         "Power Query, Power BI, Python and SQL. English (professional, "
         "spoken and written), Danish (native). Based in Måløv with "
         "Kalundborg as workplace. On-site presence is the natural "
         "working form, with early conversations at the line "
         "preferred over reports afterwards.")


def main():
    doc = Document()
    configure(doc)
    intro(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Advanced Mechanical Engineering Professional, Novo Nordisk: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
