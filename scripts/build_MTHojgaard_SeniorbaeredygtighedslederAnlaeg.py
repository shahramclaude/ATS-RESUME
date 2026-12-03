# -*- coding: utf-8 -*-
"""Bygger MT Højgaard Seniorbæredygtighedsleder til anlæg og infrastruktur (DA): følgebrev (1 side)
+ sideskift + CV (2 sider) med kravmatrix i én DOCX.

Stil: register Entreprenør, åbningsgreb C (stedet først), struktur Problemkatalog
(se master/STILREGISTER.md #479). Kulturudtryk: jd/MTHojgaard_SeniorbaeredygtighedslederAnlaeg_kultur.txt.
Fakta: master/MASTER_RESUME_SHAHRAM_AJLOO.md og profil.md. LCA og CSRD er IKKE dokumenteret og må ikke påstås.
ARJ: datoer som i tidligere version (dec. 2003 - mar. 2010); varighed og titel er parkeret, derfor nævnes ingen år-tal.
"""
import re
import zipfile
from xml.sax.saxutils import escape

TEMPLATE = 'output/Shahram_Ajloo_MTHojgaard_OmraadechefKMAOgBaeredygtighed_v4.docx'
OUT = 'output/Shahram_Ajloo_MTHojgaard_SeniorbaeredygtighedslederAnlaeg.docx'
KRAV = [l.strip() for l in open('jd/MTHojgaard_SeniorbaeredygtighedslederAnlaeg_krav.txt', encoding='utf-8') if l.strip()]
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


# ---------------- FØLGEBREV (opgaven først; åbning C = stedet først; struktur = problemkatalog) ----------------
cover_paras = [
    "I Søborg ligger tilbudsgrundlaget, og ude på anlægget ligger konsekvensen. Som et udførende kompetencecenter skal rollen \"Tag styring på projekternes bæredygtighedsleverancer\" og hjælpe med at realisere bæredygtighedsambitionerne på fremtidens banebrydende anlægsprojekter. Det afgøres i tilbuddet og i projekteringen, ikke ved aflevering.",
    "Tre ting går typisk galt, når bæredygtighed skal ind i et anlægsprojekt. Hver har en løsning, der kan startes allerede i tilbudsfasen.",
    "**Kravene kommer for sent.** Når bæredygtighed først ses efter tilbuddet, er beton, jord og stål allerede prissat. Løsningen er en screening i tilbudsfasen, bygget på mængderne i udbuddet, så man kan udfordre de konventionelle løsninger i tidligt samarbejde med bygherrer, før materialevalgene låses.",
    "**Dokumentationen ligger spredt.** Krav til affald, materialer og produktdokumentation ender i forskellige mapper uden ejer. Løsningen er ét register fra kontrakt til aflevering, med en navngiven ejer pr. krav og en fast ugentlig gennemgang med pladsledelsen.",
    "**Beregningerne skal kunne forsvares.** LCA-tal uden sporbare mængder og leverandørdata skaber tvivl hos bygherren. LCA-beregningen bør laves af specialister med InfraLCA- eller Carbon Baseline-erfaring. Der er ingen dokumenteret LCA-erfaring på anlæg eller infrastruktur i min baggrund, og det bør stå klart fra start. Bidraget kan være datagrundlaget, antagelserne og koblingen til tilbud og plads.",
    "**Certificeringen kræver en DGNB-certificeringsleder.** Opslaget gør den rolle til en del af stillingen på projekterne, og den autorisation mangler i min baggrund. Auditerfaringen kommer fra ISO-systemer, ikke fra DGNB.",
    "I jeres ord skal bæredygtighed og entreprenørfaglighed til at gå hånd i hånd, og det rammer rollens kerne. \"Hos os står projekterne øverst\", skriver I, og \"Silotankegang, hvor enhver kun har fokus på eget område, er ikke vejen frem hos os\". De første tre måneder bør derfor gå til at gennemgå de igangværende tilbud og projekter sammen med projektlederne, vælge to pilotprojekter med klare krav og etablere ét fælles register og en tilbudscheckliste. Som I også skriver: \"vores vigtigste mål er at skabe gode projekter, og det gør vi som én samlet virksomhed\". \"Derfor vil du opleve, at vi ikke har sektioner med egne mål eller pengekasser\", og et fælles register med én ejer pr. krav er den praktiske konsekvens.",
    "Den praktiske erfaring ligger i projekt- og entrepriseledelse. Novo Nordisk gav 37 samtidige CAPEX-projekter (DKK 2–10 mio. pr. stk.) med månedsrapportering til ledelse og bygherre i 2022–2024, og Ventek-Air 11 anlægsprojekter fra specifikation til formel aflevering i 2022. Et PDCA-energiprogram gav 40 % reduktion af energiomkostninger. Energi og forsyning kommer fra kommunalt ejet Biofos (2017–2022); tunneler og vandanlæg er et område, der skal opbygges. Det er ikke erfaring som bæredygtighedsleder.",
    "Hvilket projekt i jeres pipeline ville I vælge som første pilot?",
]
cover = [NAME(), GREY('MT Højgaard Danmark, Søborg'), TITLE('Ansøgning: Seniorbæredygtighedsleder til anlæg og infrastruktur'),
         P('Kære Aleksander Probst Otovic,')]
