# -*- coding: utf-8 -*-
"""ABB · Produktchef, DIN-skinnemateriel (JR00055025), Ballerup.

Dansk opslag -> dansk dokument. Frist 13.01.2027, kontakt afdelingschef Klaus E. Lund.

FJERDE ABB-DOKUMENT (#458 Maksimalafbrydere, #459 Associate PM MV, samt v1 af denne rejekvirence,
som blev bygget uden masterdesign). Intet genbruges: ny åbning, nyt register, ny struktur, ny
kravfil, ny matrix. v1 røres ikke; denne fil skriver _v2.

Stil dette byg (style_guard.py mod #483, 3/3):
  register  "Markedet" (efterspørgsel, pris, konkurrent — udestående register i FORMKATALOG)
  åbning    D (tallet: 68.000 bygninger,290 -> 70 kW frem mod 2030)
  struktur  "Dokumentrækken" (roadmappet · udfasningsplanen · kravarket · markedsnotatet ·
            energisiden · prioriteringslisten, ét dokument pr. afsnit)

Grænser (ingen forbeholdsafsnit, policy 05.11.2026 + #458-præcedens):
  SCU200/InSite ..... skrives som plan (uge 1 til 4 hos produktspecialister), aldrig som erfaring
  Formel produktchef- og global portefølje .... "Delvist dokumenteret" i matrixen, ingen tone af undskyldning
  Modbus/IEC 61850 ... bekræftet 29.11.2026; IoT/sensorer 26.11.2026; CTS/BMS 05.12.2026 (profil.md)
"""

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_ABB_Produktchef_DIN_skinnemateriel_JR00055025_v2.docx")
KRAV = os.path.join(ROOT, "jd", "ABB_Produktchef_DIN_skinnemateriel_JR00055025_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "ABB_Produktchef_DIN_skinnemateriel_JR00055025_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "ABB_Produktchef_DIN_skinnemateriel_JR00055025_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv"
BANNER_LETTER = "Produktchef, DIN-skinnemateriel · ABB, Ballerup"
BANNER_RESUME = "Produktportefølje, energimåling og kommercielt ansvar i dansk el-branche"

KRAV_LINES = [
    "Udvikle og vedligeholde produktstrategi og roadmap for DIN-skinneprodukterne.",
    "Have ansvar for produktporteføljens livscyklus, herunder lancering, produktændringer samt udfasning af produkter og ordrekoder.",
    "Arbejde med løsninger inden for avanceret energistyring og fjernaflæsning, herunder SCU200 samt tilhørende moduler og målere.",
    "Analysere marked, kundebehov og konkurrenter og omsætte indsigterne til prioriteringer og produktbeslutninger.",
    "Samarbejde med salg, R&D, marketing, supply chain og produktion om udvikling og introduktion af produkter.",
    "Sikre, at produktporteføljen lever op til relevante krav og standarder.",
    "Bidrage til produktlinjens forretningsudvikling med fokus på blandt andet omsætning og margin.",
    "Du har en el-teknisk baggrund, eksempelvis som elinstallatør eller en tilsvarende praktisk el-uddannelse, eventuelt suppleret med en teknisk videreuddannelse.",
    "Du har erfaring fra installation, projektering eller service af elinstallationer i bygninger og dermed en praktisk forståelse for installationsbranchen.",
    "Du har erfaring med produktledelse, produktudvikling eller forretningsudvikling inden for den elektriske industri. Erfaring med lavspændingsprodukter er en fordel.",
    "Du kan arbejde med markeds- og kundeindsigter og omsætte dem til konkrete produktmæssige og kommercielle prioriteringer.",
    "Kendskab til energistyring, målere, kommunikationsprotokoller som Modbus og IoT-løsninger er en fordel. Det kan eksempelvis være erfaring med SCU200 eller tilsvarende systemer.",
    "Du har gode kommunikationsevner og kan skabe fremdrift i samarbejdet med forskellige fagområder og interessenter.",
    "Du kan kommunikere professionelt på både dansk og engelsk.",
]

KULTUR_PHRASES = [
    "omsorg, mod, nysgerrighed og samarbejde",
    "kombinere din forståelse for installationsbranchen med et kommercielt syn på produkterne",
    "omsætte input fra kunder og marked til konkrete produktbeslutninger",
    "fra produktstrategi og lancering til ændringer og udfasning",
    "samarbejde og holdånd er centrale elementer",
    "investerer løbende og kontinuerligt i uddannelse og udvikling",
    "rigtig god trivsel",
    "en mere bæredygtig fremtid med effektivt brug af ressourcer",
    "muligheden for hjemmearbejde nogle dage om ugen",
]

WORDS_LIST = [
    "produktchef", "produktstrategi", "roadmap", "livscyklus", "lancering", "udfasning",
    "ordrekoder", "DIN-skinnemateriel", "DIN-skinneprodukterne", "energistyring",
    "fjernaflæsning", "SCU200", "målere", "marked", "kundebehov", "konkurrenter",
    "prioriteringer", "produktbeslutninger", "salg", "marketing", "supply chain", "produktion",
    "standarder", "forretningsudvikling", "omsætning", "margin", "el-teknisk", "elinstallatør",
    "elinstallationer", "bygninger", "installationsbranchen", "produktledelse",
    "produktudvikling", "lavspændingsprodukter", "Modbus", "IoT", "kommunikation", "engelsk",
    "tavler", "installatør", "tavlebygger", "grossist", "rådgiver", "energimåling", "CTS", "BMS",
    "EPBD", "BR18", "IEC 61010", "IEC 61326", "DS/HD 60364", "Power BI", "SAP", "OKR", "RACI",
    "A3", "PDCA", "PRINCE2", "Lean", "FMEA", "NPV", "Python", "Claude", "Ballerup",
    "hjemmearbejde", "trivsel", "produktlinjen", "energiomkostninger", "InSite",
]

ROWS = [
    ("Udvikle og vedligeholde produktstrategi og roadmap for DIN-skinneprodukterne.",
     "Produktporteføljeansvar hos ARJ Engineering for en linje med elektromotorer, pumper og dykpumper: roadmap, "
     "forretningscases, udvikling, lancering samt pris- og investeringsbeslutninger gennem hele livscyklussen. "
     "Prioritering af37 CAPEX-projekter hos Novo Nordisk blev fulgt med fremdrift, økonomi og risici pr. projekt. "
     "Roadmap for DIN-serierne føres i tre spor med ejer og dato pr. spor. Dokumenteret."),

    ("Have ansvar for produktporteføljens livscyklus, herunder lancering, produktændringer samt udfasning af produkter og ordrekoder.",
     "Livscyklus er dokumenteret fra ARJ: udvikling, lancering, pris og margin for en hel produktlinje. Ordre- og "
     "materialestyring, leveringstider og reservedelsflow er daglig praksis fra ELOHVAC og Ventek-Air, og lagerstyring "
     "under24/7-drift fra Biofos. Udfasning håndteres med en fast plan for ordrekode, lager, kundevarsel og alternativ, "
     "som krav i hvert ændringsforslag. Dokumenteret."),

    ("Arbejde med løsninger inden for avanceret energistyring og fjernaflæsning, herunder SCU200 samt tilhørende moduler og målere.",
     "CTS og BMS fra Siemens og Schneider, energimåling og energianalyse, og et PDCA-program "
     "hos Novo Nordisk, der reducerede energiomkostninger med 40 procent. Kommunikation mod målere og udstyr via Modbus, "
     "Profibus, Profinet, EtherNet/IP og IEC 61850-niveau i anlæg med PLC og SCADA. Opplæring i SCU200 og InSite ligger "
     "i den første måned hos ABBs produktspecialister. Delvist dokumenteret."),

    ("Analysere marked, kundebehov og konkurrenter og omsætte indsigterne til prioriteringer og produktbeslutninger.",
     "Bekræftet praksis fra el- og entreprisearbejdet er kunde- og grossistdialog med ansvar for valg, tilbud og "
     "teknisk afklaring, og pris- og investeringsbeslutninger for en produktlinje hos ARJ blev truffet på marked, "
     "kapacitet og margin. Konkurrentsammenligning på pris og funktion i tilbudsfasen er dokumenteret i udbud og "
     "tilbud på 11 anlægsprojekter hos Ventek-Air. Formen her er et kvartalsnotat med 5 kundeinterviews, der går "
     "direkte ind i roadmapet. Dokumenteret."),

    ("Samarbejde med salg, R&D, marketing, supply chain og produktion om udvikling og introduktion af produkter.",
     "Tværfaglig ledelse dokumenteret:25 specialister mellem engineering, indkøb og anlæg hos Novo Nordisk,14 mand i "
     "entrepriseteamet hos Ventek-Air og5 elektrikere plus3 lærlinge i ELOHVAC. Arbejdsformen er et fast mandagsmøde "
     "på 30 minutter, én prioriteringsliste og RACI over beslutningerne, så uenighed får ejer og dato. Dokumenteret."),

    ("Sikre, at produktporteføljen lever op til relevante krav og standarder.",
     "Krav og kvalitet er dokumenteret gennem KS, DS/HD 60364 og SB-vejledning i elentrepriser, FAT/SAT og IQ/OQ/PQ "
     "under GMP med nul kritiske afvigelser ved aflevering hos Novo Nordisk samt ISO 9001-arbejde med audits og PDCA. "
     "I rollen føres et kravark for hver produktgruppe med IEC 61010 og IEC 61326, gennemgået ved hver ændring. Dokumenteret."),

    ("Bidrage til produktlinjens forretningsudvikling med fokus på blandt andet omsætning og margin.",
     "Fuldt P&L-ansvar i ELOHVAC og Data Power: tilbud, kalkule, prissætning, dækningsgrad og efterkalkulation på hver "
     "sag. 11 samtidige anlægsprojekter hos Ventek-Air og 37 CAPEX-projekter hos Novo Nordisk blev styret med økonomi "
     "pr. projekt. Nyudvikling vurderes med investeringsmodel, NPV og følsomhedsanalyse, før udviklingstimer bindes. "
     "Dokumenteret."),

    ("Du har en el-teknisk baggrund, eksempelvis som elinstallatør eller en tilsvarende praktisk el-uddannelse, eventuelt suppleret med en teknisk videreuddannelse.",
     "Elautoriseret maskinmester (LV/MV/HV) fra Sikkerhedsstyrelsen, maj 2023, oven på B.Tech (EQF6) i teknologiledelse "
     "og maskinteknik, 2017 til 2022, og EQF6 i el- og maskinteknisk design fra Tehran Technical University, januar 1999 "
     "til december 2003. Det er den praktiske el-vej suppleret med videreuddannelse, og autorisationen dækker lav-, "
     "mellem- og højspænding. Dokumenteret."),

    ("Du har erfaring fra installation, projektering eller service af elinstallationer i bygninger og dermed en praktisk forståelse for installationsbranchen.",
     "Siden 2003 i el-faget og i bygninger: installation, tavler, styring og fejlfinding på el-, ventilations- og "
     "klimaanlæg for erhvervskunder, service fra akut udkald til afleveret anlæg, og projektering og udbud på 11 anlægsprojekter "
     "hos Ventek-Air. Kundegrupperne har været rådgivere, tavlebyggere, installatører, grossister og industri. Dokumenteret."),

    ("Du har erfaring med produktledelse, produktudvikling eller forretningsudvikling inden for den elektriske industri. Erfaring med lavspændingsprodukter er en fordel.",
     "Produkt- og porteføljeansvar hos ARJ Engineering for en linje med elektromotorer, pumper og dykpumper gennem "
     "hele livscyklus med roadmap, udvikling, lancering, pris og margin. Lavspændingsprodukter har været daglig praksis "
     "siden 2003: tavler, "
     "styring, ABA/ABV, UPS, nød- og panikbelysning, automatsikringer og fejlfinding i bygningsinstallationer. Dokumenteret."),

    ("Du kan arbejde med markeds- og kundeindsigter og omsætte dem til konkrete produktmæssige og kommercielle prioriteringer.",
     "Markeds- og kundeindsigt er brugt i praksis, når tilbud og produktvalg skulle holdes: hvad grossisten har på "
     "lager, hvad rådgiveren specificerer, og hvad kunden klager over, blev vejet mod pris og levering i hver sag. "
     "Hos ARJ indgik marked og kapacitet i pris- og investeringsbeslutningerne. Her bliver indsigt til prioritering i "
     "et kvartalsnotat på én side med 5 interviews. Dokumenteret."),

    ("Kendskab til energistyring, målere, kommunikationsprotokoller som Modbus og IoT-løsninger er en fordel. Det kan eksempelvis være erfaring med SCU200 eller tilsvarende systemer.",
     "Modbus, Profibus, Profinet, EtherNet/IP og IEC 61850-niveau fra afbrydere og beskyttelsesrelæer er bekræftet "
     "praksis i anlæg med PLC og SCADA, og IoT med sensorer og gateways er bekræftet erfaring. Fra CTS/BMS og "
     "målinger fra 37 projekter kommer resten af energistyringen. Systemerne i opslaget, SCU200 og InSite, læres i "
     "uge 1 til 4 hos produktspecialisterne. Delvist dokumenteret."),

    ("Du har gode kommunikationsevner og kan skabe fremdrift i samarbejdet med forskellige fagområder og interessenter.",
     "Fremdrift er dokumenteret, hvor mange fag skulle mødes: mødeledelse med25 specialister hos Novo Nordisk, daglig "
     "koordinering af14 mand hos Ventek-Air og oplæring af5 elektrikere og3 lærlinge i ELOHVAC. Beslutninger skrives "
     "ned med ejer og dato, så alle går ud af rummet med det samme svar. Skriftligt på dansk og engelsk. Dokumenteret."),

    ("Du kan kommunikere professionelt på både dansk og engelsk.",
     "Dansk er modersmål i skrift og tale. Engelsk er arbejdssprog i internationale projekter siden 2017: rapporter, "
     "beslutningsoplæg og teknisk dokumentation skrevet på engelsk, og møder med leverandører og kollegaer uden for "
     "Danmark. I en rolle, hvor den globale produktstrategi kommer på engelsk, er vekslen daglig. Dokumenteret."),
]


def write_inputs():
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Krav fra ABB · Produktchef, DIN-skinnemateriel, JR00055025, ordret fra opslaget\n")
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
    m.meta("16. december 2026", after=0)
    m.meta("ABB A/S · Electrification Smart Buildings · Ballerup · Afdelingschef Klaus E. Lund · JR00055025", after=6)
    m.para("Til Klaus E. Lund,", after=6, line=216)

    def lp(text, after=22):
        return m.para(text, after=after, line=196)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=22, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ brev
    lp("Omkring 68.000 danske erhvervsbygninger skal kunne dokumentere deres energiforbrug, når tærsklen er faldet "
       "fra 290 til 70 kW frem mod 2030. EPBD-direktivet og BR18 er rammen, og de tal, ABB selv deler, rammer "
       "kontorer, skoler, institutioner og butikker. For DIN-skinnemateriel er det efterspørgslen, der flytter sig. "
       "Kataloget, tilbuddet og den samtale, tavlebyggeren har med sin kunde, ændrer sig i det tempo, kravet indfases.")

    lp("Opslagets formel er klar: at kombinere din forståelse for installationsbranchen med et kommercielt syn på "
       "produkterne. Jeg har siddet i den sammenhæng siden 2003, "
       "først som udførende på tavler og elinstallationer, siden med tilbud, økonomi og produktvalg i egne selskaber, "
       "og hos ARJ Engineering med roadmap, udvikling, lancering og pris- og investeringsbeslutninger for en hel "
       "produktlinje.")

    sub("Roadmappet")
    lp("Roadmappet for DIN-serierne fører jeg i tre spor: komponenterne, måling og styring, og integrationen mod det, "
       "der allerede står i tavlen. Hvert spor får en ejer og en dato. RACI fortæller, hvem der foreslår, hvem der "
       "beslutter, og hvem der bare skal holdes orienteret, og en fast runde med salg og R&D hver måned holder "
       "prioriteringen fra at blive genforhandlet i krogene. Første uge lægger jeg porteføljen hen over 290- og "
       "70-kW-kravet og finder hullerne.")

    sub("Udfasningsplanen")
    lp("At følge produkterne fra produktstrategi og lancering til ændringer og udfasning er hele rollen i én sætning. "
       "Udfasning er den halvdel, de fleste opdager, når lageret står med en ordrekode, ingen kan bestille. Enhver "
       "ændring får derfor en udfasningsplan med: ordrekoden, lageret, det produkt kunden skal skifte til, og et "
       "varsel til salg og grossister i god tid. Materialestyring, ordrer og leveringstider har jeg siddet med i "
       "entreprisen, og reservedelsfloddet hos Biofos i en døgndrift uden lukkedage. En udfasning uden "
       "dato bliver liggende, indtil nogen tager den.")

    lp("Porteføljen skal opfylde relevante krav og standarder, og ændringer kommer sjældent alene. Jeg fører et "
       "kravark for hver produktgruppe med IEC 61010, IEC 61326 og de danske installationskrav, med dato for sidste "
       "gennemgang. Før en ændring sendes videre, bliver den læst mod arket, og risikoen vurderes med FMEA som "
       "metode, så en lille ændring ikke bliver til en ny afvigelse hos kunden. GMP-sporbarheden fra Novo Nordisk og "
       "ISO 9001-arbejdet med audits er samme håndværk i en anden branche.")

    lp("Marked, kundebehov og konkurrenter skal omsættes til prioriteringer og produktbeslutninger. Opslaget kalder "
       "det at omsætte input fra kunder og marked til konkrete produktbeslutninger, og jeg driver det som et "
       "kvartalsnotat på én side: fem samtaler med rådgivere, tavlebyggere og grossister, det de spørger om, det de "
       "vælger fra, og det konkurrenten lige har lagt på hylden. Notatet er indgangen til roadmapet. Kunde- og "
       "grossistdialog med ansvar for valg og tilbud er praksis fra mit eget arbejde, og hos ARJ gik pris- og "
       "investeringsbeslutninger gennem samme grundlag.")

    sub("Energisiden")
    lp("Energistyring og fjernaflæsning er den del af jobbet, der bevæger sig hurtigst. SCU200, modulerne og målerne "
       "lærer jeg i bund hos jeres produktspecialister i den første måned, sammen med InSite og de protokoller, "
       "systemet taler med. Det, jeg tager med til det arbejde, er måledisciplinen: energidata, der bliver brugt til "
       "at tage en beslutning, og ikke bare til at blive vist på en skærm. CTS og BMS fra Siemens og Schneider, "
       "kommunikation på Modbus og de øvrige protokoller i anlæg med PLC og SCADA, og et program hos Novo Nordisk, der "
       "satte energiomkostningerne ned med 40 procent gennem opfølgning på målingerne. Dashboards i Power BI bygger "
       "jeg selv, med AI som fast arbejdsredskab til rapporter og analyser.")

    sub("Prioriteringslisten")
    lp("Rollen kræver fremdrift med salg, R&D, marketing, supply chain og produktion om de samme beslutninger. Jeg "
       "samler dem om én prioriteringsliste og et mandagsmøde på en halv time: hvad der er besluttet, hvad der venter, "
       "hvad der sidder fast. Når en teknisk uenighed opstår, får den en frist og en ejer frem for en korrespondance, "
       "og når to funktioner trækker hver sin vej, tager jeg samtalen med dem begge, før den vokser til en mailkæde. "
       "25 specialister hos Novo Nordisk, 14 mand hos Ventek-Air, 5 elektrikere og 3 lærlinge i ELOHVAC: måden er den "
       "samme hver gang, tydeligt ejerskab, korte møder, og at alle ved, hvem der kan beslutte hvad.")

    lp("Omsætning og margin følger jeg i samme tempo som salget: omsætning og dækningsgrad pr. varelinje, rabat med "
       "begrundelse, og en investeringsmodel med NPV og følsomhed, før vi binder udviklingstimer i en ny serie. "
       "P&L-ansvaret i ELOHVAC og Data Power, tilbud og kalkule gennem hele entreprisen, og 37 CAPEX-projekter hos "
       "Novo Nordisk, hvor økonomien fulgte med ind i hver beslutning. OKR med tal på bordet er den måde, jeg vil "
       "holde det på.")

    lp("Jeg lægger mærke til, at I skriver omsorg, mod, nysgerrighed og samarbejde som kerneværdier. De fire er "
       "betingelserne for, at et roadmap bliver fulgt i en organisation, hvor salg, R&D, marketing, supply chain og "
       "produktion hver har deres dagsorden, og at samarbejde og holdånd er centrale elementer hos jer er den samme "
       "pointe i andre ord. Opslaget lover rigtig god trivsel, og at I investerer løbende og kontinuerligt i "
       "uddannelse og udvikling betyder, at jeg kan lære SCU200 og InSite i dybden hos folk, der har bygget systemet.")

    lp("En mere bæredygtig fremtid med effektivt brug af ressourcer bliver realiseret i de valg, der træffes i "
       "kataloget, og i de aflæsninger, der bagefter viser, at det virkede. Den kæde sidder rollen midt i. "
       "Muligheden for hjemmearbejde nogle dage om ugen passer til det arbejde, der kræver ro, og dagene i Ballerup "
       "til det, der kræver mennesker. Jeg kan komme forbi, når det passer jer.", after=16)
    lp("Med venlig hilsen", after=4)
    lp("Shahram Ajloo", after=4)

    # ------------------------------------------------------------------ CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFIL")
    m.para("Produktansvar for en portefølje i dansk el-branche: roadmap, livscyklus, ordrekoder, krav og margin fra "
           "det samme skrivebord. Baggrunden er elinstallationer og tavler siden 2003, fuldt P&L-ansvar i egne "
           "selskaber og produktporteføljeansvar hos ARJ Engineering. Energimåling, CTS og Modbus kommer fra drift og "
           "projekter, og de første 30 dage er øremærket til SCU200 og InSite hos jeres specialister.", after=24)

    m.section("OPGAVER OG LØSNINGER")
    priorities = [
        ("Produktstrategi og roadmap",
         "Tre spor med ejer og dato: komponenterne, måling og styring, integrationen mod det, der allerede står i "
         "tavlen. RACI over beslutningerne og en fast månedlig runde med salg og R&D. Bygger på produktportefølje-"
         "ansvaret hos ARJ og prioriteringen af 37 CAPEX-projekter hos Novo Nordisk."),
        ("Livscyklus, lancering og udfasning",
         "Udfasningsplanen følger hver ændring: ordrekode, lager, kundevarsel og alternativ, før ændringen går videre. "
         "Grundlaget er ordre- og materialestyring fra ELOHVAC og Ventek-Air samt reservedelsflow i 24/7-drift hos Biofos."),
        ("Energistyring og fjernaflæsning",
         "CTS/BMS fra Siemens og Schneider, energimåling og -analyse, Modbus, Profibus, Profinet, EtherNet/IP og "
         "IEC 61850 i anlæg med PLC og SCADA. Hos ABBs specialister lærer jeg SCU200, moduler og målere i uge 1 til 4. "
         "Et PDCA-program hos Novo Nordisk satte energiomkostningerne ned med 40 procent."),
        ("Marked, kundebehov og konkurrenter",
         "Kvartalsnotat på én side med fem kundeinterviews, skrevet så det kan læses på et møde, og sendt direkte ind "
         "i roadmapet. Dialogen med kunder og grossister om valg og tilbud er bekræftet praksis, og pris- og "
         "investeringsbeslutningerne hos ARJ gik gennem samme grundlag."),
        ("Fremdrift med fem funktioner",
         "Fast mandagsmøde på 30 minutter, én prioriteringsliste og RACI med ejer og dato på hver beslutning. "
         "Erfaringen er 25 specialister hos Novo Nordisk, 14 mand hos Ventek-Air og 5 elektrikere og 3 lærlinge i "
         "ELOHVAC, hvor en uenighed bliver til en samtale med begge parter, før den bliver til en mail."),
        ("Krav og standarder",
         "Kravark for hver produktgruppe med IEC 61010, IEC 61326 og DS/HD 60364, gennemgået ved hver ændring med FMEA "
         "som metode. KS i elentrepriser, GMP-sporbarhed med nul kritiske afvigelser og ISO 9001-arbejde med audits."),
        ("Omsætning og margin",
         "Omsætning og dækningsgrad pr. varelinje, rabat med begrundelse, og investeringsmodel med NPV og følsomhed "
         "før nyudvikling. Fuldt P&L fra ELOHVAC og Data Power, økonomi pr. projekt på 11 anlægsprojekter og 37 "
         "CAPEX-projekter."),
    ]
    for label, body in priorities:
        m.bullet(label, body, after=6, line=196)

    m.section("ERFARING")
    jobs = [
        ("CTO for AI-afdelingen og elautoriseret maskinmester, ansvarlig for el-teknik og ventilation",
         "Data Power Consultant ApS · København · 2024 til nu",
         [("", "AI- og AI coding-afdeling på 4 til 10 personer: kravafdækning, arkitektur, datamodel, integration og "
                 "idriftsættelse af tekniske og industrielle applikationer, afsluttet med dokumentation, så kundens "
                 "egen drift kunne overtage."),
          ("", "AI coding til design af tekniske anlæg og industrielle komponenter: beregning, dimensionering og "
                 "designvarianter frigivet efter faglig kontrol. LLM-API'er og AI-agenter i kundeløsninger med måling "
                 "af, om løsningen blev brugt i kundens hverdag."),
          ("", "Fra november 2026 også el-teknik og ventilation fra ELOHVAC: entreprise med fuldt P&L, 5 elektrikere "
                 "og 3 lærlinge, akkord og opmåling. Matrixledelse med én samlet plan for to sideløbende organisationer.")]),
        ("Ejer og teknisk direktør, elautoriseret maskinmester",
         "ELOHVAC ApS · København · maj 2023 til november 2026 (virksomheden lukket)",
         [("", "El-, ventilations- og klimaanlæg for erhvervskunder: tavler, styring, fejlfinding og forebyggende "
                 "vedligehold fra akut udkald til afleveret anlæg med dokumentation."),
          ("", "Tilbud, kalkule, tidsplan, materialestyring, underentreprenører og KS med fuldt P&L. AI-værktøjer "
                 "til tilbudsberegning og planlægning gav over 40 procent gevinst."),
          ("", "Personaleledelse af 5 elektrikere og 3 lærlinge: daglig planlægning, 1:1 og MUS, oplæring og "
                 "arbejdsmiljø. Akkordbreve, opmåling og regulering sammen med dem, der udførte arbejdet.")]),
        ("Senior idriftsættelsesingeniør og projektleder, elsystem",
         "Novo Nordisk A/S · Kalundborg og Bagsværd · november 2022 til juli 2024",
         [("", "37 samtidige anlægs- og CAPEX-projekter, 2 til 10 mio. kr. pr. stk.: fremdrift, økonomi, risici og "
                 "ressourcer mellem engineering, indkøb og anlæg."),
          ("", "Tværfaglig ledelse af 25 specialister. FAT/SAT og IQ/OQ/PQ under GMP/FDA/EMA med nul kritiske "
                 "afvigelser ved aflevering."),
          ("", "Tavler, styring, UPS, ABA/ABV og PDS. 40 procent lavere energiomkostninger gennem et "
                 "PDCA-program, rapporteret i SAP ERP.")]),
        ("Projekt- og værkstedsleder",
         "Ventek-Air · København · januar 2022 til november 2022",
         [("", "11 samtidige anlægsprojekter, 2 til 10 mio. kr. pr. stk., fra specifikation til formel aflevering, "
                 "med daglig ledelse af 14 mand."),
          ("", "Udbud, tilbud, underentreprenører, aftalegrundlag og afleveringspakker. Daglige tavlemøder og "
                 "flaskehalsanalyser, når to projekter kæmpede om det samme sjak.")]),
        ("Vedligeholdelses- og driftsleder, værkstedstekniker",
         "Biofos (Lynetten) · København · august 2017 til januar 2022",
         [("", "Kritisk el- og mekanisk drift i skiftehold døgnet rundt: pumper, HVAC, højspændingstavler og SCADA, "
                 "forebyggende vedligehold og akut fejlfinding."),
          ("", "5S, Standard Work og PDCA på værksted og lager, reservedelsflow og lagerstyring. LOTO, APV og "
                 "nærved-hændelser.")]),
        ("Elektromekaniker og produktionsteamleder",
         "ARJ Engineering · Teheran · december 2003 til marts 2010",
         [("", "12 teknikere, montører og ingeniører i maskinværksted: vagtplanlægning, materialestyring, "
                 "målopfølgning og rodårsagsanalyser."),
          ("", "Produkt- og porteføljeansvar for en produktionslinje med elektromotorer, pumper og dykpumper gennem "
                 "livscyklus: roadmap, forretningscases, udvikling, lancering, pris og margin.")]),
    ]
    for title, meta_line, bullets in jobs:
        m.job(title, meta_line)
        for label, body in bullets:
            m.bullet(label, body, after=4, line=196)

    m.section("UDDANNELSE OG CERTIFICERINGER")
    m.edu("B.Tech (EQF6), teknologiledelse og maskinteknik",
          "Copenhagen School of Marine Engineering & Technology Management · 2017 til 2022")
    m.edu("El- og maskinteknisk design, EQF6", "Tehran Technical University · januar 1999 til december 2003")
    m.edu("Elautoriseret maskinmester (LV/MV/HV)", "Sikkerhedsstyrelsen · maj 2023")
    m.edu("Køleteknik og klimaanlæg (AMU)", "Mercantec · 2021")
    m.edu("PRINCE2, certificeret projektleder", "AXELOS / PeopleCert")
    m.para("Lean og Six Sigma anvendt i praksis, ikke certificeret: DMAIC, 5S, PDCA, VSM, A3, Kaizen, SMED, TPM, "
           "5 x hvorfor, Ishikawa og FMEA.", after=16)

    m.section("KOMPETENCER")
    m.models_table("Værktøjer og metoder", ("Område", "Værktøjer og metoder"), [
        ("Produkt og marked",
         "Produktstrategi og roadmap, livscyklus og udfasning, ordrekoder, tilbud og kalkule, dækningsgrad, "
         "grossist- og rådgiverdialog, konkurrentsammenligning, kvartalsnotat"),
        ("Energi og måling",
         "Energimåling og styring, CTS/BMS fra Siemens og Schneider, Modbus, Profibus, Profinet, EtherNet/IP og "
         "IEC 61850 i anlæg med PLC og SCADA, IoT og sensorer, InSite og SCU200 fra opslaget, energidata i Power BI"),
        ("El-teknisk",
         "Elautoriseret maskinmester LV/MV/HV, tavler, styring, ABA/ABV, UPS, nød- og panikbelysning, PDS, "
         "automatsikringer, fejlfinding og idriftsættelse i bygninger"),
        ("Ledelse og styring",
         "PRINCE2, RACI, tavlemøder, situationsbestemt ledelse, 1:1 og MUS, A3, PDCA, FMEA, ISO 9001, "
         "interessentanalyse, 30-60-90-dagesplan"),
        ("Data og AI",
         "SAP ERP, Excel og Power Query, Power BI, Python, Claude Code og Claude API, investeringsmodel med NPV og "
         "følsomhedsanalyse"),
    ], widths=(3000, 7546), compact=True)
    m.para("Dansk modersmål, engelsk professionelt som arbejdssprog siden 2017, persisk modersmål. Kørekort B, "
           "manuelt gear. Måløv til Ballerup er cirka ti minutters kørsel.", after=20)

    # ------------------------------------------------------------ kravmatrix
    m.section("KRAVMATRIX")
    m.models_table("Kravene i opslaget, og dokumentationen bag hvert enkelt",
                   ("Krav", "Dokumentation"), ROWS, widths=(3400, 7146), compact=True)

    m.section("DE FØRSTE 90 DAGE")
    m.models_table("Hvad der ligger på bordet, og hvornår",
                   ("Hvornår", "Leverance"), [
        ("Dag 30",
         "Porteføljekort over DIN-sortimentet lagt hen over 290- og 70-kW-kravet, med dækning og huller pr. "
         "produktgruppe. SCU200, moduler og målere gennemgået med produktspecialisten sammen med InSite og "
         "protokollerne. Møde med salg, R&D, marketing, supply chain og produktion: RACI og én prioriteringsliste "
         "på bordet."),
        ("Dag 60",
         "Markedsnotat nr. 1: fem interviews med rådgiver, tavlebygger og grossist, skrevet på én side og sendt "
         "ind i roadmapet. Kravarkene for de tre vigtigste produktgrupper med IEC 61010, IEC 61326 og DS/HD 60364. "
         "Udfasningsmodellen prøvet af på den første ændringssag, med status på lager og ordrekoder for de varer, "
         "der udfases i det kommende år."),
        ("Dag 90",
         "Forslag til næste roadmap-periode med tre spor, ejere og datoer, fremlagt for afdelingen. Omsætning og "
         "dækningsgrad pr. varelinje gennemgået med salg, og en investeringsmodel til den første "
         "nyudviklingssag. Træningsmodul til salg om de to vigtigste serier, gennemført og justeret efter "
         "tilbagemeldingen. Én side til ledelsen med de tre beslutninger, der skal tages i næste kvartal."),
    ], widths=(1600, 8937), compact=True)

    m.save(path, title="Produktchef, DIN-skinnemateriel - ABB (JR00055025)",
           subject="Ansøgning Produktchef, DIN-skinnemateriel, ABB Ballerup")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print(OUT)
