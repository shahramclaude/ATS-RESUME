# -*- coding: utf-8 -*-
"""Bygger atNorth Heat Reuse Manager (EN): følgebrev (1 side) + sideskift + CV (2 sider) med kravmatrix.

Stil: register Kommerciel-forretningsmæssig, åbningsgreb G (spørgsmålet), struktur Beslutningskæden
(se master/STILREGISTER.md #478). Kulturudtryk: jd/atNorth_HeatReuseManager_kultur.txt (ordret).
Fakta: master/MASTER_RESUME_SHAHRAM_AJLOO.md og profil.md (bekræftede punkter, ingen tilknytning
til arbejdsgiver ud over det, master angiver). Fjernvarme er INTERESSE, ikke erfaring.
"""
import re
import zipfile
from xml.sax.saxutils import escape

TEMPLATE = 'output/Shahram_Ajloo_MTHojgaard_OmraadechefKMAOgBaeredygtighed_v4.docx'
OUT = 'output/Shahram_Ajloo_atNorth_HeatReuseManager.docx'
KRAV = [l.strip() for l in open('jd/atNorth_HeatReuseManager_krav.txt', encoding='utf-8') if l.strip()]
assert len(KRAV) == 17, len(KRAV)


def runs(text, base=''):
    out = []
    for p in re.split(r'(\*\*.+?\*\*)', text):
        if not p:
            continue
        bold = p.startswith('**') and p.endswith('**')
        t = p[2:-2] if bold else p
        rpr = ('<w:b/>' if bold else '') + base
        out.append(f'<w:r>{"<w:rPr>" + rpr + "</w:rPr>" if rpr else ""}<w:t xml:space="preserve">{escape(t)}</w:t></w:r>')
    return ''.join(out)


def P(text, after=105, before=0):
    return (f'<w:p><w:pPr><w:spacing w:before="{before}" w:after="{after}" w:line="265" w:lineRule="auto"/></w:pPr>'
            + runs(text) + '</w:p>')


def H1(t):
    return f'<w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr>{runs(t)}</w:p>'


BUL_RPR = '<w:sz w:val="20"/><w:szCs w:val="20"/>'

def BUL(t):
    return f'<w:p><w:pPr><w:pStyle w:val="ListBullet"/></w:pPr>{runs(t, BUL_RPR)}</w:p>'


def NAME():
    return ('<w:p><w:pPr><w:spacing w:before="0" w:after="20" w:line="265" w:lineRule="auto"/></w:pPr>'
            '<w:r><w:rPr><w:b/><w:color w:val="0F2942"/><w:sz w:val="34"/><w:szCs w:val="34"/></w:rPr>'
            '<w:t xml:space="preserve">Shahram Ajloo</w:t></w:r></w:p>')


def GREY(t, after=20):
    return (f'<w:p><w:pPr><w:spacing w:before="0" w:after="{after}" w:line="265" w:lineRule="auto"/></w:pPr>'
            f'<w:r><w:rPr><w:color w:val="4B5563"/><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr>'
            f'<w:t xml:space="preserve">{escape(t)}</w:t></w:r></w:p>')


def TITLE(t):
    return ('<w:p><w:pPr><w:spacing w:before="40" w:after="140" w:line="265" w:lineRule="auto"/></w:pPr>'
            '<w:r><w:rPr><w:b/><w:color w:val="0F2942"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr>'
            f'<w:t xml:space="preserve">{escape(t)}</w:t></w:r></w:p>')


def ROLE(t):
    return ('<w:p><w:pPr><w:keepNext/><w:spacing w:before="120" w:after="20" w:line="265" w:lineRule="auto"/></w:pPr>'
            f'<w:r><w:rPr><w:b/><w:color w:val="1A1A1A"/></w:rPr><w:t xml:space="preserve">{escape(t)}</w:t></w:r></w:p>')


def META(t):
    return ('<w:p><w:pPr><w:keepNext/><w:spacing w:before="0" w:after="55" w:line="265" w:lineRule="auto"/></w:pPr>'
            f'<w:r><w:rPr><w:color w:val="4B5563"/><w:sz w:val="19"/><w:szCs w:val="19"/></w:rPr><w:t xml:space="preserve">{escape(t)}</w:t></w:r></w:p>')


