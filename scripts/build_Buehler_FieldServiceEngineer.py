# -*- coding: utf-8 -*-
"""Field Service Engineer, Customer Service (Bühler Denmark A/S, Skovlunde), permanent, 80-100 %, start 01.02.2027.

English posting -> English document. Masterdesign (scripts/master_design.py): letter page 1, CV pages 2-3,
requirement matrix page 4. Only facts from the master CV and user confirmations (28.11.2026):
- Travel in Denmark, Sweden and Norway: user confirms for this role.
- Swedish and Norwegian working language: NOT claimed (master: Svensk professionelt = NEJ). Not mentioned in the text.
- Machine programs uploaded to machine controls (PLC/CNC): NOT documented, user answered no. Stated as a gap.
- Certificate-level education: elautoriseret maskinmester (LV/MV/HV, May 2023), B.Tech, EQF6 electrical engineering.
  Not an electrician apprenticeship (svendebrev not documented).
Company: Bühler Denmark A/S, Tonsbakken 14 A, Skovlunde. No named contact: "Dear Hiring Team,".
"""
import os
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Shahram_Ajloo_NNE_DepartmentManagerEI.docx')
OUT_DIR = os.path.join(ROOT, 'output')
OUT = os.path.join(OUT_DIR, 'Shahram_Ajloo_Buehler_FieldServiceEngineer.docx')
KRAV = os.path.join(ROOT, 'jd', 'Buehler_FieldServiceEngineer_krav.txt')
KULTUR = os.path.join(ROOT, 'jd', 'Buehler_FieldServiceEngineer_kultur.txt')

NAME = 'SHAHRAM AJLOO'
CONTACT = '+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark'
BANNER_LETTER = 'Field Service Engineer, Customer Service · Bühler Denmark · Skovlunde'
BANNER_RESUME = 'Inspection, maintenance, troubleshooting and installation on site, electrical and mechanical'

# (requirement verbatim from posting, documentation and status) — 7 rows
ROWS = [
    ('Certificate level education in electrical, mechanical or process automation.',
     'Documented and above the level. Licensed electrical master craftsman (LV/MV/HV), Danish Safety Technology Authority, May 2023. '
     'B.Tech (EQF6) in technology management and mechanical engineering, 2017 to 2022. EQF6 electrical engineering. '
     'Not an electrician apprenticeship (svendebrev not documented).'),
    ('Communication skills, team oriented, flexible, self-motivated, and driven.',
     'Documented. Coordination of 25 specialists at Novo Nordisk. Daily planning and 1:1 meetings with 5 electricians and 3 apprentices. '
     'Working at night and weekend shifts in 24/7 operation at Biofos.'),
    ('Strong problem-solving skills and customer focus.',
     'Documented. Acute fault finding at Biofos, 24/7. Customer dialogue on installations and service agreements at ELOHVAC, with handover to the client.'),
    ('Perform machine inspections, maintenance, repairs, troubleshooting and installation on-site for different customers around the Nordics (Denmark, Sweden, Norway).',
     'Partly documented. Inspection, maintenance, repair, troubleshooting and installation on site: Biofos, ELOHVAC, Ventek-Air, Novo Nordisk. '
     'Travel in Denmark, Sweden and Norway confirmed by the user for this role. Food and biscuit machinery is not documented.'),
    ('Can operate machine, upload program for machine controls and solve problems.',
     'Partly documented. Operation of pumps, HVAC, high-voltage switchboards and SCADA at Biofos, and fault solving on those systems. '
     'Uploading programs to machine controls (PLC/CNC) is not documented, and the user has confirmed no programming experience. Stated as a gap.'),
    ('Recommend products and services to resolve the needs of customers.',
     'Partly documented. Tenders, offers and technical recommendations at ELOHVAC and Ventek-Air. Product recommendation for machinery is not documented as a sales role.'),
    ('Data and digital tools to prevent malfunctions.',
     'Partly documented. SCADA and KPI reporting at Biofos and Data Power, Python and SQL in daily use. '
     'Predictive maintenance on machine lines is not documented.'),
]

KULTUR_PHRASES = [
    'proactive problem-solver',
    'make customer\'s production more efficient',
    'reach a more sustainable production factory',
    'prevent malfunctions with support from data and digital tools',
    'Communication skills, team oriented, flexible, self-motivated, and driven',
    'Strong problem-solving skills and customer focus',
    'Recommend products and services to resolve the needs of customers',
    'Perform machine inspections, maintenance, repairs, troubleshooting and installation on-site',
]


def write_inputs():
    with open(KRAV, 'w', encoding='utf-8') as f:
        f.write('# Requirements for Field Service Engineer (Bühler Denmark A/S, Skovlunde), English, verbatim from the posting\n')
        for krav, _ in ROWS:
            f.write(krav + '\n')
    with open(KULTUR, 'w', encoding='utf-8') as f:
        f.write('# Employer expressions for Field Service Engineer (Bühler Denmark), verbatim from the posting\n')
        for phrase in KULTUR_PHRASES:
            f.write(phrase + '\n')


