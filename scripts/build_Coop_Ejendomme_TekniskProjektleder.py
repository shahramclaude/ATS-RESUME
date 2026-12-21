# -*- coding: utf-8 -*-
"""Coop Ejendomme, Teknisk Projektleder: energioptimering, solceller og BESS.

Danish posting -> Danish document. Master design: letter on page 1, CV on
pages 2-3 and the requirement matrix on page 4. Candidate facts come from the
master CV and profil.md. Dalux FM is confirmed directly by the user on
21.12.2026; no modules, projects or results are inferred. Proposed Coop actions
are kept separate from documented results.
"""
import os
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Shahram_Ajloo_NNE_DepartmentManagerEI.docx')
OUT = os.path.join(ROOT, 'output', 'Shahram_Ajloo_Coop_Ejendomme_TekniskProjektleder.docx')
NAME = 'SHAHRAM AJLOO'
TITLE_LETTER = 'Teknisk Projektleder · Energioptimering, solceller og BESS'
TITLE_CV = 'Teknisk projektleder · teknisk drift, energi og projektlevering'
CONTACT_LETTER = '+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv'
CONTACT_CV = '+45 93 99 95 14 · ajlooshahram@gmail.com · Måløv · linkedin.com/in/shahramajloo'
KRAV_PATH = os.path.join(ROOT, 'jd', 'Coop_Ejendomme_TekniskProjektleder_krav.txt')
with open(KRAV_PATH, encoding='utf-8') as fh:
    KRAV = [line.strip() for line in fh if line.strip() and not line.startswith('#')]
assert len(KRAV) == 20, len(KRAV)


