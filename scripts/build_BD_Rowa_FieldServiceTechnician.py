# -*- coding: utf-8 -*-
"""BD Rowa · Field Service Technician, R-559413, Herlev (Lyskær), English posting.

English posting -> English document. Masterdesign (scripts/master_design.py): letter page 1, CV pages 2-3,
requirement matrix page 4. Only facts from the master CV and the user's confirmations.
Not documented, therefore not claimed: robotic drug storage (BD Rowa, Pyxis, Infusion), pharmacy or hospital
technical service, remote diagnostics of software or hardware on such systems, a biomedical or medical-device
background, and the reading of wiring diagrams as a stated skill. Swedish language is never written (master: NEJ).
Travel 50-75 % is confirmed in the master for Nordic and EU roles; it is written as general willingness only.
Location: the posting says "ideally Fyn, Kolding or the surrounding area". Not a requirement; not written in the
document. Open point for the user (see research note).
No recruiter is named in the posting, so the letter opens with "Dear hiring team at BD Rowa,".
"""
import os
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Shahram_Ajloo_NNE_DepartmentManagerEI.docx')
OUT_DIR = os.path.join(ROOT, 'output')
OUT = os.path.join(OUT_DIR, 'Shahram_Ajloo_BD_Rowa_FieldServiceTechnician.docx')
KRAV = os.path.join(ROOT, 'jd', 'BD_Rowa_FieldServiceTechnician_krav.txt')
KULTUR = os.path.join(ROOT, 'jd', 'BD_Rowa_FieldServiceTechnician_kultur.txt')

NAME = 'SHAHRAM AJLOO'
CONTACT = '+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark'
BANNER_LETTER = 'Field Service Technician (R-559413) · BD Rowa, Herlev'
BANNER_RESUME = 'Commissioning, preventive maintenance and fault diagnosis of electrical, mechanical and HVAC systems'

# (krav verbatim from posting, documentation and status) - 14 requirements
ROWS = [
    ('Commission new customer sites in collaboration with project and installation teams.',
     'Documented for industrial systems. Commissioning of CIP/SIP systems, tanks, process piping and instrumentation at Novo Nordisk, with FAT, SAT and IQ/OQ/PQ under GMP. '
     'Installation and handover of electrical and HVAC projects at ELOHVAC and Ventek-Air. Commissioning of robotic drug storage is not documented.'),
    ('Cultivate and maintain strong customer relationships through exceptional service and support.',
     'Documented. Customer work at ELOHVAC from acute call-outs to completed installations for business customers. '
     'Monthly reporting to management and the client at Novo Nordisk.'),
    ('Expertly troubleshoot complex issues and implement effective solutions.',
     'Documented. Fault diagnosis and repair of industrial electrical and mechanical systems at ARJ Engineering. '
     'Acute fault diagnosis 24/7 at Biofos, with root-cause analysis using A3, 5 Why and Ishikawa.'),
    ('Perform on-site or remote fault diagnosis to minimize system downtime.',
     'Partly documented. On-site fault diagnosis around the clock at Biofos, on pumps, HVAC, high-voltage switchboards and SCADA. '
     'Remote diagnosis of software and hardware on pharmacy automation is not documented.'),
    ('Conduct planned preventative maintenance on-site to ensure system reliability.',
     'Documented. Preventive maintenance of pumps, HVAC and switchboards at Biofos and ELOHVAC, tracked with MTBF, MTTR, OEE and CMMS.'),
    ('Meet individual and team performance targets, manage parts inventory, and adhere to safety regulations.',
     'Documented. Service agreements with response time, quality and delivery KPIs in the P&L at ELOHVAC. Spare parts availability and stock flow in operations at Biofos. '
     'Safety work under LOTO, risk assessment and APV.'),
    ('Relevant educational background in Electrical, Mechanical or Biomedical Engineering, or a related technical field.',
     'Documented for electrical and mechanical. Licensed electrical master craftsman (LV/MV/HV), May 2023. B.Tech (EQF6) in technology management and mechanical engineering, 2017 to 2022. '
     'Biomedical engineering is not documented.'),
    ('Some experience with electro-mechanical systems and customer service would be beneficial.',
     'Documented. Electromechanical technician and production team leader at ARJ Engineering, 2003 to 2010. Pumps, HVAC and switchboards at Biofos. Customer service at ELOHVAC.'),
    ('Effective time management and prioritization abilities.',
     'Documented. 37 concurrent CAPEX projects at Novo Nordisk and 11 parallel construction projects at Ventek-Air, with one plan, daily planning boards and bottleneck analysis.'),
    ('Proficiency in English and Danish.',
     'Documented. Danish is my first language. English has been my working language in international projects since 2017. Written decision papers and reports in both.'),
    ('Self-sufficiency and decision-making ability.',
     'Documented. Owner and technical director at ELOHVAC, with full P&L responsibility, tenders and subcontractors. Acute decisions on site at Biofos, 24/7.'),
    ('Proficiency in reading and interpreting wiring diagrams and technical drawings is desired.',
     'Partly documented. Installation and fault finding on switchboards, control systems and cable routes at ELOHVAC and Ventek-Air, under DS/HD 60364. '
     'Reading of wiring diagrams is not stated as a separate skill in my documentation.'),
    ('Frequent professional travel, up to 70% in total, within Denmark and occasionally to Sweden.',
     'Confirmed as general willingness: travel of 50-75 % in the Nordic countries and the EU. Swedish language is not claimed.'),
    ('Commissioning and maintenance of large, complex robotic drug storage systems, including BD Rowa, Pyxis and Infusion platforms.',
     'Gap. No experience with BD Rowa, Pyxis or Infusion systems, and no robotic drug storage. Relevant adjacent work: GMP-regulated process systems at Novo Nordisk, '
     'and automation and SCADA-controlled systems at Biofos.'),
]

