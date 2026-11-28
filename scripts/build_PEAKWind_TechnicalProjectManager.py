# -*- coding: utf-8 -*-
"""Technical Project Manager – Engineering (PEAK Wind, WTG & BoP Engineering), no reference number, location not stated.

English posting -> English document. Masterdesign (scripts/master_design.py): letter page 1, CV pages 2-3,
requirement matrix page 4. Only facts from the master CV and user confirmations (28.11.2026):
- Wind: no WTG, BoP or offshore wind experience. Only general energy-sector experience (user-confirmed, not named).
- PowerPoint: used (user-confirmed, 28.11.2026). Excel: daily use.
- Project management: dated project-lead roles 2022 to 2026 are documented (about 4 years, overlapping). The user states
  "more than 4 years"; that claim is not written until the earlier roles are dated.
Company: PEAK Wind. No named contact: "Dear Hiring Team,".
"""
import os
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Shahram_Ajloo_NNE_DepartmentManagerEI.docx')
OUT_DIR = os.path.join(ROOT, 'output')
OUT = os.path.join(OUT_DIR, 'Shahram_Ajloo_PEAKWind_TechnicalProjectManagerEngineering.docx')
KRAV = os.path.join(ROOT, 'jd', 'PEAKWind_TechnicalProjectManager_krav.txt')
KULTUR = os.path.join(ROOT, 'jd', 'PEAKWind_TechnicalProjectManager_kultur.txt')

NAME = 'SHAHRAM AJLOO'
CONTACT = '+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark'
BANNER_LETTER = 'Technical Project Manager, Engineering · WTG & BoP Engineering · PEAK Wind'
BANNER_RESUME = 'Project delivery across electrical, HVAC and process interfaces, from design to handover'

# (requirement verbatim from posting, documentation and status) — 9 requirements
ROWS = [
    ('A degree in a relevant field such as Mechanical Engineering, Electrical Engineering, Civil Engineering, or a related technical discipline.',
     'Documented as related. B.Tech (EQF6) in technology management and mechanical engineering, 2017 to 2022. EQF6 electrical engineering. '
     'Licensed electrical master craftsman (LV/MV/HV), Danish Safety Technology Authority, May 2023.'),
    ('Solid technical and practical knowledge of wind turbine systems (WTG) and/or Balance of Plant (BoP) engineering within the offshore wind industry.',
     'Gap. No wind turbine, BoP or offshore wind experience is documented. General energy-sector experience is user-confirmed but not tied to a technology or project. '
     'Related: electrical systems, switchboards, UPS and substation-type HV work at Biofos and ELOHVAC, and commissioning at Novo Nordisk.'),
    ('3-5 years experience as a Technical Project Manager, leading multidisciplinary engineering projects and managing technical, commercial, and stakeholder interfaces.',
     'Partly documented. Dated project-lead roles: Ventek-Air (January to November 2022), Novo Nordisk (November 2022 to July 2024), ELOHVAC (May 2023 to November 2026). '
     'Overlapping periods, about 4 years in total. Earlier roles are being dated before the total is stated. Titled Technical Project Manager: not held.'),
    ('Clear and effective communication skills in English, both spoken and written.',
     'Documented. English as working language in international projects since 2017. Professional level in writing and speech.'),
    ('A structured approach to problem-solving and the ability to take initiative.',
     'Documented. 5 Whys, Ishikawa, A3 and PDCA used in practice. Own initiative in ELOHVAC, Data Power and the AI department.'),
    ('A collaborative mindset and the ability to thrive in an international, cross-functional team.',
     'Documented. 25 specialists across engineering, procurement and construction at Novo Nordisk. International project work since 2017.'),
    ('Experienced working across engineering disciplines, taking a holistic, commercial, and practical approach to solving challenges.',
     'Documented. Full P&L responsibility at ELOHVAC and Data Power. 37 concurrent CAPEX projects at Novo Nordisk with schedule, economy and risk. '
     'Tenders, offers and contract basis at ELOHVAC and Ventek-Air.'),
    ('Comfortable balancing project management responsibilities with hands-on technical problem-solving, and motivated by working at the interface between engineering and operations.',
     'Documented. Operation of pumps, HVAC and high-voltage systems at Biofos, 2017 to 2022, followed by installation and commissioning. Hands-on work and project leadership in the same roles.'),
    ('Experienced user of Excel and PowerPoint for analysis, reporting, and client presentations.',
     'Documented for Excel: daily use, reporting and automated reporting. PowerPoint: used, user-confirmed 28.11.2026.'),
]