def build(path):
    m = MasterDoc(TEMPLATE, lang='da-DK')
    m.header_banner(NAME, TITLE_LETTER, CONTACT_LETTER)
    m.meta('21. december 2026')
    m.meta('Coop Ejendomme · Teknisk Afdeling · Albertslund eller Vejle')
    p = m._p(spacing_after=60, line=250, justify=False)
    m._run(p, 'Ansøgning: Teknisk Projektleder', bold=True, color='1A1A1A')
    m.meta('Kære Nicki', after=55, line=250)

    # Page 1: decision before operational change, then user -> measurement ->
    # action -> operation. The letter is about Coop's work, not a biography.
    m.para(
        'Før et solcelleanlæg eller et batteri ændrer driften i en butik, skal adgang, data og ansvar '
        'være besluttet. Ved ca. 900 butikker er det forskellen mellem en teknisk løsning og en løsning, '
        'der kan bruges i hverdagen. Som teknisk projektleder hos Coop Ejendomme skal energioptimering, '
        'solceller og BESS derfor styres fra samme projektplan, hvor energiforbruget og driften kan følges.',
        after=55, line=235)
    m.para(
        'Brugerperspektivet skal med fra første besøg. Jeg vil tale med butikschefer, kædeledelse og '
        'brugsforeninger om åbningstider, adgang og daglig drift. I Dalux FM og de øvrige måledata samles '
        'baseline for belysning, solceller og batterilagring. Afdelingens 12 kolleger får klare '
        'grænseflader, så tekniske specialister kan bidrage uden dobbeltaftaler.',
        after=55, line=235)
    m.para(
        'Projekterne skal styres fra planlægning til implementering og aflevering. Fremdrift, økonomi, '
        'kvalitet og deadlines får én status med ejer og næste skridt. Leverandører, rådgivere og '
        'entreprenører arbejder ud fra samme tekniske retning, mens rådgivningen til interne interessenter '
        'bygger på målte energibesparelser og dokumenterede forudsætninger.',
        after=55, line=235)
    m.para(
        'En teknisk gennemgang er først afsluttet, når testresultater, åbne punkter og driftsansvar er '
        'aftalt. Først derefter følger afleveringsforretningen og målingen af effekten. Det er sådan, fra '
        'idé til aflevering bliver en løsning, butikken kan bruge, frem for et anlæg, der blot står på taget.',
        after=45, line=235)

    m.models_table('FØRSTE 90 DAGE: ÉN BASELINE, ÉN PLAN, ÉN MÅLT EFFEKT', ('Hvornår', 'Handling og leverance'), [
        ('Dag 1–30',
         'Med Teknisk Chef: kortlæg porteføljen af solceller, BESS og belysning samt Dalux FM-data. '
         'Leverance: én prioriteret butiksliste med baseline, ejer og næste beslutning.'),
        ('Dag 31–60',
         'Med butikschef og leverandører: gennemfør én teknisk gennemgang. Leverance: målt baseline, '
         'handlingsliste og projektplan med økonomi, kvalitet og deadlines.'),
        ('Dag 61–90',
         'Med Teknisk Chef og butikschef: hold afleveringsforretning. Leverance: testresultater, lukkede '
         'eller ejede punkter, Dalux FM-opdatering og måleplan for energibesparelser.'),
    ], widths=(1800, 8546), compact=True)

    m.para(
        'Kerneværdierne skal være en arbejdsmåde hos Coop: kvalitet, ansvarlighed og fællesskab. Vi løfter i flok, '
        'tager fælles ansvar og giver plads til forskellighed, så beslutninger og ejerskab bliver synlige på '
        'tværs. Coops strategi »Sammen om din og min bæredygtige fremtid« sætter retningen for Mindre CO2 og '
        'mere natur og Styrk samfund og mennesker i den daglige drift. Det kræver frihed til at være købmænd og ambitionen om '
        'Danmarks bedste ejendomsteam.',
        after=45, line=235)
    m.para(
        'Jeg bor i Måløv. Base i Albertslund eller Vejle, rejseomfang og tiltrædelse den 1. marts 2027 '
        'eller tidligere kan vi afstemme konkret.', after=35, line=235)
    m.meta('Med venlig hilsen', after=10, line=235)
    m.meta('Shahram Ajloo', after=0, line=235)

    # CV, page 2
    m.page_break()
    m.resume_header(NAME, TITLE_CV, CONTACT_CV, 'PROFIL')
    m.para(
        'Som teknisk projektleder og elautoriseret maskinmester (LV/MV/HV) med erfaring fra tekniske '
        'installationer, energioptimering og bygningsdrift. Har ledet projekter fra planlægning til '
        'aflevering, koordineret 37 parallelle CAPEX-projekter og arbejdet med Dalux FM. Baggrunden '
        'kombinerer el-teknik, ventilation, styring, teknisk drift, projektøkonomi og tværfaglig ledelse.',
        after=45, line=235)

    m.section('RELEVANT FOR COOP')
    for label, body in [
        ('Fra plan til drift',
         'Hos Novo Nordisk blev 37 parallelle CAPEX-projekter styret med fremdrift, økonomi, risici og ressourcer. '
         'Ventek-Air styrrede 11 parallelle projekter med daglig kapacitetsstyring og formel aflevering.'),
        ('Energi og målinger',
         'Hos Novo Nordisk reducerede et PDCA-program energiomkostninger med 40 %. Biofos brugte SCADA-overvågning '
         'af kritiske tekniske anlæg. Hos Coop skal baseline og effekt måles før og efter hvert tiltag.'),
        ('Solceller, BESS og belysning',
         'El-teknisk baggrund og arbejde med belysningsanlæg samt praktisk erfaring med flere '
         'energiteknologier. Den specifikke viden om Coops solceller og BESS udvikles gennem anlægsdata, '
         'leverandørdokumentation og sparring med de tekniske specialister.'),
        ('Dalux FM og data',
         'Direkte erfaring med Dalux FM. SAP ERP, Power BI, Excel/Power Query og Python understøtter '
         'projektøkonomi, teknisk dokumentation og opfølgning på butiksdata.'),
    ]:
        m.bullet(label, body, after=12, line=235)

    m.section('ERHVERVSERFARING')
    m.job(
        'CTO for AI-afdelingen og elautoriseret maskinmester, ansvarlig for el-teknik og ventilation',
        'Data Power Consultant ApS · København · 2024 – nu (sideløbende med ELOHVAC)',
        scope='AI-afdelingen: 4–10 personer · el-teknisk pakke: fuldt P&L · 5 elektrikere + 3 lærlinge')
    for label, body in [
        ('Teknisk leverance',
         'Kravafdækning, arkitektur, datamodel, integration, idriftsættelse, dokumentation og overdragelse '
         'af tekniske og industrielle applikationer.'),
        ('AI og design',
         'LLM-API’er, AI-agenter og AI coding til design af tekniske anlæg og komponenter med faglig '
         'validering. AI anvendes i ledelsesrapportering og KPI-analyse.'),
        ('Matrix og el-pakke',
         'To sideløbende organisationer med én samlet plan. Fortsat fuldt P&L-ansvar, 5 elektrikere og '
         '3 lærlinge samt akkord og opmåling.'),
    ]:
        m.bullet(label, body, after=10, line=235)

    m.job(
        'Ejer / teknisk direktør / elautoriseret maskinmester (LV/MV/HV)',
        'ELOHVAC ApS · København · maj 2023 – nov. 2026 (lukket)',
        scope='El, ventilation og klima · fuldt P&L · 5 elektrikere + 3 lærlinge')
    for label, body in [
        ('Installation og service',
         'El-, ventilation- og klimaanlæg fra installation, tavler og styring til fejlfinding, '
         'forebyggende vedligehold og aflevering.'),
        ('Entreprise',
         'Tilbud og beregning, planlægning, materialer, underentreprenører, kvalitetssikring og '
         'afleveringsdokumentation med fuldt P&L-ansvar.'),
        ('Team og digitale værktøjer',
         'Daglig planlægning, 1:1 og MUS for 5 elektrikere og 3 lærlinge. Python og Claude API til '
         'tilbudsberegning, tidsplaner, KS og KPI gav over 40 % produktivitetsløft.'),
    ]:
        m.bullet(label, body, after=10, line=235)

    m.job(
        'Senior idriftsættelsesingeniør / projektleder, elsystem',
        'Novo Nordisk A/S · Kalundborg / Bagsværd · nov. 2022 – jul. 2024',
        scope='37 samtidige CAPEX-projekter · DKK 2–10 mio. pr. stk. · 25 specialister')
    for label, body in [
        ('Portefølje',
         'Fremdrift, økonomi, risici og ressourcer på tværs af engineering, indkøb og anlæg med '
         'månedsrapportering til ledelse og bygherre.'),
        ('Kvalitet og idriftsættelse',
         'Tværfaglig ledelse af 25 specialister og FAT/SAT samt IQ/OQ/PQ under GMP/FDA/EMA med nul '
         'kritiske afvigelser ved aflevering.'),
        ('Teknik og energi',
         'Tavler, styring, UPS, nød- og panikbelysning, ABA/ABV og PDS. PDCA reducerede energiomkostninger '
         'med 40 %; SAP ERP til økonomi, aktiver og omkostninger.'),
    ]:
        m.bullet(label, body, after=10, line=235)

    # CV, page 3
    m.page_break()
    m.job(
        'Projekt- og værkstedsleder',
        'Ventek-Air · København · jan. 2022 – nov. 2022',
        scope='11 samtidige ventilationsprojekter · DKK 2–10 mio. · 14-mands team')
    for label, body in [
        ('Leverance',
         '11 samtidige ventilationsprojekter fra specifikation til formel aflevering med daglig ledelse '
         'af 14-mands team og kapacitets- og fremdriftsstyring.'),
        ('Udbud og plads',
         'Udbud og tilbud, underentreprenører, aftalegrundlag, sikkerhedsdokumentation, daglige '
         'tavlemøder, flaskehalsanalyser og afleveringspakker.'),
    ]:
        m.bullet(label, body, after=10, line=235)

    m.job(
        'Vedligeholdelses- og driftsleder / værkstedstekniker',
        'Biofos (Lynetten) · København · aug. 2017 – jan. 2022',
        scope='24/7-drift · pumper, HVAC, højspændingstavler og SCADA')
    for label, body in [
        ('Drift',
         'Kritisk el- og mekanisk drift med oppetid, forebyggende vedligehold og akut fejlfinding på '
         'pumper, HVAC, højspændingstavler og SCADA.'),
        ('Forbedring og sikkerhed',
         '5S, Standard Work og PDCA på værksted og lager samt reservedelsflow og lagerstyring. LOTO, '
         'risikovurdering, APV og nærved-hændelser i skifteholdsdrift.'),
    ]:
        m.bullet(label, body, after=10, line=235)

    m.job(
        'Elektromekaniker / produktionsteamleder',
        'ARJ Engineering · Teheran · dec. 2003 – mar. 2010',
        scope='12 teknikere, montører og ingeniører · maskinværksted')
    for label, body in [
        ('Team og fejlfinding',
         'Vagtplanlægning, materialestyring og målstyring for 12 teknikere, montører og ingeniører. '
         'Fejldiagnose og reparation med rodårsagsanalyse og korrigerende handlinger.'),
        ('Produktportefølje',
         'Elektromotorer, pumper og dykpumper på tværs af livscyklus, udviklingsplan, forretningscases samt '
         'pris- og marginbeslutninger.'),
    ]:
        m.bullet(label, body, after=10, line=235)

    m.section('UDDANNELSE, AUTORISATION OG CERTIFICERING')
    m.edu('B.Tech (EQF6), Technology Management & Mechanical Engineering',
          'Copenhagen School of Marine Engineering & Technology Management · 2017–2022 · GPA 7,6/12')
    m.edu('Elautoriseret maskinmester (LV/MV/HV)',
          'Sikkerhedsstyrelsen · maj 2023')
    m.edu('El- og maskinteknisk design, elteknik (EQF6)',
          'Tehran Technical University · jan. 1999 – dec. 2003')
    m.edu('HF (matematik/fysik)', 'VUC · 2012–2017')
    m.edu('Køleteknik og klimaanlæg (AMU)', 'Mercantec · 2021')
    m.edu('STCW: vagt i maskinrummet og sikkerhedsopgaver', 'Søfartsstyrelsen · 2021–2023')
    m.edu('PRINCE2', 'Certificeret projektleder · AXELOS/PeopleCert')

    m.section('FAGLIGE KOMPETENCER')
    m.bullet('Projekt og energi',
             'PRINCE2 (certificeret), RACI, PDCA, Lean og Six Sigma i praksis, 30-60-90-dages plan, '
             'tavlemøder og KPI-opfølgning.', after=10, line=235)
    m.bullet('Digitalt',
             'Dalux FM, SAP ERP, Power BI, Excel/Power Query, Python og Claude API til planlægning, '
             'projektøkonomi, teknisk dokumentation og analyse.', after=10, line=235)
    m.bullet('Teknisk',
             'El-teknik, LV/MV/HV, tavler, styring, ventilation, klima, belysningsanlæg, SCADA og '
             'CTS/BMS. Solceller og BESS indgår som udviklingsområde med Coops specialister.',
             after=10, line=235)
    m.bullet('Ledelse',
             'Matrixledelse, SLII, 1:1, MUS, GROW og SBI. Dokumenteret ledelse af 25 specialister, '
             '14-mands team, 12-mands værkstedsteam samt 5 elektrikere og 3 lærlinge.',
             after=10, line=235)

    m.section('SPRÅG OG PRAKTISK')
    m.para(
        'Dansk (modersmål) · Engelsk (professionelt) · Persisk (modersmål) · Kørekort B (manuel) · '
        'Måløv, Ballerup Kommune.', after=30, line=235)

    # Requirement matrix, page 4
    m.page_break()
    EVIDENCE = [
        'Dokumenteret på 37 samtidige CAPEX-projekter hos Novo Nordisk og 11 projekter hos Ventek-Air '
        'med planlægning, ressourcer, fremdrift og formel aflevering; hos Coop bruges de samme '
        'kontrolpunkter fra første milepæl til aflevering.',
        'Månedsrapportering hos Novo Nordisk omfattede økonomi, risiko og ressourcer på 37 projekter; '
        'Ventek-Air havde daglige tavlemøder. Hos Coop samles status og teknisk dokumentation ét sted.',
        '37 CAPEX-projekter og arbejde med nød- og panikbelysning hos Novo Nordisk gav et teknisk '
        'grundlag; praktisk erfaring med flere energiteknologier er også en del af baggrunden. '
        'Solceller og BESS hos Coop sættes ind i anlægsdata og sparring.',
        'Hos ELOHVAC ledede jeg dagligt 5 elektrikere og 3 lærlinge; Data Power ledede 4–10 personer. '
        'Kunde- og leverandørdialog samt teknisk rådgivning giver grundlag for at prioritere Coops '
        'energibesparelser efter økonomi, drift og risiko.',
        'Materialer, underentreprenører og aflevering hos ELOHVAC gav et dokumenteret grundlag. '
        'Projektporteføljen hos Novo Nordisk omfattede 37 projekter med koordinering på tværs af '
        'engineering, indkøb og anlæg; hos Coop deles én plan og klare grænseflader.',
        'Elautoriseret maskinmester LV/MV/HV, B.Tech EQF6 2017–2022 med GPA 7,6/12 samt el- og '
        'maskinteknisk design EQF6 1999–2003. Den tekniske baggrund dækker både maskinmester- og '
        'ingeniørretningen.',
        'Data Power har fortsat entreprise og projektstyring med fuldt P&L-ansvar. Samlet teknisk '
        'erfaring på 20+ år inkluderer 37 CAPEX-projekter, 11 ventilationsprojekter og teknisk drift '
        'hos Biofos, som matcher installationer, energioptimering og bygningsdrift.',
        'Elautorisation LV/MV/HV fra 2023, AMU køleteknik fra 2021 og belysningsarbejde hos Novo '
        'Nordisk giver udgangspunktet. Solceller og batterilagring hos Coop udvikles med anlæg og specialister.',
        'Økonomi, risici og ressourcer hos Novo Nordisk blev fulgt på 37 projekter månedligt; Ventek-Air '
        'styrrede kapacitet og fremdrift på 11 projekter med daglige tavlemøder. Én status samler overblikket.',
        'Direkte erfaring med Dalux FM indgår i min værktøjskasse. Jeg vil bruge systemet til butiksdata, '
        'teknisk dokumentation og opfølgning i 90-dagesplanen, mens Coops moduler og arbejdsgange indlæres.',
        'På Novo Nordisk samlede jeg 25 specialister på tværs af engineering, indkøb og anlæg. Hos '
        'ELOHVAC blev kunder, leverandører og underentreprenører koordineret; hos Coop deles samme '
        'plan og beslutninger.',
        'Tekniske leverancer hos ELOHVAC og Data Power viser selvstændig styring med fuldt P&L; Biofos '
        'arbejdede 24/7 med akut fejlfinding. Hos Coop bruges RACI, PDCA og handlingsliste med ejer og dato.',
        'Baggrunden dækker el, styring, ventilation og belysning, herunder arbejde på 37 CAPEX-projekter '
        'hos Novo Nordisk. Hos Coop afgrænses ansvaret for solceller, BESS og belysning med Teknisk Chef '
        'og specialister, så hver teknologi får ejer, baseline og opfølgning.',
        'Data Power ledede 4–10 personer og leverede tekniske applikationer fra krav og arkitektur til '
        'integration, idriftsættelse og overdragelse. Hos Coop bliver jeg kontaktperson for teknisk '
        'retning og nye løsninger.',
        'Ventek-Air ledede et 14-mands team og daglige tavlemøder; kunde- og leverandørdialog hos '
        'ELOHVAC gav erfaringsgrundlaget. Hos Coop inddrages butikschefer, kædeledelse, brugsforeninger '
        'og Teknisk Afdelings 12 kolleger tidligt i planlægningen.',
        'Ventek-Air: 11 projekter med montage og formel aflevering; Biofos: 24/7 drift. Hos Coop '
        'planlægges tekniske gennemgange og afleveringsforretninger efter butikkernes åbningstider og adgang.',
        'Ejendomsdrift og facility management indgår i min tekniske baggrund. Biofos 2017–2022, ELOHVAC '
        '2023–2026 og ARJ 2003–2010 dokumenterer teknisk drift og industri. Detailhandel er ikke min '
        'dokumenterede brancheerfaring; jeg vil lære butikkens drift gennem dialog med butikschefer og kædeledelse.',
        'Et PDCA-program hos Novo Nordisk reducerede energiomkostninger med 40 %; Biofos gav erfaring '
        'med kritisk drift og HVAC. Hos Coop arbejdes målrettet med solceller, BESS og belysning for '
        'driftsbesparelser og klimamål.',
        'Bopæl i Måløv i Ballerup Kommune. Fra dag 1 kan butiksbesøg planlægges efter projektkalenderen; '
        'fast arbejdssted i Albertslund eller Vejle samt pendling og rejseomfang skal aftales konkret.',
        'Coops tiltrædelsesønske er 01.03.2027 eller tidligere. Min konkrete startdato skal aftales med '
        'Teknisk Chef Nicki Pagh Børgesen før overdragelse og første butiksbesøg.',
    ]
    assert len(EVIDENCE) == len(KRAV), (len(EVIDENCE), len(KRAV))
    for i, evidence in enumerate(EVIDENCE, 1):
        assert len(evidence) >= 110, (i, len(evidence))
    m.models_table('DOKUMENTATION OG TILGANG TIL COOP',
                   ('Krav i opslaget', 'Dokumentation og tilgang'),
                   list(zip(KRAV, EVIDENCE)), widths=(4200, 6146), compact=True)

    # Keep the Danish deliverable in one language while retaining the shared
    # MasterDoc layout. Remove the English scope label; the grey scope details
    # remain as subordinate lines without a repeated template label.
    for paragraph in m.doc.paragraphs:
        for run in paragraph.runs:
            if run.text == 'Scope: ':
                run.text = ''

    m.save(path,
           title='Shahram Ajloo - Teknisk Projektleder, Coop Ejendomme',
           subject='Ansøgning: Teknisk Projektleder, energioptimering, solceller og BESS',
           keywords='teknisk projektleder, energioptimering, solceller, BESS, Dalux FM, bygningsdrift',
           comments='Samlet dansk ansøgning og CV. Masterdesign, ATS-safe.')


if __name__ == '__main__':
    build(OUT)
    print(OUT)
