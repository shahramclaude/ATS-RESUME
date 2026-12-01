# -*- coding: utf-8 -*-
"""HOFOR · Specialist til energianalyser — motiveret CV, dansk.

HOFOR beder IKKE om en ansøgning:
  "du skal ikke skrive en ansøgning, men blot sende dit CV, hvor du sætter
  nogle ord på din motivation for at søge stillingen."
Derfor: motiveret CV i masterdesign, ikke et brev. Frist 15.12.2026.
Kontakt: Niels Hendriksen, 3445 8639, nphe@hofor.dk.

BRUGERENS SVAR 29.11.2026 (bindende, to fakta):
  1) MODELLERING: "Nej, intet af det." Kandidaten har INGEN erfaring med
     Balmorel, GAMS, Monte Carlo, scenariemodeller, sandsynlighedsberegninger
     eller energisystemmodeller. Det maa ikke antydes. Erfaringen er
     projektøkonomi, KPI og værktøjer bygget selv (Python/Excel).
  2) TILGANG: "Byg det som ærlig kandidat i omstilling." Dokumentet skal
     lægge vægt på energisektoren, data, projektøkonomi og dansk formidling -
     og skrive modelleringshullet LIGEUD i matrixen.

DET STÆRKE (kanon, ingen nye påstande):
  - 37 CAPEX-projekter (DKK 2-10 mio.): fremdrift, økonomi, risici,
    månedlig rapportering til ledelse og bygherre.
  - Fuldt P&L-ansvar i eget selskab: tilbud, beregning, dækningsgrad,
    investeringsbeslutninger.
  - Data og beregning: Python og Claude API som daglige værktøjer; KPI-
    dashboards; AI-assisteret beregning og dimensionering med faglig kontrol.
  - Driftsrisiko i praksis: LOTO, APV, risikovurdering ved pladsopstart,
    nærved-hændelser, A3/5xHvorfor/Ishikawa, nul kritiske afvigelser.
  - Projektorganiseret arbejde: PRINCE2-certificeret.
  - Energisektoren: el-tekniske anlæg, fjernvarme-/varmesiden via HVAC,
    40 % lavere energiforbrug på Biofos via PDCA.
  - Dansk modersmål, professionelt engelsk.

ÆRLIGE HULLER (staar i matrixen):
  - Balmorel og GAMS: ikke anvendt.
  - Monte Carlo, risikomodellering, usikkerhedsberegninger,
    sandsynlighedsbetragtninger: ikke udført.
  - Elmarkedet: ikke dokumenteret erfaring.
  - Scenarieudvikling som metode: ikke dokumenteret.
  - Akademisk uddannelse som ingeniør: B.Tech EQF6 (professionsbachelor-
    niveau), ikke en universitetsingeniørgrad. Skrives ligeud.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
DOC = os.path.join(ROOT, "output", "Shahram_Ajloo_HOFOR_SpecialistEnergianalyser.docx")

KRAV = os.path.join(ROOT, "jd", "HOFOR_SpecialistEnergianalyser_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "HOFOR_SpecialistEnergianalyser_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "HOFOR_SpecialistEnergianalyser_words.txt")

NAME = "SHAHRAM AJLOO"
TITLE = "Energianalyse · Beslutningsgrundlag · Data og formidling"
CONTACT = ("Måløv, Ballerup  ·  +45 93 99 95 14  ·  ajlooshahram@gmail.com  ·  "
           "linkedin.com/in/shahramajloo")

KRAV_LINES = [
    "Bidrage til og udvikle metodegrundlag for usikkerheder og robusthed i analyser",
    "Udarbejde analyser og strategier for udviklingen af energiområderne",
    "Analyser af konkrete tiltag, fx specifikke elektrificeringsprojekter",
    "Beregne business cases til investeringsbeslutninger",
    "Anvende og vedligeholde modelværktøjet Balmorel (GAMS)",
    "Erfaring med at udarbejde risikobaserede beslutningsoplæg",
    "Akademisk uddannelse som ingeniør, økonom eller lignende",
    "Viden om og interesse for energisektoren og omstillingen til vedvarende energi",
    "Erfaring med flere af: risikomodellering, Monte Carlo-simulering, energisystemer, elmarkedet, scenarieudvikling og business cases",
    "Forståelse for indsamling, systematisering og håndtering af data",
    "Gennemskue komplekse systemer og sammenhænge og arbejde projektorganiseret",
    "Skabe gode relationer og formidle analyseresultater klart og tydeligt",
    "Kommunikere klart og tydeligt dansk både mundtligt og skriftligt",
]

KULTUR_PHRASES = [
    "analytiske og risikobaserede grundlag",
    "robust, grøn og konkurrencedygtig energiforsyning",
    "analyser, beslutningsoplæg og strategiske oplæg",
    "strategisk planlægning og udvikling",
    "det sammenhængende el- og fjernvarmesystem",
    "teknisk, økonomisk og miljømæssig vinkel",
    "store mængder data og komplekse matematiske modeller",
    "simulering af energisystemerne",
    "risikomodellering, usikkerhedsberegninger og sandsynlighedsbetragtninger",
    "metodegrundlag for arbejdet med usikkerheder og robusthed",
    "indsamling, systematisering og håndtering af data",
    "gennemskue komplekse systemer",
    "formidle analyseresultater klart og tydeligt",
    "kommunikere klart og tydeligt dansk",
    "betydelig personlig og faglig udvikling",
]

WORDS_LIST = [
    "energianalyse", "energisystem", "energisystemer", "fjernvarme", "elektrificering",
    "el- og fjernvarmesystem", "robusthed", "usikkerhed", "usikkerheder",
    "risikobaseret", "beslutningsoplæg", "beslutningsgrundlag",
    "business case", "business cases", "investeringsbeslutning", "investeringsbeslutninger",
    "analyse", "analyser", "strategi", "strategier", "scenarie", "scenarieudvikling",
    "model", "modeller", "simulering", "Monte Carlo", "risikomodellering",
    "Balmorel", "GAMS", "elmarkedet", "data", "databehandling", "indsamling",
    "systematisering", "håndtering af data", "KPI", "Python", "Excel",
    "projektorganiseret", "projektledelse", "PRINCE2", "samarbejde", "formidling",
    "dansk", "engelsk", "CAPEX", "P&L", "dækningsgrad", "økonomi", "budget",
    "risikovurdering", "APV", "LOTO", "nærved-hændelser", "A3", "5xHvorfor",
    "Ishikawa", "PDCA", "energiforbrug", "drift", "anlæg", "forsyning",
    "HOFOR", "København", "hjemmearbejde",
]


def write_inputs():
    os.makedirs(os.path.dirname(KRAV), exist_ok=True)
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Krav fra opslaget: HOFOR, Specialist til energianalyser\n")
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
    m.header_banner(NAME, TITLE, CONTACT)
    m.meta("29. november 2026", after=0)
    m.meta("HOFOR · Forsyningsstrategi · Sektionen Energianalyse · Specialist til energianalyser",
           after=6)
    m.para("Motiveret CV: Specialist til energianalyser", after=8, justify=False)
    m.meta("Til Niels Hendriksen, Forsyningsstrategi og sektionen Energianalyse", after=14)

    def lp(text, after=12):
        return m.para(text, after=after, line=186)

    # ------------------------------------------------------- motivation
    lp("En analyse bliver først til noget, når nogen tør skrive usikkerheden ind i tabellen. Det "
       "har jeg lært af at stå på den anden side af beslutningsgrundlaget, i drift og projekter, "
       "hvor tallet skulle bruges samme aften. Jeg ved, hvordan det ser ud, når et "
       "beslutningsgrundlag holder, og hvordan det ser ud, når det ikke gør.")

    lp("Opslaget beskriver jobbet som at udarbejde analytiske og risikobaserede grundlag for "
       "energiforretningerne. Den slags grundlag har jeg lavet i femten år, bare med "
       "et anlæg i den anden ende i stedet for et regneark: 37 CAPEX-projekter hos Novo Nordisk "
       "med fremdrift, økonomi og risici rapporteret månedligt til ledelse og bygherre, et fuldt "
       "P&L i eget selskab, hvor hver tilbudsberegning var en investeringsbeslutning med en "
       "dækningsgrad på spil.")

    lp("HOFOR skal levere en robust, grøn og konkurrencedygtig energiforsyning, og det er den slags "
       "opgave, strategisk planlægning og udvikling skal bære. Jeg søger, fordi jeg vil bruge den "
       "erfaring på det strategiske niveau. Jeg kender "
       "energisektoren fra drift, anlæg og el-tekniske leverancer, og jeg har set, hvor hurtigt et "
       "dårligt grundlag bliver dyrt: en kapacitet, der blev dimensioneret forkert, en "
       "investering, der blev besluttet på et enkelt scenarie, et anlæg der blev bygget til en "
       "virkelighed, der flyttede sig. Det er den slags fejl, analyser skal fange, før de bliver "
       "til stål og beton.")

    lp("Og så det, jeg ikke kan. Jeg har ikke arbejdet med store mængder data og komplekse "
       "matematiske modeller i den betydning, sektionen gør det, og jeg har aldrig rørt Balmorel "
       "eller GAMS. Jeg har heller ikke lavet risikomodellering, usikkerhedsberegninger og "
       "sandsynlighedsbetragtninger som metode. Det står i matrixen nedenfor, fordi det ville være "
       "spild af begges tid at opdage det til anden samtale. Det, jeg har, er grundlaget for at "
       "lære det: teknisk systemforståelse, datavane, økonomisk ansvar og en vane med at gøre "
       "komplekse sammenhænge forståelige for dem, der skal beslutte. Samme vane skal bære analyser, "
       "beslutningsoplæg og strategiske oplæg, og her er det en teknisk, økonomisk og miljømæssig "
       "vinkel på samme tid, som er den kombination, analyserne skal holde.")

    # ------------------------------------------------ hvad jeg kan bidrage
    m.section("DET JEG KAN BIDRAGE MED")
    m.bullet("Risikobaserede beslutningsoplæg",
             "Udarbejdet i praksis: risikovurdering ved pladsopstart, LOTO og APV som fast ramme, "
             "nærved-hændelser, A3 og 5xHvorfor, og månedlig rapportering af fremdrift, økonomi og "
             "risiko til ledelse og bygherre i 37 CAPEX-projekter, afsluttet med nul kritiske "
             "afvigelser.")
    m.bullet("Business cases og investeringslogik",
             "Tilbudsberegning, dækningsgrad og fuldt P&L-ansvar i eget selskab, hvor hver "
             "investering skulle tjene sig hjem i en aftale, og hvor prisen på risiko var synlig i "
             "regnskabet hver måned.")
    m.bullet("Data og beregning",
             "Python og egne værktøjer til tilbudsberegning, tidsplaner, KS-tjeklister og "
             "KPI-dashboards med dokumenteret produktivitetsløft over 40 %; AI-assisteret "
             "beregning og dimensionering altid med faglig kontrol før brug.")
    m.bullet("Systemforståelse på teknisk niveau",
             "El-tekniske anlæg, tavler, styring, UPS, nødstrøm, HVAC og procesanlæg i 24/7-drift, "
             "hvor sammenhængen mellem komponenter, forsyning og konsekvens var dagligt arbejde. "
             "Jeg kender det sammenhængende el- og fjernvarmesystem fra drift og leverancer, mens "
             "simulering af energisystemerne er noget, jeg skal lære.")
    m.bullet("Formidling til beslutningstagere",
             "Dansk modersmål med flydende skrift og tale; rapportering og beslutningsoplæg "
             "tilpasset ledelse, bygherre og teknikere, og undervisning og oplæring af lærlinge og "
             "teknikere gennem hele karrieren.")
    m.bullet("Projektorganiseret arbejde",
             "Projektledelse efter PRINCE2 og samarbejde på tværs af fag; 37 samtidige CAPEX-projekter og 11 samtidige "
             "anlægsprojekter styret med fremdrift, interessenter og skriftlige aftaler.")

    # --------------------------------------------------------- erfaring
    m.section("ERHVERVSERFARING")
    m.job("CTO for AI-afdelingen og elautoriseret maskinmester",
          "Data Power Consultant ApS · København · 2024 - nu")
    m.bullet("", "Ansvarlig for AI- og AI coding-afdelingen med 4-10 personer; tekniske og "
                 "industrielle applikationer med kravafdækning, datamodel og integration mod "
                 "kundens eksisterende systemer, afsluttet med dokumentation og overdragelse.")
    m.bullet("", "AI-assisteret beregning, dimensionering og design af tekniske anlæg, altid "
                 "valideret med faglig kontrol, før noget gik videre til kunden.")

    m.job("Ejer / teknisk direktør / elautoriseret maskinmester",
          "ELOHVAC ApS · København · maj 2023 - nov. 2026 (virksomheden lukket)")
    m.bullet("", "El-tekniske entrepriser med fuldt P&L-ansvar: tilbud og beregning, dækningsgrad, "
                 "planlægning, underentreprenører, KS og afleveringsdokumentation; "
                 "personaleledelse af 5 elektrikere og 3 lærlinge.")

    m.job("Senior idriftsættelsesingeniør / projektleder, elsystem",
          "Novo Nordisk A/S · Kalundborg / Bagsværd · nov. 2022 - jul. 2024")
    m.bullet("", "37 samtidige anlægs- og CAPEX-projekter (DKK 2-10 mio.): fremdrift, økonomi, "
                 "risici og ressourcer på tværs af engineering, indkøb og anlæg; månedlig "
                 "rapportering til ledelse og bygherre.")
    m.bullet("", "El-tekniske anlæg og tværfaglig ledelse af 25 specialister; FAT/SAT og IQ/OQ/PQ "
                 "under GMP/FDA/EMA; 40 % reduktion af energiomkostninger via PDCA-program.")

    m.job("Projekt- og værkstedsleder",
          "Ventek-Air · København · jan. 2022 - nov. 2022")
    m.bullet("", "11 samtidige anlægsprojekter (DKK 2-10 mio.) fra specifikation til formel "
                 "aflevering; daglig ledelse af 14-mands team, udbud og tilbud, aftalegrundlag og "
                 "afleveringspakker.")

    m.job("Vedligeholdelses- og driftsleder / værkstedstekniker",
          "Biofos (Lynetten) · København · aug. 2017 - jan. 2022")
    m.bullet("", "Kritisk el- og mekanisk drift i døgndrift: pumper, HVAC, højspændingstavler og "
                 "SCADA, med oppetid, forebyggende vedligehold og akut fejlfinding 24/7; "
                 "energiledelse og driftsoptimering med over 40 % lavere forbrug.")

    m.job("Elektromekaniker / produktionsteamleder",
          "ARJ Engineering · Teheran · dec. 2003 - mar. 2010")
    m.bullet("", "12 mekanikere og teknikere i maskinværksted; fejldiagnose, rodårsagsanalyse og "
                 "korrigerende handlinger på industrielle el- og mekaniske anlæg.")

    # -------------------------------------------------------- uddannelse
    m.section("UDDANNELSE OG CERTIFICERINGER")
    m.edu("B.Tech (EQF6), teknologiledelse og maskinteknik",
          "Copenhagen School of Marine Engineering & Technology Management · 2017-2022 · GPA 7,6/12")
    m.edu("El- og maskinteknisk design, elteknik (EQF6)",
          "Tehran Technical University · 2000-2003")
    m.edu("Elautorisation LV/MV/HV - elautoriseret maskinmester",
          "Sikkerhedsstyrelsen · maj 2023")
    m.edu("PRINCE2 - certificeret projektleder", "AXELOS/PeopleCert")

    # ---------------------------------------------------------- sprog
    m.section("SPROG OG PRAKTIK")
    lp("Dansk (modersmål, flydende i skrift og tale) · engelsk (professionelt) · persisk/farsi "
       "(modersmål). Måløv, Ballerup, med kort vej til HOFOR i København S; fleksible rammer og "
       "hjemmearbejde efter aftale passer fint.", after=10)

    # ------------------------------------------ hvad jeg ikke har prøvet
    m.section("HVAD JEG IKKE HAR PRØVET, OG HVORDAN JEG VIL LÆRE DET")
    lp("Kravene om erfaring med flere af områderne risikomodellering, Monte Carlo-simulering, "
       "energisystemer, elmarkedet, scenarieudvikling og business cases opfylder jeg på business "
       "cases og på den tekniske systemforståelse, ikke på det kvantitative. Balmorel har jeg "
       "aldrig anvendt, og GAMS har jeg ikke programmeret i. Monte Carlo-simuleringer ligger uden "
       "for det, jeg har lavet, og elmarkedet kender jeg ikke som marked.")

    lp("Til gengæld har jeg prøvet at lære nyt fagligt terræn fra bunden før. Jeg har taget en B.Tech ved siden af "
       "fuldtidsarbejde, jeg har bygget mine egne beregningsværktøjer, fordi der ikke var tid til "
       "at vente på et system, og jeg har lært nye fagområder ved at sidde ved siden af dem, der "
       "kunne dem, og spørge indtil jeg kunne gøre det selv. Den første tid hos jer vil jeg bruge "
       "på Balmorel, på sektionens metodegrundlag for arbejdet med usikkerheder og robusthed, og "
       "på at forstå, hvordan fjernvarmens elektrificering ser ud i modellen, før jeg foreslår "
       "ændringer i den. Sektionsmiljøet og stillingens mulighed for betydelig personlig og "
       "faglig udvikling er en del af grunden til, at jeg søger.")

    # ------------------------------------------------------- kravmatrix
    m.section("KRAVMATRIX")
    m.models_table("Kravene i opslaget, og hvad jeg kan dokumentere",
                   ("Krav", "Dokumentation"), krav_rows(), widths=(2280, 8266), compact=True)

    return m.save(path, title="Specialist til energianalyser - HOFOR",
                  subject="Motiveret CV, HOFOR Forsyningsstrategi, Energianalyse",
                  keywords="energianalyse, beslutningsoplæg, business case, data, formidling, dansk")


def krav_rows():
    return [
        ("Bidrage til og udvikle metodegrundlag for usikkerheder og robusthed i analyser",
         "Ikke bygget. Metodegrundlag for usikkerheder og robusthed i analyser er ikke noget, jeg har "
         "udviklet. Min "
         "erfaring er at anvende fastlagte metoder korrekt og at forbedre dem i drift, altså model "
         "og metode i praksis: PDCA, "
         "standard work og KPI-opfølgning, som gav over 40 % lavere energiforbrug på Biofos."),
        ("Udarbejde analyser og strategier for udviklingen af energiområderne",
         "Analyser og strategier på energiområdet har jeg lavet i drifts- og projektregi, og risikobaseret arbejde er jeg vant til fra driften: "
         "energiledelse med over 40 % lavere forbrug, 37 CAPEX-projekter og 11 samtidige "
         "anlægsprojekter, hvor strategien skulle omsættes til en tidsplan og et budget."),
        ("Analyser af konkrete tiltag, fx specifikke elektrificeringsprojekter",
         "Konkrete elektrificeringsprojekter har jeg gennemført og ikke analyseret på "
         "systemniveau: el-tekniske anlæg, tavler, UPS, nødstrøm og ladestandere i eget selskab, "
         "med beregning og dimensionering som grundlag for beslutningen."),
        ("Beregne business cases til investeringsbeslutninger",
         "Business cases beregnet i praksis: tilbud og beregning med dækningsgrad, fuldt "
         "P&L-ansvar i eget selskab og 37 CAPEX-projekter med DKK 2-10 mio. pr. projekt, hvor "
         "investeringen skulle besluttes på tal og ikke på fornemmelse."),
        ("Anvende og vedligeholde modelværktøjet Balmorel (GAMS)",
         "Ikke anvendt. Balmorel har jeg ikke arbejdet med, og GAMS har jeg ikke programmeret i. Den er "
         "den vigtigste mangel i min profil, og jeg skriver den her i stedet for at pakke den "
         "ind i en generel formulering."),
        ("Erfaring med at udarbejde risikobaserede beslutningsoplæg",
         "Udarbejdet i drifts- og projektregi: risikovurdering ved pladsopstart, LOTO og APV som "
         "fast ramme, nærved-hændelser, A3, 5xHvorfor og Ishikawa samt månedlig risikorapportering til "
         "ledelse og bygherre, afsluttet med nul kritiske afvigelser."),
        ("Akademisk uddannelse som ingeniør, økonom eller lignende",
         "B.Tech (EQF6) i teknologiledelse og maskinteknik samt el- og maskinteknisk design "
         "(EQF6). Det er en professionsrettet ingeniøruddannelse på bachelorniveau, ikke en "
         "universitetsingeniørgrad eller en økonomuddannelse, og jeg skriver det ligeud."),
        ("Viden om og interesse for energisektoren og omstillingen til vedvarende energi",
         "Femten år i energisektoren: el-tekniske anlæg med dansk LV/MV/HV-autorisation, "
         "højspændingstavler og SCADA i døgndrift, energiledelse med over 40 % lavere forbrug og "
         "fjernvarme- og varmesiden gennem HVAC-arbejde i eget selskab."),
        ("Erfaring med flere af: risikomodellering, Monte Carlo-simulering, energisystemer, elmarkedet, scenarieudvikling og business cases",
         "To af seks: business cases kan jeg dokumentere, og energisystemer kender jeg fra "
         "teknisk drift. Risikomodellering, Monte Carlo-simulering, elmarkedet og "
         "scenarieudvikling som metode har jeg ikke arbejdet med."),
        ("Forståelse for indsamling, systematisering og håndtering af data",
         "Indsamling, systematisering og databehandling i praksis: KPI-dashboards, tidsplaner og "
         "økonomiopfølgning bygget i Python og Excel, datamodeller i kundeløsninger og "
         "teknisk dokumentation som fast leverance i alle projekter."),
        ("Gennemskue komplekse systemer og sammenhænge og arbejde projektorganiseret",
         "Komplekse tekniske systemer gennemskuet i drift: el, styring, ventilation og proces som "
         "én sammenhæng. Projektorganiseret gennem PRINCE2-certificering, 37 samtidige "
         "CAPEX-projekter og 11 samtidige anlægsprojekter."),
        ("Skabe gode relationer og formidle analyseresultater klart og tydeligt",
         "Formidling til ledelse, bygherre, teknikere og håndværkere i femten år; oplæring af "
         "lærlinge og værkstedsteams; beslutningsoplæg skrevet, så de kunne læses på et møde med "
         "travle mennesker og pegede på en handling."),
        ("Kommunikere klart og tydeligt dansk både mundtligt og skriftligt",
         "Dansk modersmål, flydende i skrift og tale. Dokumentation, tilbud, "
         "afleveringspakker og ledelsesrapportering skrevet på dansk gennem hele karrieren, og "
         "undervisning og oplæring gennemført på dansk."),
    ]


if __name__ == "__main__":
    write_inputs()
    os.makedirs(os.path.dirname(DOC), exist_ok=True)
    build(DOC)
    print("Skrev", DOC)
