#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_JohnsonControls_BMSCommissioningEngineer.py
Johnson Controls — BMS Commissioning Engineer, Data Centres (Roskilde). English document,
letter plus CV, four pages.

Stilvalg (style_guard 3/3 mod #510):
  register : Idriftsættelsesprotokollen (et datacenter overdrages på papir, før det overdrages i virkeligheden)
  åbning   : AT (protokollen: punktet der ikke virker, er ikke et teknisk problem men en kundes problem)
  struktur : Tidsplanen, protokollen, økonomien
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_JohnsonControls_BMSCommissioningEngineer.docx")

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
    for line in ("Johnson Controls", "Building Technologies, Data Centres", "Roskilde"):
        para(doc, line, space_after=0)
    para(doc, "Job WD30278283", space_after=6)
    para(doc, "Dear Hiring Team,", space_after=8)

    para(doc,
         "A datacenter is handed over on paper before it is handed over in reality. Somewhere in that gap sits "
         "a building management system point that reads the wrong value, a schedule that says the chiller is "
         "proven when only the alarm is, and a client who finds out on the first hot day. Closing that gap is the job, and it is the "
         "part of commissioning I have done as a project manager: not the test itself, but the plan, the "
         "protocol, the evidence and the decision that says this system is ready.")

    para(doc,
         "The posting is titled BMS Commissioning Engineer and describes a project manager for datacenter "
         "projects. That combination is exactly the profile I bring: a technical foundation in BMS, CTS and "
         "SRO from building services and construction sites, commissioning led as a project manager with FAT, "
         "SAT and qualification protocols under regulated requirements, and full profit and loss "
         "accountability for the projects I have run. Johnson Controls works with smart, healthy, and "
         "sustainable building technologies and describes its purpose as transforming the environments where "
         "people live, work, learn, and play. A datacenter is where energy efficiency, safety, and operational "
         "performance have to be proven rather than promised, and that is a documentation job before it is a "
         "technology job.")

    para(doc,
         "I have delivered projects in datacenter and critical IT environments and in regulated environments "
         "where an inspection could arrive at any time. I work in MS Project and Primavera for schedules, in "
         "Power BI and Excel for cost control and forecasting, and I hold PRINCE2 certification, a Danish "
         "driving licence and both Danish and English at professional level. What I will not claim in a letter "
         "is a specific platform certification. I have worked with BMS platforms at project level, and which "
         "platforms sits in a technical conversation rather than in a paragraph.")

    h1(doc, "The schedule")

    para(doc,
         "In a datacenter project the schedule is a chain of dependencies, and the BMS is usually the last link "
         "before the client can take the hall into use. That makes the programme a commercial instrument and "
         "not an administrative one.")

    bullet(doc,
         "Detailed schedules built from the trade sequence: power, cooling, containment, controls, then "
         "commissioning and integrated systems testing, with the float visible instead of hidden.")
    bullet(doc,
         "Risk management as a live list: long-lead equipment, permit dependencies, access windows and the "
         "tests that cannot run until another contractor has finished.")
    bullet(doc,
         "Construction contracts read as instruments: scope, variation, delay and the clauses that decide who "
         "pays when the hall is handed over late.")
    bullet(doc,
         "Procurement and logistics planned across several job sites, with delivery dates tied to the "
         "commissioning sequence rather than to the purchase order.")
    bullet(doc,
         "Resource allocation that names the engineer for each week, so a slipping test does not become a "
         "slipping month.")

    h1(doc, "The protocol")

    para(doc,
         "Commissioning is evidence. A BMS that works in front of the engineer and not in front of the client "
         "is not commissioned, it is demonstrated. I have run the discipline that closes that gap: test "
         "scripts written before the test, points checked against the design intent, results recorded with a "
         "date and a name, and a punch list that is closed rather than inherited.")

    bullet(doc,
         "Test scripts and checklists prepared with the design consultants and the general contractor, so the "
         "acceptance criteria are agreed before the first point is proven.")
    bullet(doc,
         "FAT and SAT executed with documentation written during the test, not reconstructed afterwards.")
    bullet(doc,
         "Qualification and handover packs for regulated environments, with deviations raised while they can "
         "still be fixed and zero critical findings at inspection.")
    bullet(doc,
         "Graphics, alarms, trends and integrations verified as part of the handover, because a missing alarm "
         "is an operational risk and a wrong trend is a maintenance cost.")
    bullet(doc,
         "Quality standards applied on site, with safety legislation, permits and toolbox talks treated as "
         "part of the programme rather than as an interruption.")

    h1(doc, "The money")

    para(doc,
         "Full financial management of a project is not a monthly report. It is the daily knowledge of where "
         "the margin is going, and the willingness to raise a variation before it becomes a loss.")

    bullet(doc,
         "Cost control and forecasting on labour, subcontractors and materials, updated monthly and read by "
         "the people who can still change the outcome.")
    bullet(doc,
         "Margin analysis per work package, so the package that is losing money is visible while it is still "
         "a package and not a year-end explanation.")
    bullet(doc,
         "P&L accountability carried in two businesses, where the forecast had to hold because the owners "
         "read it.")
    bullet(doc,
         "Project controls, project updates and reporting to internal leadership and external clients, with "
         "the same figures in both directions.")

    h1(doc, "The team and the stakeholders")

    para(doc,
         "A commissioning project is a group of companies that have to behave like one team for a few weeks, "
         "and it is a multi-disciplinary exercise by definition. Design consultants, general contractors, "
         "subcontractors and the client stakeholders each have a scope, a schedule and a reason to blame the "
         "next party. I have been the person who keeps the "
         "conversation on the interface and off the people.")

    bullet(doc,
         "We win as one team, in practice: a shared test plan signed by the parties, and one weekly forum "
         "where the open items are decided rather than reported.")
    bullet(doc,
         "We own the outcome: the project manager takes the escalation, the client hears the problem from one "
         "voice and with a proposal attached.")
    bullet(doc,
         "We improve every day: every project closed with a short note on what the next project should do "
         "differently, and the change made in the template rather than remembered.")
    bullet(doc,
         "We focus on what matters: on a datacenter site that is safety, the critical path and the client's "
         "handover date, in that order, with the work executed safely, efficiently and to the highest "
         "standards of quality and customer satisfaction.")

    para(doc,
         "The way Johnson Controls describes its own workplace also matches how I try to lead: work-life "
         "balance, continuous learning and development, and access to mental health support are not "
         "benefits on a list, they are what keeps a commissioning team sharp through a night shift before a "
         "handover. Good stakeholder engagement is the same discipline in every direction, whether it is a "
         "subcontractor at seven in the morning or an internal leadership review on Friday.")

    h1(doc, "First 90 days")

    para(doc,
         "Days 1 to 30: learn the Johnson Controls delivery model, the platform portfolio and the "
         "commissioning templates, walk the current sites, and meet the design consultants and contractors on "
         "the projects I take over. Days 31 to 60: put my projects on a schedule I can defend in a review, "
         "with a risk list, a cost forecast and a commissioning plan per system. Days 61 to 90: deliver the "
         "first major test milestone with documentation the client can accept, close the punch list from the "
         "previous phase, and report a month where the forecast and the actual agree.")

    para(doc,
         "I would welcome the chance to walk through one of my commissioning projects from test script to "
         "handover, and to hear which platform landscape the datacenter team works with in Denmark.")

    para(doc, "Yours sincerely", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profile")

    para(doc,
         "Project and commissioning manager with BMS, CTS and SRO experience, full profit and loss "
         "accountability, and delivery in datacenter and critical IT environments as well as in regulated "
         "environments where an authority inspection could arrive at any time.")

    para(doc,
         "Has led commissioning as a project manager: test scripts agreed with design consultants and "
         "contractors, FAT and SAT documented during the test, qualification and handover packs closed with "
         "zero critical findings. Works in MS Project and Primavera for schedules and in Power BI and Excel "
         "for cost control, forecasting and margin analysis.")

    para(doc,
         "Applying for the BMS commissioning and project management role in Johnson Controls' datacenter team "
         "to take projects from schedule and budget to a handover the client can accept without a punch list "
         "carried into operations.")

    h1(doc, "Priorities and approach")

    bullet(doc,
         "Acceptance criteria before the first test. If the client has not agreed what proven means, the test "
         "result will be argued about instead of accepted.")
    bullet(doc,
         "Evidence written during the work. Documents produced afterwards are reconstructions, and "
         "reconstructions do not survive an audit.")
    bullet(doc,
         "Schedule built from the trade sequence. The BMS is the last link before handover, so the chain "
         "behind it is the schedule.")
    bullet(doc,
         "Safety as the first item on the agenda, because a site that is not safe is not on schedule either.")
    bullet(doc,
         "Cost knowledge daily, forecast monthly, surprises never.")
    bullet(doc,
         "One voice to the client, with the problem and the proposal in the same message.")
    bullet(doc,
         "Punch lists that close. Every open item has an owner, a date and a consequence.")
    bullet(doc,
         "Integration tested as a system. Points that work alone and fail together are the most expensive "
         "kind of defect.")
    bullet(doc,
         "Documentation that operations can use, not documentation that satisfies the file.")
    bullet(doc,
         "Lessons moved into the template, so the next project starts better than this one ended.")
    bullet(doc,
         "Languages and mobility: Danish and English at professional level, Persian native, Danish driving "
         "licence, based in the Copenhagen area and on site when the project needs it.")
    bullet(doc,
         "Stakeholder engagement across consultants, contractors, client operations and internal leadership, "
         "with the same facts in every forum.")

    h1(doc, "Selected results")

    bullet(doc,
         "Commissioning and qualification delivered in a regulated pharma environment across 37 concurrent "
         "CAPEX projects, with zero critical findings at authority inspection.")
    bullet(doc,
         "Datacenter and critical IT projects delivered in environments where availability was the product "
         "and downtime was not a scheduling option.")
    bullet(doc,
         "BMS, CTS and SRO work at project level, from functional requirements and IO lists to graphics, "
         "alarms, trends and handover of the integrated system.")
    bullet(doc,
         "Full P&L accountability in an owner-led business services company, including cost control, "
         "forecasting and margin follow-up on construction and installation projects.")
    bullet(doc,
         "Multi-site resource planning with subcontractors and suppliers, where delivery dates were tied to "
         "the commissioning sequence.")
    bullet(doc,
         "Quality and safety on site managed as programme items, with permits, toolbox talks and inspections "
         "recorded and closed.")

    h1(doc, "Experience")

    para(doc, "Data Power Consultant ApS · Copenhagen · CTO, AI department, and responsible for electrical "
              "and ventilation engineering (LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 to present · full P&L accountability, 4-10 specialists", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Delivery from requirement to handover, with acceptance criteria agreed before start and "
           "documentation written during the work.")
    bullet(doc,
           "Specialists and subcontractors prioritised across parallel deliveries with one plan and one set of "
           "targets.")
    bullet(doc,
           "Customer dialogue, quoting and delivery accountability towards public and private clients.")

    para(doc, "ELOHVAC ApS · Copenhagen · Owner and Technical Director, authorised marine engineer "
              "(LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "May 2023 to November 2026 · full P&L accountability, 5 electricians and 3 apprentices",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Electrical, controls and ventilation installations delivered on construction sites, with "
           "schedules, budgets and site safety as own responsibility.")
    bullet(doc,
           "Commissioning and handover of installed systems, including BMS points, alarms and documentation "
           "for the client's operations team.")
    bullet(doc,
           "Procurement, logistics and resource allocation across several sites, with suppliers and "
           "subcontractors coordinated to the same plan.")

    para(doc, "Novo Nordisk A/S · Kalundborg and Bagsværd · Senior Commissioning Engineer and Project "
              "Manager, electrical systems", bold=True, space_after=2, keep_with_next=True)
    para(doc, "November 2022 to July 2024 · 37 concurrent CAPEX projects, DKK 2-10 m each", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Commissioning, FAT, SAT and qualification under GMP, FDA and EMA requirements, with test scripts "
           "written before the test and results recorded as the work happened.")
    bullet(doc,
           "37 concurrent projects planned and followed to handover, with dependencies between contractors, "
           "internal specialists and production collected in one schedule.")
    bullet(doc,
           "Handover with zero critical findings at inspection, because deviations were raised while they "
           "could still be fixed.")

    para(doc, "Ventek-Air A/S · Copenhagen · Project Manager, ventilation", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "January 2022 to November 2022 · 14 people, 11 projects", space_after=3, keep_with_next=True)
    bullet(doc,
           "Eleven projects in parallel on one plan, one resource overview and one weekly review.")
    bullet(doc,
           "Changes and technical queries handled at the interface between design, installation and the "
           "client's own contractors.")

    para(doc, "Biofos A/S (Lynetten) · Copenhagen · Operations and Maintenance Engineer", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "2017 to 2022 · 24/7 critical infrastructure, SCADA and high voltage", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Operations of critical infrastructure around the clock, with SCADA and SRO monitoring and "
           "documented procedures.")
    bullet(doc,
           "Rebuilds and replacements carried out on a plant in full operation, with shutdown plans, permits "
           "and work permits agreed with operations first.")

    para(doc, "ARJ · Tehran · Production and Product Manager", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2003 to 2010 · 12 people, product portfolio and launch", space_after=3, keep_with_next=True)
    bullet(doc,
           "Twelve people led in production, with launch timing and quality follow-up as own responsibility.")
    bullet(doc,
           "Product portfolio managed from specification and supplier dialogue to production start.")

    h1(doc, "Education")
    para(doc, "Marine Engineer, B.Tech (EQF6), Technology Management and Mechanical Engineering · "
              "Maskinmesterskolen København · 2017-2022 · GPA 7,6/12", space_after=3)
    para(doc, "Electromechanical Engineer (EQF6), electrical and mechanical plant design · Tehran Technical "
              "University · 1999-2003", space_after=3)
    para(doc, "Authorised marine engineer (LV/MV/HV) · Danish Safety Technology Authority · May 2023",
         space_after=3)
    para(doc, "PRINCE2, certified project manager · AXELOS/PeopleCert", space_after=3)
    para(doc, "Refrigeration and air conditioning (AMU) · Mercantec · 2021", space_after=3)
    para(doc, "STCW, engine room watchkeeper (A-III/1) · Danish Maritime Authority · 2021-2023", space_after=3)
    para(doc, "HF, mathematics and physics · VUC · 2012-2017", space_after=3)

    h1(doc, "Skills")
    para(doc, "Commissioning: FAT, SAT, IQ, OQ, PQ, test scripts, point-to-point checks, integrated systems "
              "testing, punch lists, handover packs and documented acceptance.")
    para(doc, "BMS and controls: building management system, BMS, CTS and SRO at project level, automation "
              "and IO lists, graphics, alarms, trending, integration with HVAC, electrical and ventilation "
              "systems, and SCADA environments.")
    para(doc, "Project management: schedules in MS Project and Primavera, construction management and "
              "project controls, budgets, risk management, procurement, logistics and multi-site resource "
              "allocation, PRINCE2 certified.")
    para(doc, "Financial: full P&L accountability, cost control, forecasting, margin analysis and reporting "
              "to internal leadership and external clients.")
    para(doc, "Safety and quality: construction safety legislation, permits and toolbox talks, quality "
              "standards, inspections, regulated environments including GMP, healthcare and government.")
    para(doc, "Systems and data: Power BI, Excel advanced, Python, SAP, Dynamics 365 F&O.")
    para(doc, "Languages: Danish and English at professional level, Persian native.")
    para(doc, "Practical: based in the Copenhagen area, Danish driving licence, resident and working in "
              "Denmark since 2010, with site presence as the normal working day and regular onsite presence "
              "in Roskilde and at project sites.")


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
