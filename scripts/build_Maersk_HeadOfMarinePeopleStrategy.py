#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Maersk_HeadOfMarinePeopleStrategy.py
Maersk — Head of Marine People Strategy, Copenhagen (req. R204695). English document,
letter plus CV, four pages.

Stilvalg (style_guard 3/3 mod #508):
  register : Søfarende er ikke en målgruppe, de er besætningen
  åbning   : AR (porteføljen: tre områder, en baseline der skal findes, en flåde der er på søen mens man arbejder)
  struktur : Baseline, programmet, rapporteringen
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Maersk_HeadOfMarinePeopleStrategy.docx")

NAME = "Shahram Ajloo"
CONTACT = "+45 93 99 95 14 | ajlooshahram@gmail.com | Copenhagen area, Denmark | linkedin.com/in/shahramajloo"
CONTACT_CV = "Copenhagen area, Denmark · ajlooshahram@gmail.com · +45 93 99 95 14 · linkedin.com/in/shahramajloo"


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
    for line in ("Maersk", "Fleet Management & Technology, Marine People & Culture", "Copenhagen"):
        para(doc, line, space_after=0)
    para(doc, "Requisition R204695", space_after=6)
    para(doc, "Dear Hiring Team,", space_after=8)

    para(doc,
         "Three programme areas, a fleet that is at sea while the work is being done, and a baseline that has "
         "to exist before anyone can honestly claim progress. That is how I read the Head of Marine People "
         "Strategy role, and it is the part that interests me most: leadership and culture, mental health and "
         "wellbeing, talent and performance are not campaigns, they are portfolios with KPIs, owners and a "
         "reporting rhythm that has to survive contact with a vessel in the middle of the Atlantic. The "
         "output of all of it is high performing and engaged seafarers, and a programme portfolio with a "
         "baseline is how the function gets there.")

    para(doc,
         "Maersk describes a vision larger than the ocean and a shipping business connecting and simplifying "
         "our customers' supply chain for a global customer base, and the people side of that vision is the "
         "crew who live with the decisions the shore makes. I am applying because the role asks for someone who can build the data foundation "
         "first, then the programmes, and then the monthly, quarterly and annual reporting that shows whether "
         "any of it reached the seafarers it was meant for.")

    para(doc,
         "My background is operational leadership in a frontline operational environment rather than a career "
         "in HR. I have led teams in 24/7 operations, built competence development and performance "
         "conversations that ran monthly instead of annually, and run wellbeing and work environment "
         "programmes with an APV, safety rounds and a follow-up people could see. Working closely with HR as a "
         "leader in recruitment, cases and development has been part of every leadership role, and I have "
         "reported to executive level with a number that had to hold. STCW certificates in engine room "
         "watchkeeping, ship security officer duties and tanker training sit alongside practical sea "
         "experience with mooring, rigging and boat handling. Sailing as crew is not part of my record, and I "
         "will not present myself as a seafarer. What I bring instead is respect for the environment, the "
         "language of the frontline, and the discipline of running programmes that have to be documented.")

    h1(doc, "The baseline")

    para(doc,
         "Before a programme, I want the current state written down. For MPS that means agreeing what is "
         "measured in each of the three areas, where the data actually comes from, and what the baseline is "
         "before the first initiative starts, with data as the starting point rather than the review at the "
         "end. Without that, progress becomes an anecdote, and an anecdote does "
         "not survive a quarterly review with senior business leaders.")

    bullet(doc,
         "Data foundation first. One definition per measure, a named data owner on the shore side, and a "
         "source that survives a change of personnel.")
    bullet(doc,
         "Baseline and milestones agreed in writing. What today looks like, what the first milestone is, and "
         "which targeted efforts are triggered if the milestone is missed.")
    bullet(doc,
         "Reporting rhythm that fits the business: monthly operational review, quarterly progress against "
         "MP&C and FMT priorities, an annual account a senior leader can read in ten minutes.")
    bullet(doc,
         "Documentation, transparency and governance. Priorities, initiatives, progress and open decisions in "
         "one place, so the function can be challenged on facts rather than impressions.")

    h1(doc, "The programmes")

    para(doc,
         "Programmes in a frontline environment have to be practical. A leadership and culture initiative "
         "that cannot be explained in a pre-arrival briefing will not be adopted at sea, and a wellbeing "
         "programme that adds an hour of administration to a watch schedule will be resented even when it is "
         "right. The test for every initiative is making a measurable difference for seafarers at sea, and "
         "that test is applied before the budget rather than after the pilot.")

    bullet(doc,
         "Leadership and culture: expectations written down, leaders trained in the conversation they "
         "actually have, and behaviour measured through the questions people answer honestly rather than the "
         "ones they know the answer to.")
    bullet(doc,
         "Mental health and wellbeing: psychological safety treated as an operational risk and a leadership "
         "responsibility, with routes to help that a seafarer can use at sea without asking permission.")
    bullet(doc,
         "A safe, inclusive and respectful environment: escalation routes that work across rank and "
         "nationality, and consequences that are visible when someone crosses the line.")
    bullet(doc,
         "Talent and performance: competence frameworks with baselines, development that is planned rather than "
         "promised, and performance conversations that happen on schedule in a distributed organisation.")
    bullet(doc,
         "Cost-effective by design: every initiative carries an estimate of effort as well as impact, and "
         "those that cannot show a measurable difference are stopped rather than kept alive.")

    h1(doc, "The team, the shore and the reporting")

    para(doc,
         "A function like this is delivered through people. I lead by making the work visible: what each "
         "colleague owns, what is measured, and what will be discussed at the next review. That is what "
         "creates a clear sense of purpose, engagement and high performance in a team, and it is what lets a "
         "manager coach instead of chasing. Mentoring is the part I enjoy most: personal development that is "
         "planned with the colleague, not announced to them.")

    bullet(doc,
         "Coaching and development of the MPS team, with a competence plan per person, mentoring as the "
         "default and a successor named for the function's critical roles.")
    bullet(doc,
         "The sea side involved in designing the programme rather than receiving it, because collaborating "
         "across sea and shore is how it gets adopted.")
    bullet(doc,
         "Influence with senior business leaders through the numbers and the narrative together, because one "
         "without the other does not move a decision.")
    bullet(doc,
         "The function owns its numbers, and ownership and accountability are visible in how they are "
         "reported: when a milestone is missed, the cause and the correction are in the same report.")

    h1(doc, "What I do not bring")

    para(doc,
         "Sailing as crew is not in my record, so I cannot speak about watch schedules and life on board from "
         "my own career. An HR functional title is not mine either, and people programmes at Maersk scale are "
         "new territory. What I have done is lead frontline teams, build competence and performance "
         "structures, run wellbeing and work environment programmes with documentation that satisfied an "
         "authority, and report to executive level on measures I was accountable for. The strategic and "
         "analytical work is where I am strongest: turning insight into actionable plans and measurable "
         "results has been the job in every transformation I have run. The maritime language and the STCW training "
         "mean I understand what the shore is asking of a crew; the humility about what I have not lived is "
         "mine to keep.")

    h1(doc, "First 90 days")

    para(doc,
         "Days 1 to 30: meet the MPS team and the MP&C functional heads, map what is already measured and "
         "where the data comes from, and agree with the Head of Marine People & Culture which three or four "
         "measures matter most in each area. Days 31 to 60: publish the baseline for those measures, put the "
         "programme portfolio in order with owners and milestones, and agree the reporting format with FMT "
         "stakeholders. Days 61 to 90: run the first progress review against the baseline, adjust one "
         "programme based on what the data shows, and present the annual plan with the KPIs the function will "
         "be judged on.")

    para(doc,
         "Maersk writes that \"We value the diversity of our talent\" and that the company wants to drive "
         "personal and professional development for our people. A function that exists to make life at sea "
         "safer and more respectful is the best place I can imagine to do that work, and I would welcome the "
         "chance to discuss how I would build the baseline before building the programme.")

    para(doc, "Yours sincerely", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profile")

    para(doc,
         "Operational leader with frontline people responsibility, up to 25 direct reports and additional "
         "specialists led through matrix structures. Has built competence plans, performance conversations and "
         "development tracks that ran on a schedule, and has run wellbeing and work environment programmes "
         "with documented baselines and follow-up.")

    para(doc,
         "Has worked closely with HR as a leader in recruitment, employee cases, work environment and "
         "development, and has reported to executive level on measures the role was accountable for. Holds "
         "STCW certificates in engine room watchkeeping, ship security officer duties and tanker operations, "
         "with practical sea experience in mooring, rigging and boat handling.")

    para(doc,
         "Applying for Head of Marine People Strategy at Maersk to turn people priorities into programmes with "
         "a data foundation, measurable milestones and reporting that a senior leader can act on.")

    h1(doc, "Leadership and people")

    bullet(doc,
         "Direct people leadership up to 25 reports, including apprentices and technical specialists, with "
         "performance, development and daily prioritisation as own responsibility.")
    bullet(doc,
         "Competence plans per person: what the colleague is learning, who covers the gap meanwhile, and which "
         "responsibility comes next.")
    bullet(doc,
         "Performance conversations on a monthly rhythm rather than an annual event, so a correction lands in "
         "the same month as the problem.")
    bullet(doc,
         "Recruitment and onboarding with expectations written before the first day, including the standards "
         "a new colleague is measured against in week one.")
    bullet(doc,
         "Coaching and delegation with a named owner per task and an escalation route known in advance.")
    bullet(doc,
         "Work with HR on employee cases, reorganisations and development plans, with the difficult "
         "conversation held early rather than postponed.")
    bullet(doc,
         "Frontline and distributed teams led across locations and countries, with one cadence and one written "
         "update.")
    bullet(doc,
         "Reporting to executive level with monthly and quarterly follow-up on the measures the function "
         "owned.")

    h1(doc, "People programmes and wellbeing")

    bullet(doc,
         "Wellbeing and work environment programmes designed and run, with an APV, safety rounds, action lists "
         "and a follow-up that colleagues could see closing.")
    bullet(doc,
         "Safety culture treated as behaviour: near-miss reporting encouraged, incidents reviewed for cause, "
         "and lessons shared across sites instead of staying local.")
    bullet(doc,
         "Psychological safety in practice: the difficult topics named in the team, escalation routes that do "
         "not require rank, and consequences when behaviour crosses a line.")
    bullet(doc,
         "Inclusive collaboration across nationalities, trades and generations, with language and shift "
         "patterns taken into account when programmes are designed.")
    bullet(doc,
         "Continuous improvement of the programmes themselves, with each version reviewed against its own "
         "data before the next one is designed.")

    h1(doc, "Data, KPIs and reporting")

    bullet(doc,
         "Baselines established before an initiative starts, with one definition per measure and a named data "
         "owner.")
    bullet(doc,
         "KPIs for operational and people measures followed up monthly, with the cause of every miss on the "
         "same page as the number.")
    bullet(doc,
         "Reporting built in Power BI, Excel and Python, so performance data could be read by management "
         "without an analyst in between.")
    bullet(doc,
         "Documentation and transparency maintained as a habit: priorities, progress and open decisions in one "
         "place.")
    bullet(doc,
         "Audit-ready records, with ISO 9001 based quality management and practical experience of ISO 14001 "
         "and ISO 45001.")

    h1(doc, "Selected results")

    bullet(doc,
         "Frontline operations led around the clock on critical infrastructure, with documentation, permits and "
         "escalation procedures that kept an installation running while it was rebuilt.")
    bullet(doc,
         "Teams of up to 25 led through growth and closure, including recruitment, development and the "
         "conversations that come with a business changing shape.")
    bullet(doc,
         "Apprentices and technicians developed into colleagues who carried responsibility, with the "
         "development plan as the tool rather than the reward.")
    bullet(doc,
         "37 concurrent CAPEX projects in a regulated pharma environment planned and followed to handover, "
         "with zero critical findings at authority inspection.")
    bullet(doc,
         "Wellbeing and work environment work documented well enough to satisfy an authority inspection "
         "without preparation.")

    h1(doc, "Experience")

    para(doc, "Data Power Consultant ApS · Copenhagen · CTO, AI department, and responsible for electrical "
              "and ventilation engineering (LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 to present · full P&L accountability, 4-10 specialists", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Specialists led and prioritised across two parallel organisations, with one plan and one set of "
           "targets for both.")
    bullet(doc,
           "Digital solutions delivered from requirement to handover, with acceptance criteria agreed before "
           "start and adoption followed up afterwards.")
    bullet(doc,
           "Customer dialogue, quoting and delivery accountability towards public and private customers.")

    para(doc, "ELOHVAC ApS · Copenhagen · Owner and Technical Director, authorised marine engineer "
              "(LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "May 2023 to November 2026 · full P&L accountability, 5 electricians and 3 apprentices",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Service and installation business led day to day, with technicians, apprentices and suppliers "
           "coordinated against the same schedule.")
    bullet(doc,
           "Recruitment, training and development of electricians and apprentices, including the ones who "
           "stayed for years rather than months.")
    bullet(doc,
           "Work environment and safety owned in practice, with APV, instruction and follow-up on the "
           "measures that mattered in the field.")

    para(doc, "Novo Nordisk A/S · Kalundborg and Bagsværd · Senior Commissioning Engineer and Project "
              "Manager, electrical systems", bold=True, space_after=2, keep_with_next=True)
    para(doc, "November 2022 to July 2024 · 37 concurrent CAPEX projects, DKK 2-10 m each", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Cross-functional projects with production, quality, suppliers and authorities around them, in an "
           "environment where documentation and traceability were conditions for delivering at all.")
    bullet(doc,
           "Stakeholder management across internal owners with conflicting priorities, with the prioritisation "
           "documented and accepted before execution.")
    bullet(doc,
           "Handover with zero critical findings at inspection, because deviations were raised during the work "
           "rather than at the end.")

    para(doc, "Ventek-Air A/S · Copenhagen · Project Manager, ventilation", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "January 2022 to November 2022 · 14 people, 11 projects", space_after=3, keep_with_next=True)
    bullet(doc,
           "Fourteen technicians and fitters led across eleven projects in parallel, with one resource "
           "overview and one weekly review.")
    bullet(doc,
           "Change cases and customer meetings handled at the interface between sales, engineering and "
           "installation.")

    para(doc, "Biofos A/S (Lynetten) · Copenhagen · Operations and Maintenance Engineer", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "2017 to 2022 · 24/7 critical infrastructure, SCADA and high voltage", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Operations of critical infrastructure around the clock, with documentation, permits and "
           "escalation procedures as daily practice.")
    bullet(doc,
           "Cross-functional work with technicians, contractors and authorities on optimisation, deviations "
           "and supervision.")

    para(doc, "ARJ · Tehran · Production and Product Manager", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2003 to 2010 · 12 people, product portfolio and launch", space_after=3, keep_with_next=True)
    bullet(doc,
           "Twelve people led in production, with launch timing and quality follow-up as own responsibility.")
    bullet(doc,
           "Product portfolio managed from specification and supplier dialogue to production start and "
           "customer handover.")

    h1(doc, "Education and maritime certificates")
    para(doc, "Marine Engineer, B.Tech (EQF6), Technology Management and Mechanical Engineering · "
              "Maskinmesterskolen København · 2017-2022 · GPA 7,6/12", space_after=3)
    para(doc, "Electromechanical Engineer (EQF6), electrical and mechanical plant design · Tehran Technical "
              "University · 1999-2003", space_after=3)
    para(doc, "Authorised marine engineer (LV/MV/HV) · Danish Safety Technology Authority · May 2023",
         space_after=3)
    para(doc, "STCW: engine room watchkeeper (A-III/1), designated security duties (VI/6), ship security "
              "officer (VI/5), tanker familiarisation and advanced tanker training (V/1-1, V/1-2) · Danish "
              "Maritime Authority · 2021-2023", space_after=3)
    para(doc, "Practical sea experience: mooring, rigging and boat handling", space_after=3)
    para(doc, "PRINCE2, certified project manager · AXELOS/PeopleCert", space_after=3)
    para(doc, "Refrigeration and air conditioning (AMU) · Mercantec · 2021", space_after=3)
    para(doc, "HF, mathematics and physics · VUC · 2012-2017", space_after=3)

    h1(doc, "Skills")
    para(doc, "People: people leadership up to 25 direct reports, competence plans, performance cycles, "
              "coaching, recruitment, onboarding, retention and succession.")
    para(doc, "Programmes: wellbeing and work environment, psychological safety, safety culture, inclusion, "
              "change management and continuous improvement of the programme itself.")
    para(doc, "Data: baselines, KPI definitions, milestones, data foundation and audit-ready documentation.")
    para(doc, "Reporting: monthly, quarterly and annual reporting to executive level, with Power BI, Excel "
              "advanced, Python and SAP as the toolset.")
    para(doc, "Frameworks: ISO 9001 based quality management, ISO 14001 and ISO 45001 in practice, APV and "
              "risk assessment, PRINCE2 project management.")
    para(doc, "Collaboration: stakeholder management across functions, brands and geographies, matrix "
              "leadership, and working across sea and shore interfaces.")
    para(doc, "Languages: Danish and English at professional level, Persian native.")
    para(doc, "Practical: based in the Copenhagen area, Danish permanent residence, resident and working in "
              "Denmark since 2010, available for travel to fleet locations and used to distributed teams.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
