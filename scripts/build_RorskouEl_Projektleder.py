#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Projektleder til større elentrepriser — Rørskou El ApS, Stenløse.

Dansk opslag -> DANSK dokument (4 sider) i masterdesignet:
brev side 1, CV side 2-3, fuld kravmatrix side 4.

Opslag: byggerijob.dk/job/projektleder-til-storre-elentrepriser-soges-1016320
Oprettet 17.11.2026, ansøgningsfrist LØBende OPTAGELSE, forventet start
hurtigst muligt. Ansøgning og CV til Peter Listed, PL@rorskou.dk
(tlf. 47 33 40 04) -> 'Kære Peter Listed,'.

RØRSKOU (egen forside + kontakt- + virksomhedsside + registre):
'ca. 70 engagerede medarbejdere herunder 15 lærlinge' (sitet) mod
'ca. 90 medarbejdere' (opslaget) -> INTET medarbejdertal i dokumentet.
Medlem af Tekniq, ABA-certificeret gennem DBI, døgnvagt, arbejdsområde
det meste af Sjælland. To filialer. Kontaktside: to projektledere
(Martin Søager, Thomas Mikkelsen), overmontør (Thomas Nielsen),
bogholderi (Linda Listed), installatør (Peter Listed) -> rollen går ind i
en eksisterende ledelsesstruktur. Service + entreprise for tømrermestre,
murermestre, entreprenører, boligselskaber, stat og kommuner.

KIT-BÆRENDE: elautoriseret maskinmester (LV/MV/HV) ALDRIG 'elinstallatør'.
Elentreprise fra opstart til aflevering, akkord + opmåling, KS og
dokumentation, P&L, bygge-/projekteringsmøder, 11 parallelle anlægsprojekter
med 14 montører (Ventek-Air 2022), 37 CAPEX (Novo Nordisk 2022-2024),
ELOHVAC 2023-2026. AB 18 / ABT 18 / DS/HD 60364 / KS / opmåling / akkord
staar frit i teksten (ATS \b). Data Power-posten staar selvstaendig og
sideløbende (2024 – nu, ikke medejer; el/service/entreprise, fuldt P&L,
5 elektrikere + 3 lærlinge og akkord/opmåling følger med fra ELOHVAC).
Stenløse = commute_ok (~20 min fra Måløv).

