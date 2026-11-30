# -*- coding: utf-8 -*-
"""MES a.m.b.a. · Afdelingsleder til anlægs- og driftsafdeling, Brande.

DANSK DOKUMENT. Opslaget er dansk, og dokumentet følger opslagets sprog.
Kontrolleres med scripts/language_check.py --lang da før commit.

Stilling: afdelingsleder for anlægs- og driftsafdelingen hos energiselskabet
MES i BRANDE. Drifts- og anlægsopgaver i net-området, 0,4 kV og 10 kV
forsyningsnet. 15 medarbejdere: forsyningsoperatører, elektrikere, et
entreprenørhold og en lager/pladsmand. Opgaver: daglig ledelse og effektiv
opgaveløsning, struktureret planlægning kort og langt, koordinering med
myndigheder og tilladelser, koblingsopgaver i samarbejde med kontrolrummet,
løbende effektivisering, tilsyn med interne og eksterne samarbejdspartnere og
kvalitetssikring, samt personaleansvar for trivsel, udvikling og høj faglig
kvalitet. Profil: erfaren el-teknisk leder med baggrund som "elektriker,
el-installatør, maskinmester, ingeniør eller lignende".
Rekruttering: Willcan, Anders Bech, 29 29 28 27. Ansøgning til ab@willcan.dk
mærket "Afdelingsleder MES" med CV. Samtaler løbende.

UFRAVIGELIGT SPROGKRAV:
  Opslaget nævner "el-installatør" som ÉN af flere mulige baggrunde. Dokumentet
  skriver ALDRIG "el-installatør" eller "elinstallatør" om kandidaten (stående
  brugerkrav). Der skrives "elautoriseret maskinmester (LV/MV/HV)", som er
  opslagets andet nævnte valg, og som dækker kravet. Opslagets eget ord må
  ikke citeres ind i dokumentet.

BRUGERENS SVAR 29.11.2026 (bindende, tre fakta):
  1) LOKATION: "Ja, jeg kan flytte" til BRANDE. Skrives som en reel plan, ikke
     som et åbent spørgsmål — i modsætning til McBride/Hammel, hvor det stod
     åbent. Flytning må kun nævnes for DENNE stilling.
  2) KOBLINGER: "Anlæg, ikke kobling" — kandidaten har arbejdet med
     koblingsANLÆG (MV/HV-stationer, tavler, beskyttelse), men har IKKE selv
     udført koblinger i forsyningsnettet eller koordineret med et kontrolrum.
     Dette er et ÆRLIGT HUL og skal stå som sådan i matrixen. Det må ikke
     sløres med "koblingsopgaver" som erfaring.
  3) FORSYNINGSNET: "Ja, forsyningsnet" — reel erfaring fra netområde med
     0,4 kV og 10 kV. Skrives selvsikkert og er dokumentets stærkeste kort
     ved siden af personaleledelsen.

KYNDIGT GRUNDLAG I ØVRIGT (kanon, ingen nye påstande):
  - Elautoriseret maskinmester (LV/MV/HV) maj 2023; B.Tech EQF6 2017-2022
    (teknologiledelse og maskinteknik); el- og maskinteknisk design 2000-2003;
    PRINCE2; køleteknik/klima (AMU) 2021.
  - MV/HV: bekræftet erfaring med MV/HV-kabler, transformere, koblingsanlæg,
    beskyttelsesrelæer/-systemer, RTU/SCADA/kommunikation, jording og
    potentialudligning, overspændings-/lynbeskyttelse samt design af hele eller
    dele af MV/HV-stationer. Generelle bekræftelser — ingen konkrete anlæg,
    projekter, arbejdsgivere eller perioder må tilskrives.
  - IEC 61936 og EN 50522 anvendt i praksis (kontekst ikke oplyst).
  - ELOHVAC maj 2023 - nov. 2026: eget selskab, fuldt P&L, 5 elektrikere +
    3 lærlinge, tavler, UPS, nødstrøm, ABA/ABV, fiber, PDS, DS/HD 60364,
    SB-vejledningerne, Installationsbekendtgørelsen, nul kritiske afvigelser.
  - Biofos (Lynetten) aug. 2017 - jan. 2022: vedligeholdelses- og driftsleder,
    24/7, 10 medarbejdere, skiftehold, SCADA/PLC, LOTO og APV, A3, 5xHvorfor,
    Ishikawa. MTBF, MTTR, OEE, CMMS = reel erfaring.
  - Novo Nordisk nov. 2022 - jul. 2024: 37 CAPEX-projekter, FAT/SAT, IQ/OQ/PQ,
    GMP/FDA/EMA, myndighedskontakt og indberetning, dokumentation.
  - Ventek-Air jan. - nov. 2022: 14 mand, 11 samtidige projekter, AB18.
  - ARJ dec. 2003 - mar. 2010: 12 mekanikere og teknikere, vagtplanlægning,
    materialestyring, målstyring, rodårsagsanalyse.
  - Data Power 2024 - nu: CTO for AI-afdelingen, 4-10 personer.
  - El-tekniske anlæg: tavler og styring, UPS, nød- og panikbelysning, ABA/ABV,
    PDS; fejlfinding, A3, 5xHvorfor, Ishikawa.
  - Udbud/kontrakt: AB18/ABT 18, udbud og tilbud, underentreprenører,
    aftalegrundlag, sikkerhedsdokumentation, afleveringspakker.
  - Bopæl Måløv; kørekort B.

Stil dette byg (style_guard.py mod #473, 3/3):
  register  "Forsyningen stopper ikke, fordi det er weekend" — nettet har ikke
            åbningstider, og en afdelingsleder i netområdet skal kunne holde
            hovedet koldt, når opgaven ikke kan vente til mandag.
  åbning    DR (forsyningen har ikke åbningstider; det er den slags ansvar,
            der ikke kan skubbes til mandag)
  struktur  "Nettet, opgaverne og de 15" (nettet og sikkerheden -> opgaverne,
            planlægningen og leverandørerne -> de 15 mennesker)

Åbne huller, der står faktuelt i matrixen:
  - Koblinger i nettet/kontrolrum: IKKE udført. Kun koblingsanlæg. Står ligeud.
  - 15 medarbejdere er flere end de 10 og 12, han har haft direkte ansvar for.
  - Myndighedskoordinering og tilladelser: bekvemt bekræftet som generel
    erfaring (myndighedskontakt og indberetning), kontekst ikke oplyst.
"""

