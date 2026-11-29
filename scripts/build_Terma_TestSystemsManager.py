# -*- coding: utf-8 -*-
"""Terma A/S · Test Systems Manager, Space Electronics.

ENGLISH DOCUMENT. The posting is in English; every word of the document is
English except Danish proper nouns. Checked with scripts/language_check.py
--lang en before commit.

SAMME FIRMA: tredje Terma-ansøgning i serien (Maintenance & Tooling Manager
05.11.2026, Quality Manager 26.11.2026). Intet genbruges. Ny åbning, nyt
register, ny struktur. Ved Terma Quality Manager var registeret "Mission-critical
quality" og åbningen BG; her er det "The team is the instrument" og F.

Kontakt: opslaget angiver ikke et navn, kun Hiring Manager på kp@terma.com.
Adresseres "Dear Hiring Manager" som ved Terma QM 26.11.
Kun ansøgning via terma.com. Resume er påkrævet, brev er valgfrit.
"Applications will be processed continuously" - ingen frist.

Arbejdssted: ikke angivet i opslaget. Space-elektronik produceres i Lystrup
(Hovmarken 4, 8520 Lystrup), som er Termas HQ. Dokumentet skriver ikke en
adresse, det skriver "Lystrup" og lader det være et spørgsmål til samtalen,
som ved Terma 05.11.2026.

Brugerens valg 29.11.2026:
  1) "Byg ansøgningen, nævn godkendelsen åbent" - sikkerhedsgodkendelsen
     adresseres i brevet og i matrixen som villighed og som de fakta der kan
     skrives: dansk permanent opholdstilladelse og bosat/arbejdet i Danmark
     siden 2010. Ingen påstand om at kravet er opfyldt. Iransk statsborgerskab
     nævnes ikke i brevet (bindende fra 26.11.2026), men står i researchnotens
     tjekpunkter.
  2) "Ja, jeg har lavet verifikation og test af udstyr" - skrives som praksis
     via FAT/SAT, IQ/OQ/PQ og idriftsættelse, som allerede er i kanon.

Stil dette byg (style_guard.py mod #460, 3/3):
  register  "The team is the instrument"
  åbning    F (konsekvensen: fejlen viser sig et helt andet sted)
  struktur  "Architecture, verification, non-conformance, people"

HULLER, der står faktuelt i kravmatrixen:
  - Elektronikingeniøruddannelse: kanon har B.Tech maskinteknik/teknologiledelse
    + el- og maskinteknisk design + elautorisation. Ikke elektronik.
  - Hardware/software-testsystemer i udviklings-, produktions- eller
    verifikationsmiljø: kanon har FAT/SAT, IQ/OQ/PQ, idriftsættelse og
    verifikation af anlæg, ikke testsystemer for space-elektronik.
  - Rumfart/rum-elektronik: ingen erfaring i kanon.
  - People management: reelt og dokumenteret (5 elektrikere + 3 lærlinge i eget
    selskab, afdeling 4-10 i Data Power, 14-personers team i Ventek-Air,
    matrixledelse af 25 specialister).
"""

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_Terma_TestSystemsManager.docx")
KRAV = os.path.join(ROOT, "jd", "Terma_TestSystemsManager_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "Terma_TestSystemsManager_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "Terma_TestSystemsManager_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv, Denmark · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark"
BANNER_LETTER = "Test Systems Manager · Space Electronics · Terma, Lystrup"
BANNER_RESUME = "Technical leadership, verification and people in safety-critical engineering"

KRAV_LINES = [
    "Lead the technical architecture, design, and verification of test systems in close collaboration with Lead Solution Architects, while contributing to hardware design and verification activities where relevant",
    "Provide technical expertise to projects, supporting the resolution of non-conformances and contributing to future test system proposals, solutions, and cost estimates",
    "Lead, coach, and develop a team of engineers and technicians, setting clear priorities and ensuring alignment around shared objectives",
    "Drive continuous improvement of test systems and team performance through process optimization, training initiatives, and new tools and technologies",
    "Manage team resources, including hiring and allocation in collaboration with Project Managers and the Department Manager, while building strong stakeholder relationships and conducting key people management activities in line with the HR annual wheel",
    "A degree in Electronics Engineering or a similar relevant engineering discipline",
    "Experience working with hardware and software test systems in a development, production, or verification environment",
    "People management experience, including coaching, performance development, and team leadership",
    "Strong collaboration and stakeholder management skills, with the ability to build alignment across teams and functions",
    "A structured, quality-focused, and self-driven approach combined with strong communication skills",
    "Fluent in English both in writing and verbal at a professional level",
    "Confirm that you can obtain a security clearance by the Danish Defense Intelligence Service, and that all adults in your household are not posing any risk to the related risk-evaluation",
    "Have stayed within NATO/EU/MISWG countries for the last 7 years only interrupted by short stays abroad, meaning less than 6 months",
    "Have not committed serious criminal offences",
]

KULTUR_PHRASES = [
    "We care about the work we do and the people behind it",
    "Technical skills matter, but your mindset matters even more",
    "In our team we take pride in developing people and technology",
    "a collaborative and informal environment",
    "trust, collaboration, and knowledge sharing, where learning is embedded in everyday work",
    "We are all Terma - diverse in skills and equal in value",
    "great people, challenging tasks, and the opportunity to make an impact",
]

WORDS_LIST = [
    "Test Systems Manager", "test systems", "test system", "architecture",
    "design", "verification", "hardware", "software", "space electronics",
    "space", "aerospace", "defence", "satellite", "cleanroom",
    "Lead Solution Architects", "non-conformance", "non-conformances",
    "cost estimates", "proposal", "proposals", "continuous improvement",
    "process optimization", "training", "tools and technologies",
    "team resources", "hiring", "allocation", "Project Managers",
    "Department Manager", "stakeholder", "stakeholders", "HR annual wheel",
    "people management", "coaching", "performance development", "team leadership",
    "Electronics Engineering", "engineering", "quality-focused", "structured",
    "self-driven", "communication", "collaboration", "alignment",
    "English", "security clearance", "Danish Defense Intelligence Service",
    "NATO", "EU", "MISWG", "technicians", "engineers", "physicists",
    "Department", "leadership", "FAT/SAT", "IQ/OQ/PQ", "commissioning",
    "validation", "traceability", "documentation", "FMEA", "8D", "5 Whys",
    "A3", "PDCA", "5S", "ISO 9001", "GMP", "SAP", "PRINCE2",
    "Lystrup", "Terma",
]

ROWS = [
    ("Lead the technical architecture, design, and verification of test systems in close collaboration with Lead Solution Architects, while contributing to hardware design and verification activities where relevant",
     "Verification is the part of my work that has been signed off most often: FAT/SAT and IQ/OQ/PQ on 37 CAPEX projects under GMP/FDA/EMA with zero critical findings at handover, and commissioning of switchboards, UPS, emergency lighting, access control and PDS. I have written the acceptance criteria and then stood there while the equipment was measured against them. A test rig for space electronics is a new domain, and I say so, but the discipline of designing a verification that proves the claim rather than the intention is the same discipline I have used for two decades."),
    ("Provide technical expertise to projects, supporting the resolution of non-conformances and contributing to future test system proposals, solutions, and cost estimates",
     "Non-conformances were a normal working day in GMP production and in construction: deviation written up, root cause found with 5 Whys or Ishikawa, corrective action with an owner and a date, and verification that it worked. On cost estimates I have carried full P&L and written the tender, the calculation and the margin in my own company and in two others, so a proposal with a price on it is not new to me. What is new is the technical content of a space test system."),
    ("Lead, coach, and develop a team of engineers and technicians, setting clear priorities and ensuring alignment around shared objectives",
     "I have led teams of 5 electricians and 3 apprentices, a department of 4 to 10 people, a 14-person project team and a matrix of 25 specialists across engineering, procurement and construction. Priorities were set at a weekly board with names and dates, one-to-ones and MUS/GRUS once a year at minimum, and the Situational Leadership model used deliberately, because a newly graduated engineer and a senior specialist need opposite things from a leader on the same Tuesday. Coaching with GROW, feedback with SBI."),
    ("Drive continuous improvement of test systems and team performance through process optimization, training initiatives, and new tools and technologies",
     "Two improvements with numbers behind them: a PDCA programme that cut energy cost by 40 percent at Novo Nordisk, and a set of AI-assisted tools that gave above 40 percent gain in tender and schedule work in my own company. On the shop floor it was 5S, Standard Work and SMED, and on the team side structured training of apprentices and colleagues in every role. A new tool that nobody is trained in is a cost, so the training plan comes with the tool."),
    ("Manage team resources, including hiring and allocation in collaboration with Project Managers and the Department Manager, while building strong stakeholder relationships and conducting key people management activities in line with the HR annual wheel",
     "Allocation is the part of the job I know best from the receiving end: 37 concurrent projects competing for the same specialists taught me to plan capacity on a board with names and weeks rather than in a spreadsheet nobody reads. I have hired, onboarded and let people go, run the annual wheel with MUS, absence follow-up and competence plans, and worked in a matrix where two organisations shared one plan without owning each other."),
    ("A degree in Electronics Engineering or a similar relevant engineering discipline",
     "B.Tech (EQF6) in technology management and mechanical engineering, Copenhagen School of Marine Engineering & Technology Management, 2017 to 2022, GPA 7.6/12, plus EQF6 in electrical and mechanical engineering design, Tehran Technical University, 2000 to 2003, and a Danish electrical authorisation as licensed electrical master craftsman LV/MV/HV, May 2023. Heavy on electrical and mechanical, not on electronics, and the matrix says so rather than hiding it."),
    ("Experience working with hardware and software test systems in a development, production, or verification environment",
     "Verification and test of equipment and installations in production and commissioning: FAT/SAT, IQ/OQ/PQ, loop checks, function tests and handover with documentation, plus SCADA and PLC-controlled plant at Biofos where a proven signal was the difference between a stopped process and a running one. I have tested hardware against a specification and I have tested software-controlled systems end to end. I have not built test systems for space electronics."),
    ("People management experience, including coaching, performance development, and team leadership",
     "People responsibility since 2017: 5 electricians and 3 apprentices with daily planning, one-to-ones and MUS in my own company, a department of 4 to 10 at Data Power, and a 14-person project team at Ventek-Air. Situational Leadership, GROW and SBI are the tools I actually use, and the development conversations are in the calendar rather than in intention."),
    ("Strong collaboration and stakeholder management skills, with the ability to build alignment across teams and functions",
     "Thirty-seven projects with engineering, procurement, production and quality pulling in different directions is an exercise in alignment: one plan, one escalation path, and a decision log with a name and a date. At Biofos it was shift teams, technicians and operations around the clock. I am used to being the person who has to make two departments agree on a priority they both consider wrong."),
    ("A structured, quality-focused, and self-driven approach combined with strong communication skills",
     "Structure is visible in what I leave behind: a risk register with owners and dates, a decision log, a handover package operations can use, and lessons learned written as a change to the standard rather than a note in a folder. Quality is what got signed off: zero critical findings at handover on 37 GMP projects. Communication is written status at a fixed time, and bad news delivered before it travels."),
    ("Fluent in English both in writing and verbal at a professional level",
     "English has been the working language in international projects since 2017: reports, decision papers, technical documentation and meetings with suppliers and partners outside Denmark. Written and spoken. Danish is my native language, used with Danish customers, suppliers and colleagues."),
    ("Confirm that you can obtain a security clearance by the Danish Defense Intelligence Service, and that all adults in your household are not posing any risk to the related risk-evaluation",
     "The clearance process I will go through, and there is nothing to declare in a criminal record check. The facts I can document are a Danish permanent residence permit and residence and work in Denmark since 2010. I do not know the outcome of a vetting before it has been done, and I will not claim it has. My household is my family and there is nothing in it I would not put in front of the authorities."),
    ("Have stayed within NATO/EU/MISWG countries for the last 7 years only interrupted by short stays abroad, meaning less than 6 months",
     "My actual travel history for the last seven years is a question for the vetting itself, and I will document it fully and truthfully to the Danish Defense Intelligence Service rather than summarise it in an application. Residence and work have been in Denmark since 2010, and I have no reason to expect a problem with the periods in question."),
    ("Have not committed serious criminal offences",
     "No criminal record. I have a clean record to declare, and I will document it in the vetting process. Nothing in my background would give the Danish Defense Intelligence Service a reason to reach a different conclusion."),
]


def write_inputs():
    os.makedirs(os.path.dirname(KRAV), exist_ok=True)
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Requirements from Terma · Test Systems Manager, Space Electronics, verbatim\n")
        for line in KRAV_LINES:
            fh.write(line + "\n")
    with open(KULTUR, "w", encoding="utf-8") as fh:
        fh.write("# Employer's own phrases from the posting, verbatim\n")
        for line in KULTUR_PHRASES:
            fh.write(line + "\n")
    with open(WORDS, "w", encoding="utf-8") as fh:
        fh.write("\n".join(WORDS_LIST) + "\n")


def build(path):
    m = MasterDoc(TEMPLATE, lang="en-GB")
    m.header_banner(NAME, BANNER_LETTER, CONTACT_LETTER)
    m.meta("29 November 2026", after=0)
    m.meta("Terma A/S · Space Electronics · Lystrup · Hiring Manager · kp@terma.com", after=6)
    m.para("Dear Hiring Manager,", after=6, line=216)

    def lp(text, after=22):
        return m.para(text, after=after, line=196)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=22, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ letter
    lp("A test system is judged by the first defect it misses, not by the twenty thousand tests it has already passed. "
       "This is the uncomfortable part of verification work: the result is a traceable, reproducible proof that a unit "
       "will behave in orbit, and a test that was set up slightly wrong proves nothing at all while still reporting green. "
       "The consequence shows up somewhere else entirely, months later, in a satellite that cannot be repaired. That is "
       "why the architecture of a test system is a design decision and not an infrastructure decision.")

    lp("Terma builds the electronics that go into that chain for defence and aerospace, and the posting is honest about what the job is: the majority "
       "of the time is technical leadership and design of the test systems, and the remainder is people leadership. "
       "Space electronics and a test-system architecture for it are new to me, and I say so on page one rather than in an "
       "interview. The other half of the pair is documented: verification that gets signed off, "
       "non-conformances that get closed, and teams of engineers and technicians that deliver while they develop.")

    sub("Architecture, verification, non-conformance, people")
    lp("My verification work has been on equipment and installations rather than on space electronics, but the grammar is "
       "the same. Acceptance criteria written before the FAT, the measurement made against them, the deviation written up "
       "when it did not match, the root cause found with 5 Whys or Ishikawa, the corrective action given an owner and a "
       "date, and the verification that the fix actually worked. Zero critical findings at handover across 37 CAPEX "
       "projects under GMP/FDA/EMA, and a handover package that operations could take over without us standing next to it.")

    lp("Hardware and software together is also familiar ground. At Biofos I worked in round-the-clock operation of a "
       "plant controlled by SCADA and PLC, where a proven signal was the difference between a stopped process and a running "
       "one, and where a sensor drifting out of tolerance was a fault that had to be found in the logic as well as in the "
       "instrument. Validation before a handover, loop checks and function tests, was the routine rather than the exception, "
       "and a cleanroom production line only works on the same principle: the environment is verified, not assumed.")

    lp("On the people side the record is concrete. Five electricians and three apprentices in my own company with daily "
       "planning, one-to-ones and MUS; a department of 4 to 10 at Data Power; a 14-person project team at Ventek-Air; and "
       "matrix leadership of 25 specialists across engineering, procurement and construction. I use Situational Leadership "
       "deliberately, because a newly graduated engineer and a senior specialist need opposite things from the same leader "
       "in the same week, and GROW and SBI for the conversations that have to change something.")

    sub("What I would need to learn from you")
    lp("The domain. Test systems for space electronics have not been my field. ECSS and the space "
       "qualification flow, and I have not been through a satellite programme where a design freeze is real. That is a "
       "matter of months beside your Lead Solution Architects and your senior specialists, not years, and I am not going "
       "to pretend otherwise. The posting says you take pride in developing people and technology, and it says technical "
       "skills matter, but your mindset matters even more, so I am applying on the mindset and on the documented half.")

    lp("From the first week I would bring structure where structure is missing. One named owner per test system, "
       "one requirement traceable to one verification, one register of open non-conformances with an age on it, and a "
       "capacity board that shows which engineer is on which programme in which week. In a team of 45 to 55 engineers, "
       "technicians and physicists, that is what makes the difference between a department that is busy and a department "
       "that is predictable.")

    lp("In our team we take pride in developing people and technology, and that is the part of this job I would do "
       "first, not last. I have trained apprentices and colleagues in every role I have held, and I kept a team "
       "together through a company closure because the work was worth doing properly. We care about the work we do and "
       "the people behind it, and a collaborative and informal environment is where that kind of care survives a "
       "deadline. A culture built on trust, collaboration, and knowledge sharing, where learning is embedded in "
       "everyday work is also the only kind of culture that can absorb a new domain like space electronics without "
       "losing a year.")

    lp("On the security clearance I will be straightforward. I am ready to go through the vetting by the Danish Defense "
       "Intelligence Service, my household is my family, and I have a clean criminal record. On paper I can show a "
       "Danish permanent residence permit and residence and work in Denmark since 2010. A vetting is not something I have "
       "before, so an outcome is not something I can promise, and the service will get the full and truthful history it "
       "asks for.")

    lp("We are all Terma - diverse in skills and equal in value. It is the kind of line that sits in an annual report "
       "without meaning much, and here it has to mean something, because a team of 45 to 55 engineers, technicians and "
       "physicists from newly graduated to "
       "senior specialist only works if the differences are the point. The reason I am applying is great people, "
       "challenging tasks, and the opportunity to make an impact, and I have tried to show in this letter that I know "
       "the difference between the three.")

    lp("I live in Måløv and I am applying for a role at Terma in Lystrup. That means a move to the Aarhus area if the job is "
       "the right one, and this one is, so the distance is not the obstacle it looks like on a map. I would be glad to come "
       "to Lystrup for a conversation and to see how a test system is built up around one of your programmes.", after=16)
    lp("Kind regards", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFILE")
    m.para("Licensed electrical master craftsman (LV/MV/HV) and B.Tech in technology management and mechanical "
           "engineering, with more than twenty years in Danish electrification and named project lead since 2022. "
           "Verification that gets signed off: FAT/SAT and IQ/OQ/PQ on 37 CAPEX projects under GMP/FDA/EMA, zero "
           "critical findings at handover. People responsibility since 2017 for teams from 5 to 25, across electricians, "
           "technicians, engineers and specialists. Test systems for space electronics and the space qualification flow "
           "are new to me and are stated as what I would learn from your Lead Solution Architects.", after=24)

    m.section("PRIORITIES AND APPROACH")
    priorities = [
        ("Verification that proves the claim",
         "Acceptance criteria written before the test, the measurement made against them, and a signed handover with "
         "documentation operations can use. FAT/SAT and IQ/OQ/PQ under GMP/FDA/EMA, zero critical findings on 37 projects."),
        ("Non-conformances closed, not parked",
         "Deviation written up, root cause with 5 Whys or Ishikawa, corrective action with an owner and a date, and a "
         "verification that the fix held. A3 for the ones that need a story rather than a form."),
        ("Hardware and software together",
         "SCADA and PLC-controlled plant in 24/7 operation, loop checks and function tests before handover, and the "
         "discipline of separating an instrument fault from a logic fault before either is blamed."),
        ("People development as a plan",
         "Situational Leadership, GROW and SBI in use, one-to-ones and MUS on the calendar, and structured training of "
         "apprentices and colleagues in every role. A team that learns is a team that can be trusted with a new domain."),
        ("Capacity and allocation",
         "Capacity planned on a board with names and weeks, not in a spreadsheet nobody reads. 37 concurrent projects "
         "competing for the same specialists is where that discipline is learned or not learned at all."),
        ("Stakeholders and escalation",
         "One plan, one escalation path and a decision log with a name and a date. Two departments that disagree on a "
         "priority still need a decision by Friday, and it has to be written down."),
        ("Cost estimates with a margin behind them",
         "Tender, calculation, margin, piecework measurement and invoicing in my own company and in two others, with full "
         "P&L responsibility. A proposal without a cost basis is a promise somebody else has to keep."),
        ("Quality systems in practice",
         "ISO 9001-based QMS, GMP/FDA/EMA, audit preparation and follow-up, and improvement written into the standard "
         "rather than into a folder. 40 percent lower energy cost through a PDCA programme."),
    ]
    for label, body in priorities:
        m.bullet(label, body, after=6, line=196)

    m.section("EXPERIENCE")
    jobs = [
        ("CTO, AI department, and licensed electrical master craftsman",
         "Data Power Consultant ApS · Copenhagen · 2024 to present",
         [("", "Industrial applications from requirement capture to handover: architecture, data model, integration, "
              "commissioning and documentation, so the customer's team could take over without us."),
          ("", "Department of 4 to 10 people with matrix leadership across two organisations on one shared plan, full "
              "P&L, and five electricians plus three apprentices."),
          ("", "AI-assisted engineering workflows with a technical check before release, above 40 percent gain in "
              "tender and schedule work.")]),
        ("Owner and technical director, licensed electrical master craftsman",
         "ELOHVAC ApS · Copenhagen · May 2023 to November 2026 (company closed)",
         [("", "Tender, calculation, schedule, material control, subcontractors and quality assurance with full P&L."),
          ("", "Panels, switchgear and electrical material built to drawing and handed over with documentation operations "
              "could use. Five electricians and three apprentices, with daily planning, one-to-ones and MUS.")]),
        ("Senior commissioning engineer and project lead, electrical systems",
         "Novo Nordisk A/S · Kalundborg and Bagsværd · November 2022 to July 2024",
         [("", "37 concurrent construction and CAPEX projects, DKK 2 to 10 million each: scope, schedule, economy, risk "
              "and resources across engineering, procurement and construction."),
          ("", "FAT/SAT and IQ/OQ/PQ under GMP/FDA/EMA with zero critical findings at handover. Switchboards, UPS, "
              "emergency and panic lighting, access control and PDS, plus cross-functional leadership of 25 specialists."),
          ("", "40 percent lower energy cost through a PDCA programme, reported in SAP ERP to management and client.")]),
        ("Project and workshop leader",
         "Ventek-Air · Copenhagen · January 2022 to November 2022",
         [("", "11 concurrent construction projects, DKK 2 to 10 million each, from specification to formal handover, "
              "with a 14-person team and daily progress follow-up."),
          ("", "Tender documents, offers, subcontractors, contract basis and the delivery package that closed each "
              "project.")]),
        ("Maintenance and operations manager, workshop technician",
         "Biofos (Lynetten) · Copenhagen · August 2017 to January 2022",
         [("", "Critical electrical and mechanical operation around the clock on one of Denmark's largest treatment "
              "plants: pumps, HVAC, high-voltage switchgear, SCADA and PLC. Uptime, preventive maintenance and fault "
              "finding under pressure."),
          ("", "Loop checks, function tests and proven signals before handover, and the habit of separating an instrument "
              "fault from a logic fault before either is blamed."),
          ("", "5S, Standard Work and PDCA on workshop and stores; lock-out/tag-out, safe-job analysis and near-miss "
              "reporting.")]),
        ("Electromechanical technician and production team leader",
         "ARJ Engineering · Tehran · December 2003 to March 2010",
         [("", "Twelve mechanics and technicians in a machine workshop: shift planning, material control and target "
              "follow-up. Machining, fitting and repair of industrial electrical and mechanical systems."),
          ("", "Product responsibility for a line of motors, pumps and submersible pumps: roadmap, business case, "
              "development, launch, price and margin.")]),
    ]
    for title, meta, bullets in jobs:
        m.job(title, meta)
        for label, body in bullets:
            m.bullet(label, body, after=4, line=196)

    m.section("EDUCATION AND CERTIFICATIONS")
    m.edu("B.Tech (EQF6), technology management and mechanical engineering",
          "Copenhagen School of Marine Engineering & Technology Management · 2017 to 2022 · GPA 7.6/12")
    m.edu("Electrical and mechanical engineering design, EQF6", "Tehran Technical University · 2000 to 2003")
    m.edu("Licensed electrical master craftsman (LV/MV/HV)", "Danish Safety Technology Authority · May 2023")
    m.edu("Refrigeration and air-conditioning (AMU)", "Mercantec · 2021")
    m.edu("PRINCE2, certified", "AXELOS / PeopleCert")
    m.para("Lean and Six Sigma applied in practice, not certified: DMAIC, 5S, PDCA, VSM, A3, Kaizen, SMED, TPM, "
           "5 Whys, Ishikawa and FMEA.", after=16)

    m.section("COMPETENCIES")
    m.models_table("What I work with, and how", ("Area", "Disciplines, methods and tools"), [
        ("Verification and test",
         "FAT/SAT, IQ/OQ/PQ, loop checks, function tests, acceptance criteria and traceability, handover documentation, "
         "test records"),
        ("Quality and non-conformance",
         "GMP/FDA/EMA, ISO 9001, deviation handling, 5 Whys, Ishikawa, FMEA, 8D thinking, A3, corrective action with "
         "owner and date"),
        ("Control and instrumentation",
         "SCADA and PLC-controlled plant in 24/7 operation, sensors and measurement, signal verification, electrical "
         "safety and LOTO"),
        ("People leadership",
         "Situational Leadership, GROW, SBI, one-to-ones, MUS/GRUS, competence plans, hiring and onboarding, capacity "
         "and allocation boards"),
        ("Improvement and projects",
         "PDCA, 5S, Standard Work, SMED, VSM, Kaizen, TPM; PRINCE2, scope and milestones, risk register, decision log"),
        ("Economics and data",
         "Tender, calculation, margin, invoicing, cost control, SAP ERP, Excel and Power Query; Python, Claude Code and "
         "Claude API, Power BI"),
    ], widths=(2900, 7646), compact=True)
    m.para("Danish native, English professional as the working language since 2017, Persian native. Driving licence B, "
           "manual gearbox. Contact: +45 93 99 95 14 · ajlooshahram@gmail.com. Måløv today and a move to the Aarhus area "
           "if the job is the right one, as the letter says.", after=20)

    m.section("REQUIREMENT MATRIX")
    m.models_table("Requirements in the posting, and the documentation behind each",
                   ("Requirement", "Documentation"), ROWS, widths=(3300, 7246), compact=True)

    m.section("THE FIRST 90 DAYS")
    m.models_table("What is on the table, and when", ("When", "Deliverable"), [
        ("Day 30",
         "The test systems read one by one: requirements, architecture, open non-conformances and the next milestone "
         "on each programme. The space qualification flow and ECSS learned from the Lead Solution Architects and the "
         "senior specialists rather than guessed at. A first map of where a test setup can be right and still prove "
         "nothing."),
        ("Day 60",
         "The team map on the table: who does what, which engineer sits on which programme, where the capacity "
         "collides with the project plan, and the first conversations with Project Managers about allocation for the "
         "next quarter. One register of open non-conformances with an age on every item, agreed with quality."),
        ("Day 90",
         "One test system architecture reviewed and documented with the Lead Solution Architects, one non-conformance "
         "closed with a verified fix, and a capacity board in use. A proposal for what the team should be trained in "
         "first, with a reason and a cost, so the decision is not made by accident."),
        ("Part of the routine",
         "A weekly capacity and priority board with names and weeks, a decision log with a name and a date, and a short "
         "monthly status to the Department Manager on people, programmes and risk. I have introduced that before; what "
         "is new here is the domain, and that is exactly where the routine earns its keep."),
    ], widths=(1600, 8937), compact=True)

    m.section("QUESTIONS FOR THE CONVERSATION")
    m.para("Three things I would like to understand if we meet. Where does a test system stop being a project and become "
           "a product that the department maintains, and who owns it in that transition? How much of the test software "
           "is written in house and how much comes with the equipment, because that decides how much of the architecture "
           "is a design decision and how much is an integration decision? And what does a good first year look like for "
           "the team of 45 to 55, measured in something other than the number of tests run?", after=18)
    m.para("Practical: the posting does not say where the role is based, and I have written Lystrup because that is where "
           "Terma builds space electronics. Going through the security clearance process is fine by me, I have a Danish "
           "permanent residence permit and residence and work in Denmark since 2010, and I can start by agreement. The "
           "application goes through terma.com as the posting requires, and I would gladly come to Lystrup and walk "
           "through one of the running programmes as part of the conversation.", after=16)

    m.save(path, title="Test Systems Manager, Space Electronics - Terma",
           subject="Application Test Systems Manager, Terma Space Electronics")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print(OUT)
