#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Vestas_HeadOfTimeAndMaterialSales.py
Vestas — Head of Time and Material Sales (m/f/d), Copenhagen S. English document.

Stilvalg (style_guard 3/3 mod #506):
  register : Den transaktionelle motor (T&M-forretningen afgøres ved disken, ikke i et strategidokument)
  åbning   : AP (den lille beslutning: hvilken prisliste, hvem godkender timen, er reservedelen på hylden)
  struktur : Modellen, maskinrummet, regionerne

Vestas beder om CV uden foto, fødsels- og gradueringsdatoer, køn og civilstand.
Derfor: intet foto, ingen årstal på uddannelsen, ingen pronominer i CV'et.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Vestas_HeadOfTimeAndMaterialSales.docx")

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

    para(doc, "27 November 2026", space_after=8)
    for line in ("Vestas", "Global Service Commercial & Products, Time and Material Sales", "Copenhagen S"):
        para(doc, line, space_after=0)
    para(doc, "Job ID 80698", space_after=6)
    para(doc, "Dear Hiring Team,", space_after=8)

    para(doc,
         "A time and material business is not decided in a strategy document. It is decided at the counter, "
         "many times a day: which price list applies to this turbine, who is allowed to approve the extra "
         "hour, whether the part is on the shelf in the region or has to be shipped, and whether the job is "
         "invoiced before the month closes. Get those four decisions right in every region and the "
         "transactional business grows. Get them wrong and the same work turns into margin that nobody can "
         "explain. That is the engine this role is responsible for, and it is the kind of engine I have run.")

    para(doc,
         "Vestas is the global partner on sustainable energy solutions, with more than 200 GW installed, "
         "40+ years of wind energy behind it and 39,000 people in a diverse team united by a common goal. The "
         "service organisation sits closer to the customer than any factory ever will, and the aftermarket "
         "sales agenda is where the strategy actually lands: profitable growth you can see in an invoice "
         "line, customer value you can see in a callback that does not happen, and continuous improvement you "
         "can prove with a number instead of an opinion. Vestas calls the company pioneers within the "
         "industry, and in that position the interesting work is the everyday business of servicing wind "
         "turbines, not the announcement of a new platform.")

    para(doc,
         "My background fits the commercial side of that engine. I have owned and run a service and "
         "installation business with full profit and loss accountability, where time and material work was "
         "the daily business: quoting it, scheduling the technicians, buying the parts, invoicing it and "
         "chasing what was not paid. That business had a small sales organisation, a small team and a short "
         "value chain, and it taught me where customer satisfaction is decided. I have led teams across "
         "countries in delivery projects, and I have changed an operating model with the entities and "
         "stakeholders involved rather than around them, which is what stakeholder alignment looks like when "
         "nobody reports to you. "
         "What I do not bring is an OEM aftermarket background or wind experience, and the profit and loss "
         "I have carried is smaller than a global service organisation's. I would rather say that here than "
         "have it discovered in an interview.")

    h1(doc, "The business behind the invoice")

    para(doc,
         "T&M only looks transactional from a distance. Up close it depends on four things being predictable: "
         "a price that is current, a scope that is documented when the technician leaves the site, a part that "
         "arrives on time, and an invoice that is right the first time. I have worked on each of those four in "
         "a business where a wrong invoice was a conversation with a customer the following week.")

    bullet(doc,
         "Pricing and contract terms. Rate cards, callout terms and scope definitions kept current, because a "
         "price list nobody trusts is a discount waiting to happen.")
    bullet(doc,
         "Field service and technicians. Work allocated to the people and skills available, with the "
         "documentation done at the site, so the office is not reconstructing the job a week later.")
    bullet(doc,
         "Spare parts and materials. Availability balanced against capital tied up in stock, with the part "
         "that stops a turbine treated differently from the part that can wait.")
    bullet(doc,
         "Invoicing and cash. Monthly discipline on what was delivered, invoiced and collected, with the "
         "disputes visible early instead of at the quarter close.")

    para(doc,
         "Market growth in this business rarely comes from a new product. It comes from a region that starts "
         "selling the work it already does, at a price that holds, to a customer who calls back. My part in "
         "that is business development with a discipline: the service delivery is measured, the financial "
         "results are visible monthly, and the global functions get the same numbers as the regions.")

    h1(doc, "The model")

    para(doc,
         "An operating model transformation succeeds or fails on whether it is describable. Before I ask a "
         "region to change how it sells T&M, I want the process written down as it is, the variants named, "
         "and the three or four decisions that differ between regions identified. Then the change becomes a "
         "sequence of choices with owners, not a programme that arrives as a template.")

    bullet(doc,
         "One process landscape. The commercial systems and process landscape owned centrally, documented in "
         "BPMN where a picture settles an argument faster than a slide, with the goal to enhance efficiency, "
         "scalability, and customer value in measures and not in adjectives.")
    bullet(doc,
         "Standard where it pays, local where it must. Standard price logic, standard job types and standard "
         "reporting, with local variation kept only where the market or the regulation requires it.")
    bullet(doc,
         "Performance management that regions can use. A small set of commercial and financial measures, "
         "financial transparency from system to region, and one version of the numbers across the value "
         "chain.")
    bullet(doc,
         "Continuous improvement with a queue. Process improvement candidates ranked by value and effort, "
         "each with an owner and a date, and the list reviewed instead of recreated. Efficiency gains that "
         "cannot be seen in a number are not gains yet.")
    bullet(doc,
         "Sharing best practices with a route. A practice that works in one region gets a named owner, a "
         "short description and a next region to try it in, which is how a local success becomes a portfolio "
         "result.")

    h1(doc, "The machine room")

    para(doc,
         "Most T&M improvement is systems work before it is sales work. I have built reporting and "
         "calculations myself in SAP, Power BI, Excel and Python, and I have used SAP S/4HANA, SAP IBP and "
         "Dynamics 365 F&O in operational roles. That matters less than what it enables: measures that can be "
         "trusted without an analyst, and a data-driven conversation about which region is behind and why.")

    bullet(doc,
         "Systems landscape. ERP, CRM and planning systems mapped to the process they support, with the "
         "handoffs that cause rework identified first.")
    bullet(doc,
         "Reporting and transparency. One dashboard per region with the same definitions, so a comparison "
         "between regions is a fact and not a debate.")
    bullet(doc,
         "Governance. A cadence with the regional teams, a decision log, and escalations that arrive early "
         "enough to be useful.")

    h1(doc, "Regions and people")

    para(doc,
         "A global role in a regional organisation has to lead through influence rather than mandate. I have "
         "led teams across countries in delivery, coordinated specialists and subcontractors who did not "
         "report to me, and aligned stakeholders whose targets pointed in different directions. What made it work was rarely the "
         "mandate. It was that the regions could see what was in it for them, and that the central team "
         "delivered what it promised on the date it promised it.")

    bullet(doc,
         "A trusted partner to the regions. Regional leaders treated as partners with their own numbers, not "
         "as recipients of a rollout, and the central team judged on whether the region got faster.")
    bullet(doc,
         "Building the team. Team leadership with clear roles, a competence plan, upskilling where the gap "
         "is, and successors named, because a team that depends on one person is not a function.")
    bullet(doc,
         "A subject matter expert regions can call. The person they contact before the problem becomes a "
         "project, answering with a method rather than an opinion.")
    bullet(doc,
         "One message, several audiences. A technician, a regional director and an executive committee get "
         "the same substance, and only the length changes.")

    h1(doc, "What I do not bring")

    para(doc,
         "No wind and no OEM aftermarket. I know service operations, contracts, technicians, parts and "
         "invoicing from an owner-led business and from critical infrastructure, not from turbine fleets. No "
         "corporate commercial line either: I have carried profit and loss, but in businesses smaller than a "
         "global service organisation, and I have led through influence in projects rather than through a "
         "global functional mandate. Ten years of leadership in commercial, strategy and service organisations "
         "is the requirement where I am closest to the line rather than over it, and I know that senior "
         "leadership in a company this size is a different job from running your own. What I can point to is "
         "a record of taking an operating model from undocumented to standardised, of delivering sustainable "
         "business results in the businesses I have run, and of doing it with the people who had to live "
         "with the result.")

    h1(doc, "First 90 days")

    para(doc,
         "Days 1 to 30: listen to each region about how T&M is sold, priced and invoiced today, and write the "
         "current process down in one document with the variants marked. Days 31 to 60: agree the three or "
         "four global measures with regional leaders, publish the baseline for each region, and put the "
         "improvement queue in order with owners. Days 61 to 90: launch the first two improvements with "
         "measurable targets, settle the governance cadence, and present the operating model roadmap with a "
         "business case that shows where profitable growth comes from.")

    para(doc,
         "Vestas writes that \"Expertise and talent come in many forms\". Mine comes from service businesses "
         "where the invoice had to be right because the customer was also the neighbour, and from projects "
         "where the plan had to hold because the alternative was a plant standing still. A sense of ownership "
         "is easy to claim and hard to demonstrate; mine is in the parts of this letter that describe what "
         "happens on a Tuesday afternoon. I would welcome the chance to power the solution for a sustainable, "
         "green energy future with your team, and I am happy to meet in Copenhagen S or online.")

    para(doc, "Yours sincerely", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profile")

    para(doc,
         "Commercial and operational leader with full profit and loss accountability in an owner-led service "
         "and installation business, and with technical leadership in pharma, critical infrastructure and "
         "energy. Has run time and material work end to end: quoting, scheduling, parts, invoicing and cash "
         "collection, with technicians and apprentices reporting directly.")

    para(doc,
         "Has led delivery teams across countries, changed an operating model with the entities involved, and "
         "built the reporting that made the change measurable. Works in SAP, Power BI, Excel and Python, and "
         "documents processes in BPMN so that a region can adopt them without a translation layer.")

    para(doc,
         "Applying for Head of Time and Material Sales at Vestas to take a transactional service business from "
         "regional variation to a global operating model with profitable growth and measurable customer value.")

    h1(doc, "Priorities and approach")

    bullet(doc,
         "Measure before mandating. A baseline per region comes before a target per region, otherwise the "
         "target is a wish.")
    bullet(doc,
         "Standard where it pays. Common price logic, job types and reporting; local variation only where the "
         "market or the regulation demands it.")
    bullet(doc,
         "One version of the numbers. Commercial and financial measures defined once and used by regions, "
         "functions and executive management alike.")
    bullet(doc,
         "Improvements with owners. Every initiative has a name, a date and a value, and the queue is "
         "re-ranked rather than extended.")
    bullet(doc,
         "Cash as a first-class measure. Delivered, invoiced and collected are three different numbers, and "
         "all three are managed.")
    bullet(doc,
         "Best practice with a route. A practice that works gets a description, an owner and a next region to "
         "try it in.")
    bullet(doc,
         "Regions as partners. The central team exists to make the regions faster, and it is judged on "
         "whether they are.")
    bullet(doc,
         "Governance that decides. A cadence, a decision log and escalations early enough to change an "
         "outcome.")
    bullet(doc,
         "Team development. Roles, competences and successors defined, so the function does not depend on one "
         "person.")
    bullet(doc,
         "Customer value in the contract. Response times, callout terms and scope written so that the customer "
         "can see what they are buying.")
    bullet(doc,
         "Technical credibility. Fifteen years around installations, critical infrastructure and regulated "
         "production means the service conversation is a technical one, not only a commercial one.")
    bullet(doc,
         "Explaining a number. A regional director and a technician both get the figure, the cause and the "
         "next step, in the form each of them can use.")
    bullet(doc,
         "Languages and mobility. Danish and English at professional level, Persian native, based in the "
         "Copenhagen area and mobile across regions and sites.")

    h1(doc, "Selected results")

    bullet(doc,
         "Time and material business owned end to end in an owner-led service company: rate cards, callout "
         "terms, work allocation, parts purchase, invoicing and collection, with profit and loss "
         "accountability.")
    bullet(doc,
         "Operating model changed with the entities involved: processes documented, variants named, measures "
         "defined and the change driven through the people who had to work with it.")
    bullet(doc,
         "37 concurrent CAPEX projects in pharma planned and followed to handover, with zero critical findings "
         "at authority inspection.")
    bullet(doc,
         "Service and installation delivery for utilities, municipalities and industrial customers, including "
         "framework agreements and tendered work.")
    bullet(doc,
         "Reporting built in Power BI, Excel and Python, turning operational data into a monthly management "
         "conversation instead of a quarterly reconstruction.")
    bullet(doc,
         "Cross-border delivery teams led across countries, with one plan, one reporting line and a weekly "
         "review that people actually attended.")

    h1(doc, "Experience")

    para(doc, "Data Power Consultant ApS · Copenhagen · CTO, AI department, and responsible for electrical "
              "and ventilation engineering (LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 to present · full P&L accountability, 4-10 specialists", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Delivery from requirement to handover, with acceptance criteria agreed before start and digital "
           "solutions taken into use by people outside the department.")
    bullet(doc,
           "Prioritisation across two parallel organisations with shared specialists and one plan, where "
           "half-solutions were cut rather than postponed.")
    bullet(doc,
           "Customer dialogue and quoting with full result accountability, including public customers and "
           "tendered work.")

    para(doc, "ELOHVAC ApS · Copenhagen · Owner and Technical Director, authorised marine engineer "
              "(LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "May 2023 to November 2026 · full P&L accountability, 5 electricians and 3 apprentices",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Service and installation business run on time and material terms: pricing, scheduling, parts, "
           "invoicing and collection, with the technicians reporting directly.")
    bullet(doc,
           "Commercial results owned in full: margin, capacity and growth managed from the same set of "
           "figures, with repeat customers rather than one-off jobs carrying the business.")
    bullet(doc,
           "Marketing, sales and customer service in one small organisation, with short routes from idea to "
           "action and no handover between functions.")

    para(doc, "Novo Nordisk A/S · Kalundborg and Bagsværd · Senior Commissioning Engineer and Project "
              "Manager, electrical systems", bold=True, space_after=2, keep_with_next=True)
    para(doc, "November 2022 to July 2024 · 37 concurrent CAPEX projects, DKK 2-10 m each", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Cross-functional projects with production, quality, suppliers and authorities around them, in an "
           "environment where documentation and traceability were conditions for delivering at all.")
    bullet(doc,
           "Handover with zero critical findings at inspection, because deviations were raised during the "
           "work rather than at the end.")
    bullet(doc,
           "Stakeholder management across internal owners with conflicting priorities, with the prioritisation "
           "documented and accepted before execution.")

    para(doc, "Ventek-Air A/S · Copenhagen · Project Manager, ventilation", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "January 2022 to November 2022 · 14 people, 11 projects", space_after=3, keep_with_next=True)
    bullet(doc,
           "Eleven projects in parallel on one plan, one resource overview and one weekly review.")
    bullet(doc,
           "Customer meetings and change cases handled at the interface between sales, engineering and "
           "installation.")

    para(doc, "Biofos A/S (Lynetten) · Copenhagen · Operations and Maintenance Engineer", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "2017 to 2022 · 24/7 critical infrastructure, SCADA and high voltage", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Operations of critical infrastructure around the clock, where uptime and documentation were "
           "daily requirements.")
    bullet(doc,
           "Cross-functional work with technicians, contractors and authorities on optimisation, deviations "
           "and supervision.")

    para(doc, "ARJ · Tehran · Production and Product Manager", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2003 to 2010 · 12 people, product portfolio and launch", space_after=3, keep_with_next=True)
    bullet(doc,
           "Product portfolio and launch from specification and supplier dialogue to production start and "
           "customer handover.")
    bullet(doc,
           "Launch timing and quality follow-up as own responsibility for a team of twelve.")

    h1(doc, "Education")

    para(doc, "Marine Engineer, B.Tech (EQF6), Technology Management and Mechanical Engineering · "
              "Copenhagen School of Marine Engineering and Technology", space_after=3)
    para(doc, "Electromechanical Engineer (EQF6), electrical and mechanical plant design · Tehran Technical "
              "University", space_after=3)
    para(doc, "Authorised marine engineer (LV/MV/HV) · Danish Safety Technology Authority", space_after=3)
    para(doc, "PRINCE2, certified project manager · AXELOS/PeopleCert", space_after=3)
    para(doc, "Refrigeration and air conditioning (AMU) · Mercantec", space_after=3)
    para(doc, "STCW, engine room watchkeeper (A-III/1) · Danish Maritime Authority", space_after=3)
    para(doc, "HF, mathematics and physics · VUC", space_after=3)

    h1(doc, "Skills")
    para(doc, "Commercial: time and material business, transactional sales, aftermarket sales, service "
              "agreements, rate cards and callout terms, pricing, quoting, tendered work, customer value, "
              "market growth and profitable growth.")
    para(doc, "Excellence: commercial excellence and operational excellence, service delivery, customer "
              "satisfaction, process improvement and standardisation that scales across regions.")
    para(doc, "Operating model: process landscape, standardisation across regions, governance, change "
              "management, best practice sharing, performance management and financial transparency.")
    para(doc, "Service operations: field service, technicians and apprentices, spare parts and materials, "
              "scheduling, invoicing and cash collection, maintenance, critical infrastructure and energy "
              "installations, with renewables as the sector this experience transfers into.")
    para(doc, "Data and systems: SAP and SAP S/4HANA, SAP IBP, Dynamics 365 F&O, Power BI, Excel advanced, "
              "Python, BPMN, data-driven prioritisation and KPI design.")
    para(doc, "Leadership: lead and develop teams, competence plans and succession, matrix leadership, "
              "leading through influence across functions and geographies, and communication at all levels.")
    para(doc, "Finance: full P&L accountability in two businesses, margin and capacity management, "
              "budgeting and monthly reporting to owners and management.")
    para(doc, "Languages: Danish and English at professional level, Persian native.")
    para(doc, "Practical: based in the Copenhagen area, Danish permanent residence, resident and working in "
              "Denmark since 2010, mobile across regions and sites.")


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
