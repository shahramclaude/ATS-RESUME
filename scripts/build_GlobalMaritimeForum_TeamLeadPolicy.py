#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_GlobalMaritimeForum_TeamLeadPolicy.py
Global Maritime Forum, Team Lead, Policy & Government Engagement,
Decarbonisation. English letter plus CV, one DOCX, remote/HQ
Copenhagen, deadline 24 January 2027.
Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #556):
  register : Curious, collaborative, concrete
  aabning  : G (the question: a good policy room starts with a
             question nobody can answer alone)
  struktur : People, projects, policy

User confirmations 28.12.2026 (ask_user): standing education
rule (profil:184) carried forward: no degree level or equivalence
claim in the letter, educations unchanged in the CV only;
engineering/energy-systems grounding direct general, public
policy and economics built with the team. Political decision
processes, municipal context and multi-stakeholder project
leadership direct general; intergovernmental and
government-relations machinery and maritime regulation built with
the team in the role; maritime ground limited to marine engineer
education, STCW training and practical boat handling, no sea
service and no maritime industry claim (boundary profil:234
stands). English writing, decision papers and analyses direct
general as documented method; published-report authorship and
senior public-sector/industry network built with Research &
Analysis and the team, no claim. Fresh English letter + CV
addressed to Marieke Beckmann; based in Denmark, remote/HQ
flexible, 30 travel days accepted.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_GlobalMaritimeForum_TeamLeadPolicy.docx")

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

    para(doc, "28 December 2026", space_after=8)
    for line in ("Team Lead, Policy & Government Engagement, Decarbonisation",
                 "Global Maritime Forum, Copenhagen (remote/HQ)",
                 "Application for Team Lead, Policy & Government Engagement"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Marieke Beckmann,", space_after=8)

    para(doc,
         "A good policy room starts with a question nobody in "
         "the room can answer alone. The Global Maritime Forum "
         "builds its work on that habit, and so do I. "
         "Zero-emission vessels on deep-sea routes by 2030 need "
         "shipowners, fuel producers, ports, financiers and "
         "governments to move shipping in the same direction, at "
         "different speeds, with different constraints. Somebody "
         "has to hold the shared picture, scope the work that "
         "follows, and keep the team delivering while priorities "
         "move. That is the job I am applying for.")

    h1(doc, "People: a team that grows into the work")

    para(doc,
         "Line management in this team means prioritising "
         "projects and allocating people, resources and budget "
         "where they change the outcome. My pattern is simple "
         "and repeated: clear priorities, 1:1 conversations that "
         "are kept, and development treated as part of delivery "
         "rather than a calendar event. I have led teams of 12 "
         "to 25 people over more than 20 years, and built "
         "competence plans, performance conversations and "
         "development paths as formal frames. Situational "
         "leadership keeps direction firm where the task needs "
         "it and gives room where experience carries the work.")
    para(doc,
         "Professional development sits in the day-to-day work: "
         "feedback close to the task, delegation that matches "
         "competence, and sparring when a project changes "
         "character. In a team across cultures and time zones, "
         "that rhythm matters more, not less. Political decision "
         "processes at general level are familiar ground from "
         "work in a municipally owned utility with municipalities "
         "as owners, where decisions were prepared, argued and "
         "followed through the same machinery. The "
         "intergovernmental and government-relations machinery "
         "of your work is built with the team from day one.")

    h1(doc, "Projects: scope first, delivery with risks visible")

    para(doc,
         "The portfolio runs at different levels of maturity, "
         "established workstreams next to initiatives that still "
         "need a shape. Scoping is where quality is decided: "
         "the question, the owners, the budget, the risk picture "
         "and the form of the output. I have held 37 concurrent "
         "projects in one plan with scope, economy, risks and "
         "resources followed as one basis, and built capacity "
         "models that show where delivery breaks before it "
         "breaks in practice. Outputs leave the team on time and "
         "on budget when those lines are visible early.")
    para(doc,
         "New opportunities in EMDEs need the same discipline "
         "with an extra layer: local partners, different "
         "decision cultures and risks that only become visible "
         "close to the work. My international delivery work has "
         "run through matrix organisations and client sites in "
         "changing conditions, with written priorities and "
         "follow-up as the control. Risks across the portfolio "
         "are named, owned and revisited in a fixed rhythm with "
         "the team, not collected in a list after the fact.")

    h1(doc, "Policy: shared understanding that survives interests")

    para(doc,
         "Convening is the core craft: industry-government "
         "collaborations under the Getting to Zero Coalition and "
         "task forces that deliver recommendations, closed-door "
         "public-private dialogues, public events and insights "
         "that decision-makers can act on. I bring "
         "multi-stakeholder project leadership from regulated "
         "and public-adjacent environments, decision bases "
         "prepared for management and senior decision-makers, "
         "and environmental assessment and permitting processes "
         "from early studies. The maritime policy machinery, IMO "
         "processes included, is specialist ground I build with "
         "the team and the other Team Leads.")
    para(doc,
         "The technical side of the transition is familiar from "
         "the engineering end: energy costs reduced 40% through "
         "a PDCA programme measured against baseline, CO2 "
         "reduction plans developed and carried through, and "
         "practical GHG accounting across scopes in ESG work. "
         "That grounds the policy questions I ask: who pays, "
         "what moves first, and what makes the early move safe "
         "enough to repeat. My writing carries decision papers, "
         "management reporting and analyses in English; "
         "published reports and the senior public-sector and "
         "industry network are built with Research & Analysis "
         "and the team in the role. Based in Denmark, I can work "
         "remote with Copenhagen as HQ, and 30 travel days a "
         "year fits the work. A conversation with you fits my "
         "calendar, whenever it suits yours.")

    para(doc, "Kind regards", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)

def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profile")

    para(doc,
         "Team Lead, Policy & Government Engagement, with more "
         "than 20 years of experience leading teams of 12 to 25 "
         "people and delivering multidisciplinary projects on "
         "time and on budget, most recently 37 concurrent "
         "projects held in one plan. Line management with "
         "prioritisation, resource and budget allocation, 1:1 "
         "development conversations and competence planning as "
         "daily practice. Multi-stakeholder project leadership "
         "from regulated and municipally owned environments, "
         "with political decision processes at general level. "
         "Energy transition grounding from engineering delivery: "
         "energy costs reduced 40% through measured PDCA work "
         "and CO2 reduction plans developed and carried through "
         "as climate mitigation in practice. English at full "
         "professional proficiency, verbal and written. Based in "
         "Denmark, remote with Copenhagen as HQ, 30 travel days "
         "accepted.")

    h1(doc, "Priorities and Approach")

    bullet(doc,
           "Prioritises projects and allocates staff, resources "
           "and budget across the portfolio, with risks named, "
           "owned and followed in a fixed rhythm.")
    bullet(doc,
           "Professional development through kept 1:1 "
           "conversations, competence plans and development and "
           "evaluation processes, close to the daily work.")
    bullet(doc,
           "Scopes and designs project and engagement "
           "opportunities with the team, from the first question "
           "to outputs delivered on time, on budget and in "
           "quality.")
    bullet(doc,
           "Convenes industry-government collaborations under "
           "the Getting to Zero Coalition and task forces, "
           "closed-door dialogues and public events towards "
           "actionable recommendations.")
    bullet(doc,
           "Builds government relations and industry relations "
           "with the Industry Action team, fosters Coalition "
           "membership across the value chain and strategic "
           "geographies, and builds EMDE opportunities with "
           "local partners.")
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
           "Critical electrical and mechanical operation around the clock: pumps, HVAC, high voltage boards and SCADA. The plant sat in a municipally owned utility, with municipalities as owners and political decision processes as the frame.")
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
         "Team leadership: line management of teams up to 25 "
         "people, prioritisation and allocation of people, "
         "resources and budget, 1:1 talks, coaching, performance "
         "conversations (MUS/GRUS), competence matrices and "
         "development paths as fixed rhythm. Situational "
         "leadership (SLII), delegation by competence and "
         "conflict handling close to the work, technical and "
         "personnel alike. Matrix leadership across two parallel "
         "organisations with written priorities.")
    para(doc,
         "Project delivery: scope, budget, schedule, risks and "
         "quality managed as one basis from first question to "
         "handover; 37 concurrent projects and 11 concurrent "
         "plant projects held in one plan; self-built capacity "
         "models (Excel/Python) for throughput, bottlenecks and "
         "scenarios; portfolio dashboards and KPI reporting. "
         "Engagement with stakeholders, stakeholder management "
         "across clients, partners, authorities and disciplines, "
         "decision bases and reporting for management and senior "
         "decision-makers, meeting ownership with agendas, "
         "contributions collected and summaries that leave "
         "ownership and deadlines clear.")
    para(doc,
         "Energy, policy and writing: energy optimisation with "
         "costs reduced 40% measured against baseline, CO2 "
         "reduction plans developed and carried through, "
         "mitigation measures followed in practice, practical "
         "GHG accounting (scope 1, 2 and 3) and sustainability "
         "reporting data work. Political decision processes at "
         "general level from a municipally owned utility with "
         "municipalities as owners; environmental assessments "
         "and permitting processes in project work. English at "
         "full professional proficiency, verbal and written, "
         "with decision papers and analyses as documented "
         "writing practice. Tools: PRINCE2, OKR, RACI in "
         "practice, Power BI, Excel/Power Query, SAP, CMMS, "
         "Dalux FM, MS Project.")




def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Team Lead, Policy & Government Engagement, Decarbonisation: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
