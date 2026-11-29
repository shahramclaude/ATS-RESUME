# -*- coding: utf-8 -*-
"""Service Sales Manager (Bühler Denmark A/S, Skovlunde), permanent, 80-100 %, hybrid. No reference number.

English posting -> English document. Masterdesign (scripts/master_design.py): letter page 1, CV pages 2-3,
requirement matrix page 4. Only facts from the master CV and user confirmations (28.11.2026):
- Sales leadership incl. leading sales teams and performance management (user-confirmed 23.11.2026).
- Indirect sales via dealers, chains and professional recommenders (user-confirmed). CRM, pipeline and forecast (user-confirmed).
- Consulting team leadership and new sales and customer development (user-confirmed 04.11.2026), Novo and ELOHVAC.
- Marketing and commercial or frame agreement work at Novo Nordisk and ELOHVAC (user-confirmed 28.11.2026, general,
  no specific activities, agreements, counterparties or results stated). Written as general, not as specific achievements.
- Service agreements with response time, quality and delivery capability as KPIs (master, P&L).
- Not documented: global frame agreements, marketing strategy for industrial machinery, decision-makers across regions,
  Bühler machinery, food industry.
Company: Bühler Denmark A/S, Tonsbakken 14 A, Skovlunde. No named contact: "Dear Hiring Team,".
"""
import os
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Shahram_Ajloo_NNE_DepartmentManagerEI.docx')
OUT_DIR = os.path.join(ROOT, 'output')
OUT = os.path.join(OUT_DIR, 'Shahram_Ajloo_Buehler_ServiceSalesManager.docx')
KRAV = os.path.join(ROOT, 'jd', 'Buehler_ServiceSalesManager_krav.txt')
KULTUR = os.path.join(ROOT, 'jd', 'Buehler_ServiceSalesManager_kultur.txt')

NAME = 'SHAHRAM AJLOO'
CONTACT = '+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark'
BANNER_LETTER = 'Service Sales Manager · Bühler Denmark · Skovlunde · hybrid'
BANNER_RESUME = 'Service business growth, customer relationships and technical advice from operations'

# (requirement verbatim from posting, documentation and status) — 8 rows
ROWS = [
    ('Bachelor’s degree in engineering, economics, management, or related fields.',
     'Partly documented. B.Tech (EQF6) in technology management and mechanical engineering, 2017 to 2022. '
     'Licensed electrical master craftsman (LV/MV/HV), May 2023. Economics or business degree is not documented.'),
    ('Proven leadership skills: strong decision-making ability, managing and developing people, and conflict management.',
     'Documented for managing and developing people: 5 electricians and 3 apprentices managed directly, 14-person project team at Ventek-Air, '
     '25 specialists at Novo Nordisk, shift operation teams at Biofos. Sales team leadership and performance management: user-confirmed. '
     'Conflict management is not documented as a separate case.'),
    ('Marketing knowledge and capability to help in design strategy.',
     'Partly documented. Marketing and commercial work at Novo Nordisk and ELOHVAC is user-confirmed in general terms. Specific activities, '
     'campaigns, results and products are not stated and are not written here.'),
    ('Fluent in English written and spoken.',
     'Documented as professional level: English as working language in international projects since 2017. Not stated as native or bilingual.'),
    ('Understand the customers’ needs, pain points and desires, and translate these into services solutions to generate a better customer outcome.',
     'Partly documented. Service agreements with response time, quality and delivery capability as KPIs at ELOHVAC. Operational pain points at Biofos, '
     '24/7 operation of pumps, HVAC and high-voltage systems. Translation into a service offer for a machinery customer is not documented.'),
    ('Act as an advisor for Bühler Sales & Service stations and customers for all maintenance, asset productivity, digitalization and asset lifecycle topics.',
     'Partly documented. Maintenance and asset operation at Biofos, SCADA and KPI reporting, and data-driven planning at Data Power. '
     'Asset lifecycle and advisory roles for machinery customers are not documented.'),
    ('Identify key decision makers and build direct and indirect relationships to all decision makers within the customer’s organisation in different regions.',
     'Partly documented. Indirect sales via dealers, chains and professional recommenders, CRM, pipeline and forecast: user-confirmed. '
     'Decision-maker mapping across regions and an informal network are not documented outside Denmark.'),
    ('Design and support activities on global frame agreements and other commercial agreements for Services scope.',
     'Partly documented, in general terms. Commercial agreements for service work at Novo Nordisk and ELOHVAC: user-confirmed, not specified. '
     'Global frame agreements are not documented.'),
]

