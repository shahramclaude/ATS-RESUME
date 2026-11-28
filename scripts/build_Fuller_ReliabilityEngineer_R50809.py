# -*- coding: utf-8 -*-
"""Reliability Engineer III (Fuller Technologies, ex-FLSmidth Cement), R50809, Copenhagen (CEM).

English posting -> English document. Masterdesign (scripts/master_design.py): letter page 1, CV pages 2-3,
requirement matrix page 4. Only facts from the master CV and user confirmations.
User confirmations 28.11.2026: travel up to 10% accepted for this role; B.Tech accepted as the bachelor-level degree;
experience with FMECA, RCM and related methods ("har arbejdet med alle"), applied to equipment (no details given).
Not documented and therefore not claimed: reliability engineering title, cement/mining experience, ILS/IPS,
S-Series, Power BI, mentoring of reliability engineers, FMECA model volume.
Company: Fuller Technologies (formerly FLSmidth Cement). Posting names no contact: "Dear Hiring Team,".
"""
import os
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Shahram_Ajloo_NNE_DepartmentManagerEI.docx')
OUT_DIR = os.path.join(ROOT, 'output')
OUT = os.path.join(OUT_DIR, 'Shahram_Ajloo_Fuller_ReliabilityEngineer_R50809.docx')
KRAV = os.path.join(ROOT, 'jd', 'Fuller_ReliabilityEngineer_R50809_krav.txt')
KULTUR = os.path.join(ROOT, 'jd', 'Fuller_ReliabilityEngineer_R50809_kultur.txt')

NAME = 'SHAHRAM AJLOO'
CONTACT = '+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark'
BANNER_LETTER = 'Reliability Engineer III · Copenhagen (CEM) · R50809 · Full time'
BANNER_RESUME = 'Reliability engineering from failure mode to maintenance task and spare part'

# (requirement verbatim from posting, documentation and status) — 12 rows
ROWS = [
    ('Bachelor’s degree in Mechanical Engineering or a related engineering discipline.',
     'Accepted as related. B.Tech (EQF6) in technology management and mechanical engineering, Copenhagen School of Marine Engineering & Technology Management, 2017 to 2022. '
     'Plus EQF6 electrical engineering and licensed electrical master craftsman (LV/MV/HV). No degree titled Mechanical Engineering.'),
    ('At least eight years of experience in reliability engineering, maintenance engineering, asset management, or a related field.',
     'Partly documented. About 4.5 years as maintenance and operations manager at Biofos, 2017 to 2022, and installation and service at ELOHVAC, 2023 to 2026. '
     'No reliability engineering title. Eight years in these fields is not documented as one continuous period.'),
    ('Extensive experience developing and applying Failure Mode, Effects, and Criticality Analysis (FMECA) or similar reliability methodologies.',
     'Partly documented. FMEA used in practice (verified toolbox). Experience with FMECA, RCM and related methods is user-confirmed, applied to equipment. '
     'Scope, number of models and the equipment covered are not documented, so "extensive" is not claimed.'),
    ('Experience with Integrated Logistic Support (ILS), Integrated Product Support (IPS), Reliability-Centered Maintenance (RCM), or comparable methodologies.',
     'Partly documented. RCM and maintenance planning, user-confirmed, applied to equipment in operation. ILS and IPS are not documented: '
     'I have not written logistic support analysis or product support packages. In the first 90 days I would learn the existing ILS and IPS basis from the programme team.'),
    ('Experience supporting heavy industrial equipment, preferably within cement, mining, aggregates, power generation, oil and gas, or another process industry.',
     'Partly documented. Biofos wastewater plant: pumps, HVAC, high-voltage switchboards and SCADA in 24/7 operation. Novo Nordisk: process piping, tanks, CIP/SIP systems. '
     'Cement, mining, aggregates, oil and gas are not documented.'),
    ('Fluency in written and spoken English.',
     'Documented. English as working language in international projects since 2017. Danish native-level in writing and speech.'),
    ('Willingness to travel up to 10%.',
     'Confirmed for this role by the user, 28.11.2026. The Saildrone travel confirmation (50 to 75 %) applies to Saildrone only.'),
    ('Proficiency in software, scripting, and analytics tools such as Python, SQL, and Power BI.',
     'Partly documented. Scripting in daily use in AI and data work (Data Power), with SQL in daily use as well. Power BI is interest only and is not claimed.'),
    ('Familiarity with S-Series standards, including S1000D, S2000M, and S3000L.',
     'Not documented. I have not worked with S1000D, S2000M or S3000L. Their use in this role would be learned from the existing documentation set in the first 90 days, not claimed here.'),
    ('Experience providing technical leadership, mentoring, or leading technical projects.',
     'Documented. Leadership of 5 electricians and 3 apprentices, 14-person project team at Ventek-Air, 25 specialists at Novo Nordisk. '
     'Mentoring of reliability engineers is not documented.'),
    ('Strong analytical, critical-thinking, and problem-solving skills.',
     'Documented. Fault diagnosis on industrial electrical and mechanical systems at ARJ and Biofos. Root cause tools in practice: 5 Whys, Ishikawa, A3.'),
    ('Sound knowledge of mechanical equipment and engineering principles.',
     'Documented. Pumps, valves, sensors, HVAC and process piping from operation at Biofos and commissioning at Novo Nordisk. '
     'Electromechanical technician at ARJ, 2003 to 2010.'),
]

