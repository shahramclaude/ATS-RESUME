# -*- coding: utf-8 -*-
"""Bygger MT Højgaard Entrepriseleder til ventilation, UNICEF Campus 4, Nordhavn (DA):
følgebrev (1 side) + sideskift + CV (2 sider) med kravmatrix i én DOCX.

Stil: register Ingeniør-præcis, åbningsgreb E (tidsforskydningen), struktur Ordlisten
(se master/STILREGISTER.md #480). Kulturudtryk: jd/MTHojgaard_EntrepriselederVentilation_kultur.txt.
Fakta: master/MASTER_RESUME_SHAHRAM_AJLOO.md og profil.md.
Gab, som må stå ærligt: ingen ventilationsentreprise styret fra projektering til aflevering,
ingen VVS-installatøruddannelse, ingen indregulering eller føringsveje dokumenteret.
"""
import re
import zipfile
from xml.sax.saxutils import escape

TEMPLATE = 'output/Shahram_Ajloo_MTHojgaard_OmraadechefKMAOgBaeredygtighed_v4.docx'
OUT = 'output/Shahram_Ajloo_MTHojgaard_EntrepriselederVentilation.docx'
KRAV = [l.strip() for l in open('jd/MTHojgaard_EntrepriselederVentilation_krav.txt', encoding='utf-8') if l.strip()]
assert len(KRAV) == 18, len(KRAV)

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


# ---------------- FØLGEBREV (åbning E: tidsforskydningen; struktur: Ordlisten) ----------------
cover_paras = [
    "Ventilationen på et distributionscenter bliver som regel låst i projekteringen, længe før den første kanal monteres. På UNICEF Campus 4 i Nordhavn skal den passe til to fuldautomatiske højlagre, et lavlager, en administrationsbygning og de tekniske bygninger. Projektet bygges i totalentreprise, og det er den samlede løsning, der afgør, om anlægget kan bygges, driftes og serviceres.",
    "Fire ord i opslaget bærer opgaven. Her er, hvad de betyder i praksis på en byggeplads.",
    "**Bygbarhed.** Føringsvejen skal kunne monteres i den rækkefølge, teknikholdet har aftalt, uden at et andet fag står stille. Det er det første, der skal gennemgås i rådgiverens og leverandørens projektmateriale, før aftalerne låses.",
    "**Grænseflade.** Her møder ventilationskanalen el, CTS/BMS, brand og de bygningsmæssige arbejder. Grænseflader bliver ofte ikke ejet, fordi ingen har mandatet. En grænsefladeliste med navngiven ejer og dato, gennemgået på teknikholdsmøderne, løser det.",
    "**Mangelafhjælpning.** Det, der først bliver synligt, når anlægget kører, kommer ofte fra manglende dokumentation eller indregulering ved aflevering. Kontrolplaner og indreguleringsrapporter skal være klar, før entreprisen afleveres.",
    "**Adgang til service.** En føringsvej, der er let at montere og umulig at serviceere, koster driften i årevis. Adgang til filtre, spjæld og styringer skal være med i installationsrækkefølgen fra start.",
    "Entreprise- og projektledelse er dokumenteret hos ELOHVAC med fuldt P&L og underentreprenører, og hos Ventek-Air med 11 anlægsprojekter. Ventilation er dokumenteret som service og vedligehold og som ansvar i Data Power, men ikke som en ventilationsentreprise, der er styret fra projektering til aflevering. VVS-installatøruddannelsen mangler. Opslaget giver plads til at lære undervejs, men det gab skal lukkes først.",
    "Jeres ord, at „vi vægter det tværgående samarbejde højt“, og at „Det er din faglighed, der er vigtig. Ikke din titel.“, passer til en rolle, hvor teknikholdet ser den samlede løsning. De første tre måneder bør gå til at afklare grænseflader og føringsveje med el og CTS/BMS, før installationsrækkefølgen låses.",
    "Hvilken grænseflade vil I have afklaret først?",
]
cover = [NAME(), GREY('MT Højgaard Danmark, UNICEF Campus 4, Nordhavn'),
         TITLE('Ansøgning: Entrepriseleder til ventilation'),
         P('Kære Carina Dahl Philipsen,')]
