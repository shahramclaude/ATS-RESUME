#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Afdelingsleder til Infra Entreprise — Bravida, Brøndby (rmjob=12049).
Dansk opslag -> DANSK dokument (4 s.), standard masterdesign (brev 1, CV 2-3,
kravmatrix 4). TEMPLATE Gentofte-2027.

Bravida: Nordens førende tekniske totalleverandør, 13.000 medarbejdere (3.000
i DK), Nasdaq Stockholm, klimaneutral værdikæde 2045, værdier engagement/
ansvarlighed/egenkelhed, "ét Bravida". Afdeling 747 Infra Entreprise, Brøndby:
banetekniske anlæg, store kabelanlæg og ladeinfrastruktur, ofte som
totalentrepriser, primært fokus på jernbanen, i vækst. Kontakt: Afdelingschef
Jesper Kloster-Lund -> 'Kære Jesper Kloster-Lund,'. Samtaler løbende, først
januar 2027.

Bruger-bekræftelser (16.12.2026): jernbane/banetekniske anlæg = NEJ (aldrig
påstået som erfaring; står kun som afdelingens opgaver), store kabelanlæg =
JA, ladeinfrastruktur (entreprise/projekt) = JA. Profil-bekræftet: delvis
detailprojektering af højspændingskabeltracéer (ikke hele tracéet), indkøb og
forhandling til kabelprojekter, ladestandere generelt uden specs, pendling
Måløv-Kalundborg i to år, rejsevillighed. Afgrænsninger: jernbaneprojekter,
jernbanespecifikke regelsæt, svensk, specs på lade-/kabelprojekter.

