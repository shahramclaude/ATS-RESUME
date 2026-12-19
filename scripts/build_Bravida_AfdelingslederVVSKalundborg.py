#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Afdelingsleder til VVS-entreprise, Kalundborg — Bravida via Moment Professionals
(job nr. 205272, frist 16.01.2027). Dansk opslag -> DANSK dokument (4 s.), standard
masterdesign (brev 1, CV 2-3, kravmatrix 4). TEMPLATE Gentofte-2027.

Bravida VVS-entreprise Kalundborg: VVS-entrepriser for pharma- og industrikunder,
store fabriksbyggerier, tæt koordinering med bygge- og teknikfag; egne montører
under formænd og projektledere; leder projektchef + projektledere og ansætter selv
holdet; økonomi, kvalitet og ordentlighed; vinder opgaver i Vestsjælland;
regionsledelse i Brøndby + supportfunktion. Kontakt: Moment, senior consultant
Liv Skakfjord Magnussen (lism@moment.dk, 3163 8185) -> 'Kære Liv Skakfjord
Magnussen,'. Løbende evaluering, frist 16.01.2027.

Bruger-bekræftelser (18.12.2026): VVS-overenskomsten = JA (kendskab), akkordarbejde
= JA (bekræftet 12.11.2026), VVS-entrepriser i pharma/industri = JA, kunderelationer
i Vestsjælland = NEJ (aldrig påstået — København-kunder, Kalundborg som kendskab
fra to års pendling og Novo som bygherre, ikke relation). VVS-installatør =
NEJ (altid ærligt; svaret er maskinmester + VVS-nær erfaring).

