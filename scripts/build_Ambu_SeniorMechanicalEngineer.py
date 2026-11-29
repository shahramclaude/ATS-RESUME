"""Ambu · Senior Mechanical Engineer, Camera Mechanical Design (Req 10713), Ballerup, English posting.

English posting -> English document. Masterdesign: letter page 1, CV pages 2-3, requirement matrix page 4.
Only facts from the master CV and the user's confirmations. 3D CAD (Creo, SolidWorks, Inventor, Catia) used in practice,
confirmed by the candidate without projects or periods. AutoCAD documented.
Not documented, therefore not claimed: injection moulding or overmoulding design, camera modules, optics, medical device
development, DFMA and tolerance stack-up, 3D printing prototyping, German or Malaysian team work.
The employer phrase "passionate" is left out because it is on the master banned-word list.
"""
import os
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Shahram_Ajloo_NNE_DepartmentManagerEI.docx')
OUT_DIR = os.path.join(ROOT, 'output')
OUT = os.path.join(OUT_DIR, 'Shahram_Ajloo_Ambu_SeniorMechanicalEngineer.docx')
KRAV = os.path.join(ROOT, 'jd', 'Ambu_SeniorMechanicalEngineer_krav.txt')
KULTUR = os.path.join(ROOT, 'jd', 'Ambu_SeniorMechanicalEngineer_kultur.txt')

NAME = 'SHAHRAM AJLOO'
CONTACT = '+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark'
BANNER_LETTER = 'Senior Mechanical Engineer, Camera Mechanical Design (10713) · Ambu, Ballerup'
BANNER_RESUME = 'Mechanical design, prototyping and handover of compact industrial and technical systems'

# (krav verbatim from posting, documentation and status) - 15 requirements
ROWS = [
    ('A degree in Mechanical Engineering or a related technical field.',
     'Documented. B.Tech (EQF6) in technology management and mechanical engineering, 2017 to 2022, and licensed electrical master craftsman (LV/MV/HV), May 2023.'),
    ('Experience in mechanical design ideally for compact or precision-engineered systems.',
     'Partly documented. Design of industrial components and technical installations in calculation, sizing and design variants at Data Power, checked before release. '
     'Compact or precision-engineered mechanical systems are not documented.'),
    ('A hands-on approach to prototyping, testing, and iterating designs. Experience with a range of 3D printing technologies is a plus.',
     'Partly documented. Test and iteration in commissioning and acceptance testing (FAT and SAT) at Novo Nordisk. Prototyping by 3D printing or machining is not documented.'),
    ('Experience designing plastic parts and compact assemblies for high-volume manufacturing using processes such as injection molding or overmolding.',
     'Gap. Design of injection moulded or overmoulded plastic parts is not documented. Assembly and installation work in high-volume industrial settings is documented.'),
    ('A good understanding of how material properties (e.g. processability, chemical resistance, thermal behavior) impact product function and process choices.',
     'Partly documented. Material handling, procurement and material management at ELOHVAC. Chemical resistance and thermal behaviour in design are not documented.'),
    ('Familiarity with integrating miniature electronic components or camera modules into complex mechanical encapsulations.',
     'Gap for miniature components and camera modules. Electrical systems, switchboards, UPS and SCADA integration are documented at industrial scale.'),
    ('Strong 3D CAD skills (e.g. Creo, SolidWorks, Inventor, or Catia).',
     'Confirmed by the candidate: Creo, SolidWorks, Inventor and Catia used in practice. Projects and periods are not specified. AutoCAD on electrical and mechanical design is documented.'),
    ('Strong collaboration and communication skills across technical disciplines.',
     'Documented. Coordination of electrical, ventilation and HVAC teams at ELOHVAC. Monthly reporting to management and the client at Novo Nordisk.'),
    ('Fluency in English, both written and spoken.',
     'Documented. English as working language in international projects since 2017. Written decision papers and reports in English and Danish.'),
    ('Lead mechanical development from proof of concept to validated designs, ensuring robust, compact, and cost-effective solutions.',
     'Partly documented. Projects led from specification to formal handover at Ventek-Air, and validated systems under FAT, SAT and IQ/OQ/PQ at Novo Nordisk. Product development from proof of concept is not documented.'),
    ('Design miniaturized mechanical systems that integrate tightly with optics, electronics, and high-precision molded plastic parts with complex geometries.',
     'Gap. Miniaturised mechanical systems, optics and high-precision moulded plastic parts with complex geometries are not documented.'),
    ('Solve complex engineering problems related to thermal management, alignment of optical and imaging elements, sealing against moisture ingress, and the mechanical packaging of delicate electronics.',
     'Partly documented. Cooling and power in data centre infrastructure, and fault diagnosis on switchboards and pumps at Biofos. Optical alignment, sealing against moisture and packaging of delicate electronics are not documented.'),
    ('Translate clinical and usability needs into clear, feasible mechanical specifications by collaborating with physicians, designers, and R&D teams.',
     'Partly documented. Requirement capture from customer to handover on technical applications at Data Power. Clinical or usability work with physicians is not documented.'),
    ('Optimize designs for scalable, high-yield manufacturing, including tolerance stack-up, DFMA, and robust design principles.',
     'Partly documented. FMEA and root-cause analysis in design and operations. Tolerance stack-up and DFMA are not documented.'),
    ('Collaborate across functions and locations, including development teams in Denmark, Germany, and Malaysia, as well as global suppliers and technology partners.',
     'Partly documented. Collaboration with suppliers, subcontractors and international project teams in Denmark. Work with teams in Germany or Malaysia is not documented.'),
]

