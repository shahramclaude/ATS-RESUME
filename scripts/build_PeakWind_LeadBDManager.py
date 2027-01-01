#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_PeakWind_LeadBDManager.py
PEAK Wind, Lead Business Development Manager, Asset &
Operations Management. English letter plus CV, one DOCX,
semi-flexible base with Denmark preference, deadline
22 January 2027.
Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #557):
  register : Pragmatic growth, hands-on detail
  aabning  : D (tallet: 2.5 GW under management, 5-8 GW behind it)
  struktur : Pipeline, proposals, partnerships

User confirmations 28.12.2026 (ask_user): sales leadership,
new business and customer relationship development, tendering
and proposals, pricing, contract negotiation and full P&L
responsibility (formulation only, profil:218) direct general as
documented; CRM, pipeline and forecast discipline direct general
without system names. The active owner/investor/developer
network in wind/solar/BESS and won OMA/AMA mandates are built
with the regional teams in the role, no network or mandate
claim, and no sales or margin figures invented. Solar, storage,
hydrogen/PtX and hybrid at general level direct general;
onshore/offshore wind asset operations and the turbine side
built with regional and technical teams, no wind turbine or
OEM-aftermarket claim (boundary profil:220 stands). Contract
structuring, negotiation, amendments and extensions direct
general as documented; OMA/AMA frameworks with legal and
regional colleagues. Fresh English letter + CV addressed to
People & Development; Denmark base (Maloev in CV, Copenhagen
area preferred), semi-flexible arrangement and international
travel as needed direct as work form, no relocation claim.
Educations in CV only.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_PeakWind_LeadBDManager.docx")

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
    for line in ("Lead Business Development Manager, Asset & Operations Management",
                 "PEAK Wind (semi-flexible base, Denmark preference)",
                 "Application for Lead Business Development Manager"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear People & Development team,", space_after=8)

    para(doc,
         "2.5 GW under management. Another 5 to 8 GW behind it "
         "in development and construction. Those numbers carry "
         "the mandate of this role in one line: the asset management and operations "
         "business already operates at "
         "scale, and the next growth comes from winning the "
         "right owners, shaping offers they can sign, and "
         "extending the agreements already in place. "
         "Origination is the job. That commercial end is "
         "documented work for me, in tenders, proposals, contract "
         "negotiation, service agreements and full P&L "
         "responsibility over more than 20 years. The detail is "
         "close enough to check, and the judgement shown when "
         "scope, price and risk pull in different directions.")

    h1(doc, "Pipeline: opportunities found, developed, converted")

    para(doc,
         "Global origination starts with a clear view of where "
         "the next mandate can come from: owners, investors and "
         "developers across onshore and offshore wind, solar, "
         "BESS and hybrid solutions, each with different "
         "priorities and constraints. My documented pattern is "
         "pipeline discipline as a routine, not a campaign: "
         "sales leadership including team leaders and sales "
         "teams, new business and customer relationship "
         "development at general level, and CRM, pipeline and "
         "forecast discipline carried as weekly practice without "
         "invented system names. The active owner, investor and "
         "developer network in renewables is built with the "
         "regional teams in the role; the commercial method is "
         "already in place. Stakeholders meet one commercial voice in that method.")
    para(doc,
         "New products and services follow the same rule: "
         "practical offers shaped from customer needs, with "
         "scope, pricing, risk and customer value decided before "
         "launch, and revenue and margin consequences visible in "
         "the business case. Product portfolio responsibility "
         "with roadmaps, business cases and price and margin "
         "decisions is documented practice from an earlier "
         "production portfolio, and advisory deliveries have run "
         "from analysis to improvement to implementation with "
         "customers. Solar, storage, hydrogen and PtX sit in my "
         "direct general sector experience at general level. "
         "Wind asset operations are built with the regional and "
         "technical teams, whose turbine-side knowledge stays "
         "with them.")

    h1(doc, "Proposals: from first scope to signed agreement")

    para(doc,
         "The proposal, bid and tender process is structured "
         "work: opportunity identified, expertise assembled, "
         "scope priced, risks named and quality checked before "
         "anything is submitted. Tendering, calculation and "
         "offer work is documented delivery practice, including "
         "tender material written by me and agreements with "
         "suppliers and subcontractors followed through "
         "execution. Commercial governance improves the same "
         "way: review gates that catch weak pricing or unpriced "
         "risk while there is still time to change the offer, "
         "not after award.")
    para(doc,
         "Agreements are structured and negotiated the same way, "
         "new ones and changes to existing ones: amendments, "
         "extensions and scope expansions balanced between the "
         "customer requirements and our commercial interests. "
         "Contract negotiation on scope, price and schedule, "
         "agreement changes in established contract forms, and "
         "service contracts built, owned and followed up with "
         "response time and quality as KPI are documented "
         "practice. OMA and AMA frameworks are worked with legal "
         "and regional colleagues in the role, where the "
         "long-term service logic meets the contract form.")

    h1(doc, "Partnerships: existing clients, wider mandates")

    para(doc,
         "Growth on existing contracts comes from knowing the "
         "customer agenda better than the contract describes: "
         "where the portfolio hurts, what the next phase needs, "
         "and which service takes weight off the owner team. "
         "Relationships deepen through that usefulness, and "
         "strategic partnerships follow the same logic. Indirect "
         "sales through dealers, chains and professional "
         "referrers as a documented go-to-market pattern sits "
         "next to direct customer work in my background. Senior "
         "stakeholder management at senior and board level is "
         "a familiar frame, with decision bases and reporting "
         "prepared for management and senior decision-makers.")
    para(doc,
         "Regional teams get the same sparring on the commercial "
         "side of their engagements: value, risk, opportunities "
         "and the early handling of disputes before positions "
         "harden. Full P&L responsibility means the commercial "
         "performance of an engagement is followed in numbers, "
         "with economic agreements closed inside the agreed "
         "budget. My base is Denmark, in the Copenhagen area, "
         "semi-flexible as the role describes, with international "
         "travel as client and business needs require. A "
         "conversation with People & Development fits my "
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
         "Lead Business Development Manager with more than 20 "
         "years of commercial and operational leadership, "
         "including sales leadership, tendering and proposals, "
         "contract negotiation and full P&L responsibility. "
         "Pipeline, CRM and forecast discipline as documented "
         "practice, with offers priced and followed from first "
         "scope to signed agreement and delivery. Commercial "
         "propositions developed from product and service "
         "portfolios, with roadmaps, business cases and price "
         "and margin decisions at general level. Solar, energy "
         "storage, hydrogen and PtX at general level; wind "
         "asset operations built with regional and technical "
         "teams in the role. Based in Denmark, semi-flexible "
         "base, international travel as business needs require.")

    h1(doc, "Priorities and Approach")

    bullet(doc,
           "Originates business development and sales globally "
           "for Asset & Operations Management, identifying, "
           "developing and converting opportunities across "
           "solar, storage and hybrid solutions, with wind asset "
           "operations built with regional teams.")
    bullet(doc,
           "Develops new products and services with practical "
           "commercial models and propositions, scoped with "
           "pricing, risk and customer value visible from the "
           "first draft.")
    bullet(doc,
           "Structures and leads proposal, bid and tender "
           "processes from opportunity to award, organising the "
           "right expertise and improving pricing, risk, quality "
           "and commercial governance.")
    bullet(doc,
           "Structures and negotiates new agreements and changes "
           "to existing ones, including amendments, extensions "
           "and scope expansions, balancing customer "
           "requirements with commercial interests.")
    bullet(doc,
           "Expands existing contracts through deeper "
           "relationships and broader services, supports regional "
           "teams on value, risk and opportunities, and keeps "
           "pipeline, CRM, reporting and forecasting clear.")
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
         "Leading sales and commercial work: team "
         "leaders and sales teams with performance management, "
         "new business and customer relationship development at "
         "general level. Indirect sales through dealers, chains "
         "and professional referrers as documented go-to-market "
         "pattern. Full P&L responsibility in operations, "
         "economic agreements closed within agreed budget, "
         "tendering, calculation and offer work documented in "
         "delivery businesses.")
    para(doc,
         "Proposals, contracts and pipeline: bid and tender "
         "processes from opportunity to award, written tender "
         "material, subcontractor and supplier agreements, "
         "contract negotiation on scope, price and schedule, "
         "changes and amendments in agreement work. Service "
         "contracts built, owned and followed up with response "
         "time and quality as KPI. CRM, pipeline and forecast "
         "discipline as practised routine without named systems, "
         "with KPI dashboards and reporting in Excel, Power "
         "Query and Power BI.")
    para(doc,
         "Sectors and delivery: solar, energy storage, hydrogen "
         "and PtX at general level; data centres, industrial "
         "facilities, transmission and distribution and utility "
         "operations from delivery roles. Wind asset operations "
         "and turbine-side specifics built with regional and "
         "technical teams in the role. Senior stakeholder "
         "communication with decision bases and reporting for "
         "management and board level documented. Tools: SAP, "
         "CMMS, IBM Maximo, Dalux FM, MS Project, Excel/Power "
         "Query, Power BI.")




def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Lead Business Development Manager, Asset & Operations Management, PEAK Wind: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
