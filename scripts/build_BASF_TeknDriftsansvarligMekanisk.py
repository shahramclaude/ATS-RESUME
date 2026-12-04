# -*- coding: utf-8 -*-
"""Bygger BASF A/S, Teknisk Driftsansvarlig, Mekanisk Vedligehold, Ballerup (DA, Job ID 147359):
følgebrev (1 side) + sideskift + CV (2 sider) med kravmatrix i én DOCX.

Stil: register Mekanisk vedligehold, åbningsgreb B (negation: "X er ikke Y, det er Z"),
struktur Nedbrudsvagten. Kulturudtryk: jd/BASF_TeknDriftsansvarligMekanisk_kultur.txt.
Fakta: master/MASTER_RESUME_SHAHRAM_AJLOO.md og profil.md (kun bekræftede punkter).
Gab, som står ærligt: trykluft, PED, SAP PM, SAP MM som superbruger, kedelpassercertifikat,
gasautorisation B-4, personaleansvar i denne rolle.
"""
import re
import zipfile
from xml.sax.saxutils import escape

TEMPLATE = 'output/Shahram_Ajloo_MTHojgaard_OmraadechefKMAOgBaeredygtighed_v4.docx'
OUT = 'output/Shahram_Ajloo_BASF_TeknDriftsansvarligMekanisk.docx'
KRAV = [l.strip() for l in open('jd/BASF_TeknDriftsansvarligMekanisk_krav.txt', encoding='utf-8') if l.strip()]
assert len(KRAV) == 23, len(KRAV)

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
    "Opslaget siger: „Vær med til at sikre driften hos BASF i Ballerup.“ I praksis afgøres det, når en dampkedel stopper en tirsdag formiddag. Så bliver driften ikke reddet af planen i systemet, men af den, der ved, hvilken reservedel der ligger på hylden, hvilken arbejdstilladelse der skal laves, og hvem der skal ringes til.",
    "Stillingen samler fire opgaver, der tit trækker i hver sin retning: nedbrud, planlagt vedligehold, reservedele og tilladelser. Opslaget beskriver rollen med disse ord: „Du bliver bindeleddet mellem vedligehold, produktion og andre centrale funktioner“, og „Rollen indebærer ikke personaleansvar, men du får et betydeligt fagligt ansvar“. Derfor ville jeg arbejde i den rækkefølge, der er nedenfor.",
    "**Nedbrud og planlagt vedligehold konkurrerer om de samme folk og de samme driftsvinduer.** Én fast ugentlig prioriteringsrunde med produktion, hvor hvert anlæg har en kritikalitet, og hvor planlagt arbejde kun flyttes, når nedbrudsrisikoen er vurderet, gør det muligt at vælge bevidst.",
    "**Store vedligeholdelsesprojekter står og falder med arbejdstilladelser, LOTO og ressourcer.** Med en tilladelseskalender for hvert større projekt, koblet til bemanding og reservedele, bliver tilladelsen ikke det, der stopper arbejdet på dagen.",
    "**Dampkedler, trykluft og vandbehandling har få leverandører og lange leveringstider.** Med en kritikalitetsliste over reservedele og en fast kontakt hos hver servicepartner er lagerbeholdning og aftaler kendt, før noget går i stå.",
    "**Audits og GMP-kontrol kræver dokumentation, der kan findes med det samme.** Dokumentation, der følger arbejdsordren i vedligeholdelsessystemet, gør compliance til en del af arbejdet frem for et efterarbejde.",
    "Biofos gav døgnkørt kritisk drift med permit-to-work, LOTO og APV, og Novo Nordisk gav GMP-idriftsættelse med nul kritiske afvigelser ved aflevering. SAP PM, SAP MM som superbruger, PED og trykluft er ikke dokumenteret, og det står ærligt i kravmatrixen.",
    "Opslaget kalder rollen „En nøglefunktion med stor faglig indflydelse“, og det er her prioriteringen skal afgøres. Det lover også: „Hos BASF får du mere end et job.“ Hvilken af de fire opgaver fylder mest i dag: nedbrud, planlagt vedligehold, reservedele eller tilladelser?",
]
cover = [NAME(), GREY('BASF A/S, Ballerup'),
         TITLE('Ansøgning: Teknisk Driftsansvarlig, Mekanisk Vedligehold (Job ID 147359)'),
         P('Kære BASF-team,')]
