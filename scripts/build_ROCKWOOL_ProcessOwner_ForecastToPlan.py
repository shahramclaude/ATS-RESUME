#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_ROCKWOOL_ProcessOwner_ForecastToPlan.py
ROCKWOOL Group — Process Owner, Forecast to Plan (R0037206). English.

Stilvalg (kørt gennem style_guard, 3/3 skift mod #493):
  register : Ingeniør-præcis
  åbning   : A (placeringen: beslutningen tages i Hedehusene, skabes i femtive fabrikker)
  struktur : Baseline, standard, rhythm (+ de første 90 dage)

Leverance pr. brugerens spec (25.12.2026): ÉN docx, ét kolonne, ingen tabeller,
Calibri 10,5 pt, navn 17 pt fed, overskrifter 12 pt fed i rigtige Word-overskriftsstile,
List Bullet til punkter, 2 cm margener, hårdt sideskift mellem brev og CV.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_ROCKWOOL_ProcessOwner_ForecastToPlan.docx")

NAME = "Shahram Ajloo"
CONTACT = "+45 93 99 95 14 | ajlooshahram@gmail.com | Måløv, Denmark | linkedin.com/in/shahramajloo"
CONTACT_CV = "Måløv, Denmark · ajlooshahram@gmail.com · +45 93 99 95 14 · linkedin.com/in/shahramajloo"


# ---------------------------------------------------------------- styles ----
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

    for hname, size, before, after in (("Heading 1", 12, 14, 4),
                                       ("Heading 2", 12, 10, 3)):
        h = st[hname]
        h.font.name = "Calibri"
        h.font.size = Pt(size)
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
        # sortér rPr-ordens i skemarækkefølge, så Word åbner uden reparationsdialog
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

    # tomme sidehoved/fodder — ingen information dér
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


# --------------------------------------------------------------- letter ----
def letter(doc):
    name_block(doc)

    para(doc, "25 December 2026", space_after=8)
    for line in ("ROCKWOOL Group",
                 "Group Supply Chain, RockONE",
                 "Hovedgaden 584",
                 "2640 Hedehusene, Denmark",
                 "Att.: Flemming Silfwander, Hiring Manager"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Flemming Silfwander,", space_after=8)

    para(doc,
         "The forecast-to-plan process for a group like ROCKWOOL is decided in Hedehusene, "
         "but it is created in more than fifty factories. Every operating company runs its own "
         "hierarchy, its own horizon and its own meeting, and the group sees the combined result "
         "afterwards, in inventory and in service levels. When France, Poland and the United States "
         "move in different directions in the same week, the gap between those fifty versions and "
         "the one group number is where service and working capital are lost. If that is how it "
         "looks from Group Supply Chain today, then the task in your posting is less about "
         "inventing a new planning model and more about making the one that exists work as a "
         "harmonised, governed approach to planning operations.")

    para(doc,
         "Your own timing makes the case. RockONE is replacing the ERP while the planners keep "
         "planning, and four plants ramp up between now and 2028 while your third-quarter update "
         "puts full-year growth at around 5 percent and the margin near 12 percent against rising "
         "energy and logistics costs. In that situation a forecast miss lands directly on working "
         "capital and on the customer who was promised a delivery date. Group Operations & "
         "Technology has a strong tradition of process management and process ownership, and "
         "the stated goal of the programme is process and data excellence. This is the process "
         "where that becomes measurable.")

    para(doc,
         "The purpose is stated in one line: To release the natural power of stone to enrich "
         "modern living. Between that line and the building sits a forecast, and the forecast is "
         "what this role governs.")

    h2(doc, "One process, fifty versions")
    para(doc,
         "Your posting asks for the standard to be built across all operating companies. Two "
         "routes are open. One is to write the standard first and let each OPCO adapt to it. The "
         "other is to measure maturity first and build the standard from the practices that "
         "already work. I would take the second route, because fifty factories accept a standard "
         "that has a number behind it, and a maturity benchmark gives every OPCO something to "
         "compare with instead of something to defend. A maturity score comes first.")

    para(doc,
         "The flow itself is already named in your posting: demand sensing and forecasting, "
         "S&OP, S&OE, supply and production planning, inventory and replenishment planning, with "
         "governed interfaces to Sales, Production Execution and Procurement. The first thirty "
         "days produce one page per OPCO on forecast accuracy, meeting cadence, documentation and "
         "data quality, with pain points and standardisation opportunities pulled from planning "
         "data rather than from opinion. A baseline has to be fact-based or it turns into an "
         "opinion survey. I would start by asking how each OPCO plans today, before we "
         "harmonise anything.")

    para(doc,
         "From there the rollout is ordinary work. Document the winning practice, train the "
         "planners who will run it, run the change management on Kotter's sequence with a small coalition "
         "and one visible quick win, write the interface into RACI, and run one continuous "
         "improvement cycle with PDCA before the practice becomes policy. Every change runs as its "
         "own small project: process design, integrations, controls, training, adoption and a "
         "value check at the end. The practices that win the benchmark become the leading "
         "practices for the group, and they give everyone a reason to reduce unnecessary local "
         "customisation. Numbers first, standards second.")

    h2(doc, "The numbers the process runs on")
    para(doc,
         "The Group KPI set in the posting is the right one: forecast accuracy and bias, plan "
         "adherence, inventory turns, service level, data accuracy. There is one definition sheet "
         "per metric, with the formula, the owner, the source system and the day it is reviewed, so two OPCOs "
         "can no longer report the same metric with two different meanings. One definition, one "
         "owner, one review day. Dashboards in Power BI carry the set per OPCO and for the group, "
         "and a monthly review compares them while there is still time to act on what they show.")

    para(doc,
         "The ROCKWOOL Way asks for decisions on factual, commercial and financial objectives, "
         "and the controls behind these numbers have to carry service, cost, working capital and "
         "sustainability at the same time. ROCKWOOL reports a 25 percent cut in Scope 1 and 2 "
         "emission intensity against 2019 and 22 percent renewable energy on the way to 40 percent "
         "by 2034, so inventory and production decisions feed those targets as surely as they feed "
         "the margin. A balanced scorecard keeps inventory turns from winning the argument on its "
         "own.")

    para(doc,
         "I have built KPI dashboards and automated reporting in Python for a technical "
         "department, where AI tools lifted quoting and scheduling productivity by more than 40 "
         "percent, and I have run monthly reporting to management and client across 37 concurrent "
         "CAPEX projects of DKK 2-10 million each. The formats here would be yours. The habit of "
         "running them is already there.")

    h2(doc, "The weekly rhythm")
    para(doc,
         "S&OE is where a plan stops being a document. The charter defines the horizons, the "
         "inputs, the outputs, the decision rights for each agenda item, the meeting cadence, the "
         "KPIs and the escalation routes, and it stays short enough that people use it. Escalation "
         "gets a ladder with thresholds and names on it, so a slipping plan moves up while there "
         "is still something to do about it.")

    para(doc,
         "I have run escalation in operations that never close: a wastewater plant on 24/7 watch "
         "with SCADA and high-voltage switchgear, where the first decision of the night is the "
         "expensive one. Two run-throughs in the first sixty days show whether the charter works "
         "before it is asked to carry a bad quarter.")

    h2(doc, "Where the plan changes hands")
    para(doc,
         "Three handovers carry the whole flow: demand to supply, supply to production, planning "
         "to execution. The three get a contract each, in plain language, with what comes in, what goes "
         "out, the cut-off time, the named owner and what happens when an input arrives late. "
         "Three workshops in the first eight weeks write them, and the S&OE meeting reviews them "
         "when they break. The owner is named before the number moves.")

    para(doc,
         "I have written these agreements for real. When two organisations ran in parallel with "
         "shared people and shared deadlines, written rules on what takes precedence kept both "
         "running without a weekly escalation to the owner. On projects, the same discipline "
         "shows up as formal handover documentation, quality assurance and the review meetings "
         "that follow an installation into operation.")

    h2(doc, "Data before the diagram")
    para(doc,
         "Process governance fails quietly when the master data moves under it. Product and "
         "process definitions, equipment, personnel qualifications and process segments each get "
         "a named owner and a steward who checks them, and data accuracy joins the KPI set with "
         "the same review day as the rest. A missing qualification in a planning hierarchy should "
         "show up on a dashboard, not on a production floor.")

    para(doc,
         "I work in SAP daily and have used SAP IBP and S/4HANA, so the data conversation with "
         "DIGI starts from the process side: what the planner needs to decide, in which field, "
         "updated by whom, before anyone maps a table. Data models and integrations are work I "
         "have delivered from requirements to handover, with documentation the client's own "
         "operation could run without me.")

    h2(doc, "The ERP window")
    para(doc,
         "An ERP replacement protects itself with process owners who say no at the right moment. "
         "Acceptance criteria for planning are written before the design freezes, user acceptance "
         "testing traces back to process steps rather than to screens, and every OPCO gets a "
         "business readiness checklist: trained users, signed process, working interfaces. The "
         "same gate runs in reverse, with business requirements for the data flows between the "
         "advanced planning systems and the ERP written with DIGI from the process backwards to "
         "the system.")

    para(doc,
         "A process or system change passes one page before approval: what it does to "
         "demand, supply, capacity, inventory, production and intercompany planning. That page is "
         "the gate, and nothing moves without it. It follows the PRINCE2 discipline I am "
         "certified in, stage gates and a decision log, and it gives the process owner something "
         "concrete to approve change requests with. The same care transfers to this programme; "
         "only the object changes, from a production line to a planning process.")

    h2(doc, "Coaching without a badge")
    para(doc,
         "The posting asks for someone who can challenge constructively, create clarity and "
         "influence decisions without formal authority. I would start with a one-to-one with "
         "every OPCO planning leader in the first month, before any standard is proposed, using "
         "situational leadership to match the coaching to the person and GROW to structure the "
         "conversation. The OPCO keeps its targets. The process owner makes them achievable.")

    para(doc,
         "The technical arguments are the easy part. Planning conflicts are rarely about the "
         "number; they are about who owns the assumption behind it. I would put demand planners, "
         "supply planners and production engineers around one board, name the disagreement, and "
         "give it an owner and a date. That habit, built with technicians and engineers on "
         "construction sites and in workshops, is what I would bring to the table. Motivation "
         "follows clarity: people do good work when they can see what their number feeds.")

    para(doc,
         "Practice sharing then gets a fixed frame. An expert panel four times a year across "
         "demand planning, supply planning, S&OP, S&OE production and digital IBP, with a shared "
         "backlog and a rotating chair, plus workshops where a planner from Rayong can show what "
         "works in Rayong and take it home. The deal stays as your posting states it, because "
         "they stay accountable for their results, you for the process. The panel is how one "
         "OPCO's result becomes another OPCO's starting point, and how the group learns to "
         "plan at scale.")

    para(doc,
         "I have led fourteen people on a project team, twenty-five specialists across "
         "engineering, procurement and construction, and five electricians with three apprentices, "
         "and I have chaired steering groups where several professions disagreed on the next "
         "move. Bringing technicians and engineers to one plan is the work I have done longest.")

    h2(doc, "New technology, with a price tag")
    para(doc,
         "Emerging technology in this role has to survive a business case. Advanced planning "
         "systems, machine-learning forecasting, scenario planning and AI-supported decision "
         "support all get the same treatment: a triage on value, effort and data readiness, then "
         "one pilot where the data is stable. Machine learning earns its place only after that "
         "triage, for example on a single product family with a clean history.")

    para(doc,
         "The case itself I can build the way I build investment models: NPV, IRR, sensitivity "
         "and scenario analysis in Python, with Monte Carlo where the uncertainty deserves it, so "
         "the pilot arrives with a cost and a payoff instead of a demo. AI-assisted analysis is "
         "daily practice in my current work with Claude Code and LLM APIs, and the rule I apply "
         "is simple. The model proposes, the planner decides, and the output is checked before it "
         "reaches a decision. The management principle on your side of the table is Improve "
         "productivity continuously, and a checked pilot is how a group gets there without "
         "handing the forecast to a black box.")

    h2(doc, "The first ninety days")
    para(doc,
         "Week one: an interface inventory and a decision log, a one-to-one with each peer "
         "process owner and with the digital, ERP and master data stakeholders, two S&OP meetings "
         "observed in different OPCOs, and the current change-request backlog read end to end. The "
         "deliverable is one page, showing who decides what today.")

    para(doc,
         "Day thirty: the maturity baseline per OPCO, the KPI dictionary in draft, the "
         "current-state map of the full flow with its governed interfaces, written up for Group "
         "Supply Chain every Friday. Day sixty: the S&OE charter live with two run-throughs, the "
         "three handover contracts signed, the expert panel chartered, and the parameter "
         "catalogue drafted with hierarchies, forecasting methods, horizons and segmentation "
         "rules.")

    para(doc,
         "Day ninety: the parameter pilot on one product family, the technology note with two "
         "ranked pilots and their cost-benefit case, and the year-one roadmap agreed with sales, "
         "production, procurement, master data and digital architecture. Each item has one owner "
         "and one date. I keep the log. You keep the priorities.")

    para(doc,
         "I am in Måløv, about half an hour from Hedehusene, and can come by whenever it suits "
         "you. English is my working language, I am used to an international matrix organisation, "
         "and 20-40 travel days a year fits how I already work.")

    para(doc, "Yours sincerely,", space_after=14)
    p = para(doc, NAME, bold=True, space_after=0)


# ------------------------------------------------------------------- CV ----
def cv(doc):
    name_block(doc, CONTACT_CV)

    h1(doc, "Profile")
    para(doc,
         "I deliver the forecast-to-plan process as one governed system: end-to-end "
         "documentation, Group KPI definitions, an S&OE cadence and written handover contracts "
         "across operating companies. I lead planners, engineers and technicians to that standard "
         "without formal authority over them, using one-to-one coaching, workshop facilitation "
         "and benchmarks they can argue with. Behind that sits 20+ years of technical operations "
         "and project leadership, PRINCE2, SAP in daily use together with SAP IBP and S/4HANA, "
         "Power BI, Python, and investment models for the cases that have to be paid for.")

    h1(doc, "Priorities and Approach")
    bullet(doc,
           "Harmonise OPCO planning practices, promote leading practices and reduce unnecessary "
           "local customisation. Benchmark OPCO process performance and process maturity first: "
           "one page per OPCO on forecast accuracy, cadence, documentation and data quality, "
           "built from planning data rather than opinion. The standard is then written from the "
           "practices that won the benchmark, trained in, and run through PDCA before it becomes "
           "group policy. Basis: standardised workflows that lifted delivery capacity in a "
           "14-person project operation, and one plan with written precedence rules that kept two "
           "parallel organisations running without a gap.")
    bullet(doc,
           "Define and maintain Group KPIs for forecast to plan: forecast accuracy and bias, "
           "plan adherence, inventory turns, service level, data accuracy. Every metric gets a "
           "definition sheet with formula, owner, source system and review day, then a Power BI "
           "dashboard per OPCO and one group view reviewed monthly. Evidence: KPI dashboards and "
           "automated reporting built in Python, monthly reporting to management and client "
           "across 37 concurrent CAPEX projects, and service contracts run on KPIs with full P&L "
           "responsibility.")
    bullet(doc,
           "Define S&OE planning horizons, inputs, outputs, decision rights, meeting cadence, "
           "KPIs and escalation routes. The charter is short enough to be used, and escalation "
           "runs on a ladder with thresholds and names so a slipping plan moves up while there is "
           "still time to act. Evidence: escalation in 24/7 operations with SCADA and high-voltage "
           "switchgear, daily boards and bottleneck reviews, and chairmanship of steering groups "
           "where several professions had to agree on one move.")
    bullet(doc,
           "Build and maintain end-to-end process documentation for Demand Planning, S&OP, S&OE, "
           "Supply and Production Planning and Inventory Planning, with governed interfaces to "
           "Sales, Production Execution and Procurement. The map is drawn once, in BPMN where the "
           "notation helps, with an owner and an approval gate on every interface, and it lives "
           "where the planners work. Grounded in: Standard Work and process documentation in Lean "
           "practice, and development standards for AI output that were used daily in a "
           "4-10 person department.")
    bullet(doc,
           "Define the standard use of approved planning hierarchies, forecasting methods, "
           "planning horizons, segmentation rules and planning parameters. The catalogue is "
           "versioned and change-controlled, with a method menu per segment and one approval path "
           "instead of local edits. Basis: forecast follow-up in service contracts, and data "
           "models built for customer integrations from requirements to handover.")
    bullet(doc,
           "Clarify accountability at the critical handovers: demand to supply, supply to "
           "production, planning to execution. Handovers become contracts with input list, "
           "output list, cut-off time and named owner, reviewed in the S&OE meeting when it "
           "breaks. Proof: written precedence rules between two parallel organisations, and "
           "formal handover documentation and quality assurance on installation projects.")
    bullet(doc,
           "Govern execution-relevant master data: product and process definitions, equipment, "
           "personnel qualifications and process segments. Owner and steward are split per "
           "domain, and data accuracy joins the group KPI set with its own review day. Proof: SAP "
           "used daily since 2017 for materials, prices and costing, plus data models and "
           "integration work delivered to the client's own operation.")
    bullet(doc,
           "Protect the end-to-end planning perspective throughout ERP solution design, testing "
           "and deployment: acceptance criteria before the design freeze, user acceptance testing "
           "traced to process steps, process validation and business readiness per OPCO. Built on: "
           "PRINCE2 certified, integrations taken from requirements through build and test to "
           "handover, and FAT/SAT with IQ/OQ/PQ under GMP with zero critical findings at "
           "handover.")
    bullet(doc,
           "Coach OPCOs to improve planning: they stay accountable for their results, you for the "
           "process. One-to-one with every planning leader in month one, situational leadership "
           "matched to the person, GROW for the conversation, and workshops with international "
           "groups where disagreement gets an owner and a date. Built on: leadership of 14, 25 and "
           "12 people across technicians, fitters and engineers, plus five electricians and three "
           "apprentices in daily coaching and MUS.")
    bullet(doc,
           "Facilitate practice sharing on the forecast-to-plan process through expert panels "
           "spanning demand planning, supply planning, S&OP, S&OE production and digital "
           "Integrated Business Planning. A quarterly panel with a shared backlog and a rotating "
           "chair turns one OPCO's result into another OPCO's starting point. From practice: "
           "cross-functional coordination of 25 specialists across engineering, procurement and "
           "construction, and practice sharing between two organisations run as one plan.")
    bullet(doc,
           "Explore and assess emerging technologies: advanced planning systems, "
           "machine-learning forecasting, scenario planning, AI-supported decision support. A use "
           "case passes a triage on value, effort and data readiness, then one pilot on stable "
           "data with an investment case in Python: NPV, IRR, sensitivity and Monte Carlo where "
           "the uncertainty deserves it. From practice: daily AI-assisted work with Claude Code and LLM "
           "APIs, and AI tools that lifted quoting and scheduling productivity by more than 40 "
           "percent.")
    bullet(doc,
           "Make sure process controls support service, cost, working capital and sustainability "
           "targets in the same monthly review, with a balanced scorecard so inventory turns do "
           "not win the argument alone. Evidence: full P&L responsibility in an electrical "
           "contracting business, and energy costs reduced 40 percent through a PDCA programme "
           "on 37 live projects.")

    h1(doc, "Experience")

    para(doc, "Data Power Consultant ApS · Copenhagen · CTO, AI department, and elautoriseret "
              "maskinmester (LV/MV/HV) responsible for electrical engineering and ventilation · "
              "2024 to present (concurrent)", bold=True, size=10.5, space_after=1)
    para(doc, "AI department and the electrical business of the company, run as one combined "
              "plan.", space_after=4)
    bullet(doc,
           "CTO of an AI department of 4-10 people: customer solutions taken from requirements "
           "and architecture through data model, integration and commissioning to handover, so "
           "the client's own operation could take over without us.")
    bullet(doc,
           "Customer solutions with LLM APIs and AI agents, from process mapping to a solution "
           "running in production, with measurement of whether it was actually used in the "
           "client's day-to-day.")
    bullet(doc,
           "AI-assisted software development as a fixed part of the department's process: code "
           "generation, review and test with shared standards for when AI output is accepted, so "
           "errors were caught before the client saw them.")
    bullet(doc,
           "AI coding for the design of technical systems and industrial components: "
           "calculation, dimensioning and design variants in AI-assisted workflows, validated by "
           "engineering judgement before anything reached the customer.")
    bullet(doc,
           "AI as a management tool: leadership reporting, decision papers, meeting summaries "
           "and KPI analysis produced with the same structure every time, so the decision basis "
           "was ready when the meeting started.")
    bullet(doc,
           "Matrix leadership of two parallel organisations with one plan and written rules on "
           "what takes precedence; the electrical business ran without interruption through the "
           "whole period.")
    bullet(doc,
           "The electrical package from the earlier company moved into Data Power: full P&L, "
           "piecework agreements and remeasurement, and daily leadership of five electricians and "
           "three apprentices with planning, 1:1s, MUS and structured training.")

    para(doc, "ELOHVAC ApS · Copenhagen · Owner, technical director and elautoriseret "
              "maskinmester · May 2023 to November 2026 (company closed)",
         bold=True, size=10.5, space_after=1)
    para(doc, "Own electrical, service and contracting business with full P&L.",
         space_after=4)
    bullet(doc,
           "Electrical work for commercial clients from first call to handed-over installation: "
           "panels, controls, troubleshooting and preventive maintenance on electrical, "
           "ventilation and climate systems.")
    bullet(doc,
           "Contract and project management: offers and calculation, planning, materials, "
           "subcontractors, quality assurance and handover documentation, with full P&L "
           "responsibility.")
    bullet(doc,
           "Piecework agreements and remeasurement: piece-rate letters, measurement of work "
           "performed, allocation to crews, and settlement of extra and reduced work together "
           "with the crew that did it.")
    bullet(doc,
           "People leadership of five electricians and three apprentices: daily planning, 1:1s "
           "and MUS, working-environment follow-up, structured training, and situational "
           "leadership on changing construction sites.")
    bullet(doc,
           "AI tools built in Python and Claude API for offer calculation, schedules, QA "
           "checklists and KPI dashboards, lifting quoting and scheduling productivity by more "
           "than 40 percent.")
    bullet(doc,
           "Safety and quality: LOTO, APV, risk assessment at site start-up, and zero critical "
           "deviations across the service contracts.")

    para(doc, "Novo Nordisk A/S · Kalundborg / Bagsværd · Senior commissioning engineer / "
              "project leader, electrical systems · November 2022 to July 2024",
         bold=True, size=10.5, space_after=1)
    para(doc, "Commissioning and project leadership on CAPEX projects in a GMP environment.",
         space_after=4)
    bullet(doc,
           "37 concurrent CAPEX projects of DKK 2-10 million each: progress, economy, risks and "
           "resources across engineering, procurement and construction.")
    bullet(doc,
           "Cross-functional leadership of 25 highly specialised employees across the project "
           "organisation.")
    bullet(doc,
           "FAT/SAT and IQ/OQ/PQ under GMP, FDA and EMA with zero critical findings at handover.")
    bullet(doc,
           "Electrical systems: panels and controls, UPS, emergency and panic lighting, ABA/ABV "
           "and PDS; fault analysis with A3, five whys and Ishikawa.")
    bullet(doc,
           "Energy costs reduced 40 percent through a PDCA programme; SAP ERP for economy, "
           "assets and costs; monthly reporting to management and client.")

    para(doc, "Ventek-Air · Copenhagen · Project and workshop manager · January 2022 to "
              "November 2022", bold=True, size=10.5, space_after=1)
    para(doc, "Concurrent installation projects with a 14-person site and workshop team.",
         space_after=4)
    bullet(doc,
           "11 concurrent projects of DKK 2-10 million from specification to formal handover, "
           "with daily leadership of a 14-person team and capacity and progress control.")
    bullet(doc,
           "Tendering and offers, subcontractors, agreements, safety documentation and handover "
           "packages.")
    bullet(doc,
           "Daily boards and bottleneck analysis; standardised workflows that marked a clear "
           "lift in delivery capacity.")

    para(doc, "Biofos (Lynetten) · Copenhagen · Maintenance and operations manager / "
              "workshop technician · August 2017 to January 2022",
         bold=True, size=10.5, space_after=1)
    para(doc, "24/7 critical operation of pumps, HVAC, high-voltage panels and SCADA at a "
              "wastewater plant.", space_after=4)
    bullet(doc,
           "Uptime, preventive maintenance and acute troubleshooting around the clock on "
           "electrical and mechanical plant.")
    bullet(doc,
           "5S, Standard Work and PDCA on workshop and warehouse; spare parts flow and stock "
           "control.")
    bullet(doc,
           "Shift operation with safety discipline: LOTO, risk assessment, APV and near-miss "
           "follow-up.")

    para(doc, "ARJ Engineering · Tehran · Electromechanical technician and production team "
              "leader · December 2003 to March 2010", bold=True, size=10.5, space_after=1)
    para(doc, "Machine workshop and product responsibility for electric motors and pumps.",
         space_after=4)
    bullet(doc,
           "Team leadership of 12 technicians, fitters and engineers: shift planning, material "
           "control and target follow-up.")
    bullet(doc,
           "Fault diagnosis and repair of industrial electrical and mechanical plant; root cause "
           "analysis and corrective actions.")
    bullet(doc,
           "Product responsibility for a production line of electric motors, pumps and submersible "
           "pumps across the product life cycle, including roadmap and business cases, "
           "development and launch, and price, margin and investment decisions.")

    h1(doc, "Education")
    bullet(doc, "Elautoriseret maskinmester (LV/MV/HV) electrical authorisation, Danish Safety "
                "Technology Authority (Sikkerhedsstyrelsen), May 2023.")
    bullet(doc, "B.Tech (EQF6), Technology Management and Mechanical Engineering, Copenhagen "
                "School of Marine Engineering & Technology Management, 2017-2022, GPA 7.6/12.")
    bullet(doc, "Electromechanical Engineering (EQF6), Electrical & Mechanical Plant Design, "
                "Tehran Technical University, January 1999 to December 2003.")
    bullet(doc, "HF (mathematics and physics), VUC, 2012-2017.")
    bullet(doc, "Refrigeration and Climate Systems (AMU), Mercantec, 2021.")
    bullet(doc, "STCW: A-III/1, VI/6, VI/5, VI/6-1, V/1-1, V/1-2, Danish Maritime Authority, "
                "2021-2023.")
    bullet(doc, "PRINCE2 certified project manager (AXELOS/PeopleCert).")

    h1(doc, "Skills")
    bullet(doc, "Planning and process: S&OP, S&OE, demand planning, supply and production "
                "planning, inventory and replenishment planning, forecast accuracy and bias, "
                "plan adherence, process governance, process maturity benchmarking, BPMN, "
                "standardised process rollouts across sites and countries.")
    bullet(doc, "Systems and analytics: SAP IBP, SAP S/4HANA, SAP ERP, Power BI, Excel and "
                "Power Query, Python, machine-learning forecasting, advanced planning systems.")
    bullet(doc, "AI: Claude Code, Claude API, LLM APIs and AI agents, AI-assisted development "
                "standards, AI in management reporting.")
    bullet(doc, "Methods: PRINCE2 (certified), Lean, Six Sigma, DMAIC, PDCA, A3, VSM, 5S, "
                "Standard Work, Kaizen, SMED, TPM, five whys, Ishikawa, FMEA.")
    bullet(doc, "Leadership: Situational Leadership (SLII), OKR, RACI, Balanced Scorecard, "
                "Kotter, Tuckman, SWOT, DISC, GROW, SBI, 1:1 and MUS, steering-group "
                "facilitation, workshops with international groups, matrix leadership, 30-60-90 "
                "plans.")
    bullet(doc, "Finance and risk: financial modelling, DCF, NPV and IRR, sensitivity and "
                "scenario analysis, Monte Carlo simulation, investment cases.")
    bullet(doc, "Languages: Danish (native), English (professional working proficiency), "
                "Persian (native).")


# ----------------------------------------------------------------- main ----
def main():
    doc = Document()
    configure(doc)

    props = doc.core_properties
    props.title = "Shahram Ajloo - ROCKWOOL Process Owner, Forecast to Plan (R0037206)"
    props.author = "Shahram Ajloo"
    props.subject = "Cover letter and CV, English"
    props.language = "en-GB"

    letter(doc)
    doc.add_page_break()
    cv(doc)

    # Ingen stillingslinje må stå alene nederst på en side:
    # hold stillingslinje -> ledeskrift -> første bullet sammen.
    paras = doc.paragraphs
    for i, pg in enumerate(paras):
        if (pg.style.name == "Normal" and pg.runs and pg.runs[0].bold
                and "\u00b7" in pg.text and i + 1 < len(paras)):
            pg.paragraph_format.keep_with_next = True
            nxt = paras[i + 1]
            if nxt.style.name == "Normal":
                nxt.paragraph_format.keep_with_next = True

    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