cover += [P(t) for t in cover_paras[:-1]]
cover += [P(cover_paras[-1], after=105), P('Med venlig hilsen', after=105),
          '<w:p><w:pPr><w:spacing w:before="0" w:after="60" w:line="265" w:lineRule="auto"/></w:pPr>'
          '<w:r><w:rPr><w:b/><w:color w:val="0F2942"/></w:rPr><w:t xml:space="preserve">Shahram Ajloo</w:t></w:r></w:p>']
cover_text = ' '.join(cover_paras)

# ---------------- KRAVMATRIX (rækkefølge = KRAV) ----------------
EVID = [
    "Delvist. Hos ELOHVAC (2023-2026) styret entrepriser fra tilbud og planlægning til afleveringsdokumentation, med fuldt P&L. Ansvar for garanti og reklamationer er bekræftet, uden konkrete sager her. En ventilationsentreprise fra projektering til aflevering er ikke dokumenteret.",
    "Økonomi og fremdrift styret i tre roller: ELOHVAC med fuldt P&L, Ventek-Air (2022) med kapacitets- og fremdriftsstyring for et 14-mands team, og Novo Nordisk (2022-2024) med 37 CAPEX-projekter til DKK 2-10 mio. pr. stk.",
    "Indkøb og materialestyring i ELOHVAC (2023-2026); leverancer og aftalegrundlag i Ventek-Air (2022); FAT/SAT for leverancer under GMP/FDA/EMA i Novo Nordisk (2022-2024). Ventilationsleverandørens projektering er ikke dokumenteret.",
    "Delvist. Indeklimaberegninger og -rådgivning er bekræftet i alle kandidatens stillinger. Tilbudsberegning i ELOHVAC med AI-værktøjer gav over 40 % produktivitetsløft. En konkret bygbarhedsgennemgang af et ventilationsprojekt er ikke dokumenteret.",
    "Grænseflader til el er dokumenteret i ELOHVAC og i Data Power, som er ansvarlig for el-teknik og ventilation (2024-). CTS/BMS fra Siemens og Schneider og ABA/ABV i Novo Nordisk-anlæg. VVS-grænsefladen er HVAC-nær erfaring, ikke en VVS-autorisation.",
    "Delvist. Pladsforhold og installationsrækkefølge er koordineret på skiftende byggepladser i ELOHVAC (2023-2026) og med daglige tavlemøder i Ventek-Air (2022). Føringsveje for ventilation og adgang til service er ikke dokumenteret.",
    "FAT/SAT og IQ/OQ/PQ med nul kritiske afvigelser ved aflevering (Novo Nordisk), og afleveringspakker med sikkerhedsdokumentation (Ventek-Air). Kontrolplaner for ventilation og indregulering af anlæg er ikke dokumenteret.",
    "LOTO, risikovurdering og APV er brugt på Biofos og ved pladsopstart i ELOHVAC. HAZID, FMEA og HAZOP er i praktisk brug, og ISO 14001 og ISO 45001 er anvendt i praksis, men ikke formelt certificeret.",
    "Månedsrapportering til ledelse og bygherre i Novo Nordisk (37 projekter) og daglige tavlemøder med status i Ventek-Air (14 medarbejdere). Deltagelse i bygherremøder i en totalentreprise er ikke dokumenteret i samme form.",
    "Daglig ledelse af et 14-mands team i Ventek-Air (2022) og situationsbestemt ledelse på skiftende byggepladser i ELOHVAC (2023-2026). En ventilationsbyggeplads er ikke dokumenteret.",
    "Delvist. Ventilation indgår i ELOHVAC-service og vedligehold af el-, ventilations- og klimaanlæg (2023-2026) og i ansvaret for ventilation i Data Power (2024-). En ventilationsentreprise med egne installationer er ikke dokumenteret.",
    "Delvist. Entreprise- og projektledelse på tekniske installationer er dokumenteret i ELOHVAC (fuldt P&L), Ventek-Air (11 anlægsprojekter) og Novo Nordisk (37 CAPEX-projekter). Ventilation er ikke kernen i disse roller.",
    "Elautoriseret maskinmester (LV/MV/HV) med B.Tech i maskinteknik og teknologiledelse, Køleteknik og klimaanlæg (AMU, 2021), og HVAC-nær erfaring fra Biofos med pumper, HVAC og højspændingstavler. Den tekniske forståelse er bredere end ventilation alene.",
    "Afhængigheder mellem el, procesanlæg, energi og CTS/BMS er håndteret i ELOHVAC, Novo Nordisk og Biofos. Helhedsblikket er erfaret i Novo Nordisk-idriftsættelse af elsystemer, mens ventilation er den svagere flanke.",
    "Arbejde på byggeplads i ELOHVAC (2023-2026), Ventek-Air (2022) og Biofos (2017-2022), med akkordbreve, opmåling og tildeling af akkord til sjak i ELOHVAC.",
    "Underentreprenører i ELOHVAC og Ventek-Air, og månedsrapportering til ledelse og bygherre i Novo Nordisk (2022-2024).",
    "Ansvar for egen entreprise med fuldt P&L i ELOHVAC og ansvar for AI-afdelingen (4-10 personer) i Data Power. Tværfaglige udfordringer er mest erfaret i el og procesanlæg, og ventilation er endnu ikke erfaret på samme niveau.",
    "Elautoriseret maskinmester (LV/MV/HV, Sikkerhedsstyrelsen, 2023) og B.Tech i maskinteknik og teknologiledelse (2017-2022). En VVS-installatøruddannelse findes ikke, og det står her uden omsvøb.",
]
assert len(EVID) == 18
for i, e in enumerate(EVID, 1):
    assert len(e) >= 110, (i, len(e))

