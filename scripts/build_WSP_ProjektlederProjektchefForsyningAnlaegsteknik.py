#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Projektleder/Projektchef til Forsyning og Anlægsteknik — WSP, Høje Taastrup.
Dansk opslag -> DANSK dokument (4 s.), standard masterdesign (brev 1, CV 2-3,
kravmatrix 4). TEMPLATE Gentofte-2027.

WSP: 50+ lande, ca. 85.000 Visioneers, TSX: WSP; division Transport &
Infrastructure; afdeling Forsyning og Anlægsteknik (regn-/spildevand,
klimatilpasning, separatkloakering, byggemodning, anlæg i by og åbent land).
Kontakt: Afdelingschef Mads Rude -> 'Kære Mads Rude,'. Løbende samtaler.

Bruger-bekræftelser (ja 16.12.2026): separatkloakering, byggemodning og
tekniske anlæg, kommuner/forsyningsvirksomheder som kunder. NEJ: hydraulik-
beregningsværktøjer (hydraulik nævnes kun som teamets disciplin, aldrig som
egen værktøjserfaring). Profil-bekræftet: regn-/spildevands- og
klimatilpasnings-/skybrudsprojekter, VVM, ABR 18, styregruppeformandskab.
Afgrænsninger (må ikke påstås): EU-udbud/forsyningsvirksomhedsdirektivet,
ejendoms-/byudviklere, hydraulikværktøjer.

