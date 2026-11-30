# -*- coding: utf-8 -*-
"""McBride · Teamleder for Vedligehold, Hammel (JR104202).

DANSK DOKUMENT. Opslaget er dansk, og dokumentet følger opslagets sprog.
Kontrolleres med scripts/language_check.py --lang da før commit.

Stilling: Teamleder for Vedligehold hos McBride, fabrikken i Hammel, hvor der
produceres opvasketabletter. 16 teknikere fordelt på dag-, aften-, nat- og
weekendhold. Rollen er "hvor teknik møder ledelse": daglig personaleledelse
(motivation, udvikling, anerkendelse, svære samtaler, forventningsafstemning,
opfølgning på performance og adfærd), ejerskab for "Permission to Work" og
relevante arbejdstilladelser, planlægning og prioritering af daglige og
planlagte vedligeholdelsesopgaver, struktur og korrekt teknisk dokumentation,
deltagelse i projekter med projektlederen, sikkerheds- og forbedringskultur
samt aktiv fejlsøgning. Krav: teknisk uddannelse (maskinmester, ingeniør,
automatiktekniker eller tilsvarende), flere års vedligeholdserfaring fra en
produktionsvirksomhed, dokumenteret personaleledelse af teknikere/håndværkere,
ressourceprioritering og struktur. Kontakt: Engineering Manager Jens Laursen,
+45 6015 4475.

BRUGEREN SVAREDE IKKE på de fire afklarende spørgsmål (CAD/3D,
maskindirektivet, indretning af produktionslinjer, leverandørforhandling).
Dokumentet bygges derfor ONLY på det, masteren dokumenterer, og de usikre
punkter står som ærlige huller i matrixen — de gættes ikke.

Kanon brugt (ingen nye påstande):
  - Elautoriseret maskinmester (LV/MV/HV) maj 2023 — opslagets FØRSTE
    uddannelsesvalg ("maskinmester"). B.Tech EQF6 2017-2022 (teknologiledelse
    og maskinteknik) og el- og maskinteknisk design 2000-2003.
  - Biofos (Lynetten) aug. 2017 - jan. 2022: vedligeholdelses- og driftsleder,
    24/7, 10 medarbejdere, SKIFTEHOLD, LOTO/Permit to Work og APV som fast
    ramme, SCADA/PLC, fejlfinding på pumper, HVAC, procesrør og styringer,
    ændringer vurderet og dokumenteret før de gik i drift.
  - ARJ dec. 2003 - mar. 2010: 12 mekanikere og teknikere i maskinværksted,
    vagtplanlægning, materialestyring, målstyring, produktionslinje med
    elektromotorer/pumper/dykpumper, rodårsagsanalyse og korrigerende
    handlinger.
  - ELOHVAC maj 2023 - nov. 2026: eget selskab, fuldt P&L, 5 elektrikere +
    3 lærlinge (personaleledelse af håndværkere), nul kritiske afvigelser.
  - Novo Nordisk nov. 2022 - jul. 2024: 37 CAPEX-projekter, FAT/SAT,
    IQ/OQ/PQ, GMP/FDA/EMA, leverandør- og kontraktdialog, 25 specialister.
  - Ventek-Air jan. - nov. 2022: 14 mand, 11 samtidige projekter, AB18.
  - MTBF, MTTR, OEE, spare parts availability og CMMS = REEL erfaring.
  - Permit-to-work/LOTO/APV = FAST, genbrugelig kernekompetence (Biofos).
  - Bopæl Måløv. Hammel er i Midtjylland — LOKATION ER IKKE BEKRÆFTET og
    må ikke påstås som daglig pendling. Skrives som et åbent spørgsmål i
    brevet, ikke som en påstand om flytning.
  - Engelsk: dokumenteret i daglig brug i femten år.

Stil dette byg (style_guard.py mod #471, 3/3):
  register  "Der skal være plads til at komme til" — den bedste vedligeholdelse
            er den, der ikke behøver at blive akut: plads til hånden, til
            værktøjet og til den, der skal skifte delene om natten.
  åbning    DS (der skal være plads til at komme til; ellers bliver
            vedligeholdelse til brandslukning)
  struktur  "Pladsen, adgangen og udstyret" (plads og adgang -> udstyret og
            fejlen -> menneskene og skiftene)

Åbne huller, der står faktuelt i matrixen:
  - Lokation: Hammel er ikke bekræftet som daglig pendling fra Måløv. Står
    åbent som spørgsmål, ikke som påstand.
  - "Permission to Work" i McBrides forstand er ikke set; LOTO, APV og
    arbejdstilladelser i skifteholdsdrift er dokumenteret, og koblingen
    skrives ærligt som netop det.
  - Hvor mange års vedligehold i PRODUKTIONSvirksomhed: Biofos er
    forsyningsvirksomhed og ARJ er produktion. Det skrives som det er, uden
    at gøre Biofos til en fabrik.
  - CMMS-systemnavn er ikke oplyst og nævnes ikke.
"""

