# -*- coding: utf-8 -*-
import re, zipfile
from xml.sax.saxutils import escape

TEMPLATE = 'output/Shahram_Ajloo_MTHojgaard_OmraadechefKMAOgBaeredygtighed_v4.docx'
OUT = 'output/Shahram_Ajloo_Orsted_HeadOfProjectControlsExcellence.docx'
KRAV = [l.strip() for l in open('jd/Orsted_HeadOfProjectControlsExcellence_krav.txt', encoding='utf-8') if l.strip()]
assert len(KRAV) == 17

def runs(text, base=''):
    out = []
    for p in re.split(r'(\*\*.+?\*\*)', text):
        if not p:
            continue
        bold = p.startswith('**') and p.endswith('**')
        t = p[2:-2] if bold else p
        rpr = ('<w:b/>' if bold else '') + base
        out.append(f'<w:r>{"<w:rPr>"+rpr+"</w:rPr>" if rpr else ""}<w:t xml:space="preserve">{escape(t)}</w:t></w:r>')
    return ''.join(out)

def P(text, after=105, before=0):
    return (f'<w:p><w:pPr><w:spacing w:before="{before}" w:after="{after}" w:line="265" w:lineRule="auto"/></w:pPr>'
            + runs(text) + '</w:p>')

def H1(t):
    return f'<w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr>{runs(t)}</w:p>'

def BUL(t):
    return f'<w:p><w:pPr><w:pStyle w:val="ListBullet"/></w:pPr>{runs(t)}</w:p>'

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
    x = (f'<w:tbl><w:tblPr><w:tblW w:w="{w1+w2}" w:type="dxa"/><w:tblBorders>{borders}</w:tblBorders>'
         '<w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="70" w:type="dxa"/><w:right w:w="70" w:type="dxa"/></w:tblCellMar></w:tblPr>'
         f'<w:tblGrid><w:gridCol w:w="{w1}"/><w:gridCol w:w="{w2}"/></w:tblGrid>')
    x += '<w:tr><w:trPr><w:tblHeader/></w:trPr>' + cell('Requirement (JD)', w1, True) + cell('Evidence (documented, or marked partial)', w2, True) + '</w:tr>'
    for req, ev in rows:
        x += '<w:tr><w:trPr><w:cantSplit/></w:trPr>' + cell(req, w1) + cell(ev, w2) + '</w:tr>'
    return x + '</w:tbl>'

# ---------------- COVER LETTER (job first, few "I") ----------------
cover_paras = [
 "Dear Ørsted hiring team,",
 "Project controls decisions are made on each project, long before the portfolio review sees them. Ørsted is the global leader in offshore wind, and its end-to-end expertise in developing, constructing and operating offshore wind farms rests on controls that give every project the same view of schedule, cost and risk, from the drawing board to commercial operation. The hard part is less the template than getting teams at different maturity levels, with different contracts and partners, to trust one integrated picture.",
 "A maturity-based standard is the approach I would start from. Each phase gets a minimum set of controls: a schedule with resources, a cost baseline with a commitment and a forecast, and a risk register whose ranges set the contingency. Projects with more exposure get more controls; projects close to commissioning get shorter, faster reports. That keeps the standard in use rather than in a binder.",
 "Change is where portfolio controls usually break down. Each project would keep one change log, with thresholds that separate project decisions from leadership decisions, and a monthly review of open changes against the schedule and cost forecast. That lets the portfolio see the same numbers as the project. The same discipline applies to decarbonisation, biodiversity, and community impact, where targets have to be set early to be tracked. It also serves Ørsted's aim to help drive down costs and ensure profitability in the offshore wind business.",
 "The team side matters as much. At Novo Nordisk, 25 specialists were led across disciplines on 37 concurrent capital projects, with monthly reporting to management and the client. The lesson is that a few shared measures, reviewed on a fixed rhythm, do more than many local reports. For a team built on trust and respect, that means a shared training path, assurance checks at each gate, and lessons-learned reviews that change the standard itself.",
 "The gaps are stated plainly. There has been no offshore wind delivery, and no formal project controls function has been led. What transfers is commissioning under FAT/SAT and IQ/OQ/PQ, planning and cost control on capital projects, and two bachelor-level (EQF6) engineering degrees. In the first three months, the priority would be reviewing the current framework with specialists and project leaders, finding where it already works, and agreeing the first three standards together.",
 "My CV is attached. Which part of the framework is weakest today, and which standard should come first?",
]
cover = [NAME(), GREY('Ørsted Wind Power A/S, Gentofte'), TITLE('Application: Head of Project Controls Excellence (m/f/d)')]
cover += [P(t) for t in cover_paras[:-1]]
cover += [P(cover_paras[-1], after=105), P('Kind regards', after=105),
 '<w:p><w:pPr><w:spacing w:before="0" w:after="60" w:line="265" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="0F2942"/></w:rPr><w:t xml:space="preserve">Shahram Ajloo</w:t></w:r></w:p>']