cover += [P(t) for t in cover_paras[:-1]]
cover += [P(cover_paras[-1], after=105), P('Med venlig hilsen', after=105),
          '<w:p><w:pPr><w:spacing w:before="0" w:after="60" w:line="265" w:lineRule="auto"/></w:pPr>'
          '<w:r><w:rPr><w:b/><w:color w:val="0F2942"/></w:rPr><w:t xml:space="preserve">Shahram Ajloo</w:t></w:r></w:p>']
cover_text = ' '.join(cover_paras)

# ---------------- KRAVMATRIX (rækkefølge = KRAV) ----------------
EVID = [
    "B.Tech i teknologiledelse og maskinteknik (Copenhagen School of Marine Engineering and Technology Management, 2017-2022). Mekanisk værksted hos ARJ Engineering (2003-2010) med reparation og klargøring af industrielt udstyr.",
    "Biofos (2017-2022): vedligeholdelses- og driftsleder med forebyggende vedligehold og akut fejlfinding på kritisk el- og mekanisk drift (pumper, HVAC, højspændingstavler, SCADA). ARJ: produktionsteamleder i maskinværksted.",
    "Daglige tavlemøder og flaskehalsanalyser (Ventek-Air, 2022) og vagtplanlægning og målstyring (ARJ, 12 teknikere, montører og ingeniører). Planlægning af fremdrift og materiale i ELOHVAC (2023-2026).",
    "Månedsrapportering til ledelse og bygherre (Novo Nordisk, 2022-2024), hvor fremdrift, økonomi, risici og ressourcer blev styret på tværs af engineering, indkøb og anlæg. Tavlemøder med teamet i Ventek-Air.",
    "Delvist: teams med personaleansvar er dokumenteret (ARJ 12, ELOHVAC 8, Ventek-Air 14). En stilling uden personaleansvar er ikke dokumenteret. Prioritering har været styret gennem tavlemøder og planlægning.",
    "GMP/FDA/EMA-krav i Novo Nordisk: FAT/SAT og IQ/OQ/PQ med nul kritiske afvigelser ved aflevering. PED er ikke dokumenteret, og GMP er dokumenteret i et anlægsmiljø.",
    "Delvist: SAP er brugt dagligt siden 2017 til materialer, priser og kalkulation. Stamdataoprettelse er ikke udført. SAP PM og SAP MM som superbruger er ikke dokumenteret.",
    "Dansk er modersmål. Engelsk er på professionelt niveau, og persisk er modersmål. Det dækker kravet om dansk og engelsk på professionelt niveau i en dansk produktionsvirksomhed.",
    "Forsyningsanlæg og praktisk kedelarbejde (Biofos, kommunejet forsyning). Vandbehandling som 24/7 spildevandsdrift i 4,5 år (Biofos/Lynetten), og kedler og damp, køletårne og RO-vandbehandling i Black Utility-området. Trykluft, kvælstof og svejsning er ikke dokumenteret.",
    "Tavlemøder og flaskehalsanalyser (Ventek-Air) og vagtplanlægning (ARJ) er den dokumenterede metode til prioritering. Produktionsplaner for en produktionslinje er ikke dokumenteret.",
    "Fejldiagnose og rodårsagsanalyse med korrigerende handlinger er dokumenteret i ARJ. I Biofos var akut fejlfinding 24/7 en fast del af driften, sammen med nærved-hændelser i sikkerhedsarbejdet.",
    "Akut fejlfinding og forebyggende vedligehold i kritisk 24/7-drift (Biofos 2017-2022). Der er ikke dokumenteret en nedbrudsprocedure for dampkedler i stillingen.",
    "Permit-to-work, LOTO og APV er en fast kernekompetence fra Biofos 2017-2022. Større projekter med ressourceplanlægning og fremdrift er dokumenteret i Ventek-Air (11 projekter) og Novo Nordisk (37 CAPEX-projekter).",
    "Afleveringspakker, sikkerhedsdokumentation og FAT/SAT-dokumentation (Ventek-Air og Novo Nordisk) og ISO 9001-baseret kvalitetsstyring i praksis. CMMS er dokumenteret som værktøj i vedligeholdelsesarbejdet.",
    "Reservedelsflow og lagerstyring (Biofos 2017-2022) og materialestyring i ARJ og ELOHVAC. Indkøb af reservedele til kritiske dampkedel- og trykluftsanlæg er ikke dokumenteret.",
    "Underentreprenører i ELOHVAC (2023-2026) og Ventek-Air (2022). Koordinering af eksterne servicepartnere er dokumenteret i fremdrifts- og afleveringsarbejde, ikke i et fast serviceaftale-setup.",
    "5S, Standard Work og PDCA på værksted og lager (Biofos), PDCA-program med 40 % lavere energiomkostninger (Novo Nordisk) og standardiserede arbejdsgange med løft i leveringsevne (Ventek-Air).",
    "ISO 9001-baserede audits i praksis, GMP/FDA/EMA-krav i idriftsættelse (Novo Nordisk) og elautorisation LV/MV/HV fra Sikkerhedsstyrelsen (maj 2023) som myndighedskrav i el-arbejde.",
    "Ledelse af PLC-styrede anlæg er bekræftet uden angivet arbejdsgiver. SCADA er dokumenteret i Biofos. PLC-programmering er ikke dokumenteret, og det er et åbent gab, der skal afklares.",
    "Praktisk kedelarbejde i Biofos (2017-2022) og praktisk erfaring med kedler og damp i Black Utility-området. Kedeltype, brændsel og effekt er ikke angivet, og der er intet kedelpassercertifikat og ingen gasautorisation B-4.",
    "Trykluft er ikke dokumenteret. Der er ingen erfaring med trykluftsanlæg i master eller profil. Den relevante overlap er fejlfinding og drift af industrielt el- og mekanisk udstyr, men det er ikke trykluft.",
    "24/7 spildevandsdrift i 4,5 år (Biofos/Lynetten) med kritiske pumper og forsyningsanlæg. RO-vandbehandling er praktisk erfaring i Black Utility-området.",
    "SAP er daglig bruger siden 2017 til materialer, priser og kalkulation. Superbruger og stamdataoprettelse er ikke dokumenteret, og det er et åbent gab, der står i matrixen.",
]
assert len(EVID) == 23, len(EVID)
for i, e in enumerate(EVID, 1):
    assert len(e) >= 110, (i, len(e))

