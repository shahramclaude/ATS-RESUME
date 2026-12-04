# -*- coding: utf-8 -*-
"""Bygger Thermo Fisher Scientific, Operations Supervisor – Aftenhold, Roskilde (DA):
følgebrev (1 side) + sideskift + CV (2 sider) med kravmatrix i én DOCX.

Stil: register Teknisk-driftsnær, åbningsgreb H (dagsforløbet), struktur Dagsforløb/ugen
(se master/STILREGISTER.md #481). Kulturudtryk: jd/ThermoFisher_OperationsSupervisorAftenhold_kultur.txt.
Fakta: master/MASTER_RESUME_SHAHRAM_AJLOO.md og profil.md.
Gab, som står ærligt: renrum i daglig drift, Word/PowerPoint, Quality som funktion,
personaleansvar for 70+ og villighed til dette aftenhold (afklares i samtale).
"""
import re
import zipfile
from xml.sax.saxutils import escape

TEMPLATE = 'output/Shahram_Ajloo_MTHojgaard_OmraadechefKMAOgBaeredygtighed_v4.docx'
OUT = 'output/Shahram_Ajloo_ThermoFisher_OperationsSupervisorAftenhold.docx'
KRAV = [l.strip() for l in open('jd/ThermoFisher_OperationsSupervisorAftenhold_krav.txt', encoding='utf-8') if l.strip()]
assert len(KRAV) == 20, len(KRAV)

BUL_RPR = '<w:sz w:val="20"/><w:szCs w:val="20"/>'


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
    x += ('<w:tr><w:trPr><w:tblHeader/></w:trPr>' + cell('Krav (fra opslaget)', w1, True)
          + cell('Dokumentation (dokumenteret, eller markeret delvis)', w2, True) + '</w:tr>')
    for req, ev in rows:
        x += '<w:tr><w:trPr><w:cantSplit/></w:trPr>' + cell(req, w1) + cell(ev, w2) + '</w:tr>'
    return x + '</w:tbl>'


# ---------------- FØLGEBREV (åbning H: dagsforløbet; struktur: Dagsforløb/ugen) ----------------
cover_paras = [
    "Klokken 14.24 skifter holdet, og de første ti minutter afgør, om aftenens produktion holder planen. Jeres mission, „at gøre det muligt for vores kunder at skabe en sundere, renere og sikrere verden“, bliver på aftenholdet til konkrete beslutninger, som skal kunne tages uden at vente til morgen.",
    "Aftenholdet har fire faser, og hver har en udfordring og en første løsning.",
    "**14.24: overtagelsen.** Holdet overtager med åbne afvigelser og en produktionsplan, der kan være ændret siden morgenen. Den faste overtagelsesrunde med status på afvigelser, planændringer og materialer gør, at ingen starter med gætterier.",
    "**Midt på aftenen: produktionen kører.** Det er her, planen holder eller brister. Et kort tavlemøde pr. linje giver hvert problem en navngiven ejer i samme vagt, og gentagne problemer går videre til forbedringsarbejdet.",
    "**Efter kl. 20: funktionerne er væk.** Hvis Quality, Engineering, Planning og Maintenance ikke er på stedet om aftenen, mangler holdet svar i kritiske øjeblikke. En eskaleringsliste med navngivne ansvarlige og en klar grænse for, hvad holdet må beslutte alene, tager den pres af vagten.",
    "**Ved 22-tiden: overleveringen.** Næste hold skal have en skriftlig status, ikke en mundtlig. En fast overleveringsnote, der kan læses uden at spørge, gør det.",
    "Det dokumenterede grundlag ligger i skifteholdsdrift og produktionsledelse. Biofos drev kritisk drift døgnbemandet i skiftehold med LOTO og APV (2017-2022). ARJ havde en produktions- og reparationsteamleder-rolle med 12 medarbejdere (2003-2010), og ELOHVAC og Ventek-Air blev ledet med teams på 8 og 14. Novo Nordisk gav GMP-idriftsættelse med FAT/SAT og IQ/OQ/PQ. Renrum i daglig drift er ikke erfaret, og det står i matrixen. Lean er praktiseret, ikke certificeret.",
    "Opslaget beskriver et ledelsesteam med tæt samarbejde mellem lederkolleger, og det er den rigtige ramme for aftenholdets beslutninger. Hvilken af de fire faser fejler oftest i aftenholdet i dag?",
]
cover = [NAME(), GREY('Thermo Fisher Scientific, Roskilde'),
         TITLE('Ansøgning: Operations Supervisor, aftenhold (14.24–22.12)'),
         P('Kære Thermo Fisher Scientific-team,')]