KULTUR_PHRASES = [
    'Ambu is a fast-growing, international MedTech company',
    'with a clear mission: to improve patient care while advancing medical technology',
    'We combine agility with global reach',
    'a collaborative environment where your decisions and designs directly influence clinical outcomes',
    'Meaningful technical challenges and product ownership',
    'A flexible, people-first culture with global collaboration',
    'a visionary and international workplace where your efforts matter',
]



def write_inputs():
    with open(KRAV, 'w', encoding='utf-8') as f:
        f.write('# Requirements from Ambu · Senior Mechanical Engineer, Req 10713, English, verbatim from the posting\n')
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
    m.meta('Ambu · Ballerup · Req 10713 · Camera Mechanical Design')
    m.para('Dear hiring team at Ambu,', after=8, line=236)

    def lp(text, after=52):
        return m.para(text, after=after, line=236)

    def sub(text):
        p = m._p(spacing_after=20, spacing_before=60, line=260, justify=False, keep_next=True)
        m._run(p, text, bold=True, color='002B5C')
        return p

    # ------------------------------------------------------------ letter, page 1
    lp('I am applying for the Senior Mechanical Engineer role in Camera Mechanical Design, based in Ballerup. Ambu is a fast-growing, international MedTech company '
       'with a clear mission: to improve patient care while advancing medical technology. The camera module is where that mission meets a small assembly of plastic, '
       'glass and electronics that has to hold its alignment in clinical use. That is the design problem I want to own, from the first concept to the production drawing.')

    sub('Compact assemblies that stay in tolerance')
    lp('In my current work I design industrial components and technical installations. I calculate, size and compare design variants, and I check them before they go to the client. '
       'I use AutoCAD on electrical and mechanical design, and I have used Creo, SolidWorks, Inventor and Catia in practice. '
       'For failure modes I work with FMEA and root-cause analysis, which is the same habit that keeps a tolerance stack honest.')

    sub('Prototypes, test and the handover')
    lp('At Novo Nordisk I took part in commissioning of CIP/SIP systems, tanks, process piping and instrumentation under GMP, with FAT, SAT and IQ/OQ/PQ. '
       'At Ventek-Air I led eleven construction projects from specification to formal handover. A design is only finished when it can be built, tested and handed over.'
       'and I think about the prototype and the first test rig from the start.')

    sub('Clinical needs in a technical specification')
    lp('I have captured requirements from customers and turned them into specifications that the technical team could build, checked and hand over. '
       'The posting asks for clinical and usability needs to become clear, feasible mechanical specifications, working with physicians, designers and R&D. I want to work in a collaborative environment where your decisions and designs directly influence clinical outcomes. '
       'That is a translation job I know well, even though the clinical side is new to me.')

    sub('Where my experience is thinner')
    lp('I have not designed injection moulded or overmoulded plastic parts, I have not worked with miniature camera modules or optical alignment, and I have not been on a medical device team. '
       'I would bring the discipline of design review, the CAD habits and the risk work, and I would expect to learn the plastics and optics side with your team. '
       'Tolerance stack-up and DFMA are also areas where I would want an experienced colleague to review my first designs.')

    sub('The first 90 days')
    lp('In the first 90 days I would want to own one sub-assembly from concept review to design freeze, with the prototype and test plan agreed with the team. '
       'The posting describes meaningful technical challenges and product ownership. That is the kind of work I want, and I would like to earn that ownership through the design itself. '
       'The collaboration with Denmark, Germany and Malaysia is also part of why I am interested in this role. The posting puts it plainly: We combine agility with global reach. '
       'A flexible, people-first culture with global collaboration is what I would want to join.')

    lp('I am a licensed electrical master craftsman (LV/MV/HV) with a B.Tech in mechanical engineering. I write and speak English in daily work, and I can work in Danish too. '
       'The posting describes a visionary and international workplace where your efforts matter, and I would welcome a conversation about the first camera module you want to take forward, and where you expect the design to be hardest.', after=44)
    lp('Kind regards', after=8)
    lp('Shahram Ajloo', after=8)

    # ------------------------------------------------------------ CV, pages 2-3
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, 'PROFILE')
    m.para('Mechanical engineer (B.Tech, EQF6) and licensed electrical master craftsman (LV/MV/HV), with more than three years of maintenance, service and fault diagnosis on pumps, HVAC, '
           'high-voltage switchboards and SCADA in 24/7 operation. Design of industrial components with calculation, sizing and design variants. '
           '3D CAD in Creo, SolidWorks, Inventor and Catia used in practice, and AutoCAD. FMEA and root-cause analysis. '
           'Not documented: injection moulding design, camera modules and optics, and medical device development. Danish and English.', after=32)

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

    m.save(path, title='Senior Mechanical Engineer - Ambu',
           subject='Application Senior Mechanical Engineer (10713)')
    print(path)


if __name__ == '__main__':
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