cover += [P(t) for t in cover_paras[:-1]]
cover += [P(cover_paras[-1], after=105), P('Med venlig hilsen', after=105),
          '<w:p><w:pPr><w:spacing w:before="0" w:after="60" w:line="265" w:lineRule="auto"/></w:pPr>'
          '<w:r><w:rPr><w:b/><w:color w:val="0F2942"/></w:rPr><w:t xml:space="preserve">Shahram Ajloo</w:t></w:r></w:p>']
cover_text = ' '.join(cover_paras)

# ---------------- KRAVMATRIX: én dokumentationsrække pr. krav, samme rækkefølge ----------------
EVID = [
    "Bachelor-niveau (EQF6): B.Tech, teknologiledelse og maskinteknik, 2017-2022; el- og maskinteknisk design, 1999-2003. Elautoriseret maskinmester (LV/MV/HV), 2023.",
    "Delvist. Projekt-, drifts- og entreprisearbejde siden 2017, ca. 9 år. Bæredygtighedsspecifik erfaring er kortere: energiprogram hos Novo Nordisk (2022-2024), ISO 14001 og ISO 45001 i praksis.",
    "DGNB-autorisation mangler, og der er ingen DGNB-certificeringsledererfaring. Nærmeste erfaring er audit af projekter og processer i ISO 9001-baserede systemer, ikke DGNB.",
    "Ikke dokumenteret: ingen LCA-beregninger på anlæg eller infrastruktur og ingen InfraLCA- eller Carbon Baseline-erfaring. Beregningen skal laves sammen med LCA-specialister.",
    "Belæg: ELOHVAC (2023-2026) på skiftende byggepladser med entreprise, akkord og opmåling; Ventek-Air (2022) med 11 anlægsprojekter og 14 medarbejdere; Novo Nordisk (2022-2024) med 37 CAPEX-projekter.",
    "Delvist. Titlen bæredygtighedsleder er ikke brugt endnu. Hos Novo Nordisk gav et PDCA-program 40 % reduktion af energiomkostninger, og A3 og 5xHvorfor bruges i fejlfinding.",
    "Delvist. Projektledelse fra tidlig involvering til aflevering: 37 CAPEX-projekter (Novo Nordisk) og 11 projekter fra specifikation til formel aflevering (Ventek-Air). Sustainability-lederrollen er ikke besat.",
    "Rollen som DGNB-certificeringsleder på projekter er ikke dokumenteret. Nærmeste grundlag er dokumentation af krav på byggeplads og afleveringspakker (Ventek-Air).",
    "Delvist. Afleveringspakker og sikkerhedsdokumentation (Ventek-Air); nul kritiske afvigelser ved aflevering (Novo Nordisk). Bæredygtighedskrav er ikke dokumenteret.",
    "Tilbud og beregning hos ELOHVAC (2023-2026), udbud og tilbud hos Ventek-Air (2022), AI-værktøjer med over 40 % produktivitetsløft. Bæredygtighed i tilbud er ikke dokumenteret endnu.",
    "Egne Python- og SQL-værktøjer, KPI-dashboards og AI-værktøjer til tilbud, tidsplaner og KS-tjeklister (ELOHVAC, Data Power). ISO 14001- og ISO 45001-praksis.",
    "Delvist. PDCA-program hos Novo Nordisk med 40 % lavere energiomkostninger. Klima- og miljøstrategi er ikke ejet endnu; ingen CSRD-erfaring.",
    "Delvist. Ansvar for at udvikle en afdeling som CTO for AI-afdelingen (4-10 personer, Data Power 2024-). Ingen klima- og miljøafdeling eller -strategi er udviklet endnu.",
    "Delvist. 1:1, MUS og oplæring af lærlinge (ELOHVAC); månedsrapportering til ledelse og bygherre (Novo Nordisk). Pressearbejde og strategisk kommunikation er ikke erfaret.",
    "Delvist. 25 specialister i tværfaglig ledelse (Novo Nordisk) og 5 elektrikere og 3 lærlinge (ELOHVAC). Faglig udvikling af et sustainability-team er endnu ikke erfaret.",
    "Delvist. Samarbejde på tværs af el, ventilation, procesanlæg og energi (ELOHVAC, Novo Nordisk). Energi og forsyning fra kommunalt ejet Biofos (2017-2022). Tunneler og vandbygning mangler.",
    "Formidling: månedsrapportering til ledelse og bygherre (Novo Nordisk, 37 projekter) og daglige tavlemøder (Ventek-Air, 14 medarbejdere). Intern formidling, ikke ekstern kommunikation.",
    "Byggeplads og kontor: ELOHVAC, Ventek-Air og Biofos på byggeplads; Data Power (2024-) på kontor. 37 CAPEX-projekter samtidig (Novo Nordisk) og P&L hos ELOHVAC (2023-2026).",
    "Delvist. Lærer nyt: PRINCE2, AI-værktøjer i Python og Claude API, Lean-metoder i praksis (DMAIC, 5S, PDCA, A3). Certificering i LCA eller CSRD mangler endnu.",
    "Projekterne står øverst i praksis: nul kritiske afvigelser ved aflevering (Novo Nordisk) og serviceaftaler uden kritiske afvigelser (ELOHVAC). Matrixledelse med én fælles plan (2024-).",
]
assert len(EVID) == 20
for i, e in enumerate(EVID, 1):
    assert len(e) >= 110, (i, len(e))