KULTUR_PHRASES = [
    'proactive and business-oriented person',
    'develop strong relationships with the customer',
    'world-class services solutions',
    'make customer\'s production more efficient',
    'reach a more sustainable production factory',
    'prevent malfunctions with support from data and digital tools',
    'strategic partner and advisor',
    'discover new opportunities to work together for mutual benefit',
]


def write_inputs():
    with open(KRAV, 'w', encoding='utf-8') as f:
        f.write('# Requirements for Service Sales Manager (Bühler Denmark A/S, Skovlunde), English, verbatim from the posting\n')
        for krav, _ in ROWS:
            f.write(krav + '\n')
    with open(KULTUR, 'w', encoding='utf-8') as f:
        f.write('# Employer expressions for Service Sales Manager (Bühler Denmark), verbatim from the posting\n')
        for phrase in KULTUR_PHRASES:
            f.write(phrase + '\n')


def build(path):
    m = MasterDoc(TEMPLATE, lang='en-GB')
    m.header_banner(NAME, BANNER_LETTER, 'Måløv, Denmark · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo')
    m.meta('28 November 2026')
    m.meta('Bühler Denmark A/S · Skovlunde · permanent, 80-100 % · hybrid')
    m.para('Dear Hiring Team,', after=8, line=236)

    def lp(text, after=52):
        return m.para(text, after=after, line=236)

    def sub(text):
        p = m._p(spacing_after=20, spacing_before=60, line=260, justify=False, keep_next=True)
        m._run(p, text, bold=True, color='002B5C')
        return p

    # ------------------------------------------------------------ letter, page 1
    lp('A service business grows when the first call is about the customer’s operation, not about the next product. A line that stops at night, a maintenance plan '
       'that nobody has signed off, a spare part that arrives late: those are the openings for a service agreement. The job is to be the strategic partner and advisor '
       'who sees them first, and to turn them into an offer the customer can approve. This role asks for a proactive and business-oriented person who can develop strong relationships with the customer.')

    sub('Understanding the operation before the offer')
    lp('Before a proposal, I would want to know the operation: where the stops come from, who signs off the maintenance budget, and which decisions sit with the plant manager '
       'and which with the group. At Biofos I ran pumps, HVAC and high-voltage systems in 24/7 operation, and that is where I learned to read a plant from its alarms and its shift log. '
       'At ELOHVAC, service agreements were measured on response time, quality and delivery capability, and I would bring those measures into the services offer. '
       'I would offer world-class services solutions only after the operation is understood.')

    sub('Relationships across the customer')
    lp('The decision is rarely made by one person. I would map the decision-makers in each region, from the operations manager to the procurement and the group, and build the '
       'relationship with each of them in turn. Indirect sales through dealers and professional recommenders, with CRM, pipeline and forecast discipline, are how I would keep that map current. '
       'I would develop strong relationships with the customer over time, and keep the record of what each person decided.')

    sub('Marketing and commercial agreements')
    lp('I have done marketing and commercial agreement work at Novo Nordisk and ELOHVAC. I can take you through the specific agreements and results in an interview. '
       'For frame agreements for service across markets I would work with the commercial leaders of the businesses and the regions, and learn the structure '
       'of the existing agreements before proposing a change.')

    sub('Asset productivity and data')
    lp('Maintenance, asset productivity, digitalisation and asset lifecycle are one conversation for the customer. I would use SCADA data, KPI reporting and the service record '
       'to show where a prevented malfunction is worth more than a new machine. I work with Python and SQL every day, so the numbers can be checked before they are shared. '
       'The aim is to make customer\'s production more efficient, to reach a more sustainable production factory, and to prevent malfunctions with support from data and digital tools, not to produce a report that nobody reads.')

    sub('First 90 days')
    lp('In the first month I would listen to the service team and the sales stations, and learn the current service portfolio and its margins. In months two and three I would take '
       'two or three key accounts with the regional leads, and propose one service offer per account that the customer can approve. Proactive and business-oriented is the right '
       'starting point, and I would discover new opportunities to work together for mutual benefit with the people who run the lines.')

    lp('I would welcome a conversation about the account where a service offer would matter most.', after=44)
    lp('Kind regards', after=8)
    lp('Shahram Ajloo', after=8)

    # ------------------------------------------------------------ CV, pages 2-3
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, 'PROFILE')
    m.para('Project and team leader with service agreements measured on response time, quality and delivery capability. '
           'Sales leadership, indirect sales through partners, and CRM, pipeline and forecast discipline (user-confirmed). '
           'Operation of critical plant in 24/7 service at Biofos, and commissioning under FAT, SAT and IQ/OQ/PQ at Novo Nordisk. Danish and English.', after=32)

    m.section('SERVICE BUSINESS AND CUSTOMERS')
    tasks = [
        ('Service agreements',
         'Service agreements at ELOHVAC measured on response time, quality and delivery capability as KPIs.'),
        ('Tenders and offers',
         'Tenders, offers and calculations at ELOHVAC and Ventek-Air, with customer dialogue through to handover.'),
        ('Sales leadership',
         'Leadership of sales teams and performance management, user-confirmed. Indirect sales through dealers and professional recommenders, user-confirmed.'),
        ('Marketing and agreements',
         'Marketing and commercial agreement work at Novo Nordisk and ELOHVAC, user-confirmed in general terms.'),
    ]
    for head, body in tasks:
        m.bullet(head, body, after=24)

    m.section('OPERATIONS, ASSET AND DATA')
    tasks = [
        ('Critical plant',
         'Operation and maintenance of pumps, HVAC, high-voltage switchboards and SCADA in 24/7 operation at Biofos.'),
        ('Data and reporting',
         'SCADA data, KPI reporting, Python and SQL in daily use. Automated reporting for management decisions.'),
        ('Commissioning',
         'GMP commissioning at Novo Nordisk under FAT, SAT and IQ/OQ/PQ, with no critical deviations at handover.'),
    ]
    for head, body in tasks:
        m.bullet(head, body, after=24)

    m.section('LEADERSHIP')
    tasks = [
        ('People',
         '5 electricians and 3 apprentices managed directly. 14-person project team at Ventek-Air. 25 specialists at Novo Nordisk.'),
        ('Portfolio',
         '37 concurrent CAPEX projects at Novo Nordisk, with schedule, economy and risk.'),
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
          ('', 'Service agreements with response time, quality and delivery capability as KPIs. Full P&L responsibility.')]),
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
        ('Sales and commercial', 'Service agreements, tenders, offers, indirect sales, CRM, pipeline, forecast'),
        ('Operations and asset', 'Pumps, HVAC, high-voltage switchboards, SCADA, KPI reporting'),
        ('Data', 'Python, SQL, Excel, Claude API'),
        ('Leadership', 'Sales team leadership, performance management, PRINCE2, situational leadership'),
    ], widths=(3400, 6946), compact=True)
    m.para('Danish and English in writing and speech; English as working language since 2017. Persian native. Driving licence B with manual gearbox.', after=40)

    # ------------------------------------------------------------ requirement matrix, page 4
    m.page_break()
    m.section('REQUIREMENT MATRIX')
    m.models_table('Posting requirements and my documentation', ('Requirement', 'Documentation and status'),
                   ROWS, widths=(3600, 6746), compact=True)

    m.save(path, title='Service Sales Manager (Bühler Denmark)',
           subject='Application Service Sales Manager, Bühler Denmark A/S, Skovlunde')
    print(path)


if __name__ == '__main__':
    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(os.path.join(ROOT, 'jd'), exist_ok=True)
    write_inputs()
    build(OUT)
