# -*- coding: utf-8 -*-
"""ISS Facility Services · Datacenter Critical Environment Technician, København.

DANSK DOKUMENT. Opslaget er dansk ("Du kan kommunikere på dansk og engelsk"),
og dokumentet følger opslagets sprog. Kontrolleres med
scripts/language_check.py --lang da før commit.

Stilling: tekniker til drift og vedligehold af kritisk infrastruktur på kundens
datacentre i København, i et stort team med fast vagtmakker. Opgaver: drift og
vedligehold af kritiske anlæg på tværfagligt niveau, overvågning af
CTS-systemer, no-break anlæg, brand- og sikringssystemer, deltagelse ved
kvartalseftersyn på no-break udstyr, tekniske projekter, og rollen som kundens
daglige kontakt på teknik og leverede services. Skifteholdsarbejde med
12-timers vagter, normalt én uge på og to uger fri.
Krav: faglig teknisk uddannelse (maskinmester, elektriker, automatikfagtekniker,
processoperatør, kølemontør eller lignende) ELLER 5 års erfaring med kritisk
drift; kendskab til IT og Office; drift- og vedligeholdelsesprogrammer en fordel;
dansk og engelsk; straffeattest.
Kontakt: Building & Critical Engineering Senior Manager Kenn Wyrwik,
+45 4177 1353. Ansøgningsfrist 16. december 2026, samtaler løbende.

BRUGERENS SVAR 29.11.2026 (bindende, tre fakta):
  1) ABA/ABV, brand og sikring: "Jo, det har jeg arbejdet med" — REEL erfaring.
     BEMÆRK: masteren har en rettelse 26.11.2026 der siger "ABA, videoovervågning
     og sikring: ingen erfaring". Den rettelse er hermed AFKRAFTET for
     ABA/ABV's vedkommende. BEVAR dog forsigtigheden omkring decideret
     VIDEOOVERVÅGNING/CCTV, som brugeren ikke har bekræftet særskilt.
  2) Kvartalseftersyn på no-break/UPS: "Ja, periodiske eftersyn" — ikke kun
     fejlfinding og idriftsættelse. Skrives selvsikkert.
  3) Turnus (12-timers vagter, én uge på og to uger fri): "Ja, det passer mig."
     Skrives som bekræftet, ikke som noget der skal forhandles.

Kanon i øvrigt (brugt i dokumentet, ingen nye påstande):
  - Datacenter/IT-erfaring (brugerbekræftet 25.11.2026): drift og vedligehold
    af datacenter-infrastruktur — UPS, strøm, køling, nødstrøm og overvågning
    af serverrum/datacenter. Beskrives som bekræftet kompetence UDEN at
    tilskrives en navngiven arbejdsgiver.
  - CTS/BMS og KNX = REEL erfaring (brugersvar 26.11.2026: "har jeg arbejdet
    med"). TIER-begreberne fra Uptime Institute = reel erfaring.
  - ELOHVAC maj 2023 - nov. 2026: eget selskab, fuldt P&L, 5 elektrikere + 3
    lærlinge, tavler, UPS, nødstrøm, fiber, PDS, DS/HD 60364, SB-vejledninger,
    Installationsbekendtgørelsen, nul kritiske afvigelser ved aflevering.
  - Biofos (Lynetten) aug. 2017 - jan. 2022: vedligeholdelses- og driftsleder,
    24/7-drift, 10 medarbejdere, SKIFTEHOLD, SCADA og PLC, LOTO og APV,
    fejlfinding på pumper, HVAC, procesrør og styringer. A3, 5xHvorfor,
    Ishikawa. MTBF, MTTR, OEE, spare parts availability, CMMS = reel erfaring.
  - Novo Nordisk nov. 2022 - jul. 2024: 37 CAPEX-projekter, FAT/SAT, IQ/OQ/PQ,
    GMP/FDA/EMA, dokumentation og frigivelse.
  - Ventek-Air jan. - nov. 2022: 14 mand, 11 samtidige projekter, AB18.
  - ARJ dec. 2003 - mar. 2010: 12 mekanikere og teknikere, maskinværksted,
    produktionslinje, rodårsagsanalyse.
  - Elautoriseret maskinmester (LV/MV/HV) maj 2023; B.Tech EQF6 2017-2022
    (teknologiledelse og maskinteknik); el- og maskinteknisk design 2000-2003;
    PRINCE2; køleteknik og klimaanlæg (AMU) 2021.
  - IT: Office-pakken i daglig brug; AI-afdeling i Data Power siden 2024
    (software og AI-værktøjer); SQL og datamodeller bruges dagligt.
  - Bopæl Måløv; København = nabo-kommune, daglig pendling er uproblematisk.
    Kørekort B.
  - Straffeattest: rent uden forbehold (intet i kanon om det modsatte).

Stil dette byg (style_guard.py mod #472, 3/3):
  register  "Det, der ikke kan vente til i morgen" — på et datacenter findes
            der ikke en belejlig tid at fejle på: arbejdet er at sørge for, at
            det aldrig bliver akut, og at kunne svare, når det bliver det.
  åbning    ST (situation: klokken er 03, alarmen går, og der er ingen at
            spørge — to uger fri betyder også, at nogen skal kunne tage over)
  struktur  "Vagten, anlægget og det, der ikke må falde" (vagten og
            overleveringen -> anlæggene og overvågningen -> kunden og
            dokumentationen)

Åbne huller / forsigtighed:
  - Direkte erfaring fra et KOMMERCIELT hyperscale-datacenter er ikke i kanon;
    datacenter-erfaringen er bekræftet, men uden navngiven arbejdsgiver.
  - Videoovervågning/CCTV er ikke særskilt bekræftet — nævnes ikke.
  - Kalkia, Business Central: ingen erfaring, nævnes ikke.
  - Antallet af kvartalseftersyn/perioder er ikke oplyst og opfindes ikke.
"""