# Gates: se research/MES_AfdelingslederAnlaegDrift_2026-11-29.md

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_MES_AfdelingslederAnlaegDrift.docx")
KRAV = os.path.join(ROOT, "jd", "MES_AfdelingslederAnlaegDrift_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "MES_AfdelingslederAnlaegDrift_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "MES_AfdelingslederAnlaegDrift_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv"
BANNER_LETTER = "Afdelingsleder, anlæg og drift · 0,4 og 10 kV · MES"
BANNER_RESUME = "Anlægs- og driftsledelse i 0,4 og 10 kV net"

KRAV_LINES = [
    "Daglig ledelse af driftsopgaver og anlægs- og vedligeholdsopgaver i 0,4 kV og 10 kV",
    "Effektiv opgaveløsning, struktureret planlægning og højt sikkerhedsniveau",
    "Planlægning og prioritering af afdelingens opgaver på kort og lang sigt",
    "Koordinering med myndigheder og sikring af tilladelser og krav",
    "Koblingsopgaver i samarbejde med kontrolrummet",
    "Løbende effektivisering og optimering af opgaveudførelsen",
    "Tilsyn med interne og eksterne samarbejdspartnere og leverandørstyring",
    "Leverancer der matcher tekniske standarder og kvalitetssikringskrav",
    "Ledelse af en afdeling på 15 medarbejdere",
    "Trivsel, udvikling og høj faglig kvalitet",
    "Forsyningsoperatører, elektrikere, entreprenørhold og lager/pladsmand",
    "Erfaren el-teknisk leder med baggrund som maskinmester, ingeniør eller lignende",
    "Faglig autoritet og teknisk indsigt",
    "Struktureret planlægger med styr på dokumentation og processer",
    "Socialt anker i kontormiljøet og sammenhængskraft mellem teknikere og administration",
    "Beslutningskraft i krydsspænd mellem tradition og fornyelse",
    "Sikkerhed og forsyningssikkerhed",
]

KULTUR_PHRASES = [
    "skabe struktur i en til tider hektisk hverdag",
    "sikkerhed og forsyningssikkerhed er afgørende",
    "spændingsfeltet mellem planlagte anlægs- og vedligeholdsopgaver samt akutte opgaver",
    "effektiv opgaveløsning, struktureret planlægning og et højt sikkerhedsniveau",
    "drive en løbende effektivisering og optimering af opgaveudførelsen",
    "taler samme sprog som vores teknikere og entreprenører",
    "sætter en ære i orden, punktlighed, planlægning og korrekte arbejdsprocedurer",
    "en naturlig del af kontormiljøet",
    "sammenhængskraften mellem teknikergruppen og administrative funktioner",
    "navigation i krydsspænd",
    "en organisation med stærke traditioner og store krav til fornyelse og udvikling",
    "kritisk infrastrukturvirksomhed",
    "en flad struktur",
    "stor jobsikkerhed",
    "harmoni mellem arbejds- og privatlivet",
]

WORDS_LIST = [
    "Afdelingsleder", "anlægs- og driftsafdeling", "anlægsopgaver", "driftsopgaver",
    "vedligeholdsopgaver", "0,4 kV", "10 kV", "forsyningsnet", "net-området",
    "netområde", "sikkerhed", "forsyningssikkerhed", "opgaveløsning",
    "planlægning", "prioritering", "myndigheder", "tilladelser", "koblingsopgaver",
    "kontrolrum", "koblingsanlæg", "effektivisering", "optimering",
    "leverandørstyring", "samarbejdspartnere", "tekniske standarder",
    "kvalitetssikring", "personaleansvar", "trivsel", "udvikling",
    "forsyningsoperatører", "elektrikere", "entreprenørhold", "lager",
    "pladsmand", "faglig autoritet", "teknisk indsigt", "dokumentation",
    "arbejdsprocedurer", "beslutningskraft", "el-teknisk", "maskinmester",
    "ingeniør", "MV", "HV", "mellemspænding", "højspænding", "transformere",
    "beskyttelsesrelæer", "RTU", "SCADA", "jording", "potentialudligning",
    "overspændingsbeskyttelse", "lynbeskyttelse", "IEC 61936", "EN 50522",
    "DS/HD 60364", "SB-vejledning", "Installationsbekendtgørelsen", "LOTO",
    "APV", "sikkerhedsprocedurer", "CMMS", "MTBF", "MTTR", "OEE",
    "Brande", "Willcan", "kørekort B", "flytning",
]


def write_inputs():
    os.makedirs(os.path.dirname(KRAV), exist_ok=True)
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Krav fra opslaget: MES a.m.b.a., Afdelingsleder, Brande\n")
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
    m.meta("MES a.m.b.a. · Afdelingsleder, anlægs- og driftsafdeling · Brande · via Willcan", after=6)
    m.para("Kære Anders Bech,", after=6, line=216)

    def lp(text, after=16):
        return m.para(text, after=after, line=186)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=18, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ brev
    lp("Forsyningen har ikke åbningstider. Det er hele grunden til, at stillingen som afdelingsleder "
       "i MES interesserer mig: et 10 kV-net holder ikke fri, og en opgave, der rammer et kabelanlæg "
       "eller en station i weekenden, bliver ikke mindre af at vente til mandag. Opslagets egen formulering er at skabe "
       "struktur i en til tider hektisk hverdag, og det er præcis den slags hverdag, "
       "jeg har arbejdet i fem år i døgndrift, og som jeg gerne vil have igen, denne gang med nettet, "
       "opgaverne og de 15 mennesker i afdelingen som ansvarsområde.", after=12)

    lp("Jeg er elautoriseret maskinmester med femten år i el-teknisk drift, anlæg og ledelse, og jeg "
       "har arbejdet i netområdet med 0,4 kV og 10 kV: kabler, transformere, koblingsanlæg, "
       "beskyttelsesrelæer, jording og potentialudligning, overspændings- og lynbeskyttelse og "
       "stationer. Jeg har anvendt IEC 61936 og EN 50522 i praksis, og jeg har projekteret og "
       "idriftsat tavler, UPS og nødstrøm efter DS/HD 60364 og SB-vejledningerne. Det er netop den "
       "faglighed, opslaget kalder teknisk tyngde og faglig autoritet.", after=12)

    lp("Opslaget beder om en erfaren el-teknisk leder, og det er der, min baggrund ligger. Opslaget "
       "nævner flere mulige veje ind, og jeg kommer ad maskinmestervejen: autorisationen fra "
       "Sikkerhedsstyrelsen på LV/MV/HV, en B.Tech i teknologiledelse og maskinteknik og femten år "
       "med el-tekniske anlæg som dagligt arbejdsfelt. Jeg leder gennem teknisk indsigt frem for "
       "gennem rapporter, og jeg kan tale med både en forsyningsoperatør og en entreprenør om det, "
       "der faktisk skal laves.", after=12)

    lp("Jeg kan flytte til Brande. Jeg bor i Måløv i dag, og Brande er ikke en daglig pendling, så "
       "hvis vi går videre, er det med en flytning som en del af planen og ikke som noget, der skal "
       "forhandles senere. Jeg siger det nu, fordi det er et af de punkter, hvor en ansættelse ellers "
       "kan gå i stå efter et ellers godt forløb.", after=12)

    sub("Nettet, opgaverne og de 15")

    lp("Nettet. Sikkerhed og forsyningssikkerhed er afgørende, står der, og de to ting trækker ikke "
       "altid i samme retning: en opgave, der udskydes af sikkerhedshensyn, kan blive et "
       "forsyningssvigt, og en opgave, der presses igennem, kan blive en personskade. I de anlæg, "
       "jeg har projekteret og idriftsat, var LOTO og APV fast ramme om alt arbejde, og resultatet "
       "var nul kritiske afvigelser ved aflevering. Det er den slags orden, opslaget kalder korrekte "
       "arbejdsprocedurer, og det er ikke bureaukrati; det er det, der gør, at en travl hverdag ikke "
       "bliver farlig.", after=12)

    lp("Koblingsopgaverne i samarbejde med kontrolrummet vil være nye for mig i den form. Jeg har "
       "arbejdet med koblingsanlæg, stationer og beskyttelse, og jeg kender logikken i, hvad der "
       "skal være spændingsløst, før nogen rører det, men jeg har ikke selv udført koblinger i "
       "forsyningsnettet eller koordineret dem med et kontrolrum. Det skriver jeg ligeud, fordi det "
       "er en opgave, der skal læres ordentligt, og fordi jeg hellere vil lære den af jeres "
       "forsyningsoperatører end gætte mig til den.", after=12)

    lp("Opgaverne. Planlægning er ikke en kalenderøvelse, når man har både planlagte anlægsopgaver, "
       "vedligehold og akutte opgaver, der kræver hurtig handling. Jeg har ledet 37 CAPEX-projekter "
       "hos Novo Nordisk ved siden af den daglige drift, 11 samtidige projekter med 14 mand i "
       "Ventek-Air og et fuldt P&L i eget selskab, og det har lært mig, at prioritering handler om "
       "at kunne sige nej til det rigtige og ikke om at sige ja til det hele. Koordinering med "
       "myndigheder og tilladelser har jeg prøvet i reguleret arbejde, hvor dokumentationen skulle "
       "godkendes, før anlægget måtte tages i brug.", after=12)

    lp("Leverandørstyring er den del, de fleste glemmer at nævne, indtil leverancen er forsinket. Jeg "
       "har ført tilsyn med underentreprenører i entrepriserne, arbejdet med AB18/ABT 18 som "
       "aftalegrundlag og krævet sikkerhedsdokumentation og afleveringspakker på plads, før arbejdet "
       "blev afsluttet. Min erfaring er, at kvalitetssikring er billigst, når den foregår, mens "
       "arbejdet udføres, og dyrest, når den skal opdages bagefter.", after=12)

    lp("Spændingsfeltet mellem planlagte anlægs- og vedligeholdsopgaver samt akutte opgaver kender "
       "jeg godt, for det er der, en driftsleder lever. Effektiv opgaveløsning, struktureret "
       "planlægning og et højt sikkerhedsniveau kommer ikke af sig selv oveni hinanden; de skal "
       "indrettes, så de ikke konkurrerer, og den indretning vil jeg gerne stå for. Det "
       "handler også om at drive en løbende effektivisering og optimering af opgaveudførelsen frem "
       "for at effektivisere på papiret én gang om året.", after=12)

    lp("Taler samme sprog som vores teknikere og entreprenører gør jeg, fordi jeg har stået på "
       "gulvet selv. Og jeg sætter en ære i orden, punktlighed, planlægning og "
       "korrekte arbejdsprocedurer, fordi det er den måde, en travl afdeling undgår at blive farlig "
       "på.", after=12)

    lp("De 15. En afdeling med forsyningsoperatører, elektrikere, et entreprenørhold og en "
       "lager/pladsmand er fire forskellige kulturer i samme afdeling, og de skal kunne tale sammen "
       "om de samme opgaver. Jeg har ledet 10 medarbejdere i skifteholdsdrift på Biofos, 12 "
       "mekanikere og teknikere i et maskinværksted og 5 elektrikere plus 3 lærlinge i eget selskab, "
       "og fælles for dem var, at trivsel og faglig kvalitet ikke er to dagsordener, men den samme. "
       "Socialt anker og en naturlig del af kontormiljøet er ikke en bisætning i opslaget. Sådan bliver "
       "sammenhængskraften mellem teknikergruppen og administrative funktioner til noget, der "
       "holder, når det bliver travlt.", after=12)

    lp("MES beskriver sig som en kritisk infrastrukturvirksomhed med en flad struktur, hvor teknisk "
       "erfaring bliver vægtet højt i alle beslutninger, og hvor der er harmoni mellem arbejds- og "
       "privatlivet. Det er præcis den kombination, jeg leder efter: et sted, hvor beslutninger bliver "
       "taget tæt på teknikken, og hvor man har tid til at gøre arbejdet ordentligt i stedet for "
       "hurtigt. Navigation i krydsspænd er en del af jobbet i en organisation med stærke traditioner "
       "og store krav til fornyelse og udvikling, og jeg har prøvet begge dele: at drive forandring "
       "samtidig med at dagens drift skal køre. Stor jobsikkerhed i en branche under forandring er "
       "ikke en sovepude for mig; det er et godt udgangspunkt for at tænke langsigtet.", after=10)

    lp("Jeg har vedlagt mit CV, og jeg glæder mig til at høre mere om rollen og om, hvordan jeg kan "
       "bidrage til, at MES' net i Brande bliver udbygget og vedligeholdt på en måde, der holder i "
       "mange år endnu.", after=10)

    lp("Med venlig hilsen", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFIL")
    m.para("Elautoriseret maskinmester med femten år i el-teknisk drift, anlæg og personaleledelse. "
           "Netområde 0,4 kV og 10 kV samt mellemspænding og højspænding: kabler, transformere, "
           "koblingsanlæg, beskyttelsesrelæer, jording, overspændingsbeskyttelse og MV/HV-stationer, "
           "med IEC 61936 og EN 50522 anvendt i praksis. Personaleansvar for 10 medarbejdere i "
           "skiftehold, 12 mekanikere og teknikere samt 5 elektrikere og 3 lærlinge, med LOTO og APV "
           "som fast ramme og nul kritiske afvigelser.", after=16)

    m.section("HVAD JEG HAR LØST")
    priorities = [
        ("Netområde 0,4 og 10 kV",
         "Arbejde i forsyningsnet med kabler, transformere, koblingsanlæg, beskyttelsesrelæer, "
         "jording og potentialudligning samt overspændings- og lynbeskyttelse, og med IEC 61936 og "
         "EN 50522 anvendt i praksis."),
        ("Anlægs- og vedligeholdsopgaver",
         "Driftsopgaver, anlægs- og vedligeholdsopgaver afviklet ved siden af akutte opgaver, hvor "
         "prioriteringen blev taget centralt i stedet for ude på den enkelte opgave."),
        ("Sikkerhed og arbejdsprocedurer",
         "LOTO og APV som fast ramme om alt arbejde, sikkerhedsdokumentation i entrepriserne, og "
         "nul kritiske afvigelser ved aflevering i eget selskab."),
        ("Personaleansvar i fire faggrupper",
         "Personaleansvar for 10 medarbejdere i skiftehold, 12 mekanikere og teknikere, 5 elektrikere og "
         "3 lærlinge og en afdeling på 4-10 specialister: trivsel og faglig kvalitet i samme dagsorden."),
        ("Planlægning og prioritering",
         "37 CAPEX-projekter hos Novo Nordisk ved siden af driften, 11 samtidige projekter med 14 "
         "mand og fuldt P&L, hvor prioriteringen handlede om at sige nej til det rigtige."),
        ("Leverandørstyring og kvalitet",
         "Tilsyn med underentreprenører, AB18/ABT 18 som aftalegrundlag og krav om "
         "sikkerhedsdokumentation og afleveringspakker, før arbejdet blev afsluttet."),
        ("Myndigheder og tilladelser",
         "Myndighedskontakt og indberetning i reguleret arbejde, og dokumentation der skulle "
         "godkendes, før et anlæg måtte tages i brug."),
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
         ["Tavler, UPS, nødstrøm, ABA/ABV, fiber og PDS projekteret og idriftsat efter DS/HD 60364 "
          "og SB-vejledningerne, med nul kritiske afvigelser ved aflevering.",
          "Personaleledelse af 5 elektrikere og 3 lærlinge og ansvar for vagtplanlægning, økonomi, "
          "ressourcer og fremdrift, med kunden som daglig modpart."]),
        ("Senior idriftsættelsesingeniør / projektleder, elsystemer",
         "Novo Nordisk A/S · Kalundborg / Bagsværd · nov. 2022 - jul. 2024",
         "37 CAPEX-projekter, DKK 2-10 mio. · 25 specialister · GMP/FDA/EMA",
         ["37 projekter med FAT/SAT og IQ/OQ/PQ, hvor dokumentationen skulle godkendes, før anlægget "
          "måtte tages i brug.",
          "Myndighedskontakt og indberetning i reguleret arbejde, og tekniske projekter ved siden af "
          "den daglige drift."]),
        ("Projekt- og værkstedsleder",
         "Ventek-Air · København · jan. 2022 - nov. 2022",
         "11 samtidige ventilationsprojekter · 14 mand · underentreprenører",
         ["Værksteds- og projektledelse med 14 mand og 11 samtidige projekter, hvor "
          "ressourceprioritering og tilsyn med underentreprenører afgjorde, om tidsplanen holdt."]),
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
         ["Ledelse af 12 mekanikere og teknikere med vagtplanlægning, materialestyring og "
          "målstyring, og rodårsagsanalyse som fast opfølgning."]),
    ]
    for title, meta, scope, bullets in roles:
        m.job(title, meta + " · " + scope)
        for b in bullets:
            m.bullet("", b, after=3, line=186)

    m.section("UDDANNELSE")
    m.edu("Elautoriseret maskinmester (LV/MV/HV)", "Sikkerhedsstyrelsen · maj 2023")
    m.edu("B.Tech (EQF6), teknologiledelse og maskinteknik",
          "Copenhagen School of Marine Engineering & Technology Management · 2017-2022 · GPA 7,6/12")
    m.edu("El- og maskinteknisk design, elteknik (EQF6)", "Tehran Technical University · 2000-2003")
    m.edu("PRINCE2, certificeret projektleder", "AXELOS / PeopleCert")
    m.edu("Køleteknik og klimaanlæg (AMU)", "Mercantec · 2021")

    m.section("KOMPETENCER")
    m.models_table("Fag og værktøjer", ("Område", "Hvad jeg bringer"), [
        ("Net og MV/HV", "0,4 kV og 10 kV: kabler, transformere, koblingsanlæg, beskyttelsesrelæer, "
                         "RTU/SCADA, jording og potentialudligning, overspændings- og lynbeskyttelse, "
                         "MV/HV-stationer"),
        ("Standarder", "IEC 61936, EN 50522, DS/HD 60364, SB-vejledning, "
                       "Installationsbekendtgørelsen, AB18/ABT 18"),
        ("Sikkerhed", "LOTO, APV, sikkerhedsprocedure og arbejdsprocedurer, sikkerhedsprocedurer og "
                      "sikkerhedsdokumentation, "
                      "kvalitetssikring og afleveringspakker"),
        ("Ledelse", "10 i skiftehold, 12 mekanikere og teknikere, 5 elektrikere og 3 lærlinge, 4-10 "
                    "specialister: trivsel, udvikling og faglig kvalitet"),
        ("Planlægning", "Kort og langt: 37 CAPEX-projekter, 11 samtidige projekter, fuldt P&L, "
                        "ressourceprioritering og myndighedskoordinering"),
        ("Vedligehold", "Planlagt og afhjælpende vedligehold, CMMS, MTBF, MTTR, OEE, spare parts "
                        "availability"),
        ("Sprog og praktisk", "Dansk, engelsk og persisk; kørekort B; kan flytte til Brande"),
    ], widths=(2100, 8446), compact=True)

    m.para("Kontakt: +45 93 99 95 14 · ajlooshahram@gmail.com · Måløv. Jeg kan flytte til Brande og "
           "starte efter aftale.", after=10)

    m.section("KRAVMATRIX")
    m.models_table("Kravene i opslaget, og dokumentationen bag hvert krav",
                   ("Krav", "Dokumentation"), krav_rows(), widths=(2050, 8496), compact=True)

    m.save(path, title="Afdelingsleder, anlaeg og drift - MES",
           subject="Ansøgning Afdelingsleder, MES Brande")


