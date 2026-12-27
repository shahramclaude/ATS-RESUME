#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_NovoNordisk_ProjectManagerOperations.py
Novo Nordisk - Project Manager - Operations, Drug Product Manufacturing
Excellence, Lyngby (req 349798). English document, cover letter plus CV,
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

OUT = os.path.join("output", "Shahram_Ajloo_NovoNordisk_ProjectManagerOperations.docx")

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
                 "Project Manager-Operations",
                 "Drug Product Manufacturing Excellence",
                 "Lyngby"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Hiring Manager,", space_after=8)

    para(doc,
         "06.30 at the shop floor board, yesterday's losses are already on the "
         "table: stop minutes, changeover waiting, scrap from the first trial "
         "runs. Data points at where time was lost. Operators sitting around the "
         "board know why. An improvement assignment starts in that conversation, "
         "with performance data in one hand and shop-floor experience in the "
         "other. Diagnosis through implementation and measurable delivery is one "
         "chain of work, and each link needs the people who run the line involved "
         "before decisions harden.")

    h1(doc, "Diagnosis close to production")

    para(doc,
         "Get close to production means standing where bottlenecks form, not only "
         "reading the weekly report. Work goes directly with manufacturing sites "
         "and shop-floor teams to understand operational challenges and identify "
         "bottlenecks, losses and improvement opportunities, then those findings "
         "are checked against performance data line by line. Capacity models I "
         "build myself in Excel, with throughput, buffers and changeover times as "
         "the core variables. Python takes over when scenario questions grow "
         "beyond a comfortable spreadsheet. Process maps are drawn with the "
         "operators who run the steps, because a map drawn in an office misses "
         "the informal queues that eat capacity every shift. Qualitative findings "
         "from the floor and quantitative findings from the data settle into one "
         "diagnosis. Lean and Six Sigma methods are applied in practice where the "
         "problem fits, with PDCA as the default loop and root cause work with "
         "A3 and 5 Whys when faults repeat.")

    h1(doc, "From findings to roadmaps")

    para(doc,
         "Complex findings only earn their keep when they become clear actions. "
         "Each finding ends as an implementation roadmap item with an owner, a "
         "date and a measurable effect expected. Stakeholders across "
         "manufacturing, engineering, quality, supply chain and site leadership "
         "influence the roadmap early, so execution does not meet resistance that "
         "planning created. Progress, risks and outcomes are communicated in the "
         "weekly rhythm of the assignment, with numbers stated plainly. Delivery "
         "work at ELOHVAC ran this way inside customer operations: analysis "
         "first, changes agreed with the people on site, results followed up "
         "after handover. AI tools for calculation, schedules and KPI dashboards "
         "lifted productivity by more than 40% there. Measurement discipline "
         "carried into Biofos operation, where a PDCA programme cut energy costs "
         "by 40% against the earlier baseline. Savings from fewer changeover "
         "losses, less scrap and shorter waiting can be counted the same way per "
         "assignment: baseline first, follow-up after implementation, no "
         "percentages promised in advance.")

    h1(doc, "Ramp-up towards stable target performance")

    para(doc,
         "Operational readiness is settled before a line produces its first "
         "sellable batch. Equipment, staffing, materials, procedures and an "
         "escalation route with names belong on one readiness list per start-up "
         "milestone. Ramp-up towards stable target performance is then followed "
         "weekly, with output, quality and stop reasons counted per shift. Gaps "
         "per week get attributed to causes instead of averaged away. "
         "Commissioning work at Novo Nordisk under GMP closed with zero "
         "critical deviations at handover, and ramp-up towards target "
         "performance has been driven as part of start-up work. Cross-functional "
         "operational transformation assignments have been led as main "
         "responsible, with technicians, engineers and specialists under one "
         "plan. A dedicated assignment of six to twelve months suits that "
         "rhythm. Travel of up to 50% globally is fine, including longer stays "
         "around a start-up or a ramp-up. Lyngby as base is straightforward from "
         "my home in M\u00e5l\u00f8v.")

    h1(doc, "Implementation that survives the assignment")

    para(doc,
         "Embed sustainable changes means the improvement still stands three "
         "months after the assignment ends. Standard Work written with "
         "operators, short training at the line and follow-up measures on the "
         "weekly board keep a change alive. Conflicts between functions get "
         "settled with data on the table and consequences stated, which keeps "
         "disagreements technical instead of personal. Teams of technicians and "
         "engineers stay motivated when early wins are measured and credited to "
         "the shop floor that produced them. Fewer rushed transports, less "
         "scrapped material and less waiting between steps also reduce emissions "
         "per produced unit, and those effects can be quantified per assignment "
         "rather than advertised. At the end of an assignment the measures are "
         "plain: capacity gained, losses removed, target performance reached, "
         "plus open points with owners and dates where the work honestly "
         "continues.")

    h1(doc, "The first 90 days")

    para(doc,
         "Days 1 to 30: I join the site assignment full time, walk the line with "
         "shop-floor teams across shifts and build the baseline: performance "
         "data, process maps and capacity model version one. Quick losses with "
         "clear owners go on the roadmap immediately. Days 31 to 60: improvement "
         "scenarios are tested in one pilot area, implementation roadmaps carry "
         "owners and dates, and the first measurable delivery is followed up "
         "against baseline. Days 61 to 90: execution widens to the full area, "
         "readiness and ramp-up steps are followed towards stable target "
         "performance, and Standard Work plus training embed the changes with "
         "the site team. A small dashboard prototype shows capacity, losses and "
         "roadmap status per owner. Excel is enough for version one. Python "
         "supports the analysis when data volume grows. Claude Code helps build "
         "and test dashboard prototypes, and final judgement on definitions "
         "stays with people. At day 90 the numbers speak for themselves: "
         "bottlenecks addressed, losses removed, and open points stated with "
         "owners rather than opinions.")

    para(doc,
         "Three artefacts make the first 90 days checkable at the site: a "
         "baseline sheet with capacity, losses and stop reasons per shift for "
         "the constrained area, a roadmap board with owner, date and expected "
         "measurable effect per item, and a readiness list per start-up "
         "milestone. The pilot area for days 31 to 60 is chosen where a "
         "bottleneck can be measured within weeks, not where the problem is "
         "merely most visible. Follow-up continues after the assignment phase "
         "through weekly measures on the site board, with deviations attributed "
         "to causes instead of hidden in averages. A shop-floor team member "
         "shadows the diagnosis in week one and the pilot in month two, so "
         "knowledge stays with the site when the assignment moves on.")

    para(doc,
         "Based in M\u00e5l\u00f8v with Lyngby as workplace, the daily base is simple. "
         "The assignments ask for presence where production runs, and that is "
         "where my work fits best. I would welcome a conversation about the next "
         "assignment.")

    para(doc, "Kind regards", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profile")

    para(doc,
         "Project manager for operational improvement in manufacturing, with "
         "hands-on diagnostic work close to production and measured delivery "
         "after implementation. Documented results include productivity lifted "
         "by more than 40% with AI-supported planning tools at ELOHVAC and "
         "energy costs cut by 40% through a PDCA programme measured against "
         "baseline. Daily work connects shop-floor teams, engineering, Quality "
         "and site leadership, substantially dedicated to one assignment at a time.")

    h1(doc, "Priorities and Approach")

    bullet(doc,
           "Take ownership of operational improvement initiatives from diagnosis "
           "through implementation and measurable delivery. Baseline first with "
           "performance data and shop-floor findings, then roadmaps with owners "
           "and dates. Cross-functional operational transformation assignments "
           "have been led as main responsible, with practical results followed "
           "up after handover.")
    bullet(doc,
           "Drive operational readiness and ramp-up of new production lines "
           "towards stable target performance. Readiness per milestone covers "
           "equipment, staffing, materials, procedures and escalation routes. "
           "Ramp-up curves are followed weekly on output, quality and stop "
           "reasons, with gaps attributed per week instead of averaged away.")
    bullet(doc,
           "Work directly with manufacturing sites and shop-floor teams to "
           "understand operational challenges and identify bottlenecks, losses "
           "and improvement opportunities. Floor walks across shifts sit beside "
           "performance data in the diagnosis. Standard Work and PDCA embed "
           "fixes with the teams that run the line.")
    bullet(doc,
           "Analyse performance data and develop capacity models, process maps "
           "and improvement scenarios. Capacity models are built in Excel. "
           "Python takes over for larger scenario work. Throughput, buffers "
           "and changeover times carry the core variables.")
    bullet(doc,
           "Turn analysis into implementation roadmaps, drive execution and "
           "embed sustainable changes. Each roadmap item has an owner, a date "
           "and an expected measurable effect. Follow-up measures show whether "
           "the change survived normal production weeks after the assignment "
           "ends. Complex findings become clear actions on one page.")
    bullet(doc,
           "Influence cross-functional stakeholders across manufacturing, "
           "engineering, quality, supply chain and site leadership. Progress, "
           "risks and outcomes are communicated in one weekly rhythm with "
           "numbers stated plainly. RACI settles decision rights before "
           "execution starts, and stakeholder management keeps sites aligned "
           "across the global manufacturing network.")
    bullet(doc,
           "Bring a hands-on, resilient and results-oriented approach with "
           "willingness to work on the shop floor. Travel globally up to 50% "
           "is fine, including longer stays around start-up and ramp-up. "
           "Operations consulting delivery combined with pharmaceutical "
           "manufacturing experience covers regulated production at Novo "
           "Nordisk and customer operations at ELOHVAC and Data Power.")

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
         "Operational excellence: Lean and Six Sigma applied in practice (PDCA, "
         "A3, 5 Whys, Ishikawa), Standard Work, 5S, operational improvement and "
         "operational transformation delivery, OEE, MTBF and MTTR follow-up.")
    para(doc,
         "Analysis and planning tools: Excel and Power Query for capacity "
         "models, Python and SQL for larger analyses, Power BI dashboards, MS "
         "Project, SAP ERP, CMMS and Dalux FM. Claude Code used for prototype "
         "building and analysis support with human control of definitions.")
    para(doc,
         "Project and stakeholder skills: PRINCE2 (certified), implementation "
         "roadmaps, RACI, decision logs, communication skills, collaboration "
         "skills, stakeholder management, professional proficiency in English and "
         "analytical, quantitative and qualitative problem-solving skills.")
    para(doc,
         "Languages and base: Danish (native), English (professional), Persian "
         "(native). Based in M\u00e5l\u00f8v, Lyngby as workplace, travel globally up "
         "to 50% accepted.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Project Manager - Operations, Novo Nordisk: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