def cell(text, w, head=False, size=16):
    shade = '<w:shd w:val="clear" w:color="auto" w:fill="E8EEF5"/>' if head else ''
    rpr = f'<w:sz w:val="{size}"/><w:szCs w:val="{size}"/>' + ('<w:b/>' if head else '')
    return (f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{shade}</w:tcPr>'
            f'<w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/></w:pPr>'
            f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p></w:tc>')


def matrix(rows):
    b = '<w:{0} w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
    borders = ''.join(b.format(s) for s in ['top', 'left', 'bottom', 'right', 'insideH', 'insideV'])
    w1, w2 = 4750, 5550
    x = (f'<w:tbl><w:tblPr><w:tblW w:w="{w1 + w2}" w:type="dxa"/><w:tblBorders>{borders}</w:tblBorders>'
         '<w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="70" w:type="dxa"/><w:right w:w="70" w:type="dxa"/></w:tblCellMar></w:tblPr>'
         f'<w:tblGrid><w:gridCol w:w="{w1}"/><w:gridCol w:w="{w2}"/></w:tblGrid>')
    x += ('<w:tr><w:trPr><w:tblHeader/></w:trPr>' + cell('Requirement (JD)', w1, True)
          + cell('Evidence (documented, or marked partial)', w2, True) + '</w:tr>')
    for req, ev in rows:
        x += '<w:tr><w:trPr><w:cantSplit/></w:trPr>' + cell(req, w1) + cell(ev, w2) + '</w:tr>'
    return x + '</w:tbl>'


# ---------------- FØLGEBREV (job first; opening G = the question) ----------------
cover_paras = [
    "Who buys the heat, and on what date does the first delivery start? For a heat reuse programme across the Nordics, those two answers decide whether the work succeeds at turning excess data center heat into a valuable resource for local communities, or stays a line in a sustainability report.",
    "The answer is set well before the first pipe is laid. atNorth's updated standard design enables heat reuse, so the heat is reused locally, where possible, supporting the local communities. That only works if three decisions line up: the data hall design fixes temperature and volume, the district heating operator accepts warm water at those figures, and the municipality plans its network around them. DEN01 in Ballerup shows the chain: warm water from direct liquid cooling goes into Vestforbrænding's district heating network, set to heat over 8,000 homes from 2028.",
    "The first work is to make those decisions repeatable. I would set one screening standard for new and existing sites, covering heat volume, temperature, distance to a network, offtaker credit and permits. Each opportunity would then pass stage gates from screening to operation, with one named owner for every partner in a municipality, utility or district heating company. The business case comes next: the cost of the connection against the value of the heat, and what a missed delivery costs each side.",
    "Contracts are where programmes usually lose value. Temperature, volume, availability and outage terms should be fixed in writing before the design freezes. A people-first culture built on collaboration, ownership, and trust helps here: the figures move faster when Commercial and Engineering share one set of numbers, and an open, transparent, and inclusive culture makes it easier to say early that a site will not work. Carbon accounting and LCA are a specialist job for your sustainability team; I would bring the project and contract side to it.",
    "My record is in project delivery and contracts, not yet in heat. From 2022 to 2024 I managed 37 concurrent capital projects at Novo Nordisk, with monthly reporting to management and the client. At Ventek-Air I led 11 installation projects from specification to handover, including tenders, offers and subcontractors. At Biofos, a municipally owned utility, I worked with public owners on operations from 2017 to 2022. District heating is an area I know from interest rather than from hands-on projects, and I would say so to any partner.",
    "In the first 90 days I would map the current Nordic pipeline against possible heat offtakers, agree the screening standard with Development and Engineering, and test the contract terms with one municipal or utility partner. With that partner I would aim to co-create initiatives that deliver local value and meaningful impact.",
    "Help shape the future of sustainable heat reuse with a short list: which site can sign first, and on what terms. Sustainable success starts with the wellbeing of our people, and a programme this size depends on teams that can say early when a site will not work.",
]
cover = [NAME(), GREY('atNorth, Heat Reuse, Nordic sites (multiple locations, onsite)'),
         TITLE('Application: Heat Reuse Manager'), P('Dear atNorth hiring team,')]
cover += [P(t) for t in cover_paras[:-1]]
cover += [P(cover_paras[-1], after=105), P('Kind regards', after=105),
          '<w:p><w:pPr><w:spacing w:before="0" w:after="60" w:line="265" w:lineRule="auto"/></w:pPr>'
          '<w:r><w:rPr><w:b/><w:color w:val="0F2942"/></w:rPr><w:t xml:space="preserve">Shahram Ajloo</w:t></w:r></w:p>']
cover_text = ' '.join(cover_paras)

# ---------------- KRAVMATRIX: one evidence row per KRAV line, same order ----------------
EVID = [
    "Partial. No heat reuse programme owned yet. Governance in practice: ISO 9001-based quality management and process audits, and PDCA standard work at Biofos (2017-2022).",
    "Partial. No heat offtaker screened yet. Method in use: specification to handover on 11 concurrent projects at Ventek-Air (2022) and 37 concurrent CAPEX projects at Novo Nordisk (2022-2024).",
    "Partial. Cooperation with public owners at Biofos, a municipally owned utility (2017-2022). No district heating operator partnership yet; district heating is a working interest, not hands-on experience.",
    "Partial. Full P&L at ELOHVAC (2023-2026), tenders and offers at Ventek-Air (2022), investment models built in Python. No heat offtake negotiation with an external party yet.",
    "Monthly reporting to management and the client across 37 CAPEX projects at Novo Nordisk (2022-2024). KPI dashboards built in Python at ELOHVAC. HAZID, FMEA, HAZOP and FTA in practical use, not formally certified.",
    "Partial. Matrix work across ELOHVAC and Data Power (2024-present) on one joint plan with written priorities. Carbon accounting and LCA are not my specialty; I would work alongside that team.",
    "Partial. Danish sites only so far (Copenhagen area). No Nordic heat reuse programme led to date. Readiness to travel up to 50% in the Nordics is confirmed.",
    "Partial. Utility operations at Biofos (2017-2022) and project leadership at Novo Nordisk, Ventek-Air and ELOHVAC (2022-2026). About five years in total; no single five-year project or partnership role.",
    "Stakeholder management in practice: monthly reporting to management and the client across 37 CAPEX projects (Novo Nordisk), cooperation with municipal owners (Biofos), stakeholder analysis in the working toolset. No public relations experience.",
    "Partial. Full P&L responsibility at ELOHVAC (2023-2026), with quoting, planning and subcontractors. Business cases and negotiations with external energy partners are not yet documented.",
    "Matrix leadership across two organisations at ELOHVAC and Data Power (2024-present), and cross-functional work with engineering, procurement and construction on 37 CAPEX projects at Novo Nordisk.",
    "Concept to implementation: specification to formal handover on 11 concurrent projects at Ventek-Air (2022); requirements, architecture, integration and handover on customer solutions at Data Power (2024-).",
    "B.Tech (EQF6), Copenhagen, 2017-2022: technology management and mechanical engineering, bachelor level. Plant design (EQF6), Tehran Technical University, 1999-2003. Authorised electrical master engineer (LV/MV/HV), 2023.",
    "Partial. English is a professional working language in international projects since 2017, and this application is written in English. Fluent-level proof is not documented.",
    "A Nordic language: Danish, native, one of 3 languages listed (with English and Persian/Farsi). Swedish and Norwegian are not documented, and I do not claim them.",
    "Confirmed in my profile in December 2026: readiness to travel up to 50% in the Nordics and EMEA, and offshore work for under 20% of working time. This is readiness, not a record of past travel volume.",
    "Partial. I live in Måløv in Ballerup municipality, where DEN01 is located, so Danish sites are short commutes. Relocation or travel to Iceland, Sweden and Finland is not yet confirmed.",
]
assert len(EVID) == 17
for i, e in enumerate(EVID, 1):
    assert len(e) >= 110, (i, len(e))

# ---------------- CV ----------------
cv = [
    NAME(),
    '<w:p><w:pPr><w:spacing w:before="0" w:after="20" w:line="265" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="1F4E79"/><w:sz w:val="21"/><w:szCs w:val="21"/></w:rPr><w:t xml:space="preserve">Project and operations lead, utilities and infrastructure | Authorised electrical master engineer (LV/MV/HV)</w:t></w:r></w:p>',
    '<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="6" w:space="4" w:color="0F2942"/></w:pBdr><w:spacing w:before="0" w:after="120" w:line="265" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:color w:val="4B5563"/><w:sz w:val="19"/><w:szCs w:val="19"/></w:rPr><w:t xml:space="preserve">+45 93 99 95 14 | ajlooshahram@gmail.com | Måløv | linkedin.com/in/shahramajloo</w:t></w:r></w:p>',
    H1('PROFILE'),
    P("Project management and operations lead in utilities, infrastructure and data center infrastructure: 37 CAPEX projects at Novo Nordisk (2022-2024), installation projects to handover, and a municipal utility at Biofos (2017-2022). Heat reuse is new; district heating is a working interest.", after=95),
    H1('REQUIREMENTS AND EVIDENCE'),
    matrix(list(zip(KRAV, EVID))),
    H1('EXPERIENCE'),
    ROLE('Data Power Consultant ApS, København: CTO, AI division'),
    META('2024 - present'),
    BUL('Leads the AI division (4-10 people); builds customer solutions with LLM APIs and AI agents, from process mapping to production.'),
    ROLE('ELOHVAC ApS, København: Owner and Technical Director'),
    META('May 2023 - Nov. 2026 (closed; electrical and HVAC operations continued in Data Power from Nov. 2026)'),
    BUL('Full P&L for electrical, ventilation and HVAC work: quoting, planning, subcontractors and handover documentation.'),
    BUL('Led 5 electricians and 3 apprentices; zero critical deviations in service agreements.'),
    ROLE('Novo Nordisk A/S, Kalundborg: Senior Commissioning Engineer and Project Manager, electrical systems'),
    META('Nov. 2022 - Jul. 2024'),
    BUL('37 concurrent CAPEX projects (DKK 2-10 mn each): progress, economy, risk and resources across engineering, procurement and construction.'),
    BUL('Monthly reporting to management and the client. Led 25 specialists. FAT/SAT and IQ/OQ/PQ under GMP, FDA and EMA; PDCA programme that cut energy costs by 40%.'),
    ROLE('Ventek-Air, København: Project and Workshop Manager'),
    META('Jan. 2022 - Nov. 2022'),
    BUL('11 concurrent installation projects (DKK 2-10 mn) from specification to handover; 14-person team; bottleneck analysis.'),
    BUL('Tenders, offers, subcontractors and contract basis.'),
    ROLE('Biofos (Lynetten), København: Maintenance and Operations Lead'),
    META('Aug. 2017 - Jan. 2022'),
    BUL('Cooperation with public owners; 24/7 critical plant (pumps, HVAC, HV switchboards, SCADA) under LOTO, risk assessment and APV.'),
    ROLE('ARJ Engineering, Tehran: Production and Repair Team Leader'),
    META('Dec. 2003 - Mar. 2010'),
    BUL('Led the repair and production teams of 12 technicians, fitters and engineers: shift planning, materials and targets.'),
    BUL('Oversaw balancing, bearing replacement, insulation and winding checks; root-cause analysis; production scale-up.'),
    H1('EDUCATION AND CERTIFICATIONS'),
    BUL('B.Tech (EQF6), Copenhagen School of Marine Engineering and Technology Management, 2017-2022; GPA 7.6/12.'),
    BUL('Electrical and mechanical plant design (EQF6), Tehran Technical University, Jan. 1999 - Dec. 2003.'),
    BUL('Authorised electrical master engineer (LV/MV/HV), May 2023; PRINCE2 certified project manager.'),
        H1('SYSTEMS, TECHNICAL AREAS AND LANGUAGES'),
    BUL('Data center infrastructure (operation and maintenance): UPS, power, cooling, emergency power, server room monitoring. Boilers, steam, cooling towers, RO water treatment, MV/HV stations, CTS/BMS (practical).'),
    BUL('ISO 9001, 14001, 45001 in practice (not certified). HAZID, FMEA, HAZOP, FTA in practical use. District heating: working interest.'),
    BUL('SAP ERP (since 2017), Microsoft Project, Excel and Power Query, Python, SQL, Claude API, SCADA.'),
    BUL('Languages: Danish (native), English (professional), Persian/Farsi (native). Based in Måløv; Danish driving licence category B.'),
]

z = zipfile.ZipFile(TEMPLATE)
parts = {n: z.read(n) for n in z.namelist()}
parts['word/styles.xml'] = parts['word/styles.xml'].decode('utf-8').replace('w:val="da-DK"', 'w:val="en-GB"').encode('utf-8')
body = ''.join(cover) + '<w:p><w:r><w:br w:type="page"/></w:r></w:p>' + ''.join(cv)
SECT = ('<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="850" w:right="850" '
        'w:bottom="850" w:left="850" w:header="567" w:footer="567" w:gutter="0"/></w:sectPr>')
parts['word/document.xml'] = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                              '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>'
                              + body + SECT + '</w:body></w:document>').encode('utf-8')
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as out:
    for n in z.namelist():
        out.writestr(n, parts[n])
print('written', OUT, '| cover words', len(cover_text.split()), '| krav', len(KRAV))
