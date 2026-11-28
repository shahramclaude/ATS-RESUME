# -*- coding: utf-8 -*-
"""Chief Specialist Engineer – electrical system design and grid integration (Ramboll, Odense C, hybrid), deadline 15.12.2026.

English posting -> English document. Masterdesign (scripts/master_design.py): letter page 1, CV pages 2-3,
requirement matrix page 4. Only facts from the master CV and user confirmations (28.11.2026):
- Odense C / hybrid: user confirms the location is acceptable.
- OEM: user confirms experience, no company, role or product named. Written as unspecified, not as strong OEM experience.
- PowerFactory, PSCAD, ETAP, Primtech, FACTS/STATCOM, grid-forming, grid compliance for BESS/renewables/data centres,
  TSO/DSO dialogue: not documented. Stated as gaps.
- HV substation automation and communication for more than five years (user-confirmed). MV/HV cables, transformers,
  switchgear, protection, RTU/SCADA, earthing, surge protection (user-confirmed, general, no projects named).
- IEC 61936 and EN 50522 applied in practice (user-confirmed, no clauses or projects).
- Data centre infrastructure: UPS, power, cooling, emergency power (user-confirmed).
Company: Ramboll. No named contact: "Dear Hiring Team,". The posting asks for no cover letter; the masterdesign letter is still written per masterregel.
"""
import os
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Shahram_Ajloo_NNE_DepartmentManagerEI.docx')
OUT_DIR = os.path.join(ROOT, 'output')
OUT = os.path.join(OUT_DIR, 'Shahram_Ajloo_Ramboll_ChiefSpecialistEngineer.docx')
KRAV = os.path.join(ROOT, 'jd', 'Ramboll_ChiefSpecialistEngineer_krav.txt')
KULTUR = os.path.join(ROOT, 'jd', 'Ramboll_ChiefSpecialistEngineer_kultur.txt')

NAME = 'SHAHRAM AJLOO'
CONTACT = '+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark'
BANNER_LETTER = 'Chief Specialist Engineer, electrical system design and grid integration · Ramboll · Odense C'
BANNER_RESUME = 'HV substation automation, electrical packages and client-facing engineering leadership'

# (requirement verbatim from posting, documentation and status) — 9 requirements
ROWS = [
    ('Strong OEM experience, combined with hands-on modelling experience.',
     'Partly documented. OEM experience is user-confirmed, without company, role, product or period. Hands-on modelling is not documented. '
     'Not written as strong OEM experience until the details are supplied.'),
    ('Deep expertise with electrical grid-forming equipment and FACTS, such as (e-)STATCOMs and frequency converters.',
     'Gap. No grid-forming equipment, FACTS, STATCOM or frequency converter experience is documented. Related only in principle: HV switchgear, protection and SCADA on substations, user-confirmed. The gap is stated, not bridged.'),
    ('Experience with electrical system design and modelling, including PowerFactory and PSCAD.',
     'Partly documented, design side only. Electrical system design: MV/HV cables, transformers, switchgear, protection, RTU/SCADA and earthing, user-confirmed as general experience. '
     'PowerFactory, PSCAD and ETAP are not documented, and modelling is not claimed.'),
    ('Hands-on experience with grid compliance and grid integration processes for utility-scale installations, such as BESS, renewables and data centres.',
     'Gap for grid compliance and grid integration as a process. Data centre infrastructure is documented: UPS, power, cooling and emergency power, user-confirmed. '
     'BESS and renewables are not documented.'),
    ('Excellent managerial skills and at least five years of experience leading large and complex electrical packages.',
     'Partly documented. Leadership of 37 concurrent CAPEX projects at Novo Nordisk, and electrical installation packages at ELOHVAC with full P&L responsibility. '
     'Not as electrical transmission packages. Five electricians and three apprentices managed directly.'),
    ('Strong communication and client management skills.',
     'Documented. Monthly reporting to management and client at Novo Nordisk, tenders and offers at ELOHVAC and Ventek-Air, decision papers in English and Danish.'),
    ('Lead electrical system design from feasibility and FEED through design, execution and construction.',
     'Partly documented. Design through construction and handover at ELOHVAC and Ventek-Air. Feasibility and FEED stages are not documented.'),
    ('Lead oversight engineering (OE) for large power installations, including employers requirements, tender facilitation, evaluation, contractor oversight, design review, quality assurance, issue handling.',
     'Partly documented. Tender and offer work, contractor oversight and quality handover at ELOHVAC and Ventek-Air. Employer requirements for large power installations are not documented.'),
    ('Lead and facilitate the technical dialogue on TSO and DSO level to pro-actively identify and address requirements through design.',
     'Gap. No TSO or DSO dialogue is documented. Energinet projects are accepted by the user for travel and attendance (COWI req. 61798), role-specific.'),
]

