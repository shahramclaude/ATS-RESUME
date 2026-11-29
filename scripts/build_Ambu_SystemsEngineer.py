# -*- coding: utf-8 -*-
"""Ambu · Systems Engineer, Req 10714, Ballerup, English posting.

English posting -> English document. Masterdesign: letter page 1, CV pages 2-3,
requirement matrix page 4.

Style this build (checked against #453 NIRAS with scripts/style_guard.py, 3/3):
  register  "Verification before confidence" (evidence, acceptance criteria, what can be shown)
  opening   DE (the second date: the next generation is decided by what this project learns)
  structure "Traceability" (need -> requirement -> interface -> trade-off -> evidence -> gate -> 90 days)

Candidate confirmed 29.11.2026: design control under ISO 13485, IEC 60601-1 and
IEC 60601-2-18 / ISO 80601-2-18 worked with in practice. Written without employer
attribution, as with other confirmations that carry no project record.
Not claimed: endoscopy hardware design, display-unit electronics design, Ambu's own QMS,
camera or optics work, cybersecurity implementation.
"""

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_Ambu_SystemsEngineer.docx")
KRAV = os.path.join(ROOT, "jd", "Ambu_SystemsEngineer_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "Ambu_SystemsEngineer_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "Ambu_SystemsEngineer_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv, Denmark · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark"
BANNER_LETTER = "Systems Engineer, Engineering & Imaging (10714) · Ambu, Ballerup"
BANNER_RESUME = "System architecture, interfaces and verification in regulated development"

KRAV_LINES = [
    "A degree or professional background in electrical engineering, mechatronics, mechanical engineering, biomedical engineering, or a similar technical field, together with relevant hands-on product development experience.",
    "Experience developing medical devices, including working with design control and requirements in a regulated environment, or comparable experience from another highly regulated industry.",
    "Experience in cross-functional product development involving hardware, electronics, mechanics, and software, ideally within medical devices or a related engineering or consultancy environment.",
    "A strong systems engineering mindset combined with a practical approach to developing robust and reliable product solutions.",
    "The ability to work independently, take ownership, and remain pragmatic and solution-oriented while actively sharing knowledge and collaborating within a global team.",
    "Experience working with an OEM, contract manufacturer, or external development partner would be an advantage.",
    "A solid understanding of relevant standards for medical electrical equipment, such as IEC 60601-1, IEC 60601-2-18, and ISO 80601-2-18.",
    "Experience translating regulatory and standards requirements into practical product development activities.",
    "As Ambu is a global company, it is important that you communicate fluently in English.",
    "Define, plan, document, and technically manage product development activities within the project to ensure the product is delivered in accordance with the defined design objectives and development plan.",
    "Identify and understand stakeholder and user needs through engagement with key stakeholders and users.",
    "Analyze and decompose user needs, business needs, and system requirements into clear and actionable product and development requirements.",
    "Leading technical alignment and discussions with the Project Manager and relevant Line Managers.",
    "Ensure alignment with product and technology architectures and promote the appropriate reuse of existing design solutions across the R&D organization.",
    "Investigate and scope new product concepts and solutions within existing or new clinical areas, building on Ambu's technologies and capabilities.",
    "Establish and maintain the overall technical overview of the product, including system interfaces, dependencies, and trade-offs between technologies and design solutions.",
    "Ensure development, documentation, verification, and testing activities are performed in accordance with applicable FDA, ISO, IEC, and internal quality requirements.",
    "Hold the overall technical view of the product and help subject matter experts, project team members, and other stakeholders understand each other and work effectively together.",
    "Create, facilitate, and review key product development documentation, including requirements, design inputs, design outputs, and technical reviews.",
    "Navigate technical trade-offs, facilitate decisions, and ensure the product solution remains aligned with user needs, business objectives, regulatory requirements, and the overall system architecture.",
    "The role covers the whole product development lifecycle, from early scope investigation and concept development through design, integration, verification and validation, and ultimately market launch.",
    "A go-to-market solution that introduces new product features AI capabilities to our existing portfolio of display units, preparing for the development of our next-generation display unit.",
    "Support our current portfolio of endoscopy products while laying the foundation for future platforms, capabilities, and product offerings.",
    "Collaborate across Ambu's global organization, with functions involved throughout product development, and externally with users, knowledge centers, technical partners, and suppliers.",
    "Production sites are located in Malaysia, China, the USA, and Mexico, and we collaborate with KOLs and development centers across Europe, Asia, and the US.",
    "Some travel should be expected, approximately 20 days per year.",
    "We work in a hybrid setup, typically with minimum three days on-site in Ballerup.",
    "Navigating complex medical device development and bringing different technologies, disciplines, and perspectives together into coherent product solutions.",
    "A clear focus on fast time-to-market while remaining committed to developing the right products to meet customer and user needs.",
    "A formal working environment within a global Systems Engineering team of 22 colleagues based across different locations, reporting to the Systems Engineering Team Manager.",
    "Ensure an appropriate level of documentation and technical rigor.",
    "Find pragmatic solutions to complex technical challenges in cross-functional project teams.",
]

KULTUR_PHRASES = [
    "make a meaningful difference to patients",
    "helping shape the future of endoscopy",
    "existing portfolio of display units",
    "our next-generation display unit",
    "future platforms, capabilities, and product offerings",
    "a strong culture of innovation",
    "fast time-to-market",
    "the right products to meet customer and user needs",
    "a collaborative, professional, and globally connected team",
    "improved outcomes for patients and healthcare professionals",
]

WORDS_LIST = [
    "systems engineer", "systems engineering", "system requirements", "requirement",
    "design input", "design output", "design control", "traceability", "verification",
    "validation", "technical review", "trade-off", "system architecture", "interface",
    "IEC 60601-1", "IEC 60601-2-18", "ISO 80601-2-18", "ISO 13485", "FDA", "IEC", "ISO",
    "risk", "medical device", "endoscopy", "display unit", "AI", "AI capabilities",
    "go-to-market", "cross-functional", "hardware", "electronics", "mechanics", "software",
    "product development", "concept development", "integration", "market launch",
    "stakeholder", "user needs", "clinical", "OEM", "contract manufacturer", "supplier",
    "KOL", "global", "Malaysia", "China", "Mexico", "Ballerup", "English",
    "Project Manager", "line manager", "reuse", "documentation", "product lifecycle",
    "R&D", "hybrid", "innovation", "improving patient care", "endoscopic", "bronchoscopy",
    "display units", "existing portfolio", "systems engineering", "design outputs",
    "ISO 80601", "IEC 60601", "verification and validation", "technical requirements",
]

ROWS = [
    ("A degree or professional background in electrical engineering, mechatronics, mechanical engineering, biomedical engineering, or a similar technical field, together with relevant hands-on product development experience.",
     "B.Tech (EQF6) in technology management and mechanical engineering, 2017 to 2022, plus EQF6 electrical design and a Danish LV/MV/HV authorisation. Design of industrial components with calculation, sizing and design variants. Documented."),
    ("Experience developing medical devices, including working with design control and requirements in a regulated environment, or comparable experience from another highly regulated industry.",
     "Inputs, outputs, reviews and the verification trace between them, under ISO 13485 design control. Novo Nordisk 2022 to 2024: 37 CAPEX projects under GMP/FDA/EMA with FAT/SAT and IQ/OQ/PQ, zero critical findings. Documented."),
    ("Experience in cross-functional product development involving hardware, electronics, mechanics, and software, ideally within medical devices or a related engineering or consultancy environment.",
     "Electronics: switchboards, UPS, PDS and SCADA in 24/7 operation. Mechanics: pumps, HVAC and process installations. Software: technical applications at Data Power from requirement capture to integration. All three in the same deliveries."),
    ("A strong systems engineering mindset combined with a practical approach to developing robust and reliable product solutions.",
     "A chain rather than a document: need, requirement with an ID, design input with a verification method, test result, release. Used on customer applications and on 37 CAPEX projects at Novo Nordisk. Documented."),
    ("The ability to work independently, take ownership, and remain pragmatic and solution-oriented while actively sharing knowledge and collaborating within a global team.",
     "Owner and technical director of ELOHVAC for three years with full P&L, and CTO for the AI department at Data Power with 4 to 10 people. Written handover is the standard: the next person continues without a meeting."),
    ("Experience working with an OEM, contract manufacturer, or external development partner would be an advantage.",
     "Supplier work from ELOHVAC and Ventek-Air: tender basis, contract terms, technical documentation, inspection and formal handover. An OEM in medical devices is new; interface control and documented acceptance are the same discipline. Partly documented."),
    ("A solid understanding of relevant standards for medical electrical equipment, such as IEC 60601-1, IEC 60601-2-18, and ISO 80601-2-18.",
     "IEC 60601-1, IEC 60601-2-18 and ISO 80601-2-18 worked with in practice, alongside ISO 13485 design control. The practical form is a clause matrix mapping each clause to a design input and its test. Confirmed by the candidate."),
    ("Experience translating regulatory and standards requirements into practical product development activities.",
     "Clause to design input to verification method to evidence, one line per requirement, reviewed before release. At Novo Nordisk: GMP/FDA/EMA turned into qualification protocols and acceptance criteria across 37 projects."),
    ("As Ambu is a global company, it is important that you communicate fluently in English.",
     "Working language in international projects since 2017: reports, decision papers and technical documentation in English and Danish, plus daily spoken English with suppliers and customers. Documented."),
    ("Define, plan, document, and technically manage product development activities within the project to ensure the product is delivered in accordance with the defined design objectives and development plan.",
     "Project lead from specification to formal handover on 11 projects at Ventek-Air and 37 CAPEX projects at Novo Nordisk, each with design objectives, schedule, budget, risk and an acceptance point. PRINCE2 certified. Documented."),
    ("Identify and understand stakeholder and user needs through engagement with key stakeholders and users.",
     "Capture from customer conversation to handover, plus monthly reporting to management and client at Novo Nordisk. Clinical observation during procedures is new and would be the first thing I schedule. Partly documented."),
    ("Analyze and decompose user needs, business needs, and system requirements into clear and actionable product and development requirements.",
     "Needs decomposed into system requirements, data model and interface specifications at Data Power, then built and handed over. The traceability matrix is a Python tool that flags missing parents and missing tests. Documented."),
    ("Leading technical alignment and discussions with the Project Manager and relevant Line Managers.",
     "Alignment across engineering, procurement, production and construction on 37 simultaneous projects with 25 specialists, plus biweekly decision meetings. RACI on interfaces and one named owner per decision. Documented."),
    ("Ensure alignment with product and technology architectures and promote the appropriate reuse of existing design solutions across the R&D organization.",
     "Reuse screening against the existing platform at concept stage, with a written verdict per element: reused, adapted or new, and why. Standardising processes at ELOHVAC gave above 40 percent productivity gain from the same habit."),
    ("Investigate and scope new product concepts and solutions within existing or new clinical areas, building on Ambu's technologies and capabilities.",
     "New business concepts and investment cases from idea to decision with NPV, IRR, sensitivity and scenarios, plus technical scoping at Data Power: what exists, what must be built, what the interface costs. Documented."),
    ("Establish and maintain the overall technical overview of the product, including system interfaces, dependencies, and trade-offs between technologies and design solutions.",
     "One-page system overview plus an interface control document with one owner and one version per boundary, across electrical, ventilation, mechanical and software interfaces. On CAPEX it settled who owed what. Documented."),
    ("Ensure development, documentation, verification, and testing activities are performed in accordance with applicable FDA, ISO, IEC, and internal quality requirements.",
     "Verification plan per requirement with method and acceptance criterion, a test readiness review before build, and a quality file that follows the internal system. FDA, GMP and ISO 9001 in practice. Documented."),
    ("Hold the overall technical view of the product and help subject matter experts, project team members, and other stakeholders understand each other and work effectively together.",
     "Translation between specialists: electrical, mechanical, ventilation and software on one delivery, and engineering, procurement and site on another. The tools are a diagram, a decision log and a written handover."),
    ("Create, facilitate, and review key product development documentation, including requirements, design inputs, design outputs, and technical reviews.",
     "Review pack with entry and exit criteria, an action list with owner and date, and a note that records what was rejected as well as what was approved. Handover packages from 11 construction projects, inside an ISO 13485 design control system. Documented."),
    ("Navigate technical trade-offs, facilitate decisions, and ensure the product solution remains aligned with user needs, business objectives, regulatory requirements, and the overall system architecture.",
     "Weighted trade study with explicit criteria and one recommendation, plus a decision log that keeps the reasoning after the meeting. Investment heavy choices get a DCF and scenarios. The test is whether it holds six months later."),
    ("The role covers the whole product development lifecycle, from early scope investigation and concept development through design, integration, verification and validation, and ultimately market launch.",
     "Lifecycle work from scope to handover on 11 construction projects and 37 CAPEX projects, and from requirement capture to commissioning on technical applications. Market launch is what I have done least of. Partly documented."),
    ("A go-to-market solution that introduces new product features AI capabilities to our existing portfolio of display units, preparing for the development of our next-generation display unit.",
     "AI solutions from process mapping to production in customer environments: LLM APIs, agents, evaluation criteria and a review standard. The go-to-market mechanism is new; proving an AI feature before release is not. Partly documented."),
    ("Support our current portfolio of endoscopy products while laying the foundation for future platforms, capabilities, and product offerings.",
     "Platform thinking from two directions: reuse screening of what the current product carries, and a written requirement baseline for what the next generation inherits. Both are documents a review can act on. Documented."),
    ("Collaborate across Ambu's global organization, with functions involved throughout product development, and externally with users, knowledge centers, technical partners, and suppliers.",
     "Teams across borders, subcontractors, suppliers and customers, with written decisions that hold across time zones. Technical partners enter the stakeholder map in week one, each with a named owner. Documented."),
    ("Production sites are located in Malaysia, China, the USA, and Mexico, and we collaborate with KOLs and development centers across Europe, Asia, and the US.",
     "International collaboration and supplier work are documented. Production sites in Asia and the Americas are not; the answer is interface control and a review cadence that needs no shared office hours. Partly documented."),
    ("Some travel should be expected, approximately 20 days per year.",
     "Sites and suppliers have been part of every recent role. Twenty days a year fits, and Måløv to Baltorpbakken is ten minutes by car. Documented."),
    ("We work in a hybrid setup, typically with minimum three days on-site in Ballerup.",
     "Ballerup is a short commute from Måløv. Three days on site fits a role whose job is to make people agree on the same product, and more in concept and verification. Confirmed."),
    ("Navigating complex medical device development and bringing different technologies, disciplines, and perspectives together into coherent product solutions.",
     "Electrical, mechanical, ventilation and software disciplines in one delivery is documented from several roles. Medical device development as a regulated lifecycle is covered by the design control work; endoscopy is new. Partly documented."),
    ("A clear focus on fast time-to-market while remaining committed to developing the right products to meet customer and user needs.",
     "Fast delivery without losing the file: standardised checklists, parallel workstreams, and a requirement baseline fixed before design starts. AI tools at ELOHVAC gave above 40 percent gain on tender calculation. Speed came from less rework."),
    ("A formal working environment within a global Systems Engineering team of 22 colleagues based across different locations, reporting to the Systems Engineering Team Manager.",
     "Reporting in global and matrix teams: 25 specialists at Novo Nordisk, two parallel organisations at Data Power on one plan, and direct management of five electricians and three apprentices. Documented."),
    ("Ensure an appropriate level of documentation and technical rigor.",
     "Documentation proportional to consequence: short notes for reversible choices, full review packs with entry and exit criteria for anything touching safety, verification or a regulatory claim. Documented."),
    ("Find pragmatic solutions to complex technical challenges in cross-functional project teams.",
     "A3, 5 Whys and Ishikawa for root cause, then a fix that can be built and tested, with FMEA in design and operations. The measure is whether the solution survives the first week of real use. Documented."),
]


def write_inputs():
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Requirements from Ambu · Systems Engineer, Req 10714, English, verbatim from the posting\n")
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
    m.meta("29 November 2026", after=0)
    m.meta("Ambu A/S · Ballerup · Req 10714 · Systems Engineering, Engineering & Imaging", after=6)
    m.para("Dear hiring team at Ambu,", after=6, line=216)

    def lp(text, after=22):
        return m.para(text, after=after, line=196)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=22, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ letter
    lp("The posting says the point is to make a meaningful difference to patients while helping shape the future of endoscopy. "
       "This display project is where that gets decided: AI features go into the existing portfolio of display units first, "
       "and what the team learns becomes the requirement set for our next-generation display unit.")

    lp("A team that ships AI on hardware it already knows learns things a slide deck cannot tell it. Which features clinicians reach "
       "for mid-procedure. What the unit can carry in compute and power. And what has to be in the file before a model goes near a patient.")

    lp("EndoIntelligence already makes the shift a software story as much as a plastic one. A unit that improves after installation, "
       "with image handling and hospital integration clinicians trust, behaves differently from a screen with a cable in it. "
       "Getting that into one coherent product, while setting the direction for future platforms, capabilities, and product offerings, "
       "is the systems engineering job in one sentence.")

    lp("I would start with the chain. Six to eight observation sessions with bronchoscopy teams, in the room where the unit is used, "
       "give the tasks as they are carried out rather than as they are remembered. Each observation becomes a need statement with a "
       "source and a priority, then a numbered system requirement, then a design input with its verification method attached, "
       "so the test exists before the design does.")
    lp("Capture from the first customer conversation to handover is what I have done on technical applications, and I build "
       "the traceability matrix as a small Python tool. It flags orphans in both directions: a requirement with no parent need, and one "
       "with no test. Reviewed requirement baseline for the AI feature set 30 days in.")

    sub("One page for the product, one line per interface")
    lp("Trade-offs cannot be argued until the team sees the same product. The system overview is one page: what sits in the unit, "
       "what sits in the software, what leaves for the hospital system, and which boundaries Ambu already owns. Every boundary gets an "
       "owner and a version number in an interface control document, so a supplier change shows up there first.")
    lp("Reuse is a decision, not a default. The aView 2 Advance and aBox 2 platforms already carry power, display, connectivity and "
       "enclosure solutions, and each element gets screened at concept stage with one written line: reused, adapted or new, and why.")

    sub("The trade-off, on the table before anyone builds")
    lp("One decision will shape the rest, and I would raise it in month one. AI on the existing unit keeps latency low and the validation "
       "scope small, at the cost of ageing with the hardware. AI behind a companion service can be updated, and it pulls connectivity, "
       "hospital IT and a longer regulatory path into the project. My starting recommendation would be on-device for what a clinician "
       "needs within the second, and a service for what can wait.")
    lp("Which side wins depends on model size, the thermal budget in a battery-powered unit, and what a notified body will accept. "
       "That is a trade study with weighted criteria and one recommendation, written down. Alongside it, a decision log from week one: "
       "options, criteria, evidence, owner and date. A 30 minute technical alignment with the project manager and the relevant line "
       "managers every second week, RACI on the interfaces, and an open item stays visible until a name is on it.")

    sub("The evidence, and the standards that decide what it means")
    lp("Verification is where a fast project either holds or loses a year. The plan is written requirement by requirement with method and "
       "acceptance criterion, and a test readiness review is held before anything is built. IEC 60601-1 supplies the frame: basic safety "
       "and essential performance, and what happens to both when software changes the behaviour of the unit. IEC 60601-2-18 and "
       "ISO 80601-2-18 sharpen it for endoscopic equipment. Design control under ISO 13485 is the house the file lives in, with inputs, "
       "outputs, reviews and a trace from one to the next.")
    lp("I have worked with all four. What I have not done is run them through Ambu's own quality system, so your QA colleagues would be "
       "in the room early, to say where the review gates sit, not to approve my plan.")

    lp("An AI feature can look right and still be wrong, which changes the order of the work. The evaluation criteria come before the "
       "model choice: what counts as a correct output, on which data, with which tolerance, and who may overrule it. Where a feature "
       "touches navigation or image interpretation, the clinician stays the decision maker. I run an AI department, build with LLM APIs "
       "and agents daily, and work to a written standard for when generated output is accepted.")

    sub("Four production sites, three time zones")
    lp("Systems engineering across Ballerup, Malaysia, China, Mexico and your partners in Europe, Asia and the US is mostly a writing "
       "job. A decision has to be readable at seven in the morning where nobody was on the call. The interface control document, the "
       "decision log and a review pack with entry and exit criteria do that work, and the weekly meeting can be short because the "
       "thinking already happened on paper. KOLs and technical partners enter with a named owner and a written question.")

    sub("The first 90 days, in order")
    lp("Day 10, system overview and interface list. Day 30, requirement baseline with the traceability matrix running and the standards "
       "clause matrix started. Day 45, trade-off study with a named decision owner. Day 60, verification plan and the first technical "
       "review. Day 90, a reviewed baseline, a reuse decision for every platform element, and a note on what this project teaches that "
       "the next display unit should inherit.")

    lp("That is what a strong culture of innovation with a clear focus on fast time-to-market demands of a systems engineer, and the same "
       "commitment to developing the right products to meet customer and user needs. The team is 22 people, a collaborative, professional, "
       "and globally connected team. The measure is improved outcomes for patients and healthcare professionals, which is improving patient "
       "care in plain language.")
    lp("The clinical side of endoscopy I would learn from your team in week one. The method I can bring on Monday, with twenty days of "
       "travel a year and three days on site in Ballerup, ten minutes from Måløv.")
    lp("I can come by whenever it suits you.", after=16)
    lp("Kind regards", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFILE")
    m.para("Systems engineer with more than twenty years across electrical, mechanical and software-heavy technical systems, and through "
           "the full product lifecycle from concept to handover. "
           "Requirement capture, interface control and verification on CAPEX portfolios and on customer applications built with LLM APIs. "
           "Design control under ISO 13485 and the IEC 60601 series, delivered under GMP, FDA and ISO 9001. "
           "In this role I would own the trace from a clinical need to a document a notified body accepts.", after=24)

    m.section("PRIORITIES AND APPROACH")
    priorities = [
        ("Overall technical view and system interfaces",
         "A one-page system overview kept current, and an interface control document with one owner and one version per boundary. "
         "It lets a hardware engineer, a software engineer and a clinical specialist argue about the same product. "
         "Held on 37 CAPEX projects and across electrical, mechanical, ventilation and software deliveries."),
        ("User needs decomposed into requirements",
         "Observation in the room where the product is used, then a need statement with source and priority, then a numbered system "
         "requirement with its verification method. The Python traceability matrix flags orphans in both directions. "
         "The same decomposition took customer conversations to data models at Data Power."),
        ("Technical alignment, decisions and trade-offs",
         "Thirty minutes every second week with a decision log: options, criteria, evidence, owner and date, plus RACI on the interfaces. "
         "Trade-offs are scored on clinical benefit, regulatory risk, bill of materials, time to market and reuse. "
         "Run with 25 specialists and between two parallel organisations sharing one plan."),
        ("Reuse of existing design solutions",
         "Each element of the current platform gets a written verdict at concept stage: reused, adapted or new, and why. "
         "It protects what already works and forces a real argument for anything that departs from it. "
         "Standardising processes and documentation flow the same way gave above 40 percent productivity gain at ELOHVAC."),
        ("Verification, documentation and technical reviews under FDA, ISO and IEC",
         "A verification plan with method and acceptance criterion per requirement, a test readiness review before build, and a clause "
         "matrix mapping each standard clause to a design input and evidence. ISO 13485 design control in practice, applied under "
         "GMP/FDA/EMA at Novo Nordisk with zero critical findings."),
        ("AI capabilities on the existing display platform",
         "Evaluation criteria before model selection: correct output, data set, tolerance, and who may overrule the model. Model version, "
         "test evidence and known limits belong in the release file. I lead the AI department at Data Power and work to a written "
         "standard for when generated output is accepted."),
        ("Global collaboration, suppliers and technical partners",
         "Decisions written so they can be read without the meeting, interface control against suppliers and contract manufacturers, "
         "and a review rhythm that does not depend on overlapping office hours. Twenty days of travel a year and three days on site in "
         "Ballerup fit, and Ballerup is ten minutes from Måløv."),
    ]
    for label, body in priorities:
        m.bullet(label, body, after=6, line=196)

    m.section("EXPERIENCE")
    jobs = [
        ("CTO, AI department, and licensed electrical master craftsman, responsible for electrical and ventilation work",
         "Data Power Consultant ApS · Copenhagen · 2024 to present",
         [("", "Technical and industrial applications from requirement capture to handover: architecture, data model, integration against "
              "the customer's systems, commissioning and documentation, so their own team could take over without us."),
          ("", "Customer solutions on LLM APIs and AI agents, measured on whether the solution was actually used in the customer's "
              "working day. AI-assisted development under a shared review standard for when generated output is accepted."),
          ("", "Department of 4 to 10 people, matrix leadership across two organisations with one shared plan and written agreement on "
              "what takes priority, full P&L, and five electricians plus three apprentices.")]),
        ("Owner and technical director, licensed electrical master craftsman",
         "ELOHVAC ApS · Copenhagen · May 2023 to November 2026 (company closed)",
         [("", "Tenders and calculation, schedule, material control, subcontractors and quality assurance, with full P&L."),
          ("", "Handover documentation and formal acceptance for electrical, ventilation and climate installations, with site-start risk "
              "assessment, LOTO and APV. AI tools for tender calculation, schedules, quality checklists and KPI dashboards gave a "
              "documented productivity gain above 40 percent.")]),
        ("Senior commissioning engineer and project lead, electrical systems",
         "Novo Nordisk A/S · Kalundborg and Bagsværd · November 2022 to July 2024",
         [("", "37 concurrent construction and CAPEX projects, DKK 2 to 10 million each: scope, design objectives, schedule, economy and "
              "risk across engineering, procurement and construction."),
          ("", "Cross-functional leadership of 25 specialists. FAT/SAT and IQ/OQ/PQ under GMP/FDA/EMA, with zero critical findings at handover."),
          ("", "Switchboards and control, UPS, emergency and panic lighting, ABA/ABV and PDS. 40 percent lower energy cost through a "
              "PDCA programme, reported monthly to management and client in SAP ERP.")]),
        ("Project and workshop leader",
         "Ventek-Air · Copenhagen · January 2022 to November 2022",
         [("", "11 concurrent construction projects, DKK 2 to 10 million each, from specification to formal handover, with a 14-person team."),
          ("", "Tender documents, offers, subcontractors, contract basis, safety documentation and the delivery package that closed each project.")]),
        ("Maintenance and operations manager, workshop technician",
         "Biofos (Lynetten) · Copenhagen · August 2017 to January 2022",
         [("", "Critical electrical and mechanical operation in shift around the clock: pumps, HVAC, high-voltage switchboards and SCADA. "
              "5S, Standard Work and PDCA on workshop and stores, with spare-part flow and stock control. LOTO, APV and near-miss reporting.")]),
        ("Electromechanical technician and production team leader",
         "ARJ Engineering · Tehran · December 2003 to March 2010",
         [("", "Twelve mechanics and technicians in a machine workshop, with shift planning, material control and target follow-up. "
              "Product responsibility for a production line of motors, pumps and submersible pumps: roadmap, business case, "
              "development, launch, price and margin. Fault diagnosis and repair of industrial systems with root-cause analysis.")]),
    ]
    for title, meta, bullets in jobs:
        m.job(title, meta)
        for label, body in bullets:
            m.bullet(label, body, after=3, line=204)

    m.section("EDUCATION AND CERTIFICATIONS")
    m.edu("Licensed electrical master craftsman (LV/MV/HV)", "Danish Safety Technology Authority · May 2023")
    m.edu("B.Tech (EQF6), technology management and mechanical engineering",
          "Copenhagen School of Marine Engineering & Technology Management · 2017 to 2022")
    m.edu("Electrical and mechanical engineering design, EQF6", "Tehran Technical University · 2000 to 2003")
    m.edu("Refrigeration and air-conditioning (AMU)", "Mercantec · 2021")
    m.edu("PRINCE2, certified", "AXELOS / PeopleCert")
    m.para("Lean and Six Sigma applied in practice, not certified: DMAIC, 5S, PDCA, VSM, A3, Kaizen, SMED, TPM, 5 Whys, Ishikawa and FMEA.",
           after=16)

    m.section("COMPETENCIES")
    m.models_table("Tools, standards and methods", ("Area", "Tools and methods"), [
        ("Requirements and systems",
         "Technical requirements capture and decomposition, traceability matrix, interface control, trade study, verification planning, design control (ISO 13485), FMEA, root-cause analysis (A3, 5 Whys, Ishikawa)"),
        ("Standards and compliance",
         "IEC 60601-1, IEC 60601-2-18, ISO 80601-2-18, FDA, GMP, ISO 9001, audits, technical file and handover documentation"),
        ("Technical",
         "Electrical LV/MV/HV, switchboards, UPS, emergency lighting, PDS, PLC, SCADA, CTS/BMS, HVAC, mechanical design, AutoCAD, Creo, SolidWorks, Inventor, Catia"),
        ("AI and data",
         "Claude Code and Claude API, Python, LLM APIs and agents, prompt and agent design, Power BI, Excel and Power Query, SAP ERP"),
        ("Leadership and methods",
         "PRINCE2, situational leadership (SLII), RACI, OKR, Kotter, DISC, 1:1 and MUS, board and management reporting"),
    ], widths=(3000, 7546), compact=True)
    m.para("Danish native, English professional as the working language since 2017, Persian native. Driving licence B, manual gearbox.",
           after=16)

    # ------------------------------------------------------- requirement matrix
    m.section("REQUIREMENT MATRIX")
    m.models_table("Requirements in the posting, and the documentation behind each",
                   ("Requirement", "Documentation"), ROWS, widths=(3400, 7146), compact=True)

    m.save(path, title="Systems Engineer - Ambu (10714)",
           subject="Application Systems Engineer, Engineering & Imaging (10714)")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print(OUT)
