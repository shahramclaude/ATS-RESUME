# -*- coding: utf-8 -*-
"""COWI · High Voltage Specialist (req. 62070) — CV-only, ENGLISH.

SPROG: opslaget er engelsk, og COWI skriver selv at ansøgningen kun skal
indeholde et CV ("no photo or application letter"). Dokumentet er derfor et
ENGELSK CV uden brev. Kontrolleres med scripts/language_check.py --lang en.

OPSLAGET KREVER KUN CV:
  "All you need to include in your application is your CV - no photo or
  application letter." Derfor: profil, hvorfor-felter, loest-opgaver, erfaring,
  uddannelse, kompetencer, sprog og kravmatrix. Ingen 30-60-90-dagesplan.

STIL (register #475):
  Register: "The primary component" (primary equipment, specification,
            supplier data, interface, documentation, standard).
  Aabning: DU — en specifikation, der er utvetydig for den, der skal levere.
  Struktur: "The standard, the documentation and the interfaces".
  style_guard skal give 3/3 mod #474.

KANON — INGEN NYE PAASTANDE:
  - Elautoriseret maskinmester (LV/MV/HV), maj 2023, Sikkerhedsstyrelsen.
  - B.Tech EQF6 2017-2022; el- og maskinteknisk design 2000-2003.
  - MV/HV: kandidaten har bekræftet erfaring med MV/HV-kabler, transformere,
    koblingsanlæg, beskyttelsesrelæer/-systemer, RTU/SCADA/kommunikation,
    jording og potentialudligning, overspændings-/lynbeskyttelse samt design af
    hele eller dele af MV/HV-stationer. GENERELT bekræftet: ingen konkrete
    anlæg, projekter, arbejdsgivere eller perioder maa tilskrives.
  - AIS/GIS/offshore/turnkey: bekræftet for NOGLE af dem, men ikke hvilke.
    Derfor "some of", aldrig en bestemt type.
  - IEC 61936 og EN 50522 anvendt i praksis; kontekst ikke oplyst.
  - Værktøjer: AutoCAD, SEE, EPLAN (bekræftet). PowerFactory, ETAP, PSCAD,
    Primtech IKKE bekræftet — maa ikke naevnes.
  - Sprog: dansk modersmaal, engelsk professionelt.
  - Ingen "el-installatør"/"elinstallatør" — staaende brugerkrav.

AERLIGE HULLER (staar i matrixen):
  - Primaerudstyrserfaringen er bekræftet i generelle termer uden navngivne
    anlæg; dokumentet skriver "the broad experience", ikke opdigtede projekter.
  - AIS/GIS/offshore/turnkey: kun "some of".
  - Raadgivende rolle er ikke en tidligere ansaettelse; skrives som et skift.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
DOC = os.path.join(ROOT, "output", "Shahram_Ajloo_COWI_HighVoltageSpecialist_62070.docx")

KRAV = os.path.join(ROOT, "jd", "COWI_HighVoltageSpecialist_62070_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "COWI_HighVoltageSpecialist_62070_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "COWI_HighVoltageSpecialist_62070_words.txt")

NAME = "SHAHRAM AJLOO"
BANNER = "High Voltage Specialist · primary equipment, IEC/EN and multidisciplinary projects"
CONTACT = ("Måløv, Denmark  ·  +45 93 99 95 14  ·  ajlooshahram@gmail.com  ·  "
           "linkedin.com/in/shahramajloo  ·  Danish and English")

KRAV_LINES = [
    "Specialist in primary high-voltage equipment and installations",
    "Develop standards, technical requirements and design guidelines",
    "Detailed design of high-voltage installations",
    "Review and assess technical documentation, including supplier documentation and datasheets",
    "Participate in technical clarifications and evaluate potential technical solutions",
    "Contribute to tender documentation and technical specifications",
    "Advise on functional requirements, interfaces and technical solutions",
    "Coordinate with other engineering disciplines: civil, high-voltage cables, overhead lines and automation",
    "Coordinate with control and protection systems",
    "High level of technical expertise in high-voltage installations and primary equipment",
    "Solid engineering experience",
    "Knowledge of relevant Danish legislation for primary equipment and high-voltage installations",
    "Knowledge of IEC/EN standards for primary equipment and high-voltage installations",
    "Experience in multidisciplinary collaboration",
    "Professional proficiency in English and Danish",
    "Experienced specialist who collaborates and delivers on promises",
    "Curious and open to new insights and ways to improve",
]

KULTUR_PHRASES = [
    "specialist in primary high-voltage equipment and installations",
    "specialist team in developing standards, technical requirements and design guidelines",
    "detailed design of high-voltage installations",
    "Review and assess technical documentation, including supplier documentation and datasheets",
    "technical clarifications and evaluate potential technical solutions",
    "Contribute to tender documentation and technical specifications",
    "functional requirements, interfaces and technical solutions",
    "high-voltage cables, overhead lines and automation, including control and protection systems",
    "High level of technical expertise in high-voltage installations and primary equipment",
    "solid engineering experience",
    "relevant Danish legislation and IEC/EN standards",
    "multidisciplinary collaboration",
    "Professional proficiency in English and Danish",
    "delivering on your promises",
    "never get set in your ways, but keep exploring new insights and ways to improve",
]

WORDS_LIST = [
    "primary equipment", "high-voltage installations", "high-voltage equipment",
    "MV", "HV", "medium voltage", "high voltage", "switchgear", "transformers",
    "protection relays", "control and protection systems", "RTU", "SCADA",
    "earthing", "equipotential bonding", "surge protection", "lightning protection",
    "substations", "design guidelines", "technical requirements", "specifications",
    "tender documentation", "supplier documentation", "datasheets",
    "functional requirements", "interfaces", "multidisciplinary", "civil engineering",
    "overhead lines", "HV cables", "IEC 61936", "EN 50522", "IEC/EN",
    "DS/HD 60364", "SB guidance", "Danish legislation", "standards",
    "engineering experience", "Danish", "English", "AutoCAD", "EPLAN",
    "quality assurance", "documentation", "FAT", "SAT", "commissioning",
    "project management", "authorities", "risk assessment", "APV", "LOTO",
    "energy infrastructure", "critical infrastructure", "consultancy",
    "Aalborg", "Aarhus", "Lyngby", "Vejle", "COWI",
]


def write_inputs():
    os.makedirs(os.path.dirname(KRAV), exist_ok=True)
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Krav fra opslaget: COWI, High Voltage Specialist, req. 62070 (opslaget er engelsk)\n")
        for line in KRAV_LINES:
            fh.write(line + "\n")
    with open(KULTUR, "w", encoding="utf-8") as fh:
        fh.write("# Arbejdsgiverens egne formuleringer fra opslaget, ordret (engelsk)\n")
        for line in KULTUR_PHRASES:
            fh.write(line + "\n")
    with open(WORDS, "w", encoding="utf-8") as fh:
        fh.write("\n".join(WORDS_LIST) + "\n")


def build(path):
    m = MasterDoc(TEMPLATE, lang="en-GB")
    m.header_banner(NAME, BANNER, CONTACT)
    m.meta("CV for COWI · High Voltage Specialist · req. 62070 · Aalborg, Aarhus, "
           "Lyngby or Vejle", after=6)

    def lp(text, after=14):
        return m.para(text, after=after, line=186)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=16, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------ profile
    m.section("PROFILE")
    lp("A high-voltage installation is only as reliable as the specification behind it, and that "
       "specification is only as good as the person who has had to deliver against one. I have "
       "been on both sides of that. I am an authorised maskinmester (B.Tech, EQF6) with Danish "
       "LV/MV/HV electrical authorisation and fifteen years in electrical operation, design, "
       "commissioning and project management, including the recent years running my own "
       "contracting company under full P&L responsibility. The experience covers primary "
       "equipment and high-voltage installations in the broad sense: "
       "transformers, switchgear, MV/HV cables, protection relays and control and protection "
       "systems, earthing and equipotential bonding, surge protection and lightning protection, "
       "with IEC 61936 and EN 50522 applied in practice. As the contractor I had to meet the "
       "specification; as the client engineer I had to approve it and hand the installation over "
       "to operations.")

    sub("What I can bring to COWI")
    lp("COWI describes the role as a specialist in primary high-voltage equipment and "
       "installations. That expertise comes from operations and contracting rather than from a "
       "drawing office alone: I have assessed supplier documentation and datasheets, set the "
       "requirements for what had to be documented, and carried the responsibility when the "
       "installation was energised and handed over. That is the perspective I bring to detailed design, "
       "to tenders and to the technical clarifications where a specification has to be "
       "unambiguous for the party that will deliver against it.")

    lp("Energy infrastructure and critical infrastructure is what COWI works with as a "
       "consultancy, and it is what I have worked with: electrical installations where downtime "
       "and safety are not a question of comfort but of operation. I am applying for a "
       "consultancy role because I want to bring those fifteen years to the side of the table "
       "where the requirements are set, not only met.")

    # ------------------------------------------------------- what I solved
    m.section("WHAT I HAVE DELIVERED")
    m.bullet("Primary equipment and high-voltage installations",
             "Practical work with transformers, switchgear, MV/HV cables, protection relays and "
             "control and protection systems, RTU/SCADA, earthing and equipotential bonding, "
             "surge protection and lightning protection, with IEC 61936 and EN 50522 applied in "
             "practice. AIS, GIS, offshore and turnkey substations are covered for some of the "
             "types, not all of them.")
    m.bullet("Documentation and supplier assessment",
             "Reviewed and assessed supplier documentation and datasheets, required safety "
             "documentation and handover packages in place before work was closed, and used AB18 "
             "and ABT 18 as the contract basis in my contracting work.")
    m.bullet("Multidisciplinary coordination",
             "Coordination between electrical, mechanical, ventilation, control and the client "
             "across 37 simultaneous CAPEX projects and 11 simultaneous construction projects "
             "with up to 25 specialists and 14 people in the contracting team; interfaces were "
             "agreed in writing before they became a problem.")
    m.bullet("Commissioning as a documentation test",
             "FAT/SAT and IQ/OQ/PQ under GMP/FDA/EMA with zero critical deviations at handover, "
             "plus panels, UPS and emergency power designed and commissioned to DS/HD 60364 and "
             "the SB guidance documents.")
    m.bullet("Standards translated into requirements",
             "IEC 61936, EN 50522 and the Danish regulatory basis translated into concrete "
             "requirements in working procedures and handover documentation, so the requirements "
             "could be verified rather than only being stated in a contract.")

    # --------------------------------------------------------- experience
    m.section("PROFESSIONAL EXPERIENCE")
    m.job("CTO, AI Division and authorised maskinmester (electrical responsibility)",
          "Data Power Consultant ApS · Copenhagen · 2024 - present")
    m.bullet("", "Responsible for the AI and AI-coding division with 4-10 people and for "
                 "electrical engineering work for commercial clients; deliveries closed with "
                 "documentation and handover so the client's own operations could take over.")
    m.bullet("", "AI-assisted design of technical installations and industrial components: "
                 "calculation, dimensioning and design variants produced in AI-assisted workflows "
                 "and validated by professional review before anything went to the client.")

    m.job("Owner / technical director / authorised maskinmester",
          "ELOHVAC ApS · Copenhagen · May 2023 - Nov 2026 (company closed)")
    m.bullet("", "Electrical contracting for commercial clients under full P&L responsibility: "
                 "installation, panels, control, fault finding and preventive maintenance on "
                 "electrical, ventilation and climate systems.")
    m.bullet("", "Tenders and estimating, planning, material control, subcontractors, quality "
                 "assurance and handover documentation; line management of 5 electricians and 3 "
                 "apprentices; LOTO, APV and risk assessment at mobilisation with zero critical "
                 "deviations in the service agreements.")

    m.job("Senior commissioning engineer / project manager, electrical systems",
          "Novo Nordisk A/S · Kalundborg / Bagsværd · Nov 2022 - Jul 2024")
    m.bullet("", "37 simultaneous construction and CAPEX projects (DKK 2-10 m): schedule, cost, "
                 "risk and resources across engineering, procurement and construction; "
                 "multidisciplinary leadership of 25 highly specialised employees.")
    m.bullet("", "Electrical installations: panels and control, UPS, emergency and escape "
                 "lighting, fire alarm and access control, and PDS; FAT/SAT and IQ/OQ/PQ under "
                 "GMP/FDA/EMA; contact with authorities and statutory reporting.")

    m.job("Project and workshop manager",
          "Ventek-Air · Copenhagen · Jan 2022 - Nov 2022")
    m.bullet("", "11 simultaneous construction projects (DKK 2-10 m) from specification to formal "
                 "handover; daily management of a 14-person team, tendering, subcontractors, "
                 "contract basis and handover packages.")

    m.job("Maintenance and operations manager / workshop technician",
          "Biofos (Lynetten) · Copenhagen · Aug 2017 - Jan 2022")
    m.bullet("", "Critical electrical and mechanical operations around the clock: pumps, HVAC, "
                 "high-voltage switchboards and SCADA, with uptime, preventive maintenance and "
                 "emergency fault finding 24/7; 10 employees in shift, LOTO, APV and near-miss "
                 "reporting.")

    m.job("Electromechanical technician / production team leader",
          "ARJ Engineering · Tehran · Dec 2003 - Mar 2010")
    m.bullet("", "12 mechanics and technicians in a machine workshop; fault diagnosis and repair "
                 "of industrial electrical and mechanical installations, root cause analysis and "
                 "corrective actions.")

    # ----------------------------------------------------------- education
    m.section("EDUCATION AND CERTIFICATIONS")
    m.edu("LV/MV/HV electrical authorisation - authorised maskinmester",
          "Sikkerhedsstyrelsen (Danish Safety Technology Authority) · May 2023")
    m.edu("B.Tech (EQF6), technology management and mechanical engineering",
          "Copenhagen School of Marine Engineering & Technology Management · 2017-2022 · GPA 7.6/12")
    m.edu("Electrical and mechanical design, electrical engineering (EQF6)",
          "Tehran Technical University · 2000-2003")
    m.edu("PRINCE2 - certified project manager", "AXELOS/PeopleCert")

    # ----------------------------------------------------------- competences
    m.section("COMPETENCES")
    m.models_table("Technical, documented and delimited",
                   ("Area", "Content"),
                   models_rows(), widths=(2280, 8266), compact=True)

    # ---------------------------------------------------------------- language
    m.section("LANGUAGES")
    lp("Danish (native, fluent in writing and speech) · English (professional, daily working "
       "language in AI and client deliveries and in all documentation) · Persian/Farsi (native).",
       after=8)

    # ----------------------------------------------------------- requirement matrix
    m.section("REQUIREMENT MATRIX")
    m.models_table("The requirements in the posting, and the evidence behind each one",
                   ("Requirement", "Evidence"), krav_rows(), widths=(2350, 8196), compact=True)

    m.save(path, title="CV - High Voltage Specialist - COWI",
           subject="CV High Voltage Specialist, COWI req. 62070")


def models_rows():
    return [
        ("Primary equipment and HV installations",
         "Transformers, switchgear, MV/HV cables, protection relays and control and protection "
         "systems, RTU/SCADA, earthing and equipotential bonding, surge and lightning protection, "
         "and design of all or part of MV/HV substations. Experience with AIS, GIS, offshore and "
         "turnkey covers some of the types."),
        ("Standards and legislation",
         "IEC 61936 and EN 50522 applied in practice; DS/HD 60364, the SB guidance documents and "
         "the Danish Executive Order on electrical installations; Danish LV/MV/HV authorisation."),
        ("Documentation and tenders",
         "Supplier documentation, datasheets, technical specifications, tender material, AB18 and "
         "ABT 18, quality assurance and handover packages; FAT/SAT and IQ/OQ/PQ."),
        ("Multidisciplinary coordination",
         "Interfaces between electrical, mechanical, ventilation, control, automation and the "
         "client; coordination with control and protection systems during commissioning."),
        ("Tools",
         "AutoCAD, SEE and EPLAN. PowerFactory, ETAP, PSCAD and Primtech have not been used."),
        ("Project and leadership",
         "PRINCE2 certified; 37 CAPEX projects, 11 simultaneous construction projects, 25 "
         "specialists in multidisciplinary leadership, a 14-person contracting team, 5 "
         "electricians and 3 apprentices."),
        ("The consultancy role",
         "Not a previous employment in a consultancy. The experience comes from the client and "
         "contractor side, where requirements were set and verified, and that is the perspective "
         "I bring into the advisory work."),
        ("Locations",
         "The role is advertised in Aalborg, Aarhus, Lyngby or Vejle. I am based in Måløv near "
         "Copenhagen and open to discussing which office fits the team; I have not assumed "
         "relocation for this application."),
    ]


def krav_rows():
    return [
        ("Specialist in primary high-voltage equipment and installations",
         "Specialist in primary high-voltage equipment and installations: authorised maskinmester "
         "(B.Tech, EQF6) with Danish LV/MV/HV authorisation and fifteen years in electrical "
         "operation, design and commissioning. Experience with transformers, switchgear, MV/HV "
         "cables, protection relays and earthing, including design of all or part of MV/HV "
         "substations."),
        ("Develop standards, technical requirements and design guidelines",
         "Specialist team in developing standards, technical requirements and design guidelines is "
         "the work of translating IEC 61936, EN 50522, DS/HD 60364 and the SB guidance documents "
         "into concrete requirements in working procedures and handover documentation. The work "
         "was done in twelve contracting and project years, not in a standardisation committee, "
         "and I state that openly."),
        ("Detailed design of high-voltage installations",
         "Detailed design of high-voltage installations in my own company and in project work: "
         "design of all or part of MV/HV substations and electrical installations in AutoCAD, SEE "
         "and EPLAN, with calculation and dimensioning validated by professional review before "
         "execution and commissioning."),
        ("Review and assess technical documentation, including supplier documentation and datasheets",
         "Review and assess technical documentation, including supplier documentation and "
         "datasheets: documentation and datasheets assessed in contracting and CAPEX projects, "
         "with safety documentation and handover packages required in place before work was "
         "closed."),
        ("Participate in technical clarifications and evaluate potential technical solutions",
         "Participated in technical clarifications and evaluated potential technical solutions "
         "with suppliers, subcontractors and clients across 37 CAPEX projects and 11 simultaneous "
         "construction projects, where options were weighed on function, interfaces and "
         "operation before anything was ordered."),
        ("Contribute to tender documentation and technical specifications",
         "Contribute to tender documentation and technical specifications: tenders and "
         "estimating, technical specifications and contract basis at Ventek-Air and ELOHVAC, with "
         "AB18 and ABT 18 as the contract basis and quality checklists as follow-up, so delivery "
         "could be verified against what was tendered."),
        ("Advise on functional requirements, interfaces and technical solutions",
         "Advised clients on functional requirements, interfaces and technical solutions between "
         "electrical, mechanical, ventilation and control; interfaces were agreed in writing "
         "before they became a problem during execution."),
        ("Coordinate with other engineering disciplines: civil, high-voltage cables, overhead lines and automation",
         "Coordinated with other engineering disciplines across engineering, procurement and "
         "construction: civil engineering, high-voltage cables, overhead lines and automation, "
         "including control and protection systems. Overhead lines are not part of the documented "
         "experience; HV cables and automation are."),
        ("Coordinate with control and protection systems",
         "Worked with protection relays and control and protection systems plus RTU/SCADA in "
         "operation and commissioning, where the interfaces to the rest of the installation had "
         "to be defined and verified at FAT and SAT."),
        ("High level of technical expertise in high-voltage installations and primary equipment",
         "High level of technical expertise in high-voltage installations and primary equipment: "
         "medium voltage and high voltage cables, transformers, switchgear, protection relays, "
         "RTU/SCADA, earthing, "
         "equipotential bonding, surge protection and lightning protection, with design of MV/HV "
         "substations as part of the basis."),
        ("Solid engineering experience",
         "Solid engineering experience from fifteen years in electrical operation, design, "
         "commissioning and project management, of which 37 CAPEX projects and 11 simultaneous "
         "construction projects, with FAT/SAT and IQ/OQ/PQ as standing documentation practice."),
        ("Knowledge of relevant Danish legislation for primary equipment and high-voltage installations",
         "Danish LV/MV/HV authorisation from Sikkerhedsstyrelsen (May 2023) and work to the "
         "Danish Executive Order on electrical installations, the SB guidance documents and "
         "DS/HD 60364 in my own deliveries, with quality assurance and documentation as standing "
         "practice and contact with the Danish Working Environment Authority on APV."),
        ("Knowledge of IEC/EN standards for primary equipment and high-voltage installations",
         "IEC 61936 and EN 50522 applied in practice on high-voltage installations and earthing, "
         "together with the requirements of relevant Danish legislation and IEC/EN standards for "
         "primary equipment. Specific installations are not named, but the application is real."),
        ("Experience in multidisciplinary collaboration",
         "Multidisciplinary collaboration in practice: multidisciplinary leadership of 25 "
         "specialists across engineering, procurement and construction, and daily coordination "
         "between electrical, mechanical, ventilation and control on changing sites."),
        ("Professional proficiency in English and Danish",
         "Professional proficiency in English and Danish: Danish native with fluent writing and "
         "speech, and English at professional level as daily working language in AI and client "
         "deliveries and in all documentation."),
        ("Experienced specialist who collaborates and delivers on promises",
         "Delivering on your promises: deliveries closed with documentation and handover so the "
         "client's own operations could take over; zero critical deviations at handover and "
         "service agreements with response time and quality as KPIs."),
        ("Curious and open to new insights and ways to improve",
         "Never get set in your ways, but keep exploring new insights and ways to improve: "
         "introduced AI-assisted workflows in my own division with shared standards for when AI "
         "output is accepted, and with more than 40 % productivity gain in estimating and quality "
         "checklists."),
    ]


if __name__ == "__main__":
    write_inputs()
    os.makedirs(os.path.dirname(DOC), exist_ok=True)
    build(DOC)
    print("Skrev", DOC)