STIL (3/3 mod #487): register "Faget og holdet", åbning E (tidsforskydningen: den
dyre sag bliver dyr den uge, nogen så afvigelsen og ventede), struktur
Fejltilstandene (fem fejltilstande i en VVS-entreprise-sag og hvad der fanger dem).
Kulturudtryk 15/15 fra jd/Bravida_AfdelingslederVVSKalundborg_kultur.txt. 15 krav ->
15 rækker, alle >= 110 tegn med tal. Ingen em dash, ingen 'for at sikre', ingen
kandidat-først åbning.
"""
import os
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Shahram_Ajloo_Gentofte_DriftslederEjendomme_2027.docx')
OUT = os.path.join(ROOT, 'output',
                   'Shahram_Ajloo_Bravida_AfdelingslederVVSKalundborg.docx')
NAME = 'SHAHRAM AJLOO'
CONTACT = ('+45 93 99 95 14 · ajlooshahram@gmail.com · '
           'linkedin.com/in/shahramajloo · Måløv')
BANNER_LETTER = 'BRAVIDA · AFDELINGSLEDER TIL VVS-ENTREPRISE'
BANNER_RESUME = 'AFDELINGSLEDER · VVS-ENTREPRISE · ENTREPRISER OG HOLD'

KRAV = [l.strip() for l in open(
    os.path.join(ROOT, 'jd', 'Bravida_AfdelingslederVVSKalundborg_krav.txt'),
    encoding='utf-8') if l.strip() and not l.startswith('#')]
assert len(KRAV) == 15, len(KRAV)


def build(path):
    m = MasterDoc(TEMPLATE, lang='da-DK')
    m.header_banner(NAME, BANNER_LETTER,
                    'Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · '
                    'linkedin.com/in/shahramajloo')
    m.meta('17. december 2026')
    m.meta('Bravida · VVS-entreprise · Kalundborg (via Moment Professionals)')
    p = m._p(spacing_after=80, line=260, justify=False)
    m._run(p, 'Ansøgning som Afdelingsleder til VVS-entreprise',
           bold=True, color='1A1A1A')
    m.para('Kære Liv Skakfjord Magnussen,', after=8, line=236)

    def lp(text, after=52):
        return m.para(text, after=after, line=236)

    # ------------------------------------------------------------- side 1
    # åbning E (tidsforskydningen) + struktur Fejltilstandene (fem fejltilstande)
    lp('En dyr VVS-sag bliver ikke dyr, når røret ligger i væggen. Den '
       'bliver dyr den uge, hvor nogen opdager afvigelsen og venter med '
       'at sige det, eller hvor to fag hver især tror, at den anden har '
       'koordineringen. Derfor flytter ansvaret for Bravidas VVS-'
       'entreprise i Kalundborg ikke fokus til byggepladsen, men til de '
       'uger, hvor beslutningerne tages: ansvaret for mennesker, '
       'økonomi og kunder ligger dér, hvor holdet bygges og sagerne '
       'holdes i styr. I leder efter en leder, der bygger forretningen '
       'op i Vestsjælland med sit eget hold, og der er nye opgaver at '
       'vinde på et sted, hvor der er meget at bygge på. Markederne '
       'er jeres egne: hospitalsbyggeri og infrastruktur ud over '
       'Kalundborg.')

    lp('Første fejltilstand: projektøkonomien, der glider uden at nogen '
       'ser det. Svaret er økonomi, kvalitet og ordentlighed på sagerne, '
       'fulgt tæt nok til, at afvigelsen ses i den uge, den opstår. '
       'Kendskabet er fra egne entrepriser med akkordbreve, opmåling og '
       'dækningsgrad pr. projekt, fra 37 CAPEX-projekter med '
       'månedsrapportering hos Novo Nordisk, og fra VVS-overenskomstens '
       'og akkordarbejdets spilleregler, som jeg kender. Efterkalkulation '
       'hører til hver sag, ikke til årsafslutningen.')

    lp('Anden fejltilstand: koordineringen mellem bygge- og teknikfag, '
       'der først bliver synlig som en kollision i uge 12. På store '
       'fabriksbyggerier er VVS ikke en ø, og de øvrige fag ejer hver '
       'deres grænseflade. Erfaringen er fra 37 samtidige projekter, '
       'hvor engineering, indkøb og anlæg skulle holdes på én plan, og '
       'fra entrepriser, hvor underentreprenører og formænd blev '
       'koordineret fra uge ét. Strukturen skal skabe overblik og '
       'styring på sagerne, så du ser problemerne, før de vokser.')

    lp('Tredje fejltilstand: montøren eller projektlederen, der ser '
       'noget og venter. Her er kulturen svaret: sige det tidligt, når '
       'noget skal løses, og bruge kollegerne i regionen, i stedet for '
       'at bære sagen alene. Regionen har desuden en supportfunktion, '
       'der kan træde til på sagerne, når opgaven kræver flere hænder '
       'end afdelingens. Jeg har talt med montører, formænd og kunder '
       'på deres præmisser gennem hele min karriere, fra egne '
       'byggepladser til pharma-anlæg, og en melding tidligt er altid '
       'billigere end en mangel ved afleveringen.')

    lp('Fjerde fejltilstand: beslutningerne, der bliver nemmere at '
       'tage, når det går stærkt. At drive forretningen ordentligt og '
       'efter reglerne, også når det går stærkt, er en driftsopgave, '
       'ikke en værdi på væggen: aftaler følges i skrift, ændringer går '
       'gennem log, og kvaliteten tjekkes, før den bliver dyr. AB 18, '
       'KS og dokumentation fra første uge har været hverdagen i egne '
       'entrepriser og i 11 anlægsprojekter, og nul kritiske afvigelser '
       'i 37 leverancer under GMP viser, at disciplinen holder, når '
       'tempoet er højt.')

    lp('Femte fejltilstand: holdet, der aldrig bliver fast, fordi '
       'ingen prioriterer ansættelserne. Svaret er at tiltrække '
       'dygtige folk og bygge et fast hold, og at gå forrest med energi, '
       'så folk får lyst til at være en del af det. Opbygningen før: 5 '
       'elektrikere og 3 lærlinge ansat og udviklet i egne '
       'virksomheder, 14 mand i anlægsdriften og 25 specialister holdt '
       'på samme plan i Kalundborg. Og så er det, Bravida selv lægger '
       'vægt på: at udvikle talenter i forretningen. Min erfaring er, '
       'at folk bliver, når de kan se både deres egen og sagens '
       'retning.')

    lp('Regionsledelsen i Brøndby ynder at sparre og udvikle sig som '
       'et hold, og den sætning passer til den måde, jeg arbejder på: '
       'løsninger findes hos kollegerne, ikke i en mailkø. Der '
       'evalueres løbende, og jeg hører gerne fra jer, når I er klar '
       'til en samtale.', after=44)

    m.para('Med venlig hilsen', after=0, line=236)
    m.para('Shahram Ajloo', after=0, line=236)

    # ------------------------------------------------------------- side 2-3
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, 'PROFIL')
    m.para('Afdelingsledelse i en VVS-entreprise handler om at holde tre '
           'ting i samme hånd: projektøkonomien, kvaliteten på sagerne '
           'og det hold, der udfører dem. Baggrunden er entrepriser fra '
           'kalkulation til aflevering, pharma-miljø med nul kritiske '
           'fund og teams ledet fra 5 til 25 mand, senest i Kalundborg-'
           'regi hos Novo Nordisk.',
           after=32)
    m.para('Faget står på elautoriseret maskinmester (LV/MV/HV) og '
           'VVS-nær erfaring med varme, køl, ventilation og procesrør; '
           'entreprisestyringen på P&L, akkord og dækningsgrad fra egne '
           'virksomheder. Pendlingen Måløv-Kalundborg i to år gjorde '
           'byen og regionen til hverdag, ikke til en rejse.',
           after=32)

    m.section('OPGAVER OG LØSNINGSFOKUS')
    m.bullet('Økonomi, kvalitet og ordentlighed',
             'Projektøkonomi fulgt tæt med prognose, efterkalkulation og '
             'dækningsgrad pr. sag; akkordbreve og opmåling fra egne '
             'entrepriser; 37 CAPEX-projekter med månedsrapportering. '
             'Afvigelser tages i den uge, de opstår.', after=14)
    m.bullet('Koordinering med bygge- og teknikfag',
             'Grænseflader styres, ikke overses: 37 samtidige projekter '
             'på tværs af engineering, indkøb og anlæg (Novo Nordisk) og '
             '11 entrepriser med underentreprenører fra uge ét '
             '(Ventek-Air). Én plan, alle læser de samme tal i.',
             after=14)
    m.bullet('Problemer ses før de vokser',
             'Tavlemøder med flaskehalsanalyse, risici i hver status og '
             'beslutningslog med ejer og frist. Systemet fanger '
             'stille afvigelser, før de bliver til mangel-'
             'efterregninger.', after=14)
    m.bullet('Sige det tidligt, også til kunden',
             'Månedsrapporter og faste kundemøder, hvor afvigelsen '
             'siges højt, mens den er billig. Erfaringen er service- '
             'og entrepriseforløb uden kritiske afvigelser, fordi '
             'meldingen kom før afleveringen.', after=14)
    m.bullet('Entreprisestyring efter reglerne',
             'AB 18, KS fra første uge, ændringslog med sporbarhed og '
             'LOTO/APV før pladsopstart. Disciplinen er afprøvet under '
             'tempo: nul kritiske fund i 37 leverancer under GMP.',
             after=14)
    m.bullet('Lede gennem projektchef og projektledere',
             'Sparring med ledere, prioritering mellem sager og '
             'frigivelse af ressourcer; personaleansvar for 5 '
             'elektrikere og 3 lærlinge, 14 mand og 25 specialister er '
             'rygmarven i metoden.', after=14)
    m.bullet('Kunder og nye opgaver',
             'Kunderelationer bygget fra nul i Data Power og ELOHVAC, '
             'tilbud der vandt opgaver, og pharma-miljøet indefra fra '
             'Novo Nordisk. Vestsjælland er markedet, jeg søger ind i '
             'med Kalundborg som base.', after=14)
    m.bullet('De første 90 dage',
             'Uge 1: møder med projektchef, projektledere, montører og '
             'afdelingschefen. Dag 30: økonomi- og kvalitetsstatus pr. '
             'sag. Dag 60: ressource- og ansættelsesplan på bordet. '
             'Dag 90: første samlede gennemgang af sagerne.', after=14)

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
             'AB 18, kalkulation, akkordbreve, opmåling, '
             'dækningsgrad, P&L, tilbud, salg og KS; VVS-'
             'overenskomst og akkordarbejde; PRINCE2 og RACI.',
             after=10)
    m.bullet('VVS og teknik',
             'VVS-entrepriser i pharma og industri, varme, køl, '
             'ventilation, procesrør og HVAC; LV/MV/HV, solceller og '
             'føringsveje fra el-faget.', after=10)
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
        'Ansvaret for Bravidas VVS-entreprise i Kalundborg med '
        'reference til afdelingschefen for VVS-entreprise på Sjælland',
        'Lede afdelingens projektchef og projektledere og bygge holdet '
        'op med flere faste kolleger, som du selv ansætter',
        'Ansvar for økonomi, kvalitet og ordentlighed på sagerne',
        'Være tæt på kunderne og være med til at vinde nye opgaver i '
        'hele Vestsjælland',
        'Tæt koordinering med de øvrige bygge- og teknikfag på store '
        'fabriksbyggerier for pharma- og industrikunder',
        'Gå forrest med energi, så folk får lyst til at være en del af '
        'holdet',
        'Skabe overblik og styring på sagerne, så du ser problemerne, '
        'før de vokser',
        'Sige det tidligt, når noget skal løses, og bruge kollegerne i '
        'regionen',
        'Drive forretningen ordentligt og efter reglerne, også når det '
        'går stærkt',
        'Tiltrække dygtige folk og bygge et fast hold',
        'Erfaring som afdelingsleder, entreprisechef eller projektchef '
        'i VVS-entreprise, eller erfaren projektleder med VVS-baggrund',
        'VVS-faglig baggrund fx som maskinmester, VVS-installatør, '
        'VVS- og energiteknolog eller ingeniør',
        'Kende VVS-overenskomsten og akkordarbejdet og tale med '
        'montører, formænd og kunder på deres præmisser',
        'Tale og skrive dansk og kunne have din daglige gang i '
        'Kalundborg og Vestsjælland',
        'Fordele: personale- og økonomiansvar, store komplekse '
        'VVS-entrepriser i pharma eller industri, kunderelationer og '
        'vinde opgaver',
    ]
    EVID = [
        'Ansvar for egne entrepriser med P&L, tilbud og aflevering '
        '(ELOHVAC 2023-2026) og for 37 CAPEX-projekter hos Novo '
        'Nordisk i Kalundborg (2022-2024), hvor afdelingschefens '
        'talerapport og status blev holdt i samme rytme.',
        'Personaleansvar og rekruttering i praksis: 5 elektrikere og 3 '
        'lærlinge ansat og udviklet (ELOHVAC 2023-2026), 14 mand '
        'styret (Ventek-Air 2022) og ledelse af projektledere samt '
        'sparring på 37 projekter (Novo Nordisk 2022-2024).',
        'Økonomi, kvalitet og ordentlighed i hver status: fuldt P&L '
        'med dækningsgrad og efterkalkulation (ELOHVAC 2023-2026), '
        'KS fra første uge i 11 entrepriser og nul kritiske fund i 37 '
        'leverancer under GMP (Novo Nordisk 2022-2024).',
        'Kunder bygget fra nul og tilbud, der vandt opgaver (Data '
        'Power 2024-nu, ELOHVAC 2023-2026). Vestsjælland er et nyt '
        'marked for mig; kendskabet til Kalundborg er fra to års '
        'arbejde hos byens største bygherre og daglig pendling.',
        '37 samtidige projekter koordineret på tværs af engineering, '
        'indkøb og anlæg i pharma-miljøet (Novo Nordisk 2022-2024), '
        'samt 11 entrepriser med underentreprenører og formænd '
        'koordineret fra uge ét (Ventek-Air 2022).',
        'Egen virksomhed bygget fra nul med ansættelser, vagtplan og '
        'hold omkring opgaverne (ELOHVAC 2023-2026), 5 elektrikere og '
        '3 lærlinge holdt gennem tre år, og 14 mand samlet om 11 '
        'parallele anlæg (Ventek-Air 2022).',
        'Tavlemøder med flaskehalsanalyse, risici i hver status og '
        'beslutningslog med ejer og frist; 30-60-90-dagesplan med '
        'milepæle. Afvigelser blev taget i uge 1, før de voksede til '
        'mangelregninger.',
        'Månedsrapporter til ledelse og bygherre før kunden spurgte '
        '(Novo Nordisk 2022-2024), serviceaftaler fornyet uden '
        'kritiske afvigelser (ELOHVAC 2023-2026), og daglig dialog '
        'med montører, formænd og leverandører på pladsen.',
        'AB 18, KS og ændringslog med sporbarhed i egne entrepriser '
        '(ELOHVAC 2023-2026), LOTO og APV før pladsopstart, og nul '
        'kritiske afvigelser i 37 leverancer under GMP med FDA- og '
        'EMA-krav (Novo Nordisk 2022-2024).',
        'Lærlinge og elektrikere rekrutteret, oplært og udviklet med '
        '1:1 og MUS (ELOHVAC 2023-2026); 25 specialister holdt på '
        'samme plan i Kalundborg (Novo Nordisk 2022-2024); '
        'produktionsteam på 12 med vagtplanlægning (ARJ 2003-2010).',
        'Entrepriseansvar fra første tilbud til aflevering med '
        'underentreprenører, akkordbreve og dækningsgrad (ELOHVAC '
        '2023-2026), projektchef- og projektlederrolle på 37 '
        'CAPEX-projekter (Novo Nordisk 2022-2024) og 11 anlægs-'
        'projekter med 14 mand (Ventek-Air 2022).',
        'Elautoriseret maskinmester LV/MV/HV (Sikkerhedsstyrelsen '
        '2023) som faglig baggrund, VVS-nær erfaring med varme, køl, '
        'ventilation og procesrør fra Biofos-driften (2017-2022) og '
        'Novo-commissioningen (2022-2024), plus køleteknik fra AMU.',
        'VVS-overenskomsten og akkordarbejdet kender jeg i praksis: '
        'akkordbreve, opmåling, tildeling af akkord til sjak og '
        'regulering af mer- og mindrearbejde (bekræftet 12.11.2026), '
        'og dialogen med montører og formænd har været hverdagen i 15 '
        'år.',
        'Dansk i skrift og tale som arbejdssprog siden 2017; to års '
        'daglig pendling Måløv-Kalundborg (2022-2024) med ca. en time '
        'hver vej, og pharma-anlæggene i byen kendt indefra fra '
        'projekterne hos Novo Nordisk.',
        'Personaleansvar for 5+3 og økonomiansvar med fuldt P&L '
        '(ELOHVAC 2023-2026); VVS-entrepriser i pharma- og '
        'industri-miljø dokumenteret fra entrepriserne og '
        'ventilationsentrepriserne (Ventek-Air 2022); '
        'kunderelationer bygget fra nul (Data Power 2024-nu).',
    ]
    assert len(LABELS) == len(EVID) == len(KRAV) == 15
    for i, e in enumerate(EVID, 1):
        assert len(e) >= 110, (i, len(e))

    m.models_table('Krav og dokumentation · Afdelingsleder til '
                   'VVS-entreprise, Kalundborg, Bravida',
                   ('Krav i opslaget', 'Dokumentation'),
                   list(zip(LABELS, EVID)),
                   widths=(3400, 6946), compact=True)

    m.save(path, title='Shahram Ajloo · Ansøgning og CV · '
                       'Afdelingsleder til VVS-entreprise, Kalundborg, '
                       'Bravida')
    return path


if __name__ == '__main__':
    out = build(OUT)
    print(out)
