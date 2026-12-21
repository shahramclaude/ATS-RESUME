# -*- coding: utf-8 -*-
"""Hitachi Energy, Project Manager Engineering (R0149499).

English posting -> English document (en-GB). Master design: letter on page 1,
CV on pages 2-3 and the requirement matrix on page 4.

The opening uses the time-shift device: a substation is promised before the
last relay is tested. The letter follows the five delivery commitments and
uses a governance-and-delivery register. All candidate facts are taken from
master/MASTER_RESUME_SHAHRAM_AJLOO.md and profil.md. Proposed Hitachi Energy
actions are kept separate from documented results.
"""
import os
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Shahram_Ajloo_NNE_DepartmentManagerEI.docx')
NAME = 'SHAHRAM AJLOO'
TITLE_LETTER = 'Project Manager Engineering · substation and grid delivery'
TITLE_CV = 'Substation and grid engineering · distribution and transmission grids'
CONTACT_LETTER = '+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark'
CONTACT_CV = '+45 93 99 95 14 · ajlooshahram@gmail.com · Måløv, Denmark · linkedin.com/in/shahramajloo'
KRAV_PATH = os.path.join(ROOT, 'jd', 'HitachiEnergy_ProjectManagementEngineering_krav.txt')
with open(KRAV_PATH, encoding='utf-8') as fh:
    KRAV = [line.strip() for line in fh if line.strip() and not line.startswith('#')]
assert len(KRAV) == 17, len(KRAV)