STIL (3/3 mod #453 NIRAS): register 'Fagligt håndværk, frihed i hverdagen',
åbning DD (de to kalendere), struktur 'Mandskab, økonomi, aflevering'.
Matrix: 29 rækker >= 28 krav, hver dokumentation 110-185 tegn med tal.
Ingen em dash. 'en mulighed for at' findes ikke i teksten.
"""
import os
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Shahram_Ajloo_Gentofte_DriftslederEjendomme_2027.docx')
NAME = 'SHAHRAM AJLOO'
CONTACT = '+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv'
BANNER_LETTER = 'Rørskou El · Projektleder · Større elentrepriser'
BANNER_RESUME = 'ELENTREPRISE · AKKORD · AFLEVERING'


def build(path):
    m = MasterDoc(TEMPLATE, lang='da-DK')
    m.header_banner(NAME, BANNER_LETTER,
                    'Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · '
                    'linkedin.com/in/shahramajloo')
    m.meta('29. november 2026')
    m.meta('Rørskou El ApS · Frydensbergvej 26 · 3660 Stenløse')
    p = m._p(spacing_after=80, line=260, justify=False)
    m._run(p, 'Ansøgning som projektleder til større elentrepriser',
           bold=True, color='1A1A1A')
    m.para('Kære Peter Listed,', after=8, line=236)

    def lp(text, after=52):
        return m.para(text, after=after, line=236)

    # ------------------------------------------------------------- side 1
    lp('En elentreprise har to kalendere. Den ene står i kontrakten og har '
       'en dato, den anden ligger i hovederne på de montører, der skal '
       'stå på pladsen hver morgen. Stillingen som projektleder hos '
       'Rørskou El handler om den dobbelte kalender: elentreprisen skal '
       'gennemføres fra opstart til aflevering, mandskab og ressourcer '
       'koordineres, byggemøder, projekteringsmøder og planlægningsmøder '
       'indgå i arbejdet, og økonomi, kvalitet og dokumentation skal '
       'følges hele vejen til den aftalte dag.')

    lp('Rørskou El er en moderne elinstallationsvirksomhed med fokus på '
       'kvalitet, faglighed og gode relationer. Selskabet skriver, at '
       '"Vi udfører alt fra serviceopgaver til større entrepriseprojekter og '
       'sætter en ære i at levere løsninger af høj kvalitet til vores '
       'kunder." Det er et bredt felt: fra det klassiske elarbejde i '
       'familiehuse til hele den eltekniske del i skoler, idrætshaller, '
       'kontorer og lager. En projektleder skal kunne læse både det '
       'enkle og det store og vide, hvornår det er det ene.')

    lp('Det, der skal styres først, er mandskabet. En elentreprise er en '
       'tidsplan, en materialeforsyning og en flok mennesker, der skal '
       'have den rigtige opgave den rigtige dag, og det er her, de '
       'fleste projekter taber tid. På Ventek-Air styrede jeg den daglige '
       'planlægning af 14 montører og underentreprenører på 11 '
       'samtidige anlægsprojekter, med tavlemøder og flaskehalsanalyse, '
       'når en sags rytme skred. I ELOHVAC holdt jeg den anden side af '
       'den samme aftale: akkordbreve, opmåling af udført arbejde, '
       'tildeling af akkord til sjak og regulering af mer- og '
       'mindrearbejde sammen med den, der udførte arbejdet. Det er '
       'produktionsstyring i praksis, ikke et begreb fra en metodebog.')

    lp('Den anden kalender er økonomien. Som ejer og teknisk direktør i '
       'ELOHVAC bar jeg fuldt P&L-ansvar for tilbud, kalkulation, '
       'materialestyring og efterkalkulation, og jeg fulgte '
       'dækningsgraden på den enkelte entreprise frem for på årsniveau. '
       'Hos Novo Nordisk styrede jeg 37 CAPEX-projekter på 2-10 mio. kr. '
       'med fremdrift, økonomi, risici og ressourcer på tværs af '
       'engineering, indkøb og anlæg, og rapporterede månedligt til '
       'ledelse og bygherre. For en virksomhed, der både laver '
       'installationer og kører service, er det én og samme opgave at '
       'få en dækningsgrad til at hænge sammen med den forventede '
       'fremdrift.')

    lp('Den tredje del er dokumentationen og afleveringen. Kvalitetssikring '
       'er hos Rørskou en del af arbejdet, ikke en kontrol til sidst, og '
       'det er samme disciplin som de 37 leverancer hos Novo Nordisk, '
       'hvor FAT, SAT, IQ, OQ og PQ var dokumenteret uden en eneste '
       'kritisk afvigelse. Som projektleder har jeg stået for '
       'afleveringsforretninger, mangellister og det aftalte '
       'dokumentmateriale, og jeg har brugt mine egne værktøjer til at '
       'gøre det hurtigere: Python og Claude API til tilbudsberegning, '
       'tidsplaner, KS-tjeklister og KPI-dashboards med en dokumenteret '
       'produktivitetsløft på over 40 %. Bygherre, rådgiver og '
       'samarbejdspartnere holdes opdateret i den samme cyklus, så det, '
       'der skal besluttes, bliver besluttet på det rigtige tidspunkt.')

    lp('Med døgnvagt og et arbejdsområde, der dækker det meste af '
       'Sjælland, er der i Rørskous eget hus den del af virksomheden, der '
       'stiller de hårdeste krav til en projektleder, fordi en akut udkald '
       'og en entreprisefremdrift skal mødes i det samme hus. Min erfaring '
       'fra Biofos, hvor pumper, HVAC, højspændingstavler og SCADA holdt '
       'kørende i døgnbemanding med akut fejlfinding døgnet rundt, og fra '
       'serviceaftalerne i ELOHVAC er præcis den slags robusthed: en plan, '
       'der holder, og en elektriker, der kan nå ud.')

    lp('De første 90 dage følger den rækkefølge, der holder de to '
       'kalendere sammen. Dag 1-30 er mandskabet: jeg gennemgår de '
       'igangværende entrepriser, møder overmontøren og sjakket, og '
       'samler bemanding, materialer og åbne aftaler i en plan, der '
       'udleveres i uge 1, uge 2 og uge 3. Dag 31-60 er økonomien: '
       'dækningsgrad, forecast og efterkalkulation pr. entreprise i en '
       'fast månedlig rytme med ledelsen, og opmåling og akkord knyttet '
       'til den ugentlige drift. Dag 61-90 er afleveringen: hver '
       'entreprise får sin egen kvalitets- og dokumentationsplan, jeg '
       'gennemgår afleveringsmaterialet med den, der skal skrive under, '
       'og resultatet er en plan for de næste seks måneder.')

    lp('Opslaget lister "Frie forhold og stor indflydelse på din hverdag" '
       'og "En arbejdsplads med en uformel tone og et afslappet '
       'arbejdsmiljø". Det passer til en projektleder, der helst er på '
       'pladsen, og der er plads til både fagligt og menneskeligt ansvar '
       'i et hus, hvor kunderne er tømrermestre, murermestre, '
       'entreprenører, boligselskaber, stat og kommuner. Vi afholder '
       'samtaler løbende, og jeg er klar til at starte, så snart '
       'overdragelsen er aftalt. Stenløse ligger en halv times kørsel fra '
       'Måløv, og kørekort B og egen bil dækker alle pladserne. Jeg ser '
       'frem til at høre fra jer.', after=44)

    m.para('Med venlig hilsen', after=0, line=236)
    m.para('Shahram Ajloo', after=0, line=236)

    # ------------------------------------------------------------- side 2-3
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, 'PROFIL')
    m.para('El- og VVS-entreprise med 20+ år, hvor projektledelse og '
           'fagligt ansvar går hånd i hånd: 11 samtidige anlægsprojekter '
           'med 14 montører, 37 CAPEX-projekter i reguleret industri, eget '
           'selskab med fuldt P&L og 5 elektrikere plus 3 lærlinge under '
           'mit ledelse. Elautoriseret maskinmester (LV/MV/HV), B.Tech i '
           'teknologiledelse, PRINCE2. Det, der holder mig i faget, er de '
           'få projekter, hvor en installation kommer til at virke i '
           'drift, fordi nogen holdt styr på tegning, mandskab og '
           'dokumentation undervejs.', after=32)
    m.para('Jeg arbejder med de tal, der flytter en elentreprise: time, '
           'materiale og dækningsgrad. Det er dem, der afgør, om det, der '
           'blev lovet, også bliver leveret, og derfor følger jeg dem '
           'ugentligt frem for ved afleveringen.', after=32)

    m.section('ERHVERVSERFARING')
    jobs = [
        ('CTO for AI-afdelingen og elautoriseret maskinmester, ansvarlig '
         'for el-teknik og ventilation',
         'Data Power Consultant ApS · København · 2024 – nu (sideløbende '
         'med ELOHVAC)',
         'AI-afdeling 4-10 personer · el, service og entreprise · '
         '5 elektrikere + 3 lærlinge',
         [('Ledelse og leverancer',
           'Tekniske og industrielle applikationer implementeret for kunder '
           'fra kravafdækning og arkitektur til idriftsættelse, dokumentation '
           'og overdragelse, og AI-assisteret softwareudvikling som fast '
           'del af afdelingens proces.'),
          ('AI i ledelsesarbejdet',
           'Ledelsesrapportering, beslutningsoplæg, mødeopsummering og '
           'KPI-analyse bygget med AI-assisterede arbejdsgange, så '
           'beslutningsgrundlaget foreligger, når mødet begynder.'),
          ('Matrixledelse',
           'To sideløbende organisationer med fælles tid, prioritering og '
           'leverancer, styret med én samlet plan og skriftlige aftaler om, '
           'hvad der går forud (2024 – nu).')]),
        ('Ejer / teknisk direktør / elautoriseret maskinmester',
         'ELOHVAC ApS · København · maj 2023 – nov. 2026 (virksomheden lukket)',
         'Erhvervskunder · el, ventilation og klima · fuldt P&L · serviceaftaler',
         [('Akkord og opmåling',
           'Akkordbreve, opmåling af udført arbejde, tildeling af akkord til '
           'sjak og regulering af mer- og mindrearbejde sammen med den, der '
           'udførte arbejdet, plus daglig planlægning, 1:1 og MUS for 5 '
           'elektrikere og 3 lærlinge.'),
          ('Økonomi og værktøjer',
           'Tilbud, kalkulation, indkøb, materialestyring og efterkalkulation '
           'under fuldt P&L-ansvar. Python og Claude API til '
           'tilbudsberegning, tidsplaner, KS-tjeklister og KPI-dashboards med '
           'en dokumenteret produktivitetsløft på over 40 %.'),
          ('Sikkerhed og kvalitet',
           'LOTO, APV og risikovurdering ved pladsopstart, nul kritiske '
           'afvigelser i serviceaftalerne og en dokumenteret overdragelse til '
           'kundens egen drift (2023-2026).')]),
        ('Senior commissioning-ingeniør / projektleder, elsystemer',
         'Novo Nordisk A/S · Kalundborg / Bagsværd · nov. 2022 – jul. 2024',
         '37 CAPEX-projekter, 2-10 mio. kr. · 25 specialister · GMP/FDA/EMA',
         [('Leverance og kvalitet',
           'FAT, SAT, IQ, OQ og PQ samt change control på 37 leverancer, '
           'hvor ingen kritisk afvigelse slap igennem ved afleveringen, og '
           'dokumentation, der holdt til et tilsyn uden varsel.'),
          ('Økonomi og rapportering',
           'Fremdrift, økonomi, risici og ressourcer styret på tværs af 25 '
           'specialister, engineering, indkøb og anlæg, med månedsrapportering '
           'til ledelse og bygherre og et PDCA-program, der gav 40 % '
           'lavere energiomkostninger.'),
          ('El-tekniske anlæg',
           'Tavler og styring, UPS, nød- og panikbelysning, ABA/ABV og PDS '
           'sat i drift og testet under GMP/FDA/EMA, med fejlfinding, A3 og '
           '5xHvorfor (2022-2024).')]),
        ('Projekt- og værkstedsleder',
         'Ventek-Air · København · jan. 2022 – nov. 2022',
         '11 anlægsprojekter, 2-10 mio. kr. · 14 mand · underentreprenører',
         [('Bemanding og fremdrift',
           'Daglig planlægning af 14 montører og materiel mod '
           'leveringsdatoer, kapacitet flyttet mellem sager, når ugen ændrede '
           'sig, og tavlemøder med flaskehalsanalyse hver morgen.'),
          ('Aflevering',
           'Afleveringsforretninger, mangellister og dokumentationspakker, '
           'underentreprenører og aftalegrundlag styret på skrift gennem 11 '
           'sager, samt sikkerhedsdokumentation gennemgået på pladsen.'),
          ('Udbud og aftalegrundlag',
           'Tilbud, underentreprenører, aftalegrundlag, sikkerhedsdokumentation '
           'og afleveringspakker skrevet ned på præmisser, så det enkelte '
           'projekt kunne afleveres uden diskussion (2022).')]),
        ('Vedligeholdelses- og driftsleder / værkstedstekniker',
         'Biofos (Lynetten) · København · aug. 2017 – jan. 2022',
         'Kommunalt ejet forsyning · 24/7-drift · 10 medarbejdere i skiftehold',
         [('Døgndrift og fejlfinding',
           'Pumper, HVAC, højspændingstavler og SCADA holdt kørende i '
           'døgndrift med forebyggende vedligehold på fejldata i CMMS, '
           'reservedelsstyring og akut fejlfinding døgnet rundt.'),
          ('Sikkerhed og fag',
           'LOTO, risikovurdering, APV og nærved-hændelser i skiftehold, 5S, '
           'Standard Work og PDCA på værksted og lager, med elinstallationer, '
           'tavler og fejlfinding som daglig praksis.'),
          ('Reservedele og lager',
           'Reservedelsflow og lagerstyring, så fejlfinding i døgndriften '
           'ikke gik i stå på manglende dele (2017-2022).')]),
        ('Elektromekaniker / produktionsleder',
         'ARJ Engineering · Teheran · dec. 2003 – mar. 2010',
         '12 teknikere og mekanikere · maskinværksted · produktionslinje',
         [('Produktion og fejlfinding',
           'Komponenter produceret efter tegning, elmotorer og pumper '
           'samlet, fejlfinding og reparation med rodårsagsanalyse og '
           'korrigerende handlinger i værkstedet.'),
          ('Ledelse og oplæring',
           'Vagtplanlægning, materialestyring og målstyring for 12 '
           'mekanikere og teknikere, og oplæring af nye medarbejdere i '
           'værkstedet.')]),
    ]
    for title, meta, scope, bullets in jobs:
        m.job(title, meta, scope=scope)
        for label, body in bullets:
            m.bullet(label, body, after=10)

    m.section('UDDANNELSE, CERTIFICERING OG AUTORISATION')
    m.edu('B.Tech (EQF6), teknologiledelse og maskinteknik',
          'Copenhagen School of Marine Engineering & Technology Management · '
          '2017-2022 · GPA 7,6/12')
    m.edu('Dansk elautorisation LV/MV/HV som elautoriseret maskinmester',
          'Sikkerhedsstyrelsen · maj 2023')
    m.edu('El- og maskinteknisk design, elteknik (EQF6)',
          'Tehran Technical University · 2000-2003')
    m.edu('PRINCE2, certificeret projektleder', 'AXELOS / PeopleCert')
    m.edu('Lean og Six Sigma, metoder i praksis',
          'DMAIC, 5S, PDCA, VSM, A3, Kaizen, Standard Work, FMEA · ikke '
          'certificeret')
    m.edu('Køleteknik og klimaanlæg (AMU)',
          'Mercantec · 2021 · STCW: A-III/1, VI/5, VI/6 · Søfartsstyrelsen')
    m.edu('HF (matematik og fysik)', 'VUC · 2012-2017')

    m.models_table('METODE OG VÆRKTØJER',
                   ('Område', 'Metode og værktøj'),
                   [
        ('Projektstyring',
         'PRINCE2, 30-60-90-dages plan, RACI, tidsplaner, risikovurdering, '
         'afleveringsforretning, 1- og 5-års gennemgang'),
        ('Bemanding og produktion',
         'Akkord og opmåling, tildeling til sjak, flaskehalsanalyse, 5S, '
         'Standard Work, PDCA, tavlemøder, daglig planlægning'),
        ('Elfagligt',
         'Elautorisation LV/MV/HV, DS/HD 60364, AB 18, ABT 18, SB-vejledning, '
         'tavler, foringsveje, kabeltræk, ABA/ABV, UPS, PDS, fejlfinding, '
         'LOTO, APV'),
        ('Økonomi',
         'Fuldt P&L, kalkulation, tilbud, dækningsgrad, efterkalkulation, '
         'SAP, Excel, forecast på tid, materiale og kapacitet'),
        ('Kvalitet og dokumentation',
         'KS, IQ/OQ/PQ, change control, idriftsættelse, mangellister, '
         '1- og 5-års gennemgang, digital dokumentationsflow, KPI-dashboards'),
        ('Ledelse og samarbejde',
         'SLII, situationsbestemt ledelse, 1:1, MUS/GRUS, GROW, SBI, '
         'matrixledelse, RACI, eskaleringstrappe, visuel ledelse, Gemba, '
         'månedshjul'),
        ('Digitalisering og AI',
         'Python, Claude API, AI coding til design af tekniske anlæg og '
         'industrielle komponenter, Power BI, ERP og CMMS'),
    ], widths=(2400, 7946), compact=True)

    m.section('EL-INSTALLATIONER OG TEKNIK')
    m.bullet('Installation og fejlfinding',
             'Installation, tavler, styring, fejlfinding og forebyggende '
             'vedligehold på el-, ventilations- og klimaanlæg, fra akutte '
             'udkald til afleveret anlæg (ELOHVAC 2023-2026, Biofos '
             '2017-2022).', after=10)
    m.bullet('Idriftsættelse og driftssikkerhed',
             'Idriftsættelse af ABA/ABV, UPS, nød- og panikbelysning, PDS og '
             'adgangskontrol samt 1- og 5-års gennemgang af anlæg (Novo '
             'Nordisk 2022-2024, ELOHVAC 2023-2026).', after=10)

    m.section('RØRSKOU EL I KORT')
    m.bullet('Service og entreprise',
             'Selskabet skriver, at "Vi udfører alt fra serviceopgaver til '
             'større entrepriseprojekter" og "Vi udfører servicearbejde for '
             'private, erhverv, stat og kommuner." Det er den dobbelthed, '
             'der gør projektlederrollen særlig: akut service og '
             'entrepriseleverancer i samme hus.', after=10)
    m.bullet('Branchefællesskab og certificering',
             '"Vi er medlem af Tekniq, brancheforeningen for '
             'elinstallationsvirksomheder". "Vi er certificeret ABA '
             'installatør gennem DBI, Dansk brandteknisk institut." Det er '
             'et fagligt fundament, jeg kan gå ind i.', after=10)
    m.bullet('Geografi og døgnvagt',
             '"Firmaet er beliggende i Stenløse, men vores arbejdsområde er '
             'på det meste af Sjælland", og selskabet har døgnvagt. Det '
             'giver pladser i hele Sjælland og en organisation, der er '
             'vågen, når et anlæg skal levere.', after=10)
    m.bullet('Samarbejdspartnere',
             'Kunderne er tømrermestre, murermestre, entreprenører, '
             'boligselskaber, stat og kommuner. "Vi er klar til at hjælpe '
             'dig med din næste opgave som din samarbejdspartner." Det er '
             'den holdning, en projektleder skal kunne stå på pladsen i.',
             after=10)

    m.models_table('DE FØRSTE 90 DAGE',
                   ('Periode', 'Ejer, kadence og leverance'),
                   [
        ('Dag 1-30 · Mandskab',
         'Ejer: projektlederen. Kadence: gennemgang af alle '
         'igangværende entrepriser i uge 1, møde med overmontøren og '
         'sjakket i uge 2, plan pr. sag i uge 3. Leverance: bemandingsplan '
         'og åbne aftaler pr. entreprise.'),
        ('Dag 31-60 · Økonomi',
         'Ejer: projektlederen sammen med ledelse og bogholderi. Kadence: '
         'ugentlig afstemning af opmåling og akkord, månedlig dækningsgrad '
         'og forecast. Leverance: status pr. entreprise og en risikoliste, '
         'der er opdateret.'),
        ('Dag 61-90 · Aflevering',
         'Ejer: projektlederen. Kadence: gennemgang af '
         'afleveringsmateriale hver måned med den, der skal underskrive, og '
         'kvalitetsplan pr. entreprise. Leverance: afleveringsplan og en '
         'plan for de næste seks måneder.'),
    ], widths=(2400, 7946), compact=True)

    m.section('SPROG, VÆRKTØJER OG PRAKTISK')
    m.para('Dansk (modersmål) · engelsk (professionelt) · persisk '
           '(modersmål). Kørekort B (manuelt gear) og egen bil. Bosat i '
           'Måløv; Stenløse ligger cirka 20 minutter i bil. Excel, SAP, '
           'Power BI, Python, Claude API, PRINCE2.', after=8)

    # ------------------------------------------------------------- side 4
    m.page_break()
    m.models_table('KRAVMATRIX · PROJEKTLEDER TIL STØRRE ELENTREPRISER, RØRSKOU EL',
                   ('Krav i opslaget', 'Dokumentation'),
                   [
        ('Ansvar for gennemførelse af større elentrepriser fra opstart til '
         'aflevering',
         'Gennemført fra tilbud til aflevering i eget selskab: 11 '
         'anlægsprojekter på 2-10 mio. kr. med 14 montører (Ventek-Air '
         '2022) og egen elentreprise med fuldt P&L (ELOHVAC 2023-2026).'),
        ('Ledelse og styring af større elentrepriser',
         'Ledelse af 14 montører og underentreprenører på 11 samtidige '
         'projekter (Ventek-Air 2022), 5 elektrikere og 3 lærlinge (ELOHVAC '
         '2023-2026) og 25 specialister (Novo Nordisk 2022-2024).'),
        ('Planlægning og koordinering af mandskab og ressourcer',
         'Daglig planlægning af 14 montører og materiel mod leveringsdatoer, '
         'kapacitet flyttet mellem sager, tavlemøder og flaskehalsanalyse '
         'hver morgen (Ventek-Air 2022).'),
        ('Deltagelse i byggemøder, projekteringsmøder samt '
         'planlægningsmøder',
         'Deltaget i byggemøder, projekteringsmøder og planlægningsmøder '
         'gennem 11 anlægsprojekter med underentreprenører (Ventek-Air '
         '2022) og i månedlig bygherrerapportage (Novo Nordisk).'),
        ('Økonomistyring og opfølgning på projekter',
         'Fuldt P&L-ansvar med kalkulation, tilbud, efterkalkulation og '
         'dækningsgrad pr. entreprise (ELOHVAC 2023-2026) og 37 '
         'CAPEX-projekter på 2-10 mio. kr. (Novo Nordisk 2022-2024).'),
        ('Kvalitetssikring og dokumentation',
         'KS, IQ/OQ/PQ og change control på 37 leverancer uden én kritisk '
         'afvigelse (Novo Nordisk 2022-2024), afleveringspakker (Ventek-Air '
         '2022) og AI-genererede KS-tjeklister (ELOHVAC 2023-2026).'),
        ('Tæt dialog med bygherrer, rådgivere og samarbejdspartnere',
         'Månedsrapportering til ledelse og bygherre (Novo Nordisk '
         '2022-2024), koordinering med underentreprenører og leverandører '
         '(Ventek-Air 2022) og kundedialog i serviceaftaler (ELOHVAC).'),
        ('Sikring af fremdrift, kvalitet og aflevering til aftalt tid',
         'Fremdrift fulgt med tidsplaner, flaskehalsanalyse og ugentlig '
         'opfølgning på 11 sager (Ventek-Air 2022); leverancerne blev '
         'frigivet til aftalt tid (Novo Nordisk 2022-2024).'),
        ('Det fulde overblik over både projekter, økonomi og mandskab',
         'Overblik over 11 projekter med 14 mand, 37 CAPEX-projekter og egen '
         'drift med 8 ansatte, styret gennem tavlemøder hver morgen og '
         'månedstal til ledelsen (Ventek-Air, Novo Nordisk).'),
        ('En central rolle i den daglige styring af projekter, kunder og '
         'medarbejdere',
         'Projekter, kunder og medarbejdere styret i samme cyklus: daglige '
         'tavlemøder (Ventek-Air 2022), 1:1, MUS og daglig planlægning for '
         '5 elektrikere og 3 lærlinge (ELOHVAC 2023-2026).'),
        ('Solid erfaring med projektledelse inden for elbranchen',
         '20+ år i el, VVS og ventilation med ansvar for leverancer: ARJ '
         'Engineering 2003-2010, Biofos 2017-2022, Ventek-Air 2022, Novo '
         'Nordisk 2022-2024 og ELOHVAC 2023-2026.'),
        ('Solid erfaring med projektledelse inden for elinstallationer',
         'Projektledelse i elinstallationer siden 2022: montage på '
         'byggeplads med 14 mand (Ventek-Air 2022), eltekniske leverancer i '
         '37 CAPEX-projekter (Novo Nordisk) og egen elentreprise (ELOHVAC).'),
        ('Indgående kendskab til elinstallationer og gældende standarder',
         'Elautorisation LV/MV/HV (maj 2023) og dagligt arbejde med DS/HD '
         '60364, AB 18, ABT 18, tavler, foringsveje, kabeltræk, ABA/ABV og '
         'fejlfinding (Biofos, Ventek-Air, ELOHVAC).'),
        ('Erfaring med styring af større elentrepriser',
         '11 anlægsprojekter og 37 CAPEX-projekter på 2-10 mio. kr. med '
         'samlet styring af tid, økonomi, kvalitet og ressourcer, inklusive '
         '14 montører og underentreprenører (Ventek-Air, Novo Nordisk).'),
        ('Kendskab til akkordarbejde og produktionsstyring',
         'Akkordbreve, opmåling, tildeling af akkord til sjak og regulering '
         'af mer- og mindrearbejde (ELOHVAC 2023-2026) samt 5S, Standard '
         'Work, PDCA og daglige tavlemøder (Biofos, Ventek-Air).'),
        ('Struktureret og kan bevare overblikket, også når der er travlt',
         '11 parallelle projekter og 37 CAPEX-projekter, hvor '
         'flaskehalsanalyse hver morgen satte den ene ting på plads, der '
         'kunne stoppe ugen (Ventek-Air 2022, Novo Nordisk 2022-2024).'),
        ('Gode kommunikations- og samarbejdsevner',
         'Daglig kommunikation med 25 specialister, 14 montører, '
         'underentreprenører og kunder (Novo Nordisk, Ventek-Air) og '
         'AI-assisteret mødeopsummering (Data Power 2024-nu).'),
        ('Tager ansvar og får tingene til at ske',
         'Egen virksomhed med fuldt P&L og egne folk siden 2023, ledelse af '
         '12 teknikere i værkstedet (ARJ 2003-2010) og ansvar for 37 '
         'leverancer uden løse ender (Novo Nordisk 2022-2024).'),
        ('Formår at holde hovedet koldt og træffe gode beslutninger under '
         'pres',
         'Beslutninger i 24/7-drift med akut fejlfinding (Biofos 2017-2022) '
         'og flaskehalsvalg i 11 parallelle sager (Ventek-Air 2022), hvor '
         'valgte løsning holdt leveringsdatoen.'),
        ('Løn efter kvalifikationer, firmabil, telefon og relevante '
         'arbejdsredskaber',
         '20+ år i el- og VVS-branchen, egen virksomhed med fuldt P&L siden '
         '2023 (ELOHVAC) og kørekort B med egen bil, der dækker alle pladser '
         'i Sjælland (Ventek-Air, Novo Nordisk).'),
        ('Frie forhold og stor indflydelse på din hverdag',
         'Egen drift, hvor kalkulation, bemanding, materialer og aflevering '
         'styres direkte (ELOHVAC 2023-2026), og ansvar for 11 sager som '
         'projektleder (Ventek-Air 2022).'),
        ('Gode udviklings- og karrieremuligheder',
         'AI-afdelingen med 4-10 personer og AI coding til design af '
         'tekniske anlæg (Data Power 2024-nu) samt faglig fremgang gennem '
         'oplæring af 3 lærlinge og 12 teknikere (ELOHVAC, ARJ).'),
        ('Spændende og varierede projekter',
         '11 anlægsprojekter på 2-10 mio. kr. (Ventek-Air 2022), 37 '
         'CAPEX-leverancer (Novo Nordisk), 24/7-drift på forsyningsanlæg '
         '(Biofos) og akut service med døgnvagt (ELOHVAC).'),
        ('Dygtige og hjælpsomme kollegaer',
         'Samarbejde på tværs af 25 specialister, 14 montører og leverandører '
         '(Novo Nordisk, Ventek-Air) og et AI-team på 4-10 personer med '
         'fælles standarder for review (Data Power 2024-nu).'),
        ('En arbejdsplads med en uformel tone og et afslappet '
         'arbejdsmiljø',
         'Pladstilkørelse og døgnvagt i et driftsmiljø (Biofos 2017-2022) '
         'og et team på 4-10 specialister, hvor spørgsmål stilles direkte '
         '(Data Power 2024-nu).'),
        ('Ansøgning og CV sendes til Peter Listed, PL@rorskou.dk',
         'Ansøgning og CV sendes til PL@rorskou.dk som anført i opslaget, og '
         'jeg kan træffes på 47 33 40 04 eller på +45 93 99 95 14, '
         'ajlooshahram@gmail.com.'),
        ('Vi afholder samtaler løbende og ansætter',
         'Samtaler løbende passer mig, fordi jeg kan komme ind i de '
         'igangværende entrepriser tidligt, inden næste planlægningsmøde, og '
         'med 11 sager i ryggen møder jeg op med dækningsgraden fra dag 1.'),
        ('Tiltrædelse: snarest muligt',
         'Tiltrædelse snarest muligt: el- og serviceaktiviteterne fortsætter '
         'i Data Power fra november 2026, og kørekort B med egen bil gør det '
         'muligt at være på pladsen fra dag 1.'),
        ('Du bliver en vigtig del af vores organisation',
         'Rollen går ind i en eksisterende struktur med to projektledere, en '
         'overmontør og en installatør, så erfaringen fra 14 mand og 37 '
         'leverancer bruges fra dag 1 (kontaktside).'),
    ], widths=(3400, 6946), compact=True)

    m.save(path, title='Shahram Ajloo · Ansøgning og CV · Projektleder til '
                       'større elentrepriser, Rørskou El')


if __name__ == '__main__':
    out = os.path.join(ROOT, 'Shahram_Ajloo_RorskouEl_Projektleder.docx')
    build(out)
    print(out)
