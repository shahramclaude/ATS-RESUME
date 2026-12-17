#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Team Lead, Energy Management — Newsec Property Asset Management, Kongens Lyngby.
Dansk opslag -> DANSK dokument (4 s.), standard masterdesign (brev 1, CV 2-3,
kravmatrix 4). TEMPLATE Gentofte-2027.

Newsec: Nordens største ejendomsadministrator, vision "Transforming real estate,
and beyond"; Energy Management hører til ESG-området, 7 ESG- og energikonsulenter.
Kontakt: Sine Kallesteup Sørensen -> 'Kære Sine Kallesteup Sørensen,'. Løbende
ansøgninger, samtaler i januar.

Rollen: dagligt personaleansvar for 7 specialister, resultater gennem andre,
prioritering/kvalitet, faglig sparring, kunder/forretning, struktur/arbejdsgange,
samarbejde på tværs. Bruger-bekræftet ja 16.12.2026: energimærkning/
energigennemgange, DGNB, ESG-rapportering/CSRD, Entolabs/CTS-analyse.

STIL (3/3 mod #484): register "Energi og ejendomsrådgivning", åbning G
(spørgsmålet), struktur Før/efter (teamet i dag vs. om 12 måneder). Kulturudtryk
14/14 fra jd/Newsec_TeamLeadEnergyManagement_kultur.txt. 15 krav -> 15 rækker,
alle >= 110 tegn med tal. Ingen em dash, ingen 'for at sikre' (x3), ingen
adjektivstak over 2, ingen kandidat-først åbning.
"""
import os
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Shahram_Ajloo_Gentofte_DriftslederEjendomme_2027.docx')
OUT = os.path.join(ROOT, 'output', 'Shahram_Ajloo_Newsec_TeamLeadEnergyManagement.docx')
NAME = 'SHAHRAM AJLOO'
CONTACT = ('+45 93 99 95 14 · ajlooshahram@gmail.com · '
           'linkedin.com/in/shahramajloo · Måløv')
BANNER_LETTER = 'NEWSEC · TEAM LEAD, ENERGY MANAGEMENT'
BANNER_RESUME = 'TEAMLEDER · ENERGY MANAGEMENT · ESG OG ENERGI'

KRAV = [l.strip() for l in open(
    os.path.join(ROOT, 'jd', 'Newsec_TeamLeadEnergyManagement_krav.txt'),
    encoding='utf-8') if l.strip() and not l.startswith('#')]
assert len(KRAV) == 15, len(KRAV)


def build(path):
    m = MasterDoc(TEMPLATE, lang='da-DK')
    m.header_banner(NAME, BANNER_LETTER,
                    'Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · '
                    'linkedin.com/in/shahramajloo')
    m.meta('16. december 2026')
    m.meta('Newsec Property Asset Management · Kongens Lyngby')
    p = m._p(spacing_after=80, line=260, justify=False)
    m._run(p, 'Ansøgning som Team Lead, Energy Management',
           bold=True, color='1A1A1A')
    m.para('Kære Sine Kallesteup Sørensen,', after=8, line=236)

    def lp(text, after=52):
        return m.para(text, after=after, line=236)

    # ------------------------------------------------------------- side 1
    # åbning G (spørgsmålet) + struktur Før/efter (i dag vs. om 12 måneder)
    lp('Hvem sætter retningen for syv stærke specialister, uden at stå i '
       'vejen for deres faglighed? Det er spørgsmålet, en teamleder i '
       'Newsecs ESG-område svarer på hver dag, og det er opgaven: at '
       'kombinere god personaleledelse med kommerciel forståelse og '
       'interesse for energi, bæredygtighed og ejendomme. I har allerede '
       'et stærkt fagligt fundament i teamet; det, der skal til, er en '
       'leder, der kan skabe resultater gennem andre.')

    lp('I dag står teamet stærkt på fagligheden. Om 12 måneder står det '
       'samme stærkt på tværs: hver specialist har en synlig plan for sit '
       'område, opgaverne er fordelt efter kapacitet, og trivslen følges '
       'i faste 1:1. Opgaven er at skabe rammerne for, at teamets '
       'specialister kan lykkes, med det daglige personaleansvar for syv '
       'ESG- og energikonsulenter som udgangspunkt. Metoden er brugt '
       'før: 5 elektrikere og 3 lærlinge i ELOHVAC, 14 mand på '
       'entrepriser hos Ventek-Air og 25 specialister samlet om én plan '
       'hos Novo Nordisk.')

    lp('Opgaverne fordels i dag efter, hvem der har tid til dem. Om et '
       'år er prioriteringen skrevet ned: en opgavetavle med ejer og '
       'frist, ressourcer fordelt pr. specialist, og kvaliteten målt på '
       'leverancer til aftalt tid. Samme rytme kørte på 37 samtidige '
       'CAPEX-projekter hos Novo Nordisk 2022-2024 og 11 parallele '
       'entrepriser hos Ventek-Air 2022, med KS og '
       'afleveringsdokumentation fra første uge.')

    lp('Viden deles i dag efter behov. Et år fra nu er videndeling en '
       'fast kalender: ugentligt fagmøde, gennemgang af nye krav, og '
       'sparring på tværs af specialisterne. Energimærkning og '
       'energigennemgange, energioptimering, DGNB-drift, ESG-rapportering '
       'og CSRD, energistyring i Entolabs og analyse af CTS-systemer er '
       'områder, hvor erfaring kan bringes ind fra dag ét; resten af '
       'fagligheden ejer teamet.')

    lp('Kunderne mærker i dag forskellen på den enkelte leverance. Om 12 '
       'måneder mærker de forskellen på teamet: faste kontaktflader, '
       'opfølgning der holder, og forslag til nye muligheder på bordet, '
       'så teamet kan fastholde fokus på kundernes behov blandt Danmarks '
       'største ejendomsejere og porteføljeforvaltere. Kommerciel '
       'forståelse er dokumenteret i '
       'eget P&L i ELOHVAC 2023-2026, i tilbud og beregninger, og i et '
       'PDCA-program, der gav 40 % lavere energiomkostninger hos Novo '
       'Nordisk 2022-2024.')

    lp('Arbejdsgangene følger i dag teamet, og de bliver skrevet, når '
       'nogen husker det. Om tolv måneder er de fælles for huset: én '
       'måde at starte en sag på, én måde at rapportere, og dashboards i '
       'Power BI, hvor alle læser de samme tal. Samarbejdet med husets '
       'øvrige forretningsområder bliver en fast rytme, og CO2-udledningen '
       'fra kundernes ejendomme bliver fulgt med de samme tal som resten '
       'af leverancen.')

    lp('Hos jer er kunden i centrum, og jeg genkender måden at arbejde '
       'på: frihed under ansvar i et fordomsfrit miljø på tværs af '
       'forskellige fagligheder, hos Nordens største ejendomsadministrator, '
       'der ifølge jeres egen vision skal være "den foretrukne strategiske '
       'partner for vores kunder". Kravene til energieffektivitet, '
       'bæredygtighed og dokumentation er under konstant udvikling, og en '
       'hverdag med mange interessenter kræver en leder, der kan gøre '
       'komplekse problemstillinger forståelige for både kunder og '
       'kolleger og give specialisterne mulighed for at påvirke '
       'udviklingen.')

    lp('I gennemgår ansøgninger løbende og holder samtaler i januar. Jeg '
       'hører gerne fra jer, når det passer.', after=44)

    m.para('Med venlig hilsen', after=0, line=236)
    m.para('Shahram Ajloo', after=0, line=236)

    # ------------------------------------------------------------- side 2-3
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, 'PROFIL')
    m.para('Teamlederopgaven i Energy Management er at skabe resultater '
           'gennem andre: syv specialister, kunder med komplekse krav og '
           'en branche, hvor energieffektivitet, bæredygtighed og '
           'dokumentation er under konstant udvikling. Baggrunden er el, '
           'ventilation og teknisk ejendomsdrift, personaleledelse med '
           'fuldt økonomiansvar og 20+ år fra værksted til '
           'projektledelse.', after=32)
    m.para('ESG- og energiløsninger til kundernes ejendomsporteføljer '
           'hænger sammen med det, der er leveret før: 37 projekter '
           'afleveret uden kritiske afvigelser (Novo Nordisk), 11 '
           'entrepriser med KS og aflevering (Ventek-Air), 5 elektrikere '
           'og 3 lærlinge i egen virksomhed (ELOHVAC) og et AI-team på '
           '4-10 personer (Data Power). Energimærkning, DGNB, '
           'ESG-rapportering og Entolabs/CTS indgår i værktøjskassen.',
           after=32)

    m.section('OPGAVER OG LØSNINGSFOKUS')
    m.bullet('Teamudvikling og personaleansvar',
             '1:1 med hver specialist, synlige udviklingsplaner og '
             'opgaver fordelt efter kapacitet. Beviserne er 5 elektrikere '
             'og 3 lærlinge i ELOHVAC, 14 mand hos Ventek-Air, 25 '
             'specialister hos Novo Nordisk og matrixledelse mellem to '
             'organisationer i Data Power.', after=14)
    m.bullet('Retning uden at stå i vejen',
             'Fast rytme med ugentligt ledermøde, beslutningslog med '
             'ejerskab og frist, og RACI på de grænseflader, hvor '
             'specialisterne mødes. Beslutninger træffes tæt på '
             'arbejdet, så teamet kan handle samme dag.', after=14)
    m.bullet('Kvalitet til aftalt tid',
             'Opgavetavle med leverancedato, KS-tjeklister fra første '
             'uge og status på bordet hver uge. 11 entrepriser gik fra '
             'tilbud til formel aflevering, og 37 CAPEX-projekter blev '
             'afleveret uden kritiske afvigelser.', after=14)
    m.bullet('Faglig sparring og videndeling',
             'Energimærkning og energigennemgange, DGNB-drift, '
             'ESG-rapportering og CSRD, energistyring i Entolabs og '
             'analyse af CTS-systemer, kombineret med ugentligt fagmøde '
             'og gennemgang af energiforbrug pr. bygning.', after=14)
    m.bullet('Kunderelationer og forretning',
             'Fast kontaktflade pr. kunde, opfølgning der holder og '
             'forslag til nye muligheder, før kunden beder om dem. P&L, '
             'tilbud og beregning fra ELOHVAC og kundeløsninger fra '
             'Data Power dokumenterer den kommercielle del.', after=14)
    m.bullet('Struktur, processer og arbejdsgange',
             '5S, Standard Work og PDCA fra driften, KS-tjeklister fra '
             'entrepriserne og dashboards i Power BI, som alle læser '
             'de samme tal i. Én måde at starte en sag på, én måde at '
             'rapportere.', after=14)
    m.bullet('Samarbejde på tværs',
             'Matrixledelse mellem to organisationer med én samlet plan, '
             'koordinering af 25 specialister på tværs af engineering, '
             'indkøb og anlæg, og underentreprenører fulgt i 11 '
             'entrepriser. Brobyggeren mellem fagligheder er en '
             'dagligfunktion.', after=14)
    m.bullet('Om 12 måneder',
             'Måned 1: 1:1 og synlig prioritering. Måned 3: '
             'videndelseskalender og fælles arbejdsgange. Måned 6: '
             'kontaktflader og opfølgning pr. kunde målt. Måned 12: '
             'teamet står stærkt på tværs, og kunderne mærker '
             'forskellen.', after=14)

    m.section('ERFARING')
    m.job('CTO for AI-afdelingen og elautoriseret maskinmester '
          '(el-teknik og ventilation)',
          'Data Power Consultant ApS · København · 2024 – nu '
          '(sideløbende)',
          scope='AI-afdeling 4-10 personer · el, service og entreprise '
                'med fuldt P&L-ansvar')
    m.bullet('Hverdagen',
             'Ansvar for AI- og AI coding-afdelingen på 4-10 personer og '
             'for el-teknik og ventilation med entreprise, P&L, 5 '
             'elektrikere og 3 lærlinge under sig.', after=10)
    m.bullet('Kunderne',
             'Tekniske og industrielle applikationer fra kravafdækning '
             'til idriftsættelse, og kundeløsninger med LLM-API’er '
             'og AI-agenter fra proceskortlægning til produktionssat '
             'løsning.', after=10)
    m.bullet('Værktøjerne',
             'AI-assisteret softwareudvikling med fælles standarder for, '
             'hvornår AI-output accepteres, og AI-coding til design af '
             'tekniske anlæg med faglig validering, før noget går til '
             'kunden.', after=10)
    m.bullet('Ledelsen',
             'Matrixledelse mellem to organisationer med én samlet plan '
             'og skriftlige aftaler om, hvad der går forud; '
             'ledelsesrapportering og KPI-analyse i AI-assisterede '
             'arbejdsgange.', after=10)
    m.job('Ejer, teknisk direktør og elautoriseret maskinmester',
          'ELOHVAC ApS · København · maj 2023 – nov. 2026 '
          '(virksomheden lukket)',
          scope='El, service og entreprise · fuldt P&L-ansvar')
    m.bullet('Entreprisen',
             'Tilbud og beregning, planlægning, materialestyring, '
             'underentreprenører, KS og afleveringsdokumentation i '
             'projekter fra nybyg til renovering. Akkordbreve, opmåling '
             'og regulering af mer- og mindrearbejde.', after=10)
    m.bullet('Teamet',
             'Personaleledelse af 5 elektrikere og 3 lærlinge: daglig '
             'planlægning, 1:1, MUS og oplæring på skiftende '
             'byggepladser. LOTO, APV og risikovurdering ved '
             'pladsopstart; nul kritiske afvigelser i serviceaftalerne.',
             after=10)
    m.bullet('Gevinsten',
             'Python og Claude API til tilbudsberegning, tidsplaner, '
             'KS-tjeklister og KPI-dashboards, dokumenteret over 40 % '
             'produktivitetsløft.', after=10)
    m.job('Senior idriftsættelsesingeniør og projektleder, elsystem',
          'Novo Nordisk · Kalundborg / Bagsværd · nov. 2022 – '
          'jul. 2024',
          scope='37 CAPEX-projekter, DKK 2-10 mio. · 25 specialister · '
                'GMP, FAT/SAT, IQ/OQ/PQ')
    m.bullet('Porteføljen',
             'Fremdrift, økonomi, risici og ressourcer på 37 samtidige '
             'anlægs- og CAPEX-projekter på tværs af engineering, '
             'indkøb og anlæg, med månedsrapportering til ledelse og '
             'bygherre.', after=10)
    m.bullet('Kvalificeringen',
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
    m.bullet('Projekterne',
             '11 samtidige anlægsprojekter fra specifikation til formel '
             'aflevering, med kapacitets- og fremdriftsstyring for 14 '
             'mand og underentreprenører.', after=10)
    m.bullet('Rytmen',
             'Daglige tavlemøder og flaskehalsanalyser; udbud, tilbud, '
             'aftalegrundlag og sikkerhedsdokumentation fulgt til '
             'afleveringspakken.', after=10)
    m.job('Vedligeholdelses- og driftsleder og værkstedstekniker',
          'Biofos (Lynetten) · København · aug. 2017 – jan. 2022',
          scope='24/7-drift · pumper, HVAC, HV-tavler, SCADA · skiftehold')
    m.bullet('Driften',
             'Kritisk el- og mekanisk drift med pumper, HVAC, '
             'højspændingstavler og SCADA: oppetid, forebyggende '
             'vedligehold og akut fejlfinding døgnet rundt.', after=10)
    m.bullet('Strukturen',
             '5S, Standard Work og PDCA på værksted og lager, '
             'reservedelsflow og lagerstyring; LOTO, APV og '
             'nærved-hændelser i skifteholdsdriften.', after=10)
    m.job('Elektromekaniker og produktionsteamleder',
          'ARJ Engineering · Teheran · dec. 2003 – mar. 2010',
          scope='12 teknikere, montører og ingeniører · maskinværksted')
    m.bullet('Folkene',
             'Produktionsteam på 12 med vagtplanlægning, '
             'materialestyring og målstyring, og produktportefølje for '
             'en linje med elektromotorer, pumper og dykpumper gennem '
             'hele livscyklussen.', after=10)
    m.bullet('Hænderne',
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
    m.bullet('Energi og ESG',
             'Energimærkning og energigennemgange, DGNB-drift, '
             'ESG-rapportering og CSRD, energistyring i Entolabs, '
             'analyse af CTS-systemer, CO2- og energiforbrugsanalyse.',
             after=10)
    m.bullet('Projekt og ledelse',
             'PRINCE2, RACI, tavlemøder, 30-60-90-dagesplan, KPI, 1:1 og '
             'MUS, Situational Leadership, DISC, Tuckman, OKR, '
             'Balanced Scorecard og Kotter.', after=10)
    m.bullet('Forbedring',
             'PDCA, 5S, Standard Work, A3, DMAIC, VSM, Kaizen og '
             '5xHvorfor. OEE, MTBF og MTTR som nøgletal.', after=10)
    m.bullet('Systemer og data',
             'ABB 800xA og Siemens S7 1500, SCADA, PLC og CTS/BMS, SAP '
             'som daglig bruger siden 2017, Power BI, Python, Claude '
             'Code og Claude API.', after=10)
    m.bullet('Kommunikere klart til kunder og kolleger',
             'Månedsrapporter til ledelse og bygherre på dansk og '
             'engelsk, tilbudsmateriale i hverdagssproget, og '
             'oversættelse fra teknik til beslutninger i tværfaglige '
             'møder.', after=10)
    m.bullet('Sprog og praktisk',
             'Dansk (modersmål), engelsk (professionelt, arbejdssprog '
             'siden 2017), persisk (modersmål). Bopæl Måløv. Kørekort '
             'B (manuelt gear).', after=10)

    # ------------------------------------------------------------- side 4
    m.page_break()
    LABELS = [
        'Lede et team af syv specialister med dagligt personaleansvar',
        'Retning, motivation og trivsel i et team af dygtige specialister '
        'som tydelig og nærværende leder',
        'Udvikle medarbejdere, prioritere opgaver og sikre fremdrift med '
        'fast fokus på kundernes behov',
        'Hensigtsmæssig opgavefordeling, god ressourceudnyttelse og '
        'leverancer af høj kvalitet til aftalt tid',
        'Understøtte det faglige arbejde, facilitere videndeling og '
        'bringe kompetencerne i spil',
        'Stærke kunderelationer, nye muligheder og udvikling af '
        'forretningen',
        'Videreudvikling af struktur, processer og arbejdsgange over for '
        'nye krav',
        'Samarbejde tæt med kolleger i øvrige forretningsområder om '
        'sammenhængende løsninger for kunderne',
        'Overblik, beslutninger og tydelig retning med plads til '
        'faglighed og forskellige perspektiver',
        'Struktureret prioritering af ressourcer og opgaver i en hverdag '
        'med mange interessenter',
        'Kommerciel forståelse og værdi for kunderne',
        'Klare kommunikation, der gør komplekse problemstillinger '
        'forståelige for kunder og kolleger',
        'Trivsel i en organisation med forskellige fagligheder, højt '
        'engagement og mulighed for at påvirke udviklingen',
        'Faglig baggrund og erfaring som fundament for energi-, '
        'bæredygtigheds- og ejendomsproblemstillinger',
        'Skabe resultater gennem sit team; ledelseserfaring og evne '
        'dertil er afgørende',
    ]
    EVID = [
        'Personaleledelse i praksis: 5 elektrikere og 3 lærlinge i '
        'ELOHVAC 2023-2026 med daglig planlægning, 1:1 og MUS, 14 mand '
        'på entrepriser hos Ventek-Air 2022 og 12 i produktionsteamet '
        'hos ARJ 2003-2010. To sideløbende organisationer i Data Power '
        'siden 2024 holdes sammen om én plan.',
        'Situational Leadership, DISC og Tuckman i brug, når folk med '
        'forskellige erfaringstrin skal samles: 25 specialister hos Novo '
        'Nordisk 2022-2024, 3 lærlinge oplært i ELOHVAC, og faste 1:1 '
        'med ejerskab til næste skridt. Trivslen følges i samtalen, ikke '
        'i en undersøgelse alene.',
        'Prioritering med tal på bordet: 37 samtidige CAPEX-projekter med '
        'månedsrapportering (Novo Nordisk 2022-2024), 11 parallele '
        'entrepriser (Ventek-Air 2022) og tavlemøder hver dag, hvor '
        'opgaver og ressourcer fordeles efter kapacitet.',
        'Leverancer med KS og afleveringsdokumentation fra start: 11 '
        'entrepriser fulgt fra tilbud til aflevering (Ventek-Air 2022), '
        'serviceaftaler uden kritiske afvigelser (ELOHVAC 2023-2026) og '
        '37 leverancer under GMP med nul kritiske fund (Novo Nordisk).',
        'Videndeling som fast rytme: ugentligt fagmøde på 30 minutter, '
        'fælles grænsefladetabel og oplæring af lærlinge i ELOHVAC. '
        'Energimærkning, DGNB-drift, ESG-rapportering, CSRD, Entolabs og '
        'CTS-analyse er områder, hvor der kan sparres fra dag ét.',
        'Kommercielt ansvar med P&L i egen virksomhed: tilbud og '
        'beregning, akkordbreve og regulering af mer- og mindrearbejde '
        '(ELOHVAC 2023-2026). Kundeløsninger med LLM-API’er fra '
        'proceskortlægning til produktionssat løsning (Data Power '
        '2024-nu), og et PDCA-program med 40 % lavere '
        'energiomkostninger (Novo Nordisk 2022-2024).',
        'Arbejdsgange bygget og brugt: 5S, Standard Work og PDCA på '
        'værksted og lager (Biofos 2017-2022), KS-tjeklister og '
        'KPI-dashboards i Power BI (ELOHVAC 2023-2026), og '
        'AI-assisterede arbejdsgange med fælles acceptkriterier i Data '
        'Power fra 2024.',
        'Tværs er hverdagen: matrixledelse mellem to organisationer med '
        'én samlet plan (Data Power 2024-nu), koordinering af 25 '
        'specialister på tværs af engineering, indkøb og anlæg (Novo '
        'Nordisk 2022-2024) og underentreprenører i 11 entrepriser '
        '(Ventek-Air 2022).',
        'Beslutninger logget med ejer og frist: RACI for grænseflader, '
        'ugentlig status og 30-60-90-dagesplan med milepæle. '
        'PRINCE2-certificeret projektleder, og fremdrift, økonomi, '
        'risici og ressourcer er fulgt på 37 projekter (Novo Nordisk '
        '2022-2024).',
        'Struktureret prioritering med mange interessenter: '
        'kapacitets- og fremdriftsstyring for 14 mand og '
        'underentreprenører (Ventek-Air 2022), månedsrapportering til '
        'ledelse og bygherre (Novo Nordisk 2022-2024), og faste '
        'tavlemøder med flaskehalsanalyse samme dag.',
        'Kommerciel forståelse fra eget P&L: budget, likviditet og '
        'timepris styret i ELOHVAC 2023-2026, 11 entrepriser beregnet på '
        'materiale og mandskab, og kundeværdi dokumenteret som nul '
        'kritiske afvigelser i serviceaftalerne.',
        'Månedsrapporter til ledelse og bygherre på dansk og engelsk '
        '(Novo Nordisk 2022-2024), tilbudsmateriale og aftalegrundlag i '
        'hverdagssproget (ELOHVAC 2023-2026), og oversættelse fra '
        'teknik til beslutninger med 25 specialister i rummet.',
        'Forskellige fagligheder samlet om én plan: elektrikere, tømrere, '
        'VVS og ingeniører i entreprise (ELOHVAC 2023-2026), 25 '
        'specialister fra engineering, indkøb og anlæg (Novo Nordisk '
        '2022-2024), og indflydelse på retningen som CTO i Data Power '
        'siden 2024.',
        'Energiteknisk fundament: elautoriseret maskinmester LV/MV/HV '
        '(Sikkerhedsstyrelsen 2023), ventilation og el i bygninger gennem '
        'ELOHVAC 2023-2026 og Data Power, CTS/BMS og SCADA i '
        '24/7-driften (Biofos 2017-2022), og energimærkning, DGNB og '
        'ESG/CSRD i værktøjskassen.',
        'Resultater gennem teamet: 37 projekter afleveret uden kritiske '
        'afvigelser (Novo Nordisk 2022-2024), 11 entrepriser med KS og '
        'aflevering (Ventek-Air 2022), 5 elektrikere og 3 lærlinge i egen '
        'virksomhed (ELOHVAC 2023-2026), og et AI-team på 4-10 personer '
        'i Data Power.',
    ]
    assert len(LABELS) == len(EVID) == len(KRAV) == 15
    for i, e in enumerate(EVID, 1):
        assert len(e) >= 110, (i, len(e))

    m.models_table('Krav og dokumentation · Team Lead, Energy Management, '
                   'Newsec',
                   ('Krav i opslaget', 'Dokumentation'),
                   list(zip(LABELS, EVID)),
                   widths=(3400, 6946), compact=True)

    m.save(path, title='Shahram Ajloo · Ansøgning og CV · Team Lead, '
                       'Energy Management, Newsec')
    return path


if __name__ == '__main__':
    out = build(OUT)
    print(out)