KULTUR_PHRASES = [
    'We are the people who give possibilities purpose',
    'Advancing the world of health',
    'innovative and reliable products related to drug logistics',
    'a pioneer in automation and digitalization',
    'Excellently trained employees, strong teams, excellent performance, and hard work',
    'competent and reliable customer care',
    'the autonomy to manage your own schedule',
    'a culture in which you can learn, grow and thrive',
    'face-to-face collaboration supports your learning, your progress, and your success',
]


def write_inputs():
    with open(KRAV, 'w', encoding='utf-8') as f:
        f.write('# Requirements from BD Rowa · Field Service Technician, R-559413, Herlev (Lyskær), English, verbatim from the posting\n')
        for krav, _ in ROWS:
            f.write(krav + '\n')
    with open(KULTUR, 'w', encoding='utf-8') as f:
        f.write('# Employer\'s own phrases from the posting (English, verbatim). Must appear verbatim in the document.\n')
        for phrase in KULTUR_PHRASES:
            f.write(phrase + '\n')


def build(path):
    m = MasterDoc(TEMPLATE, lang='en-GB')
    m.header_banner(NAME, BANNER_LETTER, 'Måløv, Denmark · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo')
    m.meta('28 November 2026')
    m.meta('BD Rowa · Herlev (Lyskær) · R-559413 · application via the BD Workday posting')
    m.para('Dear hiring team at BD Rowa,', after=8, line=236)

    def lp(text, after=52):
        return m.para(text, after=after, line=236)

    def sub(text):
        p = m._p(spacing_after=20, spacing_before=60, line=260, justify=False, keep_next=True)
        m._run(p, text, bold=True, color='002B5C')
        return p

    # ------------------------------------------------------------ letter, page 1
    lp('The posting opens with "We are the people who give possibilities purpose", and that fits a field job, where a system only helps once it is running again. '
       'I am applying for the Field Service Technician role covering central Denmark. BD Rowa stands for innovative and reliable products related to drug logistics, '
       'and the work asks for someone who gets a large robotic drug storage system commissioned on site and keeps it running afterwards. '
       'Commissioning, preventive maintenance and fault diagnosis are a large part of what I have done for years, on industrial systems. '
       'What is new to me is the product, and I would learn it properly through BD\'s training. '
       'The posting promises the autonomy to manage your own schedule, which matches how I have run projects and a company as owner and technical director at ELOHVAC.')

    sub('Fault diagnosis on site, around the clock')
    lp('At Biofos I was responsible for maintenance and operations of pumps, HVAC, high-voltage switchboards and SCADA in 24/7 operation, '
       'with acute fault diagnosis at any hour. At ARJ Engineering I diagnosed and repaired industrial electrical and mechanical systems. '
       'For root causes I use A3, 5 Why and Ishikawa, so the fix still holds after I have left the site. '
       'Your posting asks for complex issues solved and downtime kept short. That is the same discipline in a different machine.')

    sub('Commissioning and handover')
    lp('At Novo Nordisk I commissioned CIP/SIP systems, tanks, process piping and instrumentation under GMP, with FAT, SAT and IQ/OQ/PQ. '
       'At ELOHVAC I ran installations from tender to handover, under ISO 9001-based quality management. '
       'A handover is only complete when the customer can run the system without us, and I work to that standard. '
       'I would like to work for a company that is a pioneer in automation and digitalization, and whose purpose, Advancing the world of health, is close to the systems it services. '
       'Pharmacy automation is not part of my experience, so I would expect to spend the first months learning the Rowa, Pyxis and Infusion platforms properly.')

    sub('Preventive maintenance and parts')
    lp('Service agreements at ELOHVAC were measured on response time, quality and delivery in the P&L. '
       'In operations at Biofos I worked with MTBF, MTTR, OEE, spare parts availability and CMMS, and with Standard Work for workshop and warehouse teams. '
       'Planned maintenance and parts stock are what keep a system available, and I plan both as one job.')

    sub('Customers and teams')
    lp('I have worked with customers from acute call-outs to finished installations, and I have reported to management and clients on progress that they could act on. '
       'The posting asks for competent and reliable customer care. I agree that this is what the customer sees first, and it is how I have run service work. '
       'It also describes Excellently trained employees, strong teams, excellent performance, and hard work as what keeps the systems running. '
       'That is the team picture I have tried to build at ARJ and Biofos.')

    sub('The first 90 days')
    lp('In the first 90 days I would want to take preventive visits on my own, with the product training completed, '
       'and I would like to agree that plan with you so the first site visits are done with support. '
       'The posting says the company is a culture in which you can learn, grow and thrive, and it also says that face-to-face collaboration supports your learning, your progress, and your success. '
       'I agree with both, and I would like to be on site with the team.')

    lp('I do not have experience with robotic drug storage, Pyxis or infusion systems, and I do not hold a biomedical engineering degree. '
       'My technical base is the elautoriseret maskinmester authorisation (LV/MV/HV) and a B.Tech in mechanical engineering. '
       'I would welcome a conversation about the first systems you expect me to work on, and which parts of the training come first.', after=44)
    lp('Kind regards', after=8)
    lp('Shahram Ajloo', after=8)

    # ------------------------------------------------------------ CV, pages 2-3
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, 'PROFILE')
    m.para('Elautoriseret maskinmester (LV/MV/HV), with more than three years of maintenance, service and fault diagnosis on pumps, HVAC, '
           'high-voltage switchboards and SCADA in 24/7 operation. Commissioning of process systems under GMP, and installation and handover of electrical systems. '
           'Team leadership from 5 to 25 people, and ISO 9001-based quality management. '
           'No experience with robotic drug storage, pharmacy automation or infusion systems. Danish and English.', after=32)

    m.section('SERVICE AND TECHNICAL WORK')
    tasks = [
        ('Installation and maintenance',
         'Installation, preventive maintenance and repair of pumps, HVAC, switchboards, UPS and automation systems at Biofos and ELOHVAC.'),
        ('Fault diagnosis',
         'Acute fault diagnosis 24/7 at Biofos. Diagnosis and repair of industrial electrical and mechanical systems at ARJ. Root-cause analysis with A3, 5 Why and Ishikawa.'),
        ('Start-up and handover',
         'CIP/SIP systems, tanks, process piping and instrumentation under GMP at Novo Nordisk, with FAT, SAT and IQ/OQ/PQ.'),
        ('Service performance',
         'Service agreements with response time, quality and delivery KPIs in the P&L. MTBF, MTTR, OEE, spare parts availability and CMMS.'),
    ]
    for head, body in tasks:
        m.bullet(head, body, after=24)

    m.section('LEADERSHIP, CUSTOMERS AND QUALITY')
    tasks = [
        ('Team leadership',
         'A 14-person installation team at Ventek-Air and a 12-person workshop team at ARJ, plus shift operations teams at Biofos.'),
        ('Customer work',
         'Acute call-outs to completed installations for business customers at ELOHVAC. Reporting on the CAPEX portfolio to management and the client at Novo Nordisk.'),
        ('Safety',
         'LOTO, risk assessment and APV in daily work. Near-miss reporting and safety walks in operations.'),
        ('Quality',
         'ISO 9001-based quality management, audits and handover documentation at ELOHVAC. GMP/FDA/EMA compliance at Novo Nordisk.'),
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
         [('', 'Tenders and calculations, schedules, material management and subcontractors. Full P&L responsibility.'),
          ('', 'Piecework and measurement, with piecework letters and handling of additional and reduced work.')]),
        ('Senior commissioning engineer and project lead, electrical systems',
         'Novo Nordisk A/S · Kalundborg and Bagsværd · November 2022 to July 2024',
         [('', '37 concurrent construction and CAPEX projects, with schedule, economy and risk across engineering, procurement and construction.'),
          ('', 'Cross-functional leadership of 25 specialists. SAP ERP for economy, fixed assets and costs.')]),
        ('Project and workshop leader',
         'Ventek-Air · Copenhagen · January 2022 to November 2022',
         [('', '11 concurrent construction projects from specification to formal handover, with a 14-person team.'),
          ('', 'Tenders, offers, subcontractors and contract basis.')]),
        ('Maintenance and operations manager, workshop technician',
         'Biofos (Lynetten) · Copenhagen · August 2017 to January 2022',
         [('', 'Operation and maintenance of pumps, HVAC, high-voltage switchboards and SCADA in 24/7 operation.'),
          ('', 'Shift operations teams run at management level.')]),
        ('Electromechanical technician and production team leader',
         'ARJ Engineering · Tehran · December 2003 to March 2010',
         [('', 'Twelve mechanics and technicians in a workshop, with shift planning, materials and targets.'),
          ('', 'Fault diagnosis and repair of industrial electrical and mechanical systems, with root-cause analysis and corrective actions.')]),
    ]
    for title, meta, bullets in jobs:
        m.job(title, meta)
        for label, body in bullets:
            m.bullet(label, body, after=10)

    m.section('EDUCATION AND CERTIFICATIONS')
    m.edu('Licensed electrical master craftsman (LV/MV/HV)', 'Danish Safety Technology Authority · May 2023')
    m.edu('B.Tech (EQF6), technology management and mechanical engineering',
          'Copenhagen School of Marine Engineering & Technology Management · 2017 to 2022')
    m.edu('Refrigeration and air-conditioning (AMU)', 'Mercantec · 2021')
    m.edu('PRINCE2, certified', 'AXELOS / PeopleCert')
    m.para('Lean and Six Sigma applied in practice, not certified: DMAIC, 5S, PDCA, VSM, A3, Kaizen, SMED, TPM, '
           '5 Why, Ishikawa and FMEA.', after=48)

    m.section('SKILLS')
    m.models_table('Tools and systems', ('Area', 'Tools'), [
        ('Service and maintenance', 'Installation, preventive maintenance, repair, CMMS, spare parts, MTBF, MTTR, OEE'),
        ('Diagnosis', 'Electrical and mechanical diagnosis, SCADA, root-cause analysis (A3, 5 Why, Ishikawa, FMEA)'),
        ('Quality and compliance', 'ISO 9001, GMP/FDA/EMA, audits, handover documentation, LOTO, APV'),
        ('Data and tools', 'SAP ERP, Excel, Python, Claude API'),
        ('Leadership', 'MUS, 1:1 meetings, situational leadership (SLII), GROW, Standard Work'),
    ], widths=(3400, 6946), compact=True)
    m.para('Danish and English in writing and speech; English as working language since 2017. Persian native. Driving licence B with manual gearbox.', after=40)

    # ------------------------------------------------------------ requirement matrix, page 4
    m.page_break()
    m.section('REQUIREMENT MATRIX')
    m.models_table('Posting requirements and my documentation', ('Requirement', 'Documentation and status'),
                   ROWS, widths=(3600, 6746), compact=True)

    m.save(path, title='Field Service Technician - BD Rowa',
           subject='Application Field Service Technician (R-559413)')
    print(path)


if __name__ == '__main__':
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
