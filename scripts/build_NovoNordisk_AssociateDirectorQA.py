#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_NovoNordisk_AssociateDirectorQA.py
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

OUT = os.path.join("output", "Shahram_Ajloo_NovoNordisk_AssociateDirectorQA.docx")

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
                 "Associate Director, QA - Device Manufacturing & New Product Introduction",
                 "Hillerød"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Hiring Manager,", space_after=8)

    para(doc,
         "The standard a QA team sets in its first weeks is read later, by "
         "people who were never in the room: a partner receiving a device, a "
         "colleague releasing a product, an inspector opening a file. That "
         "is the moment a newly formed team either holds together or "
         "discovers that direction was only words. DMN QA needs an Associate "
         "Director who forms the team before the task arrives, sets the "
         "quality standard for new device introductions early, and keeps "
         "inspection readiness as a daily state rather than a rehearsed "
         "event. People, standard and risk belong in one practice, not in "
         "three separate agendas.")

    h1(doc, "People, goals and cohesion")

    para(doc,
         "I have built teams from scratch and led established ones at "
         "scale: cross-functional specialists at Novo Nordisk, delivery "
         "teams of 14, and technician groups where daily boards, 1:1 "
         "coaching and performance conversations "
         "shaped how people work on an ordinary Tuesday. Presence at boards, "
         "clear business and "
         "behavioural goals, balanced workloads and follow-up on "
         "commitments make expectations tangible and build a culture where "
         "people raise quality risks early instead of protecting themselves.")
    para(doc,
         "That leadership style transfers directly to a newly established "
         "QA team. Direction and priorities are clarified in the first "
         "weeks: who owns which area, where support across boundaries is "
         "expected, and how cohesion is maintained when NPI projects "
         "compete with high-volume production for attention. Inspire, coach "
         "and challenge are daily verbs in that work. An inclusive "
         "team culture forms through "
         "how goals are set, how coaching questions are asked, and whether "
         "different technical voices are heard before decisions harden.")

    h1(doc, "The quality standard, set early")

    para(doc,
         "At Novo Nordisk I commissioned and qualified process equipment "
         "under GMP, with FAT/SAT inside IQ/OQ/PQ and documentation written "
         "while the work happened. Thirty-seven parallel CAPEX projects "
         "closed with zero critical deviations at handover because quality "
         "requirements were treated as delivery conditions from the start, "
         "not as checks at the end. Early quality assurance involvement in projects, "
         "pragmatic quality approaches and clear ownership per area are the "
         "habits that made timely project execution possible without "
         "lowering the bar.")
    para(doc,
         "Honest boundaries belong in this letter. Hands-on experience with "
         "combination products and devices is adjacent only: equipment for "
         "medicines, tested under GMP, is my documented ground, not device "
         "manufacturing QA. Release of assembled combination products for "
         "clinical supply sits with the wider department and is not claimed "
         "as personal experience. No formal QA function ownership is behind "
         "me either; quality requirements, deviations and documentation "
         "were owned through project and commissioning leadership. Device "
         "NPI quality standards, combination "
         "product requirements and Novo QMS specifics get learned "
         "systematically with the team, while early QA involvement, "
         "risk-based prioritisation and inspection-ready documentation are "
         "already daily practice.")

    h1(doc, "Risk, readiness and trust")

    para(doc,
         "Well-founded risk-based decisions need evidence on the table. "
         "Repeated failures were worked with A3, 5 Whys and Ishikawa "
         "diagrams until cause replaced symptom, and progress was weighed "
         "against quality and patient safety in the same conversation. "
         "Quality performance insights from "
         "KPI dashboards, deviation trends and follow-up fed prioritisation "
         "in regulated delivery, alongside ISO standards and guidelines in "
         "ISO 9001-based QMS work and documented process audits. "
         "Participation in audits and inspections, with documentation and "
         "answers prepared as part of normal operations, supports "
         "inspection readiness without theatre.")
    para(doc,
         "Trust across the department is built the same way. Internal "
         "partners receiving devices, DMN colleagues and DMQ stakeholders "
         "need one version of priorities, early warning of quality risks "
         "and clear recommendations when complexity grows. Communication "
         "and negotiation in cross-functional steering carried 37 projects "
         "in one plan at Novo Nordisk and customer implementations at Data "
         "Power from requirements to handover into operation, with "
         "specifications and regulatory requirements as the shared "
         "reference. The Novo Way and business ethics show in how goals are "
         "set and conflicts handled.")

    h1(doc, "The first 90 days")

    para(doc,
         "Days 1 to 30 form the team: direction, priorities, ownership per "
         "area and a shared cadence for daily operations and resource "
         "balancing. Days 31 to 60 set the standard: where QA joins NPI "
         "projects, which quality performance insights steer improvement, "
         "and how audit and inspection readiness is evidenced in normal "
         "work. Days 61 to 90 consolidate: trusted partnerships with DM&NPI "
         "and DMQ, risk-based challenge of the status quo, and team "
         "development measured against the goals set at the start, so the "
         "team can move from high-volume production toward more NPI and "
         "projects with patient safety protected.")
    para(doc,
         "From Måløv, Hillerød is a straightforward commute. I would "
         "welcome a conversation about forming the DMN QA team.")

    para(doc, "Kind regards", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profile")

    para(doc,
         "Engineering and project leader with documented delivery in "
         "regulated pharmaceutical production and customer operations: "
         "cross-functional teams of 25 specialists, delivery teams of 14, "
         "and technician groups under full P&L responsibility. Quality "
         "requirements, deviations and documentation were owned through "
         "commissioning and project leadership under GMP, with zero "
         "critical deviations at handover across 37 parallel CAPEX "
         "projects. Teams have been built from scratch with roles, goals "
         "and cadence, and developed through 1:1 coaching, performance "
         "conversations and structured onboarding. Combination products "
         "and device manufacturing QA are adjacent areas to build in the "
         "role, not claimed hands-on experience; early QA involvement, "
         "risk-based decisions and inspection-ready documentation are "
         "documented practice.")

    h1(doc, "Priorities and Approach")

    bullet(doc,
           "Form and develop the QA team: clear business and behavioural "
           "goals, resource planning and daily operations, cohesion across "
           "boundaries, and an engaging, diverse and inclusive work "
           "environment in line with The Novo Way and business ethics.")
    bullet(doc,
           "Set the quality standard for device new product introduction: "
           "appropriate QA involvement in early project stages, "
           "requirements and documentation as delivery conditions from the "
           "start, and pragmatic quality approaches with DM&NPI partners.")
    bullet(doc,
           "Ensure inspection readiness and Novo QMS compliance: "
           "participation in audits and inspections with documentation and "
           "answers, ISO 9001-based QMS practice, and quality performance "
           "insights steering improvement of team processes.")
    bullet(doc,
           "Make well-founded risk-based decisions: evidence-based "
           "prioritisation with A3, 5 Whys and Ishikawa, timely balanced "
           "decisions that protect patient safety and product quality "
           "while keeping progress moving.")
    bullet(doc,
           "Build trusted partnerships: communication and negotiation with "
           "DMQ stakeholders and internal partners receiving devices, early "
           "warning of quality risks and clear recommendations that cut "
           "through complexity.")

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
         "People leadership: visible presence at daily boards and in "
         "operations, business and behavioural goal-setting, resource and "
         "workload balancing, 1:1 coaching, performance conversations, "
         "structured onboarding, and situational leadership with OKR "
         "follow-up. Teams built from scratch and developed over time, "
         "with cohesion across technical and organisational boundaries.")
    para(doc,
         "Quality systems and compliance: QMS and GxP working "
         "understanding from regulated pharmaceutical production, "
         "deviations, CAPA follow-up and change controls in daily "
         "project practice, GMP documentation with zero critical "
         "deviations at handover, participation in audits and inspections "
         "with documentation and answers, and ISO 9001-based process "
         "audits. Formal QA approval ownership is not claimed; quality "
         "was owned through commissioning and project leadership. "
         "Combination products, device manufacturing QA and release for "
         "clinical supply are adjacent areas to build in the role.")
    para(doc,
         "Methods and digital tools: risk-based prioritisation, A3, "
         "5 Whys and Ishikawa root-cause work, PDCA improvement measured "
         "against baseline, KPI dashboards and quality performance "
         "insights in Excel, Power Query and Power BI, Python and SQL "
         "for larger analyses, SAP ERP, CMMS, Dalux FM and MS Project. "
         "Claude Code supports prototype drafting with human control of "
         "content.")
    para(doc,
         "Stakeholder work: clear recommendations to technical colleagues "
         "and management, negotiation across engineering, procurement and "
         "client organisations, and early escalation of quality risks with "
         "named owners and follow-up dates. Decisions documented with "
         "evidence, so progress and patient safety are weighed in the same "
         "conversation rather than in separate meetings.")
    para(doc,
         "Languages and base: Danish (native), English (professional, "
         "spoken and written in international teams), Persian (native). "
         "Based in Måløv with Hillerød as workplace.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Associate Director, QA (DMN), Novo Nordisk: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