cover_text = ' '.join(cover_paras)

# ---------------- REQUIREMENTS MATRIX: one evidence row per KRAV line, same order ----------------
EVID = [
 "Partial. No offshore wind delivery yet. Industrial and plant project experience; ready for under 20% offshore work and up to 50% travel in the Nordics and EMEA.",
 "Partial. No portfolio-wide framework or roadmap owned yet. Closest evidence: a PDCA programme at Novo Nordisk that cut energy costs by 40%.",
 "PDCA, 5S, Standard Work and A3 in daily routines at Biofos (2017-2022) and Novo Nordisk (2022-2024), on workshop, stores and plant faults.",
 "Led 25 specialists (Novo Nordisk), 5 electricians and 3 apprentices (ELOHVAC), 14 staff (Ventek-Air) and 12 technicians (ARJ). All technical or engineering teams.",
 "Commissioning and handover with FAT/SAT and IQ/OQ/PQ at Novo Nordisk; handover packages and subcontractor follow-up on 11 concurrent projects at Ventek-Air.",
 "Partial. Apprentice training and MUS at ELOHVAC; root-cause work with A3 and 5 Whys at Novo Nordisk; zero critical deviations at handover under GMP, FDA and EMA.",
 "Python, SQL and Claude API tools for planning and reporting; over 40% productivity gain on quoting, schedules and KPI dashboards. Industry monitoring is not a formal practice.",
 "37 concurrent capital and CAPEX projects (DKK 2-10 mn each) at Novo Nordisk, 2022-2024; 11 concurrent installation projects at Ventek-Air, 2022.",
 "Planning and progress control of 11 concurrent projects at Ventek-Air, with daily board meetings and bottleneck analysis. Microsoft Project in daily use.",
 "Economy and progress on 37 CAPEX projects at Novo Nordisk; full P&L responsibility at ELOHVAC (2023-2026); SAP ERP for economy, assets and cost since 2017.",
 "Risk on 37 CAPEX projects at Novo Nordisk; HAZID, FMEA, HAZOP and FTA in practical use, not certified. Formal change-control ownership is not confirmed.",
 "Monthly reporting to management and the client across 37 CAPEX projects at Novo Nordisk; KPI dashboards at ELOHVAC; SAP ERP reporting since 2017.",
 "FAT/SAT and IQ/OQ/PQ under GMP, FDA and EMA at Novo Nordisk, with zero critical deviations at handover; ISO 9001, ISO 14001 and ISO 45001 in practice.",
 "Partial. Matrix leadership: 2 parallel organisations (ELOHVAC, Data Power) run on one joint plan and written priorities. A controls strategy is not yet evidenced.",
 "Partial. One-to-one meetings and MUS with 5 electricians and 3 apprentices (ELOHVAC); 25 specialists led at Novo Nordisk. No controls-specialist team yet.",
 "Monthly reporting to management and the client across 37 CAPEX projects at Novo Nordisk; tenders and contract basis at Ventek-Air and ELOHVAC.",
 "B.Tech (EQF6), Copenhagen, 2017-2022; plant design (EQF6), Tehran Technical University, 1999-2003; authorised electrical master engineer, LV/MV/HV, 2023. No master's degree.",
]
assert len(EVID) == 17
for i, e in enumerate(EVID, 1):
    assert len(e) >= 110, (i, len(e))

