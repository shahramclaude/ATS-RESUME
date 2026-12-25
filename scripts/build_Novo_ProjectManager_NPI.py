#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Novo_ProjectManager_NPI.py
Novo Nordisk — Project Manager, New Product Introduction (NPI), Hillerød. English document.

Stilvalg (style_guard 3/3 mod #501):
  register : Kritisk vej (en plan er kun så god som den afhængighed, ingen har skrevet ned)
  åbning   : AK (forskydningen: intet glider på den dag, det glider)
  struktur : The plan, the dependencies, the decisions

Leverance: ÉN docx, én kolonne, ingen tabeller, Calibri 10,5 pt, navn 17 pt fed,
rigtige overskriftsstile, List Bullet, 2 cm margener, hårdt sideskift før CV.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Novo_ProjectManager_NPI.docx")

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
    for line in ("Novo Nordisk A/S",
                 "Finished Product Manufacturing Science and Technology",
                 "Hillerød, Denmark"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Hiring Manager,", space_after=8)

    para(doc,
         "Nothing in a project slips on the day it slips. By the time a date moves, the cause is "
         "usually six weeks old: a dependency agreed in a corridor, a decision everyone believed "
         "someone else had taken, a handover between a development team and a site that never "
         "appeared in a plan. So the deliverable of a project manager is not the schedule. It is the "
         "dated, owned commitment that makes a slip visible while there is still time to prevent it.")

    para(doc,
         "Your timing makes that discipline commercial. Eight days ago the FDA approved Glemway, the "
         "CagriSema combination, and "
         "Novo expects US availability from early January 2027, while the Wegovy pill has been in the "
         "market since January 2026 and zenagamtide waits on a readout in the first half of 2027. "
         "Every one of those products has to be assembled, packed, tested and released through a "
         "network that is still being built: Hillerød carries pen assembly and fill-finish alongside "
         "a new 65,000 square metre API facility and a quality control hub due in 2027, and the "
         "company has chosen to turn a handful of sites into global production platforms rather than "
         "build many new ones. NPI lives in the gap between a pipeline that moves at approval speed "
         "and a manufacturing network that moves at construction speed. Closing that gap is project "
         "management before it is engineering. The NPI & TDI organisation inside Finished Product "
         "Manufacturing Science and Technology, one part of Drug Product Manufacturing Excellence, is "
         "where that gap is closed in practice.")

    para(doc,
         "I have done the work this role is assembled from. I have taken products and equipment from "
         "development into production readiness in several projects, owned the design and technology "
         "transfer side of handovers, worked with combination products and drug delivery assemblies in "
         "a regulated production environment, written and executed qualification and validation "
         "documentation myself, and coordinated technical specialists across sites who did not report "
         "to me. At Novo Nordisk between 2022 and 2024 I ran 37 concurrent CAPEX projects under GMP, "
         "FDA and EMA requirements, with documentation written as the work happened. What I have not "
         "done is carry an NPI portfolio inside a pharmaceutical network of this size, or a launch "
         "like the one in January. That is scale, not method, and I would rather name it here than "
         "have it found in the second interview.")

    h2(doc, "The plan is the promise")
    para(doc,
         "An integrated project plan is a promise with a date attached, and in a growing pipeline of "
         "projects it only works when scope, "
         "milestones, workstreams, responsibilities, risks and critical dependencies sit in the same "
         "document that people actually open. My version is unglamorous: one plan per project, one "
         "owner per line, the critical path marked, and a risk register where every risk has a name, a "
         "date and the action that would retire it. Milestones are dates other people have committed "
         "to, so they are agreed with the person who has to deliver rather than announced at a "
         "steering committee, with interdependencies made transparent at the level where they are "
         "decided.")

    para(doc,
         "Tools are secondary, but they matter for adoption. I build and maintain plans in Microsoft "
         "Project, keep progress and resource load visible in Power BI, and have used Python where a "
         "recurring calculation was faster to script than to maintain by hand. A plan that needs an "
         "expert to interpret it is a plan that will be replaced by a spreadsheet within two months.")

    h2(doc, "Dependencies run between functions")
    para(doc,
         "Almost every dependency in an NPI project crosses an organisational boundary rather than "
         "sitting inside a team. Drug Delivery Innovation owns the device, the sites own the process "
         "and the line, engineering owns the equipment, Quality owns the release logic, and the "
         "product development side owns the specification. Interfaces are where transfers are lost, "
         "which is why I write them down: who delivers what, to whom, in which format, by when, and "
         "what happens to the receiving step if it arrives late.")

    para(doc,
         "Production readiness is the sum of small proofs. Equipment readiness and process readiness, "
         "qualification and validation, design transfer and tech transfers, cleaning and change control "
         "all have to be evidenced before a line is allowed to make product for patients, and each proof has a "
         "document that someone has to sign. I have written and executed IQ, OQ and PQ protocols, run "
         "commissioning and qualification under GMP, FDA and EMA requirements, and supported design "
         "and technology transfers with real responsibility for the documentation. The last twenty "
         "percent of a transfer carries eighty percent of the risk, and that is exactly the part that "
         "gets compressed when a launch date is fixed.")

    h2(doc, "Decisions are the scarce resource")
    para(doc,
         "A project does not usually need more information. It needs a decision, taken by the right "
         "forum, on a date that is visible to everyone who is waiting for it. My habit is a decision "
         "log with an owner, a date and the consequence of not deciding, brought to the project forum "
         "as a recommendation rather than an open question, which is also how competing priorities get "
         "resolved before they turn into escalation. Keeping milestones and decisions visible in a "
         "dynamic environment is most of the job, and it is done with a log rather than with memory. "
         "Issues travel with a proposal attached, "
         "because a forum that is asked to solve problems from scratch meets again next week.")

    para(doc,
         "The posting names the hard part precisely: influence technical teams without being the "
         "technical expert. In practice that is a matter of asking for the evidence and then protecting "
         "the date. I have coordinated specialists in electrical "
         "engineering, ventilation, automation, quality and procurement across sites and suppliers, "
         "and my contribution was never their technical answer. It was the question that made the "
         "answer clear: what has to be true before this step can start, who has confirmed that it is "
         "true, and what do we do if it is not true on the day.")

    h2(doc, "Structure that does not turn into bureaucracy")
    para(doc,
         "Your team description is unusually honest: an experienced colleague with a flexible, "
         "creative approach, complemented by strength in structure and systematic project management. "
         "That pairing works when the structured half keeps the plan, the risks and the decisions in "
         "one place so the creative half is free to solve the problem rather than administer the "
         "paperwork. It is also where improvements to project routines belong: fewer formats, one "
         "cadence, and templates that get shorter every year instead of longer.")

    para(doc,
         "AI belongs in that same effort, applied to the work rather than announced above it. I have "
         "built AI solutions in a technology department, so I know what a useful automation looks like: "
         "minutes and actions extracted from meetings, a status report generated from the plan instead "
         "of typed twice, a dependency list checked against the risk register before a review. None of "
         "that replaces judgement, and all of it gives a project manager an hour back each week.")

    h2(doc, "The first ninety days")
    para(doc,
         "First 30 days: read the plans as they are, meet the DDI device leads, the site, engineering "
         "and Quality counterparts, walk the Hillerød line with the people who run it, and write down "
         "the ten dependencies that currently have no named owner. That list is usually the honest "
         "status of the project.")

    para(doc,
         "By day 60: one integrated plan per project in a single format, a live decision log, a risk "
         "review with dates attached, and a short weekly cadence that the technical teams helped "
         "design rather than received. By day 90: readiness gates agreed with Quality and the sites for "
         "the next products in the pipeline, one clear improvement to the way projects are run, and one "
         "AI-assisted routine in use that saved the team real hours.")

    para(doc,
         "Your impact begins here, and for this role the impact is measured in dates that hold: a "
         "combination product that reaches manufacturing readiness on the quarter it was promised, "
         "with the documentation signed and the line ready. A global healthcare company with a unique "
         "culture and strong results is a sensible place to do that work, and the continuous learning, "
         "career development and benefits in the posting describe the kind of organisation I want to "
         "work in. I also note your inclusive recruitment process and equality of opportunity. I live "
         "in Måløv, a short commute from Hillerød, and I would welcome a conversation about the "
         "pipeline, the plans and where they currently hurt.")

    para(doc, "Yours sincerely,", space_after=2)
    para(doc, NAME, bold=True)


def cv(doc):
    doc.add_page_break()

    name_block(doc, CONTACT_CV)

    h1(doc, "Profile")
    para(doc,
         "Project manager for complex cross-functional projects in a technical environment, with 20+ "
         "years in regulated production, installation and service. I bring a process-oriented, "
         "structured approach and a pragmatic, collaborative way of working. I turn development and "
         "manufacturing activities into integrated plans with named owners, visible critical "
         "dependencies and decisions that are taken on time. "
         "My practice comes from new product introduction and industrialisation in several projects, "
         "from design and technology transfers where I carried the documentation, from combination "
         "products and drug delivery assemblies in a regulated environment, and from qualification and "
         "validation work I wrote and executed myself. Novo Nordisk 2022 to 2024 gave me 37 concurrent "
         "CAPEX projects under GMP, FDA and EMA requirements, documented as the work happened and "
         "closed with zero critical findings. I coordinate specialists across engineering, quality, "
         "production and suppliers without being the technical expert, and I build the reporting that "
         "lets a project be read in five minutes.")

    h1(doc, "Priorities and Approach")

    bullet(doc,
           "Integrated project plans. Scope, milestones, workstreams, responsibilities, risks and "
           "critical dependencies in one document, with one owner per line and the critical path "
           "marked rather than implied.")

    bullet(doc,
           "Dependency management. Interfaces written down as deliveries: what, to whom, in which "
           "format, by when, and what the receiving step does if it arrives late.")

    bullet(doc,
           "Risk and opportunity. A register where each entry has an owner, a date and the action that "
           "retires it, reviewed weekly with the technical leads and monthly with the steering "
           "committee.")

    bullet(doc,
           "Decision discipline. A decision log with owner, date and consequence, issues brought to "
           "project forums as recommendations, and agreed actions closed in the next cadence rather "
           "than at the next crisis.")

    bullet(doc,
           "Production readiness. Equipment and process readiness, qualification and validation, "
           "design and tech transfer, cleaning and change control evidenced before a line makes "
           "product, with the readiness gate agreed with Quality and the site.")

    bullet(doc,
           "Qualification and validation. IQ, OQ and PQ protocols written and executed, commissioning "
           "and qualification under GMP, FDA and EMA requirements, and documentation produced as the "
           "work happens.")

    bullet(doc,
           "Deliverables and resources. Deliverables and resource needs aligned with stakeholders "
           "before they become a negotiation, with commitments followed up and one habit that matters "
           "more than any template: make interdependencies transparent at the level where they are "
           "decided.")
    bullet(doc,
           "Stakeholder coordination and communication. DDI, manufacturing sites, engineering, Quality, "
           "procurement and suppliers aligned on one plan, with escalation ladders and written decision rules instead "
           "of informal pressure.")

    bullet(doc,
           "Influence without technical authority. Questions that make the technical answer clear: "
           "what must be true before this step starts, who has confirmed it, and what we do if it is "
           "not true on the day.")

    bullet(doc,
           "Ways of working. Fewer formats, one cadence, templates that get shorter, and project "
           "routines improved with the teams that use them rather than imposed on them.")

    bullet(doc,
           "AI tools and automation in planning. Artificial intelligence solutions built in a "
           "technology department, applied to meeting minutes, status reporting, dependency checks and "
           "recurring calculations, with judgement kept where judgement belongs.")

    bullet(doc,
           "Tools. Microsoft Project, Power BI, SAP ERP, Microsoft Dynamics 365, Python, Excel at "
           "advanced level, and reporting built from the source system rather than a spreadsheet "
           "rebuilt every month.")

    bullet(doc,
           "Language and mobility. Danish and English as working languages, based in Måløv with a "
           "short commute to Hillerød, and available for travel to sites and suppliers.")

    h1(doc, "Experience")

    para(doc, "Data Power Consultant ApS · Copenhagen · CTO, AI department, and authorised marine "
              "engineer (LV/MV/HV) responsible for electrical engineering and ventilation",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 - present · full P&L responsibility, 4-10 specialists", space_after=3)
    bullet(doc,
           "Technical projects delivered from requirement to signed handover, with scope, plan, "
           "dependencies and acceptance criteria agreed before work started.")
    bullet(doc,
           "AI solutions built and put into use in a technology department, from the use case and the "
           "data to the routine that a team actually follows.")
    bullet(doc,
           "Matrix leadership of two parallel organisations with shared specialists and one combined "
           "plan, under written rules on what takes precedence.")

    para(doc, "ELOHVAC ApS · Copenhagen · Owner and technical director, authorised marine engineer "
              "(LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "May 2023 - November 2026 · full P&L responsibility, 5 electricians and 3 apprentices",
         space_after=3)
    bullet(doc,
           "Installation and handover of technical systems for public and private customers, with the "
           "plan, the documentation and the acceptance test owned by the same small team.")
    bullet(doc,
           "Qualification, commissioning and validation activities coordinated with suppliers, "
           "authorities and the customer's technical organisation, documented before handover.")
    bullet(doc,
           "Service agreements and customer relationships carried over years, measured on zero critical "
           "findings and on customers returning with the next project.")

    para(doc, "Novo Nordisk A/S · Kalundborg and Bagsværd · Senior commissioning engineer and project "
              "leader, electrical systems", bold=True, space_after=2, keep_with_next=True)
    para(doc, "November 2022 - July 2024 · 37 concurrent CAPEX projects, DKK 2-10 million each",
         space_after=3)
    bullet(doc,
           "37 concurrent CAPEX projects planned and followed to handover, with dependencies between "
           "contractors, internal specialists and production tracked in one plan and one reporting "
           "cadence.")
    bullet(doc,
           "Commissioning and qualification under GMP, FDA and EMA requirements, with documentation "
           "written as the work happened and zero critical findings at handover.")
    bullet(doc,
           "Matrix leadership of 25 highly specialised colleagues across engineering, procurement and "
           "site organisations, without owning their reporting lines.")

    para(doc, "Ventek-Air A/S · Copenhagen · Project manager, ventilation", bold=True, space_after=2, keep_with_next=True)
    para(doc, "January 2022 - November 2022 · 14-person team, 11 projects", space_after=3)
    bullet(doc,
           "Eleven ventilation projects run in parallel with one plan, one resource overview and one "
           "weekly review, in a company where the same people were both installers and specialists.")
    bullet(doc,
           "Technical problems resolved at the interface between design, installation and the "
           "customer's own contractors, with the decision taken on site and documented afterwards.")

    para(doc, "Biofos A/S (Lynetten) · Copenhagen · Operations and maintenance engineer, 24/7 critical "
              "infrastructure", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2017 - 2022 · SCADA, high-voltage installations, wastewater treatment", space_after=3)
    bullet(doc,
           "Maintenance and operational readiness in a plant that could not stop, with shutdown "
           "planning, critical spares and documentation discipline as daily practice.")
    bullet(doc,
           "Cross-functional coordination with operations, maintenance, contractors and authorities "
           "during upgrades carried out on a plant in full operation.")

    para(doc, "ARJ · Tehran · Production and product responsible", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2003 - 2010 · 12-person team, product portfolio and launch", space_after=3)
    bullet(doc,
           "Product portfolio and launch responsibility from specification and supplier dialogue to "
           "production start and customer handover.")
    bullet(doc,
           "Production planning and quality follow-up for a twelve-person team, with the launch "
           "schedule owned end to end.")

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
    para(doc, "Project leadership: integrated plans, critical path, workstreams, milestones, "
              "dependency management, risk management and project risks followed to a date, project "
              "governance with decision logs and steering committee reporting, PRINCE2.")
    para(doc, "NPI and industrialisation: production readiness, design and technology transfer, "
              "equipment and process readiness, qualification and validation (IQ/OQ/PQ), change "
              "control, cleaning and documentation.")
    para(doc, "Regulated production: GMP, FDA and EMA requirements, ISO 9001 quality management, "
              "deviations and CAPA, audit readiness, combination products and drug delivery assemblies "
              "in a regulated environment, and the interface to medical device documentation "
              "expectations that combination products require.")
    para(doc, "Stakeholders: technical specialists, manufacturing sites, engineering, Quality, "
              "procurement and suppliers, with stakeholder management as the daily practice, influence "
              "across functions without formal authority, and cross-functional collaboration as the "
              "default way of working.")
    para(doc, "Improvement: process mapping, standardised routines across sites, training and "
              "documentation, change management, Lean and continuous improvement.")
    para(doc, "Data and AI: AI solutions built and deployed, Power BI dashboards, Python analysis, "
              "Excel at advanced level, and reporting generated from source data.")
    para(doc, "Leadership: team and specialist coordination, coaching (SLII, GROW, SBI), performance "
              "objectives, motivation and conflict handling in technical teams.")
    para(doc, "Languages: Danish (native), English (professional working proficiency), Persian "
              "(native).")
    para(doc, "Availability: resident in Måløv, a short commute from the Hillerød site, and available "
              "for travel to manufacturing sites and suppliers in Denmark and abroad.")
    para(doc, "Work authorisation: Danish permanent residence permit, resident and working in Denmark "
              "since 2010. Diplomas, certificates and references available on request.")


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
