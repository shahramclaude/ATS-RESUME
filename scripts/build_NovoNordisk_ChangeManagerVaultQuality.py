#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_NovoNordisk_ChangeManagerVaultQuality.py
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

OUT = os.path.join("output", "Shahram_Ajloo_NovoNordisk_ChangeManagerVaultQuality.docx")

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
                 "Change Manager, Quality Systems (Vault Quality)",
                 "Ballerup"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Hiring Manager,", space_after=8)

    para(doc,
         "A change is not adopted at go-live. Adoption shows three months "
         "later, on an ordinary Tuesday, when a busy colleague opens the new "
         "way of working under time pressure and follows it because the change "
         "made sense in daily practice. Release plans can be perfect on paper "
         "and still fail in that moment. The work in Quality Systems "
         "therefore starts with impact by role, prepares people with usable "
         "guidance, and keeps measuring after the launch pressure fades. Two "
         "things have to hold at once: the process becomes more consistent, "
         "and the people carrying it experience the change as practical help "
         "rather than extra administration.")

    h1(doc, "Impact, mapped by role")

    para(doc,
         "Impact assessments come before communication plans. Linked impact "
         "assessments, stakeholder mapping and integrated adoption plans belong "
         "in one view, aligned with release milestones, validation milestones "
         "and business-readiness milestones. Customer Complaints enhancements "
         "land differently on intake staff, investigators, approvers and "
         "managers who only review exceptions. Role-based scenarios make those "
         "differences concrete early, while training and release content can "
         "still be adjusted. Five years or more of leading organisational "
         "change, implementation and transformation work sits behind this "
         "method, including change impact assessment and adoption measurement "
         "for digital and process changes. Kotter's staged approach has been "
         "used in practice to sequence urgency, coalition building and "
         "anchoring instead of treating change as a single launch event.")

    h1(doc, "Preparation people can actually use")

    para(doc,
         "Preparation fails when guidance describes the system instead of the "
         "work. Learning needs are agreed with process and training experts "
         "per role, then turned into short job aids and training materials "
         "built around the scenarios people meet in week one. Manager briefings "
         "give local leaders the questions their teams will ask first, with "
         "honest answers on what changes and what stays. Champions in "
         "each area carry questions back to the centre and spot confusion "
         "before it becomes shadow practice. Training completion gets "
         "documented through approved processes, because in a GxP environment "
         "a trained organisation also has to be able to show it. The aim is consistent complaint-handling practices across functions and geographies. Global "
         "workshops and stakeholder forums keep wording consistent across "
         "functions and geographies, while local examples keep the change "
         "understandable in local operating practices.")

    h1(doc, "Adoption, hypercare and honest boundaries")

    para(doc,
         "Readiness checkpoints and success measures are agreed before "
         "go-live, not invented during hypercare. User feedback and adoption "
         "are monitored weekly in the first phase, with risks and gaps "
         "escalated to accountable decision-makers together with a "
         "recommendation instead of a raw problem list. Support handover and "
         "reinforcement activities are planned from the start, and lessons "
         "feed the repeatable approach for future Vault Quality deployments. "
         "Dashboards built in Power BI can carry adoption measures per role "
         "and area. Python supports the analysis when feedback data grows "
         "beyond spreadsheets. Two boundaries deserve plain words. Direct "
         "hands-on work in Veeva Vault Quality is not part of my background, "
         "and customer complaint-handling ownership likewise sits outside it. "
         "Adjacent ground is solid: quality management systems work with "
         "deviations, CAPA and change controls as daily practice in regulated "
         "production, documentation under GMP at Novo Nordisk with zero "
         "critical deviations at handover, and QMS-adjacent systems such as "
         "SAP, CMMS and Dalux FM in daily use.")

    h1(doc, "The first 90 days")

    para(doc,
         "Days 1 to 30: I map the Customer Complaints process owners, "
         "subject-matter experts and business users with the Vault Quality "
         "team. Impact assessments per role, stakeholder mapping and "
         "the integrated adoption plan are drafted against release, validation "
         "and business-readiness milestones. Readiness checkpoints and success "
         "measures are agreed with Quality, validation, training and QMS "
         "Operations. Days 31 to 60: manager briefings and change champions "
         "are in place, role-based scenarios shape job aids and training "
         "materials, and training completion runs through approved processes. "
         "Days 61 to 90: go-live support and hypercare run weekly on user "
         "feedback and adoption, risks escalate with recommendations, and "
         "lessons are captured into a reusable standard for the next Vault "
         "Quality deployment. At day 90 the measures are plain: adoption per "
         "role and area, open gaps with owners, and training completion "
         "documented where the process requires it.")

    para(doc,
         "Three artefacts make the first deployment checkable: an impact "
         "matrix per role with scenario, readiness checkpoint and success "
         "measure, an adoption dashboard fed by training completion, feedback "
         "and usage signals, and a hypercare log where every gap carries an "
         "owner and a follow-through date. A change champion also joins the "
         "first global workshop and the first hypercare review, so local "
         "practice shapes the standard instead of only receiving it.")

    para(doc,
         "From M\u00e5l\u00f8v, Ballerup is a straightforward commute. English is "
         "my working language in international teams, spoken and written. I "
         "would welcome a conversation about the first Vault Quality release "
         "and what adoption needs first.")

    para(doc, "Kind regards", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profile")

    para(doc,
         "Change manager with 5+ years leading organisational change, "
         "implementation and transformation in customer and regulated "
         "operations, from impact assessment through training to measured "
         "adoption. Documented delivery includes customer implementations at "
         "Data Power run to handover into operation and standardised ways of "
         "working at ELOHVAC, where new digital tools lifted productivity by "
         "more than 40%. Daily work stays close to users, process owners and "
         "specialists in global workshops and stakeholder forums, without "
         "direct line-management responsibility.")

    h1(doc, "Priorities and Approach")

    bullet(doc,
           "Own change impact assessments, stakeholder mapping and integrated "
           "adoption plans aligned with release milestones, validation "
           "milestones and business-readiness milestones. Roles are assessed individually "
           "per role before communication and training content is fixed. "
           "Impact assessment and adoption measurement for digital changes and "
           "process changes form the core method, sequenced with Kotter in "
           "practice over 5+ years of change leadership.")
    bullet(doc,
           "Prepare users for Customer Complaints enhancements through "
           "role-based scenarios, communications, manager briefings, change "
           "champions and practical go-live support. Scenarios are built from "
           "the complaints work people actually meet in week one. Local "
           "managers receive the questions their teams will ask first, with "
           "honest answers on what changes and what stays.")
    bullet(doc,
           "Work with process and training experts on learning needs, job aids "
           "and training materials, using approved processes to document "
           "completion. Guidance describes the work, not only the system. "
           "Training has been delivered and documented, and materials are "
           "kept short enough to be used under daily time pressure.")
    bullet(doc,
           "Agree readiness checkpoints and success measures, monitor user "
           "feedback and adoption, and escalate risks or gaps to accountable "
           "decision-makers. Escalations arrive with consequence and "
           "recommendation, with an owner and a date. Competing priorities "
           "between process, validation and business readiness are settled "
           "in the forum where consequences are visible.")
    bullet(doc,
           "Coordinate hypercare, support handover and reinforcement "
           "activities, and capture lessons to improve future Vault Quality "
           "deployments. Feedback loops run weekly in the first phase after "
           "go-live. Lessons enter a repeatable standard so new ways of working stick across future releases, "
           "instead of fading after launch pressure.")
    bullet(doc,
           "Facilitate global workshops and stakeholder forums, ensuring "
           "changes are understandable across roles, functions and local "
           "operating practices. Stakeholder engagement starts with a clear "
           "stakeholder mapping per function and geography. Structured "
           "planning and facilitation keep global wording consistent while "
           "local examples carry the change into daily work.")
    bullet(doc,
           "Bring a pragmatic, user-centred approach with confidence to "
           "challenge constructively and manage competing priorities. QMS and "
           "GxP understanding comes from regulated pharmaceutical production, "
           "with deviations, CAPA and change controls as daily practice. "
           "Veeva Vault Quality hands-on experience and direct customer "
           "complaint-handling ownership are adjacent areas to build in the "
           "role, based on SAP, CMMS and Dalux FM in daily QMS-adjacent use.")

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

    para(doc, "ARJ Engineering \\u00b7 Tehran \\u00b7 Electromechanical Engineer and Production Team Leader",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "December 2003 to March 2010 \\u00b7 machine workshop team of 12",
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
         "People-side implementation and change management: change impact assessments, stakeholder mapping "
         "and stakeholder engagement, integrated adoption plans, adoption "
         "measurement, communications, manager briefings, change champions, "
         "hypercare and reinforcement activities. Kotter applied in practice, "
         "structured planning, stakeholder management and facilitation in global workshops and "
         "stakeholder forums.")
    para(doc,
         "Training enablement: learning needs analysis with process and "
         "training experts, role-based scenarios, job aids and training "
         "materials, training delivery and documented completion through "
         "approved processes.")
    para(doc,
         "Quality systems: QMS and GxP working understanding from regulated "
         "pharmaceutical production, deviations, CAPA and change controls in "
         "daily practice, GMP documentation with zero critical deviations at "
         "handover. Adjacent systems in daily use: SAP ERP, CMMS and Dalux "
         "FM. Veeva Vault Quality and direct customer complaint-handling are "
         "adjacent areas to build in the role, not claimed experience.")
    para(doc,
         "Digital tools: Excel and Power Query, Power BI dashboards for "
         "adoption measurement, Python and SQL for larger feedback analyses, "
         "MS Project, Claude Code for prototype drafting with human control "
         "of content.")
    para(doc,
         "Languages and base: Danish (native), English (professional, clear "
         "written and spoken), Persian (native). Based in M\u00e5l\u00f8v with "
         "Ballerup as workplace.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Change Manager, Quality Systems (Vault Quality), Novo Nordisk: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
