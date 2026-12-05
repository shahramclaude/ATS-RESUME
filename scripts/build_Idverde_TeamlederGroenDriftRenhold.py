# -*- coding: utf-8 -*-
"""Bygger idverde Drift A/S, Teamleder til grøn drift og renhold i København (DA):
følgebrev (1 side) + sideskift + CV (2 sider) med kravmatrix i én DOCX.

Stil: register Kundeservice/rekruttering, åbningsgreb F (konsekvensen), struktur Kunderejsen.
Kulturudtryk: jd/Idverde_TeamlederGroenDriftRenhold_kultur.txt.
Fakta: master/MASTER_RESUME_SHAHRAM_AJLOO.md og profil.md (kun bekræftede punkter).
Gab, som står åbent: U-ling / landskabsfaglig baggrund, grøn drift og renhold, prissætning
af grønne driftsydelser, egenkontrol af gartneres arbejde, kundens henvendelsesflow og
14-dages driftsmøder med kommunen.
"""
import re
import zipfile
from xml.sax.saxutils import escape

TEMPLATE = 'output/Shahram_Ajloo_MTHojgaard_OmraadechefKMAOgBaeredygtighed_v4.docx'
OUT = 'output/Shahram_Ajloo_Idverde_TeamlederGroenDriftRenhold.docx'
KRAV = [l.strip() for l in open('jd/Idverde_TeamlederGroenDriftRenhold_krav.txt', encoding='utf-8') if l.strip()]
assert len(KRAV) == 15, len(KRAV)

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


# ---------------- FØLGEBREV (åbning F: konsekvensen; struktur: Kunderejsen) ----------------
cover_paras = [
    "Når planen ændrer sig om morgenen, og gartnerne ikke har fået det at vide, ender opgaven på det forkerte areal. Kommunen ser fejlen først ved næste driftsmøde, og så er den dyr at rette. Det er den hverdag, teamlederrollen i København skal kunne styre.",
    "Din uge veksler mellem planlægning, kundedialog og opfølgning. Det betyder, at tre ting skal lykkes samtidig: dagens plan skal være rigtig, kontraktens krav skal være oversat til opgaver, og henvendelser fra kommunen skal have svar i tide.",
    "En fast morgenbriefing med dagens opgaver og en ændringslog, der går til Julia, gør planen synlig for alle, også når den skifter i løbet af dagen. Så bliver fordelingen af arbejdet ikke noget, der først afklares, når gartneren står på lokationen.",
    "Kontrakten med Københavns Kommune skal læses som et arbejdsdokument. En kravoversigt pr. område, hvor hvert punkt har en ansvarlig og en frist, gør det synligt, hvad der skal ud i dag, og hvad der kan vente til næste driftsmøde.",
    "Vi plejer og vedligeholder grønne områder og udearealer for blandt andre kommuner, virksomheder og boligforeninger. Ekstraopgaver skal prissættes, før de udføres, og egenkontrollen af samarbejdspartnernes arbejde skal ske, før kommunen ser resultatet. Det er to rutiner fra entreprise, hvor tilbud, akkord og KS er dagligdag.",
    "Jeg har ikke en uddannelse som urban landskabsingeniør, og jeg har ingen erfaring med grønne områder eller renhold. Det skal stå klart fra start. Det, jeg kan bringe, er ledelse af teams på 8, 12 og 14 medarbejdere, planlægning af kritisk drift og prissætning i entreprise.",
    "Du arbejder tæt sammen med Julia, som er produktionsleder og din nærmeste leder. Den faglige afstand til grøn drift er den største opgave i starten, og den lukker man bedst ved at være ude på lokationerne sammen med teamet fra første uge.",
    "Hos os lægger vi vægt på faglighed, sikkerhed og godt samarbejde. Du kan skabe overblik, når planen ændrer sig, og har lyst til at sætte dig ind i, hvordan aftalerne med kunden hænger sammen med arbejdet ude på lokationerne. Vi ønsker opstart hurtigst muligt.",
]
cover = [NAME(), GREY('idverde Drift A/S, København'),
         TITLE('Ansøgning: Teamleder til grøn drift og renhold i København'),
         P('Kære Julia Askaner,')]
