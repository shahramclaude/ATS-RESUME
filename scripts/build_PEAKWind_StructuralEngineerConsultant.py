# -*- coding: utf-8 -*-
"""Structural Engineer Consultant (PEAK Wind, WTG & BoP Engineering, offshore wind), no reference number.

English posting -> English document. Masterdesign (scripts/master_design.py): letter page 1, CV pages 2-3,
requirement matrix page 4. Only facts from the master CV and user confirmations (28.11.2026):
- Cable: cable installation in electrical work (kabeltræk, føringsveje). No cable mechanical design, burial or subsea work.
- Standards: IEC 61936 and EN 50522 applied in practice. User chose to name them without clauses, projects or dates.
- HV substation automation and communication: more than five years (user-confirmed). Offshore and turnkey substations
  confirmed by user but NOT identified, so not claimed as offshore.
- Not documented: jacket foundations, scour, scour protection, WTG components, structural design, Eurocodes, DNV, IECRE.
User decision 28.11.2026: build with gaps.
Company: PEAK Wind. No named contact: "Dear Hiring Team,".
"""
import os
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Shahram_Ajloo_NNE_DepartmentManagerEI.docx')
OUT_DIR = os.path.join(ROOT, 'output')
OUT = os.path.join(OUT_DIR, 'Shahram_Ajloo_PEAKWind_StructuralEngineerConsultant.docx')
KRAV = os.path.join(ROOT, 'jd', 'PEAKWind_StructuralEngineerConsultant_krav.txt')
KULTUR = os.path.join(ROOT, 'jd', 'PEAKWind_StructuralEngineerConsultant_kultur.txt')

NAME = 'SHAHRAM AJLOO'
CONTACT = '+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark'
BANNER_LETTER = 'Structural Engineer Consultant · WTG & BoP Engineering · PEAK Wind'
BANNER_RESUME = 'Electrical and HV interfaces, commissioning and O&M in complex plants'

# (requirement verbatim from posting, documentation and status) — 10 requirements
ROWS = [
    ('A degree in a relevant field such as Mechanical, Structural, Civil, Geotechnical, or Offshore Engineering, or similar.',
     'Partly documented. B.Tech (EQF6) in technology management and mechanical engineering, 2017 to 2022, and EQF6 electrical engineering. '
     'Licensed electrical master craftsman (LV/MV/HV). No structural, civil or offshore engineering degree.'),
    ('A minimum of 5 years post-education professional experience in offshore wind, the wider offshore industry, or another complex environment.',
     'Partly documented. Complex environments: GMP commissioning at Novo Nordisk (2022 to 2024), 24/7 operation at Biofos (2017 to 2022), '
     'and HV substation automation for more than five years (user-confirmed). No offshore wind or offshore industry experience is documented.'),
    ('Clear and effective communication skills in English, both spoken and written.',
     'Documented. English as working language in international projects since 2017. Professional level in writing and speech.'),
    ('A structured approach to problem-solving and the ability to take initiative.',
     'Documented. 5 Whys, Ishikawa, A3 and PDCA used in practice. Initiative shown in founding and running ELOHVAC and leading the AI department at Data Power.'),
    ('A collaborative mindset and the ability to thrive in an international, cross - functional team.',
     'Documented. 25 specialists across engineering, procurement and construction at Novo Nordisk. International project work since 2017.'),
    ('Solid understanding of WTG components, including their function, common failure modes, and repair methodologies.',
     'Gap. No wind turbine component experience is documented. Related only in principle: pumps, HVAC and HV equipment in operation at Biofos.'),
    ('Solid understanding of the offshore wind foundation design process, particularly for jacket structures, including the impact of scour and the design of scour protection.',
     'Gap. No jacket foundation, scour or scour protection experience is documented. No structural design of foundations is documented.'),
    ('Knowledge of subsea cable systems and cable mechanical engineering, such as burial and protection, cable protection systems, crossings, and the cable - foundation interface.',
     'Partly documented, electrical side only. Cable installation in electrical work: cable routing, cable trays and conduit. '
     'No subsea cable systems, burial, cable protection, crossings or cable mechanical design are documented.'),
    ('Good knowledge of offshore wind EPC (Engineering, Procurement, and Construction) as well as O&M (Operations and Maintenance), including how design and installation choices affect long - term operation of the asset.',
     'Partly documented. EPC-type work on electrical and HVAC installations at ELOHVAC and Ventek-Air, with tenders, subcontractors and handover. '
     'O&M at Biofos: 24/7 operation, preventive maintenance and fault finding. No offshore wind EPC or O&M is documented.'),
    ('Familiarity with offshore wind industry standards and certification frameworks, such as DNV standards, IEC, IECRE, and Eurocodes.',
     'Partly documented. IEC 61936 and EN 50522 applied in practice (user-confirmed; clauses, projects and dates not specified). '
     'DNV, IECRE and Eurocodes are not documented.'),
]

