# -*- coding: utf-8 -*-
"""ABB · Produktchef — maksimalafbrydere og fremtidens el-infrastruktur (JR00052245), Ballerup.

Dansk opslag -> dansk dokument. Frist 30.11.2026, kontakt afdelingschef Klaus Lund.

GENANSØGNING: filen `Shahram_Ajloo_ABB_ProduktchefMaksimalafbrydere.docx` (04.11.2026, aldrig
indsendt, aldrig registreret i STILREGISTER) dækker samme requisition. Intet genbruges derfra:
ny åbning, nyt register, ny struktur, ny kravfil og ny matrix. Den gamle fil røres ikke.

Stil dette byg (style_guard.py mod #457 Quantum Machines, 3/3):
  register  "Valget før salget" (valget træffes hos rådgiveren og tavlebyggeren, længe før ordren)
  åbning    DH (en maksimalafbryder vælges ikke ved disken, men i et tavlerum, af en der skal
            kunne forsvare selektiviteten om fem år)
  struktur  "Kataloget, kunden, kanalen, kvartalet"

Brugerbekræftelser 29.11.2026 (ét samlet spørgsmål):
  maksimalafbrydere selv valgt/dimensioneret/indstillet .... JA -> skrives som praksis, ingen
                                                                arbejdsgiver eller projekt opdigtet
  kommunikation fra afbrydere/beskyttelsesrelæer ........... JA -> skrives som praksis
  kunde- og grossistdialog med ansvar for tilbud og valg .... JA -> skrives som praksis

IKKE påstået: formel produktchef- eller produktmarketingrolle, global produktportefølje,
ABB's interne systemer, ABB Ability-erfaring, specifikke Tmax/Emax-projekter, Ekip-moduler
i drift hos kunden.
"""

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_ABB_ProduktchefMaksimalafbrydere_v2.docx")
KRAV = os.path.join(ROOT, "jd", "ABB_ProduktchefMaksimalafbrydere_v2_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "ABB_ProduktchefMaksimalafbrydere_v2_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "ABB_ProduktchefMaksimalafbrydere_v2_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv"
BANNER_LETTER = "Produktchef, maksimalafbrydere · ABB, Ballerup"
BANNER_RESUME = "El-teknisk produktansvar, tavler og kommercielt ansvar i dansk el-branche"

KRAV_LINES = [
    "El-teknisk uddannelse, eksempelvis som el-installatør, maskinmester, stærkstrømstekniker, el-ingeniør eller tilsvarende.",
    "Erfaring med el-materiel og et godt kendskab til den danske el-branche og dens kunder.",
    "Evne til at analysere tekniske problemstillinger og omsætte dem til konkrete anbefalinger og løsninger.",
    "Forståelse for kundebehov og den kommercielle proces omkring tekniske produkter.",
    "Kendskab til maksimalafbrydere, kommunikationsløsninger eller beslægtede lavspændingsprodukter er en fordel, men ikke et krav.",
    "Evne til at formidle teknisk viden klart til både kolleger, kunder og samarbejdspartnere.",
    "Gode engelskkundskaber i skrift og tale. Dansk er en fordel i dialogen med det danske marked.",
    "Have produktansvar for dit område og omsætte den globale produktstrategi til det danske marked.",
    "Understøtte salgsteamet med produktviden, teknisk rådgivning, produktvalg og input til tilbud.",
    "Rådgive kunder og samarbejdspartnere om produkter og løsninger, så tekniske behov omsættes til relevante valg.",
    "Følge markedet, kundernes behov og konkurrenternes løsninger og bruge denne viden i produkt- og markedsplanlægningen.",
    "Planlægge og gennemføre produktmarkedsføring i samarbejde med salg og relevante produktorganisationer.",
    "Udarbejde og formidle produktmateriale, værdibudskaber og positionering, der understøtter salgsarbejdet.",
    "Dele produktviden og gennemføre teknisk og kommerciel træning for kolleger i salgsorganisationen.",
    "Samarbejde med ordre- og logistikteams om produktrelaterede spørgsmål, leverancer og kundebehov.",
]

KULTUR_PHRASES = [
    "omsætte teknisk produktviden og markedsindsigt til løsninger",
    "gøre det lettere for kunderne at vælge den rette elektriske løsning",
    "rigtig god trivsel",
    "samarbejde og holdånd er centrale elementer",
    "investerer løbende og kontinuerligt i uddannelse og udvikling",
    "omsorg, mod, nysgerrighed og samarbejde",
    "en mere bæredygtig fremtid med effektivt brug af ressourcer",
    "muligheden for hjemmearbejde nogle dage om ugen",
]

WORDS_LIST = [
    "produktchef", "produktansvar", "maksimalafbrydere", "kompakte effektbrydere", "luftafbrydere",
    "lavspænding", "lavspændingsprodukter", "el-materiel", "el-branche", "el-teknisk",
    "elautoriseret maskinmester", "maskinmester", "stærkstrøm", "el-ingeniør",
    "produktstrategi", "produktvalg", "teknisk rådgivning", "tilbud", "kalkule", "kunder",
    "salg", "salgsteam", "produktmarkedsføring", "positionering", "værdibudskaber",
    "produktmateriale", "træning", "ordre", "logistik", "konkurrenter", "marked",
"kommunikationsløsninger", "selektivitet", "IEC 60947-2",
    "Tmax", "Emax", "Ekip", "Modbus", "EtherNet/IP", "IEC 61850", "Profibus", "Profinet",
    "tavler", "tavlebyggere", "grossister", "installatør", "rådgiver", "Lemvigh-Müller", "Solar",
    "SAP", "KPI", "win/loss", "battlecards", "A3", "PDCA", "RACI", "interessentkort",
    "engelsk", "dansk", "AI", "Claude", "NPV", "business case", "Ballerup",
]

ROWS = [
    ("El-teknisk uddannelse, eksempelvis som el-installatør, maskinmester, stærkstrømstekniker, el-ingeniør eller tilsvarende.",
     "Elautoriseret maskinmester (LV/MV/HV) fra Sikkerhedsstyrelsen, maj 2023, oven på B.Tech (EQF6) i teknologiledelse og maskinteknik, 2017 til 2022, og EQF6 i el- og maskinteknisk design, 2000 til 2003. Formelt er det maskinmestervejen og ikke elinstallatørvejen, og det skrives sådan. Dokumenteret."),

    ("Erfaring med el-materiel og et godt kendskab til den danske el-branche og dens kunder.",
     "Siden 2003 i den danske el-branche og i stærkstrøm: tavler, styring, UPS, PDS, ABA/ABV, nød- og panikbelysning og maksimalafbrydere i installationer for erhvervskunder, entreprenører, grossister og forsyningsselskaber. Kunderne har været rådgivere, installatører, tavlebyggere og industri, og materialet er købt hos de samme grossister, som ABB sælger gennem. Dokumenteret."),

    ("Evne til at analysere tekniske problemstillinger og omsætte dem til konkrete anbefalinger og løsninger.",
     "Fejlfinding og beslutningsgrundlag er den daglige metode: selektivitet og indstilling af beskyttelse vurderet mod anlægget, A3 og 5 x hvorfor ved gentagne fejl, og en skriftlig anbefaling med alternativer og konsekvens før valget. På 37 CAPEX-projekter hos Novo Nordisk var anbefalingen det dokument, der blev godkendt eller forkastet, og på 11 anlægsprojekter hos Ventek-Air var den grundlaget for tilbuddet. Dokumenteret."),

    ("Forståelse for kundebehov og den kommercielle proces omkring tekniske produkter.",
     "Kommercielt ansvar med fuldt P&L: tilbud, kalkule, prissætning, dækningsgrad, akkord og opmåling, fem elektrikere og tre lærlinge. Kundebehovet blev afdækket i samtalen på pladsen og omsat til en kalkule, der holdt, og en ændring blev reguleret skriftligt, før arbejdet fortsatte. 11 samtidige anlægsprojekter hos Ventek-Air og 37 CAPEX-projekter hos Novo Nordisk gik gennem samme proces, og kalkulen var godkendt før arbejdet startede. Dokumenteret."),

    ("Kendskab til maksimalafbrydere, kommunikationsløsninger eller beslægtede lavspændingsprodukter er en fordel, men ikke et krav.",
     "Bekræftet af kandidaten 29.11.2026: maksimalafbrydere i lavspænding er valgt, dimensioneret og indstillet i praksis, og kommunikation fra afbrydere og beskyttelsesrelæer er arbejdet med i praksis, herunder Modbus, Profibus, Profinet, EtherNet/IP og IEC 61850-niveauet i anlæg med PLC og SCADA. Det er gjort i tavler og anlæg i dansk el-branche, uden at der er oplyst et projektnavn eller en arbejdsgiver til netop den opgave. Konkret ABB-produktkendskab (Tmax XT, Emax 2 og Ekip-moduler) er læst som produktstof og ikke projekterfaring. Dokumenteret som praksis."),

    ("Evne til at formidle teknisk viden klart til både kolleger, kunder og samarbejdspartnere.",
     "Formidling er en fast del af stillingerne: oplæring af lærlinge og kolleger, teknisk rådgivning til kunden i tilbudsfasen, dokumentation der kunne læses af driften uden at ringe, og mødeledelse med 25 specialister på tværs af engineering, indkøb og anlæg hos Novo Nordisk. Skriftligt på dansk og engelsk, og med samme besked til alle i rummet, så beslutningen ikke blev refereret forskelligt bagefter. Dokumenteret."),

    ("Gode engelskkundskaber i skrift og tale. Dansk er en fordel i dialogen med det danske marked.",
     "Dansk er modersmål, skriftligt og mundtligt. Engelsk er arbejdssproget i internationale projekter siden 2017: rapporter, beslutningsoplæg og teknisk dokumentation skrevet på engelsk, og møder med leverandører og samarbejdspartnere uden for Danmark. I en rolle hvor den globale produktstrategi kommer på engelsk og skal formidles på dansk, er det den daglige veksel, ikke en ekstra kompetence. Dokumenteret."),

    ("Have produktansvar for dit område og omsætte den globale produktstrategi til det danske marked.",
     "Produktansvar er dokumenteret hos ARJ Engineering, hvor jeg havde ansvar for en produktionslinje med elmotorer, pumper og dykpumper gennem livscyklus: roadmap, business case, udvikling, lancering, pris og margin. Det var produktansvar i en mellemstor virksomhed, ikke i en global organisation med 110.000 medarbejdere, og de første måneder her vil handle om at lære den globale strategi og omsætte den til danske krav og kundevaner. Delvist dokumenteret."),

    ("Understøtte salgsteamet med produktviden, teknisk rådgivning, produktvalg og input til tilbud.",
     "Tilbudsarbejdet er dokumenteret fra ELOHVAC og Ventek-Air: beregning, materialevalg, pris og leveringstid sat sammen til et tilbud, der kunne stå ved kunden, og produktvalg foretaget med sælger og kunde i samme rum. 11 samtidige anlægsprojekter gik gennem den proces, og kalkulen blev godkendt før arbejdet startede. Forskellen her er, at salgsteamet er kolleger og ikke kunden, og at materialet skal kunne bruges af andre uden forklaring. Delvist dokumenteret."),

    ("Rådgive kunder og samarbejdspartnere om produkter og løsninger, så tekniske behov omsættes til relevante valg.",
     "Rådgivning med ansvar er dokumenteret: kunde- og grossistdialog om produktvalg, tilbud og tekniske alternativer i forbindelse med tavle- og installationsarbejde, og beslutningen fulgt til levering. Rådgivningen blev givet af den, der også skulle stå ved resultatet, og det er den samme position en produktchef har over for rådgiveren og tavlebyggeren. Dokumenteret."),

    ("Følge markedet, kundernes behov og konkurrenternes løsninger og bruge denne viden i produkt- og markedsplanlægningen.",
     "Markedsbilledet er fulgt gennem arbejdet i branchen og gennem leverandør- og grossistkontakt: hvad der bliver valgt, hvad der bliver klaget over, og hvad der bliver skiftet ud. Som metode er der konkurrentsammenligning på pris, lagerstatus og funktion i tilbudsfasen, og beslutningsgrundlaget blev skrevet ned, så næste sag kunne bruge det. Konkurrentkort og win/loss-arbejde som fast dokument er nyt. Delvist dokumenteret."),

    ("Planlægge og gennemføre produktmarkedsføring i samarbejde med salg og relevante produktorganisationer.",
     "Gap på formel produktmarkedsføring. Dokumenteret er noget tættere på kanal og ansigt: etablering af serviceaftaler og kundekontakt i eget selskab, udarbejdelse af tilbudsmateriale og teknisk dokumentation, og oplæring af kolleger i, hvordan produktet bliver beskrevet korrekt over for kunden. Det er de byggesten, en produktmarkedsføring består af, men de er ikke blevet styret efter en plan med målgruppe, kanal og måltal. En kampagne med budget, målgruppe og måltal er ikke lavet før, og et lanceringsforløb for en global serie er nyt for mig. Det, der er prøvet, er den del, der kommer før kampagnen: at finde ud af, hvad kunden faktisk spørger om, og hvad der får dem til at vælge det ene produkt frem for det andet."),

    ("Udarbejde og formidle produktmateriale, værdibudskaber og positionering, der understøtter salgsarbejdet.",
     "Dokumenteret på den tekniske side: tilbudsbilag, tekniske beskrivelser, afleveringsdokumentation og beslutningsoplæg til ledelse og bygherre, skrevet så modtageren kunne handle på det uden at spørge igen. Værdibudskaber med en kommerciel vinkel og en positionering for et produkt i en global portefølje er den nye del. Delvist dokumenteret."),

    ("Dele produktviden og gennemføre teknisk og kommerciel træning for kolleger i salgsorganisationen.",
     "Træning er dokumenteret: oplæring af tre lærlinge og fem elektrikere, introduktion af nye kolleger i tavler, styringer og dokumentationskrav, og formidling af metoder til teknikere hos ARJ og hos Novo Nordisk, hvor A3 og 5 x hvorfor blev gennemført sammen med dem, der skulle bruge metoden. Et fast træningsmodul for en salgsorganisation er nyt, og det er et af de tre dokumenter, jeg vil levere i det første kvartal. Delvist dokumenteret."),

    ("Samarbejde med ordre- og logistikteams om produktrelaterede spørgsmål, leverancer og kundebehov.",
     "Vare- og leverancestyring er dokumenteret fra ELOHVAC og Ventek-Air: materialevalg, ordrer, leveringstider, reservedelsflow og lagerstyring, og hos Biofos daglig styring af reservedele og el-materiel i 24/7-drift med højspændingstavler, hvor en manglende komponent stoppede et anlæg. Et leveranceproblem blev løst, før kunden hørte om det, og alternativet blev godkendt teknisk, inden det blev sendt. Dokumenteret."),
]


def write_inputs():
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Krav fra ABB · Produktchef, maksimalafbrydere, JR00052245, ordret fra opslaget\n")
        for line in KRAV_LINES:
            fh.write(line + "\n")
    with open(KULTUR, "w", encoding="utf-8") as fh:
        fh.write("# Arbejdsgiverens egne udtryk fra opslaget (dansk, ordret). Skal stå ordret i dokumentet.\n")
        for line in KULTUR_PHRASES:
            fh.write(line + "\n")
    with open(WORDS, "w", encoding="utf-8") as fh:
        fh.write("\n".join(WORDS_LIST) + "\n")


def build(path):
    m = MasterDoc(TEMPLATE, lang="da-DK")
    m.header_banner(NAME, BANNER_LETTER, CONTACT_LETTER)
    m.meta("30. november 2026", after=0)
    m.meta("ABB A/S · Electrification · Ballerup · Afdelingschef Klaus Lund · JR00052245", after=6)
    m.para("Til Klaus Lund,", after=6, line=216)

    def lp(text, after=22):
        return m.para(text, after=after, line=196)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=22, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ brev
    lp("En maksimalafbryder bliver sjældent valgt ved skrivebordet hos den, der køber den. Den bliver valgt i et tavlerum, "
       "af en rådgiver og en tavlebygger, der skal kunne forsvare selektiviteten og indstillingen om fem år, når anlægget er "
       "udvidet uden at nogen spørger dem først. Produktchefen gør det valg let, og evnen til at omsætte teknisk produktviden og "
       "markedsindsigt til løsninger er præcis det, rollen skal levere: at gøre det lettere for kunderne at vælge den rette "
       "elektriske løsning, når valget bliver taget af en anden end den, der køber.")

    lp("Jeg har stået på den anden side af den beslutning i over tyve år. Tavler med maksimalafbrydere, beskyttelse og indstilling, "
       "el-materiel købt hos danske grossister, og installationer leveret til erhvervskunder, entreprenører og industri. Jeg har "
       "selv valgt, dimensioneret og indstillet maksimalafbrydere, arbejdet med kommunikation fra afbrydere og relæer på Modbus, "
       "Profibus, Profinet, EtherNet/IP og IEC 61850-niveau i anlæg med PLC og SCADA, og siddet med både kunden og grossisten, når "
       "valget skulle træffes og tilbuddet skulle holde.")

    sub("Kataloget, kunden, kanalen, kvartalet")
    lp("Jeg ville arbejde i fire rækkefølger. Kataloget først: hvad vi sælger, hvad et valg koster, og hvornår to produkter ser ens "
       "ud på papiret og ikke er det. Kunden derefter: rådgiveren, tavlebyggeren og installatøren, som hver især skal bruge noget "
       "forskelligt for at vælge rigtigt. Kanalen: hvordan en beslutning, der er taget hos rådgiveren, stadig er den rigtige, når den "
       "når ordren hos grossisten. Og kvartalet: hvad der blev lettere at vælge, målt og ikke fortalt.")

    lp("Kataloget er en produktbog, ikke en folder. Pr. serie en valgmatrix med anvendelse, mærkestrøm, brydeevne Icu og Ics, "
       "selektivitet, kommunikation og tilbehør, så sælgeren kan stille tre spørgsmål og lande på det rigtige produkt. Tmax XT og "
       "Emax 2 med Ekip-moduler og kommunikationsmulighederne er læst som produktstof, ikke som projekterfaring, og jeg skriver "
       "forskellen. Kompakte effektbrydere og luftafbrydere er to forskellige valg i et lavspændingsanlæg, og kataloget skal "
       "sige hvornår det ene slår det andet, med IEC 60947-2 som ramme og Icu og Ics som de tal, rådgiveren spørger til. Bogen bliver brugbar, når den svarer på det spørgsmål, kunden stiller i tilbudsfasen, ikke når den har flest sider.")

    lp("Kunden er ikke én person. Rådgiveren specificerer, tavlebyggeren realiserer, installatøren monterer, og grossisten skal "
       "kunne skaffe det samme i næste uge. Derfor fem kundeinterviews om måneden er for lidt til at kalde det en proces; det er "
       "seks spørgsmål til de rigtige mennesker og et mønster i svarene, der bliver til en landingsside, et træningsmodul og en "
       "prioritering af porteføljen. Samarbejde og holdånd er centrale elementer hos jer, og i den her rolle betyder det, at salg, "
       "ordre og produktorganisation kender det samme svar på det samme spørgsmål.")

    lp("Kanalen er, hvor produktchefen oftest bliver sluppet. Et teknisk rigtigt valg, der ikke kan skaffes hos grossisten i den "
       "efterspurgte variant, bliver til et nej i sidste led og en undskyldning hos kunden. Jeg har købt el-materiel gennem de samme "
       "grossister som Lemvigh-Müller og Solar, der fører ABB's lavspændingsprodukter, og jeg kender forskellen på et produkt, der "
       "står på lager, og et produkt, der kun findes i kataloget. Win/loss-log på tilbuddene og en fast status med ordre og logistik ville være mit første værktøj her.")

    lp("Kvartalet handler om at gøre valget lettere at måle. Tilvalgsgrad på tilbuddene, hvor ofte det anbefalede produkt blev valgt, "
       "og hvor mange sager der går videre til teknisk support, er KPI'er, der kan læses i et regneark uden en definition. Jeg har "
       "arbejdet med P&L, kalkule og dækningsgrad, og jeg ved hvad det koster at sælge den forkerte variant på rabat.")

    sub("Det, jeg ikke har gjort før")
    lp("Jeg har ikke haft en formel produktchef- eller produktmarketingrolle, og jeg har ikke ejet en global produktportefølje. Det "
       "står i matrixen, og det skal stå her. Det, jeg kommer med, er den anden halvdel: tyve år i dansk el-branche, tavler og "
       "beskyttelse i praksis, fuldt P&L-ansvar med tilbud og prissætning, kunde- og grossistdialog, oplæring af kolleger og "
       "lærlinge, og 37 CAPEX-projekter med 25 specialister hos Novo Nordisk, hvor anbefalingen var det dokument, der blev godkendt "
       "eller forkastet.")

    lp("Den globale strategi skal oversættes, ikke opfindes. De første halvfems dage vil jeg bruge på at lære den af produktorganisationen, "
       "lære kunderne at kende i deres eget miljø, og levere tre ting, der kan bruges: produktbogen med valgmatrix, konkurrentkortet "
       "og et træningsmodul for salg. Rigtig god trivsel og en organisation, der investerer løbende og kontinuerligt i uddannelse og "
       "udvikling, er ikke et plus for mig, det er forudsætningen for at kunne levere det første år.")

    lp("ABB's fire værdier, omsorg, mod, nysgerrighed og samarbejde, rammer den måde, jeg har arbejdet på: omsorg for kunden og for "
       "dem, der skal montere det, mod til at sige at den billige variant ikke er den rigtige, nysgerrighed nok til at læse "
       "produktstoffet før mødet, og samarbejde med salg og ordre i stedet for at sende en mail. Muligheden for hjemmearbejde nogle dage om ugen passer fint med den måde at arbejde "
       "på: tæt på kunden i tavlerummet, og koncentreret om materialet de dage, hvor der ikke er nogen at spørge.")

    lp("Maksimalafbrydere er ikke et nyt emne for mig, de er et produkt, jeg hidtil har valgt som kunde. At få ansvaret for, at "
       "andre vælger dem rigtigt, er en mere interessant opgave, end jeg havde forventet at finde i et dansk produktchefopslag. En "
       "mere bæredygtig fremtid med effektivt brug af ressourcer begynder med, at anlægget ikke er dimensioneret forkert.")

    lp("Jeg kommer gerne forbi Ballerup og gennemgår, hvordan jeg vil bygge produktbogen og konkurrentkortet de første uger.", after=16)
    lp("Med venlig hilsen", after=4)
    lp("Shahram Ajloo", after=4)

    # ------------------------------------------------------------------ CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFIL")
    m.para("Maskinmester med elautorisation (LV/MV/HV) og mere end tyve år i dansk el-branche og i stærkstrøm: tavler med maksimalafbrydere, "
           "beskyttelse og indstilling, el-materiel gennem grossister, og installationer leveret til erhvervskunder, entreprenører "
           "og industri. Fuldt P&L-ansvar med tilbud, kalkule og prissætning, og kunde- og grossistdialog om produktvalg. "
           "37 CAPEX-projekter med 25 specialister under GMP/FDA/EMA og nul kritiske afvigelser ved aflevering. Formel "
           "produktchefrolle og global portefølje er det, jeg ikke har haft endnu.", after=24)

    m.section("OPGAVER OG LØSNINGER")
    priorities = [
        ("Produktviden, der kan bruges i en tilbudsfase",
         "En valgmatrix pr. serie med anvendelse, mærkestrøm, Icu og Ics, selektivitet, kommunikation og tilbehør. Tre spørgsmål "
         "skal føre til det rigtige produkt, også når den, der spørger, ikke er den, der har læst kataloget."),
        ("Maksimalafbrydere og beskyttelse i praksis",
         "Valg, dimensionering og indstilling af maksimalafbrydere, selektivitet mellem niveauer og beskyttelse af tavler og "
         "installationer, dokumenteret gennem arbejde i dansk el-branche. Kommunikation fra afbrydere og beskyttelsesrelæer på "
         "Modbus, Profibus, Profinet, EtherNet/IP og IEC 61850-niveau."),
        ("Kundebehov omsat til et valg",
         "Rådgiveren specificerer, tavlebyggeren realiserer, installatøren monterer, grossisten skaffer. Kundebehovet er forskelligt "
         "i hvert led, og rådgivningen skal være konkret i det led, den bliver givet."),
        ("Kommerciel proces med ansvar",
         "Tilbud, kalkule, prissætning, dækningsgrad og ændringsregulering med fuldt P&L-ansvar, fem elektrikere og tre lærlinge. "
         "En anbefaling uden pris og leveringstid er ikke en anbefaling endnu."),
        ("Marked og konkurrenter",
         "Konkurrentsammenligning på pris, funktion og leveringsevne i tilbudsfasen, og beslutningsgrundlaget skrevet ned, så næste "
         "sag kunne bruge det. Konkurrentkort (battlecards) og win/loss-log som faste dokumenter er den næste disciplin."),
        ("Formidling og træning",
         "Oplæring af lærlinge, elektrikere og teknikere, tekniske beskrivelser og beslutningsoplæg skrevet så modtageren kan handle "
         "uden at spørge igen, og A3 og 5 x hvorfor gennemført sammen med dem, der skulle bruge metoden."),
        ("Ordre, logistik og leveringsevne",
         "Ordre, leveringstider og reservedelsflow styret i dagligdriften, i 24/7-drift hos Biofos og i entreprise hos ELOHVAC og "
         "Ventek-Air. Et leveranceproblem blev løst, før kunden hørte om det."),
        ("Produktansvar gennem livscyklus",
         "Roadmap, business case, udvikling, lancering, pris og margin for en produktionslinje med elmotorer, pumper og dykpumper "
         "hos ARJ Engineering. Produktansvar i en mellemstor virksomhed, ikke i en global organisation."),
    ]
    for label, body in priorities:
        m.bullet(label, body, after=6, line=196)

    m.section("ERFARING")
    jobs = [
        ("CTO for AI-afdelingen og elautoriseret maskinmester, ansvarlig for el-teknik og ventilation",
         "Data Power Consultant ApS · København · 2024 til nu",
         [("", "Tekniske og industrielle applikationer fra kravafdækning til overdragelse: arkitektur, datamodel, integration, "
              "idriftsættelse og dokumentation, så kundens egen organisation kunne overtage."),
          ("", "Design af tekniske anlæg og industrielle komponenter: beregning, dimensionering og designvarianter, frigivet efter "
              "faglig kontrol. AI-assisterede arbejdsgange med samme kontrol før frigivelse."),
          ("", "Afdeling på 4 til 10 personer, matrixledelse på tværs af to organisationer på én samlet plan, fuldt P&L og fem "
              "elektrikere plus tre lærlinge.")]),
        ("Ejer og teknisk direktør, elautoriseret maskinmester",
         "ELOHVAC ApS · København · maj 2023 til november 2026 (virksomheden lukket)",
         [("", "Tavler, styring og el-materiel til el-, ventilations- og klimaanlæg, valgt og købt hos danske grossister, bygget "
              "efter tegning og afleveret med dokumentation, driften kunne bruge."),
          ("", "Tilbud, kalkule, tidsplan, materialestyring, underentreprenører og kvalitetssikring med fuldt P&L. AI-værktøjer til "
              "tilbudsberegning, tidsplaner og kvalitetstjeklister gav over 40 procent gevinst.")]),
        ("Senior idriftsættelsesingeniør og projektleder, elsystem",
         "Novo Nordisk A/S · Kalundborg og Bagsværd · november 2022 til juli 2024",
         [("", "37 samtidige anlægs- og CAPEX-projekter, 2 til 10 mio. kr. pr. stk.: scope, designmål, tidsplan, økonomi og risiko "
              "på tværs af engineering, indkøb og anlæg."),
          ("", "Tværfaglig ledelse af 25 specialister. FAT/SAT og IQ/OQ/PQ under GMP/FDA/EMA med nul kritiske afvigelser ved aflevering."),
          ("", "Tavler og styring, UPS, nød- og panikbelysning, ABA/ABV og PDS. 40 procent lavere energiomkostning gennem et "
              "PDCA-program, rapporteret i SAP ERP.")]),
        ("Projekt- og værkstedsleder",
         "Ventek-Air · København · januar 2022 til november 2022",
         [("", "11 samtidige anlægsprojekter, 2 til 10 mio. kr. pr. stk., fra specifikation til formel aflevering med et 14-mands team."),
          ("", "Udbud, tilbud, underentreprenører, aftalegrundlag, sikkerhedsdokumentation og afleveringspakken, der lukkede hvert projekt.")]),
        ("Vedligeholdelses- og driftsleder, værkstedstekniker",
         "Biofos (Lynetten) · København · august 2017 til januar 2022",
         [("", "Kritisk el- og mekanisk drift i skiftehold døgnet rundt: pumper, HVAC, højspændingstavler og SCADA. 5S, Standard Work "
              "og PDCA på værksted og lager. LOTO, APV og nærved-hændelser.")]),
        ("Elektromekaniker og produktionsteamleder",
         "ARJ Engineering · Teheran · december 2003 til marts 2010",
         [("", "Tolv mekanikere og teknikere i maskinværksted: vagtplanlægning, materialestyring og målopfølgning. Bearbejdning, "
              "tilpasning og reparation af industrielle el- og mekaniske anlæg."),
          ("", "Produktansvar for en produktionslinje med elmotorer, pumper og dykpumper gennem livscyklus: roadmap, business case, "
              "udvikling, lancering, pris og margin.")]),
    ]
    for title, meta, bullets in jobs:
        m.job(title, meta)
        for label, body in bullets:
            m.bullet(label, body, after=4, line=196)

    m.section("UDDANNELSE OG CERTIFICERINGER")
    m.edu("B.Tech (EQF6), teknologiledelse og maskinteknik",
          "Copenhagen School of Marine Engineering & Technology Management · 2017 til 2022")
    m.edu("El- og maskinteknisk design, EQF6", "Tehran Technical University · 2000 til 2003")
    m.edu("Elautoriseret maskinmester (LV/MV/HV)", "Sikkerhedsstyrelsen · maj 2023")
    m.edu("Køleteknik og klimaanlæg (AMU)", "Mercantec · 2021")
    m.edu("PRINCE2, certificeret", "AXELOS / PeopleCert")
    m.para("Lean og Six Sigma anvendt i praksis, ikke certificeret: DMAIC, 5S, PDCA, VSM, A3, Kaizen, SMED, TPM, 5 x hvorfor, "
           "Ishikawa og FMEA.", after=16)

    m.section("KOMPETENCER")
    m.models_table("Værktøjer og metoder", ("Område", "Værktøjer og metoder"), [
        ("El-teknisk",
         "Elautoriseret maskinmester LV/MV/HV, tavler, maksimalafbrydere, selektivitet og indstilling, UPS, nød- og panikbelysning, "
         "PDS, ABA/ABV, CTS/BMS"),
        ("Kommunikation i anlæg",
         "Modbus, Profibus, Profinet, EtherNet/IP og IEC 61850-niveau fra afbrydere og beskyttelsesrelæer; PLC, SCADA og CTS/BMS"),
        ("Produkt og marked",
         "Produktansvar gennem livscyklus, produktvalg og valgmatrix, tilbud og kalkule, prissætning og dækningsgrad, grossist- og "
         "rådgiverdialog"),
        ("Styring og kvalitet",
         "PRINCE2, A3, 5 x hvorfor, Ishikawa, FMEA, PDCA, 5S, Standard Work, RACI og interessentkort; GMP/FDA/EMA, ISO 9001"),
        ("Data og AI",
         "SAP ERP, Excel og Power Query, Power BI, Python, Claude Code og Claude API, business case med NPV og følsomhed"),
    ], widths=(3000, 7546), compact=True)
    m.para("Dansk modersmål, engelsk professionelt som arbejdssprog siden 2017, persisk modersmål. Kørekort B, manuelt gear. "
           "Måløv til Ballerup er ti minutters kørsel.", after=20)

    # ------------------------------------------------------------ kravmatrix
    m.section("KRAVMATRIX")
    m.models_table("Kravene i opslaget, og dokumentationen bag hvert enkelt",
                   ("Krav", "Dokumentation"), ROWS, widths=(3400, 7146), compact=True)

    m.section("DE FØRSTE 90 DAGE")
    m.models_table("Hvad der ligger på bordet, og hvornår",
                   ("Hvornår", "Leverance"), [
        ("Dag 30",
         "Produktbogen med valgmatrix for de serier, der sælges mest i Danmark: anvendelse, mærkestrøm, Icu og Ics, "
         "selektivitet, kommunikation og tilbehør. Konkurrentkortet på de tre vigtigste alternativer, med de spørgsmål hvor "
         "kunden ender med at vælge os, og de hvor vi taber."),
        ("Dag 60",
         "Fem kundeinterviews gennemført hos rådgiver og tavlebygger, omsat til en prioriteret liste over produkter og "
         "materialer, der mangler. Win/loss-log oprettet på de seneste tilbud, med den grund kunden faktisk oplyste. "
         "Prissætningsnotat med dækningsgrad pr. serie, så rabatten bliver en beslutning og ikke en vane."),
        ("Dag 90",
         "Træningsmodul for salgsteamet i de to vigtigste serier, gennemført og justeret efter tilbagemeldingen. En produkt- og "
         "markedsplan for det kommende halvår skrevet sammen med salg og produktorganisationen, med måltal for tilvalgsgrad, "
         "hit rate og antal support-sager. Et oplæg til ledelsen om, hvad der skal til for at vinde det næste segment."),
    ], widths=(1600, 8937), compact=True)

    m.save(path, title="Produktchef, maksimalafbrydere - ABB (JR00052245)",
           subject="Ansøgning Produktchef, maksimalafbrydere, ABB Ballerup")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print(OUT)
