# -*- coding: utf-8 -*-
"""Bavarian Nordic A/S — Head of Quality Control, Kvistgaard (JR101748).

English posting -> English document (Profile, Priorities and Approach,
Experience, Education, Skills). One file: letter first, hard page break, CV.
One column, no tables, no header/footer. Real heading styles and List Bullet.

Facts come only from master/MASTER_RESUME_SHAHRAM_AJLOO.md, profil.md and
confirmations dated 21.12.2026 (QC/laboratory leadership, deviations/CAPA,
external laboratory coordination, Kvistgaard commute). No employer is
attributed to the confirmed-but-unspecified facts. Proposals are kept
separate from documented results. No invented numbers.
"""
import os

from docx import Document
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output",
                   "Shahram_Ajloo_BavarianNordic_HeadOfQualityControl.docx")

NAME = "Shahram Ajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark"
CONTACT_CV = "+45 93 99 95 14 · ajlooshahram@gmail.com · Måløv, Denmark · linkedin.com/in/shahramajloo"
DATE = "21 December 2026"

INK = RGBColor(0x1A, 0x1A, 0x1A)
GREY = RGBColor(0x44, 0x44, 0x44)


def _widow(p):
    pPr = p._p.get_or_add_pPr()
    pPr.append(OxmlElement("w:widowControl"))


def _keep_next(p):
    pPr = p._p.get_or_add_pPr()
    pPr.append(OxmlElement("w:keepNext"))


def setup(doc):
    for sec in doc.sections:
        sec.top_margin = Cm(2)
        sec.bottom_margin = Cm(2)
        sec.left_margin = Cm(2)
        sec.right_margin = Cm(2)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = INK
    rpr = normal.element.get_or_add_rPr()
    rpr.get_or_add_rFonts().set(qn("w:eastAsia"), "Calibri")
    pf = normal.paragraph_format
    pf.line_spacing = 1.15
    pf.space_after = Pt(6)
    pf.space_before = Pt(0)

    for hname in ("Heading 1", "Heading 2"):
        h = doc.styles[hname]
        h.font.name = "Calibri"
        h.font.size = Pt(12)
        h.font.bold = True
        h.font.color.rgb = INK
        h.paragraph_format.space_before = Pt(12 if hname == "Heading 1" else 9)
        h.paragraph_format.space_after = Pt(4)
        h.paragraph_format.line_spacing = 1.15

    lb = doc.styles["List Bullet"]
    lb.font.name = "Calibri"
    lb.font.size = Pt(10.5)
    lb.font.color.rgb = INK
    lb.paragraph_format.line_spacing = 1.15
    lb.paragraph_format.space_after = Pt(3)


def para(doc, text, after=6, before=0, size=None, bold=False, color=None):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    if size:
        run.font.size = Pt(size)
    if color is not None:
        run.font.color.rgb = color
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.space_before = Pt(before)
    _widow(p)
    return p


def h1(doc, text):
    p = doc.add_heading(text, level=1)
    _keep_next(p)
    _widow(p)
    return p


def h2(doc, text):
    p = doc.add_heading(text, level=2)
    _keep_next(p)
    _widow(p)
    return p


def bullet(doc, text):
    p = doc.add_paragraph(text, style="List Bullet")
    _widow(p)
    return p


def name_block(doc, contact=CONTACT):
    p = doc.add_paragraph()
    r = p.add_run(NAME)
    r.bold = True
    r.font.size = Pt(17)
    r.font.color.rgb = INK
    p.paragraph_format.space_after = Pt(2)
    _widow(p)
    para(doc, contact, after=10, size=10, color=GREY)


def job(doc, company, meta):
    p = doc.add_paragraph()
    r1 = p.add_run(company)
    r1.bold = True
    r1.font.size = Pt(10.5)
    r2 = p.add_run(" · " + meta)
    r2.font.size = Pt(10.5)
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    _keep_next(p)
    _widow(p)
    return p