def build(path):
    m = MasterDoc(TEMPLATE, lang='en-GB')
    m.header_banner(NAME, TITLE_LETTER, CONTACT_LETTER)
    m.meta('21 December 2026')
    m.meta('Hitachi Energy · Grid & Power Quality Solutions and Service, HBUEU · Ballerup or Middelfart, Denmark')
    p = m._p(spacing_after=70, line=250, justify=False)
    m._run(p, 'Application: Project Manager Engineering, R0149499', bold=True, color='1A1A1A')

    # ---------------------------------------------------------------- page 1
    # The letter is deliberately about the work, not a personal introduction.
    m.para(
        'A complete substation for a distribution grid or a transmission grid is promised long before '
        'the last relay is tested. The promise is kept by the engineering plan, decision rights '
        'and weekly rhythm behind it. For Hitachi Energy, the role has to hold contractual '
        'agreements, quality standards, HSE requirements, financial targets and schedule '
        'commitments in one operating view, while customer, sub-supplier and partner interfaces '
        'remain visible.', after=45, line=235)

    m.para(
        'The first control point is the baseline. I would map each commitment to an owner and a '
        'date in a RACI, then use Hitachi Energy\'s governance procedure and Microsoft Project to '
        'connect the engineering resource plan to the contractual schedule. On 37 simultaneous '
        'capital projects at Novo Nordisk, progress, economy, risk and resources were followed '
        'across engineering, procurement and construction. For this role, that scale becomes a '
        'single status view rather than five separate trackers.', after=45, line=235)

    m.para(
        'Coordination needs a cadence, not a chase. A weekly interface board would give the '
        'customer, sub-suppliers and internal and external partners the same inputs, owners and '
        'dates. A short monthly board position would cover cost, schedule, quality and HSE; the '
        'engineering team would keep a tighter weekly pulse. Site evidence includes 11 simultaneous '
        'projects at Ventek-Air with daily board meetings, and 24/7 operations at Biofos.', after=45, line=235)

    m.para(
        'Resource planning and risk belong in the same review. PRINCE2-certified project management, '
        'a live risk and opportunity register, and PDCA/5S would make ownership and learning '
        'visible. A PDCA programme at Novo Nordisk reduced energy cost by 40 percent; for Hitachi '
        'Energy, the same method would be applied to engineering handover and energy use, with '
        'energy and CO2 tracked beside cost and schedule. Any future saving would be measured, '
        'not promised.', after=45, line=235)

    m.para(
        'The first 90 days would have named owners, a weekly rhythm and a deliverable at each step.',
        after=35, line=235)

    m.models_table('FIRST 90 DAYS: OWNERSHIP, RHYTHM AND DELIVERY', ('When', 'Action and output'), [
        ('Days 1-30',
         'Accountable: project engineering manager. Meet the team and key customer and sub-supplier '
         'contacts; map decision rights, governance and the live risk register.'),
        ('Days 31-60',
         'With customer and partner owners: link resource capacity to milestones '
         'and contracts; publish one capacity view and agree the weekly alignment.'),
        ('Days 61-90',
         'Board review with the project engineering manager: close one PDCA improvement and review '
         'cost, schedule, quality, HSE and an energy/CO2 measure.'),
    ], widths=(1800, 8546), compact=True)

    m.para(
        'Hitachi Energy\'s purpose is advancing a sustainable energy future for all, and its work '
        'on complete substations for distribution and transmission grids connects directly to a '
        'secure and flexible energy system and the energy transition. Life-cycle value solutions '
        'at the lowest risk mean that engineering choices need to show their effect on cost, '
        'schedule, safety and CO2. Diversity 360 and Diversity + Collaboration = Great Innovation '
        'would shape the team review: co-creation with customers and partners, safety and integrity, '
        'zero harm and a life-long learning culture. The same discipline would apply across the '
        'current and growing market segments named in the posting: hydrogen, data centers and e-mobility.', after=40, line=235)

    m.para(
        'I live in Måløv in Ballerup Municipality, so the Ballerup location is a practical fit. '
        'Danish is my native language and English is a professional working language in writing and speech.',
        after=35, line=235)
    m.meta('Kind regards', after=10, line=235)
    m.meta('Shahram Ajloo', after=0, line=235)

    # ---------------------------------------------------------------- CV, page 2
    m.page_break()
    m.resume_header(NAME, TITLE_CV, CONTACT_CV, 'PROFILE')
    m.para(
        'Project management engineering for substation and grid projects, with distribution grid and '
        'transmission grid coordination from resource planning to handover. The documented base is 20+ '
        'years across electrical and mechanical '
        'engineering, commissioning, operations and project delivery, with leadership of 5 '
        'electricians and 3 apprentices, a 14-person team, 12 technicians and 25 specialists. '
        'PRINCE2 is certified; the other methods below are used in practice.',
        after=55, line=235)

    m.section('PROPOSED ENGINEERING OPERATING SYSTEM')
    for label, body in [
        ('Five commitments, one status view',
         'Contractual agreements, quality standards, HSE requirements, financial targets and '
         'schedule commitments share one RACI and one weekly review. A slipping milestone has a '
         'named owner and a date, rather than a separate explanation.'),
        ('Interfaces with an owner',
         'Customer, sub-supplier and internal/external partners work from one interface board. '
         'Customer commitments, governance procedure, decision rights and co-creation are reviewed together, so missing '
         'inputs surface before commissioning.'),
        ('People and technical decisions',
         'SLII, 1:1 coaching, MUS and GROW support motivation and development; SBI makes feedback '
         'specific. Technical disagreements use A3, 5 Whys and Ishikawa, while personnel issues '
         'are handled through clear expectations and follow-up.'),
        ('Resources, cost and schedule',
         'Microsoft Project and SAP ERP connect capacity, cost and milestones. Power BI and Python '
         'can turn the same data into a board view; proposed savings are measured after '
         'implementation.'),
        ('Risk, quality and sustainability',
         'HAZID, FMEA and HAZOP are practical risk methods, and IEC 61508 is applied as a standard. '
         'PDCA and 5S connect engineering handover to energy cost, CO2 and life-cycle value '
         'solutions at the lowest risk.'),
        ('Culture as a working method',
         'Diversity 360, Diversity + Collaboration = Great Innovation, safety and integrity, zero '
         'harm and a life-long learning culture shape the review. The required behaviour is taking '
         'responsibility for your own actions while caring for your colleagues and the business.'),
    ]:
        m.bullet(label, body, after=14, line=235)

    m.section('PROFESSIONAL EXPERIENCE')
    m.job(
        'CTO for the AI Department and licensed electrical master craftsman (LV/MV/HV), responsible for electrical '
        'engineering and ventilation',
        'Data Power Consultant ApS · Copenhagen · 2024 – present (parallel with ELOHVAC, May 2023–Nov 2026)',
        scope='AI department: 4-10 people · electrical package: full P&L · 5 electricians and 3 apprentices')
    for label, body in [
        ('AI and customer solutions',
         'Lead the AI and AI-coding department of 4 to 10 people; deliver technical and industrial '
         'applications from requirements and architecture through integration, commissioning, '
         'documentation and handover.'),
        ('AI tools',
         'Build customer solutions with LLM APIs and AI agents, and use AI-assisted software '
         'development with shared standards for accepting output. AI coding supports calculation '
         'and design variants with technical validation.'),
        ('Management and matrix',
         'Use AI-assisted reporting, decision briefs and KPI analysis; run two parallel '
         'organisations with one plan and written priorities. Python and Claude Code/API are '
         'daily tools.'),
        ('Electrical package',
         'Continue full P&L responsibility for electrical engineering, ventilation and contracting, '
         'including 5 electricians and 3 apprentices, piece-rate pay and measurement of completed '
         'work.'),
    ]:
        m.bullet(label, body, after=12, line=235)

    m.job(
        'Owner, Technical Director and licensed electrical master craftsman (LV/MV/HV)',
        'ELOHVAC ApS · Copenhagen · May 2023 – Nov 2026 (closed)',
        scope='Electrical, ventilation and climate systems · full P&L · 5 electricians and 3 apprentices')
    for label, body in [
        ('Delivery',
         'Install and commission electrical, ventilation and climate systems; handle panels, '
         'control, fault-finding and preventive maintenance from urgent call-outs to handover.'),
        ('Projects and people',
         'Manage tenders, calculation, planning, materials, subcontractors, quality assurance and '
         'handover with full P&L responsibility; lead 5 electricians and 3 apprentices through '
         'daily planning, 1:1s and MUS.'),
        ('Tools and safety',
         'Use Python and Claude API for tenders, schedules, QA checklists and KPI dashboards, with '
         'a documented productivity lift above 40 percent. Apply LOTO, APV and site-start risk '
         'assessment; zero critical deviations in service agreements.'),
    ]:
        m.bullet(label, body, after=12, line=235)

    m.job(
        'Senior Commissioning Engineer / Project Manager, Electrical Systems',
        'Novo Nordisk A/S · Kalundborg/Bagsværd · Nov 2022–Jul 2024',
        scope='37 capital projects · DKK 2-10 million each · 25 specialists · GMP/FDA/EMA')
    for label, body in [
        ('Project control',
         'Follow progress, economy, risk and resources across engineering, procurement and '
         'construction on 37 simultaneous capital projects, with monthly reporting to management '
         'and the client.'),
        ('Quality and commissioning',
         'Lead cross-functional work with 25 specialists; apply FAT/SAT and IQ/OQ/PQ under '
         'GMP/FDA/EMA, with zero critical deviations at handover.'),
        ('Technical and improvement',
         'Work on panels, control, UPS, emergency/panic lighting, ABA/ABV and PDS; use A3, '
         '5 Whys and Ishikawa for fault-finding. A PDCA programme reduced energy cost by 40 '
         'percent; SAP ERP supported economy and assets.'),
    ]:
        m.bullet(label, body, after=12, line=235)

    # ---------------------------------------------------------------- CV, page 3
    m.job(
        'Project and Workshop Manager',
        'Ventek-Air · Copenhagen · Jan 2022 – Nov 2022',
        scope='11 simultaneous ventilation projects · DKK 2-10 million each · 14-person team')
    for label, body in [
        ('Delivery',
         'Take 11 simultaneous ventilation projects from specification to formal handover, with '
         'daily leadership of a 14-person team and capacity and progress control.'),
        ('Contracts and site',
         'Manage tenders, subcontractors, contract basis, safety documentation and handover '
         'packages; use daily board meetings and bottleneck analysis to standardise workflows.'),
    ]:
        m.bullet(label, body, after=12, line=235)

    m.job(
        'Maintenance and Operations Leader / Workshop Technician',
        'Biofos (Lynetten) · Copenhagen · Aug 2017 – Jan 2022',
        scope='24/7 operations · pumps, HVAC, high-voltage switchgear and SCADA')
    for label, body in [
        ('Operations',
         'Run critical electrical and mechanical operations, including pumps, HVAC, high-voltage '
         'switchgear and SCADA, with uptime, preventive maintenance and acute fault-finding around '
         'the clock.'),
        ('Standards and safety',
         'Apply 5S, Standard Work and PDCA in the workshop and store; manage spare-parts flow and '
         'inventory, and use LOTO, risk assessment, APV and near-miss reporting in shift operation.'),
    ]:
        m.bullet(label, body, after=12, line=235)

    m.job(
        'Electromechanical Technician / Production Team Leader',
        'ARJ Engineering · Tehran · Dec 2003 – Mar 2010',
        scope='12 technicians, fitters and engineers · machine workshop')
    for label, body in [
        ('Team and diagnosis',
         'Lead shift planning, material control and target control for 12 technicians, fitters and '
         'engineers; diagnose and repair industrial electrical and mechanical plants using '
         'root-cause analysis and corrective action.'),
        ('Product work',
         'Own the product portfolio for a line of electric motors, pumps and submersible pumps '
         'across lifecycle, roadmap, business cases and pricing or margin decisions.'),
    ]:
        m.bullet(label, body, after=12, line=235)

    m.section('EDUCATION, AUTHORISATION AND TRAINING')
    m.edu('B.Tech (EQF6), Technology Management and Mechanical Engineering',
          'Copenhagen School of Marine Engineering & Technology Management · 2017-2022 · GPA 7.6/12')
    m.edu('Licensed electrical master craftsman (LV/MV/HV; elautoriseret maskinmester)',
          'Danish Safety Technology Authority · May 2023')
    m.edu('Electromechanical Engineering (EQF6), Electrical & Mechanical Plant Design',
          'Tehran Technical University · 1999-2003')
    m.edu('Refrigeration and air conditioning technology (AMU)',
          'Mercantec · 2021')
    m.edu('STCW training (marine engineering)',
          'Danish Maritime Authority · 2021-2023')
    m.edu('PRINCE2', 'Certified project manager (AXELOS/PeopleCert)')

    m.section('TECHNICAL CAPABILITIES AND TOOLS')
    m.bullet('Power systems',
             'Practical medium voltage and high voltage station work (MV/HV), MV/HV cables, '
             'transformers, switchgear, protection relay systems, RTU/SCADA and communication, '
             'earthing and potential equalisation, and surge protection. Direct 10/0.4 kV distribution '
             'work is documented; the wider project range would be coordinated through engineering '
             'specialists.', after=12, line=235)
    m.bullet('Digital and analytical',
             'Microsoft Project, SAP ERP, Power BI, Excel/Power Query, Python and Claude Code/API support '
             'planning, cost and investment reviews. I also have practical experience with DCF, NPV/IRR, '
             'Monte Carlo simulation and quantitative risk modelling.',
             after=12, line=235)
    m.bullet('Leadership methods',
             'PRINCE2 (certified), RACI, SLII, 1:1 coaching, MUS, GROW, SBI, PDCA, 5S, A3, Lean '
             'and Six Sigma in practice, not certified.', after=12, line=235)
    m.bullet('Supplier and site interfaces',
             'I have reviewed suppliers\' electrical designs and technical documentation and contacted '
             'landowners. I have also negotiated contractor services and purchased materials; my detailed '
             'design contribution was partial high-voltage cable-route design.',
             after=12, line=235)
    m.bullet('Governance and design',
             'Practical BIM/Revit and electrical design for data centres are part of my toolbox. I have '
             'managed external consultants, led project managers and chaired steering groups.',
             after=12, line=235)

    m.section('LANGUAGES AND PRACTICAL')
    m.para(
        'Language profile: Danish (native), English (professional, written and spoken), Persian (native) · Driving '
        'licence B (manual) · Måløv, Ballerup Municipality, Denmark.', after=40, line=235)

    # ---------------------------------------------------------------- requirement matrix, page 4
    m.page_break()
    EVIDENCE = [
        'Documented on 37 capital projects at Novo Nordisk (DKK 2-10 million each): progress, '
        'economy, risk and resources were followed across engineering, procurement and '
        'construction. I would carry the same contract baseline into one RACI and status view.',
        'At Novo Nordisk, FAT/SAT and IQ/OQ/PQ under GMP/FDA/EMA covered 37 projects with zero '
        'critical deviations at handover. For Hitachi Energy, quality standards would be tied to '
        'each engineering gate and handover package.',
        'Biofos used LOTO, APV and site risk assessment in 24/7 shift operations; ELOHVAC reported '
        'zero critical deviations in service agreements. I would make HSE requirements a standing '
        'item in the weekly engineering review.',
        'Full P&L responsibility at ELOHVAC and Data Power covers tenders, calculation and '
        'follow-up. At Novo Nordisk, a PDCA programme reduced energy cost by 40 percent; SAP ERP '
        'supported economy, assets and cost, with monthly reporting to management and the client.',
        'Schedule control covered 37 simultaneous projects at Novo Nordisk with monthly reporting, and 11 '
        'at Ventek-Air with daily board meetings and capacity reviews. I would link each engineering milestone '
        'to the contractual schedule and name the owner.',
        'Coordination across engineering, procurement and construction was documented on 37 Novo Nordisk '
        'projects; Ventek-Air added site and subcontractor interfaces. I would '
        'use one partner board and a weekly alignment.',
        'PRINCE2 certification and practical Microsoft Project experience provide a basis for resource planning. '
        'I would apply Hitachi Energy\'s governance procedure, then connect engineering '
        'capacity to milestones and show over- or under-commitment in one view.',
        'Novo Nordisk documented monthly reporting to management and the client within a 37-project capital '
        'portfolio. I would add a short board position on cost, schedule, quality and HSE, plus a '
        'tighter weekly pulse for site and engineering partners.',
        'A live risk and opportunity register would have an owner and a weekly review. PDCA and 5S '
        'would be applied to engineering handover; at Novo Nordisk (37 projects), a PDCA programme '
        'reduced energy cost by 40 percent.',
        'Practical MV/HV station work and direct 10/0.4 kV distribution experience provide the '
        'technical base, alongside HV switchgear and SCADA in 24/7 operations. I would coordinate '
        'complete substations for distribution and transmission grids through design, site and '
        'commissioning interfaces.',
        'B.Tech (EQF6) in Technology Management and Mechanical Engineering, 2017-2022, GPA 7.6/12, '
        'plus Electromechanical Engineering (EQF6), Tehran Technical University, 1999-2003. Both EQF6 '
        'qualifications are bachelor-level and cover electrical and mechanical engineering.',
        '20+ years in engineering, operations and project delivery include 37 capital projects, '
        '11 ventilation projects, leadership of 25 specialists and a 4-10 person AI department. '
        'This exceeds the requested 3-5 years.',
        'LV/MV/HV authorisation (2023), practical medium voltage and high voltage station work and '
        'direct 10/0.4 kV distribution experience are documented. For the 10-400 kV project range, '
        'I would coordinate specialist design, protection and commissioning reviews across the '
        'engineering team.',
        'Site evidence includes 11 simultaneous ventilation projects at Ventek-Air and 24/7 operations at '
        'Biofos. ELOHVAC covered electrical, ventilation and climate installations from fault-finding and '
        'commissioning through handover.',
        'English is a professional working language in writing and speech. Technical project '
        'communication and negotiation are part of my engineering delivery experience; Danish and '
        'Persian are my native languages.',
        'Danish is my native language, and I can communicate with the Ballerup site, customers and '
        'team in Danish. English remains the project language, with professional written and spoken '
        'working proficiency.',
        'I live in Måløv, Ballerup Municipality, Denmark, so I meet the Ballerup location option. '
        'This provides a practical base for the engineering team.',
    ]
    assert len(EVIDENCE) == len(KRAV), (len(EVIDENCE), len(KRAV))
    for i, evidence in enumerate(EVIDENCE, 1):
        assert len(evidence) >= 110, (i, len(evidence))
    m.models_table('REQUIREMENT MATCH: HITACHI ENERGY R0149499', ('Requirement', 'Evidence'),
                   list(zip(KRAV, EVIDENCE)), widths=(4200, 6146), compact=True)

    m.save(path, title='Shahram Ajloo - Project Manager Engineering, Hitachi Energy',
           subject='Application - Project Manager Engineering, Hitachi Energy (R0149499)',
           keywords='project management engineering, substations, MV/HV, PRINCE2, RACI, PDCA, commissioning, energy transition',
           comments='Single-file application: cover letter + CV. Master design, ATS-safe.')


if __name__ == '__main__':
    out = os.path.join(ROOT, 'output', 'Shahram_Ajloo_HitachiEnergy_ProjectManagementEngineering.docx')
    build(out)
    print(out)
