#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_NovoNordisk_EquipmentScientist.py
Novo Nordisk - Equipment Scientist, Equipment & Facilities, CMC Drug Product
Development, Maloev. English document, cover letter plus CV, one DOCX.
Layout follows master/PROTOKOL.md section 12: one column, no tables,
Calibri 10.5 pt, 2 cm margins, real heading styles and List Bullet.

Style choice (style_guard 3/3 mod #523):
  register : Ready before 08.00
  aabning  : H (dagsforloebet, fire tidspunkter som bevis)
  struktur : URS, FAT/SAT, qualification, handover, daily operation

User confirmations 27.12.2026 (ask_user, all yes): filling machines and
autoclaves, analytical instruments and PAT, URS work, SOP ownership,
daily work with electrical drawings, instrumentation drawings and P&IDs,
formulation/process development trial input and end-to-end equipment
ownership. No employer or period was specified, so these points are
written as general experience, not tied to a named job in the CV.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_NovoNordisk_EquipmentScientist.docx")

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
                 "Equipment Scientist",
                 "Equipment & Facilities, CMC Drug Product Development",
                 "M\u00e5l\u00f8v"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Frederik Vogel,", space_after=8)

    para(doc,
         "07.10. The laboratory door opens, and the first experiment of the day is already "
         "waiting on equipment. A tank needs its cleaning status confirmed. A filling machine "
         "waits for its last calibration check. An analytical instrument sits with one open "
         "point from qualification. Experiments do not wait for paperwork. As the Injectable "
         "Sandbox grows and laboratory workloads rise, that morning moment is decided weeks "
         "earlier, when FAT points are closed and calibration dates are visible. The last "
         "piece is an operating instruction that matches the equipment in the room. Done "
         "well, the equipment is ready for use and the scientist can start.")

    h1(doc, "From process need to requirement")

    para(doc,
         "Most equipment problems start before purchase. A scientist describes a process. "
         "The supplier hears a machine. Scale-up then exposes the gap between the two. My "
         "first step on a new request is a short workshop with the development scientists "
         "who will run the equipment. We write down the process range, the product contact, "
         "the cleaning method and the utilities available. The future scale takes part in "
         "the same conversation, not as an afterthought in year two. Options are weighed on "
         "performance in the actual process, usability for technicians early in the morning, "
         "and what the equipment can grow into. A RACI sheet settles who decides, who tests "
         "and who operates after handover. That order of work follows the customer "
         "implementations I have led from requirements to handover, where acceptance "
         "criteria were agreed before the build started. Requirements first, purchases second.")

    h1(doc, "FAT/SAT, qualification and a clean handover")

    para(doc,
         "Travel to a FAT should never be the first time acceptance criteria meet the "
         "equipment. Criteria come before travel. Witness points, documentation needs and "
         "the handling of deviations belong in one short plan that the vendor has seen "
         "before the test day. At Novo Nordisk I commissioned process equipment including "
         "CIP/SIP systems, tanks, process piping and instrumentation under GMP. FAT and "
         "SAT work sat inside IQ/OQ/PQ qualification, and handover closed with zero "
         "critical deviations. Calibration and verification of instruments get their own "
         "plan in the handover pack, with intervals and responsibility named. Open issues "
         "get an owner and a date. The operating instruction is tested by the technician "
         "who will use it on a normal Tuesday. The engineer who bought it is welcome to watch.")

    h1(doc, "Maintenance, service and the week where everything collides")

    para(doc,
         "Equipment reliability is rarely lost in one breakdown. Small windows slip away "
         "quietly. A trial week collides with a maintenance slot, and the scientist hears "
         "about it too late. Each week starts with a short readiness round with laboratory "
         "technicians and the service partners involved. Upcoming trials, due calibrations "
         "and open faults go on one board. Service windows are booked before the trial "
         "week locks. When a fault repeats, the team works the cause with PDCA and stops "
         "at the first fix that sounds plausible. The numbers follow the same board, so a "
         "fault that returns every month stops looking like bad luck. A clash between a "
         "trial and a maintenance window is settled with the team lead before the week "
         "starts. The scientist gets the reason early. The technician gets a realistic "
         "slot. Technicians also take part in upgrade choices for equipment they will "
         "maintain themselves. Ownership grows when the users help choose.")

    h1(doc, "Trial planning, scale-up and documentation")

    para(doc,
         "Limits belong in trial planning, not in the trial report. Know the "
         "limits early. Each key item of equipment gets a one page capability sheet. "
         "Operating range, hard limits, cleaning status and utilities go on it. Scale-up "
         "needs sit beside those facts, from larger volumes to cleaning coverage and "
         "filling accuracy. I have contributed equipment input to formulation and process "
         "development trials on operating ranges and scale-up questions. Early input lands "
         "better, before the trial protocol is fixed. In one month the work can move from "
         "tanks and CIP systems to filling machines and autoclaves. Analytical instruments "
         "and PAT questions sit in the same portfolio, close to the people who use the "
         "equipment.")

    para(doc,
         "Documentation earns its place when it prevents a phone call. An SOP that "
         "describes last year's equipment creates workarounds by Friday. Ownership per "
         "instruction is agreed first, then the most used instructions are reviewed with "
         "the people who follow them daily. Steps that no longer match the equipment come "
         "out. Safety information is checked against the current risk assessment at the "
         "same time. Standard Work helps where the same task repeats across laboratories, "
         "because one clear sequence beats local habits that drift apart. Two efficiency "
         "gains are worth measuring early. Bundled vendor witness days reduce repeat "
         "travel and waiting time between FAT and installation. CIP and autoclave cycle "
         "loads are another place to look, where load planning can cut utilities and "
         "consumables without touching product quality. I would set a baseline for energy "
         "and water per run before promising any saving. Measure first, promise later.")

    h1(doc, "The first 90 days")

    para(doc,
         "Days 1 to 30: I map the equipment in my portfolio with the scientists and "
         "technicians who use it. Qualification status, open FAT and SAT points, "
         "calibration due dates and service partners go into one list. I also note which "
         "equipment has no named owner today and which service contracts nobody has "
         "opened since signing. Gemba rounds in the laboratories show where waiting "
         "time actually happens. Waiting time tells the truth. Days 31 to 60: the "
         "requirement workshop rhythm is in place for new requests. FAT plans carry "
         "acceptance criteria agreed before travel. Vendors get one contact route and "
         "one document list, so FAT evidence lands in the same file structure every "
         "time. The readiness board runs weekly, and the first handover pack follows "
         "the agreed format. Days 61 to 90: capability sheets cover the busiest "
         "equipment. Service windows sit in the trial calendar instead of beside it. "
         "The first SOP simplification is tested with users. At day 90 the measures "
         "are plain: overdue calibrations, ageing open points and trials delayed by "
         "equipment. Targets for those numbers are agreed with the team lead. A small "
         "dashboard prototype then shows qualification status, calibration due dates "
         "and open points by owner. The prototype takes its fields from the "
         "calibration list and the service log, with one owner per row. Excel is "
         "enough for version one. Python takes over when the lists grow beyond a "
         "comfortable scroll. I use Claude Code to build and test the prototype, and I "
         "keep the final judgement on definitions myself. A growing team of around 15 "
         "also needs a named buddy for new colleagues. New colleagues also shadow a "
         "FAT and a service visit in month one, so the equipment stops being theory. "
         "Real responsibility from day one works best with an experienced colleague "
         "beside the new equipment owner.")

    para(doc,
         "From M\u00e5l\u00f8v, that trip is short. The role asks for time spent in the "
         "laboratories and the pilot facility, close to users. That suits the way I work best, on the floor "
         "where the equipment stands. I can come by for a talk when it suits you.")

    para(doc, "Kind regards", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profile")

    para(doc,
         "Technical owner for laboratory and pilot equipment from the first idea to "
         "stable daily operation. Brings commissioning experience from Novo Nordisk "
         "under GMP, covering 37 concurrent CAPEX projects, FAT/SAT and IQ/OQ/PQ with "
         "zero critical deviations at handover. Daily work stays close "
         "to scientists, technicians and vendors, with calibration, maintenance and "
         "documentation kept ready for the next trial.")

    h1(doc, "Priorities and Approach")

    bullet(doc,
           "Ready equipment is checked before the trial week, not discovered missing on "
           "the morning. A weekly readiness round with technicians puts due calibration, "
           "open faults and cleaning status on one board. Waiting helps no experiment. "
           "That habit follows my maintenance work at Biofos, where critical equipment "
           "ran around the clock.")
    bullet(doc,
           "A new equipment request starts in the laboratory with the scientists who "
           "will run it. Process range, product contact, cleaning and utilities are "
           "written as user requirements before vendors are approached. Options are "
           "scored on performance, usability and the scale-up path. RACI settles "
           "decision rights early. My customer work at Data Power ran this way from "
           "requirement to handover.")
    bullet(doc,
           "FAT travel happens after acceptance criteria are agreed, never as a first "
           "meeting with the criteria. Witness points and deviation handling sit in the "
           "FAT plan. Open issues close with an owner and a date. At Novo Nordisk, "
           "FAT/SAT and IQ/OQ/PQ under GMP closed with zero critical deviations at "
           "handover.")
    bullet(doc,
           "Service windows are booked into the trial calendar with technicians and "
           "external partners. Repeat faults go through PDCA with the people who saw "
           "the fault first. CMMS records, calibration intervals and spare parts "
           "decide the next step, not memory. Biofos shift work and ELOHVAC service "
           "agreements taught me that rhythm.")
    bullet(doc,
           "Limits are written down before a trial protocol locks. Operating "
           "ranges, cleaning status and utility needs travel with the trial plan. "
           "Formulation and process development questions get equipment input early, "
           "while ranges can still move. Tanks, CIP systems, filling machines, "
           "autoclaves and analytical instruments have all been part of my equipment work.")
    bullet(doc,
           "Instructions describe the equipment standing in the room today. Owners "
           "review the most used SOPs with laboratory technicians, and safety "
           "information follows the current risk assessment. Standard Work removes local "
           "variations where the same task repeats. Documentation that stays current "
           "also saves money, because fewer repeat questions and fewer workarounds "
           "reach the trial week.")
    bullet(doc,
           "A growing team needs clear ownership more than new meetings. Each colleague "
           "gets named equipment, a buddy for the first weeks and a weekly 1:1 at the "
           "start. Conflicts between trials and maintenance windows are settled with "
           "the team lead before the week begins. Efficiency work starts with bundled "
           "FAT days and measured CIP and autoclave loads, so savings show in energy, "
           "water and waiting time instead of promises. I have coordinated teams from "
           "8 to 25 technicians, engineers and specialists across my roles.")

    h1(doc, "Experience")

    para(doc, "Data Power Consultant ApS \u00b7 Copenhagen \u00b7 CTO for the AI Department and authorised marine engineer, responsible for electrical engineering and ventilation",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 to present \u00b7 full P&L responsibility \u00b7 carried the electrical activities from ELOHVAC forward from November 2026",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Led an AI department of 4 to 10 people, with matrix leadership across two parallel organisations and one shared plan.")
    bullet(doc,
           "Customer implementations of technical and industrial applications ran from requirements and architecture to commissioning, documentation and handover for customer operation.")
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
           "AI tools for tender calculation, schedules, quality checklists and KPI dashboards lifted productivity by more than 40%.")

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
    para(doc, "Refrigeration and Air Conditioning (AMU), Mercantec, 2021",
         space_after=3)
    para(doc, "HF, Mathematics and Physics, VUC, 2012-2017",
         space_after=3)
    para(doc, "PRINCE2 Certified Project Leader, AXELOS/PeopleCert",
         space_after=3)
    para(doc, "STCW certificates (A-III/1, VI/5, VI/6, VI/6-1, V/1-1, V/1-2), Danish Maritime Authority, 2021-2023",
         space_after=3)

    h1(doc, "Skills")

    para(doc,
         "Qualification and ownership: process equipment ownership from planning to stable "
         "daily operation, user requirements, equipment specifications including URS, "
         "FAT/SAT, installation, IQ/OQ/PQ qualification, calibration and verification, "
         "handover, operating instructions and follow-up on open issues, plus equipment upgrades.")
    para(doc,
         "Types and instrumentation: tanks, CIP/SIP systems, filling machines, "
         "autoclaves, analytical instruments, PAT, process piping, pumps, valves and "
         "sensors. Daily reading of electrical drawings, instrumentation drawings and "
         "P&IDs. Automation through SCADA, SRO, PLC and BMS/CTS.")
    para(doc,
         "Maintenance, technical projects and service: preventive and corrective maintenance planning, "
         "coordination with technicians and vendors, troubleshooting and root "
         "cause analysis, spare parts availability, MTBF, MTTR and OEE follow-up, CMMS, "
         "project planning with MS Project, PRINCE2, RACI and 30/60/90 planning.")
    para(doc,
         "Quality and documentation: GMP and GxP work in pharmaceutical production, SOP ownership, equipment "
         "documentation, safety information, risk assessment, LOTO and APV, Standard "
         "Work, 5S and PDCA.")
    para(doc,
         "Digital tools and leadership: Excel and Power Query, Power BI, Python, SQL, "
         "Claude Code and Claude API, SAP ERP, KPI dashboards, DCF and scenario "
         "analysis for investment decisions. Leadership through weekly rhythms, 1:1 "
         "talks, GROW, situational leadership and matrix coordination across "
         "technicians, engineers and vendors. Languages: Danish (native), English "
         "(professional), Persian (native).")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Equipment Scientist, Novo Nordisk: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