cover += [P(t) for t in cover_paras[:-1]]
cover += [P(cover_paras[-1], after=105), P('Med venlig hilsen', after=105),
          '<w:p><w:pPr><w:spacing w:before="0" w:after="60" w:line="265" w:lineRule="auto"/></w:pPr>'
          '<w:r><w:rPr><w:b/><w:color w:val="0F2942"/></w:rPr><w:t xml:space="preserve">Shahram Ajloo</w:t></w:r></w:p>']
cover_text = ' '.join(cover_paras)

# ---------------- KRAVMATRIX (rækkefølge = KRAV) ----------------
EVID = [
    "Biofos (2017-2022): vedligeholdelses- og driftsleder med skifteholdsdrift i døgnbemanding. ARJ (2003-2010): produktions- og reparationsteamleder. Novo Nordisk (2022-2024): anlæg i idriftsættelse.",
    "Ledelse af et 14-mands team (Ventek-Air, 2022), 8 medarbejdere i ELOHVAC (2023-2026), 12 teknikere, montører og ingeniører (ARJ) og en tværfaglig gruppe på 25 specialister (Novo Nordisk). Ingen afdeling på 70+.",
    "I ELOHVAC: 1:1, MUS, oplæring af 3 lærlinge og arbejdsmiljøopfølgning i daglig drift. Situationsbestemt ledelse (SLII) er et værktøj i ledelsen af teamet.",
    "Lean-værktøjer (DMAIC, 5S, PDCA, VSM, A3, Kaizen, Standard Work, SMED, TPM, 5xHvorfor) er brugt i praksis, uden certificering. PDCA-programmet hos Novo Nordisk gav 40 % lavere energiomkostninger.",
    "Problemløsning i praksis: rodårsagsanalyse og korrigerende handlinger (ARJ) og flaskehalsanalyser med teamet (Ventek-Air). Det er de metoder, der bruges i daglig drift.",
    "Excel og Office i dagligdagen. Microsoft Project som fast planlægningsværktøj. Word og PowerPoint er ikke særskilt dokumenteret.",
    "Delvist: GMP-kvalificering af anlæg (FAT/SAT og IQ/OQ/PQ) er dokumenteret i Novo Nordisk. Renrum i daglig drift er ikke erfaret. Produktionsmiljø er erfaret i ARJ (produktionsteam) og Biofos (driftsmiljø).",
    "LOTO, risikovurdering og APV i skifteholdsdrift (Biofos). Nul kritiske afvigelser ved aflevering (Novo Nordisk). Praktisk erfaring med ISO 14001 og ISO 45001.",
    "Dansk er modersmål. Engelsk er professionelt, og persisk er modersmål. Det dækker kravet om flydende dansk i skrift og tale og samtaleniveau på engelsk.",
    "Novo Nordisk (2022-2024): idriftsættelse af anlæg under GMP/FDA/EMA med FAT/SAT og IQ/OQ/PQ. Medicinalindustri er erfaret; produktion af medicinsk udstyr er ikke dokumenteret.",
    "Kvalitet og audits: ISO 9001-baseret QMS i praksis, og afleveringsdokumentation med afleveringspakker (Ventek-Air).",
    "Daglig ledelse af et 14-mands team (Ventek-Air, 2022) og ledelse af driftsteam i skiftehold (Biofos). Prioriteringer blev fulgt op i daglige tavlemøder.",
    "Kapacitets- og fremdriftsstyring (Ventek-Air) og fremdrift, økonomi og risici på 37 CAPEX-projekter (Novo Nordisk). Produktionsplaner for en produktionslinje er ikke dokumenteret.",
    "1:1 og MUS, oplæring af lærlinge og arbejdsmiljøopfølgning i ELOHVAC; APV og LOTO i Biofos, som grundlag for fælles sikkerhedsdisciplin.",
    "Fejldiagnose og reparation af industrielle el- og mekaniske anlæg (ARJ) og akut fejlfinding på kritisk drift 24/7 med forebyggende vedligehold (Biofos).",
    "Forbedringsarbejde i praksis: PDCA-programmet hos Novo Nordisk, 5S og Standard Work på værksted og lager (Biofos) og standardiserede arbejdsgange med markant løft i leveringsevne (Ventek-Air).",
    "Reguleret og sikkerhedskritisk arbejde: GMP/FDA/EMA i Novo Nordisk, LOTO og APV i skifteholdsdrift (Biofos) og elautorisation LV/MV/HV (Sikkerhedsstyrelsen, 2023).",
    "Engineering, indkøb og anlæg (Novo Nordisk), vedligehold (Biofos) og planlægning (Ventek-Air) er dokumenteret; Quality som funktion er ikke.",
    "Månedsrapportering til ledelse og bygherre (Novo Nordisk), og daglige tavlemøder med teamet og flaskehalsanalyser (Ventek-Air).",
    "Skifteholdsdrift i døgnbemanding (Biofos 2017-2022) og ledelse af driftsteam i skiftehold er dokumenteret; aftenholdets konkrete tider afklares i samtale.",
]
assert len(EVID) == 20
for i, e in enumerate(EVID, 1):
    assert len(e) >= 110, (i, len(e))

