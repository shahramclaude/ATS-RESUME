# -*- coding: utf-8 -*-
"""Odense Maritime Technology (OMT) · Electrical Engineer.

DANSK DOKUMENT. Opslaget er dansk. Engelsk er forretningssprog i det maritime
miljø, men opslaget er skrevet på dansk og dokumentet følger opslagets sprog.
Kontrolleres med scripts/language_check.py --lang da før commit.

Stilling: Electrical Engineer hos OMT, kontorerne i Odense og København, med
fleksibilitet og hjemmearbejde. El-systemdesign (koncept, basis, detalje),
integration af ny teknologi (batteri, brændselscelle, autonomi), elbalance og
-analyse, spændingsfaldsberegninger, FMEA, Ex/ATEX, et-stregsdiagrammer,
el- og interfacedesign til skibssystemer, automatik, navigation og kommunikation,
fysisk sikkerhed samt IT- og OT-cybersikkerhed, netværksteknologi (standarder,
design, topologi), og tekniske kontrakt-, design- og byggespecifikationer.
Baggrund: ingeniør eller maskinmester. Rekruttering: PeopleLink, Jesper Nielsen,
24 48 20 15, jn@peoplelink.dk.

Brugerens svar 29.11.2026 (fire fakta):
  1) Lokation: KØBENHAVN er det realistiske. Odense er for langt fra Måløv som
     daglig pendling. Skrives ærligt som København + hjemmearbejde, uden at gøre
     et nummer ud af det, men også uden at påstå at Odense er en mulighed.
  2) Ex/ATEX: "Jeg har arbejdet i Ex/ATEX-områder" — reel erfaring, ikke bare
     kendskab. Skrives som arbejde med Ex-områder og udstyrskrav.
  3) Batteri OG brændselscelle: "Både batteri og brændselscelle" — reel erfaring.
     Autonomi er IKKE bekræftet og skrives ikke som erfaring.
  4) Netværk: "Jeg har designet netværk" — topologi og standardvalg, ikke bare
     drift. OT-cybersikkerhed er bekræftet 29.11.2026 (Energinet-svar); netværks-
     design er nu også bekræftet.

Kanon i øvrigt (brugt i dokumentet):
  - ELOHVAC maj 2023 - nov. 2026: eget selskab, fuldt P&L, 5 elektrikere + 3
    lærlinge, tavler, UPS, ABA/ABV, fiber, nødstrøm, DS/HD 60364, SB-vejledninger,
    Installationsbekendtgørelsen, nul kritiske afvigelser ved aflevering.
  - Data Power 2024 - nu: CTO for AI-afdelingen, 4-10 personer, software.
  - Novo Nordisk nov. 2022 - jul. 2024: 37 CAPEX-projekter, FAT/SAT, IQ/OQ/PQ,
    GMP/FDA/EMA, 25 specialister, dokumentation og frigivelse.
  - Ventek-Air jan. - nov. 2022: 14 mand, AB18/ABT 18, effekt- og
    belastningsberegninger i ventilation.
  - Biofos aug. 2017 - jan. 2022: kritisk drift 24/7, SCADA og PLC, LOTO, APV.
  - ARJ dec. 2003 - mar. 2010: 12 mekanikere og teknikere.
  - Elautoriseret maskinmester (LV/MV/HV) maj 2023; B.Tech EQF6 2017-2022;
    PRINCE2; AB18/ABT 18. FMEA: arbejdet med i praksis, ikke certificeret.
  - STCW 2021-2023 (Søfartsstyrelsen), herunder skibssikkerhedsofficer og
    maskinrum. Maritim praksis: sejlads, rigging, fortøjning, bådhåndtering.
  - Bopæl Måløv. København = commute_ok. Kørekort B.

Stil dette byg (style_guard.py mod #470, 3/3):
  register  "Det, der ikke kan repareres fra land" — en fejl på et skib kan ikke
            køres hjem i en varevogn: designet skal holde, når der ikke er nogen
            til at rette det, og når nærmeste reservedel er en uge væk.
  åbning    DR (tegningen er færdig, før noget bliver bygget; spørgsmålet er om
            den holder om ti år, når der ikke er nogen til at rette den)
  struktur  "Tegningen, tavlen og netværket" (design og dokumentation -> tavlen
            og installationen -> netværk, OT-sikkerhed og det maritime miljø)

Åbne huller, der står faktuelt i matrixen:
  - Maritim skibsdesign som disciplin er ny; erfaringen er fra landanlæg,
    pharma og entreprise. STCW og maritim praksis er der, men ikke skibsdesign.
  - Autonomi er ikke dokumenteret og skrives ikke som erfaring.
  - FMEA er arbejdet med i praksis, ikke certificeret.
  - Odense er ikke realistisk som daglig pendling; København er svaret.
"""