KULTUR_PHRASES = [
    'People behind the solutions',
    'tools and support to develop your skills',
    'service-oriented approach',
    'collaborative',
    'Effective troubleshooting and decision-making abilities',
    'Clear written and verbal communication skills',
    'Strong analytical, critical-thinking, and problem-solving skills',
    'Sound knowledge of mechanical equipment and engineering principles',
]


def write_inputs():
    with open(KRAV, 'w', encoding='utf-8') as f:
        f.write('# Requirements for Reliability Engineer III (Fuller Technologies, R50809, Copenhagen), English, verbatim from the posting\n')
        for krav, _ in ROWS:
            f.write(krav + '\n')
    with open(KULTUR, 'w', encoding='utf-8') as f:
        f.write('# Employer expressions for Reliability Engineer III (R50809), verbatim from the posting\n')
        for phrase in KULTUR_PHRASES:
            f.write(phrase + '\n')


def build(path):
    m = MasterDoc(TEMPLATE, lang='en-GB')
    m.header_banner(NAME, BANNER_LETTER, 'Måløv, Denmark · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo')
    m.meta('28 November 2026')
    m.meta('Fuller Technologies · Copenhagen (CEM) · Full time · Application deadline 1 January 2027 (as shown on the posting)')
    m.para('Dear Hiring Team,', after=8, line=236)

    def lp(text, after=52):
        return m.para(text, after=after, line=236)

    def sub(text):
        p = m._p(spacing_after=20, spacing_before=60, line=260, justify=False, keep_next=True)
        m._run(p, text, bold=True, color='002B5C')
        return p

    # ------------------------------------------------------------ letter, page 1
    lp('A FMECA is only as useful as the maintenance action it leads to. If a failure mode does not end in a maintainable part, a task '
       'and a spare that is in stock, the model stays a spreadsheet. Fuller’s own line is People behind the solutions, and for this role that means the people in the plant who will act on the model. That is the part I would focus on first.')

    sub('From failure mode to task and spare part')
    lp('For each critical item of equipment I would start from the failure modes the plant has actually seen, and trace each one to the part, '
       'the maintenance task that prevents or detects it, and the spare that the task needs. Where a failure mode is not yet in the data, '
       'it is marked as an assumption together with the signal that will confirm or reject it. I have worked with FMEA in practice, and with FMECA, '
       'RCM and maintenance planning applied to equipment in operation.')

    sub('Data before dashboards')
    lp('Data from cement plants comes from many systems, and it is never as clean as the model needs. Before the first analysis, one definition has to be agreed '
       'for each failure code, alarm and maintenance event, so that results from one site can be compared with another. My scripting and queries are in daily use, '
       'and I build the reporting myself, so the path from raw data to a recommendation is short and can be checked. I would test each spare parts link against the maintenance record before it goes into the model.')

    sub('Root cause and handover')
    lp('When a failure repeats, the root cause analysis should end in a change the maintenance team can carry out. I have worked with 5 Whys, '
       'Ishikawa and A3 for that purpose. On GMP systems at Novo Nordisk, commissioning and handover had to hold up to FAT, SAT and IQ/OQ/PQ, with no critical deviations at handover. '
       'Effective troubleshooting and decision-making abilities matter here, because an investigation only helps if the decision that follows is clear and is written down. The same discipline applies to a recommendation that goes to a customer.')

    sub('Working across Remote Services and Product')
    lp('Remote Services, Product Management and the ORS Product Manager each read the same output for a different purpose. At Novo Nordisk I coordinated 25 specialists '
       'across engineering, procurement and construction. I would work in a collaborative way. Clear written and verbal communication skills matter most at that review, because each recommendation needs an owner, a cost and a plant that has agreed to it. A service-oriented approach means the recommendation has to reach the plant in a form the team can act on.')

    sub('First 90 days')
    lp('In the first month I would review the existing FMECA models for the most critical equipment and mark which failure modes are backed by data. '
       'In months two and three I would close the largest gaps and set the standard for how a model is updated, checked and approved across plants. '
       'Cement, mining and S-Series documentation (S1000D, S2000M, S3000L) are new to me. Fuller describes tools and support to develop your skills as part of the role, and I would use them to learn these standards from the existing models and the people who built them.')

    lp('I would welcome a conversation about the first two models you want reviewed.', after=44)
    lp('Kind regards', after=8)
    lp('Shahram Ajloo', after=8)

    # ------------------------------------------------------------ CV, pages 2-3
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, 'PROFILE')
    m.para('Licensed electrical master craftsman (LV/MV/HV) with about 8.5 years in HVAC operation and installation, '
           'GMP commissioning under FAT, SAT and IQ/OQ/PQ, and 37 concurrent CAPEX projects. Works with FMEA in practice, and with FMECA, RCM and maintenance planning. '
           'Scripting and SQL in daily use. PRINCE2 certified. Danish and English.', after=32)

    m.section('MAINTENANCE, RELIABILITY AND TECHNICAL WORK')
    tasks = [
        ('Maintenance of critical plant',
         'Operation and maintenance of pumps, HVAC, high-voltage switchboards and SCADA in 24/7 operation at Biofos.'),
        ('Failure analysis',
         'Fault diagnosis on industrial electrical and mechanical systems. Root cause work with 5 Whys, Ishikawa and A3.'),
        ('FMEA, FMECA and RCM',
         'FMEA used in practice. FMECA and RCM applied to equipment in operation (user-confirmed; scope is not documented here).'),
        ('Commissioning and handover',
         'CIP/SIP systems, tanks, process piping and instrumentation at Novo Nordisk, with FAT, SAT and IQ/OQ/PQ and no critical deviations at handover.'),
        ('Data and reporting',
         'Scripting and SQL in daily use. KPI reporting and automated reporting built for operations and management.'),
    ]
    for head, body in tasks:
        m.bullet(head, body, after=24)

    m.section('LEADERSHIP AND CAPEX')
    tasks = [
        ('Coordination',
         '25 specialists across engineering, procurement and construction at Novo Nordisk. Monthly reporting to management and client.'),
        ('CAPEX portfolio',
         '37 concurrent CAPEX projects of DKK 2 to 10 million each at Novo Nordisk, with schedule, economy and risk.'),
        ('People leadership',
         '5 electricians and 3 apprentices managed directly. 14-person project team at Ventek-Air. 12 mechanics and technicians at ARJ.'),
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
         [('', 'Ventilation and climate installation through to handover. Tenders, calculations, schedules and subcontractors.'),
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
    m.para('FMEA, 5 Whys, Ishikawa and A3 used in practice. Lean and Six Sigma applied in practice, not certified.', after=48)

    m.section('SKILLS')
    m.models_table('Tools and systems', ('Area', 'Tools'), [
        ('Reliability and maintenance', 'FMEA, FMECA and RCM (user-confirmed), maintenance planning, root cause analysis'),
        ('Plant systems', 'Pumps, HVAC, high-voltage switchboards, SCADA, PLC, BMS, CTS, KNX, process piping'),
        ('Commissioning and quality', 'FAT, SAT, IQ/OQ/PQ, GMP, handover documentation'),
        ('Data and reporting', 'Python, SQL, Excel, SAP ERP, KPI reporting, Claude API'),
        ('Leadership', 'Monthly reporting, 1:1 meetings, situational leadership, PRINCE2'),
    ], widths=(3400, 6946), compact=True)
    m.para('Danish and English in writing and speech; English as working language since 2017. Persian native. Driving licence B with manual gearbox.', after=40)

    # ------------------------------------------------------------ requirement matrix, page 4
    m.page_break()
    m.section('REQUIREMENT MATRIX')
    m.models_table('Posting requirements and my documentation', ('Requirement', 'Documentation and status'),
                   ROWS, widths=(3600, 6746), compact=True)

    m.save(path, title='Reliability Engineer III (R50809)',
           subject='Application Reliability Engineer III, Fuller Technologies, R50809')
    print(path)


if __name__ == '__main__':
    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(os.path.join(ROOT, 'jd'), exist_ok=True)
    write_inputs()
    build(OUT)
