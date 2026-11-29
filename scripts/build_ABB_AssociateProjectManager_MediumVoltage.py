# -*- coding: utf-8 -*-
"""ABB · Associate Project Manager, Medium Voltage Products (JR00053272), Middelfart.

ENGLISH DOCUMENT. The posting is in English; nothing in this file may be Danish
except proper nouns. The culture phrases from the posting are English and are
quoted verbatim, so a Danish body text would produce a half-Danish document.
That mistake was made once and is not repeated: one language per document.

Frist 10.12.2026. Kontakt: Product Marketing Director Morten Hellesøe, +45 40 27 83 87.

SAMME-FIRMA (tredje ABB-ansøgning i serien): intet genbruges fra Produktchef v2 (#458)
eller Project Manager Automation Service (07.11.2026). Ny åbning, nyt register, ny struktur.

Stil dette byg (style_guard.py mod #459, 3/3):
  register  "Small projects fall on the details"
  åbning    DI (Monday's task only becomes a project when somebody watches the date)
  struktur  "Monday, milestone, month-end" (week -> milestone -> money -> close)

Brugerbekræftelser hentet fra kanon (ingen nye spørgsmål, alt står allerede):
  MV/HV: kabler, transformere, koblingsanlæg, beskyttelsesrelæer, RTU/SCADA (DIS/CREADIS 04.11.2026)
  MV/HV-stationer: design af hele eller dele (samme kilde), generelt beskrevet
  Projektledelse og entreprisestyring: mindst tre år (04.11.2026)

Skrevet som gap: MV-produkter som produktkategori hos ABB, Middelfart-basen (ingen
bekræftelse af flytning til Fyn i kanon - kun Skærbæk-pendling og Fredericia-ansøgningen).
"""

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_ABB_AssociateProjectManager_MediumVoltage.docx")
KRAV = os.path.join(ROOT, "jd", "ABB_AssociateProjectManager_MediumVoltage_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "ABB_AssociateProjectManager_MediumVoltage_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "ABB_AssociateProjectManager_MediumVoltage_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv, Denmark · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark"
BANNER_LETTER = "Associate Project Manager, Medium Voltage Products · ABB, Middelfart"
BANNER_RESUME = "Project delivery, medium voltage and commercial responsibility in Danish electrification"

KRAV_LINES = [
    "A relevant technical or commercial education combined with an interest in project management and project execution.",
    "Some experience with project management, project coordination or similar work. We also welcome candidates who are still building their project management experience.",
    "Ability to plan and coordinate activities and follow them through together with colleagues, customers and suppliers.",
    "An understanding of basic project economics, schedules and risk management, or an interest in developing these skills.",
    "Comfortable communicating with different stakeholders and keeping relevant people informed when priorities, deadlines or project conditions change.",
    "Comfortable working in English.",
    "Plan, coordinate and follow up on projects, ensuring activities and milestones progress according to the agreed scope and schedule.",
    "Act as a key contact for customers and coordinate across internal teams, suppliers and other project stakeholders.",
    "Monitor project financials, including costs, invoicing, cash flow and resource utilization.",
    "Identify and follow up on project risks, opportunities and changes, escalating when needed and taking corrective action together with the relevant stakeholders.",
    "Coordinate procurement of services, materials and equipment and support dialogue with suppliers throughout project execution.",
    "Maintain project schedules, track progress and promptly address potential delays that could affect on-time delivery.",
    "Ensure required project documentation, contractual obligations, quality requirements and HSE standards are followed.",
    "Support project acceptance and close-out and capture relevant lessons learned for future projects.",
]

KULTUR_PHRASES = [
    "take responsibility for smaller projects from planning through delivery and close-out",
    "keep projects moving according to scope, schedule, quality and financial targets",
    "Collaboration and team spirit are key words for us",
    "we prioritize a good working environment highly",
    "continuously invest in the education and development of you and your colleagues",
    "an organization that emphasizes employee well-being",
    "the possibility of working from home a few days a week",
    "we welcome candidates who are still building their project management experience",
]

WORDS_LIST = [
    "project management", "project manager", "associate project manager", "project coordination",
    "projects", "milestones", "schedule", "scope", "delivery", "close-out",
    "project economics", "financials", "invoicing", "cash flow", "resource utilization",
    "risks", "risk management", "changes", "escalation", "corrective action",
    "procurement", "suppliers", "subcontractors", "contract", "contractual obligations",
    "quality requirements", "HSE", "documentation", "lessons learned",
    "customers", "stakeholders", "sales", "engineering", "operations", "medium voltage",
    "MV", "cables", "switchgear", "transformers", "protection relays",
    "RTU", "SCADA", "electrical", "electrical master craftsman", "PRINCE2",
    "P&L", "CAPEX", "A3", "PDCA", "RACI", "SAP", "English", "Danish",
    "Middelfart", "ABB", "Lean", "FAT/SAT", "IQ/OQ/PQ", "handover",
]

ROWS = [
    ("A relevant technical or commercial education combined with an interest in project management and project execution.",
     "B.Tech (EQF6) in technology management and mechanical engineering, 2017 to 2022, plus EQF6 in electrical and mechanical engineering design, 2000 to 2003, and a Danish electrical authorisation LV/MV/HV from May 2023. The commercial half is not a course: eight years of responsibility for tender, calculation, pricing and margin."),

    ("Some experience with project management, project coordination or similar work. We also welcome candidates who are still building their project management experience.",
     "Managing projects is not something I am starting to build. I have held named project lead roles since 2022: 11 concurrent construction projects at Ventek-Air with a 14-person team, and 37 concurrent CAPEX projects at Novo Nordisk. Before that it was project delivery inside a technical lead role, and a workshop team of twelve. PRINCE2 is certified and the method is used in practice. I am not applying to learn how to lead projects; I am applying to lead ABB projects, where the customer, the product and the requirements are new to me."),

    ("Ability to plan and coordinate activities and follow them through together with colleagues, customers and suppliers.",
     "A plan is only a document until somebody follows it up, and project coordination is the name of that work. I have run weekly board meetings, daily progress on 11 parallel projects, coordination of 25 specialists across engineering, procurement and construction, and subcontractors with their own schedule and their own incentive. Follow-up means a name, a date and a consequence."),

    ("An understanding of basic project economics, schedules and risk management, or an interest in developing these skills.",
     "The economics of a project is the part I have been responsible for, not the part I have watched: full P&L, tender and calculation, margin, piecework measurement, invoicing and cash flow in my own company with five electricians and three apprentices on the payroll, and SAP ERP for cost and finance on 37 CAPEX projects at Novo Nordisk. Risk was handled with a site-start risk assessment and a written safe-job analysis before work began."),

    ("Comfortable communicating with different stakeholders and keeping relevant people informed when priorities, deadlines or project conditions change.",
     "When a date moves, the customer should hear it from me before hearing it from their own organisation. It has meant weekly written status on 11 and 37 concurrent projects, a decision log with a name and a date, and change orders written before the work continued. Stakeholder maps and RACI are working tools, not meeting entertainment, and the meeting with 25 specialists at Novo Nordisk had an agenda and a written decision before it ended."),

    ("Comfortable working in English.",
     "English is the working language in international projects since 2017: reports, decision papers, technical documentation and meetings with suppliers outside Denmark. Written and spoken. Danish is my native language and is used with Danish customers and suppliers."),

    ("Plan, coordinate and follow up on projects, ensuring activities and milestones progress according to the agreed scope and schedule.",
     "The rhythm is the same whatever the size of the project: Monday's task, the week's milestone, the month's reconciliation. At Ventek-Air that meant 11 projects in parallel with a separate handover date each, and at Novo Nordisk 37 CAPEX projects where progress, economy and resources were followed on the same board."),

    ("Act as a key contact for customers and coordinate across internal teams, suppliers and other project stakeholders.",
     "The customer had one entrance and it was me, both in contract work and in technical sales. Internally that meant coordination between engineering, procurement and operations, and externally subcontractors and wholesalers who each needed a clear statement of what applies now. One voice, written down, on the same day."),

    ("Monitor project financials, including costs, invoicing, cash flow and resource utilization.",
     "Invoicing against the agreed milestones, cost tracked against the calculation, and resource utilization compared with the planned staffing so an overstaffed week was visible before it became expensive. In my own company it was the whole chain from tender to the last invoice, and the result was visible every month rather than at year end. At Novo Nordisk it was reported in SAP ERP and reviewed with management and the client."),

    ("Identify and follow up on project risks, opportunities and changes, escalating when needed and taking corrective action together with the relevant stakeholders.",
     "Risk management starts at site start, where risks were written down with the people who would do the work, because they see them first. Corrective action was agreed with an owner and a date, the change was priced and approved in writing before work continued, and a risk beyond my authority was escalated with a proposal rather than a question."),

    ("Coordinate procurement of services, materials and equipment and support dialogue with suppliers throughout project execution.",
     "Procurement of electrical material, panels, pumps and HVAC components through Danish wholesalers and subcontractors, with lead time and the technical alternative part of the decision rather than a surprise afterwards. A delayed delivery was handled with a technically approved alternative before the customer heard about the problem."),

    ("Maintain project schedules, track progress and promptly address potential delays that could affect on-time delivery.",
     "The schedule was updated, not filed. Across 37 parallel projects that was the only way to see which two would land in the same week and move the resource before it became a problem. Delivery performance as a KPI in the service contracts made it measurable."),

    ("Ensure required project documentation, contractual obligations, quality requirements and HSE standards are followed.",
     "Handover documentation, quality assurance, lock-out/tag-out, safe-job analysis and the working environment in general are standard in every delivery, and at Novo Nordisk it sat on top of GMP/FDA/EMA with FAT/SAT and IQ/OQ/PQ and zero critical findings at handover. Contractual obligations and the Danish general conditions AB 18 were read and used, not just referred to, and any change to the contract basis was always handled in writing."),

    ("Support project acceptance and close-out and capture relevant lessons learned for future projects.",
     "Formal acceptance with a handover meeting, the one-year and five-year reviews, and a package operations could take over without us. Lessons learned were written as a change to the standard or the checklist, not as a note in a folder nobody opened again. A3 and 5 Whys were used when something went wrong, so the next project started with the fix."),
]


def write_inputs():
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Requirements from ABB · Associate Project Manager, Medium Voltage Products, JR00053272, verbatim\n")
        for line in KRAV_LINES:
            fh.write(line + "\n")
    with open(KULTUR, "w", encoding="utf-8") as fh:
        fh.write("# Employer's own phrases from the posting (English, verbatim). Must appear verbatim in the document.\n")
        for line in KULTUR_PHRASES:
            fh.write(line + "\n")
    with open(WORDS, "w", encoding="utf-8") as fh:
        fh.write("\n".join(WORDS_LIST) + "\n")


def build(path):
    m = MasterDoc(TEMPLATE, lang="en-GB")
    m.header_banner(NAME, BANNER_LETTER, CONTACT_LETTER)
    m.meta("30 November 2026", after=0)
    m.meta("ABB A/S · Medium Voltage Products · Middelfart · Morten Hellesøe · JR00053272", after=6)
    m.para("Dear Morten Hellesøe,", after=6, line=216)

    def lp(text, after=22):
        return m.para(text, after=after, line=196)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=22, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ letter
    lp("A small project rarely becomes difficult because of the technical content. It becomes difficult because twenty "
       "small things each look like a detail: a delivery slipping three days, a cable nobody ordered, a customer changing "
       "their mind about the connection, an invoice sent too late to land in the month. The Associate Project Manager is the "
       "role where those twenty things are seen before they turn into a problem, and where you keep projects moving "
       "according to scope, schedule, quality and financial targets when the details do not cooperate.")

    lp("ABB's Medium Voltage Products is a product category I know from the installation side, not from the product side. I "
       "will say that plainly. Delivering projects with medium voltage in them is what I do know: switchgear, transformers, "
       "protection relays, cables and RTU/SCADA communication, coordinated with customers, subcontractors and wholesalers. "
       "The role is built to learn in, and that is what makes it worth applying for: take responsibility for smaller projects "
       "from planning through delivery and close-out, with experienced colleagues around you. The posting also says we "
       "welcome candidates who are still building their project management experience, and that is exactly the door I am "
       "knocking on.")

    sub("Monday, milestone, month-end")
    lp("I have worked in that rhythm for more than twenty years, and run projects by it since I took the first named project lead role. Monday: what has to be finished this week, and who "
       "owns it. Milestone: what is the next decision, and what does it need in documentation and approval before it can be "
       "taken. Month-end: what has been invoiced, what has been spent in hours and material, and what remains as risk. None "
       "of it is a heavy system, but the rhythm is fixed, and it keeps projects moving when there are many of them at once.")

    lp("Across 37 concurrent CAPEX projects at Novo Nordisk it was the only way to see which two would land in the same "
       "week. Across 11 concurrent construction projects at Ventek-Air it meant fourteen people had a plan that fitted "
       "together and subcontractors knew when to be on site. At Biofos it was round-the-clock operation, and no month-end "
       "could wait until Monday.")

    lp("The money is not a spreadsheet that arrives afterwards. In my own company I carried full P&L responsibility: tender "
       "and calculation, margin, piecework and measurement, invoicing and cash flow, with the result visible every month. "
       "When a change came, it was priced and approved in writing before work continued, because a verbal agreement about "
       "extra work is the most expensive kind of agreement there is.")

    lp("Procurement and suppliers are part of the schedule, not a separate track. Electrical material, panels, pumps and "
       "HVAC components were bought through Danish wholesalers and subcontractors in every role, and when a delivery slips "
       "the answer is a technically approved alternative, not an excuse to the customer. It is also why I put risks on "
       "the table at site start together with the people who will do the work: they see them before I do.")

    lp("Medium voltage is not a new field for me. I have worked with MV/HV cables, transformers, switchgear, protection "
       "relays and relay systems, RTU/SCADA communication, earthing and equipotential bonding, and design of whole or part "
       "MV/HV stations. The technical background I bring, and it means I can read a customer's installation and "
       "tell which part of the conversation is technical and which is commercial.")

    sub("What I would need to learn from you")
    lp("What I have not done before is deliver ABB's product category in medium voltage as a project manager, inside ABB's "
       "systems and to ABB's quality requirements. It is a matter of weeks with the right colleagues beside me, not years. "
       "I have learned new equipment and new processes in every role I have held, and I learned them by working next to "
       "people who knew, not by reading my way to it alone.")

    lp("A small project is also a place where a difference can be made without waiting for a budget: a better checklist at "
       "handover, a fixed weekly status to the customer at a fixed time, and a close-out routine that catches the same "
       "mistakes next time. That work I have done in every job, and it is what makes a project easier to "
       "repeat.")

    lp("I am applying to ABB because Collaboration and team spirit are key words for us, because we prioritize a good "
       "working environment highly, and because you continuously invest in the education and development of you and your "
       "colleagues. None of that is written for a careers page. I have trained apprentices and colleagues myself, "
       "and a project is only delivered if the people doing the work want to do it properly. Coming into an organization "
       "that emphasizes employee well-being is not a plaster on a demanding everyday; it is the precondition for delivering "
       "a project with many people involved.")

    lp("I live in Måløv and I am applying for a role based in Middelfart. It means relocating or a working week with long "
       "commuting, and I would rather say so now than in an interview. I can commute to Skærbæk today and I know what the "
       "distance does to a working week. The possibility of working from home a few days a week makes the everyday easier "
       "to fit together, but it does not replace being where the project is delivered.")

    lp("A collaboration with you would start with me learning the small projects, first as an observer and then as the "
       "responsible person, and using the experienced colleagues for what they are best at. I would be glad to come to "
       "Middelfart for a conversation and a walk-through of one of the projects running now.", after=16)
    lp("Kind regards", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFILE")
    m.para("Electrical master craftsman (LV/MV/HV) with more than twenty years in Danish electrification and named project lead "
           "since 2022: 37 concurrent CAPEX projects, 11 concurrent construction projects, and full P&L responsibility for tender, calculation, invoicing and cash flow. Medium voltage in practice through work with "
           "cables, transformers, switchgear, protection relays and RTU/SCADA. PRINCE2 certified. ABB's medium voltage product "
           "category and a Middelfart base are new to me and are stated as what I would learn.", after=24)

    m.section("PRIORITIES AND APPROACH")
    priorities = [
        ("A project from plan to handover",
         "Monday's task, the week's milestone, the month's reconciliation. 37 CAPEX projects and 11 construction projects run "
         "in that rhythm, each closed with a formal handover and the one-year and five-year reviews."),
        ("Economics and cash flow",
         "Full P&L with tender, calculation, margin, piecework measurement, invoicing against milestones and cost tracked "
         "against the calculation. The result was visible every month, not at year end."),
        ("Suppliers and procurement",
         "Electrical material, panels, pumps and HVAC components through Danish wholesalers and subcontractors, with lead "
         "time and the technical alternative part of the decision rather than a surprise afterwards."),
        ("Risk, change and escalation",
         "Risks written down at site start with the people doing the work. Changes priced and approved in writing before work "
         "continued. Escalation with a proposal attached, not a question."),
        ("Medium voltage and installations",
         "MV/HV cables, transformers, switchgear, protection relays and relay systems, RTU/SCADA communication, earthing and "
         "equipotential bonding, and design of whole or part MV/HV stations."),
        ("Documentation, quality and HSE",
         "Handover documentation, quality assurance, lock-out/tag-out, safe-job analysis and the working environment in every "
         "delivery, plus GMP/FDA/EMA with FAT/SAT and IQ/OQ/PQ at Novo Nordisk and zero critical findings at handover."),
        ("Customers and stakeholders",
         "One entrance for the customer and a fixed written status. Decision log with a name and a date, stakeholder map and "
         "RACI, and bad news delivered before the customer finds it themselves."),
        ("Learning and improvement",
         "Lessons learned written as a change to the standard or the checklist, not as a note in a folder. A3 and 5 Whys used "
         "when something went wrong, so the next project started with the fix."),
    ]
    for label, body in priorities:
        m.bullet(label, body, after=6, line=196)

    m.section("EXPERIENCE")
    jobs = [
        ("CTO, AI department, and licensed electrical master craftsman, responsible for electrical and ventilation work",
         "Data Power Consultant ApS · Copenhagen · 2024 to present",
         [("", "Technical and industrial applications from requirement capture to handover: architecture, data model, integration, "
              "commissioning and documentation, so the customer's own team could take over without us."),
          ("", "Design of technical installations and industrial components: calculation, sizing and design variants, released "
              "after technical check. AI-assisted design workflows with the same check before release."),
          ("", "Department of 4 to 10 people, matrix leadership across two organisations on one shared plan, full P&L, and five "
              "electricians plus three apprentices.")]),
        ("Owner and technical director, licensed electrical master craftsman",
         "ELOHVAC ApS · Copenhagen · May 2023 to November 2026 (company closed)",
         [("", "Tender, calculation, schedule, material control, subcontractors and quality assurance with full P&L. Invoicing "
              "and cash flow followed every month."),
          ("", "Panels, switchgear and electrical material for electrical, ventilation and climate installations, built to "
              "drawing and handed over with documentation operations could use. AI tools gave above 40 percent gain in tender "
              "and schedule work.")]),
        ("Senior commissioning engineer and project lead, electrical systems",
         "Novo Nordisk A/S · Kalundborg and Bagsværd · November 2022 to July 2024",
         [("", "37 concurrent construction and CAPEX projects, DKK 2 to 10 million each: scope, schedule, economy, risk and "
              "resources across engineering, procurement and construction."),
          ("", "Cross-functional leadership of 25 specialists. FAT/SAT and IQ/OQ/PQ under GMP/FDA/EMA with zero critical findings "
              "at handover. Switchboards, UPS, emergency and panic lighting, access control and PDS."),
          ("", "40 percent lower energy cost through a PDCA programme, reported in SAP ERP with monthly reporting to management "
              "and client.")]),
        ("Project and workshop leader",
         "Ventek-Air · Copenhagen · January 2022 to November 2022",
         [("", "11 concurrent construction projects, DKK 2 to 10 million each, from specification to formal handover with a "
              "14-person team and daily progress follow-up."),
          ("", "Tender documents, offers, subcontractors, contract basis, safety documentation and the delivery package that "
              "closed each project.")]),
        ("Maintenance and operations manager, workshop technician",
         "Biofos (Lynetten) · Copenhagen · August 2017 to January 2022",
         [("", "Critical electrical and mechanical operation in shift around the clock: pumps, HVAC, high-voltage switchgear and "
              "SCADA. 5S, Standard Work and PDCA on workshop and stores. Lock-out/tag-out, safe-job analysis and near-miss "
              "reporting.")]),
        ("Electromechanical technician and production team leader",
         "ARJ Engineering · Tehran · December 2003 to March 2010",
         [("", "Twelve mechanics and technicians in a machine workshop: shift planning, material control and target follow-up. "
              "Machining, fitting and repair of industrial electrical and mechanical systems."),
          ("", "Product responsibility for a production line of motors, pumps and submersible pumps across the lifecycle: "
              "roadmap, business case, development, launch, price and margin.")]),
    ]
    for title, meta, bullets in jobs:
        m.job(title, meta)
        for label, body in bullets:
            m.bullet(label, body, after=4, line=196)

    m.section("EDUCATION AND CERTIFICATIONS")
    m.edu("B.Tech (EQF6), technology management and mechanical engineering",
          "Copenhagen School of Marine Engineering & Technology Management · 2017 to 2022")
    m.edu("Electrical and mechanical engineering design, EQF6", "Tehran Technical University · 2000 to 2003")
    m.edu("Licensed electrical master craftsman (LV/MV/HV)", "Danish Safety Technology Authority · May 2023")
    m.edu("Refrigeration and air-conditioning (AMU)", "Mercantec · 2021")
    m.edu("PRINCE2, certified", "AXELOS / PeopleCert")
    m.para("Lean and Six Sigma applied in practice, not certified: DMAIC, 5S, PDCA, VSM, A3, Kaizen, SMED, TPM, 5 Whys, "
           "Ishikawa and FMEA.", after=16)

    m.section("COMPETENCIES")
    m.models_table("Tools and methods", ("Area", "Tools and methods"), [
        ("Project delivery",
         "PRINCE2, scope and milestones, schedule, resource planning, stakeholder map, RACI, decision log, formal handover "
         "and lessons learned"),
        ("Project economics",
         "Tender and calculation, margin, piecework measurement, invoicing, cash flow, cost control, SAP ERP, Excel and "
         "Power Query"),
        ("Electrical",
         "Licensed electrical master craftsman LV/MV/HV, MV/HV cables, transformers, switchgear, protection relays, RTU/SCADA, "
         "earthing and equipotential bonding, panels, UPS, PDS, access control"),
        ("Quality and HSE",
         "Quality assurance, lock-out/tag-out, safe-job analysis, site-start risk assessment, near-miss reporting, "
         "GMP/FDA/EMA, FAT/SAT, IQ/OQ/PQ, ISO 9001"),
        ("Methods and data",
         "A3, 5 Whys, Ishikawa, FMEA, PDCA, 5S, Standard Work, Lean; Python, Claude Code and Claude API, Power BI"),
    ], widths=(3000, 7546), compact=True)
    m.para("Danish native, English professional as the working language since 2017, Persian native. Driving licence B, manual "
           "gearbox. Måløv to Middelfart means relocating or commuting, and the letter says so.", after=20)

    # ------------------------------------------------------- requirement matrix
    m.section("REQUIREMENT MATRIX")
    m.models_table("Requirements in the posting, and the documentation behind each",
                   ("Requirement", "Documentation"), ROWS, widths=(3400, 7146), compact=True)

    m.section("THE FIRST 90 DAYS")
    m.models_table("What is on the table, and when",
                   ("When", "Deliverable"), [
        ("Day 30",
         "The small projects reviewed one by one: contract, schedule, economy and the next milestone. ABB's systems and "
         "quality requirements learned from the experienced colleagues, and an overview of where the typical delays start."),
        ("Day 60",
         "The first project run independently from plan to handover, with a fixed weekly status to the customer and a monthly "
         "reconciliation that matches the accounts. Supplier and subcontractor contact taken over on the agreements I am "
         "responsible for."),
        ("Day 90",
         "Two projects handed over and closed with documentation and lessons learned written into the standard. A proposal "
         "for a fixed checklist for small projects, based on the mistakes that actually cost time in the first three months, "
         "and a short status to sales and management on where the small projects stand so nobody has to ask."),
        ("Part of the routine",
         "Weekly status to each customer at a fixed time, a decision log with a name and a date, and a project-level finance "
         "view that matches the invoicing. I have introduced that before; what is new is the customer and the product, and "
         "that is usually where the difference becomes visible."),
    ], widths=(1600, 8937), compact=True)

    m.section("QUESTIONS FOR THE CONVERSATION")
    m.para("Three things I would like to understand if we meet. How is a small project typically bounded at ABB: is it an "
           "order with a delivery, or a customer with an installation that changes over several months? How many projects "
           "does one project manager carry at the same time, and who takes the decision when two of them land in the same "
           "week? And how far is the distance from a technical change at the customer to a regulated contract and invoice?",
           after=18)
    m.para("Practical: I live in Måløv today and will relocate or commute to be in Middelfart, as the letter says. Driving "
           "licence B and a car, Danish native and English at working level, and I can start by agreement. The application "
           "goes through ABB's system, and I would gladly walk through one of the projects running now as part of the "
           "conversation.", after=16)

    m.save(path, title="Associate Project Manager, Medium Voltage Products - ABB (JR00053272)",
           subject="Application Associate Project Manager, Medium Voltage Products, ABB Middelfart")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print(OUT)
