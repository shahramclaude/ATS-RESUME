#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Terma_ProgramManager_NavalC2.py
Terma — Program Manager, Naval & C2 (Req. 1628), Lystrup or Søborg. English document.

Stilvalg (style_guard 3/3 mod #499):
  register : Programkontrakten (én kunde, flere projekter, ét løfte)
  åbning   : AI (løftet: et program er ikke et stort projekt, men flere løfter til samme kunde)
  struktur : Direction, obstacles, priorities

Leverance pr. brugerens spec: ÉN docx, én kolonne, ingen tabeller, Calibri 10,5 pt,
navn 17 pt fed, rigtige overskriftsstile, List Bullet, 2 cm margener, hårdt sideskift.
Ingen foto, ingen alder (Termas anmodning om unbiased evaluering).
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Terma_ProgramManager_NavalC2.docx")

NAME = "Shahram Ajloo"
CONTACT = "+45 93 99 95 14 | ajlooshahram@gmail.com | Måløv, Denmark | linkedin.com/in/shahramajloo"
CONTACT_CV = "Måløv, Denmark · ajlooshahram@gmail.com · +45 93 99 95 14 · linkedin.com/in/shahramajloo"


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

    for hname, before, after in (("Heading 1", 14, 4), ("Heading 2", 10, 3)):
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


def letter(doc):
    name_block(doc)

    para(doc, "25 December 2026", space_after=8)
    for line in ("Terma A/S",
                 "Naval & C2, Program Excellence",
                 "Lystrup and Søborg, Denmark"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Hiring Manager,", space_after=8)

    para(doc,
         "A program is not a large project. It is several promises to the same customer, made at "
         "different times, that have to come true in an order the customer can live with. That is "
         "why a Program Manager has to hold two things at once: the single contract that started the "
         "program, and the ten decisions that have happened since. I have done that work, with "
         "project managers and specialists reporting into me on paper and, more often, not on paper "
         "at all, and it is the part of management I would choose again. Your purpose, Securing "
         "People through Advanced Technology, is a statement about consequences rather than products, "
         "and mission critical solutions only stay critical when somebody is accountable for them "
         "after the contract is signed. The three verbs in the posting, setting a direction, removing "
         "obstacles, and aligning priorities, are close to a complete job description.")

    para(doc,
         "Terma enters this year with an order backlog of 6.9 billion kroner, an order intake that "
         "grew by 43 percent and close to 600 new colleagues. Growth of that shape moves the "
         "difficulty from winning the contract to delivering several of them at the same time. In "
         "Naval & C2 it is concrete: C-Flex in export, BMD-Flex with a NATO customer, development "
         "for NATO AGS, new capabilities to the Royal Danish Navy and arctic ship design, all "
         "running in an organisation of about a hundred people across Lystrup outside Aarhus and "
         "Søborg. Command and control, surveillance, radar and sensors sit on one platform "
         "architecture, the teams work agile with Scrum, and the customers are navies and defence "
         "organisations in several countries. Program Excellence exists precisely because that load "
         "has to be carried without losing the customer in the process.")

    para(doc,
         "I am applying for the Søborg base. My background is engineering and operations, with a "
         "marine engineer's authorisation, and my working life has been spent on technical delivery "
         "to business customers, public authorities and one regulated pharmaceutical environment. "
         "The defense and aerospace industry is a new domain for me, and so is a technology-driven "
         "international environment of this scale. Programs, contracts, budgets and the discipline of "
         "removing obstacles for people who do not report to me are not new. I have spent most of my "
         "career in roles where the job was to remove obstacles rather than to describe them.")

    h2(doc, "Direction before detail")
    para(doc,
         "Overall planning on a program means making the trade-offs visible before they are made "
         "for you, and program planning is only useful if it is the same plan the projects work "
         "from. Which project carries the customer's critical milestone this quarter, which one "
         "can slip without anyone outside the program noticing, and which one is quietly becoming "
         "the reason the others will be late. On 37 concurrent CAPEX projects worth 2 to 10 million "
         "kroner each, that ranking sat on one plan and was rebuilt every month against what had "
         "actually been delivered. The plan was never the truth. It was the argument, and it was "
         "better than having no argument.")

    para(doc,
         "Coaching and developing others is the other half of direction, and a program manager who "
         "cannot develop others will not have anyone left to develop in two years. It is also how alignment "
         "actually happens on complex projects. A program manager who solves "
         "the projects personally becomes the bottleneck in week three. My method is a weekly "
         "one-to-one with each project manager, three questions on the table: what will be late, what "
         "do you need from me, and what are you not telling the customer yet. The last question is "
         "the one that saves programs.")

    h2(doc, "Removing obstacles is the work")
    para(doc,
         "Most of a program manager's day is spent on the interfaces between projects rather than "
         "inside them. A supplier who delivers to two projects on the same week, a test slot that "
         "three teams believe they own, a customer decision that has to be taken before a design "
         "review, a quality question that stops a build. I have worked inside a matrix for most of "
         "my career, leading 25 highly specialised colleagues across engineering, procurement and "
         "site organisations without owning their reporting lines, which teaches one thing above "
         "all: influence without formal line authority is a practice, not a personality trait.")

    para(doc,
         "In practice it looks like an escalation ladder that everybody has agreed to, a decision log "
         "where the date and the owner are written down, and a rule that a decision which is not "
         "taken by Friday is taken at the level above. Risk management on a program is the same "
         "discipline applied ahead of time, and internal stakeholders need the same clarity as "
         "customers do. Obstacles that stay invisible become schedule problems, and schedule problems "
         "become commercial problems eight weeks later.")

    h2(doc, "The numbers on a program")
    para(doc,
         "Financial performance and commercial performance are the same conversation, built from four "
         "questions asked every month. What "
         "have we committed to, what have we spent against it, what is the forecast for the rest, and "
         "what has changed in the contract since the last review. I have carried a full P&L in two "
         "companies, with budgeting, forecasting and monthly reporting in SAP, and I have led "
         "proposal, contract and change-management work from the first quotation to the signed "
         "change order.")

    para(doc,
         "Supplier management sits underneath it, because a supplier who is late on two projects at "
         "once is a program risk rather than a project problem. Change management deserves its own "
         "sentence. A program loses margin in the small changes "
         "nobody wrote down: an extra test, a rework loop, a customer request that was answered helpfully "
         "on a call. The rule I work by is that a change is either inside the contract or it is a "
         "change order, and there is no third category that is only a favour.")

    h2(doc, "One customer, several projects")
    para(doc,
         "Customer engagement at program level is not the sum of the project relationships, and "
         "successful customer delivery is judged on the whole rather than on each contract. It is a "
         "single story about what has been promised, what has been delivered and what has been "
         "learned, told consistently by everyone who meets the customer, from contract to final "
         "handover. I have kept that story "
         "straight for twenty years with business customers and with public authorities, through "
         "deliveries that went well and a few that did not, and the customers who stayed were the "
         "ones who heard the bad news from me before they heard it from anyone else.")

    para(doc,
         "Suppliers and partners sit on the same map. In my own companies they were managed on "
         "contract, documentation and quality, with self-inspection checked rather than trusted, and "
         "with an escalation that went where the written rules said rather than where the friendship "
         "was. That is also how I would treat a supplier on a Terma program.")

    h2(doc, "The naval domain and the clearance")
    para(doc,
         "My technical foundation points at sea more than at land. I am an authorised marine engineer "
         "with engine room watchkeeping behind me, I have worked with high-voltage and medium-voltage "
         "installation, switchgear, control systems and SCADA in critical infrastructure, and I have "
         "spent years in environments where an outage is not an inconvenience but an incident. What I "
         "do not have is defence program experience, and I would rather say so than let it be "
         "discovered in the second interview. What I bring instead is a delivery discipline that was "
         "built in regulated and mission-critical environments, and the habit of learning a domain "
         "from the engineers who own it.")

    para(doc,
         "On the security clearance I can confirm both requirements. I hold a Danish permanent "
         "residence permit, I have lived and worked in Denmark since 2010, and I have no prior "
         "clearance because no role has required one. I am ready to go through the Danish Defence "
         "Intelligence Service process, and the people in my household pose no risk to that "
         "evaluation.")

    para(doc,
         "A trusted relationship builder is what your posting asks for, and that reputation is built "
         "in the weeks when nothing is going well rather than in the weeks when everything does. The "
         "culture you describe as built on trust, collaboration, and knowledge sharing is also the "
         "only kind that survives a program with a slipping milestone, because knowledge sharing is "
         "what stops two projects making the same mistake in the same month. I have left photo and age "
         "out of this application in line with your commitment to equal opportunities, and I read your "
         "line about being diverse in skills and equal in value as a description of how a program team "
         "has to work anyway.")

    h2(doc, "The first ninety days")
    bullet(doc,
           "First 30 days: read every contract in the program line by line, meet each project manager "
           "and their customer counterpart, walk the delivery organisation from engineering through "
           "production and test, and build one page that shows what the customer has been promised "
           "against what the projects are actually doing.")
    bullet(doc,
           "By day 60: a program-level plan with the critical path across projects rather than inside "
           "them, a risk register limited to the ten risks that could stop the program, an escalation "
           "ladder agreed with the business area, and the financial baseline reviewed against the "
           "forecast in SAP.")
    bullet(doc,
           "By day 90: a monthly program review with the customer running on a fixed agenda, change "
           "control working as a habit rather than as an argument, the first round of knowledge "
           "sharing with the other programs in Program Excellence, and a written view of where this "
           "program will be at the end of the year.")

    para(doc,
         "Practical details: I would be based in Søborg, travel to Lystrup and to customer sites when "
         "the program needs it, and work in English and Danish. My CV is attached, and I would "
         "welcome a conversation about the program, its projects and where it hurts today.")

    para(doc, "Yours sincerely,", space_after=18)
    p = doc.add_paragraph()
    r = p.add_run("Shahram Ajloo")
    r.bold = True


def cv(doc):
    name_block(doc, CONTACT_CV)

    h1(doc, "Profile")
    para(doc,
         "Program and project leader with 20+ years in technical delivery, critical infrastructure "
         "and regulated production. I have carried overall responsibility for customer programs made "
         "of several interconnected projects, with dedicated project managers reporting to me on "
         "complex projects in a technology-driven environment, and "
         "with accountability for the customer relationship, commercial performance, planning and "
         "risk. Full P&L responsibility in two companies, budgeting and forecasting in SAP, and "
         "proposal, contract and change-management work from first quotation to signed change order. "
         "My engineering foundation is electrical and mechanical with a marine engineer's "
         "authorisation, and my leadership practice is influence without formal line authority: 25 "
         "highly specialised colleagues coordinated across engineering, procurement and site "
         "organisations.")

    h1(doc, "Priorities and Approach")
    bullet(doc,
           "Program ownership. Overall responsibility for a customer program with several "
           "interconnected projects, each with its own project manager, and one program plan that "
           "shows the critical path across them rather than inside them.")
    bullet(doc,
           "Customer accountability. Primary point of contact at program level, with the promise, the "
           "delivery and the learning told as one story and bad news delivered before the customer "
           "finds it elsewhere.")
    bullet(doc,
           "Commercial performance. Budget, forecast, margin and cash on the program, with a monthly "
           "review of what is committed, what is spent, what is forecast and what has changed in the "
           "contract.")
    bullet(doc,
           "Proposal, contract and change management. Quotation and tender work, contract basis, "
           "change orders and the discipline that a change is either inside the contract or it is a "
           "change order.")
    bullet(doc,
           "Risk at program level. A register limited to the risks that can stop the program, owned "
           "and dated, reviewed weekly, with escalation to the level above when a decision is not "
           "taken where it belongs.")
    bullet(doc,
           "Coaching project managers. Weekly one-to-one with three questions: what will be late, "
           "what do you need from me, and what are you not telling the customer yet. Coaching in "
           "SLII, GROW and SBI.")
    bullet(doc,
           "Matrix leadership. Influence without formal line authority across engineering, "
           "procurement, production, quality and site organisations, with escalation ladders and "
           "written decision rules instead of informal pressure.")
    bullet(doc,
           "Supplier and partner management. Contracts, documentation and quality followed up with "
           "self-inspection checked rather than trusted, and delivery escalation handled early and in "
           "writing.")
    bullet(doc,
           "Planning and delivery control. Stage gates, schedules, resource planning, RACI, stage "
           "reporting and handover packages across portfolios of 11 and 37 parallel projects.")
    bullet(doc,
           "ERP and reporting. SAP as the working system for budget, materials, cost follow-up and "
           "monthly reporting, with Power BI dashboards and Microsoft Project for the plan.")
    bullet(doc,
           "Technical foundation. Electrical and mechanical engineering, marine engineer's "
           "authorisation in LV, MV and HV, engine room watchkeeping (STCW), control systems and "
           "SCADA, and years in mission-critical operations where an outage is an incident.")
    bullet(doc,
           "Language and mobility. Danish and English as working languages, Danish permanent "
           "residence since 2010, and ready to undergo security clearance vetting by the Danish "
           "Defence Intelligence Service.")

    h1(doc, "Experience")

    para(doc, "Data Power Consultant ApS · Copenhagen · CTO, AI department, and authorised marine "
              "engineer (LV/MV/HV) responsible for electrical engineering and ventilation",
         bold=True, space_after=2)
    para(doc, "2024 - present · full P&L responsibility, 4-10 specialists", space_after=3)
    bullet(doc,
           "Industrial and technical applications for business customers: requirement analysis, "
           "system architecture, integration with the customer's own systems, commissioning and a "
           "handover the customer's operation could run without us.")
    bullet(doc,
           "Commercial responsibility from requirement dialogue to signed delivery, with pricing, "
           "scope and contract basis agreed before work started.")
    bullet(doc,
           "Matrix leadership of two parallel organisations with shared people and one combined "
           "plan, with written rules on what takes precedence.")

    para(doc, "ELOHVAC ApS · Copenhagen · Owner and technical director, authorised marine engineer "
              "(LV/MV/HV)", bold=True, space_after=2)
    para(doc, "May 2023 - November 2026 · full P&L responsibility, 5 electricians and 3 apprentices",
         space_after=3)
    bullet(doc,
           "Customer programs and projects delivered to business customers, with the customer "
           "relationship owned from quotation through contract changes to handover.")
    bullet(doc,
           "External suppliers and subcontractors managed on contract, documentation and quality, "
           "with self-inspection checked rather than trusted.")
    bullet(doc,
           "Service agreements and customer relationships carried over years, measured on zero "
           "critical findings rather than on activity.")

    para(doc, "Novo Nordisk A/S · Kalundborg and Bagsværd · Senior commissioning engineer and "
              "project leader, electrical systems", bold=True, space_after=2)
    para(doc, "November 2022 - July 2024 · 37 concurrent CAPEX projects, DKK 2-10 million each",
         space_after=3)
    bullet(doc,
           "CAPEX portfolio of 37 concurrent projects led on one plan, with progress, economy, risk, "
           "KPI reporting and resources reviewed monthly and the plan rebuilt against what had been "
           "delivered.")
    bullet(doc,
           "Commissioning and qualification with FAT and SAT, IQ, OQ and PQ under GMP, FDA and EMA "
           "requirements, and zero critical findings at handover.")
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
           "and SCADA, including preventive maintenance and acute fault-finding on all three shifts.")
    bullet(doc,
           "5S, standard work and PDCA on workshop and stores, with LOTO, risk assessment and "
           "near-miss reporting as daily practice.")

    para(doc, "ARJ Engineering · Tehran · Electromechanical technician and production team leader",
         bold=True, space_after=2)
    para(doc, "December 2003 - March 2010 · 12 technicians, fitters and engineers", space_after=3)
    bullet(doc,
           "Product and portfolio responsibility for a production line of electric motors, pumps and "
           "submersible pumps, including roadmap, business case, launch and price and margin "
           "decisions across the product lifecycle.")
    bullet(doc,
           "Machine workshop production with tolerance-critical machining and final inspection and "
           "testing against the drawing, plus shift planning and target steering for 12 technicians, "
           "fitters and engineers.")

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
    para(doc, "Program and project management: program ownership, program planning, portfolios, "
              "stage gates, critical path, resource planning, RACI, earned value management, KPI and "
              "risk registers, escalation ladders, PRINCE2, agile and Scrum team interfaces.")
    para(doc, "Commercial: P&L responsibility, budgeting, forecasting, margin and cash follow-up, "
              "proposal and tender work, contract management, change management and change orders.")
    para(doc, "Customer and stakeholders: customer relationship at program level, primary point of "
              "contact, stakeholder management across business areas, suppliers and partners, "
              "governance and monthly reporting.")
    para(doc, "Leadership: coaching project managers, situational leadership (SLII), GROW, SBI, "
              "performance reviews, matrix organization, influencing without formal line authority.")
    para(doc, "Engineering: electrical and mechanical systems, LV, MV and HV, switchgear, "
              "substations, control systems, SCADA, PLC environments, marine engine rooms, STCW "
              "watchkeeping, and data centre infrastructure delivered and documented.")
    para(doc, "Operations and quality: mission-critical 24/7 operations, LOTO and permit discipline, "
              "ISO 9001 quality management, technical documentation, deviations and change control, "
              "audit readiness, Lean and continuous improvement with 5S, PDCA and A3.")
    para(doc, "Systems: SAP ERP, Microsoft Dynamics 365, CMMS, Microsoft Project, Power BI, Python, "
              "and reporting built from the source system rather than from a spreadsheet.")
    para(doc, "Security: Danish permanent residence permit, resident and working in Denmark since "
              "2010, no prior clearance, ready for vetting by the Danish Defence Intelligence "
              "Service.")
    para(doc, "Languages: Danish (native), English (professional working proficiency), Persian "
              "(native).")
    para(doc, "Working practice: a weekly one-to-one with every project manager, one page of program "
              "status that a customer could read without a translation, and a decision log that shows "
              "who decided what and when, because the question always comes back a quarter later. I "
              "would rather hold a short review every month than a long post-mortem at the end of a "
              "program that everyone already knew was slipping, and I would rather be the person who "
              "says a date has moved than the person who explains why nobody said it earlier.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    doc.add_page_break()
    cv(doc)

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
    core.title = "Application: Program Manager, Naval & C2 - Terma (Req. 1628)"
    core.author = "Shahram Ajloo"
    core.subject = "Cover letter and CV"
    core.keywords = ("program management, customer program, commercial performance, contract "
                     "management, change management, matrix leadership, risk management, defence")
    core.language = "en-GB"

    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
