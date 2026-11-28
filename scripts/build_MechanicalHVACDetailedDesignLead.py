# -*- coding: utf-8 -*-
"""Mechanical & HVAC Detailed Design Lead (Denmark, 12 months, onsite/project-based). English posting, no company named.

English posting -> English document. Masterdesign (scripts/master_design.py): letter page 1, CV pages 2-3,
requirement matrix page 4. Only facts from the master CV and user confirmations.
Documented as far as it goes: HVAC-related operation at Biofos (2017-2022, about 5 years) and ventilation/climate
installation at ELOHVAC (2023-2026, about 3.5 years), together about 8.5 years of HVAC operation and installation, not design.
Not documented and therefore not claimed: 8+ years of detailed design, AHUs, air distribution, pressure regimes,
CSA, utilities, formal lead or work-package-owner titles, cleanroom HVAC design.
Company unknown: letter opens with "Dear Hiring Team,". Filename uses "ProjectBased" as the employer slot.
"""
import os
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Shahram_Ajloo_NNE_DepartmentManagerEI.docx')
OUT_DIR = os.path.join(ROOT, 'output')
OUT = os.path.join(OUT_DIR, 'Shahram_Ajloo_ProjectBased_MechanicalHVACDetailedDesignLead.docx')
KRAV = os.path.join(ROOT, 'jd', 'MechanicalHVACDetailedDesignLead_krav.txt')
KULTUR = os.path.join(ROOT, 'jd', 'MechanicalHVACDetailedDesignLead_kultur.txt')

NAME = 'SHAHRAM AJLOO'
CONTACT = '+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark'
BANNER_LETTER = 'Mechanical & HVAC Detailed Design Lead · Denmark, 12 months, onsite / project-based'
BANNER_RESUME = 'Mechanical and HVAC packages from design to commissioning in GMP-regulated CAPEX projects'

# (requirement verbatim from posting, documentation and status) — 12 requirements
ROWS = [
    ('Strong mechanical and/or HVAC engineering and project delivery background within pharmaceutical, biotech or other GMP-regulated environments.',
     'Partly documented. GMP-regulated commissioning at Novo Nordisk: CIP/SIP systems, tanks, process piping and instrumentation, with FAT, SAT and IQ/OQ/PQ, and zero critical deviations at handover. '
     'Mechanical or HVAC delivery within GMP is not documented as a separate project.'),
    ('Proven experience working across detailed design, construction and installation phases.',
     'Partly documented. Installation to handover at ELOHVAC, from call-out to completed installation, and 11 construction projects from specification to formal handover at Ventek-Air. '
     'Design: AutoCAD from electrical and mechanical design, and AI-assisted design calculations and sizing with checks before delivery, from 2024.'),
    ('Previous experience as a Mechanical/HVAC Lead, Detailed Design Lead, Work Package Owner, Package Owner or similar client-side role.',
     'Partly documented. No role with these titles is held. Package-level responsibility for ELOHVAC installations: offers, planning, subcontractors and handover. '
     'Project lead on 37 CAPEX projects at Novo Nordisk, with schedule, economy and risk.'),
    ('Strong understanding of mechanical systems and HVAC, including AHUs, air distribution, environmental control and pressure regimes.',
     'Partly documented. HVAC operation at Biofos (2017 to 2022): pumps, HVAC and critical systems in 24/7 operation. Ventilation and climate installation at ELOHVAC (2023 to 2026). '
     'Indoor climate calculations since 2003 (user-confirmed). AHUs, air distribution design and pressure regimes are not documented.'),
    ('Experience managing interfaces with BMS, CSA, Electrical, Piping, Process and Utilities.',
     'Partly documented. BMS and CTS/KNX (user-confirmed), SCADA and PLC, and electrical systems. Process piping and instrumentation at Novo Nordisk. '
     'CSA and utilities interfaces are not documented.'),
    ('Experience coordinating designers, contractors, vendors and multidisciplinary engineering teams.',
     'Documented. Cross-functional leadership of 25 specialists across engineering, procurement and construction at Novo Nordisk. '
     'Subcontractors and suppliers at ELOHVAC and Ventek-Air.'),
    ('Strong detailed design review and technical coordination experience.',
     'Partly documented. Technical review before any offer or document leaves the company, at ELOHVAC and Data Power. '
     'Formal design review boards for detailed design are not documented.'),
    ('Experience working on large-scale, complex CAPEX projects.',
     'Documented. 37 concurrent CAPEX projects of DKK 2 to 10 million each at Novo Nordisk, with schedule, economy, risk and resources across engineering, procurement and construction.'),
    ('Ability to operate effectively between engineering/design teams and construction/site teams.',
     'Documented. Site work and installation at ELOHVAC and Ventek-Air, with the same plan for engineering, procurement and construction at Novo Nordisk. '
     'Daily planning boards and bottleneck analysis at Ventek-Air.'),
    ('Strong communication and stakeholder management skills.',
     'Documented. Monthly reporting to management and client at Novo Nordisk, decision papers, and Danish and English in writing and speech.'),
    ('8+ years of work experience with Detailed Design',
     'Gap. Not documented: eight years of detailed design. Design work includes electrical and mechanical design education, AutoCAD, and AI-assisted design of technical installations from 2024.'),
    ('5+ years of work experience with HVAC',
     'Partly documented. About 5 years of HVAC operation at Biofos (2017 to 2022) and about 3.5 years of ventilation and climate installation at ELOHVAC (2023 to 2026): about 8.5 years in total, '
     'but this is operation and installation, not design. Indoor climate work since 2003 is user-confirmed.'),
]