# ---------------- CV ----------------
cv = [
    NAME(),
    '<w:p><w:pPr><w:spacing w:before="0" w:after="20" w:line="265" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="1F4E79"/><w:sz w:val="21"/><w:szCs w:val="21"/></w:rPr><w:t xml:space="preserve">Operations Supervisor, produktion og drift | Elautoriseret maskinmester (LV/MV/HV)</w:t></w:r></w:p>',
    '<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="6" w:space="4" w:color="0F2942"/></w:pBdr><w:spacing w:before="0" w:after="120" w:line="265" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:color w:val="4B5563"/><w:sz w:val="19"/><w:szCs w:val="19"/></w:rPr><w:t xml:space="preserve">+45 93 99 95 14 | ajlooshahram@gmail.com | Måløv | linkedin.com/in/shahramajloo</w:t></w:r></w:p>',
    H1('PROFIL'),
    P("Driftsleder og teamleder med erfaring fra skifteholdsdrift, produktion og tekniske installationer. Har ledet teams på 8 og 14 medarbejdere og arbejdet med GMP-krav i idriftsættelse på Novo Nordisk.", after=95),
    H1('KRAVMATRIX'),
    matrix(list(zip(KRAV, EVID))),
    H1('ERHVERVSERFARING'),
    ROLE('Data Power Consultant ApS, København: CTO for AI-afdelingen og elautoriseret maskinmester (ansvarlig for el-teknik og ventilation)'),
    META('2024 - nu (fra nov. 2026 også de el-tekniske aktiviteter fra ELOHVAC)'),
    BUL('Leder AI-afdelingen (4-10 personer) med arbejde i LLM-API\'er og AI-agenter. El-teknik og ventilation er ansvarsområder i samme rolle.'),
    ROLE('ELOHVAC ApS, København: Ejer / teknisk direktør / elautoriseret maskinmester'),
    META('maj 2023 - nov. 2026 (virksomheden lukket)'),
    BUL('El-tekniske opgaver for erhvervskunder: tavler, styring, fejlfinding og forebyggende vedligehold på el-, ventilations- og klimaanlæg, fra akutte udkald til afleveret anlæg.'),
    BUL('Entreprise- og projektstyring med fuldt P&L-ansvar: planlægning, materialestyring, underentreprenører, KS og afleveringsdokumentation. Akkord og opmåling.'),
    BUL('Personaleledelse af 5 elektrikere og 3 lærlinge: daglig planlægning, 1:1 og MUS, arbejdsmiljøopfølgning og struktureret oplæring. Sikkerhed med LOTO, APV og risikovurdering.'),
    ROLE('Novo Nordisk A/S, Kalundborg / Bagsværd: Senior idriftsættelsesingeniør / projektleder, elsystem'),
    META('nov. 2022 - jul. 2024'),
    BUL('37 samtidige anlægs- og CAPEX-projekter (DKK 2-10 mio. pr. stk.): fremdrift, økonomi, risici og ressourcer. Månedsrapportering til ledelse og bygherre.'),
    BUL('FAT/SAT og IQ/OQ/PQ under GMP/FDA/EMA med nul kritiske afvigelser ved aflevering. Tværfaglig ledelse af 25 specialister. PDCA-program med 40 % lavere energiomkostninger.'),
    ROLE('Ventek-Air, København: Projekt- og værkstedsleder'),
    META('jan. 2022 - nov. 2022'),
    BUL('11 samtidige anlægsprojekter fra specifikation til formel aflevering. Daglig ledelse af 14-mands team, kapacitets- og fremdriftsstyring, daglige tavlemøder og flaskehalsanalyser.'),
    ROLE('Biofos (Lynetten), København: Vedligeholdelses- og driftsleder / værkstedstekniker'),
    META('aug. 2017 - jan. 2022'),
    BUL('Kritisk el- og mekanisk drift 24/7 i skifteholdsdrift i døgnbemanding: pumper, HVAC, højspændingstavler og SCADA, med LOTO, risikovurdering og APV.'),
    BUL('5S, Standard Work og PDCA på værksted og lager; reservedelsflow og lagerstyring. Ledelse af driftsteam i skiftehold.'),
    ROLE('ARJ Engineering, Teheran: Produktions- og reparationsteamleder'),
    META('dec. 2003 - mar. 2010'),
    BUL('Ledelse af reparations- og produktionsteamet med 12 teknikere, montører og ingeniører: vagtplanlægning, materialestyring og målstyring.'),
    BUL('Oversigt over balancering, lejeskift, isolationsmåling og viklingstjek, med rodårsagsanalyse. Koordinering af vækst og opskalering af produktionen.'),
    H1('UDDANNELSE OG CERTIFICERINGER'),
    BUL('B.Tech (EQF6), teknologiledelse og maskinteknik, Copenhagen School of Marine Engineering and Technology Management, 2017-2022. GPA 7,6/12.'),
    BUL('El- og maskinteknisk design, elteknik (EQF6), Tehran Technical University, jan. 1999 - dec. 2003.'),
    BUL('Elautoriseret maskinmester (LV/MV/HV), Sikkerhedsstyrelsen, maj 2023. PRINCE2-certificeret projektleder. Køleteknik og klimaanlæg (AMU), Mercantec, 2021.'),
    H1('KOMPETENCER, SPROG OG PRAKTISK'),
    BUL('Lean og forbedring i praksis: DMAIC, 5S, PDCA, VSM, A3, Kaizen, Standard Work, SMED, TPM og 5xHvorfor. Ikke certificeret.'),
    BUL('Kvalitet, miljø og arbejdsmiljø: GMP/FDA/EMA-krav i idriftsættelse, ISO 9001-baseret kvalitetsstyring og praktisk erfaring med ISO 14001 og ISO 45001.'),
    BUL('Værktøjer: Excel og Office i dagligdagen, Microsoft Project, SAP ERP, Python, SQL. Styring og automatik: CTS/BMS, KNX og SCADA.'),
    BUL('Sprog: dansk (modersmål), engelsk (professionelt), persisk/farsi (modersmål). Bopæl Måløv; Roskilde ligger kort fra Måløv. Kørekort B.'),
]

z = zipfile.ZipFile(TEMPLATE)
parts = {n: z.read(n) for n in z.namelist()}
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