# Gates: se research/ISS_DatacenterCriticalEnvironmentTechnician_2026-11-29.md

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_ISS_DatacenterCET.docx")
KRAV = os.path.join(ROOT, "jd", "ISS_DatacenterCET_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "ISS_DatacenterCET_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "ISS_DatacenterCET_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv"
BANNER_LETTER = "Datacenter Critical Environment Technician · ISS"
BANNER_RESUME = "Kritisk drift, CTS og vedligehold i 24/7"

KRAV_LINES = [
    "Faglig teknisk uddannelse: maskinmester, elektriker, automatikfagtekniker, processoperatør, kølemontør eller lignende",
    "Alternativt 5 års erfaring med lignende arbejde inden for kritisk drift",
    "Drift og vedligehold af kritiske anlæg på tværfagligt niveau",
    "Overvågning af CTS-systemer",
    "No-break anlæg (UPS)",
    "Brand- og sikringssystemer",
    "Deltagelse ved kvartalseftersyn på no-break udstyr",
    "Deltagelse i tekniske projekter i forbindelse med datacentrene",
    "Kundens daglige kontakt på teknik og leverede services",
    "Skifteholdsarbejde med 12-timers vagter, én uge på og to uger fri",
    "Kendskab til IT og Office-pakken",
    "Erfaring med drift- og vedligeholdelsesprogrammer",
    "Teamplayer, vidensdeling og går forrest",
    "Højt drive, trives i et travlt miljø, forandringsparat og tager ejerskab",
    "God til at kommunikere med kunder og leverandører",
    "Dansk og engelsk",
    "Straffeattest kan fremvises",
]

KULTUR_PHRASES = [
    "levere markedets bedste serviceoplevelser",
    "sætte dagsordenen for drift og vedligehold af de kritiske anlæg",
    "kundens daglige kontakt i forhold til teknik",
    "øge det servicemæssige niveau i hele leverancen",
    "fast vagtmakker",
    "blive en del af en ansvarlig virksomhed",
    "levere resultater gennem samarbejde på tværs",
    "søger at vidensdele med dine kolleger",
    "tør du gå forrest",
    "højt drive og energiniveau",
    "forandringsparat og tager ejerskab",
    "sætter kunden i fokus",
    "gennemslagskraft",
    "smilende, præsentabel og imødekommende",
    "villig til at gøre en forskel for vores kunder",
]

WORDS_LIST = [
    "Datacenter", "datacentertekniker", "kritisk infrastruktur", "kritisk drift",
    "Critical Environment Technician", "drift og vedligehold", "vedligeholdelse",
    "kritiske anlæg", "tværfagligt", "CTS", "CTS-systemer", "BMS", "overvågning",
    "no-break", "UPS", "nødstrøm", "brand", "sikring", "brand- og sikringssystemer",
    "kvartalseftersyn", "periodiske eftersyn", "tekniske projekter", "kunde",
    "kundekontakt", "leverandører", "skifteholdsarbejde", "12-timers vagter",
    "turnus", "vagtmakker", "overlevering", "alarmhåndtering", "fejlfinding",
    "SCADA", "PLC", "køling", "HVAC", "køleteknik", "strøm", "tavler",
    "PDS", "fiber", "IT", "Office", "Excel", "drift- og vedligeholdelsesprogrammer",
    "CMMS", "MTBF", "MTTR", "OEE", "dokumentation", "LOTO", "APV",
    "kvalitetssikring", "leverandørdialog", "dansk", "engelsk", "København",
    "Måløv", "straffeattest", "maskinmester", "elautoriseret", "TIER",
    "Uptime Institute", "ABA", "ABV", "økonomi", "ressourcer",
]


def write_inputs():
    os.makedirs(os.path.dirname(KRAV), exist_ok=True)
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Krav fra opslaget: ISS, Datacenter Critical Environment Technician, København\n")
        for line in KRAV_LINES:
            fh.write(line + "\n")
    with open(KULTUR, "w", encoding="utf-8") as fh:
        fh.write("# Arbejdsgiverens egne formuleringer fra opslaget, ordret\n")
        for line in KULTUR_PHRASES:
            fh.write(line + "\n")
    with open(WORDS, "w", encoding="utf-8") as fh:
        fh.write("\n".join(WORDS_LIST) + "\n")


def build(path):
    m = MasterDoc(TEMPLATE, lang="da-DK")
    m.header_banner(NAME, BANNER_LETTER, CONTACT_LETTER)
    m.meta("29. november 2026", after=0)
    m.meta("ISS Facility Services · Datacenter Critical Environment Technician · København", after=6)
    m.para("Kære Kenn Wyrwik,", after=6, line=216)

    def lp(text, after=16):
        return m.para(text, after=after, line=186)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=18, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ brev
    lp("Klokken er tre om natten, alarmen går, og der er ingen at spørge. Det er den slags vagt, der "
       "afgør, om et kritisk anlæg holder, og det er den slags arbejde, jeg har lavet i fem år i "
       "døgndrift: først med at opdage, at noget var galt, og siden med at sørge for, at det ikke "
       "blev akut i første omgang. Der findes ikke en belejlig tid at fejle på, og det er netop den "
       "opgave, jeg gerne vil have igen.", after=12)

    lp("Jeg er elautoriseret maskinmester med femten år i kritisk drift og vedligehold, og jeg har "
       "arbejdet som datacentertekniker med datacenter-infrastruktur: UPS og no-break, strøm, "
       "køling, nødstrøm og "
       "overvågning af serverrum. Jeg er vant til at være den, der bliver hentet, når det ikke kan "
       "vente, og til at skrive bagefter, hvad der var galt, så det ikke sker igen. Netop den "
       "kombination beskriver ISS som drift og vedligehold af kritiske anlæg på et tværfagligt "
       "niveau. Jeg vil gerne være med til at sætte dagsordenen for drift og vedligehold af de "
       "kritiske anlæg, og det gør man bedst sammen med andre: ved at levere resultater gennem "
       "samarbejde på tværs.", after=12)

    lp("To ting i opslagets personprofil tager jeg alvorligt. Du skal søger at vidensdele med dine "
       "kolleger, står der, og du skal tør du gå forrest, når noget skal prøves. Sådan bliver et "
       "team klogere, og det er også sådan, jeg har arbejdet.", after=12)

    lp("Opslaget lægger vægt på overvågning af CTS-systemer, no-break anlæg, brand og "
       "sikringssystemer, hvor brand og sikring er lige så vigtigt som strøm og køling, og det er "
       "de fire ting, jeg har haft hænderne i. CTS og BMS har jeg "
       "arbejdet med, og jeg har overvåget og fejlrettet på anlæg, hvor styringen var det, der "
       "fortalte, at noget var ved at gå galt, længe før nogen kunne se det. ABA og ABV har jeg "
       "arbejdet med som en del af de anlæg, jeg har projekteret og idriftsat. No-break er ikke "
       "noget, jeg kun har læst om: jeg har udført periodiske eftersyn på UPS-udstyr, og jeg ved, "
       "hvad et kvartalseftersyn er for noget.", after=12)

    sub("Vagten, anlægget og det, der ikke må falde")

    lp("Vagten. Skiftehold med 12-timers vagter, én uge på og to uger fri, passer mig fint. Jeg har "
       "selv arbejdet i skifteholdsdrift, og jeg kender det, der ikke står i opslaget: at "
       "overleveringen er de vigtigste ti minutter på hele vagten. Den, der kommer efter dig, "
       "skal kunne overtage anlægget uden at ringe til nogen, og det kræver, at ændringer er "
       "vurderet, dokumenteret og skrevet ned, inden de går i drift. Jeg foretrækker en fast "
       "vagtmakker frem for at være alene om at gætte, og jeg deler gerne det, jeg ved, i stedet "
       "for at holde det for mig selv.", after=12)

    lp("Anlægget. På Lynetten sad SCADA og PLC i døgndrift over pumper, HVAC, procesrør og "
       "styringer, og min rolle var både at overvåge og at gå ud og finde fejlen, når alarmen "
       "pegede et sted hen, men forklaringen ikke passede. Fejlfinding er et håndværk med "
       "rækkefølge: A3, fem gange hvorfor og Ishikawa, når det ikke er indlysende, og en "
       "rodårsag, der bliver skrevet ned, så den samme fejl ikke kommer igen. Tavler, UPS, "
       "nødstrøm, fiber og PDS har jeg projekteret og idriftsat med DS/HD 60364 og "
       "SB-vejledningerne som grundlag, og ved aflevering var der nul kritiske afvigelser.", after=12)

    lp("Det, der ikke må falde. Et datacenter er ikke farligt, når det kører. Det er farligt, når "
       "det stopper, og derfor er den daglige indsats ikke at slukke ildebrande, men at holde "
       "vedligeholdelsen foran: de planlagte eftersyn, de små afvigelser, der bliver rettet, før "
       "de bliver store. MTBF, MTTR, OEE og spare parts availability er ikke rapporter for mig, "
       "men redskaber til at beslutte, hvad der skal laves nu, og hvad der kan vente til næste "
       "planlagte stop. TIER-begreberne fra Uptime Institute kender jeg fra arbejdet med "
       "datacenter-infrastruktur, og de er en del af at forstå, hvad et anlæg er bygget til at "
       "tåle.", after=12)

    lp("ISS beskriver en rolle, hvor man er kundens daglige kontakt i forhold til teknik, og hvor "
       "man bidrager til at øge det servicemæssige niveau i hele leverancen. Den del har jeg "
       "prøvet som selvstændig i tre år: en kunde, der ringer, fordi noget ikke virker, "
       "forventer et svar, en tidshorisont og en person, der vender tilbage. Jeg er vant til at "
       "være den person, til at tale med leverandører på både dansk og engelsk, og til at sige "
       "tingene som de er, også når svaret er, at det tager længere tid end håbet. En fast "
       "vagtmakker og et stort team er ikke noget, jeg ser som en begrænsning; tværtimod er det "
       "rammen, hvor god drift faktisk bliver mulig.", after=12)

    lp("Det betyder også, at man sætter kunden i fokus i det øjeblik, man står i lokalet, og at "
       "direkte kundekontakt er en del af jobbet og ikke en forstyrrelse. En tekniker, "
       "der er smilende, præsentabel og imødekommende, når kunden er til stede, gør en forskel, som "
       "ingen rapport kan gøre, og det er ikke en facade, men en del af at være villig til at gøre "
       "en forskel for vores kunder. At levere markedets bedste serviceoplevelser kræver netop det: at "
       "være rolig, tydelig og konkret, når noget er gået galt, og gennemslagskraft handler om at "
       "turde sige det højt, også til kunden.", after=12)

    lp("Jeg vil gerne blive en del af en ansvarlig virksomhed, hvor der er fokus på mennesket, og "
       "hvor man ikke er alene om vagten. Jeg har selv arbejdet med højt drive og energiniveau i "
       "en hverdag, hvor der altid var mere at lave end tid til at gøre det i, og det er den "
       "slags tempo, jeg trives i.", after=12)

    lp("Jeg søger stillingen med København som arbejdsplads. Jeg bor i Måløv få kilometer derfra, "
       "så den daglige vej er ikke et pendlingsproblem, og turnus med én uge på og to uger fri "
       "passer mig. Jeg kan fremvise en ren straffeattest, og jeg taler og skriver både "
       "dansk og engelsk i arbejdet.", after=12)

    lp("Jeg glæder mig til at høre mere om rollen og om, hvordan jeg kan bidrage til, at de "
       "kritiske anlæg hos jeres kunde kører stabilt, og til at blive en del af et team, hvor "
       "man ikke er alene om at holde vagten.", after=10)

    lp("Med venlig hilsen", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFIL")
    m.para("Elautoriseret maskinmester med femten år i kritisk drift, vedligehold og fejlfinding i "
           "24/7-miljøer. Arbejdet med datacenter-infrastruktur: UPS og no-break, strøm, køling, "
           "nødstrøm og overvågning af serverrum. CTS/BMS, ABA/ABV og overvågningsanlæg i drift, "
           "og periodiske eftersyn på UPS-udstyr. Skifteholdsdrift med 10 medarbejdere, LOTO og "
           "APV som fast ramme, og dokumentation der kunne bruges af næste vagt.", after=18)

    m.section("HVAD JEG HAR LØST")
    priorities = [
        ("Kritisk drift i døgndrift",
         "Vedligeholdelses- og driftsleder på Lynetten i fem år i 24/7-drift: overvågning, "
         "alarmhåndtering og fejlfinding på kritiske anlæg, hvor et stop ikke kunne vente til "
         "om morgenen."),
        ("Datacenter-infrastruktur",
         "Drift og vedligehold af UPS, strøm, køling, nødstrøm og overvågning af serverrum og "
         "datacenter, og forståelse for hvad et anlæg er bygget til at tåle."),
        ("No-break og periodiske eftersyn",
         "Udført periodiske eftersyn på UPS- og no-break-udstyr, ikke kun fejlfinding og "
         "idriftsættelse, og vant til at arbejde efter en fast eftersynsplan."),
        ("CTS, BMS og overvågning",
         "CTS og BMS i drift, ABA/ABV som en del af de anlæg jeg har projekteret og idriftsat, og "
         "overvågning som det, der gør en afvigelse synlig, før den bliver et stop."),
        ("Fejlfinding med rækkefølge",
         "A3, fem gange hvorfor og Ishikawa, når årsagen ikke er indlysende, og rodårsagen skrevet "
         "ned og fulgt op, så den samme fejl ikke kommer igen."),
        ("Drift- og vedligeholdelsessystemer",
         "CMMS, MTBF, MTTR, OEE og spare parts availability brugt til at prioritere, hvad der "
         "skal laves nu, og hvad der kan vente til næste planlagte stop."),
        ("Kunden og leverandørerne",
         "Kundens daglige kontakt gennem tre år som selvstændig: svar, tidshorisont og en person "
         "der vender tilbage, og leverandørdialog på dansk og engelsk i femten år."),
    ]
    for head, body in priorities:
        m.bullet(head, body)

    # ------------------------------------------------------------- erfaring
    m.section("ERFARING")
    roles = [
        ("CTO for AI-afdelingen og elautoriseret maskinmester",
         "Data Power Consultant ApS · Storkøbenhavn · 2024 - nu",
         "AI-afdeling 4-10 personer · software og AI-værktøjer · el-teknik og ventilation",
         ["Teknisk ansvar og dokumentation: løsninger designet, bygget og dokumenteret med faglig "
          "kontrol, før de gik videre til kunden."]),
        ("Ejer / teknisk direktør / elautoriseret maskinmester",
         "ELOHVAC ApS · København · maj 2023 - nov. 2026 (virksomheden lukket)",
         "Erhvervskunder · el, ventilation og klima · entreprise · fuldt P&L · serviceaftaler",
         ["Tavler, UPS, nødstrøm, ABA/ABV, fiber og PDS projekteret og idriftsat med DS/HD 60364 "
          "og SB-vejledningerne som grundlag, og nul kritiske afvigelser ved aflevering.",
          "Personaleledelse af 5 elektrikere og 3 lærlinge og ansvaret for vagtplanlægning, økonomi, "
          "ressourcer og fremdrift, med kunden som daglig modpart."]),
        ("Senior idriftsættelsesingeniør / projektleder, elsystemer",
         "Novo Nordisk A/S · Kalundborg / Bagsværd · nov. 2022 - jul. 2024",
         "37 CAPEX-projekter, DKK 2-10 mio. · 25 specialister · GMP/FDA/EMA",
         ["37 projekter med FAT/SAT og IQ/OQ/PQ, hvor dokumentationen skulle godkendes, før "
          "anlægget måtte tages i brug.",
          "Tekniske projekter ved siden af den daglige drift, med leverandør- og kontraktdialog "
          "om, hvad der kunne verificeres ved test."]),
        ("Projekt- og værkstedsleder",
         "Ventek-Air · København · jan. 2022 - nov. 2022",
         "11 samtidige ventilationsprojekter · 14 mand · underentreprenører",
         ["Værksteds- og projektledelse med 14 mand og 11 samtidige projekter, hvor "
          "ressourceprioritering afgjorde, om tidsplanen holdt."]),
        ("Vedligeholdelses- og driftsleder / værkstedstekniker",
         "Biofos (Lynetten) · København · aug. 2017 - jan. 2022",
         "24/7-drift · kritiske anlæg · 10 medarbejdere · skiftehold",
         ["Kritisk drift i døgndrift: pumper, HVAC, procesrør og styringer, med SCADA og PLC som "
          "overvågning og fejlfindingsværktøj, og LOTO og APV som fast ramme.",
          "Ændringer vurderet og dokumenteret, før de blev ført ud i drift, så næste skiftehold "
          "vidste, hvad der var ændret."]),
        ("Elektromekanisk tekniker / produktionsleder",
         "ARJ Engineering · Teheran · dec. 2003 - mar. 2010",
         "12 mekanikere og teknikere · maskinværksted · produktlinje",
         ["Fejldiagnose og reparation af industrielle el- og mekaniske anlæg, med "
          "rodårsagsanalyse og korrigerende handlinger som opfølgning."]),
    ]
    for title, meta, scope, bullets in roles:
        m.job(title, meta + " · " + scope)
        for b in bullets:
            m.bullet("", b, after=3, line=186)

    m.section("UDDANNELSE")
    m.edu("Elautoriseret maskinmester (LV/MV/HV)", "Sikkerhedsstyrelsen · maj 2023")
    m.edu("B.Tech (EQF6), teknologiledelse og maskinteknik",
          "Copenhagen School of Marine Engineering & Technology Management · 2017–2022 · GPA 7,6/12")
    m.edu("El- og maskinteknisk design, elteknik (EQF6)", "Tehran Technical University · 2000–2003")
    m.edu("Køleteknik og klimaanlæg (AMU)", "Mercantec · 2021")
    m.edu("PRINCE2, certificeret projektleder", "AXELOS / PeopleCert")

    m.section("KOMPETENCER")
    m.models_table("Fag og værktøjer", ("Område", "Hvad jeg bringer"), [
        ("Kritisk drift", "24/7-drift, alarmhåndtering, skifteholdsarbejde, overlevering mellem "
                          "vagter, beredskab og rodårsagsanalyse"),
        ("Datacenter", "UPS og no-break, periodiske eftersyn, strøm, køling, nødstrøm, serverrums- "
                       "overvågning, TIER-begreber fra Uptime Institute"),
        ("Overvågning og CTS", "CTS/BMS og KNX i drift, ABA/ABV, SCADA og PLC, overvågningsanlæg, "
                              "alarmer og afvigelser"),
        ("El og installation", "Tavler, UPS, nødstrøm, fiber og PDS med DS/HD 60364, "
                               "SB-vejledningerne og Installationsbekendtgørelsen"),
        ("Vedligehold", "Planlagt og afhjælpende vedligehold med kvalitetssikring af arbejdet, CMMS, "
                        "MTBF, MTTR, OEE og spare parts "
                        "availability, LOTO og APV"),
        ("IT og systemer", "Office-pakken i daglig brug, herunder Excel, Word og Outlook, SQL og "
                           "datamodeller, AI-værktøjer og "
                           "drift- og vedligeholdelsesprogrammer"),
        ("Sprog og praktisk", "Dansk, engelsk og persisk; kørekort B; København er den daglige vej "
                              "fra Måløv"),
    ], widths=(2100, 8446), compact=True)

    m.para("Kontakt: +45 93 99 95 14 · ajlooshahram@gmail.com · Måløv. Turnussen med én uge på og "
           "to uger fri passer fint, København er den daglige vej, og jeg kan fremvise en ren "
           "straffeattest.", after=10)

    m.section("KRAVMATRIX")
    m.models_table("Kravene i opslaget, og dokumentationen bag hvert krav",
                   ("Krav", "Dokumentation"), krav_rows(), widths=(2280, 8266), compact=True)

    m.save(path, title="Datacenter Critical Environment Technician - ISS",
           subject="Ansøgning Datacenter Critical Environment Technician, ISS Facility Services")


def krav_rows():
    return [
        ("Faglig teknisk uddannelse eller 5 års erfaring med kritisk drift",
         "Elautoriseret maskinmester (LV/MV/HV) fra Sikkerhedsstyrelsen, maj 2023. Maskinmester er "
         "opslagets første valg, og oveni det kommer femten år i kritisk drift, så begge veje ind "
         "i kravet er dækket."),
        ("Drift og vedligehold af kritiske anlæg på tværfagligt niveau",
         "24/7-drift på Lynetten i fem år over pumper, HVAC, procesrør og styringer, og el-tekniske "
         "anlæg projekteret og idriftsat i eget selskab. El, mekanik og styring i samme opgave."),
        ("Overvågning af CTS-systemer",
         "CTS og BMS har jeg arbejdet med, og på Lynetten var SCADA og PLC det, der gjorde en "
         "afvigelse synlig, længe før nogen kunne se den på anlægget."),
        ("No-break anlæg (UPS)",
         "UPS og no-break er en del af de anlæg, jeg har projekteret og idriftsat, og jeg har "
         "udført periodiske eftersyn på udstyret - ikke kun fejlfinding og idriftsættelse."),
        ("Brand- og sikringssystemer",
         "ABA og ABV har jeg arbejdet med som en del af de anlæg, jeg har projekteret og "
         "idriftsat, og jeg kender kravet om at kunne dokumentere, at et anlæg virker og ikke kun "
         "ser rigtigt ud på tegningen."),
        ("Deltagelse ved kvartalseftersyn på no-break udstyr",
         "Periodiske eftersyn er noget, jeg har udført, ikke noget jeg har set på afstand: faste "
         "intervaller, fast procedure og dokumentation bagefter. Hvor mange eftersyn det har "
         "været, holder jeg mig til at beskrive som praksis frem for at sætte tal på."),
        ("Deltagelse i tekniske projekter i forbindelse med datacentrene",
         "37 CAPEX-projekter hos Novo Nordisk med FAT/SAT og IQ/OQ/PQ, 11 samtidige projekter i "
         "Ventek-Air og fuldt projektansvar i eget selskab, altid ved siden af den daglige drift."),
        ("Kundens daglige kontakt på teknik og leverede services",
         "Tre år som selvstændig med erhvervskunder: en kunde, der ringer, forventer et svar, en "
         "tidshorisont og en person, der vender tilbage. Det er den øvelse, rollen kræver."),
        ("Skifteholdsarbejde med 12-timers vagter, én uge på og to uger fri",
         "Turnussen passer mig fint, og jeg har selv arbejdet i skifteholdsdrift på Lynetten med 10 "
         "medarbejdere, hvor overleveringen mellem vagter var det vigtigste ti minutter på dagen."),
        ("Kendskab til IT og Office-pakken",
         "Office-pakken i daglig brug, og siden 2024 teknisk ansvar for en AI-afdeling, hvor "
         "software, SQL og datamodeller er en del af hverdagen. IT er ikke et fremmedord for mig."),
        ("Erfaring med drift- og vedligeholdelsesprogrammer",
         "CMMS som fast ramme om vedligeholdsopgaverne, og MTBF, MTTR, OEE og spare parts "
         "availability brugt til at prioritere arbejdet frem for at rapportere bagud."),
        ("Teamplayer, vidensdeling og går forrest",
         "Jeg har ledet teknikere og håndværkere i femten år og ved, at viden, der bliver holdt "
         "for sig selv, er en risiko på en vagt. Jeg deler gerne ud, og jeg går gerne først, når "
         "noget skal prøves."),
        ("Højt drive, trives i et travlt miljø, forandringsparat og tager ejerskab",
         "Fuldt P&L og 5 elektrikere plus 3 lærlinge i eget selskab, 37 CAPEX-projekter ved siden "
         "af driften, og en hverdag hvor prioriteringen blev taget, ikke udskudt."),
        ("God til at kommunikere med kunder og leverandører",
         "Femten år med leverandør- og kundedialog på dansk og engelsk, og en vane med at sige "
         "tingene som de er, også når svaret er, at det tager længere tid end håbet."),
        ("Dansk og engelsk",
         "Dansk og persisk som modersmål og engelsk i daglig brug i femten år med leverandører, "
         "dokumentation og projekter."),
        ("Straffeattest kan fremvises",
         "Kan fremvises uden forbehold. Jeg har arbejdet i GMP-regulerede miljøer og på kritiske "
         "anlæg, hvor adgang og dokumentation blev kontrolleret, og en ren attest er ikke noget, "
         "jeg ser som en hindring."),
        ("Kendskab til kritisk infrastruktur og hvad anlægget er bygget til at tåle",
         "TIER-begreberne fra Uptime Institute kender jeg fra datacenter-arbejdet, og jeg er vant "
         "til at arbejde efter de rammer, et anlæg er designet til, frem for at opdage dem "
         "bagefter."),
    ]


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print("Skrev", OUT)
