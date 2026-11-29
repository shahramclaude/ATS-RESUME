"""Jones Engineering · Mechanical QAQC Engineer, Copenhagen, ref 145311, English posting.

English posting -> English document. Masterdesign: letter page 1, CV pages 2-3, requirement matrix page 4.
Only facts from the master CV and the user's confirmations. Dalux used in practice (user-confirmed, role not specified).
P&ID, isometric, weld traceability, pressure testing and flushing: confirmed in general terms only, no projects named.
Not documented, therefore not claimed: mechanical trade qualification, CXAlloy, BIM360, Procore, writing ITPs,
chilled and cooling water circuits by name, semiconductor work.
Banned JD phrases (dynamic, make a difference) are not quoted.
"""
import os
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Shahram_Ajloo_NNE_DepartmentManagerEI.docx')
OUT_DIR = os.path.join(ROOT, 'output')
OUT = os.path.join(OUT_DIR, 'Shahram_Ajloo_Jones_MechanicalQAQCEngineer.docx')
KRAV = os.path.join(ROOT, 'jd', 'Jones_MechanicalQAQCEngineer_krav.txt')
KULTUR = os.path.join(ROOT, 'jd', 'Jones_MechanicalQAQCEngineer_kultur.txt')

NAME = 'SHAHRAM AJLOO'
CONTACT = '+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark'
BANNER_LETTER = 'Mechanical QAQC Engineer (145311) · Jones Engineering, Copenhagen'
BANNER_RESUME = 'Quality inspection, installation verification and handover of mechanical and HVAC systems'

# (krav verbatim from posting, documentation and status) - 15 requirements
ROWS = [
    ('Mechanical Engineering Degree, Mechanical Trade Qualification, or equivalent industry experience.',
     'Documented as equivalent. B.Tech (EQF6) in technology management and mechanical engineering, 2017 to 2022, and licensed electrical master craftsman (LV/MV/HV), May 2023. '
     'No mechanical trade qualification is held.'),
    ('Experience within mechanical construction, commissioning, QAQC or related site-based engineering roles.',
     'Documented. Commissioning and site acceptance at Novo Nordisk under GMP, installation and handover at ELOHVAC and Ventek-Air, and maintenance on site at Biofos.'),
    ('Ability to read and interpret P&IDs, Isometrics, General Arrangement Drawings and Vendor Documentation.',
     'Confirmed by the candidate in general terms. Named projects and drawing types in daily use are not specified in my documentation.'),
    ('Knowledge of chilled water, cooling water, HVAC, and mechanical piping systems.',
     'Partly documented. HVAC at ELOHVAC and Biofos. Process piping, tanks and instrumentation at Novo Nordisk. Cooling in data centre infrastructure. '
     'Chilled water and cooling water circuits are not named in my documentation.'),
    ('Experience with mechanical completion, turnover or commissioning activities desirable.',
     'Documented. FAT, SAT and IQ/OQ/PQ at Novo Nordisk, with zero critical deviations at handover. Formal handover at Ventek-Air, and handover packages at ELOHVAC.'),
    ('Knowledge of weld traceability and pressure testing activities advantageous.',
     'Confirmed by the candidate in general terms, including flushing. Named projects and test records are not specified in my documentation.'),
    ('Experience within Data Centre, Pharmaceutical, Semiconductor, Industrial or Mission Critical projects advantageous.',
     'Documented. Data centre infrastructure (UPS, power, cooling, emergency power and monitoring), GMP pharmaceutical projects at Novo Nordisk, and industrial systems at Biofos. No semiconductor work is documented.'),
    ('Experience using CXAlloy, BIM360, Dalux, Procore or similar digital quality platforms desirable.',
     'Partly documented. Dalux has been used in practice, confirmed by the candidate. Role and projects are not specified. CXAlloy, BIM360 and Procore are not documented.'),
    ('Proficient in Microsoft Office applications.',
     'Documented. Excel and Power BI in the verified toolbox, and Microsoft Project in daily planning. Reporting and documentation in Office.'),
    ('Strong communication, organisational and stakeholder management skills.',
     'Documented. Monthly reporting to management and the client at Novo Nordisk. Tenders, subcontractor coordination and client contact at ELOHVAC.'),
    ('Ability to work effectively within multidisciplinary project teams.',
     'Documented. Cross-functional leadership of 25 specialists at Novo Nordisk, and coordination of electrical, ventilation and HVAC work at ELOHVAC.'),
    ('Conduct field-based quality inspections and verification of mechanical installations.',
     'Documented for installations. Site acceptance testing and handover inspections at Novo Nordisk, and installation checks and quality control (KS) at ELOHVAC. Mechanical-specific inspection records are not separately listed.'),
    ('Review and manage mechanical test packs and turnover documentation.',
     'Documented for turnover. Handover documentation and packages at ELOHVAC and Ventek-Air, and IQ/OQ/PQ documentation under GMP at Novo Nordisk. Mechanical test packs by name are not listed.'),
    ('Identify, record and drive closure of defects and non-conformances.',
     'Documented. Deviation handling under GMP at Novo Nordisk, zero critical deviations at handover, and defect follow-up before handover at ELOHVAC and Ventek-Air.'),
    ('Support generation and implementation of project Inspection & Test Plans (ITPs).',
     'Partly documented. ISO 9001-based quality procedures and IQ/OQ/PQ protocols. Writing an ITP for a project is not documented.'),
]