STIL (3/3 mod #486): register "Drift og vækst", åbning A (Placeringen: det
afgørende afgøres et andet sted end på pladsen), struktur Ordlisten (seks
ord, opgaven består af: Drift · Menneskerne · Strukturen · Væksten ·
Ét Bravida · Fællesskabet). Kulturudtryk 16/16 fra
jd/Bravida_AfdelingslederInfraEntreprise_kultur.txt. 15 krav -> 15 rækker,
alle >= 110 tegn med tal. Ingen em dash, ingen 'for at sikre', ingen
kandidat-først åbning, varieret sætningslængde.
"""
import os
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Shahram_Ajloo_Gentofte_DriftslederEjendomme_2027.docx')
OUT = os.path.join(ROOT, 'output',
                   'Shahram_Ajloo_Bravida_AfdelingslederInfraEntreprise.docx')
NAME = 'SHAHRAM AJLOO'
CONTACT = ('+45 93 99 95 14 · ajlooshahram@gmail.com · '
           'linkedin.com/in/shahramajloo · Måløv')
BANNER_LETTER = 'BRAVIDA · AFDELINGSLEDER TIL INFRA ENTREPRISE'
BANNER_RESUME = 'AFDELINGSLEDER · INFRA ENTREPRISE · DRIFT OG ENTREPRISER'

KRAV = [l.strip() for l in open(
    os.path.join(ROOT, 'jd', 'Bravida_AfdelingslederInfraEntreprise_krav.txt'),
    encoding='utf-8') if l.strip() and not l.startswith('#')]
assert len(KRAV) == 15, len(KRAV)


def build(path):
    m = MasterDoc(TEMPLATE, lang='da-DK')
    m.header_banner(NAME, BANNER_LETTER,
                    'Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · '
                    'linkedin.com/in/shahramajloo')
    m.meta('16. december 2026')
    m.meta('Bravida · Infra Entreprise (afd. 747) · Brøndby')
    p = m._p(spacing_after=80, line=260, justify=False)
    m._run(p, 'Ansøgning som Afdelingsleder til Infra Entreprise',
           bold=True, color='1A1A1A')
    m.para('Kære Jesper Kloster-Lund,', after=8, line=236)

    def lp(text, after=52):
        return m.para(text, after=after, line=236)

    # ------------------------------------------------------------- side 1
    # åbning A (Placeringen) + struktur Ordlisten (seks ord fra opgaven)
    lp('Det afgørende i en afdeling i vækst bliver sjældent truffet dér, '
       'hvor arbejdet står. Det bliver truffet ugerne før: i fordelingen '
       'af otte projektledere, i den status, hvor nogen tør sige, at '
       'fremdriften halter, og i den aftale, der skærer en dyr post ud af '
       'budgettet, før den løber. I Infra Entreprise i Brøndby ligger det '
       'overordnede driftsmæssige ansvar for afdelingens projekter '
       'derfor et andet sted end på pladsen, og netop dér vil jeg lægge '
       'arbejdet. I leder efter en leder, der kan holde drift, mennesker '
       'og entrepriser i samme hånd; det har jeg gjort før, bare uden '
       'banen som hverdag.')

    lp('Drift. Projekterne drives sikkert og effektivt med god forretning '
       'for øje, og tallene bagved kender jeg fra begge sider: fremdrift, '
       'økonomi, kvalitet og sikkerhed i fast rytme på 37 CAPEX-projekter '
       'hos Novo Nordisk og 11 samtidige anlægsprojekter hos Ventek-Air. '
       'I egne entrepriser sad økonomien i samme hånd som planlægningen, '
       'fra tilbud til aflevering, med P&L, akkordbreve og dækningsgrad '
       'pr. projekt. Sikkerheden er ikke en rubrik: LOTO, APV og '
       'risikovurdering før pladsopstart, og nul kritiske afvigelser i '
       'de aftaler, der blev fulgt.')

    lp('Menneskerne. Personaleansvaret for afdelingens ca. 8 '
       'medarbejdere er den del af jobbet, der afgør resten. '
       'Projektledere og entrepriseledere bærer hver deres entreprise, '
       'og som den nærmeste sparringspartner skal jeg med, når '
       'problemerne bliver komplekse, og trække mig, når de selv har fat '
       'i den. Jeg har ledet elektrikere og lærlinge i skiftende '
       'byggepladser, 14 mand i anlægsdriften og 25 specialister på '
       'tværs af fag i Kalundborg, og jeg ved, at fordeling af arbejde '
       'og udvikling af mennesker er to forskellige ledelsesopgaver.')

    lp('Strukturen. I beder om en leder, der kan sætte dit præg på '
       'struktur, processer og ledelse i en afdeling i vækst, og om '
       'nogen, der kan skabe struktur, retning og resultater sammen med '
       'dygtige kolleger. Præget er sat før: 5S og Standard Work på '
       'værksted og lager hos Biofos, KS-tjeklister og beslutningslog '
       'med ejer og frist i egne projekter, og dashboards i Power BI, '
       'hvor alle læser de samme tal. Når noget kan automatiseres, gør '
       'jeg det, og Python med Claude API gav over 40 % '
       'produktivitetsløft i tilbuds- og planlægningsarbejdet.')

    lp('Væksten. At stå i spidsen for driften i en afdeling i vækst '
       'forudsætter, at man selv har bygget noget. Afdelingen er i vækst '
       'med en solid projektportefølje foran sig, og porteføljen skal '
       'bæres af processer, der holder, og af tilbud, der vinder. Egne '
       'virksomheder gav begge dele: kalkulation og forhandling i '
       'ELOHVAC frem til 2026, kundeløsninger bygget fra nul i Data '
       'Power, og idéer til forretningsudvikling, der blev til '
       'faktiske aftaler. Den medindflydelse, I giver, er reel, '
       'fordi '
       'afdelingen stadig tegner sine egne rammer, og jeg har været '
       'nytænkende og initiativrig nok til at gøre det samme to gange '
       'før.')

    lp('Ét Bravida. Afdelingens primære fokus er jernbanen. Jernbane er '
       'en branche, hvor reglerne skifter fra projekt til projekt, og '
       'hvor kvaliteten lægges i aftalerne, inden arbejdet begynder. Og '
       'opgaverne ligger, hvor I selv har peget: banetekniske anlæg, '
       'store kabelanlæg og ladeinfrastruktur, udført ofte som '
       'totalentrepriser. Kabelanlæg og ladeinfrastruktur har jeg '
       'selv haft inde i entrepriserne, fra kalkulation til indkøb og '
       'aflevering. Ressourceplanlægning bliver hverdagen, når '
       'kollegerne sidder i Jylland og projekterne ligger over hele '
       'landet, så vi lykkes sammen som ét Bravida på tværs, og turen '
       'over Storebælt er en del af den aftale, jeg siger ja til.')

    lp('Fællesskabet. Kulturen I beskriver, med frihed under ansvar og '
       'stor tillid til din faglighed, er den, jeg har arbejdet i hos '
       'Biofos, hvor skiftet holdt anlægget kørende uden at nogen stod '
       'og holdt i hånden. Et stærkt kollegialt fællesskab og et bredt '
       'netværk på tværs af Bravida genkender jeg fra måden, teams '
       'sættes sammen på: 25 specialister på tværs af fag holdt samme '
       'plan i Kalundborg. Under det hele ligger opgaven, som I kalder '
       'den: samfundskritisk infrastruktur med egne tekniske '
       'standarder og regelsæt. Og bag det hele står jeres løfte, En '
       'god bygning gør forskellen.')

    lp('Der er løbende samtaler, og I inviterer først til januar på '
       'grund af jul og nytår. Jeg hører gerne fra jer, når kalenderen '
       'åbner.', after=44)

    m.para('Med venlig hilsen', after=0, line=236)
    m.para('Shahram Ajloo', after=0, line=236)

    # ------------------------------------------------------------- side 2-3
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, 'PROFIL')
    m.para('Afdelingsledelse i en entrepriseafdeling er tre ting i samme '
           'hånd: drift af tunge entrepriser, ledelse af de '
           'projektledere, der bærer dem, og den struktur, der holder '
           'hverdagen sammen. Baggrunden er 20+ år med anlægsprojekter, '
           'el-entrepriser fra kalkulation til aflevering og teams '
           'ledet fra 5 til 25 mand.',
           after=32)
    m.para('Driften er målt i tal: 37 CAPEX-projekter hos Novo Nordisk, '
           '11 samtidige anlægsprojekter hos Ventek-Air og egne '
           'entrepriser med fuldt P&L frem til 2026. Strukturen kommer '
           'fra 5S, Standard Work og PDCA, og forretningssans fra '
           'tilbud, dækningsgrad og kundeløsninger, der blev til '
           'aftaler.', after=32)

    m.section('OPGAVER OG LØSNINGSFOKUS')
    m.bullet('Driften samlet ét sted',
             'Fremdrift, økonomi, kvalitet og sikkerhed følges i samme '
             'status på 37 projekter med 2-10 mio. kr. i hver '
             'projektmappe og på 11 entrepriser med KS fra første uge. '
             'Beslutninger logges med ejer og frist, så ingen '
             'forsvinder mellem møderne.', after=14)
    m.bullet('Personaleansvar for otte medarbejdere',
             'Projektledere og entrepriseledere med 1:1, MUS og teknisk '
             'sparring som fast rytme. Erfaringen er 5 elektrikere og 3 '
             'lærlinge (ELOHVAC), 14 mand (Ventek-Air) og 25 '
             'specialister på tværs af fag (Novo Nordisk).', after=14)
    m.bullet('Sparring med Afdelingschefen',
             'Strategisk og kommerciel sparring prøvet i egen '
             'virksomhed med budget, likviditet og timepris, og i '
             'månedsrapporter til ledelse og bygherre på 37 projekter. '
             'Formandskab for styregrupper, hvor beslutninger tages '
             'med tal på bordet.', after=14)
    m.bullet('Processer, systemer og arbejdsgange',
             '5S og Standard Work fra Biofos, KS-tjeklister og '
             'beslutningslog i egne entrepriser, tavlemøder med '
             'flaskehalsanalyse og dashboards i Power BI. '
             'Automatisering med Python og Claude API gav over 40 % '
             'produktivitetsløft.', after=14)
    m.bullet('Ressourceplanlægning på tværs',
             'Kapacitetsstyring for 14 mand og underentreprenører i ét '
             'skema, matrixledelse mellem to organisationer med én '
             'samlet plan i Data Power, og tværgående samarbejde med '
             'specialister fra hele huset. Pendling Måløv-Kalundborg '
             'i to år.', after=14)
    m.bullet('Entreprisestyring og økonomi',
             'Kalkulation, AB 18, akkordbreve, opmåling og '
             'dækningsgrad pr. projekt fra egne el-entrepriser '
             '2023-2026, herunder totalentreprise med '
             'underentreprenører. Store kabelanlæg og ladeinfrastruktur '
             'er fulgt fra kalkulation til aflevering.', after=14)
    m.bullet('Sikkerhed i samfundskritisk infrastruktur',
             'LOTO, APV og risikovurdering før pladsopstart, nul '
             'kritiske afvigelser i 37 leverancer under GMP, og '
             '24/7-drift på Lynetten med nærved-hændelser i '
             'skifteholdsrunder. Regler følges, fordi anlægget kører '
             'bagefter.', after=14)
    m.bullet('De første 90 dage',
             'Uge 1: møder med de otte medarbejdere, afdelingschefen og '
             'de vigtigste samarbejdspartnere. Dag 30: status på '
             'fremdrift, økonomi, kvalitet og sikkerhed pr. projekt. '
             'Dag 60: ressourceplan og proceskort på bordet. Dag 90: '
             'første samlede driftsgennemgang.', after=14)

    m.section('ERFARING')
    m.job('CTO for AI-afdelingen og elautoriseret maskinmester '
          '(el-teknik og ventilation)',
          'Data Power Consultant ApS · København · 2024 – nu '
          '(sideløbende)',
          scope='AI-afdeling 4-10 personer · el, service og entreprise '
                'med fuldt P&L-ansvar')
    m.bullet('Ansvaret',
             'AI- og AI coding-afdelingen på 4-10 personer, el-teknik '
             'og ventilation med entreprise og P&L, samt 5 elektrikere '
             'og 3 lærlinge i drift og projekter.', after=10)
    m.bullet('Værktøjet',
             'AI-assisteret udvikling med skriftlige standarder for, '
             'hvornår output godkendes, og AI-coding til design af '
             'tekniske anlæg, hvor fagligheden validerer før kunden '
             'ser noget.', after=10)
    m.bullet('Ledelsen',
             'To organisationer i samme plan: aftaler om rækkefølge, '
             'KPI-rapportering i fast kadence og udvikling af '
             'medarbejdere, der aldrig har siddet i samme rum hver '
             'dag.', after=10)
    m.job('Ejer, teknisk direktør og elautoriseret maskinmester',
          'ELOHVAC ApS · København · maj 2023 – nov. 2026 '
          '(virksomheden lukket)',
          scope='El, service og entreprise · fuldt P&L-ansvar')
    m.bullet('Ansvaret',
             'Tilbud og beregning, planlægning, materialestyring, '
             'underentreprenører, KS og afleveringsdokumentation i '
             'projekter fra nybyg til renovering. Akkordbreve, '
             'opmåling og regulering af mer- og mindrearbejde.', after=10)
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
             'kritiske afvigelser ved aflevering; CIP/SIP-anlæg, '
             'tanke, procesrør og instrumentering idriftsat og testet.',
             after=10)
    m.bullet('Forbedringen',
             'PDCA-program, der gav 40 % lavere energiomkostninger; A3, '
             '5xHvorfor og Ishikawa til rodårsag; SAP til økonomi, '
             'aktiv og omkostning.', after=10)
    m.job('Projekt- og værkstedsleder',
          'Ventek-Air · København · jan. 2022 – nov. 2022',
          scope='11 anlægsprojekter, DKK 2-10 mio. · 14 mand')
    m.bullet('Leverancerne',
             '11 samtidige anlægsprojekter fra specifikation til '
             'formel aflevering, med kapacitets- og fremdriftsstyring '
             'for 14 mand og underentreprenører.', after=10)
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
    m.bullet('Entreprisestyring og økonomi',
             'AB 18, kalkulation, akkordbreve, dækningsgrad, P&L, '
             'tilbud, KS og aflevering, RACI, PRINCE2 og '
             'risikostyring.', after=10)
    m.bullet('El-teknik og infrastruktur',
             'El-entrepriser, kabelanlæg og føringsveje, '
             'ladeinfrastruktur, LV/MV/HV, solcelleanlæg, ABA/ABV og '
             'DS/HD 60364.', after=10)
    m.bullet('Drift og sikkerhed',
             '24/7-drift, LOTO, APV, PDCA, 5S, Standard Work, GMP, '
             'FAT/SAT og IQ/OQ/PQ samt nærved-hændelser.', after=10)
    m.bullet('Ledelse af projektledere',
             'Situational Leadership, 1:1 og MUS, DISC, Tuckman, OKR, '
             'styregrupper og matrixledelse mellem to organisationer.',
             after=10)
    m.bullet('Systemer og data',
             'Power BI, Python, Claude Code og Claude API, SAP som '
             'daglig bruger siden 2017, SCADA og PLC fra driften.',
             after=10)
    m.bullet('Sprog og praktisk',
             'Dansk (modersmål), engelsk (professionelt, arbejdssprog '
             'siden 2017), persisk (modersmål). Bopæl Måløv. Kørekort '
             'B (manuelt gear).', after=10)

    # ------------------------------------------------------------- side 4
    m.page_break()
    LABELS = [
        'Overordnet driftsmæssigt ansvar for afdelingens projekter, '
        'herunder fremdrift, økonomi, kvalitet og sikkerhed',
        'Personaleledelse af afdelingens ca. 8 medarbejdere, bl.a. '
        'projektledere og entrepriseledere',
        'Teknisk og strategisk sparring med projektlederne, når '
        'projekternes problemstillinger bliver komplekse',
        'Sparring med Afdelingschefen om afdelingens strategiske og '
        'kommercielle udvikling',
        'Udvikling af processer, systemer og arbejdsgange, der skaber '
        'struktur og overblik i driften',
        'Ressourceplanlægning og samarbejde på tværs af Bravidas '
        'afdelinger, så vi lykkes sammen som ét Bravida',
        'Ledererfaring fra tunge entrepriser inden for anlæg eller '
        'infrastruktur',
        'Solid erfaring med el-entrepriser eller totalentrepriser '
        'inden for anlæg og infrastruktur',
        'El-teknisk baggrund som fx el-installatør, ingeniør eller '
        'maskinmester',
        'Driftsmæssig erfaring kombineret med kommerciel forståelse '
        'og stærk forretningssans',
        'Erfaring med personaleledelse som afdelingsleder, '
        'projektchef eller projektleder med personaleansvar',
        'Struktureret og god til at skabe systemer, overblik og faste '
        'rammer',
        'Nytænkende, initiativrig og med lyst til at tage '
        'driftsmæssigt ansvar og præge afdelingens udvikling',
        'Kunne håndtere projekter over hele landet med base i Brøndby '
        'og rejse over Storebælt',
        'Bidrage med nye idéer til forretningsudvikling og den '
        'struktur, der bærer projekter og udvikling videre',
    ]
    EVID = [
        'Fremdrift, økonomi, kvalitet og sikkerhed fulgt i fast rytme '
        'på 37 CAPEX-projekter med månedsrapportering (Novo Nordisk '
        '2022-2024), 11 samtidige anlægsprojekter med KS (Ventek-Air '
        '2022) og fuldt P&L i egne entrepriser (ELOHVAC 2023-2026).',
        'Personaleansvar i tre roller: 5 elektrikere og 3 lærlinge '
        '(ELOHVAC 2023-2026), 14 mand i anlægsdriften (Ventek-Air '
        '2022) og 25 specialister på tværs af fag (Novo Nordisk '
        '2022-2024); 1:1 og MUS som fast rytme.',
        'Teknisk sparring prøvet på 37 samtidige projekter med 25 '
        'specialister fra engineering, indkøb og anlæg (Novo Nordisk '
        '2022-2024), hvor komplekse problemstillinger blev løst i '
        'styregruppe med beslutningslog og ejer pr. beslutning.',
        'Strategisk og kommerciel sparring fra egen virksomhed med '
        'budget, likviditet og timepris (ELOHVAC 2023-2026) samt '
        'månedsrapporter til ledelse og bygherre på 37 projekter med '
        'DKK 2-10 mio. pr. projekt (Novo Nordisk 2022-2024).',
        '5S og Standard Work fra Biofos (2017-2022), KS-tjeklister og '
        'beslutningslog med ejer og frist i egne entrepriser, '
        'dashboards i Power BI samt automatisering i Python og Claude '
        'API med over 40 % produktivitetsløft.',
        'Kapacitetsstyring for 14 mand og underentreprenører i ét '
        'skema (Ventek-Air 2022), matrixledelse mellem to '
        'organisationer med én samlet plan (Data Power 2024-nu) og '
        'pendling Måløv-Kalundborg gennem to år.',
        'Fuldt ansvar i egne entrepriser med underentreprenører, '
        'akkordbreve og dækningsgrad (ELOHVAC '
        '2023-2026) samt 11 anlægsprojekter fra specifikation til '
        'aflevering med sikkerhedsdokumentation (Ventek-Air 2022).',
        'Elautoriseret maskinmester LV/MV/HV (Sikkerhedsstyrelsen '
        '2023) med egne el-entrepriser 2023-2026, totalentreprise og '
        'AB 18 med regulering af mer- og mindrearbejde, og '
        'detailprojektering af kabeltracéer samt indkøb til '
        'kabelprojekter.',
        'El- og maskinteknisk design (EQF6, Tehran Technical '
        'University 1999-2003), B.Tech i teknologiledelse og '
        'maskinteknik (2017-2022) og dansk elautorisation LV/MV/HV '
        'som elautoriseret maskinmester (Sikkerhedsstyrelsen 2023).',
        'Drift fra 24/7-anlægget på Lynetten (2017-2022) kombineret '
        'med forretningssans fra eget P&L, tilbud og dækningsgrad '
        '(ELOHVAC 2023-2026); PDCA-programmet gav 40 % lavere '
        'energiomkostninger hos Novo Nordisk (2022-2024).',
        'Personaleledelse i tre skalaer: 12 mand i '
        'produktionsteamet (ARJ 2003-2010), 5 elektrikere og 3 '
        'lærlinge (ELOHVAC 2023-2026) og 14 mand på anlæg (Ventek-Air '
        '2022), alle med planlægning, 1:1 og MUS.',
        'Beslutningslog med ejer og frist, RACI på grænseflader, '
        'tavlemøder med flaskehalsanalyse og 30-60-90-dagesplan med '
        'milepæle; PRINCE2-certificeret projektleder (AXELOS) og '
        'daglig bruger af SAP siden 2017.',
        'AI-assisteret tilbudsberegning, tidsplaner og '
        'KPI-dashboards bygget i Python og Claude API med dokumenteret '
        'over 40 % produktivitetsløft; egen virksomhed etableret og '
        'drevet fra 2023 med kunder bygget fra nul.',
        'Pendling Måløv-Kalundborg gennem to år og rejser på 80-100 '
        'dage om året i Europa som bekræftet vilkår (2016-2017); '
        'arbejdsdage ude på projekterne og ture over Storebælt er '
        'den hverdag, der står i opslaget.',
        'Kundeløsninger bygget fra nul til produktion i Data Power '
        '(2024-nu), tilbud der vandt opgaver i ELOHVAC (2023-2026) '
        'og idéer omsat til faktiske aftaler i egen virksomhed med '
        'over 40 % løft i planlægningsarbejdet.',
    ]
    assert len(LABELS) == len(EVID) == len(KRAV) == 15
    for i, e in enumerate(EVID, 1):
        assert len(e) >= 110, (i, len(e))

    m.models_table('Krav og dokumentation · Afdelingsleder til Infra '
                   'Entreprise, Bravida',
                   ('Krav i opslaget', 'Dokumentation'),
                   list(zip(LABELS, EVID)),
                   widths=(3400, 6946), compact=True)

    m.save(path, title='Shahram Ajloo · Ansøgning og CV · '
                       'Afdelingsleder til Infra Entreprise, Bravida')
    return path


if __name__ == '__main__':
    out = build(OUT)
    print(out)