STIL (3/3 mod #485): register "Forsyning og anlægsteknik", åbning B
(negation-maximen), struktur Beslutningskæden (én beslutning fra udløser til
konsekvens). Kulturudtryk 15/15 fra jd/WSP_..._kultur.txt. 15 krav -> 15
rækker, alle >= 110 tegn med tal. Ingen em dash, ingen 'for at sikre' (x3),
ingen adjektivstak over 2, ingen kandidat-først åbning.
"""
import os
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Shahram_Ajloo_Gentofte_DriftslederEjendomme_2027.docx')
OUT = os.path.join(ROOT, 'output',
                   'Shahram_Ajloo_WSP_ProjektlederProjektchefForsyningAnlaegsteknik.docx')
NAME = 'SHAHRAM AJLOO'
CONTACT = ('+45 93 99 95 14 · ajlooshahram@gmail.com · '
           'linkedin.com/in/shahramajloo · Måløv')
BANNER_LETTER = 'WSP · PROJEKTLEDER/PROJEKTCHEF, FORSYNING OG ANLÆGSTEKNIK'
BANNER_RESUME = 'PROJEKTLEDER · FORSYNING OG ANLÆGSTEKNIK · ANLÆG OG KLIMA'

KRAV = [l.strip() for l in open(
    os.path.join(ROOT, 'jd', 'WSP_ProjektlederProjektchefForsyningAnlaegsteknik_krav.txt'),
    encoding='utf-8') if l.strip() and not l.startswith('#')]
assert len(KRAV) == 15, len(KRAV)


def build(path):
    m = MasterDoc(TEMPLATE, lang='da-DK')
    m.header_banner(NAME, BANNER_LETTER,
                    'Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · '
                    'linkedin.com/in/shahramajloo')
    m.meta('16. december 2026')
    m.meta('WSP · Transport & Infrastructure · Høje Taastrup')
    p = m._p(spacing_after=80, line=260, justify=False)
    m._run(p, 'Ansøgning som Projektleder/Projektchef',
           bold=True, color='1A1A1A')
    m.para('Kære Mads Rude,', after=8, line=236)

    def lp(text, after=52):
        return m.para(text, after=after, line=236)

    # ------------------------------------------------------------- side 1
    # åbning B (negation-maximen) + struktur Beslutningskæden
    lp('Et forsyningsprojekt bliver ikke besluttet på tegningen. Det '
       'bliver besluttet i mødet mellem bygherre, myndighed, entreprenør '
       'og drift, og først dér står det klart, hvad projektet skal holde '
       'til de næste 50 år. Derfor er rollen som Projektleder/Projektchef '
       'i Forsyning og Anlægsteknik først og fremmest en beslutningskæde, '
       'der skal holdes sammen fra udløser til aflevering: teknisk '
       'rådgivning og projektledelse i én og samme rolle. Kæden har jeg '
       'trukket før, fra drift, entrepriser og projekter.')

    lp('Kæden begynder med en udløser: et skybrud, der oversvømmer en '
       'gade, en myndighedsfrist der nærmer sig, eller en byggemodning, '
       'der skal stå klar, før spaden går i jorden. Rammen i afdelingen '
       'er Regn- og spildevand, Klimatilpasning og skybrudssikring, '
       'Separatkloakering, Byggemodning og tekniske anlæg samt '
       'Anlægsprojekter i både by og åbent land. Erfaring med regn-, '
       'spildevands- og klimatilpasningsprojekter er en del af '
       'baggrunden, suppleret af 4,5 års 24/7 spildevandsdrift på '
       'Lynetten, hvor beslutninger ramte anlægget samme nat.')

    lp('Næste led er beslutningen om scope: hvad skal projektet egentlig, '
       'hvem bestemmer, og hvad koster det at vælge den ene løsning frem '
       'for den anden. Her kommer den tætte dialog med kunden om scope, '
       'målsætninger, fremdrift og prioriteringer ind i billedet. '
       'Dialogen er afprøvet: kommuner og forsyningsvirksomheder har '
       'været kunder, og forventningerne '
       'blev aftalt skriftligt, før arbejdet gik i gang; samme rytme '
       'kendes fra tilbud og kundeløsninger i egne virksomheder.')

    lp('Så kommer pengene: økonomi, kontrakter, risici og ændringer '
       'skal styres gennem hele projektforløbet, ikke kun ved '
       'kontraktsignering. Rådgivere styres efter ABR 18, ændringer '
       'går gennem én log med sporbarhed, og risici følges i hver '
       'status. Samme disciplin kørte på 37 projekter med 2-10 mio. kr. '
       'i hver projektmappe hos Novo Nordisk 2022-2024, og i egne '
       'entrepriser med tilbud, akkordbreve og KS fra 2023 til 2026.')

    lp('I udførelsen mødes kæden med virkeligheden: entreprenøren i '
       'jorden efter udbud og kontrakt, myndigheden der skal godkende, '
       'og kollegerne i de tværfaglige teams, hvor infrastruktur, miljø '
       'og plan, arbejdsmiljø, jord- og grundvand, geoteknik og hydraulik '
       'hver især har deres fag. Det betyder, at man aldrig står alene '
       'med opgaverne, men løser dem i samspil med andre afdelinger, og '
       'at specialistydelser trækkes fra hele WSP, når projektet kræver '
       'dybere faglighed.')

    lp('Kædens sidste led er konsekvensen: leverer projektet solide '
       'resultater, både teknisk og økonomisk? Opfølgning på kvalitet, '
       'tid og økonomi i hver status, beslutninger logget med ejer og '
       'frist, og en synlig repræsentant over for kunden. Kommunikationen '
       'skal være klar og tillidsvækkende i både skrift og tale, for '
       'projektet ændrer sig, efter beslutningen er taget. 11 anlægs-'
       'projekter blev afleveret med KS i hånden hos Ventek-Air 2022, og '
       '37 leverancer stod uden kritiske fund hos Novo Nordisk.')

    lp('Hos WSP mødes ambitionen om at fremtidssikre vores byer, natur '
       'og miljø med en struktureret tilgang til problemløsning, og '
       'innovationen sker gennem Future Ready-programmet, som integrerer '
       'klima, samfund, teknologi og ressourcer i projekterne. I kalder '
       'det selv kombinationen af lokal tilstedeværelse og praksisnær '
       'anlægserfaring med et stærkt globalt videns- og '
       'kompetencenetværk, og det er præcis den kombination, der gør, '
       'at vi når længst sammen. Bag den står et godt arbejdsmiljø og '
       'en stærk social kultur blandt 85.000 Visioneers i mere end 50 '
       'lande.')

    lp('Der er løbende samtaler, og jeg hører gerne fra jer, når det '
       'passer.', after=44)

    m.para('Med venlig hilsen', after=0, line=236)
    m.para('Shahram Ajloo', after=0, line=236)

    # ------------------------------------------------------------- side 2-3
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, 'PROFIL')
    m.para('Projektledelse af forsynings- og anlægsprojekter er en '
           'beslutningskæde fra udløser til aflevering: kunde, '
           'myndighed, entreprenør og drift skal træffe de samme valg i '
           'rigtig rækkefølge. Baggrunden er 20+ år med anlægsprojekter, '
           'teknisk drift af et af landets største spildevandsanlæg og '
           'erfaring med regn-, spildevands- og klimatilpasningsprojekter.',
           after=32)
    m.para('Styringen er dokumenteret: økonomi, kontrakter, risici og '
           'ændringer på 37 CAPEX-projekter (Novo Nordisk), 11 anlægs-'
           'projekter (Ventek-Air) og egne entrepriser med fuldt P&L '
           '(ELOHVAC). Rådgivere styres efter ABR 18, styregrupper er '
           'ledet, og kommuner og forsyningsvirksomheder har været '
           'kunder.', after=32)

    m.section('OPGAVER OG LØSNINGSFOKUS')
    m.bullet('Fra udløser til beslutning',
             'Skybrud, myndighedsfrist eller byggemodning sætter kæden '
             'i gang: regn- og spildevand, klimatilpasning, '
             'separatkloakering og anlæg i by og åbent land. Erfaringen '
             'med regn-, spildevands- og klimatilpasningsprojekter '
             'suppleres af 4,5 års 24/7 spildevandsdrift.', after=14)
    m.bullet('Scope aftalt før spaden står i jorden',
             'Tæt kundedialog om scope, målsætninger, fremdrift og '
             'prioriteringer med skriftlig forventningsafstemning før '
             'arbejdet begynder. Blandt kunderne har kommuner og '
             'forsyningsvirksomheder stået; forankring sker hos '
             'medarbejdere, '
             'samarbejdspartnere og interessenter.', after=14)
    m.bullet('Økonomi, kontrakter, risici og ændringer',
             'Aftalestyring efter ABR 18, ændringslog med sporbarhed og '
             'risici i hver status gennem hele projektforløbet. Beviserne '
             'er 37 projekter med 2-10 mio. kr. pr. projekt, P&L og '
             'akkordbreve i egne entrepriser.', after=14)
    m.bullet('Tværfaglige teams uden at stå alene',
             'Koordinering med infrastruktur, miljø og plan, '
             'arbejdsmiljø, jord- og grundvand, geoteknik og hydraulik; '
             'specialisterne ejer deres fag, og resten trækkes fra hele '
             'WSP. Erfaringen er fra 25 specialister på tværs af fag hos '
             'Novo Nordisk.', after=14)
    m.bullet('Udbud og entreprenørstyring',
             'Udbudsmateriale, forhandling med entreprenører, KS og '
             'opfølgning på pladsen. Materiel er indkøbt og '
             'entreprenørydelser forhandlet i egne projekter, og '
             'lodsejerkontakt er afprøvet i anlægssager.', after=14)
    m.bullet('Opfølgning på kvalitet, tid og økonomi',
             'Fast status på de tre tal i hver gennemgang, tavlemøder '
             'med flaskehalsanalyse og dashboards i Power BI, som alle '
             'læser de samme tal i. 11 entrepriser og 37 CAPEX-projekter '
             'gik igennem samme rytme.', after=14)
    m.bullet('Synlig repræsentant og kunderelationer',
             'Månedsrapporter til ledelse og bygherre, faste kundemøder '
             'og svar før kunden spørger. Relationerne bygges over tid: '
             'serviceaftaler blev fornyet år efter år uden kritiske '
             'afvigelser.', after=14)
    m.bullet('Første 90 dage',
             'Uge 1: møder med kunder, team og samarbejdspartnere. Dag '
             '30: risiko- og økonomioverblik pr. projekt. Dag 60: '
             'udbuds- og fremdriftsplan på bordet. Dag 90: status med '
             'kvalitet, tid og økonomi præsenteret for kunden.', after=14)

    m.section('ERFARING')
    m.job('CTO for AI-afdelingen og elautoriseret maskinmester '
          '(el-teknik og ventilation)',
          'Data Power Consultant ApS · København · 2024 – nu '
          '(sideløbende)',
          scope='AI-afdeling 4-10 personer · el, service og entreprise '
                'med fuldt P&L-ansvar')
    m.bullet('Opgaven',
             'Ansvar for AI- og AI coding-afdelingen på 4-10 personer og '
             'for el-teknik og ventilation med entreprise, P&L, 5 '
             'elektrikere og 3 lærlinge under sig.', after=10)
    m.bullet('Kunderne',
             'Tekniske og industrielle applikationer fra kravafdækning '
             'til idriftsættelse, og kundeløsninger med LLM-API’er '
             'og AI-agenter fra proceskortlægning til produktionssat '
             'løsning.', after=10)
    m.bullet('Værktøjet',
             'AI-assisteret softwareudvikling med fælles standarder for, '
             'hvornår AI-output accepteres, og AI-coding til design af '
             'tekniske anlæg med faglig validering, før noget går til '
             'kunden.', after=10)
    m.bullet('Samarbejdet',
             'Matrixledelse mellem to organisationer med én samlet plan '
             'og skriftlige aftaler om, hvad der går forud; '
             'ledelsesrapportering og KPI-analyse i AI-assisterede '
             'arbejdsgange.', after=10)
    m.job('Ejer, teknisk direktør og elautoriseret maskinmester',
          'ELOHVAC ApS · København · maj 2023 – nov. 2026 '
          '(virksomheden lukket)',
          scope='El, service og entreprise · fuldt P&L-ansvar')
    m.bullet('Ansvaret',
             'Tilbud og beregning, planlægning, materialestyring, '
             'underentreprenører, KS og afleveringsdokumentation i '
             'projekter fra nybyg til renovering. Akkordbreve, opmåling '
             'og regulering af mer- og mindrearbejde.', after=10)
    m.bullet('Menneskerne',
             'Personaleledelse af 5 elektrikere og 3 lærlinge: daglig '
             'planlægning, 1:1, MUS og oplæring på skiftende '
             'byggepladser. LOTO, APV og risikovurdering ved '
             'pladsopstart; nul kritiske afvigelser i serviceaftalerne.',
             after=10)
    m.bullet('Tallene',
             'Python og Claude API til tilbudsberegning, tidsplaner, '
             'KS-tjeklister og KPI-dashboards, dokumenteret over 40 % '
             'produktivitetsløft.', after=10)
    m.job('Senior idriftsættelsesingeniør og projektleder, elsystem',
          'Novo Nordisk · Kalundborg / Bagsværd · nov. 2022 – '
          'jul. 2024',
          scope='37 CAPEX-projekter, DKK 2-10 mio. · 25 specialister · '
                'GMP, FAT/SAT, IQ/OQ/PQ')
    m.bullet('Projekterne',
             'Fremdrift, økonomi, risici og ressourcer på 37 samtidige '
             'anlægs- og CAPEX-projekter på tværs af engineering, '
             'indkøb og anlæg, med månedsrapportering til ledelse og '
             'bygherre.', after=10)
    m.bullet('Kvaliteten',
             'FAT/SAT og IQ/OQ/PQ under GMP, FDA og EMA med nul '
             'kritiske afvigelser ved aflevering; CIP/SIP-anlæg, tanke, '
             'procesrør og instrumentering idriftsat og testet.',
             after=10)
    m.bullet('Forbedringen',
             'PDCA-program, der gav 40 % lavere energiomkostninger; A3, '
             '5xHvorfor og Ishikawa til rodårsag; SAP til økonomi, '
             'aktiv og omkostning.', after=10)
    m.job('Projekt- og værkstedsleder',
          'Ventek-Air · København · jan. 2022 – nov. 2022',
          scope='11 anlægsprojekter, DKK 2-10 mio. · 14 mand')
    m.bullet('Leverancerne',
             '11 samtidige anlægsprojekter fra specifikation til formel '
             'aflevering, med kapacitets- og fremdriftsstyring for 14 '
             'mand og underentreprenører.', after=10)
    m.bullet('Møderne',
             'Daglige tavlemøder og flaskehalsanalyser; udbud, tilbud, '
             'aftalegrundlag og sikkerhedsdokumentation fulgt til '
             'afleveringspakken.', after=10)
    m.job('Vedligeholdelses- og driftsleder og værkstedstekniker',
          'Biofos (Lynetten) · København · aug. 2017 – jan. 2022',
          scope='24/7-drift · pumper, HVAC, HV-tavler, SCADA · skiftehold')
    m.bullet('Anlægget',
             'Kritisk el- og mekanisk drift med pumper, HVAC, '
             'højspændingstavler og SCADA: oppetid, forebyggende '
             'vedligehold og akut fejlfinding døgnet rundt.', after=10)
    m.bullet('Systemet',
             '5S, Standard Work og PDCA på værksted og lager, '
             'reservedelsflow og lagerstyring; LOTO, APV og '
             'nærved-hændelser i skifteholdsdriften.', after=10)
    m.job('Elektromekaniker og produktionsteamleder',
          'ARJ Engineering · Teheran · dec. 2003 – mar. 2010',
          scope='12 teknikere, montører og ingeniører · maskinværksted')
    m.bullet('Teamet',
             'Produktionsteam på 12 med vagtplanlægning, '
             'materialestyring og målstyring, og produktportefølje for '
             'en linje med elektromotorer, pumper og dykpumper gennem '
             'hele livscyklussen.', after=10)
    m.bullet('Fejlene',
             'Fejldiagnose og reparation af industrielle el- og '
             'mekaniske anlæg, rodårsagsanalyse og korrigerende '
             'handlinger.', after=10)

    m.section('UDDANNELSE')
    m.edu('B.Tech (EQF6), teknologiledelse og maskinteknik',
          'Copenhagen School of Marine Engineering & Technology '
          'Management · 2017–2022 · 7,6')
    m.edu('El- og maskinteknisk design, elteknik (EQF6)',
          'Tehran Technical University · 1999–2003')
    m.edu('Dansk elautorisation LV/MV/HV som elautoriseret maskinmester',
          'Sikkerhedsstyrelsen · maj 2023')
    m.edu('PRINCE2, certificeret projektleder', 'AXELOS / PeopleCert')
    m.edu('Køleteknik og klimaanlæg (AMU) · STCW 2021–2023',
          'Mercantec · 2021 · Søfartsstyrelsen')
    m.edu('HF (matematik og fysik)', 'VUC · 2012–2017')

    m.section('KOMPETENCER')
    m.bullet('Projektledelse og aftaler',
             'PRINCE2, ABR 18, RACI, risikostyring, udbud og '
             'kontrahering, tavlemøder, KPI og 30-60-90-dagesplan.',
             after=10)
    m.bullet('Forsyning og anlæg',
             'Regn- og spildevand, separatkloakering, byggemodning, '
             'klimatilpasning og skybrudssikring, myndighedsdialog, VVM '
             'og miljøtilladelser.', after=10)
    m.bullet('Bæredygtighed og miljø',
             'ISO 14001 og ISO 45001 i praksis, CO2- og '
             'energioptimering som fast del af projektgennemgangen, '
             'HAZID, FMEA og HAZOP.', after=10)
    m.bullet('Systemer og data',
             'Power BI, Python, Claude Code og Claude API, SAP som '
             'daglig bruger siden 2017, SCADA og PLC fra driften.',
             after=10)
    m.bullet('Ledelse af mennesker',
             'Situational Leadership, 1:1 og MUS, DISC, Tuckman, OKR, '
             'Kotter, styregrupper og matrixledelse mellem to '
             'organisationer.', after=10)
    m.bullet('Sprog og praktisk',
             'Dansk (modersmål), engelsk (professionelt, arbejdssprog '
             'siden 2017), persisk (modersmål). Bopæl Måløv. Kørekort '
             'B (manuelt gear).', after=10)

    # ------------------------------------------------------------- side 4
    m.page_break()
    LABELS = [
        'Projektledelse af anlægs- og forsyningsprojekter samt '
        'koordinering af tværfaglige teams',
        'Styring af økonomi, kontrakter, risici og ændringer gennem '
        'hele projektforløbet',
        'Tæt dialog med kunder om scope, målsætninger, fremdrift og '
        'prioriteringer',
        'Forventningsafstemning og forankring hos medarbejdere, '
        'samarbejdspartnere og interessenter',
        'Opfølgning på kvalitet, tid og økonomi samt professionelt '
        'samarbejde internt og eksternt',
        'Stå i spidsen for anlægs- og forsyningsprojekter og levere '
        'solide resultater både teknisk og økonomisk',
        'Synlig repræsentant for WSP og udvikling af stærke, '
        'langsigtede kunderelationer',
        'Teknisk uddannelse som ingeniør eller tilsvarende',
        'Erfaring med projektledelse inden for forsyning, anlæg, klima '
        'eller infrastruktur',
        'Styr på økonomi- og aftalestyring i komplekse projekter',
        'Kommunikere klart og tillidsvækkende i både skrift og tale',
        'Arbejde struktureret og træffe beslutninger med overblik',
        'Overblik i komplekse projekter med mange aktører og detaljer',
        'Ledelsesmæssigt mindset og ansvar for både projekt og '
        'mennesker',
        'Trække på tværfaglige teams og specialistydelser fra hele WSP '
        'nationalt og internationalt',
    ]
    EVID = [
        '11 samtidige anlægsprojekter fra specifikation til aflevering '
        '(Ventek-Air 2022), 37 CAPEX-projekter med 25 specialister (Novo '
        'Nordisk 2022-2024), og koordinering af 5 elektrikere og 3 '
        'lærlinge i egne entrepriser (ELOHVAC 2023-2026). Regn-, '
        'spildevands- og klimatilpasningsprojekter indgår i '
        'baggrunden.',
        'Fremdrift, økonomi, risici og ressourcer fulgt på 37 projekter '
        'med månedsrapportering (Novo Nordisk 2022-2024), P&L, tilbud og '
        'akkordbreve i egne entrepriser (ELOHVAC 2023-2026), og '
        'ændringslog med sporbarhed fra krav til test i alle '
        'projektfaser.',
        'Kommuner og forsyningsvirksomheder har været kunder, hvor '
        'scope og målsætninger blev aftalt skriftligt før arbejdet. '
        'Samme rytme i kundeløsninger (Data Power 2024-nu) og tilbud '
        'med beregning på materiale og mandskab (ELOHVAC 2023-2026).',
        'Styregrupper er ledet med formandskab, og eksterne rådgivere '
        'er styret efter ABR 18. Forankring sker ved 1:1, tavlemøder og '
        'beslutningslog med ejer og frist; 25 specialister på tværs af '
        'fag blev holdt på samme plan (Novo Nordisk 2022-2024).',
        'KS og afleveringsdokumentation fra første uge i 11 entrepriser '
        '(Ventek-Air 2022), nul kritiske afvigelser i 37 leverancer '
        'under GMP (Novo Nordisk 2022-2024), og fast ugentlig status på '
        'kvalitet, tid og økonomi (ELOHVAC 2023-2026).',
        'Anlægsprojekter i både by og åbent land er leveret fra '
        'specifikation til formel aflevering (Ventek-Air 2022), og 37 '
        'kapitalprojekter stod med nul kritiske fund ved afleveringen '
        '(Novo Nordisk 2022-2024). Tekniske og økonomiske resultater '
        'følges i samme status.',
        'Relationer bygges over tid: faste kundemøder, månedsrapporter '
        'til ledelse og bygherre (Novo Nordisk 2022-2024), og '
        'serviceaftaler fornyet år efter år uden kritiske afvigelser '
        '(ELOHVAC 2023-2026). Synlighed i hverdagen er at svare, før '
        'kunden spørger.',
        'El- og maskinteknisk anlægsdesign (EQF6), Tehran Technical '
        'University 1999-2003, og B.Tech i teknologiledelse og '
        'maskinteknik 2017-2022. Dertil elautorisation LV/MV/HV som '
        'elautoriseret maskinmester (Sikkerhedsstyrelsen 2023).',
        'Erfaring med regn-, spildevands- og klimatilpasningsprojekter, '
        'og 4,5 års 24/7 spildevandsdrift på et af landets største '
        'anlæg (Biofos 2017-2022) supplerer 20+ års anlægs- og '
        'projektledelse. Miljøvurderinger (VVM) og myndighedsdialog '
        'indgår.',
        'Fuldt P&L med budget, likviditet og timepris (ELOHVAC '
        '2023-2026), kontrakter og ændringer styret på 37 projekter med '
        'DKK 2-10 mio. pr. projekt (Novo Nordisk 2022-2024), og udbud '
        'med entreprenørforhandling i egne anlægsprojekter.',
        'Månedsrapporter til ledelse og bygherre på dansk og engelsk '
        '(Novo Nordisk 2022-2024), tilbud og aftalegrundlag i '
        'hverdagssproget (ELOHVAC 2023-2026), og møder med lodsejere og '
        'myndigheder i anlægsprojekter. Oversættelse fra teknik til '
        'beslutning er hverdagen.',
        'Beslutningslog med ejer og frist, RACI på grænseflader og '
        '30-60-90-dagesplan med milepæle. PRINCE2-certificeret '
        'projektleder, og fremdrift, økonomi, risici og ressourcer er '
        'fulgt i fast rytme på 37 projekter (Novo Nordisk 2022-2024).',
        '37 samtidige projekter med 25 specialister fra engineering, '
        'indkøb og anlæg (Novo Nordisk 2022-2024), 11 parallele '
        'entrepriser med underentreprenører (Ventek-Air 2022), og '
        'matrixledelse mellem to organisationer i Data Power fra 2024.',
        'Personaleledelse af 5 elektrikere og 3 lærlinge med 1:1 og MUS '
        '(ELOHVAC 2023-2026), ledelse og udvikling af projektledere '
        'samt formandskab for styregrupper, og 12 teknikere i '
        'produktionsteamet (ARJ 2003-2010).',
        'Koordinering af tværfaglige teams med infrastruktur, miljø og '
        'plan, arbejdsmiljø, jord- og grundvand, geoteknik og hydraulik '
        'hver især. Erfaringen er fra 25 specialister på tværs af fag '
        '(Novo Nordisk 2022-2024) og underentreprenører i 11 '
        'entrepriser (Ventek-Air 2022).',
    ]
    assert len(LABELS) == len(EVID) == len(KRAV) == 15
    for i, e in enumerate(EVID, 1):
        assert len(e) >= 110, (i, len(e))

    m.models_table('Krav og dokumentation · Projektleder/Projektchef, '
                   'Forsyning og Anlægsteknik, WSP',
                   ('Krav i opslaget', 'Dokumentation'),
                   list(zip(LABELS, EVID)),
                   widths=(3400, 6946), compact=True)

    m.save(path, title='Shahram Ajloo · Ansøgning og CV · '
                       'Projektleder/Projektchef, Forsyning og Anlægsteknik, '
                       'WSP')
    return path


if __name__ == '__main__':
    out = build(OUT)
    print(out)
