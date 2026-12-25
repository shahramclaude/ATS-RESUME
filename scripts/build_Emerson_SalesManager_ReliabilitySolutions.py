#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Emerson_SalesManager_ReliabilitySolutions.py
Emerson — Sales Manager, Reliability Solutions - Nordics. English document.

Stilvalg (style_guard 3/3 mod #497):
  register : Ordrebogen (ordrebogen er det eneste ærlige dokument i en salgsorganisation)
  åbning   : AG (tallet: hver linje har en kundes underskrift bag sig og en leveringsdato foran)
  struktur : Order book, cadence, customer

Leverance pr. brugerens spec: ÉN docx, én kolonne, ingen tabeller, Calibri 10,5 pt,
navn 17 pt fed, rigtige overskriftsstile, List Bullet, 2 cm margener, hårdt sideskift.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Emerson_SalesManager_ReliabilitySolutions.docx")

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
    for line in ("Emerson",
                 "Control Systems & Software, Nordics",
                 "Mölnlycke, Sweden"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Hiring Manager,", space_after=8)

    para(doc,
         "An order book is the most honest document a sales organisation produces. Every line has a "
         "customer's signature behind it and a delivery date in front of it, and everything else, the "
         "strategy, the pipeline, the presentation, is a claim about an order book that has not "
         "happened yet. I have carried an order and revenue target of my own and a P&L under it, and "
         "the lesson has not changed: the number is a promise about the next twelve months, and it is "
         "kept or broken by the weekly cadence around it.")

    para(doc,
         "Selling Reliability Solutions in the Nordics makes that promise harder rather than easier. "
         "The portfolio is sold as an outcome: condition monitoring, AMS Machinery Health, asset "
         "performance management, predictive analytics, calibration and lifecycle services. Since "
         "AspenTech became part of Control Systems & Software (CSS) in March 2025, the software "
         "story also sits across plant controls rather than beside them, and that is a process "
         "control argument a maintenance manager and a plant director hear differently. Nordic process plants in pharma, "
         "energy, food, mining and pulp are mature buyers, and a sales manager who cannot argue "
         "uptime with a maintenance manager, risk with a plant owner and cross-sell with Final "
         "Control and Measurement & Analytical in the same week will be treated as a supplier rather "
         "than a partner.")

    para(doc,
         "The shape of the role is familiar even though the portfolio is new. A regional order "
         "budget, a team spread over four countries, business areas with their own numbers and a "
         "dotted line to the European Sales Director is an exercise in alignment. I have led 25 "
         "specialists across engineering, procurement and site organisations without owning their "
         "reporting lines, and what aligned them was never authority: it was one shared number, one "
         "weekly rhythm and written rules for who decides what. The same applies to business units, "
         "operations and regional stakeholders who each have business priorities of their own. A "
         "sales manager who can develop the sales team and keep those priorities pointed at the same "
         "order budget is worth more than one who only hits a personal number.")

    h2(doc, "Order book before wish list")
    para(doc,
         "A sales strategy starts as arithmetic. Which accounts carry the order budget, which "
         "contribution each of them makes to business mix, what margin the mix has to deliver and "
         "what that means for the number of customer visits per week. On 37 concurrent CAPEX "
         "projects of DKK 2 to 10 million each, progress, economy and risk lived on one plan that was "
         "rebuilt every month against what had actually been delivered, and a sales organisation "
         "needs the same discipline for the same reason.")

    para(doc,
         "Business development is the other half of it. Opportunities that are not in the account "
         "plan today are where business growth actually comes from, and they are found by walking "
         "plants rather than by waiting for an enquiry: a compressor without condition monitoring, a "
         "valve package nobody has looked at since installation, a calibration backlog with an audit "
         "date behind it. Sales performance is then reviewed against the plan weekly, with "
         "continuous improvement as the standing agenda item rather than an annual initiative.")

    para(doc,
         "Pricing is where that arithmetic meets the customer. I have calculated quotes and tenders, "
         "set the contract basis and carried the margin consequence of both, so a delegation of "
         "authority (DoA) is a practical document to me rather than a policy: the discount I "
         "approve is the margin I have to explain at the next review.")

    h2(doc, "The cadence that keeps a distributed team honest")
    para(doc,
         "A geographically distributed team is only as good as its rhythm. Monday pipeline with the "
         "sales reps, one page showing what moved, what slipped and what died. Monthly order "
         "forecasting with the regional director, where the number is built from commitments rather "
         "than from hope. Quarterly business reviews with the business areas, and the S&OP cycle "
         "feeding demand into operations so that a won order does not become a delivery problem. I "
         "have run that cycle with forecast and contract follow-up, and I know what happens when "
         "the forecast is a wish: operations staffs for it and the customer pays for it. Budgeting, "
         "the POR and the mid-year business reviews are the same numbers read at different zoom "
         "levels, and they only survive that reading if the data behind them is entered by the "
         "person who was in the room, in the CRM and the other business systems rather than in a "
         "private spreadsheet.")

    para(doc,
         "Every person on the team should be able "
         "to answer three questions without opening a document: what number am I measured on, what "
         "does my week look like to reach it, and what will I be better at in six months. Coaching "
         "at a distance is mostly a matter of making those three questions unavoidable and then "
         "being consistent about the follow-up.")

    h2(doc, "Direct and indirect resources")
    para(doc,
         "Both routes to market are familiar: dealers, chains and professional recommenders on one "
         "side, direct selling to business customers on the other. They fail in different ways. A "
         "dealer fails when the margin does "
         "not cover the effort of learning the portfolio, and a direct account fails when nobody "
         "owns the relationship between visits. Both need sales activity plans with named accounts, "
         "timed proposals and a quotation that arrives while the customer still remembers the "
         "meeting.")

    para(doc,
         "Accounts without an assigned sales resource are the test of a sales manager. Somebody has "
         "to cover them, and it should be the person with the mandate to make a decision in the "
         "room rather than a coordinator who has to ask twice. Reliable reporting comes from the "
         "same place: CRM data entered by the person who was in the meeting, not reconstructed on a "
         "Friday afternoon.")

    h2(doc, "Reliability is a maintenance argument")
    para(doc,
         "Reliability is bought by people who are measured on uptime. I have worked on that side of "
         "the table in 24/7 critical infrastructure, where condition monitoring and predictive "
         "maintenance were the difference between a planned stop and a lost night shift. Vibration "
         "and trend data, oil and temperature readings, calibration intervals, spares policy and the "
         "question of whether to repair or replace: I have argued all of it with operations, and I "
         "have been the one carrying the calibration programme with its intervals, traceability and "
         "approvals.")

    para(doc,
         "An asset performance management conversation has to be held in that language. A "
         "maintenance manager does not buy software. He buys the end of a recurring failure and a "
         "number he can defend to his plant director, and the software is the reason the number "
         "holds next year as well.")

    h2(doc, "Speaking the plant's language")
    para(doc,
         "My technical foundation is instrumentation and control from the electrical side: "
         "measurement of flow, pressure, temperature and level, valves and final elements, "
         "calibration and verification, SCADA and DCS environments, and the electrical "
         "infrastructure underneath them in LV, MV and HV. Pharmaceutical plants I know from inside "
         "GMP qualification, and data centres from the power and cooling chain. That gives me "
         "enough technical ground to hold a conversation with a plant engineer without a product "
         "specialist in the room, which is where most of the trust in a technical sales "
         "relationship is won. That industry knowledge is also what makes customer interactions short: two "
         "engineers who both know what a fouled impulse line does to a level reading do not need a "
         "meeting to agree scope.")

    para(doc,
         "Two things in your posting deserve to be stated plainly rather than dressed up. I know "
         "Emerson's portfolio of DeltaV, Ovation, Rosemount, Fisher and AMS from the market rather "
         "than from selling it, which is product knowledge that a quarter of joint customer visits "
         "fixes. And my working languages are Danish and English, not Swedish or Norwegian, so I "
         "lead and sell across the Nordics in English, as I have done in international projects for "
         "20 years.")

    h2(doc, "The customer who calls back")
    para(doc,
         "A trusted advisor and solutions provider is a description of a relationship, not a slide. "
         "In my own company the relationship survived the project because the delivery closed with "
         "documentation and a handover the customer's operation could run without us, and service "
         "agreements were measured on zero critical findings rather than on how busy we looked. "
         "Customers stay for that, and they refer for that.")

    para(doc,
         "Ethical standards are easier to hold when the process is boring. A price that is "
         "documented, a deviation that is logged, a promise that is dated, and an escalation that "
         "goes where the written rules say rather than where the friendship is. I have worked under "
         "an ISO 9001-based quality system and under GMP audit, and both teach the same habit: the "
         "record is the decision.")

    h2(doc, "The first ninety days in the region")
    bullet(doc,
           "First 30 days: read the order budget line by line against the account list, meet every "
           "person on the team in their own territory, visit the ten largest accounts with whoever "
           "owns them today, and learn which part of the portfolio actually carries the margin in "
           "the Nordics rather than in the business plan.")
    bullet(doc,
           "By day 60: a pipeline review that runs weekly with a fixed one-page format, a forecast "
           "built from commitments and reviewed with the Nordic Sales Director, the pricing and "
           "delegation of authority process documented as the team actually uses it, and a named "
           "owner for every account without a sales resource.")
    bullet(doc,
           "By day 90: a sales activity plan per country with named accounts and dates, joint "
           "customer visits with Final Control and Measurement & Analytical scheduled where the "
           "cross-sell is real, a development plan per team member, and the first quarter reviewed "
           "against the order budget with next quarter's actions written down.")

    para(doc,
         "Practical details: I am based near Copenhagen, I can travel regularly across Sweden, "
         "Norway, Finland and Denmark, and I work in Danish and English. References and certificates "
         "are available on request, and I would welcome a conversation about the order budget and "
         "which accounts carry it.")

    para(doc, "Yours sincerely,", space_after=18)
    p = doc.add_paragraph()
    r = p.add_run("Shahram Ajloo")
    r.bold = True


def cv(doc):
    name_block(doc, CONTACT_CV)

    h1(doc, "Profile")
    para(doc,
         "Commercial and technical leader with 20+ years in building services, critical "
         "infrastructure and regulated production. I have carried my own order and revenue target "
         "with a full P&L underneath it in two companies, sold directly and through partners, led "
         "teams across countries and functions, and calculated and negotiated the quotes and tenders "
         "that turned into the order book. My engineering background lets me hold a technical sale "
         "without a specialist in the room: instrumentation and control, electrical infrastructure "
         "from LV to HV, 24/7 operations, and reliability work measured in uptime rather than in "
         "intentions. What I add to a sales leadership team is a manager who can read a plant and a "
         "P&L in the same conversation.")

    h1(doc, "Priorities and Approach")
    bullet(doc,
           "Order budget and P&L. Own order and revenue target carried with a P&L underneath, in "
           "companies of 4 to 10 and 5 to 8 people, with margin, business mix and cash discipline "
           "reviewed monthly rather than at year end.")
    bullet(doc,
           "Strategy and business mix. Quantitative and qualitative sales targets agreed with the "
           "Nordic Sales Director, accounts ranked by what they contribute to orders, "
           "revenue and profitability, with the visit frequency and the proposal pipeline following "
           "the ranking rather than the calendar.")
    bullet(doc,
           "Pricing and delegation of authority. Quote and tender calculation, contract basis and "
           "margin consequence, with discounts approved inside a written mandate and explained at "
           "the next review.")
    bullet(doc,
           "Forecasting and cadence. Weekly pipeline review, monthly order forecasting with "
           "commitments behind every line, S&OP and S&OE cycles, forecast and contract follow-up, "
           "and mid-year business reviews built from the source system.")
    bullet(doc,
           "Leading a geographically distributed team. 25 highly specialised colleagues across "
           "engineering, procurement and site organisations led without owning their reporting "
           "lines; 4 to 10 direct reports; 5 electricians and 3 apprentices; coaching in SLII, GROW "
           "and SBI with performance objectives written per person.")
    bullet(doc,
           "Routes to market. Dealers, chains and professional recommenders alongside direct "
           "selling to business customers, with sales activity plans, named accounts and sales "
           "coverage for accounts that have no assigned sales resource.")
    bullet(doc,
           "CRM and reliable reporting. CRM discipline with pipeline stages, next actions and "
           "forecast dates entered by the person who met the customer, plus Power BI reporting and "
           "SAP as the source system behind the numbers.")
    bullet(doc,
           "Reliability and uptime. Condition monitoring and predictive maintenance practised in "
           "24/7 critical infrastructure, asset management and calibration programme ownership with "
           "intervals and traceability, CMMS-based maintenance planning, spares policy and "
           "repair-or-replace decisions argued with operations.")
    bullet(doc,
           "Instrumentation and control. Process control and instrumentation from flow measurement "
           "and transmitters for pressure, temperature and level through valves and final elements, "
           "calibration and verification, SCADA and DCS environments, Siemens S7 and ABB 800xA "
           "controls, plus electrical distribution, switchgear and substations from LV to HV.")
    bullet(doc,
           "Matrix collaboration. Cross-functional work with business areas, operations, "
           "procurement and site organisations, with escalation ladders and written rules for who "
           "decides what inside a matrix organization.")
    bullet(doc,
           "Customer relationships. 20 years of B2B delivery to business customers, with service "
           "agreements, documented handovers and repeat business as the measure of whether the "
           "relationship survived the project.")
    bullet(doc,
           "Communication and tools. Presentation and interpersonal skills used daily with plant "
           "engineers, procurement and management, excellent written and verbal communication in "
           "Danish and English, computer literacy across business tools such as CRM, SAP ERP, "
           "Microsoft Dynamics 365, Microsoft Project, Power BI and Python, with KPI dashboards "
           "built from the source system rather than assembled by hand at month end.")
    bullet(doc,
           "Nordic mobility. Danish base near Copenhagen with regular travel across Sweden, Norway, "
           "Finland and Denmark, comfortable with weeks away from home, and English as the working "
           "language across borders.")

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
           "Customer development and order intake from requirement dialogue to signed delivery, "
           "with field sales work at customer sites, pricing, scope and contract basis agreed before "
           "work started.")
    bullet(doc,
           "Matrix leadership of two parallel organisations with shared people and one combined "
           "plan, with written rules on what takes precedence.")

    para(doc, "ELOHVAC ApS · Copenhagen · Owner and technical director, authorised marine engineer "
              "(LV/MV/HV)", bold=True, space_after=2)
    para(doc, "May 2023 - November 2026 · own order and revenue target, 5 electricians and 3 "
              "apprentices", space_after=3)
    bullet(doc,
           "Electrical, ventilation and climate installations sold, calculated and delivered to "
           "business customers, with quotes, tenders, subcontractors, quality assurance and handover "
           "documentation as one chain.")
    bullet(doc,
           "Service agreements and customer relationships carried over years, measured on zero "
           "critical findings and on customers who came back with the next project.")
    bullet(doc,
           "Protection, access control and monitoring systems (ABA/ABV, PDS, fibre) installed, "
           "tested and handed over with as-built documentation.")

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
           "Predictive and preventive maintenance on pumps, HVAC, high-voltage switchgear and "
           "SCADA, with condition data and trend readings deciding when to intervene rather than "
           "the calendar.")
    bullet(doc,
           "5S, standard work and PDCA on workshop and stores, with LOTO, risk assessment and "
           "near-miss reporting as daily practice.")

    para(doc, "ARJ Engineering · Tehran · Electromechanical technician and production team leader",
         bold=True, space_after=2)
    para(doc, "December 2003 - March 2010 · 12 technicians, fitters and engineers", space_after=3)
    bullet(doc,
           "Machine workshop production of electric motors, pumps and submersible pumps, with "
           "tolerance-critical machining and final inspection and testing against the drawing.")
    bullet(doc,
           "Shift planning, materials management and target steering, with root cause analysis and "
           "corrective actions on recurring defects.")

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
    para(doc, "Sales and commercial: order budget, revenue and business mix, sales strategies, "
              "sales activity plans, pricing processes, delegation of authority, proposals and "
              "quotations, order forecasting, tender and contract negotiation, key accounts.")
    para(doc, "Channels: direct and indirect sales, dealers, chains and professional recommenders, "
              "coverage for accounts without assigned resources, partner margin and enablement.")
    para(doc, "Leadership: team management and geographically distributed teams, performance "
              "objectives, coaching (SLII, GROW, SBI), performance reviews, matrix leadership, "
              "escalation ladders, stakeholder management in a matrix organization.")
    para(doc, "Reliability and maintenance: condition monitoring, predictive maintenance, "
              "calibration and verification, CMMS planning, spares policy, asset reliability, "
              "lifecycle services, 24/7 operations.")
    para(doc, "Instrumentation and control: flow, pressure, temperature and level measurement, "
              "valves and final elements, SCADA, DCS environments, BMS, EPMS and DCIM, industrial "
              "automation applications and solutions.")
    para(doc, "Electrical infrastructure: LV, MV and HV, switchgear, substations, UPS and batteries, "
              "standby generators, protection and access control, PDS and fibre.")
    para(doc, "Quality and compliance: ISO 9001 quality management, GMP qualification, deviation "
              "and change control, audit readiness, ethical standards and policy compliance, "
              "customer-focused culture.")
    para(doc, "Systems and tools: CRM, SAP ERP, CMMS, Microsoft Project, Power BI, Python, and "
              "reliable reporting built from the source system rather than from a spreadsheet.")
    para(doc, "Sectors: pharmaceutical and life science, energy and utilities, data centres and "
              "critical infrastructure, manufacturing, wastewater and construction, with a working "
              "knowledge of the maintenance organisation each of them runs.")
    para(doc, "Languages: Danish (native), English (professional working proficiency), Persian "
              "(native).")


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
    core.title = "Application: Sales Manager, Reliability Solutions - Nordics (Emerson)"
    core.author = "Shahram Ajloo"
    core.subject = "Cover letter and CV"
    core.keywords = ("technical sales, sales management, order budget, forecasting, reliability, "
                     "condition monitoring, instrumentation, process control, Nordics")
    core.language = "en-GB"

    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