# ---------------- CV ----------------
cv = [
    NAME(),
    '<w:p><w:pPr><w:spacing w:before="0" w:after="20" w:line="265" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="1F4E79"/><w:sz w:val="21"/><w:szCs w:val="21"/></w:rPr><w:t xml:space="preserve">Seniorbæredygtighedsleder, anlæg og infrastruktur | Elautoriseret maskinmester (LV/MV/HV)</w:t></w:r></w:p>',
    '<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="6" w:space="4" w:color="0F2942"/></w:pBdr><w:spacing w:before="0" w:after="120" w:line="265" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:color w:val="4B5563"/><w:sz w:val="19"/><w:szCs w:val="19"/></w:rPr><w:t xml:space="preserve">+45 93 99 95 14 | ajlooshahram@gmail.com | Måløv | linkedin.com/in/shahramajloo</w:t></w:r></w:p>',
    H1('PROFIL'),
    P("Projekt- og entrepriseleder med ca. 9 års erfaring fra el-, ventilations- og anlægsprojekter, drift og byggeplads. Har arbejdet med ISO 14001 og ISO 45001 i praksis og bygget egne værktøjer til tilbud, tidsplaner og KPI'er. LCA og CSRD er ikke erfaret, og titlen bæredygtighedsleder er ikke brugt endnu; det står markeret i kravmatrixen.", after=95),
    H1('KRAVMATRIX'),
    matrix(list(zip(KRAV, EVID))),
    H1('ERHVERVSERFARING'),
    ROLE('Data Power Consultant ApS, København: CTO for AI-afdelingen og elautoriseret maskinmester'),
    META('2024 - nu'),
    BUL('Leder AI-afdelingen (4-10 personer) og bygger kundeløsninger med LLM-API\'er og AI-agenter, fra proceskortlægning til produktionssat løsning.'),
    ROLE('ELOHVAC ApS, København: Ejer / teknisk direktør'),
    META('maj 2023 - nov. 2026 (lukket; el- og HVAC-aktiviteter fortsat i Data Power fra nov. 2026)'),
    BUL('El-tekniske opgaver for erhvervskunder: tavler, styring, fejlfinding og forebyggende vedligehold på el-, ventilations- og klimaanlæg, fra akutte udkald til afleveret anlæg.'),
    BUL('Entreprise- og projektstyring med fuldt P&L: tilbud og beregning, planlægning, underentreprenører, KS og afleveringsdokumentation. Akkord og opmåling. Serviceaftaler uden kritiske afvigelser.'),
    BUL('Ledelse af 5 elektrikere og 3 lærlinge. AI-værktøjer til tilbudsberegning, tidsplaner og KPI-dashboards med over 40 % produktivitetsløft.'),
    ROLE('Novo Nordisk A/S, Kalundborg / Bagsværd: Senior idriftsættelsesingeniør / projektleder, elsystem'),
    META('nov. 2022 - jul. 2024'),
    BUL('37 samtidige anlægs- og CAPEX-projekter (DKK 2-10 mio. pr. stk.): fremdrift, økonomi, risici og ressourcer på tværs af engineering, indkøb og anlæg. Månedsrapportering til ledelse og bygherre.'),
    BUL('Tværfaglig ledelse af 25 specialister. FAT/SAT og IQ/OQ/PQ under GMP/FDA/EMA med nul kritiske afvigelser ved aflevering. PDCA-program med 40 % lavere energiomkostninger.'),
    ROLE('Ventek-Air, København: Projekt- og værkstedsleder'),
    META('jan. 2022 - nov. 2022'),
    BUL('11 samtidige anlægsprojekter (DKK 2-10 mio.) fra specifikation til formel aflevering. Daglig ledelse af 14-mands team, tavlemøder og flaskehalsanalyser.'),
    BUL('Udbud og tilbud, underentreprenører, aftalegrundlag, sikkerhedsdokumentation og afleveringspakker.'),
    ROLE('Biofos (Lynetten), København: Vedligeholdelses- og driftsleder / værkstedstekniker'),
    META('aug. 2017 - jan. 2022'),
    BUL('Kommunalt ejet forsyning: samarbejde med offentlige ejere. 24/7 kritisk el- og mekanisk drift (pumper, HVAC, højspændingstavler, SCADA) med LOTO, risikovurdering og APV.'),
    ROLE('ARJ Engineering, Teheran: Produktions- og reparationsteamleder'),
    META('dec. 2003 - mar. 2010'),
    BUL('Ledelse af reparations- og produktionsteamet med 12 teknikere, montører og ingeniører: vagtplanlægning, materialestyring og målstyring.'),
    BUL('Oversigt over balancering, lejeskift, isolationsmåling og viklingstjek, med rodårsagsanalyse. Koordinering af vækst og opskalering af produktionen.'),
    H1('UDDANNELSE OG CERTIFICERINGER'),
    BUL('B.Tech (EQF6), teknologiledelse og maskinteknik, Copenhagen School of Marine Engineering and Technology Management, 2017-2022. GPA 7,6/12.'),
    BUL('El- og maskinteknisk design, elteknik (EQF6), Tehran Technical University, jan. 1999 - dec. 2003.'),
    BUL('Elautoriseret maskinmester (LV/MV/HV), Sikkerhedsstyrelsen, maj 2023. PRINCE2-certificeret projektleder.'),
    H1('KOMPETENCER, SPROG OG PRAKTISK'),
    BUL('Miljø og arbejdsmiljø i praksis: ISO 14001, ISO 45001 og ISO 9001-baserede processer. HAZID, FMEA, HAZOP og FTA i praktisk brug. LCA og CSRD er ikke erfaret.'),
    BUL('Anlæg og byggeplads: entreprise, akkord og opmåling, underentreprenører, AB 18. MV/HV-stationer, udendørs belysning, fundamenter og stålkonstruktioner i el- og anlægsprojekter. Drift og vedligehold af datacenter-infrastruktur: UPS, strøm, køling, nødstrøm og overvågning. Kedler, damp, køletårne og CTS/BMS (praktisk).'),
    BUL('Værktøjer: SAP ERP (siden 2017), Microsoft Project, Excel og Power Query, Python, SQL, Claude API, SCADA. Fjernvarme: interesse, ikke erfaring.'),
    BUL('Sprog: dansk (modersmål), engelsk (professionelt), persisk/farsi (modersmål). Bopæl Måløv, ca. 20 min. til Søborg. Kørekort B.'),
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
