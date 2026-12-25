#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Everllence_FunctionalTeamCoordinator_OperationalQuality.py
Everllence (formerly MAN Energy Solutions) — Functional Team Coordinator, Operational Quality
& Measuring, Copenhagen SV (Job ID 14429). English document.

Stilvalg (kørt gennem style_guard, 3/3 skift mod #495):
  register : Målekæden (tolerance -> måleværktøj -> kalibrering -> dokumentation)
  åbning   : AE (tolerancen: hundrededele af en millimeter og et spor nogen kan følge)
  struktur : Tolerance, gauge, record (+ de første 90 dage)

Leverance pr. brugerens spec: ÉN docx, én kolonne, ingen tabeller, Calibri 10,5 pt,
navn 17 pt fed, rigtige overskriftsstile, List Bullet, 2 cm margener, hårdt sideskift.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Everllence_FunctionalTeamCoordinator_OperationalQuality.docx")

NAME = "Shahram Ajloo"
CONTACT = "+45 93 99 95 14 | ajlooshahram@gmail.com | Måløv, Denmark | linkedin.com/in/shahramajloo"
CONTACT_CV = "Måløv, Denmark · ajlooshahram@gmail.com · +45 93 99 95 14 · linkedin.com/in/shahramajloo"


# ---------------------------------------------------------------- styles ----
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

    for hname, size, before, after in (("Heading 1", 12, 14, 4),
                                       ("Heading 2", 12, 10, 3)):
        h = st[hname]
        h.font.name = "Calibri"
        h.font.size = Pt(size)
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
                hrpr.remove(el)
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


def h2(doc, text):
    pg = doc.add_paragraph(text, style="Heading 2")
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


# --------------------------------------------------------------- letter ----
def letter(doc):
    name_block(doc)

    para(doc, "25 December 2026", space_after=8)
    for line in ("Everllence Denmark A/S",
                 "In House Production 2 Stroke Copenhagen",
                 "Teglholmsgade 41",
                 "2450 København SV, Denmark"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Hiring Manager,", space_after=8)

    para(doc,
         "A fuel injection component for a two-stroke engine is judged in hundredths of a "
         "millimetre, and the judgement has to hold on the night shift as well as on the day "
         "shift. That is the part of this role I recognise: the measurement is only worth "
         "something if the number, the gauge and the calibration record tell the same story "
         "three shifts in a row, and if the person who reads it next week can follow how it was "
         "reached.")

    para(doc,
         "Your market is moving towards fuels the component has to survive: more than 225 orders "
         "for the methanol engine, the ME-LGIP platform past 100 orders in 2026 alone, ammonia in "
         "commercial operation on a Pacific crossing in December, ethanol two-stroke engines "
         "selected for twelve new bulk carriers. Every one of those platforms puts new demands on "
         "the fuel injection system, and the quality organisation carries part of that burden "
         "before a single engine runs on the test bed. A weak measurement shows up months later, "
         "in a customer's engine, in a claim, or in a deviation nobody saw coming. The strategy "
         "behind those engines, \"Moving big things to zero\", only holds if the parts that go "
         "into them keep the tolerance they were designed for.")

    para(doc,
         "At the same time the site itself is on the move. The Valley in Trekroner takes the "
         "office, the academy and the social hub in 2027, production, logistics and the research "
         "centre in 2028, with the grounds finished in 2029. Measuring equipment, calibration "
         "status and quality documentation have to survive that move without a break in the "
         "traceability chain. In my experience that is a planning task, not a packing task, and it "
         "belongs with the person who coordinates the measuring function daily.")

    para(doc,
         "So I am applying for the role of functional team coordinator for Operational Quality & "
         "Measuring at Everllence rather than for "
         "a quality system role in general. Seven people, three shifts and a production "
         "organisation of about 190 is a size where the coordinator still knows every gauge by "
         "name, and where the quality culture is decided by what happens in the first hour after a "
         "deviation is found. Acting as the operational contact for quality-related matters is the "
         "part of the role that suits me, because it puts the coordinator where the decisions are "
         "actually made.")

    h2(doc, "Three shifts and one measuring chain")
    para(doc,
         "The chain is short and unforgiving: drawing tolerance, measuring method, gauge, "
         "calibration, record. I plan the daily work around that chain rather than around the "
         "task list. Every morning the questions are the same: who measures, with what, against "
         "which revision of the drawing, and where the result is recorded before the part leaves "
         "the station. In-line control and end-of-line "
         "measurement are two different disciplines, and the handover between them is where "
         "measurement disputes usually start. Production of fuel injection components for large "
         "ship engines is precision work in a semi-serial flow: few, large and expensive items, "
         "high-precision components with tight geometric tolerances, and a test or inspection step "
         "that cannot be moved to the end of the month.")

    para(doc,
         "Your posting names two of those control points, in line controls during machining and end of "
         "line measurements before the part is released. Reliable documentation and efficient "
         "workflows follow from appropriate team competencies, which is why the competence map is "
         "the first thing I would put on the wall rather than the last.")

    para(doc,
         "I have worked on the shop floor in three-shift and 24/7 operation, most directly as "
         "maintenance and operations manager on a plant that could not stop, with LOTO, risk "
         "assessment and near-miss reporting as everyday practice. Coordinating a measuring team "
         "across shifts is the same problem in a cleaner room: the standard has to be written so "
         "the night shift can apply it without phoning anyone, and the priorities have to be set "
         "before the queue builds, not after.")

    h2(doc, "Calibration is a promise with dates on it")
    para(doc,
         "I have been responsible for a calibration programme: intervals, traceability, approved "
         "laboratories, the decision on what gets calibrated how often, and the consequence when a "
         "gauge is found out of tolerance. The last part is the one that gets skipped. A gauge "
         "found out of tolerance is not a maintenance item. It is a question about every part "
         "measured since the previous calibration, and the answer has to be written down.")

    para(doc,
         "On the practical side I have set up instrumentation and calibrated measuring equipment "
         "myself, and worked to inspection and test plans where the acceptance criteria were fixed "
         "before the work started. CMM work I have done myself, and geometric dimensioning and "
         "tolerancing I read and interpret as part of production documentation rather than as a "
         "separate subject. When a drawing uses a datum system, the measuring method follows from "
         "it, and that is a conversation worth having with Design Engineering early.")

    h2(doc, "When a deviation comes back a second time")
    para(doc,
         "A recurring deviation is a signal that the first investigation stopped too early. I work "
         "8D as a sequence rather than a form: contain, describe, protect the customer, then find "
         "the root cause with 5 Why and Ishikawa, verify the cause with data, and only then choose "
         "the corrective action. Statistical process control and measurement system analysis "
         "(MSA and GR&R) belong in that work, because half of the recurring deviations I have seen were "
         "measurement variation rather than process variation. A gauge that repeats itself badly "
         "will produce a trend that means nothing.")

    para(doc,
         "Statistical quality methods are part of my daily work, and Q-DAS is the one system in "
         "your posting I have not used. I would expect to learn it quickly, because the method behind it is "
         "the part that takes years, and the software is the part that takes weeks.")

    h2(doc, "Corrective actions in someone else's department")
    para(doc,
         "Most corrective actions land on Production or Industrial Engineering, and they compete "
         "with a delivery plan. My way of working is to bring the data, the proposed action and the "
         "cost of not doing it in the same conversation, and then agree a date and an owner in "
         "writing. On 37 concurrent CAPEX projects in regulated production I coordinated actions "
         "across engineering, procurement and site organisations, and the lesson was consistent: "
         "an action without a named owner and a date is a wish. That work takes a proactive and "
         "structured approach, and the confidence to challenge existing practices, particularly "
         "when the practice belongs to another department.")

    para(doc,
         "Escalation belongs in the system rather than in a person. A ladder with thresholds, names and "
         "a review day "
         "means a slipping action moves up while there is still something to do about it, instead "
         "of being discovered in an audit six months later.")

    h2(doc, "Audit readiness is a Tuesday, not a week")
    para(doc,
         "I have worked with an ISO 9001-based quality management system and with documented "
         "project and process audits, including the follow-up that closes a finding. Readiness in "
         "my experience is a state, not an event: the documents are current because someone "
         "reviews them on a schedule, deviations are closed because the review happens weekly, and "
         "the auditor's question is answered from a record rather than from memory.")

    para(doc,
         "Deviation handling, CAPA and change control have been part of my daily work, and so has "
         "the discipline of writing a deviation so that a stranger can understand what happened. "
         "The discipline is also what makes an audit finding a two-hour conversation instead of a "
         "two-week project. The posting asks for someone who can strengthen our quality culture and "
         "ensure process compliance, and in daily life that is two habits: identifying weaknesses "
         "before an auditor does, and developing sustainable quality processes out of the "
         "findings.")

    h2(doc, "Seven people and a competence map")
    para(doc,
         "I lead through clarity rather than through control: a competence matrix on the wall, one "
         "named backup per critical task, training planned by quarter, and a short daily "
         "prioritisation with the shift. On a fourteen-person project team I introduced daily board "
         "meetings and bottleneck analysis, and delivery capacity rose with the same people, "
         "because the waiting became visible.")

    para(doc,
         "What I bring to a seven-person team is the habit of developing people rather than "
         "replacing them. Five electricians and three apprentices under me went through structured "
         "training and one-to-one conversations, and 25 highly specialised colleagues across "
         "functions were led without owning their reporting lines. Functional leadership without "
         "disciplinary authority is a familiar position, and it works when the priorities are "
         "explained and the standards are the same for everyone.")

    h2(doc, "The move to Trekroner")
    para(doc,
         "Relocating a measuring function is a project with a critical path. The list is short: "
         "equipment with calibration status and remaining intervals, a decision per instrument on "
         "recalibration before or after the move, environmental conditions in the new rooms "
         "verified before the first measurement, and documentation moved in the same sequence as "
         "the hardware. I "
         "have commissioned equipment and handed over installations to operations, including "
         "FAT and SAT, IQ, OQ and PQ under GMP requirements, and the pattern is the same "
         "everywhere: the hardware arrives first, the trust arrives later.")

    h2(doc, "The first ninety days")
    bullet(doc,
           "First 30 days: walk the chain for the three highest-volume components, read the "
           "deviation history for the last twelve months, map the competence matrix against the "
           "shift plan, and check the calibration status and remaining intervals of every gauge in "
           "the area.")
    bullet(doc,
           "By day 60: a prioritised list of the five recurring deviations with an 8D owner each, a "
           "measurement system check on the gauges behind the two largest disputes, a weekly review "
           "with Production and Industrial Engineering standing, and a first draft of the audit "
           "readiness checklist.")
    bullet(doc,
           "By day 90: the calibration programme reviewed with intervals and responsibilities, the "
           "competence map updated with named backups, an instrument list ready for the Trekroner "
           "move, and a short monthly report to the production leadership with the numbers that "
           "matter.")

    para(doc,
         "Practical matters are straightforward. I live in Måløv, about twenty-five minutes from "
         "Teglholmsgade, and I am used to being on site every day rather than managing a plant from "
         "a distance. Danish is my first language and English has been my working language in "
         "international projects since 2017. I would welcome a conversation about where the "
         "measuring function stands today and what the first year should deliver.")

    para(doc, "Yours sincerely,", space_after=18)
    p = doc.add_paragraph()
    r = p.add_run("Shahram Ajloo")
    r.bold = True


# ------------------------------------------------------------------- cv ----
def cv(doc):
    name_block(doc, CONTACT_CV)

    h1(doc, "Profile")
    para(doc,
         "Technical operations and quality coordinator with 20+ years in manufacturing, precision "
         "work and regulated production, and a technical degree in mechanical engineering behind "
         "it. My working position is the measuring chain: the tolerance "
         "on the drawing, the method and gauge that can prove it, the calibration record that keeps "
         "the gauge honest, and the deviation that gets closed so it does not return. I coordinate "
         "technical teams on the floor across shifts, hold an ISO 9001-based quality management "
         "system together with documented audits, and work 8D, 5 Why, Ishikawa, SPC and measurement "
         "system analysis as daily tools rather than as courses. The analytical habit came first: "
         "read the trend, then act on it.")

    h1(doc, "Priorities and Approach")
    bullet(doc,
           "Coordinate and guide a technical team: the daily activities, resources and priorities "
           "of a measuring and quality function. Competence matrix with a named backup per critical task, training planned by "
           "quarter, and a short daily prioritisation with the shift. Basis: five electricians and "
           "three apprentices developed through structured training and one-to-one conversations, "
           "and a fourteen-person project team steered by daily board meetings.")
    bullet(doc,
           "Effective measurement, inspection and calibration across three-shift operation. Chain "
           "defined per component: drawing tolerance, measuring method, gauge, calibration status "
           "and record. In-line control and end-of-line measurement treated as two disciplines with "
           "a written handover between them.")
    bullet(doc,
           "Ownership of a calibration programme: intervals, traceability, approved laboratories and "
           "the consequence when a gauge is found out of tolerance, including the reassessment of "
           "parts measured since the previous calibration. Instrumentation set up and measuring "
           "equipment calibrated hands-on.")
    bullet(doc,
           "Structured investigations of complex quality issues. 8D as a sequence, 5 Why and "
           "Ishikawa for the cause, SPC and measurement system analysis (MSA/GR&R) to separate "
           "measurement variation from process variation, and a written conclusion that names the "
           "recurring deviation pattern instead of the single event.")
    bullet(doc,
           "Corrective actions across Production, Industrial Engineering and Design Engineering. "
           "Data, proposed action and cost of inaction in one conversation, then a named owner and a "
           "date. Basis: coordinated actions across engineering, procurement and site organisations "
           "on 37 concurrent CAPEX projects of DKK 2 to 10 million each.")
    bullet(doc,
           "Culture and process compliance. Standards written so the night shift can apply "
           "them without calling anyone, weaknesses identified in the review rather than in the "
           "audit, and the same requirement applied to every shift and every function.")
    bullet(doc,
           "Audit readiness and documentation. ISO 9001-based quality management system, documented "
           "project and process audits, findings followed to closure, and deviations written so a "
           "stranger can follow what happened. Deviation handling, CAPA and change control as daily "
           "practice.")
    bullet(doc,
           "Measurement technology in practice. CMM operated, geometric dimensioning and tolerancing "
           "read and interpreted from production drawings, technical drawing revision control, "
           "hand-held metrology and inspection and test plans with acceptance criteria fixed before "
           "work starts.")
    bullet(doc,
           "Machining and manufacturing processes. CNC work including operation and programming, machine workshop "
           "production of electric motors, pumps and submersible pumps, and tolerance-critical "
           "assembly documented from the workshop to the customer.")
    bullet(doc,
           "Functional leadership without disciplinary authority. Teams of 5, 12, 14 and 25 people "
           "led across functions, shifts and sites; priorities explained, standards identical for "
           "everyone, and conflicts taken early with the person involved.")
    bullet(doc,
           "Data discipline. Quality data and measurement data analysed in Python, Power BI and advanced "
           "Excel, KPIs built from the source system rather than from a spreadsheet "
           "maintained by hand, and statistical methods applied where the sample size justifies "
           "them.")
    bullet(doc,
           "Continuous improvement. PDCA, 5S, standard work, A3, FMEA, Kaizen and bottleneck "
           "analysis worked with in production. A PDCA programme on energy reduced energy costs by "
           "40 percent, and standardised workflows lifted delivery capacity with an unchanged team.")

    h1(doc, "Experience")

    para(doc, "Data Power Consultant ApS · Copenhagen · CTO, AI department, and authorised marine "
              "engineer (LV/MV/HV) responsible for electrical engineering and ventilation",
         bold=True, space_after=2)
    para(doc, "2024 - present · full P&L responsibility, 4-10 specialists", space_after=3)
    bullet(doc,
           "Industrial and technical applications for business customers: requirement analysis, "
           "data models built on measurement data, integration with the customer's own systems, "
           "commissioning and a handover the customer's operation could run without us.")
    bullet(doc,
           "KPI dashboards and quality documentation built in Python, Power BI and Excel, so "
           "deviations and measurement results were reviewed from one source instead of three.")
    bullet(doc,
           "Matrix leadership of two parallel organisations with shared people and one combined "
           "plan, with written rules on what takes precedence.")

    para(doc, "ELOHVAC ApS · Copenhagen · Owner and technical director, authorised marine engineer "
              "(LV/MV/HV)", bold=True, space_after=2)
    para(doc, "May 2023 - November 2026 · full P&L responsibility, 5 electricians and 3 apprentices",
         space_after=3)
    bullet(doc,
           "Electrical, ventilation and climate installations for business customers, from first "
           "call to handed-over installation, with planning, materials, subcontractors, quality "
           "assurance and handover documentation.")
    bullet(doc,
           "Quality assurance and self-inspection on every site, with measurement protocols, "
           "logged deviations and zero critical findings in the service agreements.")
    bullet(doc,
           "Standard work, checklists and KPI dashboards built with Python and AI tooling, with a "
           "measured productivity gain above 40 percent on quoting, scheduling and quality checks.")

    para(doc, "Novo Nordisk A/S · Kalundborg and Bagsværd · Senior commissioning engineer and "
              "project leader, electrical systems", bold=True, space_after=2)
    para(doc, "November 2022 - July 2024 · 37 concurrent CAPEX projects, DKK 2-10 million each",
         space_after=3)
    bullet(doc,
           "Commissioning and qualification with FAT and SAT, IQ, OQ and PQ under GMP, FDA and EMA "
           "requirements, and zero critical findings at handover.")
    bullet(doc,
           "Electrical systems and utilities: switchboards and controls, UPS, emergency lighting, "
           "ABA/ABV access control and PDS, with fault-finding through A3, 5 Why and Ishikawa.")
    bullet(doc,
           "Team leadership of 25 highly specialised colleagues across engineering, procurement and "
           "site organisations, with monthly reporting to management and client in SAP.")

    para(doc, "Ventek-Air · Copenhagen · Project and workshop manager", bold=True, space_after=2)
    para(doc, "January 2022 - November 2022 · 14-person project team, 11 concurrent projects",
         space_after=3)
    bullet(doc,
           "Eleven construction projects of DKK 2 to 10 million from specification to formal "
           "handover, with tender, contract basis, subcontractors and delivery packages.")
    bullet(doc,
           "Daily board meetings and bottleneck analysis, and standardised workflows that lifted "
           "delivery capacity with the same team.")

    para(doc, "Biofos (Lynetten) · Copenhagen · Maintenance and operations manager, workshop "
              "technician", bold=True, space_after=2)
    para(doc, "August 2017 - January 2022 · 24/7 shift operation, critical infrastructure",
         space_after=3)
    bullet(doc,
           "Critical electrical and mechanical operations with pumps, HVAC, high-voltage switchgear "
           "and SCADA, including preventive maintenance and acute fault-finding on all three "
           "shifts.")
    bullet(doc,
           "5S, standard work and PDCA on workshop and stores, spare-parts flow and inventory "
           "discipline, with LOTO, risk assessment and near-miss reporting as daily practice.")

    para(doc, "ARJ Engineering · Tehran · Electromechanical technician and production team leader",
         bold=True, space_after=2)
    para(doc, "December 2003 - March 2010 · 12 technicians, fitters and engineers", space_after=3)
    bullet(doc,
           "Machine workshop production of electric motors, pumps and submersible pumps, with "
           "tolerance-critical machining and final inspection against drawing.")
    bullet(doc,
           "Shift planning, materials management and target steering, with root cause analysis and "
           "corrective actions on recurring defects, so the parts left the workshop as "
           "high-quality components rather than as rework.")

    h1(doc, "Education")
    para(doc, "B.Tech degree (EQF6), Technology Management and Mechanical Engineering · Copenhagen "
              "School of Marine Engineering & Technology Management · 2017-2022 · GPA 7.6/12",
         space_after=3)
    para(doc, "Electromechanical Engineering degree (EQF6), Electrical and Mechanical Plant Design · "
              "Tehran Technical University · 1999-2003", space_after=3)
    para(doc, "Authorised marine engineer (elautoriseret maskinmester), LV/MV/HV · Danish Safety "
              "Technology Authority · May 2023", space_after=3)
    para(doc, "PRINCE2, certified project manager · AXELOS/PeopleCert", space_after=3)
    para(doc, "STCW, engine room watchkeeping (A-III/1) and designated security duties · Danish "
              "Maritime Authority · 2021-2023", space_after=3)
    para(doc, "Refrigeration and climate systems (AMU) · Mercantec · 2021", space_after=3)
    para(doc, "HF, mathematics and physics · VUC · 2012-2017", space_after=3)

    h1(doc, "Skills")
    para(doc, "Quality and measurement: ISO 9001 quality management, nonconformance and deviation "
              "handling, CAPA, change control, structured problem-solving, root cause analysis, 8D, "
              "5 Why, Ishikawa, FMEA, SPC, measurement system analysis (MSA/GR&R), calibration "
              "programmes, inspection and test plans, supplier quality follow-up, audit readiness "
              "and follow-up of audit findings.")
    para(doc, "Metrology and manufacturing: CMM (coordinate measuring machine) operation, geometric "
              "dimensioning and tolerancing "
              "(GD&T), technical drawings and revision control, hand-held metrology, CNC operation "
              "and programming, machining, tolerance-critical assembly.")
    para(doc, "Improvement: Lean, Six Sigma practice, DMAIC, PDCA, 5S, standard work, A3, Kaizen, "
              "value stream mapping, SMED, TPM, root cause analysis, OEE, KPI design, Gemba, "
              "tiered board meetings.")
    para(doc, "Leadership: functional leadership and matrix leadership, competence matrices, "
              "stakeholder management, clear written and verbal communication, one-to-one coaching, MUS, "
              "situational leadership (SLII), "
              "GROW, SBI, team charters, escalation "
              "ladders, conflict handling.")
    para(doc, "Analysis and data: Python, Power BI, Power Query, advanced Excel, statistical "
              "analysis, Monte Carlo simulation, automated reporting. No experience with Q-DAS.")
    para(doc, "Systems: SAP ERP in daily use, CMMS, SCADA and BMS/CTS, Microsoft Project, Microsoft "
              "Dynamics 365 F&O.")
    para(doc, "Languages: Danish (native), English (professional working proficiency), Persian "
              "(native).")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    doc.add_page_break()
    cv(doc)

    # Ingen overskrift eller stillingslinje må stå alene nederst på en side.
    paras = doc.paragraphs
    for i, pg in enumerate(paras):
        if pg.style.name in ("Heading 1", "Heading 2"):
            pg.paragraph_format.keep_with_next = True
        if (pg.style.name == "Normal" and pg.runs and pg.runs[0].bold
                and "\u00b7" in pg.text and i + 1 < len(paras)):
            pg.paragraph_format.keep_with_next = True
            nxt = paras[i + 1]
            if nxt.style.name == "Normal":
                nxt.paragraph_format.keep_with_next = True

    core = doc.core_properties
    core.title = ("Application: Functional Team Coordinator, Operational Quality and Measuring - "
                  "Everllence")
    core.author = "Shahram Ajloo"
    core.subject = "Cover letter and CV"
    core.keywords = ("operational quality, measurement, calibration, CMM, GD&T, ISO 9001, 8D, SPC, "
                     "CNC, functional leadership")
    core.language = "en-GB"

    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
