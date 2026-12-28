#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_COWI_SeniorElectricalPM.py
COWI Renewable Energy - Senior Electrical Project Manager (req. 61793),
Lyngby. Deadline 31 January 2027. English letter plus CV, one DOCX.
Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #545):
  register : Feasibility to execution, one accountable lead
  aabning  : D (The number: 37 concurrent CAPEX projects, one plan)
  struktur : Early advisory, multidisciplinary delivery, client interface

User confirmations 28.12.2026 (ask_user): all sector areas direct
general (electrical infrastructure, power systems, transmission and
distribution, industrial facilities, data centres, hydrogen, PtX,
energy storage, solar); wind excluded per standing boundary in
profil.md; English letter + CV. HV bounds stand (partial route detail
design, no named stations/voltage levels/whole lines). Educations in
the CV only, no level claim (standing rule).
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_COWI_SeniorElectricalPM.docx")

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

    para(doc, "28 December 2026", space_after=8)
    for line in ("COWI Renewable Energy",
                 "Senior Electrical Project Manager, Lyngby",
                 "Req. ID 61793"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Peter Malmkjær,", space_after=8)

    para(doc,
         "37 concurrent CAPEX projects, held in one plan across "
         "engineering, procurement and construction. That "
         "portfolio rhythm sits behind more than 20 years of "
         "leading electrical and multidisciplinary infrastructure "
         "projects from early advisory and feasibility through "
         "design, procurement and execution to handover. COWI "
         "Renewable Energy asks for the same thread at senior "
         "level: scope, schedule, budget, risks and quality "
         "managed through the project lifecycle, with one "
         "accountable lead as the primary point of contact "
         "towards the client.")

    h1(doc, "Early advisory: feasibility before design locks")

    para(doc,
         "Early phases are the working method: requirements, "
         "feasibility studies and decision bases built before "
         "design locks, with scope, assumptions, budget, schedule "
         "and risks followed as one management basis. Projects "
         "have been led from first studies to execution and "
         "handover for more than 20 years, most recently a "
         "portfolio of 37 concurrent CAPEX projects in one plan, "
         "where complexity was turned into risks and decisions "
         "with self-built capacity models.")
    para(doc,
         "Procurement runs inside the same structure: tendering "
         "and calculation, supplier and subcontractor agreements, "
         "contracts followed through execution with changes priced "
         "and documented. Delivery has followed established project "
         "models and quality standards on the executing side and "
         "from the consultant side, with compliance built into the "
         "process rather than checked at the end.")

    h1(doc, "Multidisciplinary delivery: electrical depth, broad sectors")

    para(doc,
         "The technical foundation is electrical engineering from "
         "the workshop floor up: professional authorisation for "
         "LV/MV/HV installations, electrical design responsibility "
         "for switchboards, supply and distribution, and more "
         "than five years of substation automation and "
         "communications at general level. High-voltage "
         "feasibility and routing work is included as partial "
         "detail design between substations, without "
         "responsibility for whole lines and without named "
         "stations or voltage levels.")
    para(doc,
         "Sector experience spans electrical infrastructure and "
         "power systems, transmission and distribution work at "
         "MV/HV level, industrial facilities, renewable energy "
         "installations including solar and battery systems, "
         "energy storage, hydrogen and PtX at general level, and "
         "data centres delivered and operated with UPS, battery "
         "plants, cooling, EPMS and DCIM. None of these is claimed "
         "as single-specialist depth; together they form the "
         "multidisciplinary base COWI's pipeline draws on.")

    h1(doc, "Client interface: decisions in time")

    para(doc,
         "The client interface is owned, not delegated: clients, "
         "partners, authorities and other stakeholders met with "
         "one voice, decision bases prepared for management and "
         "senior decision-makers, and strategic advisory framed "
         "in scope, cost, schedule and risk. Stakeholder "
         "management across civil, structural, environmental and "
         "permitting disciplines is documented practice, including "
         "environmental assessments and authority processes from "
         "the first studies.")
    para(doc,
         "Commercial follow-through sits in the same role: "
         "supporting business development, tendering and proposal "
         "work with priced, documented offers, and developing "
         "project managers through sparring on technical, "
         "commercial and contractual questions. Standards and "
         "regulations are working tools, from DS/HD 60364 in "
         "electrical installations to client quality requirements "
         "in pharmaceutical and utility environments, applied "
         "through QA documentation and handover.")
    para(doc,
         "Lyngby is the working area from base in Måløv, with the "
         "multidisciplinary teams as the daily frame. I look "
         "forward to a conversation on how the next electrical "
         "infrastructure assignments are led from feasibility to "
         "execution.")

    para(doc, "Kind regards", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profile")

    para(doc,
         "Senior Electrical Project Manager and electrical "
         "engineer with professional authorisation (LV/MV/HV) and "
         "more than 20 years of experience across electrical "
         "infrastructure, power systems and industrial facilities, "
         "including transmission and distribution, data centres, "
         "hydrogen, PtX and energy storage at general level. "
         "Multidisciplinary projects led from early advisory and "
         "feasibility through design, procurement and execution "
         "to handover, most recently 37 concurrent CAPEX projects "
         "in one plan with scope, schedule, budget, risks and "
         "quality managed as one basis. Primary client interface "
         "on consultant and executing sides, with tendering, "
         "procurement and standards compliance documented in "
         "practice. Base in Måløv, Lyngby as working area.")

    h1(doc, "Priorities and Approach")

    bullet(doc,
           "Early advisory: lead feasibility and early design "
           "definition with scope, budget, schedule and risks made "
           "visible before procurement locks the project.")
    bullet(doc,
           "Multidisciplinary delivery: coordinate electrical, "
           "civil, structural, environmental and permitting "
           "disciplines toward one plan, one budget and one "
           "handover.")
    bullet(doc,
           "Sectors: draw on direct general experience across "
           "power systems, transmission and distribution, "
           "industrial facilities, data centres, hydrogen, PtX, "
           "energy storage and renewable energy.")
    bullet(doc,
           "Procurement and tenders: support business development, "
           "tendering and proposals with documented pricing, "
           "supplier agreements and contract follow-up through "
           "execution.")
    bullet(doc,
           "Client interface: act as primary contact for clients, "
           "partners and authorities, with decision bases prepared "
           "so strategic choices are made in time.")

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
    para(doc, "STCW certificates, Danish Maritime Authority, 2021-2023",
         space_after=3)

    h1(doc, "Skills")

    para(doc,
         "Project lifecycle and control: scope, schedule, budget, "
         "risks and quality managed from early advisory through "
         "execution and handover on electrical and "
         "multidisciplinary infrastructure projects. 37 concurrent "
         "CAPEX projects and 11 concurrent construction projects "
         "held in one plan across engineering, procurement and "
         "construction, with self-built capacity models and Monte "
         "Carlo simulation as documented practice. Delivery inside "
         "established project models and quality standards, with "
         "compliance, QA documentation and handover as fixed "
         "elements.")
    para(doc,
         "Electrical foundation and sectors: professional "
         "authorisation (LV/MV/HV), electrical design "
         "responsibility for switchboards, supply, distribution "
         "and technical installations, and substation automation "
         "and communication experience at general level without "
         "named stations, systems or voltage levels. Partial "
         "detail design of high-voltage cable routes between "
         "substations, without responsibility for whole routes. "
         "Direct general sector experience across industrial "
         "facilities, data centres (UPS, battery plants, power, "
         "cooling, EPMS, DCIM and Tier structures), transmission "
         "and distribution, hydrogen, PtX, energy storage, solar "
         "and renewable energy installations.")
    para(doc,
         "Clients, standards and people: primary point of contact "
         "for clients, partners and authorities, decision bases "
         "and reporting for management and senior decision-makers, "
         "environmental assessments and permitting processes "
         "included from the first studies. Standards and "
         "regulations applied from DS/HD 60364 to client quality "
         "requirements, tendering and proposal support documented "
         "from the executing side, and project managers developed "
         "through sparring, coaching and mentoring on a general "
         "level, structured and proactive, with base in Måløv and "
         "Lyngby as working area.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Senior Electrical Project Manager, COWI Renewable Energy: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