KULTUR_PHRASES = [
    'share knowledge',
    'trusted technical advisor',
    'safe, robust, and cost-effective performance',
    'A structured approach to problem-solving and the ability to take initiative',
    'A collaborative mindset',
    'highly motivated professionals',
    'A flat organisational structure where your ideas are welcomed',
    'work collaboratively',
]


def write_inputs():
    with open(KRAV, 'w', encoding='utf-8') as f:
        f.write('# Requirements for Structural Engineer Consultant (PEAK Wind, WTG & BoP Engineering, offshore wind), English, verbatim from the posting\n')
        for krav, _ in ROWS:
            f.write(krav + '\n')
    with open(KULTUR, 'w', encoding='utf-8') as f:
        f.write('# Employer expressions for Structural Engineer Consultant (PEAK Wind), verbatim from the posting\n')
        for phrase in KULTUR_PHRASES:
            f.write(phrase + '\n')


def build(path):
    m = MasterDoc(TEMPLATE, lang='en-GB')
    m.header_banner(NAME, BANNER_LETTER, 'Måløv, Denmark · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo')
    m.meta('28 November 2026')
    m.meta('PEAK Wind · WTG & BoP Engineering · Structural Engineer Consultant · reviewed on an ongoing basis')
    m.para('Dear Hiring Team,', after=8, line=236)

    def lp(text, after=52):
        return m.para(text, after=after, line=236)

    def sub(text):
        p = m._p(spacing_after=20, spacing_before=60, line=260, justify=False, keep_next=True)
        m._run(p, text, bold=True, color='002B5C')
        return p

    # ------------------------------------------------------------ letter, page 1
    lp('A jacket foundation and its scour protection are designed together, and the cable has to meet the foundation at a point that was agreed long before installation. '
       'That interface is where the work of a structural consultant on this team would be decided, and it is also where I have the least experience. I would rather say so at the start. '
       'To be a trusted technical advisor on this team, I would first be clear about what I can check and what I cannot.')

    sub('What I can bring to the interface')
    lp('I have worked on the electrical side of cable and substation interfaces: cable routing and protection in electrical installations, HV substation automation '
       'and communication for more than five years, and the standards IEC 61936 and EN 50522, which I have applied in practice. '
       'Those are the points where a cable, a switchgear and a control system meet, and they are the points I would check first against the design basis.')

    sub('What I would learn first')
    lp('Jacket design, scour and scour protection are not part of my documented experience, and neither are wind turbine components, subsea cable mechanics or the structural '
       'design basis. I would not present those as known. In the first weeks I would work through the existing design basis, the scour studies and the risk register with the '
       'engineers who wrote them, so that my review is based on the project documents and not on general knowledge. The aim is safe, robust, and cost-effective performance, and that depends on the checks being done on the right basis.')

    sub('Operation and handover')
    lp('Design choices show their cost in operation. At Biofos I was responsible for 24/7 operation of pumps, HVAC and high-voltage systems, and at Novo Nordisk the commissioning '
       'had to be complete before handover, with FAT, SAT and IQ/OQ/PQ records. I would bring the same question to every interface: what does the operator need to find when a fault comes up?')

    sub('Certification and standards')
    lp('The certification bodies and the DNV, IECRE and Eurocode requirements are new to me. I would map every deliverable against the applicable standard before review, '
       'and I would tell the team early which requirements I cannot verify myself.')

    sub('First 90 days')
    lp('In the first month I would review the foundation and cable work packages I am given and mark every point I cannot verify. In months two and three I would take a '
       'clear part of the review, agree it with the lead engineer, and share knowledge from the electrical and operations side with the team. '
       'I would work collaboratively with the lead engineer, and I see this team as highly motivated professionals with diverse backgrounds, which is the right place to learn these standards properly. A flat organisational structure where your ideas are welcomed means that a question from the electrical side can reach the lead engineer directly.')

    lp('I would welcome a conversation about the first package and the interface that carries the most risk.', after=44)
    lp('Kind regards', after=8)
    lp('Shahram Ajloo', after=8)

    # ------------------------------------------------------------ CV, pages 2-3
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, 'PROFILE')
    m.para('With a licence as electrical master craftsman (LV/MV/HV), I have worked on commissioning, operation and project leadership in complex plants. '
           'HV substation automation and communication for more than five years. IEC 61936 and EN 50522 applied in practice. '
           'Project leadership at Novo Nordisk, ELOHVAC and Ventek-Air. Python and SQL in daily use. Danish and English.', after=32)

    m.section('ELECTRICAL, SUBSTATION AND INTERFACE WORK')
    tasks = [
        ('Substation automation',
         'Automation and communication on high-voltage substations for more than five years. Switchboards, SCADA and PLC.'),
        ('Cable and electrical installation',
         'Cable routing, cable trays and conduit in electrical installations, from design to commissioning.'),
        ('Standards in practice',
         'IEC 61936 and EN 50522 applied in practice. DS/HD 60364 and AB 18 in electrical installations.'),
    ]
    for head, body in tasks:
        m.bullet(head, body, after=24)

    m.section('OPERATION, COMMISSIONING AND EPC')
    tasks = [
        ('O&M',
         '24/7 operation of pumps, HVAC and high-voltage systems at Biofos. Preventive maintenance and fault finding.'),
        ('Commissioning',
         'GMP commissioning at Novo Nordisk under FAT, SAT and IQ/OQ/PQ, with no critical deviations at handover.'),
        ('EPC-type delivery',
         'Tenders, subcontractors, schedules and handover at ELOHVAC and Ventek-Air. 37 concurrent CAPEX projects at Novo Nordisk.'),
    ]
    for head, body in tasks:
        m.bullet(head, body, after=24)

    m.section('EXPERIENCE')
    jobs = [
        ('CTO for the AI department and licensed electrical master craftsman, responsible for electrical and ventilation work',
         'Data Power Consultant ApS · Copenhagen · 2024 to present',
         [('', 'Responsible for the AI department with 4 to 10 people. Technical and industrial applications from requirements to handover.'),
          ('', 'Electrical and ventilation work with full P&L responsibility. Python and SQL in daily data work.')]),
        ('Owner and technical director, licensed electrical master craftsman',
         'ELOHVAC ApS · Copenhagen · May 2023 to November 2026 (company closed)',
         [('', 'Installation projects through to handover. Tenders, calculations, schedules and subcontractors.'),
          ('', 'Piecework and measurement, with piecework letters and handling of additional and reduced work.')]),
        ('Senior commissioning engineer and project lead, electrical systems',
         'Novo Nordisk A/S · Kalundborg and Bagsværd · November 2022 to July 2024',
         [('', '37 concurrent construction and CAPEX projects, with schedule, economy and risk across engineering, procurement and construction.'),
          ('', 'GMP commissioning with FAT, SAT and IQ/OQ/PQ. Cross-functional leadership of 25 specialists.')]),
        ('Project and workshop leader',
         'Ventek-Air · Copenhagen · January 2022 to November 2022',
         [('', '11 concurrent construction projects from specification to formal handover, with a 14-person team.'),
          ('', 'Tenders, offers, subcontractors and contract basis.')]),
        ('Maintenance and operations manager, workshop technician',
         'Biofos (Lynetten) · Copenhagen · August 2017 to January 2022',
         [('', 'Operation and maintenance of pumps, HVAC, high-voltage switchboards and SCADA in 24/7 operation.'),
          ('', 'Leadership of shift operation teams at management level.')]),
        ('Electromechanical technician and production team leader',
         'ARJ Engineering · Tehran · December 2003 to March 2010',
         [('', 'Twelve mechanics and technicians in a workshop, with shift planning, materials and targets.'),
          ('', 'Fault diagnosis and repair of industrial electrical and mechanical systems.')]),
    ]
    for title, meta, bullets in jobs:
        m.job(title, meta)
        for label, body in bullets:
            m.bullet(label, body, after=10)

    m.section('EDUCATION AND CERTIFICATIONS')
    m.edu('Licensed electrical master craftsman (LV/MV/HV)', 'Danish Safety Technology Authority · May 2023')
    m.edu('B.Tech (EQF6), technology management and mechanical engineering',
          'Copenhagen School of Marine Engineering & Technology Management · 2017 to 2022')
    m.edu('Electrical and mechanical design, EQF6', 'Tehran Technical University · 2000 to 2003')
    m.edu('PRINCE2, certified', 'AXELOS / PeopleCert')
    m.para('Lean and Six Sigma applied in practice, not certified.', after=48)

    m.section('SKILLS')
    m.models_table('Tools and systems', ('Area', 'Tools'), [
        ('Electrical and substation', 'High-voltage switchboards, SCADA, PLC, substation automation, cable installation'),
        ('Standards', 'IEC 61936, EN 50522, DS/HD 60364, AB 18, ABT 18'),
        ('Commissioning and quality', 'FAT, SAT, IQ/OQ/PQ, GMP, handover documentation'),
        ('Data and reporting', 'Python, SQL, Excel, KPI reporting, Claude API'),
    ], widths=(3400, 6946), compact=True)
    m.para('Danish and English in writing and speech; English as working language since 2017. Persian native. Driving licence B with manual gearbox.', after=40)

    # ------------------------------------------------------------ requirement matrix, page 4
    m.page_break()
    m.section('REQUIREMENT MATRIX')
    m.models_table('Posting requirements and my documentation', ('Requirement', 'Documentation and status'),
                   ROWS, widths=(3600, 6746), compact=True)

    m.save(path, title='Structural Engineer Consultant (PEAK Wind)',
           subject='Application Structural Engineer Consultant, PEAK Wind')
    print(path)


if __name__ == '__main__':
    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(os.path.join(ROOT, 'jd'), exist_ok=True)
    write_inputs()
    build(OUT)