cover += [P(t) for t in cover_paras[:-1]]
cover += [P(cover_paras[-1], after=105), P('Med venlig hilsen', after=105),
          '<w:p><w:pPr><w:spacing w:before="0" w:after="60" w:line="265" w:lineRule="auto"/></w:pPr>'
          '<w:r><w:rPr><w:b/><w:color w:val="0F2942"/></w:rPr><w:t xml:space="preserve">Shahram Ajloo</w:t></w:r></w:p>']
cover_text = ' '.join(cover_paras)

# ---------------- KRAVMATRIX (rækkefølge = KRAV) ----------------
EVID = [
    "Ikke dokumenteret: ingen uddannelse som urban landskabsingeniør og ingen landskabsfaglig baggrund. Min uddannelse er B.Tech i teknologiledelse og maskinteknik (2017-2022), teknisk design fra Tehran (1999-2003) og elautorisation som maskinmester (LV/MV/HV).",
    "Ingen erfaring med renhold eller pleje af grønne områder og udearealer. Erfaringen er fra teknisk drift af el-, ventilations- og kritiske anlæg (Biofos 2017-2022, ELOHVAC 2023-2026, Novo Nordisk 2022-2024). Planlægning og opfølgning kan overføres, men grøn drift er ikke dokumenteret.",
    "Ledelse af teams på 14 (Ventek-Air, 2022), 12 teknikere, montører og ingeniører (ARJ, 2003-2010) og 8 i ELOHVAC, som nu føres videre i Data Power (5 elektrikere og 3 lærlinge). Daglig planlægning, 1:1, MUS og arbejdsmiljøopfølgning.",
    "Daglige tavlemøder og flaskehalsanalyser (Ventek-Air, 2022) og vagtplanlægning med målstyring (ARJ). Ændringer i planen blev håndteret i 11 samtidige anlægsprojekter (Ventek-Air) og 37 samtidige anlægs- og CAPEX-projekter (Novo Nordisk).",
    "Struktureret opfølgning med KS-tjeklister, afleveringsdokumentation og målstyring (ELOHVAC, ARJ). Lean-metoderne 5S, Standard Work og PDCA blev brugt til at holde opfølgningen synlig på værksted og lager hos Biofos 2017-2022.",
    "Kontraktgrundlag og aftaler i entreprise: AB 18 og ABT 18, udbud og tilbud, aftalegrundlag og underentreprenører (Ventek-Air, ELOHVAC). Kommunale kontrakter er ikke dokumenteret, men samarbejde med en kommunejet forsyning er: Biofos 2017-2022.",
    "Kundedialog og henvendelser fra akutte udkald til afleveret anlæg (ELOHVAC, 2023-2026), månedsrapportering til ledelse og bygherre (Novo Nordisk) og kundeløsninger med opfølgning efter aflevering (Data Power). Et henvendelsesflow med svarfrister for en kommune er ikke dokumenteret.",
    "Tilbud og beregning, akkordbreve, opmåling og regulering af mer- og mindrearbejde (ELOHVAC). AI-assisteret tilbudsberegning med over 40 % produktivitetsløft. Prissætning af grønne driftsydelser er ikke dokumenteret.",
    "Delvist: underentreprenører i ELOHVAC (2023-2026) og Ventek-Air (2022) er fulgt op med KS og afleveringsdokumentation før aflevering. Egenkontrol af grønne driftsydelser, herunder af gartneres udførte opgaver, er ikke dokumenteret.",
    "Fysisk til stede på byggepladser og lokationer med situationsbestemt ledelse (ELOHVAC). Driftsmøder med en kunde hver 14. dag er ikke dokumenteret i den form. Samarbejde med en kommunejet ejer er dokumenteret fra Biofos 2017-2022.",
    "Tavlemøder med teamet (Ventek-Air 2022 og ELOHVAC 2023-2026), hvor dagens opgaver og ændringer blev gennemgået. Besked til gartnerteams er ikke dokumenteret, da der ikke er erfaring med grønne driftsteams.",
    "Dansk er modersmål, persisk er modersmål, og engelsk er på professionelt niveau. Kommunikation til ledelse og bygherre i månedlig rapportering (Novo Nordisk, 2022-2024) og klar kommunikation i tavlemøder og projektmøder.",
    "Den dokumenterede form er 1:1 og MUS i personaleledelsen (ELOHVAC) og forbedringsarbejde med PDCA, der gav 40 % lavere energiomkostninger (Novo Nordisk). Holdning og nysgerrighed er ikke et dokumentationspunkt i sig selv.",
    "Excel og Office i dagligdagen, SAP som daglig bruger siden 2017 til materialer, priser og kalkulation, Microsoft Project til planlægning og CMMS i vedligeholdelsesarbejdet. Python og AI-værktøjer til tilbud og KS-tjeklister (Data Power). Kunde-systemer til grøn drift er ikke dokumenteret.",
    "Kørekort B (manuelt gear) er bekræftet af kandidaten. Bopæl i Måløv (Ballerup Kommune) giver kørsel til København og Sjælland, og kørsel til lokationer er en del af hverdagen i entreprise.",
]
assert len(EVID) == 15, len(EVID)
for i, e in enumerate(EVID, 1):
    assert len(e) >= 110, (i, len(e))