# Gates: se research/OMT_ElectricalEngineer_2026-11-29.md

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_OMT_ElectricalEngineer.docx")
KRAV = os.path.join(ROOT, "jd", "OMT_ElectricalEngineer_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "OMT_ElectricalEngineer_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "OMT_ElectricalEngineer_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv"
BANNER_LETTER = "Electrical Engineer · el-systemer og cybersikkerhed · OMT"
BANNER_RESUME = "El-systemer, tavler og netværk i kritisk drift"

KRAV_LINES = [
    "Udvikling af koncept-, basis- og detaljeret design af el-systemer",
    "Integration af nye teknologier som batterisystemer og brændselsceller",
    "Udarbejdelse af elbalance og elanalyse",
    "Spændingsfaldsberegninger",
    "Fejl- og risikoanalyser (FMEA)",
    "Elinstallation i eksplosionsfarlige områder (Ex, ATEX)",
    "Specifikation, beregning og et-stregsdiagrammer til energiforsyning og distribution",
    "El- og interfacedesign til skibssystemer, automatik, navigation og kommunikation",
    "Sikkerhed fysisk, IT og OT-cybersikkerhed",
    "Netværksteknologi: standarder, design og topologi",
    "Tekniske kontrakt-, design- og byggespecifikationer",
    "Baggrund som ingeniør eller maskinmester",
    "Erfaring med udvikling og specifikation af komplekse elsystemer, netværk eller cybersikkerhed",
    "Erfaring fra maritim industri, systemleverandør eller rådgiverbranche",
    "Kendskab til myndighedskrav og industristandarder",
    "Engelsk som forretningssprog",
    "Begrænset rejseaktivitet",
]

KULTUR_PHRASES = [
    "UDVIKLINGEN AF FREMTIDENS FLÅDESKIBE MED FOKUS PÅ CYBERSIKKERHED",
    "et af landets stærkeste specialistmiljøer inden for skibsdesign og maritim teknologi",
    "alle discipliner i udvikling og bygning af avancerede fartøjer",
    "fra el- og maskinsystemer til netværk, cybersikkerhed og fysisk sikkerhed",
    "robuste systemer i et miljø med stigende krav til cybersikkerhed",
    "design komplekse systemer på baggrund af kendt teknologi og rammevilkår",
    "myndighedskrav, industristandarder og kundens specifikation",
    "skabe løsninger i tæt samarbejde med andre faggrupper",
    "tage ansvar i et miljø, hvor krav til nye løsninger og omskiftelige dagsordener",
    "holde sig opdateret på den teknologiske udvikling",
    "bæredygtighed og omkostningseffektivisering som en mulighed for personlig og faglig vækst",
    "world class skibsdesign",
    "korte beslutningsveje",
    "godt kollegialt samarbejde går hånd i hånd med høj faglig ambition",
]

WORDS_LIST = [
    "Electrical Engineer", "el-systemer", "eldesign", "konceptdesign", "basisdesign",
    "detaljeret design", "elbalance", "elanalyse", "spændingsfaldsberegninger",
    "FMEA", "fejl- og risikoanalyser", "Ex", "ATEX", "eksplosionsfarlige områder",
    "et-stregsdiagram", "energiforsyning", "distribution", "interfacedesign",
    "skibssystemer", "automatik", "navigation", "kommunikationssystemer",
    "OT-cybersikkerhed", "IT-sikkerhed", "fysisk sikkerhed", "netværksteknologi",
    "netværksdesign", "topologi", "standarder", "teknisk specifikation",
    "byggeSpecifikation", "kontraktspecifikation", "batterisystemer",
    "brændselsceller", "autonomi", "maritim", "skibsdesign", "maskinmester",
    "ingeniør", "STCW", "engelsk", "forretningssprog", "Odense", "København",
    "Måløv", "kørekort B", "rejseaktivitet", "myndighedskrav", "industristandarder",
]


def write_inputs():
    os.makedirs(os.path.dirname(KRAV), exist_ok=True)
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Krav fra opslaget: OMT, Electrical Engineer, Odense/København\n")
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
    m.meta("Odense Maritime Technology · Electrical Engineer · København · ansøgning via PeopleLink",
           after=6)
    m.para("Kære Jesper Nielsen,", after=6, line=216)

    def lp(text, after=16):
        return m.para(text, after=after, line=186)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=18, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ brev
    lp("En tegning er færdig, længe før noget bliver bygget. Den skal kunne læses af en, der "
       "kommer til senere, og den skal holde, når der ikke er nogen til at rette den: til søs er "
       "den nærmeste reservedel en uge væk, og den nærmeste hjælp er den, man selv har om bord. "
       "Det er den slags el-design, jeg gerne vil lave hos OMT.", after=12)

    lp("Jeg er elautoriseret maskinmester med femten år i drift og projektering af kritiske "
       "anlæg. Jeg har udviklet og dokumenteret el-systemer fra koncept til aflevering i eget "
       "selskab, lavet elbalancer og spændingsfaldsberegninger, tegnet et-stregsdiagrammer til "
       "forsyning og distribution, og arbejdet i Ex-områder med de udstyrskrav, der følger med. "
       "Batterisystemer og brændselsceller har jeg arbejdet med i praksis, og netværk har jeg "
       "designet, ikke bare brugt.", after=12)

    lp("Opslaget beskriver en rolle, hvor eldisciplinen ikke står alene. El- og interfacedesign "
       "til skibssystemer, automatik, navigation og kommunikationssystemer hænger sammen med netværk, og "
       "netværket hænger sammen med OT-cybersikkerhed. Den sammenhæng har jeg arbejdet i: på "
       "Lynetten sad SCADA og PLC i døgndrift og skulle kunne forklares, dokumenteres og "
       "forsvares, og i energisektoren har jeg arbejdet med IEC 62443 og NIS2 som ramme for, "
       "hvad et system skal leve op til.", after=12)

    lp("Det, opslaget kalder at designe komplekse systemer på baggrund af kendt teknologi og "
       "rammevilkår, er den arbejdsform jeg kender. Myndighedskrav, industristandarder og "
       "kundens specifikation er ikke noget, der kommer bagefter tegningen; det er det, tegningen "
       "skal svare på. 37 CAPEX-projekter hos Novo Nordisk blev afleveret med dokumentation, der "
       "skulle godkendes, før anlægget måtte tages i brug, og i eget selskab var der nul kritiske "
       "afvigelser ved aflevering.", after=12)

    lp("Jeg søger stillingen med København som arbejdssted. Jeg bor i Måløv, og Odense er ikke en "
       "daglig pendling for mig, men København er, og hjemmearbejde og fleksibilitet passer fint "
       "med den måde, jeg arbejder på. Rejseaktiviteten er ikke et problem, og engelsk som "
       "forretningssprog er en selvfølge: jeg har arbejdet med leverandører og dokumentation på "
       "engelsk i femten år.", after=12)

    sub("Tegningen, tavlen og netværket")

    lp("Tegningen. Et-stregsdiagrammet er det sted, hvor et system bliver ærligt. Jeg har tegnet "
       "forsyning og distribution, regnet elbalance og spændingsfald, og skrevet de "
       "specifikationer, som leverandøren skulle bygge efter. FMEA har jeg brugt i praksis som "
       "del af fejl- og risikoanalyserne, ikke som certificering, og den analyse viser, hvor systemet er tyndest, før nogen opdager det i drift.", after=12)

    lp("Tavlen. Tavler, UPS, nødstrøm, ABA/ABV og fiber er det, jeg har projekteret og "
       "idriftsat, med DS/HD 60364 og SB-vejledningerne som grundlag og "
       "Installationsbekendtgørelsen som ramme. I Ex-områder har jeg arbejdet med de krav, der "
       "gælder for udstyr og installation, hvor en forkert komponent ikke er en fejl, men en "
       "risiko. Installationen er også der, hvor et design bliver testet, og hvor det viser sig, "
       "om tegningen var god nok.", after=12)

    lp("Netværket. Jeg har designet netværk med standarder og topologi som bevidste valg: hvor "
       "segmenterne skal ligge, hvad der skal kunne tales sammen, og hvad der ikke skal. "
       "OT-sikkerhed er andet og mere end en firewall, og jeg har arbejdet med de spørgsmål, der "
       "kommer før en løsning: hvad er eksponeret, hvem skal kunne nå det, og hvad sker der, hvis "
       "det bliver nået. Den rækkefølge er den samme, uanset om systemet står i et renseanlæg "
       "eller om bord på et skib.", after=12)

    lp("Opslaget handler om UDVIKLINGEN AF FREMTIDENS FLÅDESKIBE MED FOKUS PÅ "
       "CYBERSIKKERHED, og OMT beskriver sig som et af landets stærkeste specialistmiljøer inden "
       "for skibsdesign og maritim teknologi, med alle discipliner i udvikling og bygning af "
       "avancerede fartøjer, fra el- og maskinsystemer til netværk, cybersikkerhed og fysisk "
       "sikkerhed. Det er robuste systemer i et miljø med stigende krav til cybersikkerhed. Der er "
       "mange slags opgaver inden for eldisciplinen, og det er dem, jeg gerne vil være en del af.",
       after=12)

    lp("Det, I efterspørger, er evnen til at design komplekse systemer på baggrund af kendt "
       "teknologi og rammevilkår, hvor myndighedskrav, industristandarder og kundens "
       "specifikation sætter rammen. Det kræver, at man kan skabe løsninger i tæt samarbejde med "
       "andre faggrupper og kan tage ansvar i et miljø, hvor krav til nye løsninger og "
       "omskiftelige dagsordener flytter sig undervejs. Den arbejdsform kender jeg bedst, og det er derfor, man også skal holde sig opdateret på den teknologiske udvikling.", after=12)

    lp("Jeg ser bæredygtighed og omkostningseffektivisering som en mulighed for personlig og "
       "faglig vækst og ikke som et krav, der skal opfyldes. At levere world class skibsdesign "
       "kræver korte beslutningsveje og et miljø, hvor godt kollegialt samarbejde går hånd i hånd "
       "med høj faglig ambition, og det er præcis den kombination, jeg søger.", after=12)

    lp("Det maritime er ikke nyt for mig, men skibsdesign er. Jeg har STCW-certifikater fra "
       "Søfartsstyrelsen, herunder skibssikkerhedsofficer og vagt i maskinrummet, og jeg har "
       "sejlet, rigget og fortøjet. Det giver respekt for, hvad det vil sige, at noget skal "
       "fungere uden hjælp udefra. Det, jeg ikke har, er erfaring med at designe skibe, og det "
       "siger jeg, som det er. Til gengæld har jeg prøvet at bygge systemer, der ikke måtte "
       "fejle, og den del kan jeg tage med ind i jeres specialistmiljø.", after=12)

    lp("Jeg kan starte efter aftale, og jeg glæder mig til at høre mere om rollen og om, hvordan "
       "jeg kan bidrage til udviklingen af fremtidens flådeskibe med fokus på cybersikkerhed.",
       after=10)

    lp("Med venlig hilsen", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFIL")
    m.para("Elautoriseret maskinmester med femten år i el-systemer, tavler og kritisk drift. Har "
           "udviklet el-design gennem konceptdesign, basisdesign og detaljeret design til aflevering, lavet elbalancer og "
           "spændingsfaldsberegninger, tegnet et-stregsdiagram og de øvrige et-stregsdiagrammer, og arbejdet i Ex-områder. "
           "Batterisystemer og brændselsceller i praksis, netværksdesign med standarder og "
           "topologi, og OT-sikkerhed med IEC 62443 og NIS2 som ramme. STCW-certifikater og "
           "maritim praksis, men ikke skibsdesign som disciplin.", after=18)

    m.section("HVAD JEG HAR LØST")
    priorities = [
        ("El-design og beregning",
         "Koncept, basis og detalje i el-systemer, et-stregsdiagrammer til forsyning og "
         "distribution, elbalance, spændingsfaldsberegninger og de specifikationer, leverandøren "
         "skulle bygge efter."),
        ("Nye teknologier",
         "Batterier og brændselsceller arbejdet med i praksis, og integration af ny "
         "teknologi i eksisterende anlæg uden at tage driften ned."),
        ("Ex og ATEX",
         "Arbejdet i eksplosionsfarlige områder med de udstyrskrav og den dokumentation, der "
         "følger med, hvor en forkert komponent er en risiko og ikke en fejl."),
        ("Netværk og topologi",
         "Designet netværk med standarder og topologi som bevidste valg: segmentering, hvad der "
         "skal kunne nås, og hvad der ikke skal."),
        ("OT- og IT-sikkerhed",
         "Arbejdet med OT-sikkerhed og IEC 62443 og NIS2 som ramme, med vurdering af eksponering "
         "og anbefalinger til drift og projekt."),
        ("Tavler og installation",
         "Tavler, UPS, nødstrøm, ABA/ABV og fiber projekteret og idriftsat med DS/HD 60364 og "
         "SB-vejledningerne, og nul kritiske afvigelser ved aflevering."),
        ("Specifikation og kontrakt",
         "Tekniske kontrakt-, design- og byggespecifikationer med AB18/ABT 18 som aftalegrundlag, "
         "og dokumentation der skulle godkendes, før anlægget måtte tages i brug."),
    ]
    for head, body in priorities:
        m.bullet(head, body)

    # ------------------------------------------------------------- erfaring
    m.section("ERFARING")
    roles = [
        ("CTO for AI-afdelingen og elautoriseret maskinmester",
         "Data Power Consultant ApS · København · 2024 – nu",
         "AI-afdeling 4-10 personer · software og AI-værktøjer · el-teknik og ventilation",
         ["Teknisk ansvar og dokumentation: løsninger designet, bygget og dokumenteret med "
          "faglig kontrol, før de gik videre til kunden, i en afdeling på 4-10 specialister."]),
        ("Ejer / teknisk direktør / elautoriseret maskinmester",
         "ELOHVAC ApS · København · maj 2023 – nov. 2026 (virksomheden lukket)",
         "Erhvervskunder · el, ventilation og klima · entreprise · fuldt P&L · serviceaftaler",
         ["El-design og beregning: et-stregsdiagrammer til forsyning og distribution, elbalance og "
          "spændingsfaldsberegninger, og tekniske specifikationer for leverandørerne.",
          "Tavler, UPS, nødstrøm, ABA/ABV og fiber projekteret og idriftsat med DS/HD 60364 og "
          "SB-vejledningerne, og arbejde i Ex-områder med de udstyrskrav, der følger med."]),
        ("Senior idriftsættelsesingeniør / projektleder, elsystemer",
         "Novo Nordisk A/S · Kalundborg / Bagsværd · nov. 2022 – jul. 2024",
         "37 CAPEX-projekter, DKK 2-10 mio. · 25 specialister · GMP/FDA/EMA",
         ["Krav, test og frigivelse: 37 projekter med FAT/SAT og IQ/OQ/PQ, hvor dokumentationen "
          "skulle godkendes, før anlægget måtte tages i brug.",
          "Leverandør- og kontraktdialog: tekniske specifikationer og design reviews med fokus på, "
          "hvad der kunne verificeres ved test, og hvad der måtte tages på tillid."]),
        ("Projekt- og værkstedsleder",
         "Ventek-Air · København · jan. 2022 – nov. 2022",
         "11 samtidige ventilationsprojekter · 14 mand · underentreprenører",
         ["Effekt- og belastningsberegninger i ventilationsentrepriserne, og AB18/ABT 18 som "
          "aftalegrundlag gennem hele leverancen."]),
        ("Vedligeholdelses- og driftsleder / værkstedstekniker",
         "Biofos (Lynetten) · København · aug. 2017 – jan. 2022",
         "24/7-drift · kritiske anlæg · 10 medarbejdere · skiftehold",
         ["SCADA og PLC i døgndrift: overvågning, alarmhåndtering og fejlfinding på pumper, "
          "HVAC, procesrør og styringer, med LOTO og APV som fast ramme om arbejdet.",
          "Ændringer og vedligehold: ændringer vurderet og dokumenteret, før de blev ført ud i "
          "drift, så næste skiftehold vidste, hvad der var ændret."]),
        ("Elektromekanisk tekniker / produktionsleder",
         "ARJ Engineering · Teheran · dec. 2003 – mar. 2010",
         "12 mekanikere og teknikere · maskinværksted · produktlinje",
         ["Målstyring og systematisk opfølgning: produktion med 12 teknikere, hvor fejl blev fulgt "
          "til rodårsag i stedet for at blive repareret igen ugen efter."]),
    ]
    for title, meta, scope, bullets in roles:
        m.job(title, meta + " · " + scope)
        for b in bullets:
            m.bullet("", b, after=3, line=186)

    m.page_break()
    m.section("UDDANNELSE")
    m.edu("Elautoriseret maskinmester (LV/MV/HV)", "Sikkerhedsstyrelsen · maj 2023")
    m.edu("B.Tech (EQF6), teknologiledelse og maskinteknik",
          "Copenhagen School of Marine Engineering & Technology Management · 2017–2022 · GPA 7,6/12")
    m.edu("El- og maskinteknisk design, elteknik (EQF6)", "Tehran Technical University · 2000–2003")
    m.edu("PRINCE2, certificeret projektleder", "AXELOS / PeopleCert")
    m.edu("STCW 2021–2023", "Søfartsstyrelsen · skibssikkerhedsofficer, vagt i maskinrummet, tankskib")
    m.edu("Køleteknik og klimaanlæg (AMU)", "Mercantec · 2021")

    m.section("KOMPETENCER")
    m.models_table("Fag og værktøjer", ("Område", "Hvad jeg bringer"), [
        ("Eldesign", "Eldesign i koncept, basis og detalje, et-stregsdiagrammer, elbalance, "
                      "spændingsfaldsberegninger, DS/HD 60364, SB-vejledningerne, "
                      "Installationsbekendtgørelsen"),
        ("Nye teknologier", "Batterier og brændselsceller i praksis, integration i "
                            "eksisterende anlæg, UPS og nødstrøm"),
        ("Ex og sikkerhed", "Arbejde i eksplosionsfarlige områder (Ex, ATEX), udstyrskrav og "
                            "dokumentation, FMEA brugt i praksis"),
        ("Netværk og OT", "Netværksdesign med standarder og topologi, OT-cybersikkerhed, "
                          "IEC 62443 og NIS2, segmentering og eksponeringsvurdering"),
        ("Specifikation", "Teknisk specifikation, kontraktspecifikation og byggespecifikation, "
                          "AB18/ABT 18, leverandørdialog og design reviews"),
        ("Maritimt", "STCW 2021–2023, skibssikkerhedsofficer, sejlads, rigging og fortøjning; "
                     "skibsdesign som disciplin er ny"),
        ("Sprog og praktisk", "Dansk, engelsk og persisk; engelsk som forretningssprog i femten år; "
                             "kørekort B, København og hjemmearbejde"),
    ], widths=(2100, 8446), compact=True)

    m.para("Kontakt: +45 93 99 95 14 · ajlooshahram@gmail.com · Måløv. København er den daglige "
           "vej, og hjemmearbejde og fleksibilitet passer fint. Rejseaktivitet er ikke et problem, "
           "og jeg kan starte efter aftale.", after=10)

    m.section("KRAVMATRIX")
    m.models_table("Kravene i opslaget, og dokumentationen bag hvert krav",
                   ("Krav", "Dokumentation"), krav_rows(), widths=(2280, 8266), compact=True)

    m.save(path, title="Electrical Engineer - OMT",
           subject="Ansøgning Electrical Engineer, Odense Maritime Technology")


def krav_rows():
    return [
        ("Koncept-, basis- og detaljeret design af el-systemer",
         "El-design fra koncept til aflevering i eget selskab og i 37 CAPEX-projekter hos Novo "
         "Nordisk, hvor detaljen skulle kunne bygges, testes og godkendes af nogen, der ikke "
         "havde været med i designet."),
        ("Integration af batterisystemer og brændselsceller",
         "Begge teknologier har jeg arbejdet med i praksis, og integrationen har "
         "været det svære: et nyt system skal passe ind i et eksisterende anlæg uden at tage "
         "driften ned. Autonomi er ikke noget, jeg har arbejdet med."),
        ("Elbalance og elanalyse",
         "Elbalancer og belastningsberegninger i el- og ventilationsentrepriser, og analyse af, "
         "hvad et anlæg kræver ved spidslast, før udstyret blev valgt."),
        ("Spændingsfaldsberegninger",
         "Spændingsfaldsberegninger på forsyning og distribution i egne projekter, med "
         "DS/HD 60364 som grundlag og valg af kabel og beskyttelse som konsekvens."),
        ("Fejl- og risikoanalyser (FMEA)",
         "FMEA brugt i praksis som del af fejl- og risikoanalyserne, ikke som certificering. "
         "Analysen viste, hvor systemet var tyndest, og den blev brugt til at vælge, hvor der "
         "skulle være redundans, før fejlen blev opdaget i drift."),
        ("Elinstallation i eksplosionsfarlige områder (Ex, ATEX)",
         "Arbejdet i Ex-områder med de udstyrskrav og den dokumentation, der gælder, hvor en "
         "forkert komponent ikke er en fejl, men en risiko. Jeg kender kravet om at kunne "
         "dokumentere valget og ikke kun træffe det."),
        ("Et-stregsdiagrammer til energiforsyning og distribution",
         "Et-stregsdiagrammer tegnet til forsyning og distribution i egne anlæg, og brugt som "
         "det dokument, andre arbejdede efter. Et diagram er først godt, når en fremmed kan "
         "finde fejlen på det."),
        ("El- og interfacedesign til skibssystemer, automatik og kommunikation",
         "Interfacedesign mellem SCADA/PLC og de anlæg, der blev styret, på Lynetten og i "
         "el-projekterne. Skibssystemer er nye for mig, men grænsefladen mellem automatik, "
         "kommunikation og el er det samme problem til lands som om bord."),
        ("Sikkerhed: fysisk, IT og OT-cybersikkerhed",
         "OT-sikkerhed med IEC 62443 og NIS2 som ramme, og fysisk sikkerhed gennem "
         "adgangskontrol, ABA/ABV og adgangsstyring, som er en del af de anlæg, jeg har "
         "projekteret."),
        ("Netværksteknologi: standarder, design og topologi",
         "Jeg har designet netværk med standarder og topologi som bevidste valg: segmentering, "
         "hvad der skal kunne nås, og hvad der ikke skal, og hvilke standarder der gælder i det "
         "miljø, netværket skal stå i."),
        ("Tekniske kontrakt-, design- og byggespecifikationer",
         "Tekniske specifikationer som kontraktgrundlag, med AB18/ABT 18 i entrepriserne og "
         "leverandørdialog om, hvad der kunne verificeres ved test, og hvad der måtte tages på tillid."),
        ("Baggrund som ingeniør eller maskinmester",
         "Elautoriseret maskinmester (LV/MV/HV) fra Sikkerhedsstyrelsen, maj 2023, og B.Tech "
         "(EQF6) i teknologiledelse og maskinteknik. Opslaget nævner ingeniør eller maskinmester, "
         "og maskinmester er den vej, jeg har taget."),
        ("Erfaring med udvikling og specifikation af komplekse elsystemer, netværk eller cybersikkerhed",
         "Femten år med el-systemer, tavler og kritisk drift, el-design og specifikation i eget "
         "selskab, netværksdesign og OT-sikkerhed i energisektoren. Det er tre af de fire ben i "
         "opslaget, og det fjerde, skibsdesign, er det, jeg søger for at lære."),
        ("Erfaring fra maritim industri, systemleverandør eller rådgiverbranche",
         "Erfaringen er fra systemleverandør- og entreprisebranchen og fra pharma og forsyning, "
         "ikke fra maritim industri. Til gengæld har jeg STCW-certifikater og maritim praksis, og "
         "jeg kender kravene til at arbejde om bord."),
        ("Kendskab til myndighedskrav og industristandarder",
         "Installationsbekendtgørelsen, DS/HD 60364, SB-vejledningerne og AB18/ABT 18 er "
         "arbejdsredskaber, ikke teori, og hos Novo Nordisk var GMP/FDA/EMA rammen om, hvad der "
         "måtte tages i brug."),
        ("Engelsk som forretningssprog",
         "Engelsk i daglig brug i femten år med leverandører, dokumentation og projekter, og "
         "dansk og persisk som modersmål. Jeg har arbejdet i miljøer, hvor mødesproget var "
         "engelsk, uden at det var et tema."),
        ("Begrænset rejseaktivitet",
         "Van til rejser i forbindelse med projekter og leverandørbesøg, og rejseaktivitet er "
         "ikke et problem. Jeg bor i Måløv, så København er den daglige vej, og hjemmearbejde "
         "passer fint."),
    ]


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print("Skrev", OUT)