KULTUR_PHRASES = [
    'work at the interface between engineering and operations',
    'A collaborative mindset',
    'thrive in an international, cross-functional team',
    'A structured approach to problem-solving',
    'the ability to take initiative',
    'share knowledge',
    'a flat organisational structure where your ideas are welcomed',
    'Comfortable balancing project management responsibilities with hands-on technical problem-solving',
]


def write_inputs():
    with open(KRAV, 'w', encoding='utf-8') as f:
        f.write('# Requirements for Technical Project Manager – Engineering (PEAK Wind, WTG & BoP Engineering), English, verbatim from the posting\n')
        for krav, _ in ROWS:
            f.write(krav + '\n')
    with open(KULTUR, 'w', encoding='utf-8') as f:
        f.write('# Employer expressions for Technical Project Manager – Engineering (PEAK Wind), verbatim from the posting\n')
        for phrase in KULTUR_PHRASES:
            f.write(phrase + '\n')


def build(path):
    m = MasterDoc(TEMPLATE, lang='en-GB')
    m.header_banner(NAME, BANNER_LETTER, 'Måløv, Denmark · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo')
    m.meta('28 November 2026')
    m.meta('PEAK Wind · WTG & BoP Engineering · Technical Project Manager, Engineering · reviewed on an ongoing basis')
    m.para('Dear Hiring Team,', after=8, line=236)

    def lp(text, after=52):
        return m.para(text, after=after, line=236)

    def sub(text):
        p = m._p(spacing_after=20, spacing_before=60, line=260, justify=False, keep_next=True)
        m._run(p, text, bold=True, color='002B5C')
        return p

    # ------------------------------------------------------------ letter, page 1
    lp('A wind package is rarely late because of one turbine. It is late because the interface between the turbine supplier, the balance of plant contractor, '
       'the certification body and the operator was not closed in time. The role is to lead those interfaces from initiation to handover, and that is where I would start.')

    sub('Interfaces before the schedule')
    lp('For each workstream I would set up one interface register: the scope boundary, the owner on each side, the document that defines the interface, '
       'and the date it has to be closed. Turbine systems, electrical infrastructure, foundations, cables, substations and structure all meet at points like these. '
       'The electrical interfaces are where I have worked most: switchboards, UPS and high-voltage systems at Biofos, and commissioning of electrical and process systems at Novo Nordisk.')

    sub('Documentation that closes the project')
    lp('Handover fails when the manufacturing dossier, commissioning records and as-built drawings arrive in three different versions. I would review them against the '
       'same register from the start, so that the close-out is a check and not a search. At Novo Nordisk, FAT, SAT and IQ/OQ/PQ records had to be complete before handover, '
       'with no critical deviations. The same discipline applies to quality records and certificates in a wind project.')

    sub('Risk and decisions for the client')
    lp('Risks belong in one log with an owner, a cost estimate and a decision date. Each recommendation to the client should show what it changes in schedule and budget, '
       'so the client can decide quickly. I have run this kind of reporting on 37 CAPEX projects, and I build the reporting tools myself in Excel, Python and SQL.')

    sub('Where I would need to learn')
    lp('I have not worked on wind turbines, balance of plant or offshore wind. I would learn the WTG and BoP interfaces from the team’s own documents, '
       'the first two project reviews and the engineers who wrote them, and I would say early where my knowledge is still thin. Work at the interface between engineering and operations '
       'is the part I know well: the plant has to run after the project team leaves.')

    sub('First 90 days')
    lp('In the first month I would review the open interface register on the projects I take over. In months two and three I would tighten the reporting '
       'to one page per project and agree the handover checklist with the operations side. I would ask every team to keep the register current and to share knowledge across the group, because a flat organisational structure '
       'where your ideas are welcomed still needs a single version of the truth.')

    lp('I would welcome a conversation about the first project you want reviewed.', after=44)
    lp('Kind regards', after=8)
    lp('Shahram Ajloo', after=8)

    # ------------------------------------------------------------ CV, pages 2-3
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, 'PROFILE')
    m.para('Project leader with a licence as electrical master craftsman (LV/MV/HV), working at Novo Nordisk, ELOHVAC and Ventek-Air. '
           'Commissioning under GMP with FAT, SAT and IQ/OQ/PQ, 37 concurrent CAPEX projects, and operation of pumps, HVAC and high-voltage systems at Biofos. '
           'Works across electrical, HVAC and process interfaces, and comfortable balancing project management with hands-on technical problem-solving. '
           'Excel, Python and SQL in daily use; PowerPoint used for reporting. Danish and English.', after=32)

    m.section('PROJECT DELIVERY')
    tasks = [
        ('Interface and handover management',
         'Interface registers and handover checklists between engineering, contractors, suppliers and operations. Closing of FAT, SAT and IQ/OQ/PQ records at Novo Nordisk.'),
        ('Engineering disciplines',
         'Electrical systems, switchboards, UPS, BMS, CTS and KNX, SCADA and PLC, HVAC and process piping across design, installation and commissioning.'),
        ('Commercial and reporting',
         'Full P&L responsibility at ELOHVAC and Data Power. Tenders, offers, contract basis and cost follow-up. Excel reporting and automated reporting in Python and SQL.'),
    ]
    for head, body in tasks:
        m.bullet(head, body, after=24)

    m.section('LEADERSHIP AND CAPEX')
    tasks = [
        ('CAPEX portfolio',
         '37 concurrent CAPEX projects of DKK 2 to 10 million each at Novo Nordisk, with schedule, economy and risk.'),
        ('Coordination',
         '25 specialists across engineering, procurement and construction at Novo Nordisk. Subcontractor and supplier management at ELOHVAC and Ventek-Air.'),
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
          ('', 'Electrical and ventilation work with full P&L responsibility. Excel, Python and SQL in daily data work.')]),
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
        ('Project control', 'Interface registers, handover checklists, risk logs, SAP ERP, PRINCE2'),
        ('Electrical and plant', 'Switchboards, UPS, BMS, CTS, KNX, SCADA, PLC, HVAC, process piping'),
        ('Commissioning and quality', 'FAT, SAT, IQ/OQ/PQ, GMP, handover documentation'),
        ('Reporting and data', 'Excel, PowerPoint, Python, SQL, KPI reporting, Claude API'),
    ], widths=(3400, 6946), compact=True)
    m.para('Danish and English in writing and speech; English as working language since 2017. Persian native. Driving licence B with manual gearbox.', after=40)

    # ------------------------------------------------------------ requirement matrix, page 4
    m.page_break()
    m.section('REQUIREMENT MATRIX')
    m.models_table('Posting requirements and my documentation', ('Requirement', 'Documentation and status'),
                   ROWS, widths=(3600, 6746), compact=True)

    m.save(path, title='Technical Project Manager – Engineering (PEAK Wind)',
           subject='Application Technical Project Manager – Engineering, PEAK Wind')
    print(path)


if __name__ == '__main__':
    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(os.path.join(ROOT, 'jd'), exist_ok=True)
    write_inputs()
    build(OUT)
