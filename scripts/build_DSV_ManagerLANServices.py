#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_DSV_ManagerLANServices.py
DSV — Manager, LAN Services, Hedehusene (Job Req 134974). English CV only.

DSV beder om CV uden brev: "No cover letter needed; just include a short motivation in your CV."
Derfor ét CV-dokument med motivationsafsnit øverst, ingen ansøgningsbrev.

Stilvalg (style_guard 3/3 mod #507):
  register : Driftskravet (netværket er ikke en service, man lægger mærke til; det er et krav, man måler)
  åbning   : AQ (den globale tjeneste som portefølje: én driftsmodel, femten mennesker, et tal der skal holde)
  struktur : Porteføljen, teamet, beviset
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_DSV_ManagerLANServices.docx")

NAME = "Shahram Ajloo"
CONTACT = ("+45 93 99 95 14 | ajlooshahram@gmail.com | Copenhagen area, Denmark | "
           "linkedin.com/in/shahramajloo")


def configure(doc):
    st = doc.styles

    normal = st["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.line_spacing = 1.05

    rpr = normal.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for a in ("w:ascii", "w:hAnsi", "w:cs"):
        rfonts.set(qn(a), "Calibri")

    for hname, before, after in (("Heading 1", 10, 3), ("Heading 2", 8, 3)):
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
    lb.paragraph_format.space_after = Pt(2)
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


def name_block(doc):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(NAME)
    r.bold = True
    r.font.size = Pt(17)
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(4)
    r2 = p2.add_run(CONTACT)
    r2.font.size = Pt(9.5)
    p3 = doc.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p3.paragraph_format.space_after = Pt(10)
    r3 = p3.add_run("Manager, LAN Services · DSV · Job Req 134974")
    r3.font.size = Pt(9.5)
    r3.italic = True

def cv(doc):
    name_block(doc)

    h1(doc, "Motivation")

    para(doc,
         "A global team of 15 employees, a service that has to work every night across every DSV location, "
         "and a number that has to hold when the month closes. That combination is what I look for in a "
         "leadership role, and it is the reason I am applying for Manager, LAN Services. The team is the "
         "central part of it: clear expectations per specialist, a competence plan per person, and a manager "
         "who is visible while the incident is live rather than only in the review.")

    para(doc,
         "I lead by making the work visible. The teams I have led knew what they owned, what was measured and "
         "what would be discussed at the next review, which is what makes ownership something people take "
         "rather than something they are told to have. I have built that in owner-led service businesses, in "
         "critical infrastructure keeping our global logistics operations running around the clock, and in an "
         "IT organisation where specialists report to me and priorities arrive from elsewhere. Accountability "
         "has been mine in each of those settings, and so has the conversation when a target was missed.")

    para(doc,
         "DSV describes ownership, transparency, collaboration and continuous improvement, and a promise that "
         "you can Start here. Go anywhere. A place where a leader can develop people instead of only "
         "deploying them answers the What moves you question with something I actually care about: the "
         "moment a specialist takes a decision alone because the expectation was clear. At DSV we win together "
         "by challenging each other and delivering results as a team, and I have seen what that means when the "
         "escalation is shared rather than passed on. I am comfortable challenging the status quo, as long as "
         "the challenge comes with a measurement.")

    para(doc,
         "What I bring is operational depth from networks that could not be allowed to fail, and from "
         "delivering reliable, secure and efficient end-to-end network services in environments where "
         "availability was the product. The point of network connectivity is keeping supply chains flowing for "
         "150,000 colleagues in 90+ countries, which is the same problem at a larger scale, with more sites and "
         "less room for a local workaround. What I do not bring is enterprise LAN and WLAN at specialist depth: my "
         "hands-on networking is industrial, with OT segmentation, SCADA and SRO, monitoring and vendor "
         "delivered infrastructure around it. The specialists should be respected for what they know, and I "
         "should be used for what I am good at. Working with Group IT and colleagues across Global Branch "
         "Services is exactly the interface where that division of labour works.")

    h1(doc, "Profile")

    para(doc,
         "People leader with up to 25 direct reports and additional specialists led through matrix structures "
         "across several projects and geographies. Has had operational and personnel responsibility for IT "
         "infrastructure, including networks, servers, vendors and the service levels that connect them to the "
         "business.")

    para(doc,
         "Has translated strategic objectives into tactical roadmaps, priorities and plans with measurable "
         "results, and has worked with formal SLAs, uptime targets, KPI follow-up and management reporting to "
         "change how a service was delivered rather than only to describe it. It is turning strategic "
         "priorities into measurable results, and it starts with building a culture of accountability and "
         "collaboration where the target belongs to the team and not to the manager alone.")

    para(doc,
         "Structured, analytical and results-oriented, with the balance between operational demands and "
         "longer-term improvement that a global service organisation needs. Danish and English at professional "
         "level, based in the Copenhagen area and able to work from Hedehusene.")

    h1(doc, "Leadership and people")

    bullet(doc,
         "Direct people leadership up to 25 reports, including apprentices and technical specialists, with "
         "responsibility for performance, development and daily prioritisation.")
    bullet(doc,
         "Matrix leadership across parallel projects, where specialists from several functions contribute to "
         "one delivery and few of them report to the same manager twice.")
    bullet(doc,
         "Competence development with a plan per person: what the specialist is learning, who covers the gap "
         "while they learn it, and what the next responsibility will be.")
    bullet(doc,
         "Recruitment and onboarding with expectations written down before the first day, so a new "
         "colleague knows what good looks like in week one.")
    bullet(doc,
         "Delegation with a named owner per task and the escalation route known in advance.")
    bullet(doc,
         "Performance conversations that are routine rather than annual, so a course correction happens in "
         "the same month as the problem.")
    bullet(doc,
         "Leading through influence across functions and multiple geographies, with the central team judged "
         "on whether the local teams got faster.")
    bullet(doc,
         "Building a global team in distributed settings: one weekly cadence, one written update, and "
         "decisions recorded so time zones do not turn into rework.")
    bullet(doc,
         "A manager has to create a shared direction across geographies, which starts with the same three "
         "priorities written the same way in every location.")
    bullet(doc,
         "A manager leads by example when the incident runs past midnight, and holds others accountable "
         "without making it personal: the target is the subject of the conversation, not the person.")

    h1(doc, "Network and infrastructure scope")

    bullet(doc,
         "Network services in critical operations: industrial networks with OT segmentation, SCADA and SRO "
         "connectivity, fibre and field networks, where an outage stopped a plant rather than an application.")
    bullet(doc,
         "Wired infrastructure and data centre surroundings: cabinets, patching, structured cabling, "
         "documentation and standard operating procedures kept current by the people who install them.")
    bullet(doc,
         "Monitoring and fault finding with technicians and vendors: routers, switches, firewalls and access "
         "points supported through the vendor agreements, with the escalation route agreed in advance.")
    bullet(doc,
         "Security and compliance in practice: segregation between IT and OT, access control, changes "
         "approved and recorded, and audit trails that could be shown to an authority without preparation.")
    bullet(doc,
         "Connectivity at the edge of the estate, including wireless links and site connections where the "
         "alternative to a working link was a manual process.")

    h1(doc, "Service performance and improvement")

    bullet(doc,
         "SLAs and KPIs owned and followed up: availability, response and resolution targets reported "
         "monthly, with the cause of every miss on the same page as the number. Reliability is a target "
         "before it is a quality.")
    bullet(doc,
         "Performance transparency built in Power BI, Excel and Python, so performance data could be read by "
         "management without an analyst in between.")
    bullet(doc,
         "Standardisation of processes and documentation across sites and teams, with variants named and "
         "reduced, and procedures written by the people who use them.")
    bullet(doc,
         "Automation of repetitive work: reporting, data collection and routine checks moved from manual "
         "handling to scheduled jobs, which released specialist time and raised productivity.")
    bullet(doc,
         "Change management with adoption as the measure: training, an owner per site, and a follow-up two "
         "weeks after rollout.")
    bullet(doc,
         "I treat simplification, standardisation and automation as one programme rather than three "
         "initiatives, because the efficiency only arrives when all three land together.")
    bullet(doc,
         "Operational excellence with a queue: improvement candidates ranked by value and effort, each with "
         "an owner and a date, and the list re-ranked instead of extended.")
    bullet(doc,
         "Incident and problem discipline from 24/7 operations: workarounds documented, root causes closed, "
         "and the same fault not allowed to return under a new ticket number.")
    bullet(doc,
         "Resource and capacity management across operations, improvements and projects, with the trade-off "
         "made explicitly instead of absorbed by overtime.")

    h1(doc, "Governance, vendors and money")

    bullet(doc,
         "Governance with a cadence: a monthly service review, a decision log and escalations early enough to "
         "change an outcome.")
    bullet(doc,
         "Budget and cost follow-up on service contracts, spares and subcontractors, with the cost per site "
         "visible before it becomes a variance.")
    bullet(doc,
         "Sourcing and vendor management, including tendered work, framework agreements, service levels in "
         "the contract and the conversation when a supplier underdelivers.")

    bullet(doc,
         "Incident management and problem management separated on purpose, with working practice informed by "
         "ITIL, so the fix and the cause are each owned by someone.")

    h1(doc, "Stakeholder collaboration")

    bullet(doc,
         "Stakeholder collaboration across business and IT functions, with priorities agreed in writing "
         "before work starts and revisited when reality changes.")
    bullet(doc,
         "Communication with one message and several audiences: a technician, a site manager and a director "
         "get the same substance, adjusted in length.")
    bullet(doc,
         "International collaboration in delivery teams across countries, where the working language was "
         "English and the schedule crossed time zones.")
    bullet(doc,
         "Interfaces with suppliers, authorities and internal owners visible on one page.")

    h1(doc, "Selected results")

    bullet(doc,
         "Operations of critical infrastructure around the clock, with documentation and escalation "
         "procedures that kept an installation running while it was rebuilt.")
    bullet(doc,
         "Distributed technical teams led with one plan and one reporting line, where specialists in several "
         "locations worked from the same priorities.")
    bullet(doc,
         "An owner-led service business run with full profit and loss accountability, where service quality "
         "and customer satisfaction were measured monthly and discussed with the same weight as margin.")
    bullet(doc,
         "37 concurrent CAPEX projects in a regulated pharma environment planned and followed to handover, "
         "with zero critical findings at authority inspection.")
    bullet(doc,
         "Digital solutions and reporting taken into use by colleagues outside the department, with adoption "
         "measured rather than assumed.")
    bullet(doc,
         "Team development that held: electricians and apprentices trained and given responsibility, with the "
         "ones who stayed becoming the ones who carried the on-call week. In practice that is turning "
         "ambitions into measurable and sustainable results, and it outlasts any single project.")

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
           "Technicians, apprentices, subcontractors and suppliers coordinated day to day against the same "
           "schedule, with quality and safety on the same review.")
    bullet(doc,
           "Response times, availability and quality commitments followed up with customers, and the "
           "escalation route defined before the first winter.")
    bullet(doc,
           "Recruitment, training and development of electricians and apprentices, including the ones who "
           "stayed for years rather than months.")

    para(doc, "Novo Nordisk A/S · Kalundborg and Bagsværd · Senior Commissioning Engineer and Project "
              "Manager, electrical systems", bold=True, space_after=2, keep_with_next=True)
    para(doc, "November 2022 to July 2024 · 37 concurrent CAPEX projects, DKK 2-10 m each", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Cross-functional projects with production, quality, suppliers and authorities around them, in an "
           "environment where documentation and traceability were conditions for delivering at all.")
    bullet(doc,
           "Stakeholder management across internal owners with conflicting priorities, with the "
           "prioritisation documented and accepted before execution.")
    bullet(doc,
           "Handover with zero critical findings at inspection, because deviations were raised during the "
           "work rather than at the end.")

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
           "Operations of critical infrastructure around the clock, with SCADA and SRO monitoring, high "
           "voltage systems and documented procedures.")
    bullet(doc,
           "Industrial networks, OT segmentation and instrumentation used daily, with technicians, "
           "contractors and authorities in the same loop.")

    para(doc, "ARJ · Tehran · Production and Product Manager", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2003 to 2010 · 12 people, product portfolio and launch", space_after=3, keep_with_next=True)
    bullet(doc,
           "Twelve people led in production, with launch timing and quality follow-up as own responsibility.")
    bullet(doc,
           "Product portfolio managed from specification and supplier dialogue to production start and "
           "customer handover.")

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
    para(doc, "Leadership: people management up to 25 direct reports, matrix leadership, competence plans, "
              "recruitment, onboarding, coaching, performance conversations, succession and leading by "
              "example under pressure.")
    para(doc, "Service management: SLAs, availability and uptime targets, KPI follow-up, incident management, "
              "problem management, escalation routes, resource and capacity management, vendor management.")
    para(doc, "Improvement: process improvement, simplification, standardisation, automation, change "
              "management and adoption follow-up, with measurable results as the acceptance criterion.")
    para(doc, "Infrastructure: LAN and WLAN operations through vendors, Wi-Fi access points, routers, "
              "switches, firewalls, data centre surroundings, monitoring, documentation and IT/OT segregation. "
              "Enterprise networking at specialist depth is not my background, and I say so plainly.")
    para(doc, "Governance and money: budget and cost follow-up, sourcing, contract terms, compliance and "
              "audit readiness.")
    para(doc, "Data and systems: Power BI, Excel advanced, Python, SAP, Dynamics 365 F&O.")
    para(doc, "Languages: Danish and English at professional level, Persian native.")
    para(doc, "Practical: based in the Copenhagen area and able to work from Hedehusene, Danish permanent "
              "residence, resident and working in Denmark since 2010, used to distributed teams and travel.")


def main():
    doc = Document()
    configure(doc)
    cv(doc)
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