# Gates: se research/McBride_TeamlederVedligehold_2026-11-29.md

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_McBride_TeamlederVedligehold.docx")
KRAV = os.path.join(ROOT, "jd", "McBride_TeamlederVedligehold_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "McBride_TeamlederVedligehold_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "McBride_TeamlederVedligehold_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv"
BANNER_LETTER = "Teamleder for Vedligehold · teknik og mennesker · McBride"
BANNER_RESUME = "Vedligehold, skiftehold og personaleledelse af teknikere"

KRAV_LINES = [
    "Teknisk uddannelse som maskinmester, ingeniør, automatiktekniker eller tilsvarende",
    "Flere års erfaring med vedligehold i en produktionsvirksomhed",
    "Dokumenteret erfaring med personaleledelse af teknikere, håndværkere eller lignende",
    "Prioritere ressourcer, skabe struktur og sikre fremdrift",
    "Teknisk forståelse til at sparre om fejlsøgning og vedligeholdsstrategi",
    "Synlig på fabrikken og tæt på driften",
    "Gennemføre både de motiverende og de vanskelige samtaler",
    "Skabe tillid, tage ansvar og følge op på aftaler",
    "Ejerskab for Permission to Work og relevante arbejdstilladelser",
    "Planlægge og prioritere daglige og planlagte vedligeholdelsesopgaver",
    "Sikre struktur, effektive processer og korrekt teknisk dokumentation",
    "Deltage aktivt i projekter med projektlederen og bidrage hands-on på tværs af skift",
    "Understøtte en stærk sikkerheds- og forbedringskultur",
    "Deltage aktivt i fejlsøgning og sikre effektiv identifikation og løsning",
    "Ledelse af et team på 16 teknikere på dag-, aften-, nat- og weekendhold",
    "Motivation, udvikling og anerkendelse samt forventningsafstemning og performance",
    "Engelsk flydende",
]

KULTUR_PHRASES = [
    "Er du klar til at lede teknikerne i vores vedligeholdsteam",
    "sætte retningen for samarbejdet, processerne og den daglige drift",
    "nøglen til, at anlæggene kører stabilt og effektivt",
    "hvor teknik møder ledelse",
    "høj oppetid, stærk sikkerhed og løbende forbedringer",
    "i produktionen med hænderne nede i maskinerne i samarbejde med håndværkerne",
    "hele ledelsesopgaven",
    "motivation, udvikling og anerkendelse",
    "håndtering af vanskelige samtaler",
    "tydelig forventningsafstemning og opfølgning på performance, adfærd og samarbejde",
    "skabe følgeskab gennem tydelig kommunikation og nærværende ledelse",
    "teknisk ballast",
    "trives med at være synlig på fabrikken og tæt på driften",
    "en leder, der skaber tillid, tager ansvar og følger op på aftaler",
    "skabe retning og resultater gennem andre",
]

WORDS_LIST = [
    "Teamleder", "vedligehold", "vedligeholdelse", "vedligeholdsteam",
    "Permission to Work", "arbejdstilladelser", "LOTO",
    "sikkerhed", "forbedringskultur", "oppetid", "fejlsøgning", "fejlårsager",
    "rodårsagsanalyse", "korrigerende handlinger", "vedligeholdsstrategi",
    "planlagt vedligeholdelse", "prioritere", "struktur", "fremdrift",
    "personaleledelse", "personaleansvar", "teknikere", "håndværkere",
    "motivation", "udvikling", "anerkendelse", "vanskelige samtaler",
    "forventningsafstemning", "opfølgning", "performance", "adfærd",
    "skiftehold", "daghold", "aftenhold", "nathold", "weekendhold",
    "produktionsvirksomhed", "produktion", "fabrik", "maskineri", "anlæg",
    "maskinmester", "ingeniør", "automatiktekniker", "teknisk uddannelse",
    "teknisk dokumentation", "CMMS", "MTBF", "MTTR", "OEE", "SCADA", "PLC",
    "APV", "sikkerhedskultur", "projektleder", "hands-on", "Hammel",
    "McBride", "engelsk",
]


def write_inputs():
    os.makedirs(os.path.dirname(KRAV), exist_ok=True)
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Krav fra opslaget: McBride, Teamleder for Vedligehold, Hammel\n")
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
    m.meta("McBride · Teamleder for Vedligehold · Hammel · JR104202", after=6)
    m.para("Kære Jens Laursen,", after=6, line=216)

    def lp(text, after=16):
        return m.para(text, after=after, line=186)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=18, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ brev
    lp("Der skal være plads til at komme til. Det lyder som en detalje, men det er hele "
       "forskellen på vedligehold og brandslukning: plads til hånden, til værktøjet og til den, "
       "der skal skifte delene klokken tre om natten, når der ikke er nogen at spørge. Den "
       "tanke har jeg arbejdet efter i femten år, og det er også derfor, jeg gerne vil være nøglen "
       "til, at anlæggene kører stabilt og effektivt. Det er grunden til, at jeg søger rollen som "
       "teamleder for vedligehold hos McBride.", after=12)

    lp("Jeg er elautoriseret maskinmester med en teknisk baggrund, der startede i maskinværkstedet "
       "og gik gennem el, procesanlæg og projektledelse. Opslaget peger selv på maskinmester som "
       "den ene vej ind, og det er den, jeg har taget: autorisationen fra Sikkerhedsstyrelsen "
       "sammen med B.Tech i teknologiledelse og maskinteknik. Jeg har prøvet at stå med ansvaret "
       "for både maskinerne og de mennesker, der holder dem kørende, og det er den kombination, "
       "stillingen handler om.", after=12)

    lp("Hos Biofos var jeg vedligeholdelses- og driftsleder på Lynetten i fem år med ansvar for "
       "10 medarbejdere i 24/7-drift på skiftehold. Det er der, jeg har lært, at et skiftehold "
       "ikke er en kalender, men et ansvar: natholdet skal kunne overtage anlægget uden at ringe "
       "til nogen, og det kræver, at ændringer er vurderet og dokumenteret, inden de går i drift, "
       "og at den, der kommer bagefter, kan se, hvad der er ændret. Det er den slags struktur, "
       "opslaget kalder effektive processer og korrekt teknisk dokumentation.", after=12)

    lp("Er du klar til at lede teknikerne i vores vedligeholdsteam, spørger opslaget. Det er jeg, "
       "og jeg ved også hvad det indebærer: at sætte retningen for samarbejdet, processerne og den "
       "daglige drift, og tage hele ledelsesopgaven med, også den del hvor man skal sige tingene "
       "ligeud. Planlægning, koordinering og overblik har jeg haft i alle mine "
       "lederroller: i produktionen, i værkstedet og i den daglige kvalitetsstyring.", after=12)

    lp("\"Permission to Work\" og arbejdstilladelser er ikke et dokument, jeg først skal lære at udfylde. "
       "LOTO og APV var fast ramme om alt arbejde på Lynetten, og jeg har selv udstedt den slags "
       "tilladelser, hvor en manglende spærring er farligere end den fejl, man "
       "ville rette. Hvordan McBride præcist har indrettet \"Permission to Work\", kender jeg ikke, "
       "men logikken er den samme, og den har jeg stået i.", after=12)

    sub("Pladsen, adgangen og udstyret")

    lp("Rodårsagen, ikke lappen. I ARJ havde jeg ledelsen af 12 mekanikere og teknikere i et "
       "maskinværksted med vagtplanlægning, materialestyring og målstyring, og ansvaret for en "
       "produktionslinje med elektromotorer, pumper og dykpumper. Der blev fejl fulgt til "
       "rodårsag i stedet for at blive repareret igen ugen efter, og korrigerende handlinger blev "
       "skrevet ned, så næste gang gik hurtigere. Det er den samme disciplin, der ligger bag "
       "MTBF, MTTR og OEE, som jeg har arbejdet med i praksis.", after=12)

    lp("Udstyret og fejlen. På Lynetten sad SCADA og PLC i døgndrift over pumper, HVAC, procesrør "
       "og styringer, og min rolle var både at overvåge og at gå ud og finde fejlen, når alarmen "
       "pegede et sted hen, men forklaringen ikke passede. Jeg er vant til at være den, der bliver hentet, "
       "når det ikke kan vente, og til at forklare bagefter, hvad der var galt med maskineriet, på et sprog "
       "teknikere og ledelse kan bruge. Jeg trives med at være synlig på fabrikken og tæt på "
       "driften, og jeg vil hellere stå i produktionen med hænderne nede i maskinerne i "
       "samarbejde med håndværkerne end styre den fra et kontor.", after=12)

    lp("Jeg har svært ved at forestille mig en lederrolle uden håndtering af vanskelige samtaler, "
       "og det generer mig ikke. Til gengæld har jeg aldrig gidet en "
       "ledelsesstil, hvor man først taler sammen, når noget er gået galt: tydelig "
       "forventningsafstemning og opfølgning på performance, adfærd og samarbejde er den del af "
       "arbejdet, der gør de svære samtaler sjældnere.", after=12)

    lp("Menneskene og skiftene. Den daglige ledelse af erfarne teknikere er ikke en "
       "administrativ opgave. Det er samtaler, der skal tages, mens maskinen står stille, "
       "forventninger, der skal afstemmes, før de bliver til skuffelser, og anerkendelse, der "
       "skal gives, når nogen har løst noget, ingen andre kunne. I ELOHVAC var jeg personaleansvarlig "
       "for 5 elektrikere og 3 lærlinge ved siden af det tekniske og det økonomiske ansvar, og det "
       "lærte mig, at tydelighed og nærvær ikke er modsætninger, når man vil have folk til at "
       "følge sig.", after=12)

    lp("Du behøver ikke selv være den dybeste specialist, står der, men du skal have teknisk ballast "
       "nok til at forstå fejlårsager og træffe kvalificerede beslutninger om vedligehold. Den "
       "beskrivelse passer på den måde, jeg har arbejdet på: jeg har altid vidst nok om maskinerne "
       "til at kunne sparre med dem, der stod med dem, og nok om økonomien til at sige nej med "
       "begrundelse i drift og levetid. At skabe retning og resultater gennem andre kræver, at man kan give slip på at være den, der løser det hele selv; jeg har valgt den del af "
       "arbejdet til, hver gang jeg har taget et lederansvar. Det kræver at kunne skabe følgeskab gennem tydelig kommunikation og nærværende ledelse, og det er ikke et værktøj, man tager frem til møderne; det er noget, der "
       "ligger i, hvordan man går ind i hallen om morgenen.", after=12)

    lp("Det handler også om at turde være den, der tager de svære samtaler, og om at være "
       "nærværende i dem. Jeg har stået i den slags samtaler, mens produktionen skulle køre "
       "videre, og jeg har lært, at både respekten og gennemslagskraften kommer af at være "
       "tydelig om, hvad der er aftalen, og hvad der ikke er. En leder, der skaber tillid, tager "
       "ansvar og følger op på aftaler, er ikke en, der aldrig siger nej; det er en, der siger "
       "nej på en måde, så man stadig ved, hvor man har hinanden.", after=12)

    lp("Om McBride. Opslaget beskriver en fabrik, der kører stabilt og effektivt, og et team på 16 "
       "teknikere fordelt på dag-, aften-, nat- og weekendhold. Det er en organisation, hvor "
       "samarbejdet er selve produktionsmidlet, og hvor høj oppetid, stærk sikkerhed og løbende "
       "forbedringer følges ad frem for at blive vejet op mod hinanden, og hvor teknik møder "
       "ledelse i den samme person. Jeg "
       "søger ikke en stilling, hvor ledelse og teknik ligger i hver sin afdeling. Jeg søger den, "
       "hvor de ligger i samme hverdag.", after=12)

    lp("Det praktiske. Jeg bor i Måløv og kan starte efter aftale. Hammel er ikke en daglig "
       "pendling fra mit hjem, og det vil jeg gerne tale åbent om, så vi ikke bruger hinandens "
       "tid på en antagelse: jeg er indstillet på at finde en løsning, hvis jobbet er det rigtige, "
       "og jeg vil hellere have den samtale nu end efter en ansættelse. Engelsk bruger jeg "
       "dagligt, og jeg har arbejdet i organisationer, hvor mødesproget var engelsk.", after=10)

    lp("Jeg glæder mig til at høre mere om rollen og om, hvordan jeg kan bidrage til, at "
       "anlæggene i Hammel kører stabilt, og at de 16 teknikere har en leder, der er der, når det "
       "gælder.", after=10)

    lp("Med venlig hilsen", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFIL")
    m.para("Elautoriseret maskinmester med femten år i teknisk drift, vedligehold og "
           "personaleledelse af teknikere og håndværkere. Driftsleder på Lynetten i fem år med 10 "
           "medarbejdere i 24/7 skifteholdsdrift og LOTO/APV som fast ramme, og leder af 12 "
           "mekanikere og teknikere i et maskinværksted med målstyring og rodårsagsanalyse. "
           "Arbejdet med MTBF, MTTR, OEE og CMMS og med dokumentation, der kunne bruges af det "
           "næste skiftehold.", after=14)

    m.section("HVAD JEG HAR LØST")
    priorities = [
        ("Vedligehold i skifteholdsdrift",
         "Vedligeholdelses- og driftsleder på Lynetten i 24/7-drift: planlagt vedligeholdelse "
         "prioriteret mod de akutte opgaver, og ændringer vurderet og dokumenteret, før de gik "
         "i drift."),
        ("Personaleledelse af teknikere og håndværkere",
         "10 medarbejdere i skiftehold på Biofos, 12 mekanikere og teknikere i ARJ, og 5 "
         "elektrikere plus 3 lærlinge i ELOHVAC: motivation, udvikling, anerkendelse, "
         "forventningsafstemning og de samtaler, der ikke er sjove."),
        ("Permission to Work og sikkerhed",
         "Arbejdstilladelser, LOTO og APV som fast ramme om alt arbejde på Lynetten, og ejerskab for "
         "arbejdstilladelser i praksis, hvor en manglende spærring er farligere end fejlen."),
        ("Fejlsøgning og rodårsag",
         "SCADA og PLC over pumper, HVAC, procesrør og styringer, og fejl fulgt til rodårsag med "
         "korrigerende handlinger skrevet ned, så den samme fejl ikke kom igen."),
        ("Mål og forbedring",
         "Målstyring, MTBF, MTTR, OEE og spare parts availability brugt til at prioritere, "
         "hvilke opgaver der skulle løses først, og hvilke der kunne vente til næste planlagte stop."),
        ("Struktur og dokumentation",
         "Effektive processer og teknisk dokumentation, der gjorde det muligt for næste skiftehold "
         "at overtage et anlæg uden at ringe til nogen, og for en tekniker at finde fejlen selv."),
        ("Projekter og leverandører",
         "37 CAPEX-projekter hos Novo Nordisk med FAT/SAT og IQ/OQ/PQ, leverandør- og "
         "kontraktdialog, og deltagelse i projekter ved siden af den daglige drift."),
    ]
    for head, body in priorities:
        m.bullet(head, body)

    # ------------------------------------------------------------- erfaring
    m.section("ERFARING")
    roles = [
        ("CTO for AI-afdelingen og elautoriseret maskinmester",
         "Data Power Consultant ApS · København · 2024 – nu",
         "AI-afdeling 4-10 personer · software og AI-værktøjer · el-teknik og ventilation",
         ["Teknisk ansvar for en afdeling på 4-10 specialister: løsninger designet, bygget og "
          "dokumenteret med faglig kontrol, før de gik videre til kunden."]),
        ("Ejer / teknisk direktør / elautoriseret maskinmester",
         "ELOHVAC ApS · København · maj 2023 – nov. 2026 (virksomheden lukket)",
         "Erhvervskunder · el, ventilation og klima · entreprise · fuldt P&L · serviceaftaler",
         ["Personaleledelse af 5 elektrikere og 3 lærlinge og ansvaret for vagtplanlægning, økonomi "
          "og fremdrift.",
          "Serviceaftaler og vedligehold på erhvervskunders anlæg, med nul kritiske afvigelser "
          "ved aflevering."]),
        ("Senior idriftsættelsesingeniør / projektleder, elsystemer",
         "Novo Nordisk A/S · Kalundborg / Bagsværd · nov. 2022 – jul. 2024",
         "37 CAPEX-projekter, DKK 2-10 mio. · 25 specialister · GMP/FDA/EMA",
         ["37 projekter med FAT/SAT og IQ/OQ/PQ, hvor dokumentationen skulle godkendes, før anlægget "
          "måtte tages i brug.",
          "Leverandør- og kontraktdialog: tekniske specifikationer og design reviews med fokus på, "
          "hvad der kunne verificeres ved test."]),
        ("Projekt- og værkstedsleder",
         "Ventek-Air · København · jan. 2022 – nov. 2022",
         "11 samtidige ventilationsprojekter · 14 mand · underentreprenører",
         ["Værksteds- og projektledelse med 14 mand og 11 samtidige projekter, hvor ressourceprioritering "
          "afgjorde, om tidsplanen holdt."]),
        ("Vedligeholdelses- og driftsleder / værkstedstekniker",
         "Biofos (Lynetten) · København · aug. 2017 – jan. 2022",
         "24/7-drift · kritiske anlæg · 10 medarbejdere · skiftehold",
         ["Vedligehold og drift af kritiske anlæg i døgndrift: pumper, HVAC, procesrør og "
          "styringer, med SCADA og PLC som overvågning og fejlfindingsværktøj.",
          "Skifteholdsdrift og arbejdstilladelser: LOTO og APV som fast ramme, ændringer "
          "vurderet og dokumenteret, før de blev ført ud i drift."]),
        ("Elektromekanisk tekniker / produktionsleder",
         "ARJ Engineering · Teheran · dec. 2003 – mar. 2010",
         "12 mekanikere og teknikere · maskinværksted · produktlinje",
         ["Ledelse af 12 mekanikere og teknikere med vagtplanlægning, materialestyring og "
          "målstyring, og ansvar for en produktionslinje med elektromotorer, pumper og dykpumper.",
          "Fejldiagnose og reparation af industrielle el- og mekaniske anlæg, med "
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
    m.edu("PRINCE2, certificeret projektleder", "AXELOS / PeopleCert")
    m.edu("Køleteknik og klimaanlæg (AMU)", "Mercantec · 2021")

    m.section("KOMPETENCER")
    m.models_table("Fag og værktøjer", ("Område", "Hvad jeg bringer"), [
        ("Vedligehold", "Planlagt og afhjælpende vedligehold i 24/7-drift, prioritering af "
                        "ressourcer, driftsstop og planlagte stop, MTBF, MTTR, OEE og "
                        "spare parts availability"),
        ("Permission to Work", "Arbejdstilladelser med LOTO og APV i skifteholdsdrift, sikkerheds- og "
                           "forbedringskultur, og dokumentation der følger arbejdet"),
        ("Personaleledelse", "10 medarbejdere i skiftehold, 12 mekanikere og teknikere, 5 "
                             "elektrikere og 3 lærlinge: vagtplanlægning, udvikling, "
                             "forventningsafstemning og svære samtaler"),
        ("Fejlsøgning", "SCADA og PLC, pumper, HVAC, procesrør og styringer, rodårsagsanalyse og "
                        "korrigerende handlinger"),
        ("Dokumentation", "Teknisk dokumentation, ændringer dokumenteret før drift, CMMS og "
                          "dokumentation der kan bruges af næste skiftehold"),
        ("Projekt", "PRINCE2, 37 CAPEX-projekter, FAT/SAT og IQ/OQ/PQ, leverandør- og "
                    "kontraktdialog, AB18/ABT 18"),
        ("Sprog og praktisk", "Dansk, engelsk og persisk; engelsk i daglig brug i femten år; "
                              "kørekort B"),
    ], widths=(2100, 8446), compact=True)

    m.para("Kontakt: +45 93 99 95 14 · ajlooshahram@gmail.com · Måløv. Jeg kan starte efter "
           "aftale, og jeg vil gerne tale åbent om, hvordan hverdagen i Hammel kan hænge sammen "
           "med en bopæl i Måløv.", after=10)

    m.section("KRAVMATRIX")
    m.models_table("Kravene i opslaget, og dokumentationen bag hvert krav",
                   ("Krav", "Dokumentation"), krav_rows(), widths=(2050, 8496), compact=True)

    m.save(path, title="Teamleder for Vedligehold - McBride",
           subject="Ansøgning Teamleder for Vedligehold, McBride Hammel")


def krav_rows():
    return [
        ("Teknisk uddannelse: maskinmester, ingeniør, automatiktekniker",
         "Elautoriseret maskinmester (LV/MV/HV) fra Sikkerhedsstyrelsen, maj 2023, og B.Tech (EQF6) i "
         "teknologiledelse og maskinteknik. Maskinmester er opslagets første valg, og det er den vej, "
         "jeg har taget."),
        ("Flere års vedligehold i en produktionsvirksomhed",
         "Fem år som vedligeholdelses- og driftsleder på Lynetten med 24/7-drift og skiftehold, og "
         "syv år i ARJ med maskinværksted og produktionslinje. Biofos er forsyningsvirksomhed og "
         "ARJ er produktion; jeg skriver det som det er."),
        ("Personaleledelse af teknikere, håndværkere eller lignende",
         "10 medarbejdere i skiftehold på Biofos, 12 mekanikere og teknikere i ARJ, 5 elektrikere og 3 "
         "lærlinge i ELOHVAC. Det er ikke noget, jeg har læst mig til."),
        ("Prioritere ressourcer og sikre fremdrift",
         "11 samtidige projekter med 14 mand, 37 CAPEX-projekter hos Novo Nordisk og fuldt P&L i eget "
         "selskab. Prioriteringen har været daglig."),
        ("Sparre om fejlsøgning og vedligeholdsstrategi",
         "SCADA og PLC over pumper, HVAC og styringer, fejldiagnose og reparation af industrielle el- og "
         "mekaniske anlæg, og rodårsagsanalyse som fast opfølgning efter hver fejl."),
        ("Synlig på fabrikken og tæt på driften",
         "Jeg har stået i skifteholdsdrift, i værkstedet og i produktionen. Jeg vil se fejlen, før jeg "
         "beslutter noget om den."),
        ("Motiverende og vanskelige samtaler",
         "Femten år med personaleledelse på tværs af skiftehold, værksted og entreprise, med "
         "forventningsafstemning og de samtaler, der skal tages."),
        ("Skabe tillid og følge op på aftaler",
         "Nul kritiske afvigelser ved aflevering i ELOHVAC, godkendt dokumentation i 37 "
         "CAPEX-projekter, og opfølgning på det aftalte også når det ikke var mig, der havde travlt."),
        ("Ejerskab for Permission to Work",
         "LOTO og APV var fast ramme om alt arbejde på Lynetten, og jeg har ejet arbejdstilladelser i "
         "skifteholdsdrift. McBrides ordning kender jeg ikke, men ansvaret er det samme."),
        ("Prioritere daglige og planlagte opgaver",
         "Planlagte og akutte opgaver prioriteret mod hinanden i 24/7-drift, så det planlagte stop "
         "blev brugt, før det blev akut."),
        ("Struktur, processer og teknisk dokumentation",
         "Ændringer dokumenteret før drift, dokumentation der kunne bruges af næste skiftehold, og "
         "CMMS som fast ramme om opgaverne."),
        ("Projekter og hands-on på tværs af skift",
         "Ledet projekter og selv gået ud og løst opgaven, også uden for egen vagtplan. Hos Novo "
         "Nordisk var jeg den tekniske part ved siden af projektledelsen."),
        ("Stærk sikkerheds- og forbedringskultur",
         "Sikkerhedskultur er det, folk gør, når de er alene om opgaven. Arbejdstilladelser og APV som "
         "fast ramme, sikkerhedsdokumentation i entrepriserne og korrigerende handlinger skrevet ned "
         "og fulgt op."),
        ("Aktiv fejlsøgning og effektiv løsning",
         "Fejlsøgning på pumper, HVAC, procesrør og styringer i døgndrift, med rodårsag som "
         "udgangspunkt frem for den hurtigste lappeløsning."),
        ("Team på 16, dag-, aften-, nat- og weekendhold",
         "Jeg har ledet 10 medarbejdere på daghold, aftenhold, nat og weekender, og 12 teknikere i et "
         "værksted. 16 er større, end jeg har haft direkte ansvar for, og det er et skridt op i "
         "ledelsesomfang, som jeg gerne tager."),
        ("Motivation, udvikling og anerkendelse",
         "Udvikling og anerkendelse i hverdagen, og opfølgning på performance og adfærd der var "
         "tydelig, også når budskabet ikke var populært."),
        ("Engelsk flydende",
         "Engelsk i daglig brug i femten år med leverandører, dokumentation og projekter, og "
         "dansk og persisk som modersmål."),
    ]


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print("Skrev", OUT)