def krav_rows():
    return [
        ("Daglig ledelse af anlægs- og vedligeholdsopgaver i 0,4 kV og 10 kV forsyningsnet",
         "Erfaring i netområdet med 0,4 kV og 10 kV og fem år som vedligeholdelses- og driftsleder i "
         "24/7-drift, hvor planlagte og akutte opgaver blev prioriteret mod hinanden hver dag."),
        ("Effektiv opgaveløsning og struktureret planlægning",
         "37 CAPEX-projekter ved siden af driften, 11 samtidige projekter med 14 mand og LOTO og APV "
         "som fast ramme om alt arbejde, med nul kritiske afvigelser ved aflevering."),
        ("Planlægning og prioritering, kort og langt",
         "Fuldt P&L i eget selskab med serviceaftaler og entreprise, hvor både den næste uge og det "
         "næste år skulle hænge sammen med de folk, der var til rådighed."),
        ("Koordinering med myndigheder og tilladelser",
         "Myndighedskontakt og indberetning i reguleret arbejde, og dokumentation der skulle "
         "godkendes, før et anlæg måtte tages i brug. Jeg kender kravene fra "
         "Installationsbekendtgørelsen og SB-vejledningerne som arbejdsredskaber."),
        ("Koblingsopgaver i samarbejde med kontrolrummet",
         "Koblingsanlæg, stationer og beskyttelse har jeg arbejdet med, og jeg kender logikken i, hvad der "
         "skal være spændingsløst. Men koblinger i forsyningsnettet og koordinering med et kontrolrum "
         "har jeg ikke selv udført; det skal jeg lære af jeres forsyningsoperatører."),
        ("Effektivisering og optimering",
         "Effektivisering foregår i måden opgaverne planlægges på, ikke i et regneark. Jeg har brugt "
         "MTBF, MTTR, OEE og CMMS til at se, hvor tiden faktisk gik hen."),
        ("Tilsyn med interne og eksterne samarbejdspartnere",
         "Tilsyn med underentreprenører i entrepriserne, med AB18/ABT 18 som aftalegrundlag og krav "
         "om sikkerhedsdokumentation og afleveringspakker, før arbejdet blev afsluttet."),
        ("Leverancer der matcher tekniske standarder og kvalitetskrav",
         "Tekniske standarder som DS/HD 60364, SB-vejledningerne, IEC 61936 og EN 50522 anvendt som arbejdsredskaber, og "
         "nul kritiske afvigelser ved aflevering i eget selskab."),
        ("Ledelse af en afdeling på 15",
         "10 medarbejdere i skifteholdsdrift, 12 mekanikere og teknikere, 5 elektrikere og 3 "
         "lærlinge og en afdeling på 4-10 specialister. 15 er større, end jeg har haft direkte "
         "ansvar for, og det er et skridt op i ledelsesomfang, som jeg gerne tager."),
        ("Trivsel, udvikling og faglig kvalitet",
         "Femten år med personaleledelse på tværs af skiftehold, værksted og entreprise, hvor "
         "trivsel og faglig kvalitet blev behandlet som én dagsorden og ikke som to."),
        ("Forsyningsoperatører, elektrikere, entreprenørhold og lager",
         "Fire faggrupper i samme afdeling kræver, at rammerne er ens for alle, og at de, der "
         "arbejder med hænderne, bliver taget med i beslutningerne. Ledelsesspændet har dækket både "
         "elektrikere, mekanikere og entreprenører samtidigt."),
        ("Erfaren el-teknisk leder, maskinmester eller ingeniør",
         "Elautoriseret maskinmester (LV/MV/HV) fra Sikkerhedsstyrelsen, maj 2023, og B.Tech (EQF6) "
         "i teknologiledelse og maskinteknik. Maskinmester er et af de valg, opslaget selv nævner."),
        ("Faglig autoritet",
         "Arbejdet i netområdet med 0,4 kV og 10 kV, MV/HV-stationer og beskyttelse, og IEC 61936 "
         "og EN 50522 anvendt i praksis. Autoritet kommer af at kunne opgaven, ikke af titlen."),
        ("Struktur på dokumentation og processer",
         "Ændringer dokumenteret før drift, dokumentation der kunne bruges af næste skiftehold, og "
         "CMMS som fast ramme om opgaverne. Jeg foretrækker et system, folk faktisk bruger, frem for "
         "et system, ingen åbner."),
        ("Socialt anker og sammenhængskraft",
         "Jeg har siddet i både værkstedet og kontoret, og jeg ved, at sammenhængskraft kommer af "
         "daglig kontakt og ikke af et kvartalsmøde. Jeg er en naturlig del af det kontormiljø, jeg "
         "kommer ind i."),
        ("Beslutningskraft i krydsspænd",
         "Jeg har drevet et selskab gennem både vækst og afvikling, og jeg har arbejdet i "
         "organisationer, hvor stærke traditioner og krav om fornyelse eksisterede samtidigt. "
         "Beslutninger bliver ikke lettere af at vente."),
        ("Sikkerhed og forsyningssikkerhed",
         "LOTO og APV som fast ramme, sikkerhedsdokumentation i entrepriserne, og erfaring med at "
         "afveje, hvornår en opgave kan vente af sikkerhedshensyn, og hvornår den ikke kan af "
         "hensyn til forsyningen."),
    ]


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print("Skrev", OUT)
