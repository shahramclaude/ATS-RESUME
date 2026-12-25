#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Novo_DPME_SeniorPM_Operations.py
Novo Nordisk — Senior Project Manager, Operations · Drug Product Manufacturing Excellence, Lyngby.
English document.

Stilvalg (kørt gennem style_guard):
  register : Produktionsgulvet
  åbning   : AD (opgavens ur: seks til tolv måneder, og dommen falder bagefter)
  struktur : Diagnosis, implementation, measurable results (+ de første 90 dage)

Leverance pr. brugerens spec: ÉN docx, én kolonne, ingen tabeller, Calibri 10,5 pt,
navn 17 pt fed, rigtige overskriftsstile, List Bullet, 2 cm margener, hårdt sideskift.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Novo_DPME_SeniorPM_Operations.docx")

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


# --------------------------------------------------------------- letter ----
def letter(doc):
    name_block(doc)

    para(doc, "25 December 2026", space_after=8)
    for line in ("Novo Nordisk A/S",
                 "Drug Product Manufacturing Excellence",
                 "Lyngby, Denmark"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Hiring Manager,", space_after=8)

    para(doc,
         "An assignment in Drug Product Manufacturing Excellence runs for six to twelve months, "
         "and the verdict arrives afterwards, when the line keeps running without the team on "
         "site. This suits the way I work. Analysis is the part I can start on day one. The "
         "difficult part is making an improvement hold once the people who own the shift take it "
         "over, and that is where I would put my attention. That is also how you turn complex "
         "manufacturing challenges into measurable operational improvements, and it rarely "
         "happens from a site office.")

    para(doc,
         "Novo Nordisk has spent several years building capacity. The third-quarter numbers from "
         "4 November describe what comes after the building. Installed capacity at the API sites now "
         "stands at more than three times original design, capital expenditure as a share of "
         "sales is set to fall towards the industry average by 2030, and 4.1 billion kroner of "
         "that quarter's 8.7 billion kroner in impairments was booked against right-sizing the "
         "manufacturing network. New lines have to reach target performance while older lines "
         "have to justify the floor space they occupy.")

    para(doc,
         "The market side adds a clock. From 1 January 2027 the US wholesale price of Wegovy "
         "falls by about half and Ozempic by about a third, CagriSema is expected in the United "
         "States in early 2027, and the company has moved from roughly 78,400 employees to about "
         "67,000 since the autumn of 2025. A point of OEE and a month off a ramp-up are worth "
         "more now than they were two years ago. Moving that arithmetic is what an internal "
         "operations and manufacturing consulting team is for.")

    para(doc,
         "Your posting describes one assignment at a time, with meaningful ownership inside it "
         "and colleagues drawn from operations consulting, management consulting, Novo manufacturing, automotive, "
         "aerospace and FMCG. The approach you describe, combining data-driven problem-solving with "
         "hands-on implementation, is the only one I have seen work on a production floor. I have "
         "worked from inside a Novo plant and from the supplier side "
         "of several, and both ended in the same place: a handover, and a shift team that either "
         "keeps the gain or loses it.")

    h2(doc, "Six to twelve months is the whole advantage")
    para(doc,
         "Time on site is the asset a dedicated team has and a PMO does not. Teams are "
         "substantially dedicated to one assignment, which is what makes it possible to get close "
         "to production in the way the posting describes. My first two weeks "
         "would go to the floor rather than to the meeting calendar: follow the shift pattern, "
         "watch the changeover, ask the operators where the hours go, and read the last six "
         "months of stoppage records in the evening. Nothing gets recommended before that. "
         "Operators will name the bottleneck in the first week if the person asking stays long "
         "enough to hear the answer twice.")

    para(doc,
         "The diagnosis then gets written down as one page with a number in it: which loss, "
         "measured how, worth what, owned by whom. The one page becomes the contract for the rest of the "
         "assignment. A team that cannot state the gap in one page will spend six months "
         "producing slides about it, and the site will keep its own version of the truth. Teams "
         "in this unit are judged on taking ownership and delivering tangible outcomes, and the "
         "one page is where the ownership becomes visible.")

    para(doc,
         "The posting asks for practical judgement, resilience and persistence, and an assignment "
         "of this length is where those are actually tested: month four, when the easy gains are "
         "banked and the harder changes still need the line to cooperate.")

    h2(doc, "Diagnosis starts where the line runs")
    para(doc,
         "Performance data from a site is usually kept in three places: the MES or SCADA history, "
         "the shift book, and the memory of the line responsible. I read all three before "
         "building anything, then turn them into a loss tree with a value per branch, so the site "
         "leadership can see which loss is worth a project and which is worth a conversation. "
         "The task at that point is to turn complex findings into clear actions, which usually "
         "means leaving two thirds of the analysis out of the room. "
         "Capacity models I build myself, in Excel or Python, with throughput, buffers, changeover "
         "and downtime in the same model and scenarios the site can argue with. A model nobody "
         "challenges is a model nobody uses.")

    para(doc,
         "Quantitative and qualitative problem-solving belong in the same week here, because a "
         "loss that looks small in the data can be the one that hurts the operator most. The "
         "output is a ranked list of improvement opportunities, each with a value, an owner and a "
         "measure that survives the next shift handover.")

    para(doc,
         "Process maps come next, drawn with the people who run the process rather than about "
         "them. On a wastewater plant under 24/7 operation I learned to read an installation as "
         "one system: pumps, HVAC, high-voltage switchgear, SCADA and the people on watch. When "
         "a loss appeared there, it appeared at 03:00 in the shift log, not in the monthly report. "
         "The same is true on a filling line, and the method travels.")

    h2(doc, "Readiness has a date nobody can move")
    para(doc,
         "Complex transformation projects in a network this size stand or fall on readiness work. "
         "Operational readiness is the part of a ramp-up that is settled before the line produces "
         "anything. "
         "At Novo Nordisk I worked as senior commissioning engineer and project leader on "
         "electrical systems between 2022 and 2024, with FAT and SAT, IQ, OQ and PQ under GMP, "
         "FDA and EMA requirements, and zero critical findings at handover. The work "
         "teaches sequence: qualified equipment, trained operators, signed procedures, spare "
         "parts on the shelf, an escalation route with names on it. Miss any one of them and the "
         "line is technically ready and operationally not.")

    para(doc,
         "In an assignment I would treat readiness as a checklist with an owner and a date per "
         "line: training hours per operator, standard work signed off by the shift leader, "
         "first-line maintenance in place, deviation route tested before production starts. "
         "Ramp-up curves are then followed weekly on the way towards stable target performance, "
         "and the gap per week is attributed rather than averaged away. A ramp-up that is tracked monthly cannot "
         "be corrected at all.")

    h2(doc, "The loss shows up in the shift book")
    para(doc,
         "Hands-on work is where I am comfortable, and I say that with the shop floor in mind "
         "rather than the site office. Five years of 24/7 operations at Biofos Lynetten meant "
         "pumps, valves, HVAC and switchgear in a plant that could not stop, with LOTO, risk "
         "assessment and near-miss reporting as daily practice. Losses there were not theoretical. "
         "They were a wet floor, a stopped press, a contractor waiting for a permit.")

    para(doc,
         "The background shapes how I run an improvement week. Safety first, because an "
         "improvement that injures someone is a loss with a longer tail. Then the small stops: "
         "micro-stoppages, waiting time, changeover overruns, rework. On a fourteen-person "
         "project team I introduced daily board meetings and bottleneck analysis, and delivery "
         "capacity rose with the same people. The mechanism was visibility: the waiting became "
         "waiting became visible and got removed.")

    h2(doc, "A roadmap that survives a normal Tuesday")
    para(doc,
         "Improvement scenarios are worth little until they are ranked by payback, risk and the "
         "capability of the site that has to run them. My ranking sheet has four columns: effect "
         "on the constraint, cost of implementation, risk to quality and compliance, and who owns "
         "it after the team leaves. The top three go into a roadmap with a milestone per month, "
         "and the roadmap is reviewed in a standing weekly meeting with the line, quality and "
         "engineering present. A roadmap is where recommendations become lasting results, or "
         "where they become a slide the next team inherits.")

    para(doc,
         "Roadmaps fail for reasons that are rarely technical. A shift leader was not asked, a "
         "quality approval arrived late, a change management step was skipped because the date "
         "mattered more. Performance improvement that survives a normal week is built by planning "
         "those three things as work, with dates, instead of assuming they follow from the "
         "analysis.")

    para(doc,
         "Execution is where improvement programmes usually thin out. A3 problem statements, "
         "PDCA cycles and an escalation ladder with thresholds keep it alive: anything that "
         "slipped two weeks moves up a level automatically, with a name attached. At Novo a PDCA "
         "programme on energy reduced energy costs by 40 percent across the site area I worked "
         "in, and the discipline behind that result was a weekly review of deviations rather than "
         "a clever idea.")

    h2(doc, "The gain stays with the line")
    para(doc,
         "Every assignment ends, and the improvement has to be able to continue without the team. "
         "In my own company we delivered industrial and technical solutions to business customers "
         "and closed each one with documentation and a handover, so the customer's own operation "
         "could run it without us. Nothing was finished until that handover was accepted. The same "
         "principle applies here: standard work written with the shift, the KPI on the board, the "
         "review in the site's own calendar, and a named owner per element of the change.")

    para(doc,
         "The work to embed sustainable changes is mostly administrative, and that is exactly why it "
         "gets skipped when the deadline moves. Operational improvement that lasts is a "
         "management problem before it is a technical "
         "one, and continuous improvement in a shift team runs on a few visible routines rather "
         "than on enthusiasm. Sustainable changes need a metric, a review rhythm and an owner, "
         "and the site already has all three if the team uses them.")

    para(doc,
         "Embedding also means accepting that some of the gain will erode. A buffer gets used, a "
         "checklist gets shortened, a new product arrives. What survives is the feedback loop: "
         "the metric, the review rhythm and the person accountable for it. I would rather hand "
         "over a modest improvement that holds than an impressive one that needs me back in six "
         "months to explain it. An assignment that translates into operational outcomes leaves a "
         "number that is better than the one measured on day one.")

    h2(doc, "Four functions and one plan")
    para(doc,
         "Project teams in this unit run across manufacturing, engineering, quality, supply chain "
         "and site leadership, and complex cross-functional initiatives are decided by the "
         "quality of the plan underneath them. At Novo Nordisk I "
         "led 25 highly specialised colleagues across engineering, procurement and site "
         "organisations on 37 concurrent CAPEX projects of DKK 2 to 10 million each. The lesson "
         "was early alignment on the constraint: one number per function, one RACI per deliverable, "
         "and disagreements resolved on data rather than seniority.")

    para(doc,
         "Matrix leadership is where that gets tested. In 2024 and 2025 I ran two parallel "
         "organisations with shared people, shared deadlines and one combined plan, with written "
         "rules about what takes precedence when they collide. Neither organisation stopped for "
         "the other. On a project team the equivalent is a team charter with decision rights and a "
         "conflict route, agreed in week one rather than invented during the first disagreement.")

    h2(doc, "The conversation with senior stakeholders")
    para(doc,
         "Stakeholder management at this level is a discipline of formats and dates. The posting "
         "asks for someone who can communicate strategic recommendations, risks and outcomes to "
         "senior stakeholders, and in practice that is one page on a fixed day. Site "
         "leadership and assignment owners need three things in the same message: what "
         "changed, what it is worth, and what decision is needed now. I write that as a one-page "
         "brief with a risk register behind it, and I bring it on a fixed day so it does not "
         "depend on things going wrong to be discussed. Monthly reporting to management and client "
         "across 37 projects taught me how much of a project's fate is decided in that half hour.")

    para(doc,
         "PRINCE2 is my project management certification, and I use its stage gates for the "
         "decisions rather than for the paperwork. Each gate asks one question: is the evidence "
         "for the next phase strong enough to spend the next phase's money and the site's "
         "attention on it. When the answer is no, the honest output is a stop, and a stop that "
         "comes early is a result a senior stakeholder can use.")

    h2(doc, "Two years in Kalundborg")
    para(doc,
         "My Novo Nordisk years were spent in pharmaceutical manufacturing, on the API and drug "
         "substance side, on electrical systems, utilities and commissioning at Kalundborg and "
         "Bagsværd rather than on a drug product filling line. The distinction matters "
         "and I will not blur it. What I bring from there is the grammar of a Novo site: how a "
         "deviation is written, what quality will ask before an approval, how a supplier's "
         "documentation is reviewed, and why a qualified line and a stable line are two different "
         "states. The gap between those two states is exactly what this unit is asked to close.")

    para(doc,
         "GMP and validation experience is listed as advantageous rather than essential in the "
         "posting. I have it from the inside of a regulated plant, from FAT and SAT through IQ, "
         "OQ and PQ, and from the audits that follow. I also have the industrial side: production "
         "responsibility for a line of electric motors and pumps at ARJ Engineering, in a workshop "
         "with twelve technicians, where the product, the delivery and the margin sat in the same "
         "room.")

    h2(doc, "The first ninety days on the assignment")
    bullet(doc,
           "First 30 days: two weeks on the floor across shifts, the loss tree built from MES or "
           "SCADA history and the shift book, a stakeholder map across manufacturing, engineering, "
           "quality and supply chain, and one page agreed with site leadership stating the gap, "
           "the measure and the target.")
    bullet(doc,
           "By day 60: a capacity model and process maps for the constrained area, improvement "
           "scenarios ranked by effect, cost, risk and ownership, a pilot running on the largest "
           "loss, the validation and quality constraints mapped with QA, and the weekly review "
           "meeting standing with a fixed agenda.")
    bullet(doc,
           "By day 90: a roadmap signed with owners and dates, the first measured results against "
           "the baseline, standard work drafted with the shift leaders, a handover plan for every "
           "element of the change, and a status report the assignment owner can take further "
           "without translation.")

    para(doc,
         "What you would get is a hands-on, resilient and results-oriented approach, and a "
         "willingness to work on the shop floor that comes from having done the work rather than "
         "having observed it. The posting puts it as \"We value curiosity, clear thinking and "
         "collaboration\", and the room to contribute ideas and grow is part of why this role "
         "appeals to me. That is the version of this job I would do well in.")

    para(doc,
         "Practical matters are settled. I am based in Måløv, roughly twenty minutes from Lyngby, "
         "and travel of up to 50 percent globally is fine, including longer stays around a start-up "
         "or a ramp-up. English is my working language and has been since 2017 in international "
         "projects. I would welcome a conversation about which assignment comes first.")

    para(doc, "Yours sincerely,", space_after=18)
    p = doc.add_paragraph()
    r = p.add_run("Shahram Ajloo")
    r.bold = True


# ------------------------------------------------------------------- cv ----
def cv(doc):
    name_block(doc, CONTACT_CV)

    h1(doc, "Profile")
    para(doc,
         "Operations and project leader with 20+ years in manufacturing, regulated production and "
         "technical operations, strongest where a site has to move from a qualified line to a "
         "stable one. I work from the shop floor outwards: measure the loss, build the capacity "
         "model, rank the scenarios, and drive the chosen ones into standard work that the shift "
         "keeps after the project ends. Behind the method sits practical Lean and Six Sigma work, "
         "PRINCE2 certification, GMP and validation experience from Novo Nordisk, and more than 20 "
         "years of independent project management from specification to formal handover, plus the "
         "habit of "
         "leading specialists across functions without owning their reporting lines.")

    h1(doc, "Priorities and Approach")
    bullet(doc,
           "Operational readiness and ramp-up of new production lines. Readiness treated as a "
           "checklist with an owner and a date per line: qualified equipment, trained operators, "
           "signed procedures, spare parts, an escalation route with names. Ramp-up followed "
           "weekly against target performance, with the gap per week attributed instead of "
           "averaged. Basis: FAT and SAT, IQ, OQ and PQ under GMP, FDA and EMA requirements at Novo "
           "Nordisk, with zero critical findings at handover.")
    bullet(doc,
           "Diagnosis from performance data and from the floor. Loss tree with a value per branch, "
           "built from MES or SCADA history, the shift book and the line responsible. Bottlenecks, "
           "micro-stoppages, waiting time, changeover overruns and rework quantified before any "
           "improvement is proposed, and the gap stated in one page with a number in it. Repeated "
           "across manufacturing sites and production areas, from a machine workshop to a regulated "
           "plant.")
    bullet(doc,
           "Capacity models, process maps and improvement scenarios. Capacity modelled in Excel or "
           "Python with throughput, buffers, changeover and downtime in the same model, plus "
           "scenarios the site can challenge. Process maps drawn with the people who run the "
           "process. Scenarios ranked by effect on the constraint, cost, risk to quality and "
           "compliance, and the owner after handover.")
    bullet(doc,
           "Analysis turned into implementation roadmaps. A3 problem statements, milestones per "
           "month, a standing weekly review with the line, quality and engineering present, and an "
           "escalation ladder that moves anything two weeks behind up a level automatically. "
           "Basis: a PDCA programme on energy that reduced energy costs by 40 percent in the Novo "
           "site area I worked in, and standardised workflows that lifted delivery capacity with "
           "an unchanged fourteen-person project team.")
    bullet(doc,
           "Changes embedded so they hold after the team leaves. Standard work written with the "
           "shift leaders, the KPI on the board, the review in the site's own calendar, and a "
           "named owner per element. In my own company every customer delivery closed with "
           "documentation and a handover, so the customer's operation could run the solution "
           "without us.")
    bullet(doc,
           "Project teams across manufacturing, engineering, quality, supply chain and site "
           "leadership. One number per function and one RACI per deliverable, agreed in week one. "
           "Evidence: 25 highly specialised colleagues led across engineering, procurement and "
           "site organisations on 37 concurrent CAPEX projects of DKK 2 to 10 million each.")
    bullet(doc,
           "Indirect and matrix leadership without formal authority. Two parallel organisations run "
           "in 2024 and 2025 on one combined plan, with written rules on what takes precedence, "
           "and neither stopped for the other. Situational leadership, one-to-one coaching, MUS "
           "and a conflict route used early rather than late.")
    bullet(doc,
           "Senior stakeholder communication. A one-page brief on a fixed day: what changed, what "
           "it is worth, and which decision is needed now, with the risk register behind it. "
           "Monthly reporting to management and client across 37 projects, and stage gates used "
           "for decisions rather than for paperwork.")
    bullet(doc,
           "Quality and compliance as design constraints. Deviation routes tested before "
           "production starts, validation constraints mapped with QA in the first sixty days, and "
           "documentation reviewed at supplier level so a qualified line does not arrive "
           "operationally empty.")
    bullet(doc,
           "Data and measurement discipline. Python, Power BI, Power Query and advanced Excel in "
           "daily use, KPI dashboards built from the source system rather than from a spreadsheet "
           "someone maintains by hand, and investment models with NPV, IRR, sensitivity and "
           "scenario analysis for the cases that need funding.")
    bullet(doc,
           "Lean and Six Sigma in practice. DMAIC, 5S, PDCA, value stream mapping, A3, Kaizen, "
           "standard work, SMED, TPM, 5xWhy, Ishikawa and FMEA worked with in operations. Formal "
           "certification is not held, so there is no Black Belt on paper; the method is the part "
           "I use.")
    bullet(doc,
           "One assignment at a time, with travel. Assignments of six to twelve months followed "
           "from diagnosis through implementation and measurable results, with up to 50 percent "
           "global travel including longer stays around a start-up.")

    h1(doc, "Experience")

    para(doc, "Data Power Consultant ApS · Copenhagen · CTO, AI department, and authorised marine "
              "engineer (LV/MV/HV) responsible for electrical engineering and ventilation", bold=True, space_after=2)
    para(doc, "2024 - present · full P&L responsibility, 4-10 specialists", space_after=3)
    bullet(doc,
           "Industrial and technical applications delivered for business customers: requirement "
           "analysis, architecture, data model, integration with the customer's own systems, "
           "commissioning, and a handover the customer's operation could run without us.")
    bullet(doc,
           "Matrix leadership of two parallel organisations with shared people and shared "
           "deadlines, steered by one combined plan and written precedence rules.")
    bullet(doc,
           "Management reporting, decision briefs and KPI analysis built as fixed formats, so the "
           "decision basis was on the table when the meeting started.")

    para(doc, "ELOHVAC ApS · Copenhagen · Owner and technical director, authorised marine engineer "
              "(LV/MV/HV)",
         bold=True, space_after=2)
    para(doc, "May 2023 - November 2026 · full P&L responsibility, 5 electricians and 3 "
              "apprentices", space_after=3)
    bullet(doc,
           "Electrical, ventilation and climate installations for business customers, from acute "
           "call-out to handed-over installation: tendering, planning, materials, subcontractors, "
           "quality assurance and handover documentation.")
    bullet(doc,
           "Standard work, checklists and KPI dashboards built with Python and AI tooling, with a "
           "measured productivity gain above 40 percent on quoting, scheduling and quality checks.")
    bullet(doc,
           "Site safety and quality: LOTO, risk assessment and permit discipline at every site "
           "start, with zero critical deviations across the service agreements.")

    para(doc, "Novo Nordisk A/S · Kalundborg and Bagsværd · Senior commissioning engineer and "
              "project leader, electrical systems", bold=True, space_after=2)
    para(doc, "November 2022 - July 2024 · 37 concurrent CAPEX projects, DKK 2-10 million each",
         space_after=3)
    bullet(doc,
           "Commissioning and qualification of electrical systems and utilities: FAT and SAT, IQ, "
           "OQ and PQ under GMP, FDA and EMA requirements, with zero critical findings at "
           "handover.")
    bullet(doc,
           "Team leadership of 25 highly specialised colleagues across engineering, procurement "
           "and site organisations, with progress, economy, risk and resources on one plan.")
    bullet(doc,
           "PDCA programme on energy that reduced energy costs by 40 percent in the site area, and "
           "monthly reporting to management and client in SAP.")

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
           "Critical electrical and mechanical operations: pumps, HVAC, high-voltage switchgear "
           "and SCADA, with uptime, preventive maintenance and acute fault-finding around the "
           "clock.")
    bullet(doc,
           "5S, standard work and PDCA on workshop and stores, spare-parts flow and inventory "
           "discipline, and shift operations with LOTO, risk assessment and near-miss reporting.")

    para(doc, "ARJ Engineering · Tehran · Electromechanical technician and production team leader",
         bold=True, space_after=2)
    para(doc, "December 2003 - March 2010 · 12 technicians, fitters and engineers", space_after=3)
    bullet(doc,
           "Production responsibility for a line of electric motors, pumps and submersible pumps, "
           "including product and portfolio ownership across the life cycle and the price, margin "
           "and investment decisions that followed it.")
    bullet(doc,
           "Shift planning, materials management and target steering in a machine workshop, with "
           "root cause analysis and corrective actions on industrial electrical and mechanical "
           "installations.")

    h1(doc, "Education")
    para(doc, "B.Tech degree (EQF6), Technology Management and Mechanical Engineering · Copenhagen School "
              "of Marine Engineering & Technology Management · 2017-2022 · GPA 7.6/12", space_after=3)
    para(doc, "Electromechanical Engineering degree (EQF6), Electrical and Mechanical Plant Design · "
              "Tehran Technical University · 1999-2003", space_after=3)
    para(doc, "Authorised marine engineer (elautoriseret maskinmester), LV/MV/HV · Danish Safety "
              "Technology Authority · May 2023",
         space_after=3)
    para(doc, "PRINCE2, certified project manager · AXELOS/PeopleCert", space_after=3)
    para(doc, "STCW, engine room watchkeeping (A-III/1) and designated security duties · Danish "
              "Maritime Authority · 2021-2023", space_after=3)
    para(doc, "Refrigeration and climate systems (AMU) · Mercantec · 2021", space_after=3)
    para(doc, "HF, mathematics and physics · VUC · 2012-2017", space_after=3)

    h1(doc, "Skills")
    para(doc, "Lean and operational excellence: Six Sigma practice, DMAIC, PDCA, 5S, value stream "
              "mapping, A3, Kaizen, standard work, SMED, TPM, 5xWhy, Ishikawa, FMEA, root cause "
              "analysis, OEE, KPI design, Gemba, visual management, tiered board meetings.")
    para(doc, "Project and programme: PRINCE2, stage gates, RACI, stakeholder analysis, risk "
              "register, 30-60-90 day plans, CAPEX portfolios, contract basis, subcontractor "
              "management, P&L responsibility.")
    para(doc, "Regulated production: GMP, FDA and EMA requirements, FAT and SAT, IQ, OQ and PQ, "
              "deviation handling, CAPA, change control, documentation and handover packages.")
    para(doc, "Analysis and modelling: Python, Power BI, Power Query, advanced Excel, Monte Carlo "
              "simulation, capacity and investment models (NPV, IRR, sensitivity, scenarios), "
              "automated reporting.")
    para(doc, "Systems: SAP ERP in daily use, CMMS, SCADA and BMS/CTS, Microsoft Project, "
              "Microsoft Dynamics 365 F&O.")
    para(doc, "Leadership: situational leadership (SLII), one-to-one coaching, MUS, GROW, SBI, "
              "matrix and indirect leadership, team charters, escalation ladders, conflict "
              "handling.")
    para(doc, "Languages: Danish (native), English (professional working proficiency), Persian "
              "(native).")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    doc.add_page_break()
    cv(doc)

    # Ingen overskrift eller stillingslinje må stå alene nederst på en side.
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
    core.title = "Application: Senior Project Manager, Operations - Novo Nordisk"
    core.author = "Shahram Ajloo"
    core.subject = "Cover letter and CV"
    core.keywords = ("operational excellence, operational readiness, ramp-up, manufacturing, "
                     "Lean, GMP, project management")
    core.language = "en-GB"

    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