KULTUR_PHRASES = [
    'a leading engineering services company',
    'a proven track record of high quality, customer focused project delivery',
    'a world class engineering contractor',
    'Recognising the contributions and respecting our people is core to our culture and values',
    'collaborating with industry leaders and contributing to a sustainable future',
    'Our company values work-life balance and encourages professional growth through training and development programs',
    'be part of a growing industry',
    'We are an equal opportunities employer',
]



def write_inputs():
    with open(KRAV, 'w', encoding='utf-8') as f:
        f.write('# Requirements from Jones Engineering · Mechanical QAQC Engineer, 145311, Copenhagen, English, verbatim from the posting\n')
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
    m.meta('Jones Engineering · Copenhagen · ref. 145311')
    m.para('Dear hiring team at Jones Engineering,', after=8, line=236)

    def lp(text, after=52):
        return m.para(text, after=after, line=236)

    def sub(text):
        p = m._p(spacing_after=20, spacing_before=60, line=260, justify=False, keep_next=True)
        m._run(p, text, bold=True, color='002B5C')
        return p

    # ------------------------------------------------------------ letter, page 1
    lp('I am applying for the Mechanical QAQC Engineer role in Copenhagen, reference 145311. Jones Engineering describes itself as a leading engineering services company '
       'with a proven track record of high quality, customer focused project delivery. This role is where that record is tested: in the field, on the walk-down, '
       'and at the handover. A world class engineering contractor needs that record on every project. I have worked in that place for most of my career, from pumps and switchboards in operation to new process systems under GMP.')

    sub('Installed work checked against the drawings')
    lp('I check installed work against the approved drawings and specifications, and that is the core of QAQC. I have experience reading P&IDs, isometrics, '
       'general arrangement drawings and vendor documentation, and with weld traceability, pressure testing and flushing, in general terms. '
       'At Novo Nordisk I took part in commissioning of CIP/SIP systems, tanks, process piping and instrumentation under GMP, with FAT, SAT and IQ/OQ/PQ. '
       'The handover went through with zero critical deviations.')

    sub('Handover that holds')
    lp('At ELOHVAC and Ventek-Air I worked from installation through to formal handover, with handover documentation and quality control (KS) on each package. '
       'I follow each defect from the walk-down until it is closed. I have coordinated construction, commissioning and subcontractor teams throughout my career, '
       'so I know where a quality issue starts and who needs to hear about it first. Recognising the contributions and respecting our people is core to our culture and values, and quality on site depends on the team that does the work.')

    sub('Data centre, pharma and mission critical')
    lp('Data centre infrastructure is part of my daily work: UPS, power, cooling, emergency power and monitoring. Pharma taught me that documentation has to match '
       'the installed system, under GMP and FDA/EMA requirements. The posting values experience in mission critical projects, and that is the environment I know best. The posting describes collaborating with industry leaders and contributing to a sustainable future, which is the kind of work I want.')

    sub('Records in the project platform')
    lp('I have used Dalux in practice. CXAlloy, BIM360 and Procore are not part of my documented experience, so I would expect to learn the quality workflow '
       'in the platform the project uses, and I would want that agreed in the first week.')

    sub('The first 90 days')
    lp('In the first 90 days I would want to walk the systems with the commissioning team, close the open defects that block turnover, and agree the inspection '
       'workflow with the quality manager. Writing an Inspection and Test Plan from scratch is not something I have done, so I would start by learning the project standard. '
       'The posting asks for people who want to be part of a growing industry. We are an equal opportunities employer, the posting says, and I would like that to show in how the team works on site. '
       'Our company values work-life balance and encourages professional growth through training and development programs, which matters to me as I learn the project standard.')

    lp('I am a licensed electrical master craftsman (LV/MV/HV) with a B.Tech in mechanical engineering. I do not hold a mechanical trade qualification. '
       'I would welcome a conversation about the first systems on the project, the inspection plan, and what you expect from the quality role in the first month.', after=44)
    lp('Kind regards', after=8)
    lp('Shahram Ajloo', after=8)

    # ------------------------------------------------------------ CV, pages 2-3
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, 'PROFILE')
    m.para('Elautoriseret maskinmester (LV/MV/HV) and B.Tech in mechanical engineering, with more than three years of maintenance, service and fault diagnosis on pumps, HVAC, '
           'high-voltage switchboards and SCADA in 24/7 operation. Commissioning and handover of process systems under GMP, with FAT, SAT and IQ/OQ/PQ. '
           'Data centre infrastructure: UPS, power, cooling and emergency power. Team leadership from 5 to 25 people. '
           'Not held: mechanical trade qualification, CXAlloy, BIM360 or Procore. Danish and English.', after=32)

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

    m.save(path, title='Mechanical QAQC Engineer - Jones Engineering',
           subject='Application Mechanical QAQC Engineer (145311)')
    print(path)


if __name__ == '__main__':
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