# ---------------- CV ----------------
cv = [
    NAME(),
    '<w:p><w:pPr><w:spacing w:before="0" w:after="20" w:line="265" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="1F4E79"/><w:sz w:val="21"/><w:szCs w:val="21"/></w:rPr><w:t xml:space="preserve">Teknisk driftsansvarlig, mekanisk vedligehold | Elautoriseret maskinmester (LV/MV/HV)</w:t></w:r></w:p>',
    '<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="6" w:space="4" w:color="0F2942"/></w:pBdr><w:spacing w:before="0" w:after="120" w:line="265" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:color w:val="4B5563"/><w:sz w:val="19"/><w:szCs w:val="19"/></w:rPr><w:t xml:space="preserve">+45 93 99 95 14 | ajlooshahram@gmail.com | Måløv | linkedin.com/in/shahramajloo</w:t></w:r></w:p>',
    H1('PROFIL'),
    P("Teknisk leder for vedligehold og drift med erfaring fra kritisk 24/7-drift i forsyning, mekanisk værksted og GMP-regulerede anlæg. Har ledet teams på 8, 12 og 14 medarbejdere og arbejdet med permit-to-work, LOTO og APV. SAP bruges dagligt; SAP PM, SAP MM som superbruger, PED og trykluft er ikke dokumenteret.", after=95),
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
    BUL('Personaleledelse af 5 elektrikere og 3 lærlinge: daglig planlægning, 1:1 og MUS, arbejdsmiljøopfølgning. Sikkerhed med LOTO, APV og risikovurdering.'),
    ROLE('Novo Nordisk A/S, Kalundborg / Bagsværd: Senior idriftsættelsesingeniør / projektleder, elsystem'),
    META('nov. 2022 - jul. 2024'),
    BUL('37 samtidige anlægs- og CAPEX-projekter (DKK 2-10 mio. pr. stk.): fremdrift, økonomi, risici og ressourcer på tværs af engineering, indkøb og anlæg. Månedsrapportering til ledelse og bygherre.'),
    BUL('FAT/SAT og IQ/OQ/PQ under GMP/FDA/EMA med nul kritiske afvigelser ved aflevering. Tværfaglig ledelse af 25 specialister. PDCA-program med 40 % lavere energiomkostninger.'),
    ROLE('Ventek-Air, København: Projekt- og værkstedsleder'),
    META('jan. 2022 - nov. 2022'),
    BUL('11 samtidige anlægsprojekter (DKK 2-10 mio.) fra specifikation til formel aflevering. Daglig ledelse af 14-mands team, kapacitets- og fremdriftsstyring.'),
    BUL('Udbud og tilbud, underentreprenører, aftalegrundlag, sikkerhedsdokumentation og afleveringspakker. Daglige tavlemøder og flaskehalsanalyser.'),
    ROLE('Biofos (Lynetten), København: Vedligeholdelses- og driftsleder / værkstedstekniker'),
    META('aug. 2017 - jan. 2022'),
    BUL('Kritisk el- og mekanisk drift: pumper, HVAC, højspændingstavler, SCADA. Oppetid, forebyggende vedligehold og akut fejlfinding 24/7.'),
    BUL('24/7 spildevandsdrift i 4,5 år. Praktisk kedelarbejde (kedeltype og effekt er ikke angivet).'),
    BUL('5S, Standard Work og PDCA på værksted og lager; reservedelsflow og lagerstyring. Permit-to-work, LOTO, risikovurdering, APV og nærved-hændelser.'),
    ROLE('ARJ Engineering, Teheran: Produktions- og reparationsteamleder'),
    META('dec. 2003 - mar. 2010'),
    BUL('Ledelse af reparations- og produktionsteamet med 12 teknikere, montører og ingeniører i maskinværksted: vagtplanlægning, materialestyring og målstyring.'),
    BUL('Fejldiagnose og reparation af industrielle el- og mekaniske anlæg, rodårsagsanalyse og korrigerende handlinger. Oversigt over balancering, lejeskift, isolationsmåling og viklingstjek.'),
    H1('UDDANNELSE OG CERTIFICERINGER'),
    BUL('B.Tech (EQF6), teknologiledelse og maskinteknik, Copenhagen School of Marine Engineering and Technology Management, 2017-2022. GPA 7,6/12.'),
    BUL('El- og maskinteknisk design, elteknik (EQF6), Tehran Technical University, jan. 1999 - dec. 2003.'),
    BUL('Elautoriseret maskinmester (LV/MV/HV), Sikkerhedsstyrelsen, maj 2023. PRINCE2-certificeret projektleder. Køleteknik og klimaanlæg (AMU), Mercantec, 2021.'),
    H1('KOMPETENCER, SPROG OG PRAKTISK'),
    BUL('Vedligehold: CMMS, MTBF, MTTR, OEE og reservedelstilgængelighed fra vedligeholdsarbejdet. Lean og forbedring i praksis: 5S, Standard Work, PDCA, VSM og A3. Ikke certificeret.'),
    BUL('Sikkerhed og compliance: permit-to-work, LOTO, APV og risikovurdering. GMP/FDA/EMA-krav i idriftsættelse. ISO 9001-baseret kvalitetsstyring og praktisk erfaring med ISO 14001 og ISO 45001.'),
    BUL('Værktøjer: SAP (daglig bruger siden 2017, ikke stamdataoprettelse), Excel, Microsoft Project. Styring og automatik: CTS/BMS, KNX og SCADA.'),
    BUL('Procesanlæg og forsyning: kedler og damp, køletårne og RO-vandbehandling (Black Utility-området).'),
    BUL('Sprog: dansk (modersmål), engelsk (professionelt), persisk/farsi (modersmål). Bopæl Måløv (Ballerup Kommune). Kørekort B.'),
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
