#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_ICON_StudySiteManagement.py
ICON Strategic Solutions — Study Site Management Specialist, Copenhagen, remote. English document, 4 pages.

Style choices (style_guard 3/3 vs #518):
  register : Evidence at the site (a study is judged on the file, not on good intentions)
  opening  : C (the document that has to hold when somebody opens it two years later)
  structure: Sites, documents, timelines
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_ICON_StudySiteManagement.docx")

NAME = "Shahram Ajloo"
CONTACT = "+45 93 99 95 14 | ajlooshahram@gmail.com | Måløv, Danmark | linkedin.com/in/shahramajloo"
CONTACT_CV = "Måløv, Danmark · ajlooshahram@gmail.com · +45 93 99 95 14 · linkedin.com/in/shahramajloo"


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
    for line in ("ICON Strategic Solutions", "Study Start-up and Site Activation", "Copenhagen, Denmark"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Recruitment Team,", space_after=8)

    para(doc,
         "A study is rarely judged on how well a site was planned. It is judged on the file, the day "
         "somebody opens it two years later and asks why the documentation says one thing and the site "
         "log says another. I have spent most of my working life on that side of compliance: making sure "
         "that the document exists, that it says what actually happened, and that the person who signed "
         "it can still defend it when an inspector, an auditor or a customer asks. That discipline is "
         "what I would bring to site management, and I want to be direct about what I do not bring: I "
         "have not run site start-up, feasibility or Ethics Committee submissions, and I have not worked "
         "in a CRO.")

    para(doc,
         "The role sits in ICON Strategic Solutions under the FSP model, sponsor-dedicated but backed by "
         "a global organisation, and that combination is part of why I am applying: the work is judged "
         "at the site and supported from outside it.")

    para(doc,
         "ICON describes a collaborative environment where your work contributes to the development of "
         "treatments that benefit patients worldwide, and where stability, career development and a "
         "collaborative environment are part of the offer. That is the setting I am looking for: a place "
         "where documentation is not administration but evidence, and where support high-quality study "
         "delivery in accordance with local and international requirements is the point of the role "
         "rather than a slogan on a wall.")

    para(doc,
         "I have more than five years in the biopharmaceutical and medtech industries, including Novo Nordisk "
         "from November 2022 to July 2024, where I worked as a senior commissioning engineer and project "
         "manager across 37 CAPEX projects in a GMP-regulated production environment with FDA and EMA "
         "documentation and zero critical findings at inspection. I have delivered technical projects "
         "into clinical and laboratory environments, which is the indirect clinical exposure I have: I "
         "know how a clinical or laboratory user states a requirement, how validation evidence is built, "
         "and how much a missing signature costs when a study or a production line is waiting. What I do "
         "not have is the site-facing side of clinical research, and I will not pretend otherwise.")

    h1(doc, "Sites")

    para(doc,
         "In my projects the site was the place where the plan met reality: a laboratory that could not "
         "be closed for the installation, a cleanroom where the sequence had to change, or a department "
         "that needed the work done before a specific campaign. Working with the people who actually use "
         "a system, rather than only with the people who ordered it, is the part of the job I have always "
         "done best.")

    bullet(doc,
           "Point of contact discipline: one named contact per site, one escalation path and one written "
           "record of what was agreed, so nobody has to reconstruct a conversation later.")
    bullet(doc,
           "The front end of the role named honestly: I have not carried out site feasibility, site "
           "identification or site qualification for clinical trial sites, but I have done the technical "
           "equivalent many times, assessing whether a facility could take an installation, what "
           "documentation was required and who had to approve it.")
    bullet(doc,
           "Study documentation and site files understood as evidence rather than admin, with the same "
           "standard I applied to qualification files that had to satisfy an inspector.")
    bullet(doc,
           "Coordination across sites and functions, including teams led across more than one location, "
           "where the same decision had to be made in two places on the same day.")
    bullet(doc,
           "Working with investigators, clinicians and laboratory staff as users of a system, translating "
           "what they need into requirements that can be documented and tested.")
    bullet(doc,
           "Site-level realities respected: access, working hours, sterile or restricted areas and the "
           "fact that a department cannot simply stop because a project would like it to.")
    bullet(doc,
           "Country and site-specific requirements treated as part of the plan, not as paperwork that "
           "arrives after the deadline. I have not handled import/export licences, radiation board "
           "approvals or biobank committee approvals, and I say so plainly; what I have handled is "
           "authority requirements, certificates and documentation for regulated installations, which is "
           "the same muscle applied to a different set of rules.")

    h1(doc, "Documents")

    para(doc,
         "This is where I am strongest. My documentation has been through FDA and EMA inspections, and "
         "the lesson from that is simple: a document that is written after the fact is a risk, and a "
         "document written while the work happens is an asset. I have built document structures that "
         "could be followed by somebody who was not in the room, and I have seen what happens to a "
         "project when nobody owns the file.")

    bullet(doc,
           "Essential documentation collected, tracked and reviewed with a clear owner, a status and a "
           "date, so a missing item is visible in a tracker rather than discovered at close-out.")
    bullet(doc,
           "Documentation that stands up to an audit or an inspection, written for the reader who arrives "
           "two years later with no context.")
    bullet(doc,
           "Deviations, change control and CAPA handled with root cause and effectiveness checks, and "
           "closed rather than merely noted.")
    bullet(doc,
           "Regulatory requirements, guidelines and protocol obligations read before the work starts, not "
           "consulted when a question arises.")
    bullet(doc,
           "Data integrity and traceability treated as a design requirement: who recorded what, when, and "
           "where the original lives.")

    h1(doc, "Timelines")

    para(doc,
         "A clinical site runs on dates that other people depend on, and a start-up delay is rarely "
         "caused by the big decision. It is caused by a document that was not signed, a shipment that was "
         "not cleared, or a meeting that was not held. I have managed portfolios of 37 parallel projects "
         "and 25-specialist teams, and I have learned that the way to protect a timeline is to make the "
         "next obstacle visible early.")

    bullet(doc,
           "Multiple studies or workstreams tracked in one plan, with dependencies, owners and the next "
           "date that matters, so priorities can be re-sequenced without losing the critical path.")
    bullet(doc,
           "Reporting and metrics produced from the system rather than from memory, so a status update "
           "can be trusted by a study team that has no time to verify it.")
    bullet(doc,
           "Cross-functional updates given in writing ahead of study team meetings, so the meeting is "
           "used for decisions and not for reading.")
    bullet(doc,
           "Proactive issue identification: the earlier a risk is named, the cheaper it is to solve, and "
           "the same is true whether the subject is a spare part, a validation or a site.")
    bullet(doc,
           "Planning, organisation and time management held to a standard where a colleague can pick up "
           "the file and continue, because that is what a study team needs when somebody is on leave.")
    bullet(doc,
           "Schedules and trackers kept current to the day, so a study team can see where a site stands "
           "without asking for an update.")
    bullet(doc,
           "On-site presence used deliberately: a visit that answers three open questions is worth more "
           "than a month of email, and I plan visits around the questions rather than the calendar.")

    h1(doc, "The culture")

    para(doc,
         "ICON states that inclusion and belonging are fundamental to our culture and values, that "
         "the process offers an inclusive and accessible environment for all candidates, and that the "
         "standard is a workplace free of discrimination and harassment, not an ambition on paper. In a sponsor-dedicated role, where you sit between a sponsor, "
         "a site and a study team, that matters practically: you have to be able to raise a problem with "
         "a site without making it personal, and with a sponsor without making it a complaint.")

    para(doc,
         "It also says that our success depends on the quality of our people, that the company rewards "
         "high performance and nurtures talent, and that well-being and work life balance are part of the "
         "benefits. I have led teams through pressure, and I know that the people who deliver are the "
         "ones who are allowed to say that something is not ready. I would rather hear that early than "
         "discover it at close-out, and I try to work in a way that makes it safe to say. The posting asks "
         "for somebody who can proactively identify issues and develop solutions, and for somebody who can "
         "build effective relationships with investigators and key site personnel. Those two belong "
         "together: an issue is identified by the person a site trusts enough to call first.")

    h1(doc, "What I would learn first")

    para(doc,
         "I am not going to pretend that clinical study processes can be picked up from a job description. "
         "I would learn them properly, in this order.")

    bullet(doc,
           "The clinical study process as ICON runs it: start-up, maintenance and close-out, and where the "
           "site-level work sits in the overall timeline.")
    bullet(doc,
           "The systems and tools used to track site activities and produce metrics, so my reporting is "
           "in your format from the first month.")
    bullet(doc,
           "The IRB and Ethics Committee and Regulatory Authority submission routes in Denmark and the "
           "Nordics, learned from colleagues who do it daily rather than from a guideline.")
    bullet(doc,
           "Where the documentation standards of a GMP environment and the expectations of a clinical "
           "study differ, because that is where I could otherwise bring an assumption that does not "
           "belong.")

    h1(doc, "First 90 days")

    para(doc,
         "Days 1 to 30: learn the systems, read the files of the sites I would support, and sit in on the "
         "study team meetings where the work is coordinated. Days 31 to 60: take ownership of the "
         "documentation tracking for a defined set of sites, with a colleague reviewing my work, and "
         "produce my first reports in the format the team already uses. Days 61 to 90: act as point of "
         "contact for a small number of sites under supervision, have supported a submission process from "
         "the inside, and have a clear plan for closing the gap between what I know about compliance and "
         "what I still need to learn about clinical operations.")

    para(doc,
         "I live in Måløv, I speak and write Danish and English at a professional level, and I am used to "
         "working independently across locations, which suits a remote role with around 15 percent travel. "
         "I would welcome the conversation, including the honest one about where my experience stops and "
         "what I would need to learn, because I would rather be measured on that than on a version of my "
         "background that does not exist.")

    para(doc, "Kind regards", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profile")

    para(doc,
         "Technical project manager with more than five years in pharmaceutical and medtech environments, "
         "including Novo Nordisk 2022 to 2024 with 37 CAPEX projects, FDA and EMA documentation and zero "
         "critical findings at inspection. Delivered projects into clinical and laboratory environments "
         "from the technical side, with document control, deviations, change control and CAPA as daily "
         "practice.")

    para(doc,
         "Strong in documentation, tracking, planning and coordination between parties: investigators and "
         "laboratory users as requirement owners, vendors, authorities and internal quality functions. "
         "Danish and English at professional level, experienced in working independently across locations.")

    para(doc,
         "Seeking the Study Site Management Specialist role at ICON Strategic Solutions to apply "
         "compliance and documentation discipline to site-level study work, with the explicit aim of "
         "learning clinical operations properly rather than assuming the transfer is automatic.")

    h1(doc, "Priorities and approach")

    bullet(doc, "A file that cannot be read by somebody who was not there is not finished, however "
                "complete it looks.")
    bullet(doc, "One owner per document, one status, one date, so a gap is visible before it becomes a "
                "finding.")
    bullet(doc, "Dates protected by making the next obstacle visible early, not by reporting optimism.")
    bullet(doc, "Requirements read before the work starts, including protocol, guidelines and local "
                "requirements.")
    bullet(doc, "Multiple priorities managed in one plan, with the critical path marked rather than "
                "implied.")
    bullet(doc, "Issues raised early and in writing, because a problem named in week two is a "
                "conversation and in week ten it is a delay.")
    bullet(doc, "Reporting produced from the system rather than from memory, so numbers can be trusted.")
    bullet(doc, "Cross-functional updates written before the meeting, so the meeting decides rather than "
                "reads.")
    bullet(doc, "Interpersonal work done plainly: a site that trusts you tells you about a problem sooner, "
                "and that applies to investigators as much as to technicians.")
    bullet(doc, "Presentation and documentation kept short and readable, because a two page update that "
                "gets read beats a ten page one that does not.")
    bullet(doc, "Independence used to keep momentum, and collaboration used to keep perspective.")
    bullet(doc, "Learning treated as part of the job, with questions asked early rather than concealed.")
    bullet(doc, "Microsoft Office used properly: Word for documents that hold, Excel for trackers that "
                "survive, PowerPoint for updates that are actually read.")
    bullet(doc, "Local healthcare systems and cultural practices respected, including how a Danish "
                "department prefers to be approached.")
    bullet(doc, "Travel accepted as part of the role, including the approximately 15 percent the posting "
                "describes.")
    bullet(doc, "Danish and English used interchangeably, so nothing is lost between a site and a study "
                "team.")

    h1(doc, "Selected deliveries")

    bullet(doc, "37 simultaneous CAPEX projects in a GMP-regulated environment planned and followed to "
                "handover with zero critical findings at inspection.")
    bullet(doc, "Records written while the work happened, so qualification and handover could be "
                "completed without reconstructing history afterwards.")
    bullet(doc, "37 projects tracked in one portfolio plan, with dependencies and the critical path "
                "visible to the project organisation.")
    bullet(doc, "Up to 25 specialists coordinated across production, quality, automation and vendors.")
    bullet(doc, "Deviations, change control and CAPA handled with root cause analysis and effectiveness "
                "checks, and closed rather than noted.")
    bullet(doc, "Audits and inspections supported with documentation, answers and follow-up, with the "
                "learning fed back into the process.")
    bullet(doc, "Technical projects delivered into clinical and laboratory environments without "
                "interrupting the work of the people using them.")
    bullet(doc, "Teams led across more than one location, with one plan, one cadence and shared "
                "priorities.")
    bullet(doc, "Digital tools built for tracking, reporting and documentation flow, so status could be "
                "read from data instead of from memory.")
    bullet(doc, "Training and handover delivered to users, so a system was used correctly after the "
                "project team left.")
    bullet(doc, "Traceability from source to report built into reporting solutions as a design "
                "requirement, not added afterwards.")
    bullet(doc, "Requirements from users and authorities translated into documented, testable acceptance "
                "criteria.")

    h1(doc, "Experience")

    para(doc, "Data Power Consultant ApS · Copenhagen · CTO, AI department, and responsible for "
              "electrical and ventilation engineering (LV/MV/HV)", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "2024 to present · full P&L responsibility, 4-10 specialists", space_after=3,
         keep_with_next=True)
    bullet(doc, "Customer dialogue, requirements and delivery responsibility towards public and private "
                "clients.")
    bullet(doc, "Data and reporting solutions built for tracking, documentation and follow-up.")
    bullet(doc, "AI and data solutions delivered, with acceptance criteria agreed before start.")

    para(doc, "ELOHVAC · Greater Copenhagen · Owner and Technical Director", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "May 2023 to November 2026 · full P&L responsibility, 5 electricians and 3 apprentices",
         space_after=3, keep_with_next=True)
    bullet(doc, "Technical projects delivered from tender to handover, with contract, quality and "
                "documentation as own responsibility.")
    bullet(doc, "Documentation and handover files maintained so that operation could take over without "
                "reconstruction.")
    bullet(doc, "Quality and working environment managed through instructions, records and scheduled "
                "reviews.")

    para(doc, "Novo Nordisk A/S · Kalundborg and Bagsværd · Senior Commissioning Engineer and Project "
              "Manager, Electrical Systems", bold=True, space_after=2, keep_with_next=True)
    para(doc, "November 2022 to July 2024 · 37 CAPEX projects, DKK 2-10 m", space_after=3,
         keep_with_next=True)
    bullet(doc, "Systems commissioned and qualified under GMP with FDA and EMA documentation, FAT/SAT and "
                "IQ/OQ/PQ, and zero critical findings at handover.")
    bullet(doc, "Cross-functional coordination of up to 25 specialists, with authorities, vendors and "
                "quality functions at the table.")
    bullet(doc, "Deviation handling and documentation control in a regulated production environment.")

    para(doc, "Ventek-Air A/S · Greater Copenhagen · Project Manager, Ventilation and Climate",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "January 2022 to November 2022 · 14 people, 11 projects", space_after=3,
         keep_with_next=True)
    bullet(doc, "Eleven parallel projects planned and followed with schedule, economy and quality as own "
                "responsibility.")
    bullet(doc, "Delivery documentation and handover completed for industrial and commercial customers.")

    para(doc, "Biofos and Lynetten · Copenhagen · Maintenance and Operations Manager", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "2017 to 2022 · 24/7 critical infrastructure", space_after=3, keep_with_next=True)
    bullet(doc, "Shift teams led with clear expectations and documented follow-up, in a plant that could "
                "not stop.")
    bullet(doc, "Records, instructions and reporting maintained to a standard that survived audit.")

    para(doc, "ARJ · Tehran · Project Manager and Mechanical Lead", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "2003 to 2010 · 12 mechanics and technicians", space_after=3, keep_with_next=True)
    bullet(doc, "Industrial plants designed, built and commissioned, with technical documentation and "
                "release as own responsibility.")

    h1(doc, "Education")

    bullet(doc, "B.Tech (EQF6) Marine Engineering, Technology Management and Mechanical Engineering, "
                "Copenhagen School of Marine Engineering & Technology Management, 2017-2022.")
    bullet(doc, "Electromechanical Engineering (EQF6), Electrical and Mechanical Plant Design, Tehran "
                "Technical University, 1999-2003.")
    bullet(doc, "Authorised marine engineer (LV/MV/HV), Danish Safety Technology Authority, May 2023.")
    bullet(doc, "PRINCE2 Foundation, project management.")
    bullet(doc, "STCW A-III/1, marine engineer watchkeeping.")
    bullet(doc, "Refrigeration and air conditioning (AMU), Mercantec, 2021.")
    bullet(doc, "HF, mathematics and physics, VUC, 2012-2017.")

    h1(doc, "Skills")

    para(doc, "Records and compliance: essential documents, documentation, tracking, review, "
              "deviations, CAPA, change control, GMP, audits, inspections, data integrity and protocol "
              "obligations.")
    para(doc, "Regulatory context: FDA, European regulations, ICH Guidelines, regulatory requirements and "
              "Regulatory Authority submissions supported, with IRB and Ethics Committee processes "
              "identified as a learning area rather than claimed experience.")
    para(doc, "Study and site support: clinical research principles, clinical study awareness, site "
              "coordination, investigators and site personnel engagement, cross-functional study teams.")
    para(doc, "Planning and delivery: planning, organisational skills, time management, priorities, "
              "timelines, risk, project management, coordination and multiple studies or workstreams in "
              "parallel.")
    para(doc, "Communication and tools: Microsoft Office (Word, Excel, PowerPoint), reports, metrics, "
              "presentation, stakeholders and training, in Danish and English.")
    para(doc, "Languages: Danish (native), English (professional, written and spoken), Persian (native).")
    para(doc, "Practical: based in Måløv, Denmark, available for approximately 15 percent travel, remote "
              "working experienced, Danish permanent residence since 2010.")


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