KULTUR_PHRASES = [
    'to join the client-side project team',
    'taking ownership of mechanical and HVAC packages',
    'act as a key technical point of contact',
    'technically compliant, constructable',
    'successfully transitioned into construction, installation and commissioning',
    'Ability to operate effectively between engineering/design teams and construction/site teams',
    'Strong communication and stakeholder management skills',
    'Ensure design changes and developments are effectively communicated between engineering and construction teams',
]


def write_inputs():
    with open(KRAV, 'w', encoding='utf-8') as f:
        f.write('# Requirements for Mechanical & HVAC Detailed Design Lead (Denmark, 12 months with expected extension, onsite/project-based), English, verbatim from the posting (requirements and poster-added requirements)\n')
        for krav, _ in ROWS:
            f.write(krav + '\n')
    with open(KULTUR, 'w', encoding='utf-8') as f:
        f.write('# Employer phrases from the posting (English, verbatim). The posting has no separate culture section; these are its own phrases about the team and the role.\n')
        for phrase in KULTUR_PHRASES:
            f.write(phrase + '\n')


def build(path):
    m = MasterDoc(TEMPLATE, lang='en-GB')
    m.header_banner(NAME, BANNER_LETTER, 'Måløv, Denmark · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo')
    m.meta('28 November 2026')
    m.meta('Denmark · 12 months with expected extension · onsite / project-based · client not named in posting')
    m.para('Dear Hiring Team,', after=8, line=236)

    def lp(text, after=52):
        return m.para(text, after=after, line=236)

    def sub(text):
        p = m._p(spacing_after=20, spacing_before=60, line=260, justify=False, keep_next=True)
        m._run(p, text, bold=True, color='002B5C')
        return p

    # ------------------------------------------------------------ letter, page 1
    lp('I am applying for the Mechanical & HVAC Detailed Design Lead role. The role is to join the client-side project team, '
       'taking ownership of mechanical and HVAC packages from detailed design through construction, installation and commissioning, and to act as a key technical point of contact. '
       'The packages have to be technically compliant, constructable, and successfully transitioned into construction, installation and commissioning. '
       'That is the sequence I have worked in on GMP-regulated CAPEX projects, and I would bring that discipline to the package.')

    sub('Design that survives construction')
    lp('At Novo Nordisk I commissioned CIP/SIP systems, tanks, process piping and instrumentation with FAT, SAT and IQ/OQ/PQ, and I handed over with zero critical deviations. '
       'For each package I check that the design can be built in the sequence the site needs before it goes out. At ELOHVAC and Data Power I apply technical review before any offer or document leaves the company, '
       'and I use AI-assisted calculations for sizing and design variants, checked before they reach the client.')

    sub('Interfaces across the project')
    lp('I have coordinated 25 specialists across engineering, procurement and construction at Novo Nordisk, and I have run 37 concurrent CAPEX projects with one plan for schedule, '
       'economy and risk. I have worked with BMS, CTS and KNX, SCADA and PLC, electrical systems and process piping. The interfaces I have not yet managed are CSA and utilities, '
       'and I would name that gap early in the package review.')

    sub('HVAC in operation and installation')
    lp('I have run pumps, HVAC and critical systems in 24/7 operation at Biofos from 2017 to 2022, and I have installed ventilation and climate systems through to handover at ELOHVAC from 2023 to 2026. '
       'That is about 8.5 years of HVAC work, in operation and installation. I have not held a design-lead title, and I do not hold eight years of detailed design. '
       'AHUs, air distribution and pressure regimes are not part of my documented experience.')

    sub('Communication with engineering and site')
    lp('Ensure design changes and developments are effectively communicated between engineering and construction teams. '
       'I write monthly reporting for management and clients and decision papers in Danish and English. '
       'Strong communication and stakeholder management skills are what I bring to each package. Ability to operate effectively between engineering/design teams and construction/site teams is the part of the role I would start with, '
       'and I would welcome a conversation about the first package scope and how the interfaces are split.', after=44)
    lp('Kind regards', after=8)
    lp('Shahram Ajloo', after=8)

    # ------------------------------------------------------------ CV, pages 2-3
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, 'PROFILE')
    m.para('Licensed electrical master craftsman (LV/MV/HV) with about 8.5 years of HVAC operation and installation at Biofos and ELOHVAC, '
           'GMP commissioning under FAT, SAT and IQ/OQ/PQ at Novo Nordisk, and 37 concurrent CAPEX projects. '
           'Interfaces with BMS, CTS/KNX, SCADA, electrical and process piping. Eight years of detailed design and AHU and pressure-regime experience are not documented. '
           'PRINCE2 certified. Danish and English.', after=32)

    m.section('TECHNICAL AND PROJECT WORK')
    tasks = [
        ('HVAC and ventilation',
         'Operation of pumps, HVAC and critical systems in 24/7 operation at Biofos. Ventilation and climate installation through to handover at ELOHVAC.'),
        ('Commissioning under GMP',
         'CIP/SIP systems, tanks, process piping and instrumentation at Novo Nordisk, with FAT, SAT and IQ/OQ/PQ.'),
        ('Design and calculation',
         'AutoCAD from electrical and mechanical design. AI-assisted calculations, sizing and design variants, checked before delivery.'),
        ('Interfaces and systems',
         'BMS, CTS and KNX, SCADA and PLC, electrical systems, switchboards and UPS. Process piping at Novo Nordisk.'),
    ]
    for head, body in tasks:
        m.bullet(head, body, after=24)

    m.section('LEADERSHIP, CONTRACTORS AND CAPEX')
    tasks = [
        ('CAPEX portfolio',
         '37 concurrent CAPEX projects of DKK 2 to 10 million each at Novo Nordisk, with schedule, economy, risk and resources.'),
        ('Coordination',
         '25 specialists across engineering, procurement and construction at Novo Nordisk. Subcontract and supplier management at ELOHVAC and Ventek-Air.'),
        ('Planning',
         'Daily planning boards and bottleneck analysis at Ventek-Air. Monthly reporting to management and client.'),
        ('Quality',
         'ISO 9001-based quality management, audits and handover documentation at ELOHVAC. GMP, FDA and EMA compliance at Novo Nordisk.'),
    ]
    for head, body in tasks:
        m.bullet(head, body, after=24)

    m.section('EXPERIENCE')
    jobs = [
        ('CTO for the AI department and licensed electrical master craftsman, responsible for electrical and ventilation work',
         'Data Power Consultant ApS · Copenhagen · 2024 to present',
         [('', 'Responsible for the AI and AI coding department with 4 to 10 people. Technical and industrial applications from requirements to handover.'),
          ('', 'Electrical and ventilation work with full P&L responsibility. From November 2026 also the electrical activities from ELOHVAC.'),
          ('', 'Five electricians and three apprentices managed directly.')]),
        ('Owner and technical director, licensed electrical master craftsman',
         'ELOHVAC ApS · Copenhagen · May 2023 to November 2026 (company closed)',
         [('', 'Ventilation and climate installation through to handover, for business customers. Tenders, calculations, schedules and subcontractors. Full P&L responsibility.'),
          ('', 'Piecework and measurement, with piecework letters and handling of additional and reduced work.')]),
        ('Senior commissioning engineer and project lead, electrical systems',
         'Novo Nordisk A/S · Kalundborg and Bagsværd · November 2022 to July 2024',
         [('', '37 concurrent construction and CAPEX projects, with schedule, economy and risk across engineering, procurement and construction.'),
          ('', 'GMP commissioning with FAT, SAT and IQ/OQ/PQ. Cross-functional leadership of 25 specialists. SAP ERP for economy and fixed assets.')]),
        ('Project and workshop leader',
         'Ventek-Air · Copenhagen · January 2022 to November 2022',
         [('', '11 concurrent construction projects from specification to formal handover, with a 14-person team.'),
          ('', 'Tenders, offers, subcontractors and contract basis.')]),
        ('Maintenance and operations manager, workshop technician',
         'Biofos (Lynetten) · Copenhagen · August 2017 to January 2022',
         [('', 'Operation and maintenance of pumps, HVAC, high-voltage switchboards and SCADA in 24/7 operation.'),
          ('', 'Leadership of shift operations teams at management level.')]),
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
    m.edu('Refrigeration and air-conditioning (AMU)', 'Mercantec · 2021')
    m.edu('PRINCE2, certified', 'AXELOS / PeopleCert')
    m.para('Lean and Six Sigma applied in practice, not certified: DMAIC, 5S, PDCA, VSM, A3, Kaizen, SMED, TPM, '
           '5 Why, Ishikawa and FMEA.', after=48)

    m.section('SKILLS')
    m.models_table('Tools and systems', ('Area', 'Tools'), [
        ('Design', 'AutoCAD, AI-assisted calculation and sizing, electrical and mechanical design'),
        ('HVAC and systems', 'Ventilation, climate, pumps, BMS, CTS, KNX, SCADA, PLC'),
        ('Commissioning and quality', 'FAT, SAT, IQ/OQ/PQ, GMP, ISO 9001, audits, handover documentation'),
        ('Project control', 'SAP ERP, Excel, Python, Claude API, PRINCE2'),
        ('Leadership', 'MUS, 1:1 meetings, situational leadership (SLII), GROW, Standard Work'),
    ], widths=(3400, 6946), compact=True)
    m.para('Danish and English in writing and speech; English as working language since 2017. Persian native. Driving licence B with manual gearbox.', after=40)

    # ------------------------------------------------------------ requirement matrix, page 4
    m.page_break()
    m.section('REQUIREMENT MATRIX')
    m.models_table('Posting requirements and my documentation', ('Requirement', 'Documentation and status'),
                   ROWS, widths=(3600, 6746), compact=True)

    m.save(path, title='Mechanical & HVAC Detailed Design Lead',
           subject='Application Mechanical & HVAC Detailed Design Lead')
    print(path)


if __name__ == '__main__':
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
