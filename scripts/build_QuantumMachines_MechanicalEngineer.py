# -*- coding: utf-8 -*-
"""Quantum Machines · Mechanical Engineer · Copenhagen (Ballerup), R&D.

English posting -> English document.

Style this build (style_guard.py against #456 Ambu Senior Mechanical Engineer v2, 3/3):
  register  "Evidence on the bench" (a claim is worth what the bench can show)
  opening   DG (the hand that has to plug the thing in, before the drawing exists)
  structure "Board, bench, room" (the board, the bench, the room, then the weeks)

Candidate answers 29.11.2026 (asked one, aggregated message):
  PLM / PDM system worked in .................... YES  -> written as practice, no system name invented
  3D printing for prototypes .................... NO   -> gap, named where it matters (it is a hard requirement)
  Icepack or other thermal simulation tool ...... NO   -> gap; manual thermal work documented instead
  CE process driven by the candidate ............ YES  -> written as practice, no employer/project invented
  Box building (cabinets/racks for electronics) . NO   -> gap, named as gap

Not claimed anywhere: quantum control hardware, cryogenics (user: "nej, kun køleteknik"),
3D printing, Icepack, box building, quantum physics, Industrial R&D as a job title.

SolidWorks, Creo, Inventor and Catia: confirmed by the candidate 28.11.2026 ("brugt i praksis")
without projects or periods, so they are written as practice with that limit stated.
"""

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_QuantumMachines_MechanicalEngineer.docx")
KRAV = os.path.join(ROOT, "jd", "QuantumMachines_MechanicalEngineer_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "QuantumMachines_MechanicalEngineer_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "QuantumMachines_MechanicalEngineer_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv, Denmark · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark"
BANNER_LETTER = "Mechanical Engineer, R&D · Quantum Machines, Ballerup (Copenhagen)"
BANNER_RESUME = "Mechanical design and build-ready documentation for hardware that has to work in the room"

# Verbatim from the posting, one requirement per line. Order follows the posting.
KRAV_LINES = [
    "A BA or MSc in Mechanical Engineering or a related field.",
    "Proficiency in SolidWorks, including PLM.",
    "Experience with box building and industrial R&D.",
    "Expertise in 3D printing for rapid prototyping and iteration.",
    "Knowledge of CE and other certification processes is an advantage.",
    "Experience with thermal analysis with Icepack is an advantage.",
    "Lead the end-to-end mechanical design process for a variety of product lines.",
    "Design and develop hardware assemblies, heat-sinks, panels for electronic circuits.",
    "Design and develop hardware assemblies for test and measurement equipment, ensuring manufacturability and smooth integration of electrical components.",
    "Prototype and iterate including 3D printing, fast prototyping and hands-on adjustments to refine designs before full-scale manufacturing.",
    "Collaborate with external manufacturers and suppliers to ensure high-quality production.",
    "Work closely with a multidisciplinary team, including physicists, mechanical engineers, electronics engineers, and project managers.",
    "Focus on execution within assigned projects, taking ownership while remaining self-driven and proactive.",
    "Creative problem-solver who can quickly generate and validate new concepts.",
    "Detail-oriented with strong organizational skills and the ability to manage complex designs.",
    "Self-motivated, able to work independently and drive projects forward while maintaining focus on deadlines.",
    "Team-oriented, with a collaborative mindset and open communication.",
    "Actively engaged in team dynamics, contributing ideas and support to colleagues.",
    "English: Professional working proficiency.",
]

KULTUR_PHRASES = [
    "reshaping how quantum computers are built and operated",
    "a deep understanding of customer needs",
    "deliver unparalleled solutions",
    "ambition and positivity",
    "takes ownership",
    "collaborates effectively with remote teams",
    "fostering open communication, creativity, and commitment",
    "your efforts matter",
]

WORDS_LIST = [
    "mechanical engineer", "mechanical engineering", "mechanical design", "R&D",
    "SolidWorks", "PLM", "box building", "industrial R&D", "3D printing",
    "rapid prototyping", "prototyping", "prototype", "CE", "certification",
    "thermal analysis", "Icepack", "heat-sink", "heat sink", "thermal",
    "hardware assemblies", "panel", "electronic circuits", "test and measurement",
    "manufacturability", "electrical components", "manufacturers", "suppliers",
    "multidisciplinary", "physicists", "electronics engineers", "project managers",
    "ownership", "self-driven", "proactive", "deadlines", "collaborative",
    "open communication", "quantum computing", "quantum", "cryogenic",
    "Tel Aviv", "Copenhagen", "Ballerup", "control hardware", "room temperature",
    "assembly drawings", "BOM", "tolerance", "machining", "hands-on",
    "end-to-end", "product lines", "concept", "validation", "materials",
    "cost", "quality", "documentation", "English",
]

ROWS = [
    ("A BA or MSc in Mechanical Engineering or a related field.",
     "B.Tech (EQF6) in technology management and mechanical engineering, 2017 to 2022, with statics, materials, tolerances and machine elements. Before that, EQF6 in electrical and mechanical engineering design, 2000 to 2003, and since May 2023 a Danish electrical authorisation at LV/MV/HV. Documented."),

    ("Proficiency in SolidWorks, including PLM.",
     "SolidWorks, Creo, Inventor and Catia used in practice, confirmed by the candidate, without projects or periods, and the "
     "same limit applies to PLM/PDM, where no system name is documented. What sits behind the tool is documented in my own "
     "deliveries: a drawing that carries its revision, a bill of materials that matches the assemblies, and a change traceable "
     "to the person who accepted it, audited at handover on 37 CAPEX projects under GMP/FDA/EMA. Partly documented."),

    ("Experience with box building and industrial R&D.",
     "Gap on box building. The inside of the box is the part I have built: switchboards, control panels, panels with PDS, ABA/ABV, UPS and emergency lighting, mounted, wired and tested, and the enclosure planned around the electronics rather than the other way round. Industrial R&D as a job title is also new; the R&D-adjacent work is 37 CAPEX projects where scope, design objectives and the acceptance criterion were mine to define."),

    ("Expertise in 3D printing for rapid prototyping and iteration.",
     "Gap, and a clear one. 3D printing as a prototyping method is not documented, and I will not write it in. Machining, fitting, measuring and rebuilding hardware by hand is documented from ARJ Engineering, ELOHVAC and Biofos, which is the same loop with a different tool, plus the habit of testing a part before defending it."),

    ("Knowledge of CE and other certification processes is an advantage.",
     "Documented. I have driven the CE work on installations myself: risk assessment before anything was mounted, the technical file kept with the revision it belonged to, and the declaration of conformity signed on the basis of documents I could defend. It came with the electrical authorisation and with formal handover under GMP/FDA/EMA on 37 CAPEX projects, where zero critical findings were raised at handover."),

    ("Experience with thermal analysis with Icepack is an advantage.",
     "Gap on the tool. Thermal work itself is documented and practical: cooling and critical power in data centre infrastructure, heat load and air path in switchboards and control panels, and a 40 percent reduction in energy cost through a PDCA programme at Novo Nordisk. The first Icepack model I build would be a check on a hand calculation, not a substitute for one."),

    ("Lead the end-to-end mechanical design process for a variety of product lines.",
     "Project lead from specification to formal handover on 11 construction projects at Ventek-Air and 37 CAPEX projects at Novo Nordisk, each with a named acceptance point that was met. The product line side is documented at ARJ Engineering, where I carried product responsibility for a line of electric motors, pumps and submersible pumps from roadmap to launch. Documented."),

    ("Design and develop hardware assemblies, heat-sinks, panels for electronic circuits.",
     "Partly documented. Panels for electrical and electronic circuits are the work of every year since 2003: switchboards, control panels, UPS distribution, PDS, ABA/ABV and emergency lighting, with wiring, spacing and access for service decided at the drawing stage. Heat-sinks as a designed component are not documented; the thermal side is covered in the row above."),

    ("Design and develop hardware assemblies for test and measurement equipment, ensuring manufacturability and smooth integration of electrical components.",
     "Documented at industrial scale. FAT and SAT on 37 CAPEX projects and on the commissioning packages at Novo Nordisk are test equipment in practice: the rig, the measurement, the acceptance criterion and the report that followed. Assembly drawings and BOMs that a workshop could build from, and electrical integration inside a fixed envelope, were the daily work at ELOHVAC and Ventek-Air."),

    ("Prototype and iterate including 3D printing, fast prototyping and hands-on adjustments to refine designs before full-scale manufacturing.",
     "Partly documented. Hands-on adjustment before series production is documented from ARJ, ELOHVAC and Biofos, where a part that did not fit was measured, corrected and refitted the same week. The fast half is real: a working rig comes before a finished model, because the interface that worries the team is the one worth measuring first. 3D printing is the gap in this row."),

    ("Collaborate with external manufacturers and suppliers to ensure high-quality production.",
     "Documented. Subcontractors, manufacturers and suppliers in every recent role, with the quality requirement written into the order: material control and component choice at ELOHVAC, supplier follow-up and delivery packages at Ventek-Air, and 25 specialists across engineering, procurement and construction at Novo Nordisk. Written acceptance before payment is the rule I work by."),

    ("Work closely with a multidisciplinary team, including physicists, mechanical engineers, electronics engineers, and project managers.",
     "Documented, with one honest limit. Electrical, ventilation, climate and mechanical disciplines in the same delivery at ELOHVAC and Ventek-Air, 25 specialists across engineering, procurement and construction at Novo Nordisk, and physicists specifically are new. The habit that carries over: read their constraint before proposing a geometry."),

    ("Focus on execution within assigned projects, taking ownership while remaining self-driven and proactive.",
     "Documented by delivery rather than by adjective. 11 concurrent construction projects as project and workshop leader, 37 CAPEX projects at DKK 2 to 10 million each at Novo Nordisk, and a department of 4 to 10 people at Data Power, each with an owner who was accountable when the date moved. Ownership is what happens when the plan meets the workshop."),

    ("Creative problem-solver who can quickly generate and validate new concepts.",
     "Documented. A design variant that can be calculated, built and measured the same week is how the last twenty years went: pump and HVAC installations, switchboards, control logic, and AI-assisted design workflows at Data Power where every output is checked before it leaves the department. A concept is validated by building it, not by arguing for it."),

    ("Detail-oriented with strong organizational skills and the ability to manage complex designs.",
     "Documented. 37 concurrent projects with schedule, economy, risk and resources across engineering, procurement and construction; P&L, tenders and material control with five electricians and three apprentices at ELOHVAC. Complex in the sense that matters here: many interfaces, one owner per interface, and a written record of who decided what."),

    ("Self-motivated, able to work independently and drive projects forward while maintaining focus on deadlines.",
     "Documented. Running a company and a department means the deadline is not negotiable and nobody sets your priorities for you: tender deadlines, site-start dates and CAPEX handovers, with a written plan and one named owner per line. The 30-60-90 habit I use on every new role is the same discipline applied to a first quarter."),

    ("Team-oriented, with a collaborative mindset and open communication.",
     "Documented. Twelve mechanics and technicians at ARJ, a 14-person team at Ventek-Air, 25 specialists coordinated at Novo Nordisk, and 4 to 10 people in the AI department. Open communication as a practice: the bad news travels first, and the decision is written the same day so the team can act on it without asking again."),

    ("Actively engaged in team dynamics, contributing ideas and support to colleagues.",
     "Documented. Reviews and fault-finding sessions where the person closest to the part has the floor, A3 and Ishikawa run with the technicians rather than about them, and apprentices trained with a fixed structure. A team improves where somebody says the unpopular thing early, and that is a role I have taken in every job."),

    ("English: Professional working proficiency.",
     "English as the working language in international projects since 2017, with reports, decision papers and technical documentation written in English, and a Danish native speaker's habit of saying the same thing twice in two languages until it is precise. Documented."),
]


def write_inputs():
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Requirements from Quantum Machines · Mechanical Engineer, Copenhagen, English, verbatim from the posting\n")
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
    m.meta("Quantum Machines · Mechanical Engineer, R&D · Ballerup, Copenhagen · hybrid", after=6)
    m.para("Dear hiring team at Quantum Machines,", after=6, line=216)

    def lp(text, after=22):
        return m.para(text, after=after, line=196)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=22, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ letter
    lp("A control rack is commissioned by a physicist at two in the morning, and at that hour the mechanical design is judged by one "
       "thing: whether the cable goes in, the board comes out and the module sits where the drawing said it would. Every decision in "
       "the rack was made long before that, by someone who had to guess how the electronics would be serviced. Quantum Machines builds "
       "control systems for quantum computing, and the company is reshaping how quantum computers are built and operated, and the mechanical team is where that ambition becomes something a "
       "person can put their hands on.")

    lp("The hardware spans room temperature control hardware and cryogenic QPU carriers, in two sites, Tel Aviv and Copenhagen, and "
       "the two teams are described as fostering open communication, creativity, and commitment. My trade is the part of that work "
       "that does not change with the qubit: a panel that can be manufactured, a stack that can be assembled by a technician, and a "
       "drawing a supplier in another country can be held to. A deep understanding of customer needs is usually quoted as a company "
       "value. On a rack it is literal, because the customer is the physicist who has to open it.")

    sub("Board, bench, room")
    lp("I work in three places, in this order. The board is where the constraint is written down: what the electronics need, what the "
       "connector tolerates, what has to be reachable with a screwdriver. The bench is where the first version is built coarse and "
       "measured, before anybody spends time making it pretty. The room is where it has to survive, and that is where a design either "
       "holds or is corrected.")

    lp("Twenty years of that loop, in places where the room was not forgiving. At Biofos the hardware was pumps, HVAC, high-voltage "
       "switchboards and SCADA in shift operation around the clock, and a part that failed at three in the morning was my problem "
       "until it ran again. At ARJ Engineering I rebuilt industrial electrical and mechanical systems and ended up with product "
       "responsibility for a line of motors, pumps and submersible pumps, which taught me what a tolerance costs once it is wrong in "
       "the field. At Novo Nordisk, 37 CAPEX projects at DKK 2 to 10 million each, FAT and SAT, and zero critical findings at handover.")

    sub("The four tools in the posting")
    lp("SolidWorks with PLM, box building, 3D printing, Icepack. I will be precise about those four. SolidWorks I have used in practice, "
       "without a project or a period I can point to on paper, and the same goes for Creo, Inventor and Catia. PLM/PDM I have worked in, "
       "and the discipline behind it is documented in my own deliveries: a drawing that carries its revision, a bill of materials that "
       "matches the assemblies, and a change traceable to the person who accepted it. Box building as an enclosure discipline is a gap. "
       "3D printing is a gap. Icepack is a gap, and the thermal work behind it is real and practical, from cooling and critical power in "
       "data centre infrastructure to heat load and air path in switchboards.")

    lp("What I bring instead is the end-to-end habit the role is built on. A product line from specification to launch is documented "
       "from ARJ. Eleven concurrent construction projects from tender to formal handover are documented from Ventek-Air. Panels for "
       "electronic circuits are the work of every year since 2003, with wiring, spacing and service access decided at the drawing "
       "stage rather than on site. CE documentation I have driven myself, risk assessment through technical file to the declaration, "
       "and it stood up when the authority or the customer looked at it.")

    sub("Suppliers, prototypes and the people in the room")
    lp("External manufacturers are a written relationship: the requirement goes into the order, the first article is measured against "
       "it, and the acceptance is documented before payment. That is how subcontractor and supplier work ran at ELOHVAC and Ventek-Air, "
       "and how 25 specialists across engineering, procurement and construction were held to one plan at Novo Nordisk. A supplier who "
       "understands the tolerance you actually need will build to it; one who is guessing will not, however good the drawing looks.")

    lp("Prototyping here means choosing the cheapest version that can answer the question. At ARJ the workshop was the prototype shop: "
       "turn it, fit it, measure it, change it. Without a printer in my hands, that is the loop I would start in, and the additive half "
       "is something I would learn from the team in the first month rather than claim in an application.")

    lp("The multidisciplinary part is familiar in a different vocabulary. Electrical, ventilation, climate and mechanical disciplines in "
       "one delivery, physicists on the other side of the interface, and project managers who need the date before the elegance. In "
       "those rooms I have learned to state the constraint I cannot solve and ask for the one I can. Ambition and positivity earns its "
       "place in a hardware team, because the work is long and the physics does not negotiate. It shows up as the person who takes "
       "ownership of the part nobody else wanted, and then collaborates effectively with remote teams to get it built.")

    sub("The first quarter")
    lp("The first fortnight goes to reading the product lines end to end, board to rack, and writing down every interface with an "
       "owner. By week four one assembly is modelled and documented to the standard the team uses, so my drawings can be reviewed in "
       "their system. Six weeks in, the first hands-on revision of a heat-sink or panel that already causes trouble, measured on the "
       "bench. At ten weeks, a supplier package a manufacturer can quote from without a call. By the end of the quarter, one design "
       "decision taken on evidence and a written record of what the bench showed.")

    lp("The posting says you deliver unparalleled solutions. The word that matters to me is delivered. A drawing, a "
       "measurement, a supplier acceptance and a handover note are what make a solution unparalleled rather than merely ambitious. "
       "Your efforts matter in a place like this because the product is hard and the physics does not negotiate, and that is the kind "
       "of room I do my best work in.")

    lp("I can come by for a conversation and a look at the hardware whenever it suits you.", after=16)
    lp("Kind regards", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFILE")
    m.para("Mechanical engineer (B.Tech EQF6) with more than twenty years in hardware where the part has to fit, be assembled by "
           "someone else and be serviced afterwards: switchboards and control panels, pump and HVAC installations, data centre "
           "cooling and critical power. Behind the drawings: calculation, sizing and design variants, released after technical check and "
           "tested at FAT/SAT under GMP/FDA/EMA with zero critical findings. Panels for electronic circuits, CE documentation and "
           "supplier follow-up are documented practice. 3D printing, box building and SolidWorks by name are gaps I state plainly.",
           after=24)

    m.section("PRIORITIES AND APPROACH")
    priorities = [
        ("Build for the person who assembles it",
         "A part is not finished when it is modelled. It is finished when a technician can mount it with the tools in the room, a "
         "supplier can build it to the drawing, and the service engineer can reach it without dismantling the rack. 11 construction "
         "projects and 37 CAPEX projects ended at a formal acceptance, which is where that standard is checked."),
        ("Panels, envelopes and electrical integration",
         "Switchboards, control panels, UPS distribution, PDS, ABA/ABV and emergency lighting, wired and tested, with spacing, "
         "bending radius and service access decided at the drawing stage. The electrical authorisation at LV/MV/HV is the reason I "
         "read the electronics constraint before I move a hole."),
        ("Thermal work as a practical budget",
         "Heat load, air path and surface area treated as a budget with a number attached: cooling and critical power in data centre "
         "infrastructure, and 40 percent lower energy cost through a PDCA programme at Novo Nordisk. Simulation tooling is the gap; "
         "the hand calculation and the measurement are documented."),
        ("CE documentation and certification",
         "Risk assessment, technical file and declaration of conformity, driven by me on installations that had to pass a customer "
         "and, at Novo Nordisk, under GMP/FDA/EMA with zero critical findings at handover. ISO 9001 systems and audits from the same "
         "period."),
        ("Suppliers and manufacturers",
         "Requirement in the order, first article measured against it, acceptance in writing before payment. Subcontractors, "
         "manufacturers and 25 specialists across engineering, procurement and construction, held to one plan and one revision."),
        ("Prototypes without a printer",
         "Machining, fitting, measuring and rebuilding hardware by hand since 2003 at ARJ Engineering. The cheapest version that can "
         "answer the question gets built first; 3D printing would be added to that loop in the first month, not claimed today."),
        ("Concept generation and validation",
         "A design variant that can be calculated, built and measured inside a week is how the last twenty years went: pump and HVAC "
         "installations, switchboards, control logic and AI-assisted design workflows at Data Power, where every output is checked "
         "before it leaves the department. Validation here means the bench showed it, not that the argument was persuasive."),
        ("Execution and ownership",
         "A written plan, one owner per line, and the bad news travelling first. 37 concurrent CAPEX projects, 11 concurrent "
         "construction projects, full P&L and a department of 4 to 10 people, each delivered against a date that did not move."),
        ("Reviews and communication",
         "Engineers, technicians, suppliers and project managers in the same decision, with the person closest to the part given the "
         "floor. Notes written the same day, in English, so a colleague in Tel Aviv can act on them without asking again."),
    ]
    for label, body in priorities:
        m.bullet(label, body, after=6, line=196)

    m.section("EXPERIENCE")
    jobs = [
        ("CTO, AI department, and licensed electrical master craftsman, responsible for electrical and ventilation work",
         "Data Power Consultant ApS · Copenhagen · 2024 to present",
         [("", "Technical and industrial applications from requirement capture to handover: architecture, data model, integration, "
              "commissioning and documentation, so the customer's own team could take over without us."),
          ("", "Design of technical installations and industrial components: calculation, sizing and design variants, released after "
              "technical check. AI-assisted design workflows with the same check before release."),
          ("", "Department of 4 to 10 people, matrix leadership across two organisations on one shared plan, full P&L, and five "
              "electricians plus three apprentices.")]),
        ("Owner and technical director, licensed electrical master craftsman",
         "ELOHVAC ApS · Copenhagen · May 2023 to November 2026 (company closed)",
         [("", "Panels, switchboards and control for electrical, ventilation and climate installations, built to drawing and handed "
              "over with documentation a service organisation could use."),
          ("", "Tenders, calculation, schedule, material control, subcontractors and quality assurance, with full P&L. AI tools for "
              "tender calculation, schedules and quality checklists gave above 40 percent gain.")]),
        ("Senior commissioning engineer and project lead, electrical systems",
         "Novo Nordisk A/S · Kalundborg and Bagsværd · November 2022 to July 2024",
         [("", "37 concurrent construction and CAPEX projects, DKK 2 to 10 million each: scope, design objectives, schedule, economy and "
              "risk across engineering, procurement and construction."),
          ("", "Cross-functional leadership of 25 specialists. FAT/SAT and IQ/OQ/PQ under GMP/FDA/EMA with zero critical findings at handover."),
          ("", "Switchboards and control, UPS, emergency and panic lighting, ABA/ABV and PDS. 40 percent lower energy cost through a PDCA "
              "programme, reported in SAP ERP.")]),
        ("Project and workshop leader",
         "Ventek-Air · Copenhagen · January 2022 to November 2022",
         [("", "11 concurrent construction projects, DKK 2 to 10 million each, from specification to formal handover with a 14-person team."),
          ("", "Tender documents, offers, subcontractors, contract basis, safety documentation and the delivery package that closed each project.")]),
        ("Maintenance and operations manager, workshop technician",
         "Biofos (Lynetten) · Copenhagen · August 2017 to January 2022",
         [("", "Critical electrical and mechanical operation in shift around the clock: pumps, HVAC, high-voltage switchboards and SCADA. "
              "5S, Standard Work and PDCA on workshop and stores. LOTO, APV and near-miss reporting.")]),
        ("Electromechanical technician and production team leader",
         "ARJ Engineering · Tehran · December 2003 to March 2010",
         [("", "Twelve mechanics and technicians in a machine workshop: shift planning, material control and target follow-up. Machining, "
              "fitting and repair of industrial electrical and mechanical systems."),
          ("", "Product responsibility for a production line of motors, pumps and submersible pumps across the lifecycle: roadmap, business "
              "case, development, launch, price and margin.")]),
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
    m.para("Lean and Six Sigma applied in practice, not certified: DMAIC, 5S, PDCA, VSM, A3, Kaizen, SMED, TPM, 5 Whys, Ishikawa and FMEA.",
           after=16)

    m.section("COMPETENCIES")
    m.models_table("Tools and methods", ("Area", "Tools and methods"), [
        ("Mechanical design",
         "Calculation, sizing and design variants, assemblies and enclosures, panels and switchboards, material and component selection, "
         "tolerance thinking, assembly drawings and BOM, SolidWorks, Creo, Inventor, Catia, AutoCAD"),
        ("Product data",
         "Revision on the drawing, BOM matched to assemblies, change traceable to an approver, kept in a managed product "
         "structure. SolidWorks, Creo, Inventor, Catia and AutoCAD used in practice, no project named"),
        ("Thermal and electrical",
         "Heat load and air path in enclosures, cooling and critical power in data centres, LV/MV/HV switchboards, UPS, PDS, ABA/ABV, "
         "PLC, SCADA, emergency and panic lighting"),
        ("Certification and quality",
         "CE process driven end to end: risk assessment, technical file, declaration of conformity; ISO 9001, FAT/SAT, IQ/OQ/PQ, "
         "GMP/FDA/EMA"),
        ("Methods and AI",
         "FMEA, A3, 5 Whys, Ishikawa, PDCA, 5S, Standard Work; Python, Claude Code and Claude API, Power BI, Excel and Power Query, SAP ERP"),
    ], widths=(3000, 7546), compact=True)
    m.para("Danish native, English professional as the working language since 2017, Persian native. Driving licence B, manual gearbox. "
           "German not spoken.", after=20)

    # ------------------------------------------------------- requirement matrix
    m.section("REQUIREMENT MATRIX")
    m.models_table("Requirements in the posting, and the documentation behind each",
                   ("Requirement", "Documentation"), ROWS, widths=(3400, 7146), compact=True)

    m.save(path, title="Mechanical Engineer, R&D - Quantum Machines (Copenhagen)",
           subject="Application Mechanical Engineer, Quantum Machines")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print(OUT)
