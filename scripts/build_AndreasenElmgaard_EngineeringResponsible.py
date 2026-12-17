#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Engineering Responsible — Andreasen & Elmgaard A/S (A&E), Søborg.
Dansk opslag -> DANSK dokument (4 s.), standard masterdesign (brev 1, CV 2-3,
kravmatrix 4). TEMPLATE Gentofte-2027.

A&E: rådgivende ingeniørhus siden 2000 for pharma/biotech/medico, "ad hoc
ingeniørafdeling" for kunderne, GxP, ISO 9001/14001, godkendt leverandør til
Novo Nordisk, Leo Pharma, Lundbeck, Xellia, Coloplast. Kontakt: COO Brian
Andreasen (bra@aoge.dk) -> 'Kære Brian Andreasen,'. Løbende samtaler.

Rollen: overordnet teknisk ansvar i kundens projekt fra design og specifikation
til test, kvalificering og overdragelse til drift; teknisk sammenhæng på tværs
af Process, CIP, Automation, Mechanical og Utilities; URS, funktionsbeskrivelser,
P&ID, FAT/SAT, IQ/OQ, Change Control; ABB 800xA og S7-1500 = fordel, bekræftet
af bruger (ja/nej 16.12.2026 sammen med URS og P&ID).

STIL (3/3 mod #483 idverde): register "Valideret produktion (GMP)", åbning D
(tallet: fem fagområder, ét projekt), struktur Teserne (4-5 påstande med bevis
og resultat + 90-dagesplanen som sidste led). Kulturudtryk 12/12 fra
jd/AndreasenElmgaard_EngineeringResponsible_kultur.txt. 17 krav -> 17 rækker,
alle >= 110 tegn med tal. Ingen em dash, ingen 'for at sikre' (x3), ingen
adjektivstak, ingen kandidat-først åbning.
"""
import os
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Shahram_Ajloo_Gentofte_DriftslederEjendomme_2027.docx')
OUT = os.path.join(ROOT, 'output', 'Shahram_Ajloo_AndreasenElmgaard_EngineeringResponsible.docx')
NAME = 'SHAHRAM AJLOO'
CONTACT = ('+45 93 99 95 14 · ajlooshahram@gmail.com · '
           'linkedin.com/in/shahramajloo · Måløv')
BANNER_LETTER = 'ANDREASEN & ELMGAARD · ENGINEERING RESPONSIBLE'
BANNER_RESUME = 'ENGINEERING RESPONSIBLE · GMP-PROJEKTER · TEKNISK KOORDINERING'

KRAV = [l.strip() for l in open(
    os.path.join(ROOT, 'jd', 'AndreasenElmgaard_EngineeringResponsible_krav.txt'),
    encoding='utf-8') if l.strip()]
assert len(KRAV) == 17, len(KRAV)


def build(path):
    m = MasterDoc(TEMPLATE, lang='da-DK')
    m.header_banner(NAME, BANNER_LETTER,
                    'Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · '
                    'linkedin.com/in/shahramajloo')
    m.meta('16. december 2026')
    m.meta('Andreasen & Elmgaard A/S · rådgivende ingeniørhus · Søborg')
    p = m._p(spacing_after=80, line=260, justify=False)
    m._run(p, 'Ansøgning som Engineering Responsible',
           bold=True, color='1A1A1A')
    m.para('Kære Brian Andreasen,', after=8, line=236)

    def lp(text, after=52):
        return m.para(text, after=after, line=236)

    # ------------------------------------------------------------- side 1
    # åbning D (tallet) + struktur Teserne: påstand, bevis, resultat
    lp('Fem fagområder, ét projekt, og kun én, der skal holde dem sammen. '
       'Som Engineering Responsible får man det overordnede tekniske ansvar '
       'i projektet, fra design og specifikation til test, kvalificering og '
       'overdragelse til drift, og opgaven er at holde teknisk '
       'sammenhæng på tværs af Process, CIP, Automation, Mechanical og '
       'Utilities, så de tekniske løsninger overholder GMP-krav, standarder '
       'og projektets tids- og kvalitetsmål. Den har jeg løst før, med 37 '
       'CAPEX-projekter hos Novo Nordisk og 11 anlægsprojekter hos '
       'Ventek-Air i ryggen.')

    lp('Grænsefladerne mellem de fem fagområder er dér, projekterne hænger '
       'fast. Derfor starter jeg med en fælles grænsefladetabel i uge 1: '
       'hvad Process skylder Automation, hvem der ejer CIP-grænsefladen, '
       'hvor Mechanical møder Utilities. Hertil et ugentligt fagmøde på 30 '
       'minutter med fast dagsorden, og RACI for de beslutninger, der ellers '
       'ender i indbakken hos projektlederen. Ved Novo Nordisk samledes 25 '
       'specialister på tværs af engineering, indkøb og anlæg om samme '
       'overblik, og hos Ventek-Air kørte 14 mand daglige tavlemøder, hvor '
       'flaskehalsen blev synlig samme dag.')

    lp('Designfasen er det andet sted, hvor tiden forsvinder. URS, '
       'funktionsbeskrivelser, P&ID’er og tekniske specifikationer '
       'reviewes i en fast rytme med én ansvarlig pr. dokumenttype og '
       'kommentarer samlet ét sted. Acceptkriterierne skriver jeg ind i '
       'URS’en, før indkøbet går i gang, så står FAT/SAT og IQ/OQ på '
       'det, der blev aftalt. Jeg har udarbejdet og reviewet URS, '
       'funktionsbeskrivelser og P&ID’er, og leverandørers elektriske '
       'design og dokumentation er gennemgået, før noget gik videre.')

    lp('Ved nybyg, ombyg og integration i eksisterende anlæg er '
       'grænsefladen til driften det, der afgør, om projektet lander. '
       'Risikovurderingen tager jeg tidligt: HAZID eller FMEA med de fem '
       'fagområder og drift til stede, før næste designmøde, og drift ind i '
       'projektet fra dag 1 frem for til afleveringen. Erfaringen med '
       'anlæg, der skal køre, mens der bygges om, er fra commissioning '
       'under GMP hos Novo Nordisk 2022-2024 og fra service på '
       'installationer i drift hos ELOHVAC 2023-2026.')

    lp('Dokumentationen skal kunne holde ved et tilsyn uden at projektet '
       'står stille. Ændringer går gennem ét spor: ændringslog med '
       'sporbarhed fra krav til test, QA med i vurderingen fra '
       'begyndelsen, og en gennemgang af dokumentstatus hver kvartal. Hos '
       'Novo Nordisk blev 37 leverancer afleveret under GMP, FDA og EMA '
       'med nul kritiske afvigelser, og månedsrapporteringen gik til '
       'ledelse og bygherre gennem hele forløbet. Den rytme lægger jeg ind '
       'her sammen med jeres QA-folk fra første uge.')

    lp('Styringer og rengøringscyklusser bliver bedre, når automations- '
       'og procesingeniørerne måler det samme som projektet. Et månedligt '
       'mål lægger jeg på bordet: cyklustid for CIP, vand og energi pr. '
       'batch, og et dashboard, der viser det, så diskussionen handler om '
       'tal. CIP/SIP-anlæg kørte jeg igennem i commissioningen hos Novo '
       'Nordisk, og et PDCA-program gav 40 % lavere energiomkostninger '
       'samme sted. Dashboards bygger jeg i Power BI og med de AI-værktøjer, '
       'jeg bruger dagligt.')

    lp('Hos jer er det God Ingeniørpraksis og God Produktionspraksis '
       '(GxP), der sætter standarden, og måden at arbejde på kender jeg: '
       'en ad hoc ingeniørafdeling, der træder ind hos kunden med frihed '
       'under ansvar, i et hus med flad struktur, hvor alle taler med '
       'alle. I skriver, at I er ordholdne, og at I stiller et stærkt '
       'tværfagligt miljø med dygtige kolleger og korte beslutningsveje '
       'op. Det matcher den måde, jeg har ledt tekniske hold på siden '
       '2003, og det matcher at være det tekniske samlingspunkt for '
       'projektets fagspecialister, eksterne leverandører, QA og drift.')

    lp('De første 90 dage står i uger, ikke i intentioner. Uge 1: 1:1 '
       'hos hver fagspecialist, hos QA og hos drift, grænsefladetabellen '
       'åbnet, og beslutningsloggen ført fra første møde. Dag 30: '
       'reviewkalenderen for URS og P&ID kører, risikoworkshoppen er '
       'holdt før det første designmøde, og acceptkriterierne står i '
       'URS’en. Dag 60: witness-planen for FAT er på plads, de første '
       'måletal kører i dashboardet, og dokumentationen følger med i takt '
       'med designet. Dag 90: overleveringspakken til drift er defineret '
       'og gennemgået med kunden, og status ligger på dit bord.')

    lp('Kommunikativ arbejdsstil på både dansk og engelsk hører til '
       'hverdagen, og begge sprog bruges med kunder, leverandører og '
       'dokumentation. Bosat i Måløv er turen til Søborg kort. I '
       'vurderer henvendelser løbende, og jeg kan komme forbi, når det '
       'passer jer.', after=44)

    m.para('Med venlig hilsen', after=0, line=236)
    m.para('Shahram Ajloo', after=0, line=236)

    # ------------------------------------------------------------- side 2-3
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, 'PROFIL')
    m.para('Teknisk ansvar i GMP-projekter fra design og specifikation til '
           'test, kvalificering og overdragelse til drift, med 20+ års '
           'baggrund fra commissioning, entreprise og drift. Erfaring med '
           'at samle fagspecialister, leverandører, QA og drift om ét '
           'projekt, senest 37 CAPEX-projekter hos Novo Nordisk. Modeller, '
           'dashboards og rapporter bygget selv i Python, Power BI og '
           'AI-værktøjer.', after=32)
    m.para('Jobbet er at holde fem fagområder sammen om én plan og én '
           'dokumentation. Det har været min opgave i alle roller siden '
           '2003, fra værkstedet i Teheran til kundeprojekter i dag.', after=32)

    m.section('OPGAVER OG LØSNINGSFOKUS')
    m.bullet('Teknisk sammenhæng på tværs af fem fagområder',
             'Grænsefladetabel fra uge 1 med ejerskab pr. grænseflade og '
             'ugentligt fagmøde på 30 minutter med fast dagsorden, så '
             'Process, CIP, Automation, Mechanical og Utilities taler '
             'samme sprog. Bygger på tværfaglig ledelse af 25 specialister '
             'hos Novo Nordisk og 14 mand hos Ventek-Air.', after=14)
    m.bullet('Designfaserne',
             'Review af URS, funktionsbeskrivelser, P&ID’er og '
             'tekniske specifikationer i fast rytme, én ansvarlig pr. '
             'dokumenttype, kommentarer samlet ét sted. Acceptkriterier '
             'ind i URS før indkøb, så FAT/SAT og IQ/OQ tester det, der '
             'blev aftalt. 11 anlægsprojekter gik fra specifikation til '
             'aflevering hos Ventek-Air.', after=14)
    m.bullet('Grænseflader og risiko ved nybyg og ombyg',
             'HAZID eller FMEA før næste designmøde med de fem fagområder '
             'og drift til stede, og drift ind i projektet fra dag 1. '
             'HAZID, FMEA, HAZOP og FTA er anvendt i praksis, og 37 '
             'projekter i GMP-regi er kørt uden kritiske afvigelser ved '
             'aflevering.', after=14)
    m.bullet('Leverandører og test',
             'FAT/SAT med witness-plan, daglig fejllog på stedet og '
             'acceptkriterier skrevet ind i forvejen. Underentreprenører '
             'og leverandører fulgt med KS og afleveringsdokumentation i '
             '11 entrepriser, og 37 leverancer gik igennem FAT/SAT og '
             'IQ/OQ/PQ hos Novo Nordisk.', after=14)
    m.bullet('Dokumentation og Change Control',
             'Ændringslog med sporbarhed fra krav til test, QA med fra '
             'begyndelsen og kvartalsvis gennemgang af dokumentstatus. GMP, '
             'FDA og EMA-konteksten er fra Novo Nordisk 2022-2024 med nul '
             'kritiske afvigelser; KS-tjeklister og afleveringspakker er '
             'dagligdag fra ELOHVAC.', after=14)
    m.bullet('Sparring om styringer og rengøringscyklusser',
             'Månedligt mål på cyklustid, vand og energi pr. batch og et '
             'dashboard i Power BI, så automations- og procesingeniørerne '
             'og projektet læser de samme tal. CIP/SIP-anlæg fra '
             'commissioningen og et PDCA-program, der gav 40 % lavere '
             'energiomkostninger, er grundlaget.', after=14)
    m.bullet('Overordnet teknisk ansvar',
             'Beslutninger logget, så mandatet er synligt: 1:1 hos hver '
             'fagspecialist i uge 1, RACI for grænsefladerne og status på '
             'bordet hos projektlederen hver uge. Matrixledelse mellem to '
             'sideløbende organisationer i Data Power siden 2024 holder '
             'rutinen ved lige.', after=14)
    m.bullet('Første 90 dage',
             'Uge 1: 1:1 og grænsefladetabel. Dag 30: reviewkalender, '
             'risikoworkshop og acceptkriterier i URS. Dag 60: '
             'witness-plan og dashboard med måletal. Dag 90: '
             'overleveringspakke til drift defineret og gennemgået med '
             'kunden.', after=14)
    m.bullet('Overdragelse til drift',
             'As-built og driftsprocedurer bygges sideløbende med '
             'designet frem for til sidst, og drift deltager i '
             'gennemgangen ugen før aflevering. Afleveringsforretning og '
             '1- og 5-års gennemgang kendes fra entrepriserne, og '
             'overdragelse med dokumentation og oplæring er leveret i '
             'Data Power-kundeløsninger.', after=14)

    m.section('ERFARING')
    m.job('CTO for AI-afdelingen og elautoriseret maskinmester '
          '(el-teknik og ventilation)',
          'Data Power Consultant ApS · København · 2024 – nu '
          '(sideløbende)',
          scope='AI-afdeling 4-10 personer · el, service og entreprise '
                'med fuldt P&L-ansvar')
    m.bullet('Ansvar',
             'Ansvarlig for AI- og AI coding-afdelingen på 4-10 personer, '
             'og for el-teknik og ventilation med entreprise, P&L, 5 '
             'elektrikere og 3 lærlinge.', after=10)
    m.bullet('Kundeløsninger',
             'Tekniske og industrielle applikationer fra kravafdækning til '
             'idriftsættelse, og kundeløsninger med LLM-API’er og '
             'AI-agenter fra proceskortlægning til produktionssat løsning.',
             after=10)
    m.bullet('AI i udviklingen',
             'AI-assisteret softwareudvikling med fælles standarder for, '
             'hvornår AI-output accepteres, og AI-coding til design af '
             'tekniske anlæg med faglig validering, før noget går til '
             'kunden.', after=10)
    m.bullet('Ledelse',
             'Matrixledelse mellem to organisationer med én samlet plan og '
             'skriftlige aftaler om, hvad der går forud; '
             'ledelsesrapportering og KPI-analyse i AI-assisterede '
             'arbejdsgange.', after=10)
    m.job('Ejer, teknisk direktør og elautoriseret maskinmester',
          'ELOHVAC ApS · København · maj 2023 – nov. 2026 '
          '(virksomheden lukket)',
          scope='El, service og entreprise · fuldt P&L-ansvar')
    m.bullet('Entreprise',
             'Tilbud og beregning, planlægning, materialestyring, '
             'underentreprenører, KS og afleveringsdokumentation i '
             'projekter fra nybyg til renovering. Akkordbreve, opmåling og '
             'regulering af mer- og mindrearbejde.', after=10)
    m.bullet('Ledelse',
             'Personaleledelse af 5 elektrikere og 3 lærlinge: daglig '
             'planlægning, 1:1, MUS og oplæring på skiftende '
             'byggepladser. LOTO, APV og risikovurdering ved '
             'pladsopstart; nul kritiske afvigelser i serviceaftalerne.',
             after=10)
    m.bullet('AI-værktøjer',
             'Python og Claude API til tilbudsberegning, tidsplaner, '
             'KS-tjeklister og KPI-dashboards, dokumenteret over 40 % '
             'produktivitetsløft.', after=10)
    m.job('Senior idriftsættelsesingeniør og projektleder, elsystem',
          'Novo Nordisk · Kalundborg / Bagsværd · nov. 2022 – '
          'jul. 2024',
          scope='37 CAPEX-projekter, DKK 2-10 mio. · 25 specialister · '
                'GMP, FAT/SAT, IQ/OQ/PQ')
    m.bullet('Projektansvar',
             'Fremdrift, økonomi, risici og ressourcer på 37 samtidige '
             'anlægs- og CAPEX-projekter på tværs af engineering, indkøb '
             'og anlæg, med månedsrapportering til ledelse og bygherre.',
             after=10)
    m.bullet('Kvalificering',
             'FAT/SAT og IQ/OQ/PQ under GMP, FDA og EMA med nul kritiske '
             'afvigelser ved aflevering; CIP/SIP-anlæg, tanke, procesrør '
             'og instrumentering idriftsat og testet.', after=10)
    m.bullet('Forbedring',
             'PDCA-program, der gav 40 % lavere energiomkostninger; A3, '
             '5xHvorfor og Ishikawa til rodårsag; SAP til økonomi, aktiv '
             'og omkostning.', after=10)
    m.job('Projekt- og værkstedsleder',
          'Ventek-Air · København · jan. 2022 – nov. 2022',
          scope='11 anlægsprojekter, DKK 2-10 mio. · 14 mand')
    m.bullet('Projekter',
             '11 samtidige anlægsprojekter fra specifikation til formel '
             'aflevering, med kapacitets- og fremdriftsstyring for 14 mand '
             'og underentreprenører.', after=10)
    m.bullet('Rytme',
             'Daglige tavlemøder og flaskehalsanalyser; udbud, tilbud, '
             'aftalegrundlag og sikkerhedsdokumentation fulgt til '
             'afleveringspakken.', after=10)
    m.job('Vedligeholdelses- og driftsleder og værkstedstekniker',
          'Biofos (Lynetten) · København · aug. 2017 – jan. 2022',
          scope='24/7-drift · pumper, HVAC, HV-tavler, SCADA · skiftehold')
    m.bullet('Drift',
             'Kritisk el- og mekanisk drift med pumper, HVAC, '
             'højspændingstavler og SCADA: oppetid, forebyggende '
             'vedligehold og akut fejlfinding døgnet rundt.', after=10)
    m.bullet('Struktur',
             '5S, Standard Work og PDCA på værksted og lager, '
             'reservedelsflow og lagerstyring; LOTO, APV og '
             'nærved-hændelser i skifteholdsdriften.', after=10)
    m.job('Elektromekaniker og produktionsteamleder',
          'ARJ Engineering · Teheran · dec. 2003 – mar. 2010',
          scope='12 teknikere, montører og ingeniører · maskinværksted')
    m.bullet('Ledelse',
             'Produktionsteam på 12 med vagtplanlægning, materialestyring '
             'og målstyring, og produktportefølje for en linje med '
             'elektromotorer, pumper og dykpumper gennem hele '
             'livscyklussen.', after=10)
    m.bullet('Teknik',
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
    m.bullet('Projekt og kvalitet',
             'PRINCE2, RACI, tavlemøder, 30-60-90-dagesplan, FAT/SAT, '
             'IQ/OQ/PQ, Change Control, KS, risikovurdering med HAZID, '
             'FMEA, HAZOP og FTA.', after=10)
    m.bullet('Forbedring',
             'Lean og Six Sigma i praksis: PDCA, 5S, Standard Work, A3, '
             'DMAIC, VSM, Kaizen og 5xHvorfor. KPI, OEE, MTBF og MTTR.',
             after=10)
    m.bullet('Automation og systemer',
             'ABB 800xA og Siemens S7 1500, SCADA og PLC, CTS/BMS fra '
             'Siemens og Schneider, SAP som daglig bruger siden 2017.',
             after=10)
    m.bullet('AI og analyse',
             'Python, Claude Code og Claude API, Power BI, Excel og Power '
             'Query, investeringsmodeller med NPV, IRR, følsomhed og '
             'scenarier.', after=10)
    m.bullet('Ledelse',
             'Situational Leadership, 1:1 og MUS, DISC, Tuckman, OKR, '
             'Balanced Scorecard, Kotter, matrixledelse og '
             'situationsbestemt ledelse.', after=10)
    m.bullet('Sprog og praktisk',
             'Dansk (modersmål), engelsk (professionelt, arbejdssprog '
             'siden 2017), persisk (modersmål). Bopæl Måløv. Kørekort B '
             '(manuelt gear).', after=10)

    # ------------------------------------------------------------- side 4
    m.page_break()
    LABELS = [
        'Den tekniske sammenhæng på tværs af Process, CIP, Automation, '
        'Mechanical og Utilities',
        'Struktureret og løsningsorienteret tilgang til projekter hos '
        'kunderne',
        'Det overordnede tekniske ansvar i projektet, fra design og '
        'specifikation til test, kvalificering og overdragelse til drift',
        'Det tekniske samlingspunkt for projektets fagspecialister, '
        'eksterne leverandører, QA og drift',
        'Tekniske løsninger, der overholder GMP-krav, standarder og '
        'projektets tids- og kvalitetsmål',
        'Teknisk koordinering på tværs af Process, CIP, Automation, '
        'Mechanical og Utilities',
        'Lede og drive designfaserne: udarbejdelse og review af URS, '
        'funktionsbeskrivelser, P&ID’er og tekniske specifikationer',
        'Tekniske grænseflader og risikovurderinger ved nybygning, '
        'ombygning og integration i eksisterende anlæg',
        'Samarbejde med leverandører og interne specialister om design, '
        'opbygning og test (FAT/SAT)',
        'Teknisk dokumentation og ændringer efter GMP-krav, kvalificering '
        '(IQ/OQ) og Change Control',
        'Sparring med automations- og procesingeniører om styringer og '
        'rengøringscyklusser',
        'Solid teknisk baggrund med overblik og tekniske detaljer i en '
        'koordinerende nøglerolle',
        'Relevant teknisk uddannelse som ingeniør (maskin, proces, '
        'automation eller kemi) eller lignende',
        'GMP-erfaring og forståelse for dokumentation, risikostyring og '
        'kvalificering i et reguleret miljø',
        'Samarbejde og koordinering på tværs af tekniske fagområder: '
        'Process, CIP, Automation, Mechanical og Utilities',
        'Kendskab til ABB 800xA og Siemens S7 1500 vil være en fordel',
        'Kommunikativ arbejdsstil på både dansk og engelsk, proaktiv og '
        'struktureret',
    ]
    EVID = [
        'Tværfaglig koordinering er afprøvet i skala: 25 specialister på '
        'tværs af engineering, indkøb og anlæg hos Novo Nordisk 2022-2024, '
        '14 mand på entrepriser hos Ventek-Air 2022, og to sideløbende '
        'organisationer holdt sammen om én plan i Data Power fra 2024. '
        'Grænsefladerne kortlægges i en fælles tabel i uge 1.',
        'PRINCE2-certificeret projektleder, og strukturen er brugt på 37 '
        'samtidige CAPEX-projekter (Novo Nordisk 2022-2024) og 11 '
        'parallele anlægsprojekter (Ventek-Air 2022). Fast rytme med '
        'tavlemøder og opfølgning, så planen holder, når projekterne '
        'skifter retning undervejs.',
        'Fra specifikation til aflevering i 11 anlægsprojekter (Ventek-Air '
        '2022), og idriftsættelse af anlæg under GMP i 37 CAPEX-projekter '
        '(Novo Nordisk 2022-2024). I ELOHVAC 2023-2026 og Data Power fra '
        '2024 har det tekniske ansvar stået helt frem til '
        'driftsoverdragelsen hos kunden.',
        'Som teknisk samlingspunkt er specialister, leverandører og drift '
        'samlet om samme overblik: 25 specialister hos Novo Nordisk, '
        'leverandører og underentreprenører i 11 entrepriser, og QA i '
        'GMP-fasen med nul kritiske afvigelser ved afleveringen i 2024.',
        'GMP, FDA og EMA var rammen om 37 CAPEX-projekter med '
        'månedsrapportering til ledelse og bygherre (Novo Nordisk '
        '2022-2024). Tids- og kvalitetsmål er fulgt i samme overblik som '
        'fremdrift, økonomi og risici, og afleveringen stod med nul '
        'kritiske afvigelser.',
        'Koordinering på tværs af fag er hverdagen: CIP/SIP-anlæg, '
        'procesrør og instrumentering i GMP-commissioning (Novo '
        '2022-2024), el, ventilation og klima i service og entrepriser '
        '(ELOHVAC 2023-2026), og SCADA og PLC i 24/7-driften hos Biofos '
        '2017-2022.',
        'Udarbejdelse og review af URS, funktionsbeskrivelser, P&ID’er '
        'og tekniske specifikationer er del af værktøjskassen, og '
        'leverandørers elektriske design og dokumentation er gennemgået, '
        'før noget gik videre. 11 anlægsprojekter gik fra specifikation '
        'til formel aflevering (Ventek-Air 2022).',
        'Risikovurdering med HAZID, FMEA, HAZOP og FTA i projektfasen, og '
        'tekniske grænseflader håndteret mellem engineering, indkøb og '
        'anlæg i 37 CAPEX-projekter (Novo Nordisk 2022-2024). Nybyg, '
        'ombyg og renovering kendes fra entrepriserne 2022-2026.',
        'FAT/SAT kørt med leverandører og specialister under GMP: '
        'kvalificering af anlæg fra design til test hos Novo Nordisk '
        '2022-2024 med nul kritiske afvigelser. Underentreprenører og '
        'leverandører er fulgt med KS og afleveringsdokumentation i 11 '
        'entrepriser (Ventek-Air 2022).',
        'Dokumentation og ændringer efter GMP-krav med sporbarhed fra '
        'krav til test: IQ/OQ/PQ på 37 leverancer (Novo Nordisk '
        '2022-2024), afvigelseshåndtering med A3 og 5xHvorfor, og '
        'KS-tjeklister med afleveringspakker i ELOHVAC 2023-2026.',
        'CIP/SIP-anlæg og rengøringscyklusser fra commissioningen hos '
        'Novo Nordisk 2022-2024, sparring med automationsingeniører og '
        'procesingeniører om styringer, SCADA og PLC i drift, og et '
        'PDCA-program, der gav 40 % lavere energiomkostninger. Månedlige '
        'mål og dashboards bygges i Power BI og med AI-værktøjer.',
        '20+ år fra værksted til projektledelse: elautoriseret '
        'maskinmester (LV/MV/HV, 2023), B.Tech i teknologiledelse og '
        'maskinteknik (2022) og elteknik (2003). Overblikket holdes med '
        'PRINCE2 og faste rapporter, og detaljen er fra hænderne i '
        'anlægget.',
        'B.Tech (EQF6), teknologiledelse og maskinteknik, 2017-2022, og '
        'el- og maskinteknisk design, elteknik (EQF6), 1999-2003. Dertil '
        'elautorisation LV/MV/HV (Sikkerhedsstyrelsen, 2023) og PRINCE2. '
        'Samme type teknisk uddannelse som ingeniør i maskin, proces '
        'eller automation, eller lignende.',
        'Grundlaget er Novo Nordisk 2022-2024: FAT/SAT, IQ/OQ/PQ og '
        'dokumentation under GMP, FDA og EMA med nul kritiske afvigelser '
        'ved aflevering. Risikostyring anvendt med HAZID og FMEA, og '
        'regulerede miljøer kendt fra 24/7-driften hos Biofos 2017-2022.',
        'Samarbejdet på tværs af fag har stået på i 20+ år: 25 '
        'specialister hos Novo Nordisk, 14 mand med underentreprenører '
        'hos Ventek-Air, og matrixledelse mellem to organisationer i Data '
        'Power fra 2024. De samme fagligheder samles om ét projekt her.',
        'Kendskab til ABB 800xA og Siemens S7 1500. Automationsarbejdet '
        'suppleres af SCADA og PLC i driften (Biofos 2017-2022), CTS/BMS '
        'fra Siemens og Schneider i projekter, og AI-coding til design af '
        'tekniske anlæg gennem Data Power fra 2024.',
        'Dansk som modersmål i skrift og tale, engelsk som arbejdssprog i '
        'internationale projekter siden 2017, og kommunikation i '
        'månedsrapporter til ledelse og bygherre (Novo Nordisk '
        '2022-2024). Struktur med PRINCE2 og faste rapporter, og '
        'opfølgning fra begyndelsen.',
    ]
    assert len(LABELS) == len(EVID) == len(KRAV) == 17
    for i, e in enumerate(EVID, 1):
        assert len(e) >= 110, (i, len(e))

    m.models_table('Krav og dokumentation · Engineering Responsible, '
                   'Andreasen & Elmgaard',
                   ('Krav i opslaget', 'Dokumentation'),
                   list(zip(LABELS, EVID)),
                   widths=(3400, 6946), compact=True)

    m.save(path, title='Shahram Ajloo · Ansøgning og CV · Engineering '
                       'Responsible, Andreasen & Elmgaard')
    return path


if __name__ == '__main__':
    out = build(OUT)
    print(out)
