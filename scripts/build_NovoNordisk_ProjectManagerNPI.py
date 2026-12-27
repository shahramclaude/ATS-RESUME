#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_NovoNordisk_ProjectManagerNPI.py
Novo Nordisk - Project Manager, New Product Introduction (NPI), FPMSAT,
Hillerod. English document, cover letter plus CV, one DOCX.
Layout follows master/PROTOKOL.md section 12: one column, no tables,
Calibri 10.5 pt, 2 cm margins, real heading styles and List Bullet.

Style choice (style_guard 3/3 mod #524):
  register : Planen paa tavlen
  aabning  : A (Placeringen: readiness afgøres i ugerne foer farst batch)
  struktur : Planen, kadencen, beslutningerne

User confirmations 27.12.2026 (ask_user):
  combination products/device development: adjacent only (equipment for
  pharmaceuticals). Tech transfer: commissioning handover only, formal
  tech transfer NOT confirmed. Validation beyond IQ/OQ/PQ: yes.
  Finished-product operations: yes, in operation/production.
  Influence without being the deepest expert: yes, led such projects.
  Agile rituals in practice: yes.
All written as general experience, no employer or period tied to the
confirmations. Boundaries are stated plainly in letter and CV.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_NovoNordisk_ProjectManager.docx")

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
            rpr2 = hrpr
            rpr2.append(hrfonts)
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
                 "Project Manager",
                 "NPI & TDI, Finished Product Manufacturing Science and Technology (FPMSAT)",
                 "Drug Product Manufacturing Excellence",
                 "Hiller\u00f8d"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Hiring Manager,", space_after=8)

    para(doc,
         "A combination product becomes ready for production long before the first "
         "batch runs. Readiness is decided in the weeks when product development, "
         "device development and the manufacturing site still keep separate plans "
         "for the same project. A dependency nobody owns becomes a delay somebody "
         "else discovers at the milestone review. Work in New Product Introduction sits in that gap: one "
         "integrated plan, a cadence people can trust and decisions that stay visible "
         "until they are closed. People across development and manufacturing should "
         "never have to guess what happens next, when it happens or why.")

    h1(doc, "One plan across development and manufacturing")

    para(doc,
         "An integrated project plan earns its place when a project manager in "
         "Hiller\u00f8d, a device specialist and an engineer at a manufacturing site "
         "can open the same page and see the same project. Scope sits beside "
         "milestones. Workstreams carry responsibilities, risks and critical "
         "dependencies in plain sight. At Novo Nordisk I followed 37 concurrent "
         "CAPEX projects on progress, economy, risks and resources, with monthly "
         "reporting to management. The habit that mattered most was boring: one "
         "current plan, updated on a fixed rhythm, instead of several polished "
         "copies that disagreed in silence. Dependency ownership was named per "
         "item, because a red milestone with a name gets help faster than an "
         "anonymous one. Interdependencies between workstreams were reviewed "
         "before they turned into waiting time at a site.")

    h1(doc, "Decisions with consequences on the table")

    para(doc,
         "Most project forums do not lack information. They lack a decision. An "
         "issue arrives as a problem statement, people talk around it for an hour "
         "and the same issue returns next month with a new date. My way of bringing "
         "an issue forward is to write the consequence, two realistic options and "
         "a recommendation on one page. Technical specialists keep ownership of "
         "the technical answer. Ownership of the decision path stays with the "
         "project manager: who decides, by when, and what happens if nobody "
         "decides. Steering group work has taught me that a clear recommendation "
         "respects the specialists in the room more than a long summary does. "
         "Competing priorities between workstreams and sites land in the same "
         "forum, with resource needs stated plainly. Matrix work across two "
         "organisations at Data Power runs on one shared plan, written priorities "
         "and follow up on commitments instead of personal memory.")

    h1(doc, "Readiness before the milestone")

    para(doc,
         "Manufacturing readiness rarely fails at the milestone review. It fails "
         "earlier, in an equipment slot that was never booked, a qualification "
         "step nobody scheduled, or a validation activity discovered after design "
         "freeze. Planning around equipment readiness and process readiness "
         "belongs inside the integrated plan, tied to the milestones it feeds. "
         "CIP/SIP systems, tanks, process piping and instrumentation were "
         "commissioned and tested under GMP at Novo Nordisk, with FAT/SAT inside "
         "IQ/OQ/PQ qualification and zero critical deviations at handover. "
         "Validation activities beyond qualification belong in the same structure. "
         "Two boundaries deserve plain words. Hands-on experience with combination "
         "products and medical device development is adjacent in my background: "
         "the equipment side of pharmaceutical manufacturing, including filling "
         "machines, autoclaves and analytical instruments, is where my hands-on "
         "years sit. Formal tech transfer ownership is likewise outside my "
         "background. Commissioning handover is the part I know from practice, and "
         "the receiving end of a transfer is often where plans break. Operation in "
         "finished-product manufacturing is familiar ground, so readiness questions "
         "can be asked from the production side of the table as well.")

    h1(doc, "Routines that leave room for the specialists")

    para(doc,
         "A growing pipeline needs a cadence more than it needs more meetings. A "
         "fixed weekly rhythm with the same short agenda beats a calendar full of "
         "status theatre. Decisions and agreed actions go into one log, reviewed "
         "at the start of the next meeting instead of reconstructed from memory. "
         "Agile rituals such as daily stand-ups, sprint planning and retrospectives "
         "serve the same purpose: short loops, visible blockers, lessons written "
         "down while they are fresh. Standard Work helps where the same task "
         "repeats across projects. Structure should also leave room for the "
         "flexible, creative colleague described in the advertisement. Specialists "
         "need uninterrupted time for design work and trial planning, and a plan "
         "that protects that time earns more trust than a plan that only chases "
         "status. Conflict between sites over the same specialist or the same "
         "equipment window is normal in a manufacturing network. Naming the conflict early, with "
         "consequences on the table, keeps it technical instead of personal.")

    h1(doc, "AI tools where planning overhead is real")

    para(doc,
         "Project planning loses hours to duplicated status writing, stale copies "
         "of the same list and manual follow-up across sites. AI tools can remove "
         "part of that overhead. At ELOHVAC, AI tools for tender calculation, "
         "schedules, quality checklists and KPI dashboards lifted productivity by "
         "more than 40%. The same approach fits an integrated project plan: one "
         "structured data set for scope, milestones, risks and decisions, drafting "
         "help from Claude Code and final judgement on definitions kept by people. "
         "A small prototype comes first, built in Excel and tested with the team "
         "that will live in it. Python takes over when the data grows beyond a "
         "comfortable scroll. Savings from fewer late changes can be measured per "
         "project: avoided rework hours, fewer expedited shipments and less trial "
         "material written off. Fewer rushed transports and fewer scrapped trial "
         "batches also cut emissions as a side effect worth counting. Those numbers "
         "belong in a follow-up with the sites, not in a promise made before the "
         "baseline exists.")

    h1(doc, "The first 90 days")

    para(doc,
         "Days 1 to 30: I map the current pipeline with the project teams, Drug "
         "Delivery Innovation colleagues, engineering, Quality and the "
         "manufacturing sites. Existing plans, forums and decision routes go into "
         "one overview, together with a first integrated plan view covering scope, "
         "milestones, responsibilities, risks and critical dependencies. A RACI "
         "draft and a weekly cadence are agreed with the team lead. Days 31 to 60: "
         "readiness reviews tied to milestones cover equipment and process "
         "readiness, qualification and validation steps. The decision log and the "
         "follow-up list on commitments run every week, and issues reach the right "
         "project forum with a recommendation attached. Days 61 to 90: routines "
         "are tightened from the first retrospective, and the AI-supported plan "
         "prototype is tested with real project data under human control. At day 90 "
         "the measures are plain: decisions overdue, risks without an owner, "
         "milestones moved without a recorded reason. Targets are agreed with the "
         "team lead. Structure then does its quiet job: people know what needs to "
         "happen, when, and why.")

    para(doc,
         "Three artefacts make the first 90 days checkable: a pipeline map with "
         "phase, next milestone and named project owner per project, a decision "
         "log with one row per decision (issue, consequence, options, "
         "recommendation, decision owner, follow-through date) and a readiness "
         "sheet per milestone for equipment readiness, process readiness, "
         "qualification steps and validation activities. Decision rows are "
         "reviewed at the start of the weekly forum, and overdue rows keep their "
         "owner until closed. Draft status text for the forum comes from those "
         "rows with AI support, and people correct definitions and priorities "
         "before anything is shared. A new colleague also shadows one project "
         "forum and one readiness review in the first month, so routines become "
         "visible habits instead of a folder of intentions. Retrospectives at "
         "day 30, 60 and 90 compare the plan with what actually happened, and "
         "one routine improvement per retrospective goes into Standard Work.")

    para(doc,
         "I live in M\u00e5l\u00f8v, and Hiller\u00f8d is a straightforward commute for a role "
         "based there. Danish is my native language, and my working English is "
         "professional. I would welcome a conversation about what the pipeline "
         "needs first.")

    para(doc, "Kind regards", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profile")

    para(doc,
         "Project manager for complex, cross-functional projects in product "
         "development and manufacturing, with a structured, process-oriented "
         "approach to plans, responsibilities and dependencies. Documented "
         "delivery includes 37 concurrent CAPEX projects at Novo Nordisk under "
         "GMP and matrix leadership across two organisations at Data Power. Daily "
         "work connects technical specialists, engineering, Quality and "
         "manufacturing sites so milestones, risks and decisions stay visible "
         "from development towards production readiness.")

    h1(doc, "Priorities and Approach")

    bullet(doc,
           "Build and maintain integrated project plans covering scope, milestones, "
           "workstreams, responsibilities, risks and critical dependencies. One "
           "current plan view replaces parallel copies that disagree in silence. "
           "At Novo Nordisk, 37 concurrent CAPEX projects were followed on "
           "progress, economy, risks and resources in one structure, with monthly "
           "reporting to management.")
    bullet(doc,
           "Coordinate activities between product development, device development, "
           "technical specialists and manufacturing sites to support "
           "industrialisation and production readiness. Dependency ownership is "
           "named per item, and interdependencies between workstreams are reviewed "
           "before they become waiting time. My own ground next to device work is "
           "equipment for pharmaceutical manufacturing, including filling machines, "
           "autoclaves and analytical instruments.")
    bullet(doc,
           "Stakeholder coordination starts with deliverables and resource needs "
           "agreed in the open. Commitments are followed up in a weekly list with "
           "names and dates, so interdependencies stay transparent. Competing "
           "priorities are settled in the project forum where consequences are "
           "visible. Matrix leadership across two parallel organisations at Data "
           "Power runs on written priorities instead of personal memory.")
    bullet(doc,
           "Support planning around equipment readiness and process readiness tied "
           "to milestones: FAT/SAT, IQ/OQ/PQ qualification, validation activities "
           "beyond qualification and handover into operation. Commissioning "
           "handover at Novo Nordisk closed with zero critical deviations under "
           "GMP. Formal tech transfer ownership sits outside my background, and "
           "the receiving site is treated as a named owner from the start.")
    bullet(doc,
           "Bring issues and recommendations to the appropriate project forums, "
           "facilitate decisions and follow through on agreed actions. The issue "
           "page carries the consequence, realistic options and a recommendation, "
           "while technical specialists keep ownership of the technical answer. "
           "Influence technical teams without being the deepest expert is a working "
           "form I have led projects with.")
    bullet(doc,
           "Improve project routines and ways of working through a fixed weekly "
           "cadence, one decision and action log and short retrospectives. Agile "
           "rituals such as daily stand-ups, sprint planning and retrospectives "
           "keep blockers visible in cross-functional teams. Conflicts over "
           "specialists and equipment windows are named early and settled with "
           "consequences on the table.")
    bullet(doc,
           "Apply AI tools to project planning where duplicated status writing "
           "eats time. AI tools for calculation, schedules and KPI dashboards "
           "lifted productivity by more than 40% at ELOHVAC, with the same "
           "measurement discipline carried into new projects. A prototype "
           "integrated plan view is built small first and tested with users, with "
           "human judgement kept on definitions and priorities.")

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
    _first = bullet(doc,
           "CIP/SIP systems, tanks, process piping and instrumentation commissioned and tested in a GMP environment, with FAT/SAT inside IQ/OQ/PQ qualification.")
    _first.paragraph_format.keep_with_next = True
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
         "Project management methods: PRINCE2 (certified), integrated project plans, "
         "milestone planning, project risks, risk logs, RACI, OKR, Balanced Scorecard, stakeholder "
         "coordination and communication skills, steering group reporting, decision "
         "logs and follow-up on commitments.")
    para(doc,
         "Planning and collaboration tools: MS Project, Excel and Power Query, "
         "Power BI, SAP ERP, CMMS and Dalux FM. Agile rituals in daily project "
         "practice, including daily stand-ups, sprint planning and retrospectives.")
    para(doc,
         "Readiness and quality: FAT/SAT, IQ/OQ/PQ qualification, validation "
         "activities beyond qualification, commissioning and handover, GMP "
         "documentation under FDA and EMA audits, Standard Work, PDCA and 5S. "
         "Experience from operation in finished-product manufacturing and from "
         "pharmaceutical manufacturing projects.")
    para(doc,
         "Digital tools and AI: Python, SQL, Claude Code and Claude API used daily "
         "for planning support, calculations, dashboards and prototype building, "
         "with human control of definitions and data.")
    para(doc,
         "Languages and base: Danish (native), English (professional), Persian "
         "(native). Based in M\u00e5l\u00f8v with Hiller\u00f8d as workplace.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Project Manager (NPI), Novo Nordisk: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
