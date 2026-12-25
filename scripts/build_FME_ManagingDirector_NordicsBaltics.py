#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_FME_ManagingDirector_NordicsBaltics.py
Fresenius Medical Care — Managing Director Nordics & Baltics, Care Enablement (R0279912).
English document. Base Taastrup (brugerens valg).

Stilvalg (style_guard 3/3 mod #500):
  register : Landekortet (én strategi, lige så mange virkeligheder som der er sundhedssystemer)
  åbning   : AJ (kortet: seks lande, én portefølje, ingen indkøbsafdeling der vil have samme samtale)
  struktur : Countries, contracts, capability

Leverance pr. brugerens spec: ÉN docx, én kolonne, ingen tabeller, Calibri 10,5 pt,
navn 17 pt fed, rigtige overskriftsstile, List Bullet, 2 cm margener, hårdt sideskift.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_FME_ManagingDirector_NordicsBaltics.docx")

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
    for line in ("Fresenius Medical Care",
                 "Care Enablement, Nordics & Baltics",
                 "Taastrup, Denmark"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Hiring Manager,", space_after=8)

    para(doc,
         "A region is not a market. It is a set of markets that share a time zone, a currency area "
         "and a language family, and then disagree about everything that decides a sale: who "
         "evaluates the product, who signs the contract, how long a framework agreement runs and "
         "whether price or clinical evidence wins the evaluation. A managing director for the Nordics "
         "and Baltics is hired to keep one strategy intact while it is translated into that many "
         "realities, and to do it without inventing six different companies in the process.")

    para(doc,
         "Care Enablement makes that job concrete. Under FME Reignite, the segment carries machines, "
         "consumables, digital solutions and technical service into 4.1 billion euros of revenue in "
         "the first nine months of 2026, and the 5008X CAREsystem is doing the heavy lifting outside China. At the same "
         "time the third quarter showed what actually moves the margin in this business: stricter "
         "tender requirements and regulatory changes in one market did more damage than any "
         "competitor did. In the Nordics and the Baltics the buyer is public, the evaluation is "
         "written down, and the tender is not a sales event at the end of the quarter. It is the "
         "market itself. Customers sit in public and private healthcare alike, the decisions are taken "
         "in regions, municipalities and hospitals, and the people who take them are clinicians, "
         "procurement bodies and key decision-makers rather than a single purchasing manager.")

    para(doc,
         "Your vision, Creating a future worth living, is a commercial ambition as much as a clinical "
         "one, because nothing in it happens without a machine that works and a contract "
         "that holds. I have run a business where sales, marketing, pricing and customer service all "
         "reported into the same desk, and where business performance was my number every month. I "
         "have held full P&L responsibility in two companies, sold through "
         "public tenders and framework agreements, worked in several Nordic markets, launched "
         "products and carried the service relationship afterwards. In Denmark and in neighbouring "
         "markets such as Sweden, Norway and Finland, healthcare stakeholders weigh heavier in a "
         "buying decision than any brochure does. What I have not done is sell "
         "dialysis machines or work inside MedTech. Supporting therapy development and adoption in "
         "kidney care would be a new domain for me, and I would rather say it on page one than have "
         "it discovered in the second interview.")

    h2(doc, "Countries before campaigns")
    para(doc,
         "The first job is a country plan per market, written on one page and rebuilt every quarter: "
         "which accounts and tenders carry the number, what the installed base needs, where price "
         "can hold and where volume has to be won, and which competitor is vulnerable in which "
         "therapy area. Regional strategies fail when they arrive as a template. They work when each "
         "country manager can point at the three decisions that are theirs and the three that are "
         "not.")

    para(doc,
         "The discipline behind that page has a name in your organisation, commercial excellence, "
         "and it is made of unglamorous parts. Sales targets that are agreed "
         "rather than announced, a forecast reviewed monthly against commitments, a pipeline where "
         "each opportunity has a next step with a date, and business analytics that tell the "
         "difference between a price problem and a volume problem. The same cycle runs in SAP and "
         "in CRM, with KPI dashboards that came out of the source system rather than out of a "
         "spreadsheet rebuilt at month end.")

    h2(doc, "The contract is the market")
    para(doc,
         "Public procurement rewards preparation and punishes improvisation. The requirements decide "
         "whether the product can be offered at all, the evaluation model decides what the price "
         "actually has to be, and the framework agreement decides how the next three years will feel. "
         "I have calculated and submitted tenders, handled framework agreements, and set prices with "
         "the margin consequence attached rather than discovered afterwards.")

    para(doc,
         "Tender work is where cross-functional alignment stops being a value and becomes a "
         "schedule. "
         "Regulatory owns the documentation, Quality owns the compliance statement, Logistics owns "
         "the delivery promise, Finance owns the business case, and the tender is lost if any of them "
         "is late. My habit is a tender calendar with an owner per line and one weekly review, "
         "because a submission date does not move for internal reasons.")

    h2(doc, "Service is the second sale")
    para(doc,
         "In a business with an installed base, the machine is sold once and the relationship is sold "
         "every month. Customer service is where a tender is either renewed or quietly lost: how fast "
         "a technician is dispatched, whether the spare part arrives before the next treatment shift, "
         "whether the clinician gets an answer in the language they asked in, and whether "
         "distribution and logistics kept the promise the tender made. I have spent years in "
         "operations where an outage was an incident rather than an inconvenience, and I have carried "
         "service agreements measured on zero critical findings.")

    para(doc,
         "The end-to-end customer experience comes down to this: one number for the customer, one "
         "escalation path, and a service organisation that is measured on the same uptime the "
         "customer is measured on. It also happens to be the most credible way for a new managing "
         "director to earn clinical trust before the first product conversation.")

    h2(doc, "Capability, succession and the culture you describe")
    para(doc,
         "Talent is the part of this role that outlasts the tenure. I have led 25 highly specialised "
         "colleagues across engineering, procurement and site organisations without owning their "
         "reporting lines, and I have led small teams where every single person mattered. My method is "
         "boring: performance objectives written per person, a weekly one-to-one, coaching in SLII, "
         "GROW and SBI, and a succession answer for every critical role before the role is empty. "
         "Talent development and succession planning are the two levers that move organizational "
         "effectiveness, and both are decided in ordinary weeks rather than in a review.")

    para(doc,
         "We Care, We Connect, We Commit is a description of how a commercial organisation has to "
         "behave when the customer is a patient on the other side of a clinic wall. I have worked "
         "under ISO 9001 and under GMP audit, where documents were the difference between a release "
         "and a delay, and I have worked in companies where the customer called me directly because "
         "there was nobody else to call. Both teach the same thing: care is a process before it is a "
         "feeling.")

    h2(doc, "Compliance that survives a tender")
    para(doc,
         "Healthcare regulations, public procurement rules and company policies are not constraints "
         "on the commercial plan. They are the shape of it. My experience from regulated industries "
         "is that the organisations which win consistently are the ones where the compliance "
         "statement is written by the same people who wrote the offer, and where a deviation is "
         "logged before it becomes a finding. I have kept that discipline under GMP, FDA and EMA "
         "requirements, in ISO 9001-based quality systems, and inside public tenders where the "
         "documentation was part of the score.")

    h2(doc, "What I would learn first")
    para(doc,
         "Dialysis is a therapy, not a product category, and a managing director who does not "
         "understand the therapy will eventually make a commercial decision that a clinician has to "
         "correct. In my first quarter I would spend days in clinics with nurses and technicians, sit "
         "in on scientific exchange with the medical team, read the tender history of the three "
         "largest accounts, and learn where the installed base is ageing and where the reimbursement "
         "logic is about to change. That is how I have entered every new domain: from the people who "
         "own the detail.")

    h2(doc, "The first ninety days")
    bullet(doc,
           "First 30 days: meet every country manager and the customer service leads in their own "
           "market, review the current year's business plans, budgets, risks, opportunities and "
           "forecasts line by line, visit hospitals and clinics with the local team, and map which "
           "decisions sit with me and which sit with the matrix.")
    bullet(doc,
           "By day 60: a one-page country plan per market with the tenders that carry the year, the "
           "pricing position agreed with Finance, a single forecast in CRM that the region actually "
           "uses, and a service scorecard that shows response time and uptime by country, which is "
           "customer focus measured rather than declared.")
    bullet(doc,
           "By day 90: the quarter reviewed against plan with corrective actions written down, a "
           "succession and development plan for the leadership team, and a short list of the three "
           "things this region will do differently in 2027 in order to grow faster than the market.")

    para(doc,
         "Practical details: I would be based in Taastrup, travel across the Nordics and the Baltics "
         "when the business needs it, and work in Danish and English. My CV is attached, and I would "
         "welcome a conversation about the region, the portfolio and where the growth has to come "
         "from.")

    para(doc, "Yours sincerely,", space_after=18)
    p = doc.add_paragraph()
    r = p.add_run("Shahram Ajloo")
    r.bold = True


def cv(doc):
    name_block(doc, CONTACT_CV)

    h1(doc, "Profile")
    para(doc,
         "General manager and commercial leader with 20+ years in technical products, service "
         "delivery and regulated industries. Business leadership has been carried through P&L "
         "responsibility in two companies, with sales, marketing, pricing, customer service and "
         "commercial operations on the same desk, and with public tenders and framework agreements as "
         "the route to market. I have run a commercial transformation in a small owner-led company and "
         "delivered sustainable growth by changing how tenders, pricing and service were sold rather "
         "than by adding headcount. I have led teams in several Nordic markets, "
         "launched products, carried service agreements measured on uptime, and built the reporting "
         "that let a small company behave like a disciplined one. My domain depth is life sciences "
         "and regulated production rather than MedTech, and my leadership practice is influence "
         "across functions without waiting for authority.")

    h1(doc, "Priorities and Approach")
    bullet(doc,
           "P&L management. Full responsibility for revenue, margin, cash and forecast in two "
           "companies, with the monthly cycle of plan, actual, forecast and corrective action rather "
           "than an annual budget that is forgotten in February.")
    bullet(doc,
           "Commercial strategy per country. Business planning on one page per market, rebuilt "
           "quarterly, with accounts and tenders ranked by what they contribute to market share and "
           "profitability, and sales targets agreed rather than announced.")
    bullet(doc,
           "Sales execution. Pipeline with a next step and a date on every opportunity, weekly "
           "review, monthly forecast, and a sales process that survives a change of salesperson.")
    bullet(doc,
           "Marketing and product launches. Positioning, launch planning and market activities with "
           "the commercial result attached, from roadmap and business case to adoption in the first "
           "accounts.")
    bullet(doc,
           "Tender management and public procurement. Tender calendar with an owner per line, "
           "evaluation model read before the price is set, framework agreements managed as "
           "relationships rather than as paperwork.")
    bullet(doc,
           "Pricing. Price set from cost, margin and competitive position, with discount authority "
           "written down and the margin consequence explained at the next review.")
    bullet(doc,
           "Customer service and end-to-end experience. Customer engagement owned at regional level, "
           "with response time, uptime and spare parts availability measured by country, and one "
           "number and one escalation path for the customer.")
    bullet(doc,
           "CRM and business analytics. CRM adoption by the people who meet customers, KPI dashboards "
           "in Power BI, and business analytics that separate a price problem from a volume problem.")
    bullet(doc,
           "Talent and succession. Performance objectives per person, weekly one-to-one coaching in "
           "SLII, GROW and SBI, employee engagement followed with actions, and a named successor for "
           "every critical role.")
    bullet(doc,
           "Cross-functional leadership. HR, Finance, Operations, Logistics, Quality, Regulatory and "
           "Procurement aligned on one country plan, with escalation ladders and written decision "
           "rules instead of informal pressure, and change management treated as a plan rather than a "
           "memo.")
    bullet(doc,
           "Compliance and governance. Regulated-industry practice from GMP, FDA and EMA environments "
           "and ISO 9001 quality systems, applied to public procurement requirements, documentation "
           "and audit readiness.")
    bullet(doc,
           "Mobility and language. Danish base with regular travel across the Nordics and the "
           "Baltics, Danish and English as working languages, and business tools in daily use "
           "including SAP, CRM, Power BI and Microsoft Project.")

    h1(doc, "Experience")

    para(doc, "Data Power Consultant ApS · Copenhagen · CTO, AI department, and authorised marine "
              "engineer (LV/MV/HV) responsible for electrical engineering and ventilation",
         bold=True, space_after=2)
    para(doc, "2024 - present · full P&L responsibility, 4-10 specialists", space_after=3)
    bullet(doc,
           "Commercial responsibility from requirement dialogue to signed delivery, with pricing, "
           "scope and contract basis agreed before work started.")
    bullet(doc,
           "Relationships owned end to end with business customers, including the service follow-up "
           "after handover and the renewal of the next delivery.")
    bullet(doc,
           "Matrix leadership of two parallel organisations with shared people and one combined "
           "plan, with written rules on what takes precedence.")

    para(doc, "ELOHVAC ApS · Copenhagen · Owner and technical director, authorised marine engineer "
              "(LV/MV/HV)", bold=True, space_after=2)
    para(doc, "May 2023 - November 2026 · full P&L responsibility, 5 electricians and 3 apprentices",
         space_after=3)
    bullet(doc,
           "Sales, marketing and pricing carried by the same small management team, with tenders and "
           "framework-style agreements to business customers and public buyers, and the margin "
           "consequence owned by me.")
    bullet(doc,
           "Service agreements and customer relationships carried over years, measured on zero "
           "critical findings and on customers who came back with the next project.")
    bullet(doc,
           "External suppliers and subcontractors managed on contract, documentation and quality, "
           "with self-inspection checked rather than trusted.")

    para(doc, "Novo Nordisk A/S · Kalundborg and Bagsværd · Senior commissioning engineer and "
              "project leader, electrical systems", bold=True, space_after=2)
    para(doc, "November 2022 - July 2024 · 37 concurrent CAPEX projects, DKK 2-10 million each",
         space_after=3)
    bullet(doc,
           "Commissioning and qualification under GMP, FDA and EMA requirements, with documentation "
           "written as the work happened and zero critical findings at handover.")
    bullet(doc,
           "Team leadership of 25 highly specialised colleagues across engineering, procurement and "
           "site organisations, with monthly reporting to management and client in SAP.")
    bullet(doc,
           "Deviations, change control and qualification documentation handled inside the Novo "
           "quality system, including audit readiness.")

    para(doc, "Ventek-Air · Copenhagen · Project and workshop manager", bold=True, space_after=2)
    para(doc, "January 2022 - November 2022 · 14-person project team, 11 concurrent projects",
         space_after=3)
    bullet(doc,
           "Eleven delivery projects of DKK 2 to 10 million from specification to formal handover, "
           "with tender, contract basis, subcontractors and delivery packages.")
    bullet(doc,
           "Daily board meetings and bottleneck analysis, and standardised workflows that lifted "
           "delivery capacity with the same team.")

    para(doc, "Biofos (Lynetten) · Copenhagen · Maintenance and operations manager, workshop "
              "technician", bold=True, space_after=2)
    para(doc, "August 2017 - January 2022 · 24/7 shift operation, critical infrastructure",
         space_after=3)
    bullet(doc,
           "Critical operations where uptime was the product, with pumps, HVAC, high-voltage "
           "switchgear and SCADA, and preventive maintenance planned around production windows.")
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
           "Shift planning, materials management and target steering for 12 technicians, fitters and "
           "engineers, with root cause analysis on recurring defects.")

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
    para(doc, "Commercial leadership: general management of a small company, P&L, sales targets, "
              "marketing strategies, product launches, pricing, tender management, public "
              "procurement, framework agreements, key account management, negotiation.")
    para(doc, "Sales operations: sales process optimization, CRM adoption, pipeline and forecast "
              "discipline, business analytics, KPI dashboards, sales excellence reviews, distributor "
              "and partner management.")
    para(doc, "Customer: customer management in public and private environments, customer "
              "satisfaction and service quality, responsiveness, technical service, spare parts and "
              "uptime, end-to-end customer experience.")
    para(doc, "Leadership: people leadership and team development, succession planning, employee "
              "engagement, leadership development, coaching (SLII, GROW, SBI), performance reviews, "
              "cross-functional collaboration.")
    para(doc, "Regulated industries: GMP, FDA and EMA requirements, ISO 9001 quality management, "
              "deviations and change control, audit readiness, governance and policy compliance, "
              "healthcare-adjacent documentation discipline.")
    para(doc, "Operations: country-level operations, logistics and supplier management, project "
              "management (PRINCE2), CAPEX portfolios, maintenance and technical service, Lean and "
              "continuous improvement.")
    para(doc, "Systems: SAP ERP, CRM, Microsoft Dynamics 365, CMMS, Microsoft Project, Power BI, "
              "Python, and reporting built from the source system rather than from a spreadsheet.")
    para(doc, "Governance: business planning cycles, budget follow-up, risk and opportunity "
              "registers, forecasting, corrective action plans, change management and communication "
              "plans, compliance with internal policy and with public procurement rules.")
    para(doc, "Markets and partners: Nordic country teams, distributors, installers and service "
              "partners aligned on one plan, with tender calendars and framework-agreement renewals "
              "mapped by market.")
    para(doc, "Languages: Danish (native), English (professional working proficiency), Persian "
              "(native).")
    para(doc, "Availability: resident in greater Copenhagen (Måløv), based in Taastrup for this role, "
              "ready to travel across the Nordics and the Baltics.")
    para(doc, "Work authorisation: Danish permanent residence permit, resident and working in Denmark "
              "since 2010. Diplomas, certificates and references available on request.")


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
    core.title = "Application: Managing Director Nordics & Baltics - Fresenius Medical Care"
    core.author = "Shahram Ajloo"
    core.subject = "Cover letter and CV"
    core.keywords = ("general management, P&L, commercial excellence, tender management, public "
                     "procurement, pricing, CRM, customer service, regulated industries, Nordics")
    core.language = "en-GB"

    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