# ---------------- CV ----------------
cv = [
 NAME(),
 '<w:p><w:pPr><w:spacing w:before="0" w:after="20" w:line="265" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="1F4E79"/><w:sz w:val="21"/><w:szCs w:val="21"/></w:rPr><w:t xml:space="preserve">Head of Project Controls Excellence | Technical director and project leader | Authorised electrical master engineer (LV/MV/HV)</w:t></w:r></w:p>',
 '<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="6" w:space="4" w:color="0F2942"/></w:pBdr><w:spacing w:before="0" w:after="120" w:line="265" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:color w:val="4B5563"/><w:sz w:val="19"/><w:szCs w:val="19"/></w:rPr><w:t xml:space="preserve">+45 93 99 95 14 | ajlooshahram@gmail.com | Måløv | linkedin.com/in/shahramajloo</w:t></w:r></w:p>',
 H1('PROFILE'),
 P("Technical director with team leadership and project leadership on complex capital projects, including plant and electrical systems, in matrix organisations: planning, cost, risk management and reporting. Managed 37 concurrent capital projects at Novo Nordisk, with monthly reporting to management and the client. Practical experience with ISO 9001, 14001 and 45001, MV/HV stations, and HAZID, FMEA, HAZOP and FTA. Willing to work offshore for under 20% of time and travel up to 50% in the Nordics and EMEA.", after=95),
 H1('REQUIREMENTS AND EVIDENCE'),
 matrix(list(zip(KRAV, EVID))),
 H1('EXPERIENCE'),
 ROLE('Data Power Consultant ApS, København: CTO, AI division'),
 META('2024 - present'),
 BUL('Leads the AI division (4-10 people) and builds customer solutions with LLM APIs and AI agents, from process mapping to production, with handover.'),
 BUL('From November 2026 also runs the electrical, service and HVAC operations taken over from ELOHVAC ApS: 5 electricians, 3 apprentices, full P&L.'),
 ROLE('ELOHVAC ApS, København: Owner and Technical Director'),
 META('May 2023 - Nov. 2026 (closed; operations continued in Data Power)'),
 BUL('Electrical contracting for commercial customers with full P&L: quoting, planning, subcontractors and handover documentation.'),
 BUL('Led 5 electricians and 3 apprentices (planning, one-to-one meetings, MUS); zero critical deviations in service agreements; AI tools with over 40% productivity gain.'),
 ROLE('Novo Nordisk A/S, Kalundborg: Senior Commissioning Engineer and Project Manager'),
 META('Nov. 2022 - Jul. 2024'),
 BUL('Managed 37 concurrent CAPEX projects (DKK 2-10 mn each) and 25 specialists. FAT/SAT and IQ/OQ/PQ under GMP, FDA and EMA; zero critical deviations at handover.'),
 BUL('PDCA programme that cut energy costs by 40%. SAP ERP for economy and assets; monthly reporting to management and the client.'),
 ROLE('Ventek-Air, København: Project and Workshop Manager'),
 META('Jan. 2022 - Nov. 2022'),
 BUL('Led 11 concurrent installation projects (DKK 2-10 mn) from specification to handover, with a 14-person team, daily board meetings and bottleneck analysis.'),
 BUL('Tenders and offers, subcontractors, contract basis, safety documentation and handover packages.'),
 ROLE('Biofos (Lynetten), København: Maintenance and Operations Lead'),
 META('Aug. 2017 - Jan. 2022'),
 BUL('Maintenance and operations lead, 24/7 critical electrical and mechanical operations: pumps, HVAC, HV switchboards and SCADA; LOTO, risk assessment and APV.'),
 BUL('5S, Standard Work and PDCA in the workshop and stores; spare-parts flow and inventory control.'),
 ROLE('ARJ Engineering, Tehran: Production and Repair Team Leader'),
 META('Dec. 2003 - Mar. 2010'),
 BUL('Led the repair and production teams of 12 technicians, fitters and engineers: shift planning, materials management and targets.'),
 BUL('Oversaw balancing, bearing replacement, insulation and winding checks, with root-cause analysis and corrective actions; supported growth and scale-up of production.'),
 H1('EDUCATION AND CERTIFICATIONS'),
 BUL('B.Tech (EQF6), Copenhagen School of Marine Engineering and Technology Management, 2017-2022; GPA 7.6/12.'),
 BUL('Electrical and mechanical plant design (EQF6), Tehran Technical University, Jan. 1999 - Dec. 2003.'),
 BUL('Authorised electrical master engineer (LV/MV/HV), May 2023; PRINCE2 certified project manager.'),
 BUL('STCW safety certificates (2021-2023); refrigeration and air-conditioning (AMU), 2021. Practised, not certified: Lean Six Sigma.'),
 H1('SYSTEMS, LANGUAGES AND PRACTICAL'),
 BUL('SAP ERP (since 2017), Microsoft Project, CMMS, Excel and Power Query, Python, SQL, Claude API, SCADA, CTS/BMS (Siemens, Schneider).'),
 BUL('Danish (native), English (professional), Persian/Farsi (native). Based in Måløv; Danish driving licence category B.'),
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
open('/tmp/orsted/cover.txt', 'w', encoding='utf-8').write(cover_text)
