#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_NovoNordisk_ProjectDirectorFEED.py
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

OUT = os.path.join("output", "Shahram_Ajloo_NovoNordisk_ProjectDirectorFEED.docx")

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
                 "Project Director - Front-End Engineering Design, API Capital Projects",
                 "Bagsværd"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Hiring Manager,", space_after=8)

    para(doc,
         "The expensive moment in a capital project is rarely the purchase "
         "order. It is the month lost later, when capacity, utilities or "
         "shutdown windows turn out to have been assumed instead of "
         "verified, and the funding decision has to be defended with "
         "evidence nobody collected. A Project Director in FEED prevents "
         "that moment. The investment need is defined with the business, "
         "options are compared on capacity, total cost, time to readiness "
         "and risk, and the Gate 3 recommendation carries scope, "
         "assumptions and remaining risks in the open. Twenty years of "
         "engineering and project leadership, including 37 concurrent "
         "CAPEX projects at Novo Nordisk, stand behind that discipline.")

    h1(doc, "Need, defined with the business")

    para(doc,
         "Investment needs start with manufacturing reality: capacity, "
         "product and process requirements, and target dates for "
         "manufacturing readiness written into a study brief with clear "
         "decision criteria. Early technical definition is documented "
         "practice here, with user requirements and equipment "
         "specifications written alongside users and specialists, utility "
         "and interface needs mapped on drawings used daily, and "
         "commissioning lessons fed back into requirements before options "
         "harden. Decision material on scope, economy, schedules and "
         "risks has been presented to senior decision-makers, including "
         "investment decisions in product portfolio responsibility where "
         "roadmap, business case and margin trade-offs were mine to defend.")
    para(doc,
         "Honest boundaries frame the application. Direct API or drug "
         "substance manufacturing experience is not claimed; the "
         "documented ground is GMP process equipment, commissioning and "
         "qualification in regulated production, plus front-end technical "
         "definition in projects. A formal FEED organisation with Gate "
         "names is likewise not claimed as previous employment. The "
         "working method transfers: needs defined early, options compared "
         "on evidence, and funding recommendations that state assumptions "
         "and contingency instead of hiding them.")

    h1(doc, "Options, tested before they are chosen")

    para(doc,
         "Both greenfield delivery and work at operating manufacturing "
         "sites belong to the record: new plant and installations from "
         "specification for business customers, and expansions, "
         "modifications and commissioning inside live GMP production. "
         "Expansion, rebuild and new-build options are compared on the "
         "same evidence: existing conditions verified, utility capacity "
         "and headroom checked, tie-ins and shutdown windows planned "
         "around production, site and infrastructure readiness tested, "
         "permitting and long-lead equipment named while change is still "
         "cheap. Design maturity is challenged with A3, 5 Whys and "
         "Ishikawa until trade-offs can be explained plainly.")
    para(doc,
         "Representing the asset owner supports that challenge. Work "
         "has been "
         "carried out representing owners and clients directly, steering "
         "engineering teams, contractors and suppliers, following "
         "estimates, schedules and delivery obligations before money "
         "moved. Multidisciplinary teams have been built and led across "
         "engineering, procurement, construction, quality and operations, "
         "with site leaders and specialists aligned around one plan. "
         "Collaboration with NNE and external engineering partners fits "
         "that pattern, with study scope, staffing, deliverables and "
         "acceptance criteria agreed before reviews start.")

    h1(doc, "Evidence, baseline and handover")

    para(doc,
         "Scope boundaries and interfaces with the receiving site are "
         "fixed in the basis of design, together with key user "
         "requirements, process and equipment definition, facility layout "
         "and utility loads. Quality & Compliance, Manufacturing, "
         "Engineering and Environment, Health & Safety shape those inputs "
         "from the first review, because GMP, process safety, containment, "
         "cross-contamination and cleanability are cheaper as design "
         "decisions than as findings. Risk-based commissioning and "
         "qualification, validation and technology transfer inputs are "
         "planned with the teams accountable for manufacturing readiness, "
         "drawing on FAT/SAT inside IQ/OQ/PQ and CIP/SIP qualification "
         "that closed 37 projects with zero critical deviations.")
    para(doc,
         "The funding recommendation then carries a cost estimate matched "
         "to design maturity, a schedule through manufacturing readiness "
         "and an execution strategy the delivery team can baseline. "
         "Assumptions, contingency and remaining risks are stated with "
         "owners, and handover transfers requirements, key decisions, "
         "interfaces and open actions with agreed closure ownership. "
         "From Måløv, Bagsværd is a short commute, with travel to Danish "
         "and international sites accepted as part of the role. I would "
         "welcome a conversation about the first investment need the new "
         "FEED team will define.")

    para(doc, "Kind regards", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profile")

    para(doc,
         "Senior capital project leader with 20+ years across engineering, "
         "production, 24/7 operation and maintenance, GMP commissioning "
         "and qualification, and electrical contracting under full P&L "
         "responsibility. Investment decision material on scope, economy, "
         "schedules and risks has been presented to senior "
         "decision-makers, and owner-side steering of engineering teams, "
         "contractors and suppliers is documented practice. Thirty-seven "
         "concurrent CAPEX projects at Novo Nordisk closed with zero "
         "critical deviations at handover. Greenfield installations and "
         "projects at operating sites both belong to the record. Direct "
         "API or drug substance experience and a formal FEED organisation "
         "are not claimed; early technical definition, owner-side "
         "challenge and risk-based qualification inputs are the "
         "documented ground.")

    h1(doc, "Priorities and Approach")

    bullet(doc,
           "Define the investment need with business and site teams, "
           "turning capacity, product and process requirements and "
           "target dates for manufacturing readiness into a study brief "
           "with clear decision criteria.")
    bullet(doc,
           "Lead feasibility and concept studies comparing expansion, "
           "rebuild and new-build options on capacity, supply continuity, "
           "total cost, time to readiness and risk, with a clear "
           "recommendation on which concept to take forward.")
    bullet(doc,
           "Set up the project organisation with NNE and other partners, "
           "agreeing study scope, staffing, deliverables and acceptance "
           "criteria, then lead multidisciplinary reviews and close "
           "critical design gaps.")
    bullet(doc,
           "Oversee the selected concept through basis of design, key "
           "user requirements, process and equipment definition, facility "
           "layout and utility loads, with scope boundaries and interfaces "
           "agreed with the receiving site.")
    bullet(doc,
           "Own the investment recommendation and handover: defined "
           "scope, cost estimate matched to design maturity, schedule "
           "through manufacturing readiness, execution strategy, stated "
           "assumptions and contingency, and agreed baseline ownership "
           "with the delivery team.")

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
         "Investment and owner-side leadership: investment needs defined "
         "with business and site teams, feasibility and concept studies "
         "compared on capacity, total cost, time and risk, decision "
         "material presented to senior decision-makers, and owner-side "
         "steering of engineering teams and partners with scope, design "
         "maturity, estimates and schedules challenged before funding. "
         "Project organisations built around multidisciplinary teams at "
         "Novo Nordisk, in contracting and in customer implementations. "
         "Repeatable study briefs and a consistent evidence standard "
         "are built the same way, with review criteria agreed before "
         "work starts.")
    para(doc,
         "Front-end engineering and delivery: study briefs, concept "
         "selection criteria and basis of design inputs from early "
         "technical definition, user requirements and equipment "
         "specifications, daily work with electrical, instrument and "
         "P&ID drawings, greenfield installations from specification, "
         "and expansions and modifications at operating sites with "
         "existing conditions, utility capacity, tie-ins and shutdown "
         "windows verified. Permitting and long-lead equipment named "
         "early in new-build assumptions.")
    para(doc,
         "GMP, readiness and tools: FAT/SAT inside IQ/OQ/PQ, CIP/SIP "
         "systems, tanks, process piping and instrumentation commissioned "
         "under GMP, risk-based commissioning and qualification and "
         "validation inputs planned with manufacturing readiness teams, "
         "cleanability, cross-contamination and containment treated as "
         "design inputs, and handover into operation with documentation "
         "complete across 37 CAPEX projects. SAP ERP, MS Project, Excel "
         "and Power Query, Power BI, Python and SQL. English professional, "
         "spoken and written; Danish native. Based in Måløv with Bagsværd "
         "as workplace and travel accepted.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Project Director - Front-End Engineering Design, API Capital Projects, Novo Nordisk: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
