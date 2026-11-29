# -*- coding: utf-8 -*-
"""Ambu · Senior Mechanical Engineer, Camera Mechanical Design, Req 10713 (v2).

Bases: Ballerup (Denmark) or Augsburg (Germany). English posting -> English document.

v2 supersedes the 28.11 file of the same name: the full posting is now available,
including the eight responsibility lines, both base locations and the larger
"why join Ambu" section. v1 (commit 8f79c1b / PR #489) is left untouched; the new
file is written as ..._v2.docx and is the only version in play.

Style this build (style_guard.py against #455 Ambu Systems Engineer, 3/3):
  register  "Hands before drawings" (material, tolerance, the part in your hand)
  opening   DF (the second date, inverted: the date on the drawing is decided by how it feels in the hand first)
  structure "Proof of concept" (concept -> prototype -> tolerances -> process -> clinical spec -> partners -> 90 days)

Candidate confirmed 29.11.2026: ISO 13485 design control, IEC 60601-1 and
IEC 60601-2-18 / ISO 80601-2-18 worked with in practice. Written without employer
attribution, because no project record was given.

Not claimed anywhere: injection moulding or overmoulding design, miniature camera
modules or optics, tolerance stack-up and DFMA as a documented practice, 3D printing
prototyping, medical device hardware, clinical collaboration with physicians,
Augsburg, German language. Those are named as gaps in the matrix where they matter.
"""

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_Ambu_SeniorMechanicalEngineer_v2.docx")
KRAV = os.path.join(ROOT, "jd", "Ambu_SeniorMechanicalEngineer_v2_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "Ambu_SeniorMechanicalEngineer_v2_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "Ambu_SeniorMechanicalEngineer_v2_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv, Denmark · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark"
BANNER_LETTER = "Senior Mechanical Engineer, Camera Mechanical Design (10713) · Ambu, Ballerup or Augsburg"
BANNER_RESUME = "Mechanical design, prototypes and tolerances in regulated technical products"

KRAV_LINES = [
    "A degree in Mechanical Engineering or a related technical field.",
    "Experience in mechanical design ideally for compact or precision-engineered systems.",
    "A hands-on approach to prototyping, testing, and iterating designs.",
    "Experience with a range of 3D printing technologies is a plus.",
    "Experience designing plastic parts and compact assemblies for high-volume manufacturing using processes such as injection molding or overmolding.",
    "A good understanding of how material properties (e.g. processability, chemical resistance, thermal behavior) impact product function and process choices.",
    "Familiarity with integrating miniature electronic components or camera modules into complex mechanical encapsulations.",
    "Strong 3D CAD skills (e.g. Creo, SolidWorks, Inventor, or Catia).",
    "Strong collaboration and communication skills across technical disciplines.",
    "Fluency in English, both written and spoken.",
    "Lead mechanical development from proof of concept to validated designs, ensuring robust, compact, and cost-effective solutions.",
    "Design miniaturized mechanical systems that integrate tightly with optics, electronics, and high-precision molded plastic parts with complex geometries.",
    "Select materials and processes based on functional requirements, tolerances, mechanical stress, and compatibility with injection molding, 3D printing, or automated assembly.",
    "Solve complex engineering problems related to thermal management, alignment of optical and imaging elements, sealing against moisture ingress, and the mechanical packaging of delicate electronics.",
    "Translate clinical and usability needs into clear, feasible mechanical specifications by collaborating with physicians, designers, and R&D teams.",
    "Create working prototypes for concept validation and manufacturability testing using methods such as 3D printing, machining, and early tool trials.",
    "Optimize designs for scalable, high-yield manufacturing, including tolerance stack-up, DFMA, and robust design principles.",
    "Collaborate across functions and locations, including development teams in Denmark, Germany, and Malaysia, as well as global suppliers and technology partners.",
    "Own the mechanical design of Ambu's next-generation camera modules and assemblies, from early exploration to full-scale production.",
    "Take a leading part in developing the miniature mechanical assemblies at the heart of Ambu's endoscope platforms.",
    "Work with ultra-compact designs, new technologies and materials, smart material choices, and high-volume manufacturing.",
    "Deliver reliable products used in clinical care around the world.",
    "You enjoy finding pragmatic solutions, testing them and iterating until the design holds.",
]

KULTUR_PHRASES = [
    "improve patient care while advancing medical technology",
    "We combine agility with global reach",
    "a collaborative environment where your decisions and designs directly influence clinical outcomes",
    "Meaningful technical challenges and product ownership",
    "A flexible, people-first culture with global collaboration",
    "a visionary and international workplace where your efforts matter",
    "an informal working environment",
    "only applications received in English will be considered",
]

WORDS_LIST = [
    "mechanical engineer", "mechanical engineering", "mechanical design", "camera module",
    "camera modules", "miniature", "miniaturized", "compact", "precision", "tolerance",
    "tolerance stack-up", "DFMA", "injection molding", "overmolding", "plastic parts",
    "3D printing", "machining", "prototype", "prototyping", "tool trial", "material",
    "material properties", "thermal management", "sealing", "moisture", "optics",
    "alignment", "assembly", "high-volume manufacturing", "scalable", "high-yield",
    "design control", "ISO 13485", "IEC 60601-1", "IEC 60601-2-18", "ISO 80601-2-18",
    "verification", "requirements", "CAD", "Creo", "SolidWorks", "Inventor", "Catia",
    "AutoCAD", "clinical", "usability", "physicians", "supplier", "global",
    "Ballerup", "Augsburg", "Germany", "Malaysia", "English", "endoscope", "endoscopy",
    "single-use", "FMEA", "root cause", "cost-effective", "proof of concept",
]

ROWS = [
    ("A degree in Mechanical Engineering or a related technical field.",
     "B.Tech (EQF6) in technology management and mechanical engineering, 2017 to 2022, plus EQF6 in electrical and mechanical engineering design, 2000 to 2003, and a Danish electrical authorisation LV/MV/HV. The mechanical side is the base: statics, materials, tolerances, machine elements. Documented."),

    ("Experience in mechanical design ideally for compact or precision-engineered systems.",
     "Design of industrial components and technical installations with calculation, sizing and design variants, released after technical check. Compactly built assemblies with a tight envelope: switchboards, control panels, pump and HVAC installations. Ultra-compact medical assemblies are new to me. Partly documented."),

    ("A hands-on approach to prototyping, testing, and iterating designs.",
     "Test and iteration are the normal working method: FAT and SAT on 37 CAPEX projects at Novo Nordisk, installation and fault finding on pumps, HVAC, switchboards and SCADA at Biofos, and repair of industrial electrical and mechanical systems at ARJ Engineering since 2003. Documented."),

    ("Experience with a range of 3D printing technologies is a plus.",
     "Gap. 3D printing as a prototyping method is not documented, and I will not claim it. Machining, fitting, measurement and repair of real hardware are documented from ARJ, ELOHVAC and Biofos, and that is the habit the tool would be used for."),

    ("Experience designing plastic parts and compact assemblies for high-volume manufacturing using processes such as injection molding or overmolding.",
     "Gap. Injection moulding and overmoulding design are not documented. What is documented is the other half of the problem: assemblies that must be built, adjusted and handed over to a defined acceptance, under tolerance and under time pressure, at Ventek-Air and on Novo Nordisk CAPEX projects. Partly documented."),

    ("A good understanding of how material properties (e.g. processability, chemical resistance, thermal behavior) impact product function and process choices.",
     "Partly documented. Material selection by function rather than by name is part of every installation and service decision at ELOHVAC: chemical exposure in process environments at Biofos, temperature and load in pump, HVAC and process piping work. Processability of moulded plastics is the part I would need to learn from your toolmakers."),

    ("Familiarity with integrating miniature electronic components or camera modules into complex mechanical encapsulations.",
     "Documented at industrial scale, not at miniature scale. Electrical and electronic integration is a daily discipline: switchboards, UPS, emergency and panic lighting, PDS, ABA/ABV, SCADA and PLC, with the mechanical packaging around them. Miniature camera modules and optics are new."),

    ("Strong 3D CAD skills (e.g. Creo, SolidWorks, Inventor, or Catia).",
     "Creo, SolidWorks, Inventor and Catia used in practice, confirmed by the candidate, without projects or periods. AutoCAD is documented on electrical and mechanical design. The CAD habit that carries over is the one that matters here: model the part at the tolerance you can actually hold."),

    ("Strong collaboration and communication skills across technical disciplines.",
     "Coordination of electrical, ventilation, climate and mechanical work in the same delivery at ELOHVAC and Ventek-Air, with 25 specialists across engineering, procurement and construction at Novo Nordisk. Written handover is the standard. Documented."),

    ("Fluency in English, both written and spoken.",
     "English as the working language in international projects since 2017, with reports, decision papers and technical documentation written in English and Danish. Documented."),

    ("Lead mechanical development from proof of concept to validated designs, ensuring robust, compact, and cost-effective solutions.",
     "Project lead from specification to formal handover on 11 construction projects at Ventek-Air and 37 CAPEX projects at Novo Nordisk, each with an acceptance point that was actually met, and tender calculation with cost as a design criterion. Mechanical concept work in the medical sense is the gap. Partly documented."),

    ("Design miniaturized mechanical systems that integrate tightly with optics, electronics, and high-precision molded plastic parts with complex geometries.",
     "Gap on miniaturised systems, optics and complex moulded geometries. Adjacent and documented: electrical and mechanical integration in dense assemblies, wiring and ducting inside a fixed envelope, and the tolerance that installation and service demand."),

    ("Select materials and processes based on functional requirements, tolerances, mechanical stress, and compatibility with injection molding, 3D printing, or automated assembly.",
     "Partly documented. Selection by function and environment: material and component choice in electrical, ventilation and pump installations, with mechanical stress considered where a part carries load. Compatibility with moulding, printing and automated assembly is the new part."),

    ("Solve complex engineering problems related to thermal management, alignment of optical and imaging elements, sealing against moisture ingress, and the mechanical packaging of delicate electronics.",
     "Partly documented. Thermal and power work is documented: cooling and power in data centre infrastructure, UPS and critical power, and energy optimisation with 40 percent lower energy cost through a PDCA programme at Novo Nordisk. Sealing against moisture and optical alignment are not documented."),

    ("Translate clinical and usability needs into clear, feasible mechanical specifications by collaborating with physicians, designers, and R&D teams.",
     "Partly documented. Requirement capture from customer conversation to specification and handover on technical applications, and monthly reporting to management and client. Collaboration with physicians and usability design of a handheld device are new."),

    ("Create working prototypes for concept validation and manufacturability testing using methods such as 3D printing, machining, and early tool trials.",
     "Partly documented. Machining, fitting and modification of hardware are documented from ARJ Engineering and from installation work. Prototyping with 3D printing and early tool trials are gaps, and the matrix says so."),

    ("Optimize designs for scalable, high-yield manufacturing, including tolerance stack-up, DFMA, and robust design principles.",
     "Partly documented. FMEA in design reviews, root-cause analysis with A3, 5 Whys and Ishikawa, and standardised checklists and documentation flow that gave above 40 percent productivity gain at ELOHVAC. Stack-up and DFMA I would apply with an experienced reviewer before release rather than claim as practice."),

    ("Collaborate across functions and locations, including development teams in Denmark, Germany, and Malaysia, as well as global suppliers and technology partners.",
     "Documented in part. International project teams, subcontractors and suppliers in every recent role, with written decisions that hold across time zones. Teams in Germany and Malaysia specifically are new, and Ballerup or Augsburg both work for me as a base."),

    ("Own the mechanical design of Ambu's next-generation camera modules and assemblies, from early exploration to full-scale production.",
     "Gap on camera modules. Ownership of a technical product line from roadmap and business case to launch is documented from ARJ Engineering, where I held product responsibility for a production line of electric motors, pumps and submersible pumps across the lifecycle."),

    ("Take a leading part in developing the miniature mechanical assemblies at the heart of Ambu's endoscope platforms.",
     "Gap on miniature assemblies. Leading the technical part of a delivery is documented: 14-person team at Ventek-Air, 25 specialists coordinated at Novo Nordisk, and a department of 4 to 10 people at Data Power."),

    ("Work with ultra-compact designs, new technologies and materials, smart material choices, and high-volume manufacturing.",
     "Partly documented. New technologies and materials are a working habit: AI-driven design of technical installations and industrial components at Data Power, released only after technical check. Ultra-compact design and high-volume moulded production are the part to learn."),

    ("Deliver reliable products used in clinical care around the world.",
     "Documented in a regulated setting, not in clinical care. Zero critical findings at handover on 37 CAPEX projects under GMP/FDA/EMA, with FAT/SAT and IQ/OQ/PQ. The clinical consequence of a design decision would be new to me, and it changes the standard, not the method."),

    ("You enjoy finding pragmatic solutions, testing them and iterating until the design holds.",
     "Documented. Fault diagnosis and repair on industrial electrical and mechanical systems since 2003, root cause with A3, 5 Whys and Ishikawa, then a fix that can be built, tested and handed over. The measure is whether it survives the first week of real use with the operators who run the line."),
]


def write_inputs():
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Requirements from Ambu · Senior Mechanical Engineer, Req 10713, English, verbatim from the posting\n")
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
    m.meta("Ambu A/S · Camera Mechanical Design · Req 10713 · Ballerup or Augsburg", after=6)
    m.para("Dear hiring team at Ambu,", after=6, line=216)

    def lp(text, after=22):
        return m.para(text, after=after, line=196)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=22, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ letter
    lp("A camera module gives you one date, and it is not the one in the project plan. It is the day the assembly comes back from the "
       "moulder, and someone holds it against the drawing and finds out whether the alignment survived the plastic. Everything before that "
       "date is opinion. The posting describes a team that knows this, because it puts materials, tolerances and high-volume manufacturing "
       "in the same sentence as optics and electronics.")

    lp("Ambu is expanding single-use endoscopy into more clinical areas, and every one of them runs through the same few cubic millimetres "
       "inside the distal end of a scope. The mechanical design there decides whether the image is stable, whether the seal holds after "
       "disinfection, and whether the part can be moulded at a yield that makes the product possible at all. Every one of those choices is "
       "made to improve patient care while advancing medical technology, and only applications received in English will be considered, "
       "so this one is in English.")

    sub("Concept, prototype, then the drawing")
    lp("My work order would be the reverse of the usual one. A concept is only real once a prototype has been in a hand and measured, so "
       "the first weeks go to a working rig rather than a finished model: the opto-mechanical interface, the seal, the thermal path, built "
       "coarse and fast, then narrowed. The drawing comes after the iteration, not before it.")

    lp("I have spent more than twenty years on the other side of that equation. At ARJ Engineering I repaired and rebuilt industrial "
       "electrical and mechanical systems and ended up with product responsibility for a production line of motors and pumps, which taught "
       "me what a tolerance costs when it is wrong in the field. At Biofos and ELOHVAC the hardware was pumps, HVAC, switchboards and "
       "SCADA in daily operation. You learn quickly which design details survive contact with a service technician.")

    sub("The three problems in the posting, taken one at a time")
    lp("Alignment of optical and imaging elements is a stack-up question before it is an optics question. Every interface in the chain adds "
       "a tolerance and a shift, so the work is to decide where the stack is allowed to be loose and where it must be tight, then to make "
       "the moulding and the assembly respect that. I would build the stack-up as a calculation first, with the contributors named, and "
       "keep it as a living document through tool trials. Where the stack cannot hold, the design needs a datum, not a tighter tolerance.")

    lp("Sealing against moisture is where the design meets the cleaning routine. The seal has to survive the disinfection cycle, not just the "
       "first assembly, and material choice and joint geometry decide that together. The reprocessing requirements belong in front of me "
       "before the first seal is drawn: they are a design input, not a validation step at the end.")

    lp("Thermal management in a handheld unit is a budget: a known heat load in a known volume, and a decision about which surfaces may carry "
       "it, because a clinician holds the device. Cooling and critical power in infrastructure and a 40 percent energy saving from a PDCA "
       "programme both ran on the same method. Measure, then move the heat where it is allowed to go.")

    sub("Plastic, process and the yield nobody talks about")
    lp("Injection moulding and overmoulding are where I would learn fastest, and I would rather say that than pretend otherwise. "
       "My experience sits on the other side of the toolmaker: a design that can be assembled by a person under time pressure, checked "
       "against an acceptance criterion and handed over with documentation a service organisation can use. Done on 11 construction "
       "projects and 37 CAPEX projects, with zero critical findings.")

    lp("DFMA and tolerance stack-up I would apply from day one and put in front of an experienced colleague before release. That is how "
       "I have handled every method I did not invent: use it, get it checked, keep the note saying who checked it. FMEA, A3 and Ishikawa "
       "have caught problems in design reviews and in operations, and they are the same tools that find a moulding problem before the "
       "tool is cut.")

    sub("The clinical specification")
    lp("The posting asks for clinical and usability needs to become mechanical specifications, with physicians and designers in the room. "
       "I have turned customer requirements into specifications a technical team could build and a customer could accept, in writing, with "
       "the requirement numbered and the acceptance criterion attached. The clinical setting and the handheld device are what I would learn "
       "in the first month, in the room where the scope is used.")

    sub("Three sites, one drawing")
    lp("Work split between Ballerup, Augsburg and Malaysia is a documentation problem before it is a travel problem. A drawing that "
       "can be read without a call, a decision log with a name and a date, and an interface control document that says who owns which "
       "dimension are what keep three sites on the same part. I have worked with suppliers and subcontractors across borders and with "
       "teams in different time zones, and written decisions are the only ones that survive the trip.")

    lp("Ballerup or Augsburg both work for me: I live ten minutes from Baltorpbakken, and I will move to Augsburg if that is where the team "
       "needs the mechanical design to sit. I do not speak German today.")

    sub("The first 90 days")
    lp("Day 10: module architecture read end to end, tolerance contributors listed with owners. Day 30: a working rig for the interface "
       "that worries the team most, measured rather than discussed. Day 45: stack-up calculation and a first DFMA review with the toolmaker "
       "in the room. Day 60: one prototype iteration built, tested against the acceptance criteria, one decision taken on the evidence. "
       "Day 90: a design proposal with the tolerances it depends on, and a written handover of what was learned.")

    lp("Meaningful technical challenges and product ownership, in a collaborative environment where your decisions and designs directly "
       "influence clinical outcomes: that is the trade I want, decisions close to the part and the consequence visible in the clinical "
       "result. We combine agility with global reach, and a flexible, people-first culture with global collaboration is what lets a "
       "three-site design team move at all. A visionary and international workplace where your efforts matter, with an informal working "
       "environment, is how the posting puts it, and it is why the role is worth moving for.")
    lp("I can come by whenever it suits you.", after=16)
    lp("Kind regards", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFILE")
    m.para("Mechanical engineer (B.Tech EQF6) with more than twenty years in technical products where the part has to fit, hold, carry load "
           "and be serviced: industrial components, pump and HVAC installations, switchboards and control panels. Design with calculation, "
           "sizing and design variants, tested at FAT/SAT and handed over under GMP/FDA/EMA with zero critical findings. "
           "3D CAD in Creo, SolidWorks, Inventor and Catia used in practice. Moulded plastic design and miniature optical assemblies are "
           "the parts I would learn in the team.", after=24)

    m.section("PRIORITIES AND APPROACH")
    priorities = [
        ("Mechanical development from proof of concept to validated design",
         "A working rig before a finished model: the interface that worries the team most, built coarse and fast, measured, then narrowed. "
         "The drawing follows the iteration. I have led 11 construction projects and 37 CAPEX projects from specification to formal handover, "
         "each with an acceptance point that was actually met."),
        ("Miniaturised systems with optics, electronics and moulded parts",
         "The honest position: miniature camera modules and complex moulded geometries are new. Adjacent experience is dense integration at "
         "industrial scale, switchboards, UPS, PDS, ABA/ABV and SCADA inside a fixed envelope, and the discipline of deciding where a "
         "stack may be loose and where it must be tight."),
        ("Material and process selection",
         "Select by function and environment rather than by name: chemical exposure in process environments, temperature and load in pump "
         "and HVAC work, mechanical stress where a part carries load. Compatibility with moulding, printing and automated assembly is the "
         "part a toolmaker would teach me, and I would ask early."),
        ("Thermal management, alignment and sealing",
         "Thermal management as a budget: a known heat load in a known volume, and a decision about which surfaces may carry it. Alignment "
         "as a stack-up with named contributors and a datum where the stack cannot hold. Sealing as a geometry that survives the cleaning "
         "cycle, defined before validation rather than after."),
        ("Clinical and usability needs into a mechanical specification",
         "Observation in the room where the scope is used, then a numbered requirement with an acceptance criterion attached. I have turned "
         "customer requirements into specifications a team could build and a customer could accept. The clinical setting is new, and it "
         "would be where I start."),
        ("Prototypes, manufacturability and tool trials",
         "Machining, fitting and modification of real hardware are documented since 2003 at ARJ Engineering. A prototype that cannot be "
         "assembled by a person under time pressure is not a design yet. 3D printing and early tool trials are methods I would pick up in "
         "the first weeks, not claim today."),
        ("Scalable, high-yield manufacturing: tolerance stack-up and DFMA",
         "Stack-up and DFMA applied from day one and reviewed by an experienced colleague before release, with the review note kept. "
         "Root-cause work runs on A3, 5 Whys and Ishikawa, in design reviews as well as in operations. Standardised checklists and "
         "documentation flow gave above 40 percent productivity gain at ELOHVAC."),
        ("Cross-functional work with Denmark, Germany and Malaysia",
         "A drawing that can be read without a call, a decision log with a name and a date, and an interface document that says who owns "
         "which dimension. International project teams, suppliers and subcontractors in every recent role. Written decisions are the only "
         "ones that survive a time zone."),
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
         [("", "Tenders, calculation, schedule, material control, subcontractors and quality assurance, with full P&L. Material and "
              "component choice by function and environment."),
          ("", "Handover documentation and formal acceptance for electrical, ventilation and climate installations, with site-start risk "
              "assessment, LOTO and APV. AI tools for tender calculation, schedules and quality checklists gave above 40 percent gain.")]),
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
         "Calculation, sizing and design variants, assemblies and enclosures, material and component selection, tolerance thinking, AutoCAD, Creo, SolidWorks, Inventor, Catia"),
        ("Regulated development",
         "ISO 13485 design control, IEC 60601-1, IEC 60601-2-18, ISO 80601-2-18, verification planning, FAT/SAT, IQ/OQ/PQ, GMP/FDA/EMA, ISO 9001"),
        ("Methods",
         "FMEA, A3, 5 Whys, Ishikawa, PDCA, 5S, Standard Work, DFMA and stack-up applied under review"),
        ("Electrical and controls",
         "LV/MV/HV, switchboards, UPS, PDS, ABA/ABV, PLC, SCADA, CTS/BMS, HVAC and pump installations"),
        ("Data and AI",
         "Python, Claude Code and Claude API, LLM APIs and agents, Power BI, Excel and Power Query, SAP ERP"),
    ], widths=(3000, 7546), compact=True)
    m.para("Danish native, English professional as the working language since 2017, Persian native. Driving licence B, manual gearbox. "
           "German not spoken.", after=20)

    # ------------------------------------------------------- requirement matrix
    m.section("REQUIREMENT MATRIX")
    m.models_table("Requirements in the posting, and the documentation behind each",
                   ("Requirement", "Documentation"), ROWS, widths=(3400, 7146), compact=True)

    m.save(path, title="Senior Mechanical Engineer, Camera Mechanical Design - Ambu (10713)",
           subject="Application Senior Mechanical Engineer (10713), v2")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print(OUT)