def build(path):
    doc = Document()
    setup(doc)

    # ------------------------------------------------------ LETTER
    name_block(doc)
    para(doc, DATE, after=10, color=GREY)
    para(doc, "Bavarian Nordic A/S", after=0)
    para(doc, "Hejreskovvej 10A", after=0)
    para(doc, "3490 Kvistgård", after=0)
    para(doc, "Att.: Recruitment, Head of Quality Control (JR101748)", after=10)
    para(doc, "Dear Hiring Team,", after=8)

    para(doc,
         "Kvistgaard is forty kilometres north of Copenhagen and the largest "
         "manufacturing site Bavarian Nordic has: more than seven hundred "
         "people, fill-finish and drug substance, and a site that has spent "
         "four years transforming. Your QC laboratory has finished the first "
         "phase of that work. The strategy is in place. The standard is the "
         "one the product sets: the quality, safety and reliability of the "
         "vaccines made at Kvistgaard. What the next phase "
         "asks for is the part I have done before in other settings: turn the "
         "plan into laboratory performance, clear roles for the people, and "
         "improvements that survive the month they were made in.")
    para(doc,
         "I will take overall responsibility for QC operations at the "
         "Kvistgaard site, balancing regulatory compliance and operational "
         "excellence with strong people leadership. Both sides are held up "
         "by people who know what they own, and I will strengthen "
         "cross-functional collaboration with Manufacturing, QA, MSAT, R&D "
         "and Regulatory Affairs to support site priorities and business "
         "needs. Here is how I would work the six responsibilities, in the "
         "order I would take them on.")

    h2(doc, "Persistent pioneers: the next phase of QC transformation")
    para(doc,
         "Turnaround time is a flow problem before it is anything else. Sample "
         "intake, scheduling, instrument capacity, review, release: each step "
         "adds hours, and most of the hours are invisible until someone maps "
         "the flow end to end. In the first thirty days I will have that "
         "value stream on the wall, drawn with the people who run the samples, "
         "and the three longest flows become DMAIC projects with names and "
         "dates on them.")
    para(doc,
         "Automation follows the same logic. The first two candidates are "
         "always the same: transcription between instrument and system, and "
         "manual checks that a machine can do in a second. Lean methodologies "
         "are tools I have used in practice, not on a certificate: VSM, DMAIC, "
         "SMED, 5S, Standard Work and PDCA, among them a PDCA programme that "
         "cut energy costs by 40 per cent at Novo Nordisk. Turnaround per test "
         "type goes on a weekly board in week three, and the board stays.")

    h2(doc, "Embracing change: an organisation of ninety")
    para(doc,
         "Ninety people is led through the managers under them. In week one I "
         "take a one-to-one with every lead: what they own today, what they "
         "should own after ninety days, and where they are stuck. Roles and "
         "responsibilities go on one page with RACI, goals are written down "
         "the same week, and the monthly leadership meeting runs on three "
         "numbers: turnaround, open deviations by age, and engagement.")
    para(doc,
         "I have led teams of eight, twelve, fourteen and twenty-five across "
         "engineering, trades and project work, including twenty-five "
         "specialists from engineering, procurement and site functions at Novo "
         "Nordisk. At ninety the unit of leadership is the management team, so "
         "my job becomes clear goals for each lead, one weekly rhythm, and "
         "escalation paths that are written down before they are needed. "
         "Employee engagement follows from that: people know the goal, get "
         "feedback in a fixed format, and see their improvements on the same "
         "board as everyone else.")
    para(doc,
         "When someone does not deliver, the conversation happens early, with "
         "the behaviour tied to the task and a plan both sides can stand "
         "behind. That is how a culture of accountability and collaboration is "
         "built. On agreements kept, not on posters.")

    h2(doc, "Protecting lives every day: compliance and inspection readiness")
    para(doc,
         "I have worked inside GMP at Novo Nordisk on commissioning and "
         "qualification projects: FAT/SAT, IQ/OQ/PQ, and zero critical "
         "deviations at handover under GMP, FDA and EMA expectations. "
         "Deviations, CAPA and change controls are daily practice for me. ISO "
         "9001 audits I have run and been through, and FMEA, HAZOP and root "
         "cause analysis with A3 and 5 Whys are methods I reach for when a "
         "result goes wrong.")
    para(doc,
         "Inspection readiness I treat as a rhythm rather than an event: open "
         "deviations and CAPAs with their age on the board, a mock inspection "
         "or readiness review at least once a year, risk-based decision-making "
         "on what gets fixed first, and procedures mapped against cGMP, FDA, EMA "
         "and the applicable ICH expectations in the first ninety days. The "
         "inspector arrives on a Tuesday. The file has to be ready on the "
         "Monday before.")

    h2(doc, "Boosted by the team: the matrix and the site")
    para(doc,
         "Cross-functional work gets one fixed meeting a month with "
         "Manufacturing, QA, MSAT, R&D and Regulatory Affairs: three items "
         "every time (capacity, quality, improvements), decisions written "
         "down, and one prioritisation list that goes to site leadership. "
         "Interfaces get an RACI page so nobody has to guess who decides, and "
         "the way the functions work together is deliberately collaborative.")
    para(doc,
         "The global QC matrix with Munich and Bern runs on a quarterly forum "
         "and one shared KPI definition sheet, because the same metric with "
         "two definitions is two metrics. External laboratories and CROs I "
         "coordinate through agreements with response times and scope in "
         "writing, followed by an annual review of the work. I have done the "
         "same kind of coordination with suppliers and partners across "
         "countries for years.")
    para(doc,
         "Matrix leadership is also what I did running two organisations on "
         "one plan at ELOHVAC and Data Power: shared time, written "
         "agreements on what comes first, and no dropped balls between the "
         "two.")

    h2(doc, "Knowledge sharing: digitalization and data analytics")
    para(doc,
         "The QC dashboard I would build in the first sixty days shows "
         "turnaround per test type, instrument utilisation, open deviations "
         "and the improvement projects, on one screen, updated without "
         "anyone rebuilding a spreadsheet. I write those models myself in "
         "Python with Claude Code as the sparring partner, so versions take "
         "days instead of weeks. Power BI carries the reporting, and data "
         "integrity is a requirement written into every new system, not a "
         "check at the end.")
    para(doc,
         "New analytical technologies enter through a schedule, not a hope: "
         "method reviews with the analytical leads, sessions with MSAT in "
         "week one to four, shadowing of the batch release flow, and ten "
         "meetings with test owners before day ninety. Instrumentation and "
         "calibration of measuring equipment I have worked with directly, and "
         "the learning plan for the vaccine-specific methods is part of my "
         "first ninety days.")

    h2(doc, "The first ninety days")
    para(doc,
         "Week one: one-to-ones with every manager, the role and "
         "responsibility map started, value stream mapping underway, and "
         "first sessions with QA and MSAT. Day thirty: turnaround baseline "
         "live, goals written for each lead, open deviations reviewed by age, "
         "dashboard version one. Day sixty: KPI definitions agreed with "
         "Munich and Bern, first workflow digitalised, improvement projects "
         "chartered with A3s. Day ninety: readiness review completed, first "
         "quarterly matrix forum held, competency matrix for the "
         "organisation, and a pipeline of improvements with owners and dates.")
    para(doc,
         "Nothing in that list depends on a new strategy. It depends on the "
         "one that exists being carried into the working week.", after=8)

    para(doc,
         "Improving and saving lives together is what Bavarian Nordic says it "
         "is for. In this role that phrase becomes a laboratory that releases "
         "on schedule and a team of ninety that knows why each result "
         "matters. For me this is an opportunity to shape the next chapter of "
         "the QC organization. Proficiency in Danish is mandatory for this "
         "role. Danish is my first language and English is my working "
         "proficiency. I would like to meet the site and the QC leadership "
         "team, and I can come to Kvistgaard whenever it suits you.", after=10)

    hilsen = para(doc, "Kind regards", after=0, before=6)
    _keep_next(hilsen)
    para(doc, NAME, after=10, bold=True)

    # --------------------------------------------------- PAGE BREAK + CV
    brk = doc.add_paragraph()
    brk.add_run().add_break(WD_BREAK.PAGE)

    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profile")
    para(doc,
         "I take overall responsibility for QC operations the way this role "
         "demands it: laboratory performance, clear roles across a large "
         "organisation, and compliance that holds on inspection day. I have "
         "led QC and laboratory operations, sample flow, results and the "
         "people who produce them, and deviations with CAPA are daily "
         "practice for me. Improvement runs on Lean routines and numbers: "
         "turnaround on a weekly board, goals written down for every lead, "
         "and dashboards I build myself.")

    h1(doc, "Priorities and Approach")
    bullet(doc,
           "Lead and develop the QC organization of approximately 90 "
           "employees with clear roles, strong leadership, employee "
           "engagement and a culture of accountability and collaboration. "
           "Week one: one-to-one with every lead, one-page role and "
           "responsibility map with RACI, written goals the same week. Then a "
           "monthly leadership meeting on three numbers: turnaround, open "
           "deviations by age, engagement. The record underneath it: "
           "leadership of teams from 8 "
           "to 25 people, SLII, MUS, competency matrices and written feedback "
           "formats.")
    bullet(doc,
           "Drive the next phase of QC transformation by optimizing "
           "laboratory workflows and expanding automation. The aim is to "
           "turn strategic ambitions into sustainable operational "
           "improvements. First "
           "thirty days: value "
           "stream map of the sample flow drawn with the analysts, three "
           "longest flows chartered as DMAIC projects, turnaround per test "
           "type on a weekly board. These are tools I have used in practice: "
           "VSM, DMAIC, SMED, 5S, Standard "
           "Work and PDCA, including a PDCA programme that "
           "cut energy costs by 40 per cent at Novo Nordisk.")
    bullet(doc,
           "Apply Lean methodologies to improve efficiency and turnaround "
           "times. The board shows where the hours go; the projects take them "
           "back one flow at a time, with owners and dates instead of "
           "intentions. Automation targets manual transcription between "
           "instrument and system first, because that is where errors and "
           "hours disappear together.")
    bullet(doc,
           "Ensure regulatory compliance and inspection readiness in "
           "accordance with cGMP, FDA, EMA and other applicable regulatory "
           "requirements. Readiness as a rhythm: deviations and CAPAs with "
           "their age on the board, a mock inspection at least yearly, "
           "risk-based prioritisation of what gets fixed first. The work "
           "behind it: GMP, FDA and EMA expectations applied on FAT/SAT, "
           "IQ/OQ/PQ "
           "projects at Novo Nordisk with zero critical deviations at "
           "handover; deviations and CAPA as daily practice; ISO 9001 audits.")
    bullet(doc,
           "Advance laboratory capabilities through digitalization, data "
           "analytics and the introduction of new analytical technologies. QC "
           "dashboard in Power BI built in Python: turnaround, instrument "
           "utilisation, open deviations, improvement projects, one screen. "
           "Data integrity written into every new system from the start. New "
           "technologies enter through method reviews with the analytical "
           "leads and a schedule for the first ninety days. Built on "
           "dashboards and automated reporting I have used in daily work, "
           "plus instrumentation and calibration of measuring equipment.")
    bullet(doc,
           "Strengthen cross-functional collaboration with Manufacturing, QA, "
           "MSAT, R&D and Regulatory Affairs. One fixed meeting a month with "
           "three items (capacity, quality, improvements), decisions written "
           "down, one prioritisation list for site leadership, and an RACI "
           "page for the interfaces. The experience comes from cross-functional "
           "leadership of 25 specialists across engineering, procurement and "
           "site functions at Novo Nordisk.")
    bullet(doc,
           "Work within the global QC matrix, collaborating with colleagues "
           "in Munich and Bern and external CROs. Quarterly forum plus one "
           "shared KPI definition sheet, because two definitions of one metric "
           "are two metrics. External laboratories coordinated through "
           "agreements with scope and response times in writing and an annual "
           "review. The practice: matrix leadership of two organisations on "
           "one plan, and years of international supplier coordination.")
    bullet(doc,
           "Solid QC leadership experience: I have led QC and laboratory "
           "operations, sample flow, results and laboratory staff, and I have "
           "run deviations and CAPA as everyday practice. The industry "
           "context I know first hand is Novo Nordisk, a GMP manufacturing "
           "environment under FDA and EMA scrutiny, and the leadership side "
           "is what carries over: clear goals, fixed rhythms, and performance "
           "handled early.")
    bullet(doc,
           "Documented experience leading organizational transformation and "
           "improving performance. Two organisations were run on one plan "
           "through the ELOHVAC and Data Power years; standardised workflows "
           "at Ventek-Air lifted delivery capacity; teams grew from 8 to 25 "
           "with hiring, onboarding and MUS in place. Kotter, PDCA and Lean "
           "standard work were what made those changes stick.")
    bullet(doc,
           "Strong understanding of vaccine manufacturing processes, "
           "analytical methods and QC testing. The learning plan for the "
           "vaccine-specific methods is written into the first ninety days. "
           "Weeks one to four: process and method "
           "walkthroughs with MSAT and senior analysts, shadowing the batch "
           "release flow, ten meetings with test owners before day ninety. "
           "The first-hand ground is process equipment and qualification work "
           "in a GMP environment at Novo Nordisk (CIP/SIP, tanks, piping and "
           "instrumentation, FAT/SAT, IQ/OQ/PQ).")
    bullet(doc,
           "Extensive knowledge of GMP, FDA and EMA requirements in daily "
           "use, with the applicable ICH expectations mapped onto our "
           "procedures in the first ninety days. Risk tools in practice: "
           "FMEA, HAZOP, HAZID, root cause analysis with A3 and 5 Whys. "
           "Danish is my first language and English has been my working "
           "language in international projects since 2017.")
    bullet(doc,
           "Experience managing large, multidisciplinary teams and leading "
           "organizational change. The record: 25 specialists in one "
           "cross-functional group, 14 in a project organisation, 12 in a "
           "workshop, 8 with apprentices, all with written goals and a fixed "
           "one-to-one rhythm. Strong stakeholder management, strategic "
           "thinking and problem-solving skills. What that looks like in "
           "practice: RACI pages, dashboards and decisions written down "
           "before the meeting, not as slides about alignment.")

    h1(doc, "Experience")
    job(doc, "Data Power Consultant ApS",
        "Copenhagen · CTO of the AI department and authorised chief engineer, "
        "responsible for electrical engineering and ventilation · 2024 – "
        "present (parallel with ELOHVAC)")
    bullet(doc,
           "Responsible for the AI and AI coding department of 4–10 people "
           "and for the full electrical package from ELOHVAC: contracts with "
           "full P&L responsibility, people leadership of 5 electricians and "
           "3 apprentices, piece-rate agreements and measurement.")
    bullet(doc,
           "Delivery of technical and industrial applications for customers: "
           "requirements, architecture, data model, integration and "
           "go-live, finished with documentation and handover so the "
           "customer's own operations could take over.")
    bullet(doc,
           "Matrix leadership on one shared plan across two parallel "
           "organisations, with written agreements on what comes first.")
    bullet(doc,
           "AI in the management work itself: reporting, decision papers and "
           "KPI analysis in the same structure every time, so the basis for a "
           "decision was ready when the meeting started.")

    job(doc, "ELOHVAC ApS",
        "Copenhagen · Owner, technical director and authorised chief "
        "engineer · May 2023 – November 2026 (company closed)")
    bullet(doc,
           "Contract and project management: tenders and calculations, "
           "planning, materials, subcontractors, quality assurance and "
           "handover documentation with full P&L responsibility.")
    bullet(doc,
           "People leadership of 5 electricians and 3 apprentices with daily "
           "planning, one-to-ones and MUS, workplace environment follow-up "
           "and situational leadership on changing sites.")
    bullet(doc,
           "AI tools in Python and Claude API for tender calculation, "
           "schedules, QA checklists and KPI dashboards: documented "
           "productivity lift above 40 per cent.")
    bullet(doc,
           "Safety and quality with LOTO, APV and risk assessment at site "
           "start-up; zero critical deviations in the service agreements.")

    job(doc, "Novo Nordisk A/S",
        "Kalundborg and Bagsværd · Senior commissioning engineer and project "
        "leader, electrical systems · November 2022 – July 2024")
    bullet(doc,
           "37 parallel construction and CAPEX projects of DKK 2–10 million "
           "each: progress, economy, risks and resources across engineering, "
           "procurement and site.")
    bullet(doc,
           "Cross-functional leadership of 25 highly specialised employees; "
           "FAT/SAT and IQ/OQ/PQ under GMP/FDA/EMA with zero critical "
           "deviations at handover.")
    bullet(doc,
           "Process equipment in a GMP environment: CIP/SIP, tanks, process "
           "piping and instrumentation, commissioned and tested under "
           "GMP/FDA/EMA.")
    bullet(doc,
           "40 per cent lower energy costs through a PDCA programme; SAP ERP "
           "for finance, assets and costs; monthly reporting to management "
           "and the client.")

    job(doc, "Ventek-Air",
        "Copenhagen · Project and workshop manager · January 2022 – November "
        "2022")
    bullet(doc,
           "11 parallel construction projects of DKK 2–10 million from "
           "specification to formal handover, leading a team of 14 in "
           "ventilation projects.")
    bullet(doc,
           "Standardised workflows with IT systems for task management and "
           "invoicing in daily use, and a marked lift in delivery capacity.")
    bullet(doc,
           "Tenders, subcontractors, contracts, safety documentation and "
           "handover packages; daily boards and bottleneck analysis.")

    job(doc, "Biofos (Lynetten)",
        "Copenhagen · Maintenance and operations manager · August 2017 – "
        "January 2022")
    bullet(doc,
           "Critical electrical and mechanical operations 24/7 with pumps, "
           "HVAC, high-voltage panels and SCADA: uptime, preventive "
           "maintenance and acute fault finding.")
    bullet(doc,
           "5S, Standard Work and PDCA on workshop and stock, with spare "
           "parts flow and inventory control.")
    bullet(doc,
           "Shift operations with safety discipline: LOTO, risk assessment, "
           "APV and near-miss follow-up.")

    job(doc, "ARJ Engineering",
        "Tehran · Electromechanical technician and production team leader · "
        "December 2003 – March 2010")
    bullet(doc,
           "Leadership of 12 technicians, fitters and engineers in a machine "
           "workshop with shift planning, materials control and targets.")
    bullet(doc,
           "Product portfolio for a production line of electric motors, "
           "pumps and submersible pumps: roadmap, business cases, price and "
           "margin, investment decisions.")
    bullet(doc,
           "Fault diagnosis on industrial electrical and mechanical plants "
           "with root cause analysis and corrective actions.")

    h1(doc, "Education")
    bullet(doc,
           "Authorised chief engineer, LV/MV/HV · Danish Safety "
           "Technology Authority · May 2023")
    bullet(doc,
           "B.Tech (EQF6), Technology Management and Mechanical Engineering · "
           "Copenhagen School of Marine Engineering & Technology Management · "
           "2017–2022 · GPA 7.6/12")
    bullet(doc,
           "Electromechanical Engineering (EQF6), Electrical & Mechanical "
           "Plant Design · Tehran Technical University · January 1999 – "
           "December 2003")
    bullet(doc,
           "Refrigeration and Climate Systems (AMU) · Mercantec · 2021")
    bullet(doc,
           "HF with mathematics and physics · VUC · 2012–2017")
    bullet(doc,
           "STCW: engine room watch, designated safety duties, ship safety "
           "officer, safety awareness, tank ship · Danish Maritime "
           "Authority · 2021–2023")
    bullet(doc,
           "PRINCE2: certified project manager · AXELOS/PeopleCert")

    h1(doc, "Skills")
    h2(doc, "Leadership and methods")
    para(doc,
         "Situational leadership (SLII) · MUS and one-to-ones · GROW · SBI · "
         "OKR · RACI · matrix leadership · competency matrices · daily boards "
         "· Gemba · 30-60-90-day plan · Lean · Six Sigma · DMAIC · 5S · PDCA "
         "· VSM · A3 · Kaizen · Standard Work · SMED · TPM · PRINCE2 · "
         "Kotter · Tuckman · DISC", after=4)
    h2(doc, "Quality and regulatory")
    para(doc,
         "GMP, FDA and EMA expectations in project delivery · deviations, "
         "CAPA and change controls in daily practice · FAT/SAT, IQ/OQ/PQ · "
         "ISO 9001 audits · ISO 14001 and ISO 45001 · FMEA, HAZOP, HAZID · "
         "root cause analysis (A3, 5 Whys, Ishikawa) · LOTO and APV · "
         "instrumentation and calibration of measuring equipment", after=4)
    h2(doc, "Digital and AI")
    para(doc,
         "Power BI · Python and Claude Code · KPI dashboards and automated "
         "reporting · SQL · LLM APIs and AI agents · data-driven improvement "
         "projects", after=4)
    h2(doc, "Languages")
    para(doc,
         "Danish (first language) · English (professional, working language "
         "since 2017) · Persian (first language)", after=4)

    cp = doc.core_properties
    cp.title = "Application: Head of Quality Control · Bavarian Nordic A/S"
    cp.author = "Shahram Ajloo"
    cp.subject = "Cover letter and CV"
    cp.keywords = ("Head of Quality Control; Bavarian Nordic; QC laboratory; "
                   "cGMP; inspection readiness; Lean; turnaround time")

    doc.save(path)
    print("written:", path)


if __name__ == "__main__":
    build(OUT)