# ---------------- CV ----------------
cv = [
    NAME(),
    '<w:p><w:pPr><w:spacing w:before="0" w:after="20" w:line="265" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="1F4E79"/><w:sz w:val="21"/><w:szCs w:val="21"/></w:rPr><w:t xml:space="preserve">Teamleder, drift og planlægning | Elautoriseret maskinmester (LV/MV/HV)</w:t></w:r></w:p>',
    '<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="6" w:space="4" w:color="0F2942"/></w:pBdr><w:spacing w:before="0" w:after="120" w:line="265" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:color w:val="4B5563"/><w:sz w:val="19"/><w:szCs w:val="19"/></w:rPr><w:t xml:space="preserve">+45 93 99 95 14 | ajlooshahram@gmail.com | Måløv | linkedin.com/in/shahramajloo</w:t></w:r></w:p>',
    H1('PROFIL'),
    P("Teknisk leder med erfaring i daglig planlægning og koordinering, ledelse af teams på 8, 12 og 14 medarbejdere, kundedialog og prissætning i entreprise. Har arbejdet i kritisk drift med akut fejlfinding og 24/7-skifteholdsdrift. Ingen uddannelse eller erfaring med grønne områder og renhold; det står åbent i kravmatrixen.", after=95),
    H1('KRAVMATRIX'),
    matrix(list(zip(KRAV, EVID))),
    H1('ERHVERVSERFARING'),
    ROLE('Data Power Consultant ApS, København: CTO for AI-afdelingen og elautoriseret maskinmester (ansvarlig for el-teknik og ventilation)'),
    META('2024 - nu (fra nov. 2026 også de el-tekniske aktiviteter fra ELOHVAC)'),
    BUL('Leder AI-afdelingen (4-10 personer). El-teknik og ventilation er ansvarsområder i samme rolle, med entreprise- og projektstyring med fuldt P&L-ansvar.'),
    BUL('Personaleledelse af 5 elektrikere og 3 lærlinge: daglig planlægning, 1:1 og MUS, arbejdsmiljøopfølgning. Akkord og opmåling.'),
    ROLE('ELOHVAC ApS, København: Ejer / teknisk direktør / elautoriseret maskinmester'),
    META('maj 2023 - nov. 2026 (virksomheden lukket)'),
    BUL('El-tekniske opgaver for erhvervskunder: tavler, styring, fejlfinding og forebyggende vedligehold, fra akutte udkald til afleveret anlæg. Situationsbestemt ledelse på skiftende byggepladser.'),
    BUL('Tilbud og beregning, planlægning, materialestyring, underentreprenører, KS og afleveringsdokumentation. Akkordbreve, opmåling og regulering af mer- og mindrearbejde.'),
    ROLE('Novo Nordisk A/S, Kalundborg / Bagsværd: Senior idriftsættelsesingeniør / projektleder, elsystem'),
    META('nov. 2022 - jul. 2024'),
    BUL('37 samtidige anlægs- og CAPEX-projekter (DKK 2-10 mio. pr. stk.): fremdrift, økonomi, risici og ressourcer på tværs af engineering, indkøb og anlæg. Månedsrapportering til ledelse og bygherre.'),
    BUL('Tværfaglig ledelse af 25 specialister. FAT/SAT og IQ/OQ/PQ under GMP/FDA/EMA med nul kritiske afvigelser ved aflevering. PDCA-program med 40 % lavere energiomkostninger.'),
    ROLE('Ventek-Air, København: Projekt- og værkstedsleder'),
    META('jan. 2022 - nov. 2022'),
    BUL('11 samtidige anlægsprojekter (DKK 2-10 mio.) fra specifikation til formel aflevering. Daglig ledelse af et 14-mands team, kapacitets- og fremdriftsstyring.'),
    BUL('Udbud og tilbud, underentreprenører, aftalegrundlag, sikkerhedsdokumentation og afleveringspakker. Daglige tavlemøder og flaskehalsanalyser.'),
    ROLE('Biofos (Lynetten), København: Vedligeholdelses- og driftsleder / værkstedstekniker'),
    META('aug. 2017 - jan. 2022'),
    BUL('Kritisk el- og mekanisk drift: pumper, HVAC, højspændingstavler, SCADA. Forebyggende vedligehold og akut fejlfinding 24/7. Samarbejde med kommunejet forsyning.'),
    BUL('Skifteholdsdrift med LOTO, risikovurdering, APV og nærved-hændelser. 5S, Standard Work og PDCA på værksted og lager, med reservedelsflow og lagerstyring.'),
    ROLE('ARJ Engineering, Teheran: Produktions- og reparationsteamleder'),
    META('dec. 2003 - mar. 2010'),
    BUL('Ledelse af reparations- og produktionsteamet med 12 teknikere, montører og ingeniører i maskinværksted: vagtplanlægning, materialestyring og målstyring.'),
    BUL('Fejldiagnose og reparation af industrielle el- og mekaniske anlæg, rodårsagsanalyse og korrigerende handlinger.'),
    H1('UDDANNELSE OG CERTIFICERINGER'),
    BUL('B.Tech (EQF6), teknologiledelse og maskinteknik, Copenhagen School of Marine Engineering and Technology Management, 2017-2022. GPA 7,6/12.'),
    BUL('El- og maskinteknisk design, elteknik (EQF6), Tehran Technical University, jan. 1999 - dec. 2003.'),
    BUL('Elautoriseret maskinmester (LV/MV/HV), Sikkerhedsstyrelsen, maj 2023. PRINCE2-certificeret projektleder. Køleteknik og klimaanlæg (AMU), Mercantec, 2021.'),
    H1('KOMPETENCER, SPROG OG PRAKTISK'),
    BUL('Planlægning og opfølgning: tavlemøder, vagtplanlægning, målstyring, KS-tjeklister og Microsoft Project. Lean og forbedring i praksis: 5S, Standard Work, PDCA og A3.'),
    BUL('Værktøjer: SAP (daglig bruger siden 2017 til materialer, priser og kalkulation), Excel, CMMS, Python og AI-værktøjer til tilbud. Digitale værktøjer til planlægning og opfølgning i daglig brug.'),
    BUL('Grøn drift og renhold: ingen dokumenteret erfaring. Urban landskabsingeniør: ikke uddannet.'),
    BUL('Sprog: dansk (modersmål), engelsk (professionelt), persisk/farsi (modersmål). Bopæl Måløv (Ballerup Kommune). Kørekort B (manuelt gear).'),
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
