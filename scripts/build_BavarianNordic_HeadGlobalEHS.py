#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_BavarianNordic_HeadGlobalEHS.py
Bavarian Nordic, Head of Global EHS (JR101750), Kvistgaard DK /
Martinsried DE, hybrid. English CV only, one DOCX (no letter, as the
posting requires CV in English plus a Workday questionnaire).
Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #553):
  register : Designed safe, learned daily
  aabning  : B (the negation: safety is not a poster on the wall)
  struktur : Strategy, risk, people

User confirmations 28.12.2026 (ask_user): containment and GMP
environments direct general as adjacent ground; biorisk framework
(BSL, biological agent assessment, ISO 35001/WHO) built with the
specialists in the role, no BSL claim. Practical EHS direct general;
global strategy and management system built with the Sr. Director
and specialists, no earlier global EHS director role claimed.
HOP introduced as a method on documented learning practice; no
prior HOP programme claimed. English CV only, Kvistgaard hybrid
base, about 10 percent travel accepted. No EHS qualification
claimed. Educations in the CV only, no level claim.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_BavarianNordic_HeadGlobalEHS.docx")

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




def cv(doc):
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profile")

    para(doc,
         "Safety is not a poster on the wall. It is the way work "
         "is planned, staffed and checked, every day, at every "
         "site. That is the leadership I bring to a global EHS "
         "role: more than 20 years leading teams of up to 25 "
         "people in regulated process and manufacturing "
         "environments, with practical EHS responsibility in "
         "daily operations and projects. Practical experience "
         "with ISO 45001 and ISO 14001 in operations, HAZID, FMEA "
         "and HAZOP in use, and GMP delivery with zero critical "
         "deviations at handover. Containment and GMP process "
         "environments are familiar ground; biorisk as a "
         "discipline is built with your specialists in the role. "
         "The aim is a culture where people, safety, and "
         "operational performance go hand in hand. Based in "
         "M\u00e5l\u00f8v, Denmark, hybrid to Kvistgaard, with "
         "travel around 10% as part of the working life.")

    h1(doc, "Strategy")

    bullet(doc,
           "Global direction: build one EHS strategy and "
           "management system that sites can actually run, "
           "aligned with ISO 45001 and ISO 14001 and the ambition "
           "of EHS by Design, not by Accident, owned together "
           "with the Sr. Director and Head of Global Quality "
           "Release and EHS.")
    bullet(doc,
           "Governance with Quality: connect EHS governance, "
           "regulatory compliance, audits and incident learning "
           "to GMP and Quality processes, with clear site "
           "ownership and risk reporting that reaches decision "
           "level.")
    bullet(doc,
           "Data that drives decisions: follow safety performance "
           "on operational data, with the same discipline I have "
           "used with SLA and KPI dashboards in service and "
           "project operations.")
    bullet(doc,
           "Projects and environment: partner with Manufacturing, "
           "Quality, Engineering and ESG on facility projects, "
           "commissioning handovers and environmental priorities, "
           "and on the performance data that shows whether "
           "priorities hold.")

    h1(doc, "Risk")

    bullet(doc,
           "Risk understanding: assess operational risk before "
           "work starts, using HAZID, FMEA and HAZOP as practical "
           "tools, with workplace risk assessments and "
           "lockout/tagout as daily discipline, not paperwork.")
    bullet(doc,
           "Containment as adjacent ground: containment and "
           "powder handling in GMP-related production, CIP/SIP "
           "utilities and clean process environments give a "
           "working understanding of controlled operations. "
           "Biological agent risk assessment and BSL "
           "classification are specialist ground, built with the "
           "site teams and aligned with ISO 35001 and WHO "
           "biosafety guidance as frameworks.")
    bullet(doc,
           "Critical controls: make sure the controls that keep "
           "people and product safe are effective in practice, "
           "checked on the floor and in the data, with deviations "
           "closed and learned from.")
    bullet(doc,
           "Waste and readiness: treat inactivation, waste "
           "handling and emergency preparedness as one risk "
           "picture, planned with Manufacturing and Engineering "
           "at each site, so an incident is met by a prepared "
           "organization, not by improvisation.")

    h1(doc, "People")

    bullet(doc,
           "Specialists with room to lead: global EHS specialists "
           "and site teams get clear responsibilities and "
           "functional direction, with space for professional "
           "judgment inside firm standards.")
    bullet(doc,
           "Learning as routine: operational learning after "
           "incidents and near-miss events, root cause work with "
           "A3 and 5 Whys, and open reporting that does not punish "
           "the messenger.")
    bullet(doc,
           "HOP in practice: curiosity, operational learning and "
           "open dialogue built into daily leadership, introduced "
           "with the teams on documented learning practice: "
           "near-miss reporting, deviation closure and reflection "
           "after serious events.")
    bullet(doc,
           "Leaders who engage: safety conversations with "
           "operational leaders and senior stakeholders across "
           "functions and cultures, in professional English and "
           "Danish, with clear communication that survives "
           "translation between sites.")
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
         "EHS and risk: practical ISO 45001 and ISO 14001 "
         "experience in operations (not formally certified), ISO "
         "9001-based quality management, HAZID, FMEA, HAZOP, FTA "
         "and IEC 61508 in practical use, workplace risk "
         "assessments, lockout/tagout and safety rounds in daily "
         "operations.")
    para(doc,
         "Regulated operations: GMP delivery with FAT/SAT inside "
         "IQ/OQ/PQ qualification, zero critical deviations at "
         "handover, CIP/SIP and utility systems, containment and "
         "powder handling, audit participation and deviation "
         "closure with learning back into the process.")
    para(doc,
         "Leadership and learning: personnel leadership of teams "
         "up to 25, specialist leadership, matrix working across "
         "Manufacturing, Quality, Engineering and projects, root "
         "cause analysis with A3, 5 Whys and Ishikawa, near-miss "
         "reporting routines. Professional English and Danish, "
         "base in M\u00e5l\u00f8v, hybrid to Kvistgaard, "
         "international travel around 10 percent.")


def main():
    doc = Document()
    configure(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Head of Global EHS, Bavarian Nordic: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