def build(path):
    m = MasterDoc(TEMPLATE, lang='en-GB')
    m.header_banner(NAME, BANNER_LETTER, 'Måløv, Denmark · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo')
    m.meta('28 November 2026')
    m.meta('Bühler Denmark A/S · Skovlunde · permanent, 80-100 % · start 1 February 2027')
    m.para('Dear Hiring Team,', after=8, line=236)

    def lp(text, after=52):
        return m.para(text, after=after, line=236)

    def sub(text):
        p = m._p(spacing_after=20, spacing_before=60, line=260, justify=False, keep_next=True)
        m._run(p, text, bold=True, color='002B5C')
        return p

    # ------------------------------------------------------------ letter, page 1
    lp('A biscuit or cracker line rarely fails in one place. A drift in an oven, a worn roller or a sensor that reads late can stop the whole line, '
       'and the customer wants to know within the hour what caused it and how to prevent it. The work of a field service engineer is to be a proactive problem-solver on that line, '
       'and to make customer\'s production more efficient on the day, not only on paper.')

    sub('On site, from the first call')
    lp('On site, I would start with the machine, the operator and the record. What was running, what changed, which alarm came first. '
       'At Biofos I was responsible for fault finding on pumps, HVAC and high-voltage systems in 24/7 operation, and that is the discipline I would bring: '
       'diagnose on the machine, not from the desk, and close the fault with a check that the operator can repeat.')

    sub('Inspection, maintenance and installation')
    lp('Machine inspections, maintenance, repairs and installation are routine work for me on electrical and mechanical systems: pumps, HVAC, high-voltage switchboards and SCADA. '
       'At ELOHVAC and Ventek-Air I took installations through to handover, and at Novo Nordisk the commissioning records had to be complete before handover. '
       'I can travel in Denmark, Sweden and Norway for this role. I do not claim machine programming, and I would ask for training on the control systems of the lines I service first.')

    sub('Data before the failure')
    lp('The best service visit is the one that prevents the failure. I would use the data from the line, the alarm history and the service record to point out what is likely to fail next, '
       'and I would check that prediction against the machine on the next visit. I work with SCADA data, KPI reporting, Python and SQL every day, '
       'so the path from a log to a recommendation is short. Predictive maintenance on a biscuit or cracker line is new to me, and I would say so early. '
       'The aim is to prevent malfunctions with support from data and digital tools, not to replace the operator’s own judgement.')

    sub('Recommendations the customer can act on')
    lp('A recommendation should name the product or service, the reason, the cost and the stop it avoids. At ELOHVAC and Ventek-Air I wrote tenders and offers, and I know that a customer '
       'acts on a recommendation only when the stop it prevents is clear. Communication skills, team oriented, flexible, self-motivated, and driven: '
       'that is how I would work with the operators and the workshop, from the first visit to the next.')

    sub('First 90 days')
    lp('In the first month I would travel with a senior service engineer and learn the lines at Bühler’s customers. In months two and three I would take my own visits, '
       'with a checklist per line and a written record of each fault. The aim is to reach a more sustainable production factory by reducing unplanned stops, '
       'and to make the line easier to keep running for the operator on the next shift.')

    lp('I would welcome a conversation about the line or customer where the next visit would matter most.', after=44)
    lp('Kind regards', after=8)
    lp('Shahram Ajloo', after=8)

    # ------------------------------------------------------------ CV, pages 2-3
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, 'PROFILE')
    m.para('With a licence as electrical master craftsman (LV/MV/HV), I have done inspection, maintenance, troubleshooting and installation on electrical and mechanical systems. '
           'Fault finding in 24/7 operation at Biofos, commissioning under FAT, SAT and IQ/OQ/PQ at Novo Nordisk, and leadership of field teams. '
           'SCADA, Python and SQL in daily use. Travel in Denmark, Sweden and Norway confirmed for this role. Danish and English.', after=32)

    m.section('SERVICE, MAINTENANCE AND FAULT FINDING')
    tasks = [
        ('Preventive maintenance',
         'Scheduled inspection of pumps, HVAC, high-voltage switchboards and SCADA in 24/7 operation at Biofos.'),
        ('Troubleshooting',
         'Acute fault finding on electrical and mechanical systems. Root cause work with 5 Whys, Ishikawa and A3.'),
        ('Installation and commissioning',
         'Installation through to handover at ELOHVAC and Ventek-Air. GMP commissioning at Novo Nordisk with FAT, SAT and IQ/OQ/PQ.'),
        ('Data and reporting',
         'SCADA data, KPI reporting, Python and SQL in daily use.'),
    ]
    for head, body in tasks:
        m.bullet(head, body, after=24)

    m.section('LEADERSHIP AND CUSTOMERS')
    tasks = [
        ('Team coordination',
         '5 electricians and 3 apprentices managed directly. 14-person project team at Ventek-Air. 25 specialists at Novo Nordisk.'),
        ('Customers and tenders',
         'Tenders, offers, service agreements and customer dialogue at ELOHVAC and Ventek-Air, with handover to the client.'),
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
         [('', 'Installation and service projects through to handover. Tenders, calculations, schedules and subcontractors.'),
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
        ('Field service', 'Inspection, maintenance, troubleshooting, installation, commissioning on site'),
        ('Plant systems', 'Pumps, HVAC, high-voltage switchboards, SCADA, PLC (monitoring), BMS, KNX'),
        ('Commissioning and quality', 'FAT, SAT, IQ/OQ/PQ, GMP, handover documentation'),
        ('Data and reporting', 'Python, SQL, Excel, KPI reporting, Claude API'),
    ], widths=(3400, 6946), compact=True)
    m.para('Danish and English in writing and speech; English as working language since 2017. Persian native. Driving licence B with manual gearbox.', after=40)

    # ------------------------------------------------------------ requirement matrix, page 4
    m.page_break()
    m.section('REQUIREMENT MATRIX')
    m.models_table('Posting requirements and my documentation', ('Requirement', 'Documentation and status'),
                   ROWS, widths=(3600, 6746), compact=True)

    m.save(path, title='Field Service Engineer (Bühler Denmark)',
           subject='Application Field Service Engineer, Bühler Denmark A/S, Skovlunde')
    print(path)


if __name__ == '__main__':
    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(os.path.join(ROOT, 'jd'), exist_ok=True)
    write_inputs()
    build(OUT)