KULTUR_PHRASES = [
    'close the gap to a sustainable future',
    'work at the heart of sustainable change',
    'a foundation-owned people company',
    'open and curious',
    'Commitment to your development',
    'Flexible work environment',
    'A culture that welcomes you as the unique person you are',
    'major projects supporting the global energy transition',
]


def write_inputs():
    with open(KRAV, 'w', encoding='utf-8') as f:
        f.write('# Requirements for Chief Specialist Engineer – electrical system design and grid integration (Ramboll, Odense C), English, verbatim from the posting\n')
        for krav, _ in ROWS:
            f.write(krav + '\n')
    with open(KULTUR, 'w', encoding='utf-8') as f:
        f.write('# Employer expressions for Chief Specialist Engineer (Ramboll), verbatim from the posting\n')
        for phrase in KULTUR_PHRASES:
            f.write(phrase + '\n')


def build(path):
    m = MasterDoc(TEMPLATE, lang='en-GB')
    m.header_banner(NAME, BANNER_LETTER, 'Måløv, Denmark · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo')
    m.meta('28 November 2026')
    m.meta('Ramboll · Power Systems · Odense C, hybrid · full time · deadline 15 December 2026')
    m.para('Dear Hiring Team,', after=8, line=236)

    def lp(text, after=52):
        return m.para(text, after=after, line=236)

    def sub(text):
        p = m._p(spacing_after=20, spacing_before=60, line=260, justify=False, keep_next=True)
        m._run(p, text, bold=True, color='002B5C')
        return p

    # ------------------------------------------------------------ letter, page 1
    lp('An electrical design for a large transmission installation is decided at the grid connection. What the TSO requires, what the equipment can deliver '
       'and what the project can afford rarely agree at the start. To close the gap to a sustainable future, the design has to answer all three at the same time, '
       'and the work starts with that question.')

    sub('The grid requirements first')
    lp('For a BESS or a renewable plant I would open the technical dialogue with the TSO or DSO before the single line diagram is frozen. Each grid requirement '
       'would be tied in a register to a design decision, an owner and a verification step. I have applied IEC 61936 and EN 50522 in practice, and I have worked on '
       'HV substation automation and communication for more than five years, so the protection, SCADA and communication interfaces are familiar ground. '
       'Modelling in PowerFactory or PSCAD is not part of my documented experience. For those studies I would bring in a modelling specialist, and I would not present them as my own.')

    sub('Oversight that catches problems early')
    lp('Oversight engineering goes wrong when the employer’s requirements are unclear. I would write them so that a contractor can price them, evaluate tenders against them, '
       'and review the design against them at each stage. At Novo Nordisk I led 37 concurrent CAPEX projects, and the discipline was the same: schedule, economy and risk '
       'tied to a decision, not to a report. Excellent managerial skills are what keep an oversight team on the same version of the requirements.')

    sub('The client’s technical leadership')
    lp('Senior technical leadership needs a short answer with the options and their cost. For each decision I would prepare that answer, and I would keep the dialogue '
       'with the client’s team open between reviews. Open and curious is the right attitude for a design that has to run for decades, and I would bring that to every meeting, '
       'with the full list of what is still unknown.')

    sub('Where I would need to learn')
    lp('I have not worked with grid-forming equipment, FACTS, STATCOMs or frequency converters, and the OEM experience I have is not yet specified in a way I would put in front of a client. '
       'I would learn these areas with commitment to your development, from the team and from the models that already exist, and I would say early which decisions I cannot yet make alone. '
       'Flexible work environment is useful here: the hybrid model allows the modelling work to sit with the specialists.')

    sub('First 90 days')
    lp('In the first month I would review the grid requirements for the packages I take over, and mark every point that is not yet tied to a design decision. '
       'In months two and three I would agree the TSO and DSO dialogue with the lead engineer and set up the requirement register for each package. '
       'To work at the heart of sustainable change, a foundation-owned people company with a long-term view is a good setting for work on major projects supporting the global energy transition. '
       'A culture that welcomes you as the unique person you are means that questions reach the right person early.')

    lp('I would welcome a conversation about the first package and the grid requirement that is least settled.', after=44)
    lp('Kind regards', after=8)
    lp('Shahram Ajloo', after=8)

    # ------------------------------------------------------------ CV, pages 2-3
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, 'PROFILE')
    m.para('Licensed electrical master craftsman (LV/MV/HV) with more than five years in HV substation automation and communication, '
           'IEC 61936 and EN 50522 applied in practice, and 37 concurrent CAPEX projects. Electrical design and installation, commissioning under GMP, and '
           'leadership of electrical and mechanical teams. Excel, Python and SQL in daily use. Danish and English.', after=32)

    m.section('ELECTRICAL SYSTEM AND SUBSTATION WORK')
    tasks = [
        ('HV substation automation',
         'Automation and communication on high-voltage substations for more than five years, user-confirmed. Protection, SCADA, RTU and PLC interfaces.'),
        ('Electrical system design',
         'MV/HV cables, transformers, switchgear, protection systems and earthing, user-confirmed as general experience. Surge and lightning protection.'),
        ('Standards in practice',
         'IEC 61936 and EN 50522 applied in practice. DS/HD 60364 and AB 18 in electrical installations.'),
        ('Data centre infrastructure',
         'UPS, power distribution, cooling and emergency power, user-confirmed.'),
    ]
    for head, body in tasks:
        m.bullet(head, body, after=24)

    m.section('LEADERSHIP AND CAPEX')
    tasks = [
        ('CAPEX portfolio',
         '37 concurrent CAPEX projects of DKK 2 to 10 million each at Novo Nordisk, with schedule, economy and risk.'),
        ('Oversight and tenders',
         'Tenders and offers, contractor follow-up and quality handover at ELOHVAC and Ventek-Air.'),
        ('People leadership',
         '5 electricians and 3 apprentices managed directly. 14-person project team at Ventek-Air.'),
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
        ('Electrical and substation', 'MV/HV cables, transformers, switchgear, protection, RTU, SCADA, PLC, earthing'),
        ('Standards', 'IEC 61936, EN 50522, DS/HD 60364, AB 18, ABT 18'),
        ('Design tools', 'AutoCAD, SEE, EPLAN. PowerFactory and PSCAD are not claimed.'),
        ('Data and reporting', 'Python, SQL, Excel, KPI reporting, Claude API'),
    ], widths=(3400, 6946), compact=True)
    m.para('Danish and English in writing and speech; English as working language since 2017. Persian native. Driving licence B with manual gearbox.', after=40)

    # ------------------------------------------------------------ requirement matrix, page 4
    m.page_break()
    m.section('REQUIREMENT MATRIX')
    m.models_table('Posting requirements and my documentation', ('Requirement', 'Documentation and status'),
                   ROWS, widths=(3600, 6746), compact=True)

    m.save(path, title='Chief Specialist Engineer (Ramboll)',
           subject='Application Chief Specialist Engineer, electrical system design and grid integration, Ramboll')
    print(path)


if __name__ == '__main__':
    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(os.path.join(ROOT, 'jd'), exist_ok=True)
    write_inputs()
    build(OUT)