# ---------------- CV ----------------
cv = [
    NAME(),
    '<w:p><w:pPr><w:spacing w:before="0" w:after="20" w:line="265" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="1F4E79"/><w:sz w:val="21"/><w:szCs w:val="21"/></w:rPr><w:t xml:space="preserve">Entrepriseleder, ventilation og tekniske installationer | Elautoriseret maskinmester (LV/MV/HV)</w:t></w:r></w:p>',
    '<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="6" w:space="4" w:color="0F2942"/></w:pBdr><w:spacing w:before="0" w:after="120" w:line="265" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:color w:val="4B5563"/><w:sz w:val="19"/><w:szCs w:val="19"/></w:rPr><w:t xml:space="preserve">+45 93 99 95 14 | ajlooshahram@gmail.com | Måløv | linkedin.com/in/shahramajloo</w:t></w:r></w:p>',
    H1('PROFIL'),
    P("Entreprise- og projektleder med ca. 9 års erfaring fra el-, ventilations- og tekniske installationsprojekter, drift og byggeplads. Har styret entrepriser med fuldt P&L, underentreprenører og afleveringsdokumentation. Ventilation er dokumenteret som service, vedligehold og ansvar; ventilationsentreprise og VVS-installatøruddannelse er ikke dokumenteret.", after=95),
    H1('KRAVMATRIX'),
    matrix(list(zip(KRAV, EVID))),
    H1('ERHVERVSERFARING'),
    ROLE('Data Power Consultant ApS, København: CTO for AI-afdelingen og elautoriseret maskinmester (ansvarlig for el-teknik og ventilation)'),
    META('2024 - nu (fra nov. 2026 også de el-tekniske aktiviteter fra ELOHVAC)'),
    BUL('Leder AI-afdelingen (4-10 personer) og bygger kundeløsninger med LLM-API\'er og AI-agenter, fra proceskortlægning til produktionssat løsning.'),
    BUL('Matrixledelse med ELOHVAC og Data Power: én samlet plan, skriftlige prioriteringer og fortsat drift af ELOHVAC gennem perioden.'),
    ROLE('ELOHVAC ApS, København: Ejer / teknisk direktør / elautoriseret maskinmester'),
    META('maj 2023 - nov. 2026 (virksomheden lukket)'),
    BUL('El-tekniske opgaver for erhvervskunder: installation, tavler, styring, fejlfinding og forebyggende vedligehold på el-, ventilations- og klimaanlæg, fra akutte udkald til afleveret anlæg.'),
    BUL('Entreprise- og projektstyring med fuldt P&L: tilbud og beregning, planlægning, materialestyring, underentreprenører, KS og afleveringsdokumentation. Akkord og opmåling.'),
    BUL('Personaleledelse af 5 elektrikere og 3 lærlinge. Sikkerhed og kvalitet: LOTO, APV og risikovurdering ved pladsopstart; nul kritiske afvigelser i serviceaftalerne.'),
    ROLE('Novo Nordisk A/S, Kalundborg / Bagsværd: Senior idriftsættelsesingeniør / projektleder, elsystem'),
    META('nov. 2022 - jul. 2024'),
    BUL('37 samtidige anlægs- og CAPEX-projekter (DKK 2-10 mio. pr. stk.): fremdrift, økonomi, risici og ressourcer på tværs af engineering, indkøb og anlæg. Månedsrapportering til ledelse og bygherre.'),
    BUL('El-tekniske anlæg: tavler og styring, UPS, nød- og panikbelysning, ABA/ABV og PDS. FAT/SAT og IQ/OQ/PQ under GMP/FDA/EMA med nul kritiske afvigelser ved aflevering.'),
    BUL('40 % reduktion af energiomkostninger via PDCA-program; tværfaglig ledelse af 25 specialister.'),
    ROLE('Ventek-Air, København: Projekt- og værkstedsleder'),
    META('jan. 2022 - nov. 2022'),
    BUL('11 samtidige anlægsprojekter (DKK 2-10 mio.) fra specifikation til formel aflevering; daglig ledelse af 14-mands team, kapacitets- og fremdriftsstyring.'),
    BUL('Udbud og tilbud, underentreprenører, aftalegrundlag, sikkerhedsdokumentation og afleveringspakker. Daglige tavlemøder og flaskehalsanalyser.'),
    ROLE('Biofos (Lynetten), København: Vedligeholdelses- og driftsleder / værkstedstekniker'),
    META('aug. 2017 - jan. 2022'),
    BUL('Kommunalt ejet forsyning. Kritisk el- og mekanisk drift 24/7: pumper, HVAC, højspændingstavler og SCADA, med LOTO, risikovurdering og APV.'),
    ROLE('ARJ Engineering, Teheran: Produktions- og reparationsteamleder'),
    META('dec. 2003 - mar. 2010'),
    BUL('Ledelse af reparations- og produktionsteamet med 12 teknikere, montører og ingeniører: vagtplanlægning, materialestyring og målstyring.'),
    BUL('Oversigt over balancering, lejeskift, isolationsmåling og viklingstjek, med rodårsagsanalyse. Koordinering af vækst og opskalering af produktionen.'),
    H1('UDDANNELSE OG CERTIFICERINGER'),
    BUL('B.Tech (EQF6), teknologiledelse og maskinteknik, Copenhagen School of Marine Engineering and Technology Management, 2017-2022. GPA 7,6/12.'),
    BUL('El- og maskinteknisk design, elteknik (EQF6), Tehran Technical University, jan. 1999 - dec. 2003.'),
    BUL('Elautoriseret maskinmester (LV/MV/HV), Sikkerhedsstyrelsen, maj 2023. PRINCE2-certificeret projektleder. Køleteknik og klimaanlæg (AMU), Mercantec, 2021.'),
    H1('KOMPETENCER, SPROG OG PRAKTISK'),
    BUL('Ventilation og klima: el-, ventilations- og klimaanlæg i service og vedligehold; indeklimaberegninger og -rådgivning (bekræftet). Ingen VVS-installatøruddannelse.'),
    BUL('Styring og automatik: CTS/BMS fra Siemens og Schneider, KNX og SCADA. Tavler, UPS og datacenter-infrastruktur: UPS, strøm, køling, nødstrøm og overvågning.'),
    BUL('Anlæg og byggeplads: entreprise, akkord og opmåling, underentreprenører, AB 18, MV/HV-stationer, udendørs belysning, fundamenter og stålkonstruktioner.'),
    BUL('Miljø og arbejdsmiljø: ISO 14001 og ISO 45001 i praksis; HAZID, FMEA, HAZOP og FTA i praktisk brug. Værktøjer: SAP ERP, Microsoft Project, Excel, Python, SQL, Claude API.'),
    BUL('Sprog: dansk (modersmål), engelsk (professionelt), persisk/farsi (modersmål). Bopæl Måløv. Kørekort B.'),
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
