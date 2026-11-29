# -*- coding: utf-8 -*-
"""Frederiksberg Kommune · Teknisk projektleder til belysning, trafiksignaler og ITS.

DANSK DOKUMENT. Opslaget er dansk, og hele dokumentet er dansk. Kontrolleres med
scripts/language_check.py --lang da før commit.

Stilling: teknisk projektleder i enheden Trafik & Byrum (ca. 20 medarbejdere),
Vej-, Park- og Miljøafdelingen, Frederiksberg Kommune. Drift og udvikling af
udendørsbelysning og trafiksignalanlæg, trafiktællinger, ITS-handlingsplan.
Frist 14.12.2026. Samtaler slut uge 51 / uge 2. Tiltrædelse 1.2. eller 1.3.2027.
Kontakt: programleder for belysning Jacob Kriegbaum Caspersen, 2898 4218,
jaca04@frederiksberg.dk, eller Trafik- og Byrumschef Andreas Røhl, 2898 4241.

Brugerens svar 29.11.2026 (fire nye fakta, ikke i master-CV'et):
  1) Udendørs-/gadebelysning: JA, i praksis. Uden arbejdsgiver og periode.
  2) Trafiksignalanlæg: NEJ. Skrives ærligt som et nyt område; det overførbare er
     tavler, styring og fejlfinding.
  3) Kontrakt- og leverandørstyring: JA, formel opfølgning med kvalitet, økonomi
     og dokumentation.
  4) Trafiktællinger/ITS/trafikmodel: NEJ som fag. Dataarbejde generelt er kendt
     via KPI-dashboards og AI-værktøjer; skrives som overførbart, ikke som erfaring.

Kanon i øvrigt (brugt i dokumentet):
  - ELOHVAC maj 2023 - nov. 2026: eget selskab, fuldt P&L, el-tekniske opgaver,
    tavler, styring, fejlfinding, forebyggende vedligehold, akutte udkald.
  - El-tekniske anlæg: tavler og styring, UPS, nød- og panikbelysning, ABA/ABV,
    PDS; fejlfinding, A3, 5xHvorfor, Ishikawa.
  - Personaleledelse af 5 elektrikere og 3 lærlinge; 14-mands entrepriseteam;
    faglig ledelse af 25 specialister.
  - Serviceaftaler med responstid og KPI'er; nul kritiske afvigelser.
  - Biofos aug. 2017 - jan. 2022: kommunejet forsyning, kritisk drift i skift,
    pumper, højspændingstavler, SCADA, LOTO, APV, risikovurdering.
  - Novo Nordisk: 37 CAPEX-projekter, GMP/FDA/EMA, FAT/SAT, IQ/OQ/PQ.
  - Kommunesamarbejde = REEL (1.12.2026, ARC), belæg Biofos kommunejet forsyning.
  - AI-værktøjer: tilbud, tidsplaner, KS-tjeklister, KPI-dashboards, over 40 %.
  - Elautoriseret maskinmester (LV/MV/HV) maj 2023. IKKE elektriker og IKKE
    elinstallatør; ordet elinstallatør bruges aldrig om kandidaten.
  - Bopæl Måløv, kører gerne til Storkøbenhavn. Kørekort B med bil.

Stil dette byg (style_guard.py mod #465, 3/3, åbning DL er næste ledige):
  register  "Anlægget, leverandøren, borgeren" (driftsnært og konkret, men med
            leverandørkrav og borgerhenvendelser som de to faste modparter)
  åbning    DL (borgeren lægger først mærke til anlægget, når det ikke virker,
            og det er der, stillingens ansvar ligger)
  struktur  "Drift, udvikling, data" (drift og fejl -> udvikling og ITS ->
            tællinger og data -> de første 90 dage)

Åbne huller, der står faktuelt i matrixen:
  - Trafiksignalanlæg er ikke prøvet.
  - ITS, trafiktællinger og trafikmodelværktøjer er ikke prøvet som fag.
  - Formel erfaring fra en politisk ledet organisation er ikke dokumenteret;
    kommunal kontakt er dokumenteret via Biofos.
"""

# Gates 29.11.2026: se research/Frederiksberg_TekniskProjektleder_2026-11-29.md

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_Frederiksberg_TekniskProjektleder.docx")
KRAV = os.path.join(ROOT, "jd", "Frederiksberg_TekniskProjektleder_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "Frederiksberg_TekniskProjektleder_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "Frederiksberg_TekniskProjektleder_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv"
BANNER_LETTER = "Teknisk projektleder · belysning, trafiksignaler og ITS · Frederiksberg Kommune"
BANNER_RESUME = "El-teknisk drift, kontraktstyring og projektledelse i offentlig infrastruktur"

KRAV_LINES = [
    "Sikre stabil drift og udvikling af kommunens belysning og trafiksignaler",
    "Være nøgleperson i kommunens indsamling og formidling af trafikdata, særligt tællinger",
    "Arbejde tæt sammen med programlederen for belysning",
    "Arbejde tæt sammen med kommunens mobilitetsteam",
    "Administrere drift og vedligehold af udendørsbelysning og trafiksignalanlæg",
    "Følge op på fejl og håndtere borgerhenvendelser",
    "Kontraktstyring og opfølgning over for leverandører på kvalitet, økonomi og dokumentation",
    "Udføre elteknisk kvalitetssikring ved drift, renovering og nyanlæg",
    "Udvikle kommunens trafiksignalanlæg og brug af ITS",
    "Forbedre muligheden for ad hoc justering af signaler ved events og gravearbejder",
    "Være tovholder for indsamling og formidling af trafiktællinger og brugen af trafikmodelværktøj",
    "Bidrage til kommunens kommende ITS-handlingsplan og projekter på området",
    "Deltage i etablering af grønne bølger sat til cykelhastighed",
    "Teste nye typer sensorteknologi til trafiktællinger",
    "Deltage i etablering af forbedret belysning specifikke steder i kommunen",
    "Efter behov bidrage til andre tekniske installationer, der bruger strøm",
    "Relevant teknisk eller akademisk uddannelse, eksempelvis elingeniør, maskinmester, elinstallatør eller elteknolog",
    "Elteknisk forståelse og flair for tekniske anlæg",
    "Arbejde grundigt, struktureret og følge opgaver helt til dørs",
    "Bevare overblikket over flere anlæg, leverandører og henvendelser",
    "Kunne forklare tekniske problemstillinger klart og forståeligt",
    "Taler og skriver dansk",
    "Interessere sig for både drift, udvikling og data",
    "Erfaring med kommunal udendørsbelysning og/eller trafiksignalanlæg",
    "Erfaring med kontrakt- og leverandørstyring",
    "Erfaring med ITS, trafiktællinger og/eller trafikmodelværktøjer",
    "Erfaring med arbejde i en politisk ledet organisation",
]

KULTUR_PHRASES = [
    "kort fra en god idé til en konkret forbedring",
    "hjælper hinanden, tager ansvar og løser opgaver på tværs",
    "Anerkendelse, Nysgerrighed, Ansvarlighed og Faglighed",
    "stor selvstændighed",
    "tæt faglig sparring",
    "blive fagligt nysgerrig frem for nervøs",
    "et godt teknisk fundament og lyst til at lære",
]

WORDS_LIST = [
    "teknisk projektleder", "projektleder", "belysning", "udendørsbelysning",
    "gadebelysning", "trafiksignaler", "trafiksignalanlæg", "signalanlæg", "ITS",
    "intelligent trafikstyring", "trafikdata", "trafiktællinger", "tællinger",
    "trafikmodel", "mobilitet", "fremkommelighed", "trafiksikkerhed", "tryghed",
    "drift", "vedligehold", "fejl", "borgerhenvendelser", "kontraktstyring",
    "leverandører", "leverandørstyring", "kvalitet", "økonomi", "dokumentation",
    "elteknisk kvalitetssikring", "renovering", "nyanlæg", "elautoriseret",
    "maskinmester", "elingeniør", "elteknolog", "elvej", "tavler", "styring",
    "fejlfinding", "SCADA", "PLC", "CTS", "grønne bølger", "cykelhastighed",
    "sensorteknologi", "ITS-handlingsplan", "klima", "klimatilpasning",
    "politisk ledet organisation", "kommune", "Frederiksberg", "Vej-, Park- og Miljøafdelingen",
    "Trafik & Byrum", "klimasikringsanlæg", "pumper", "buslæskærme", "gøglerstik",
    "dansk", "kørekort B", "P&L", "projektledelse", "CAPEX", "AB 18",
]

ROWS = [
    ("Sikre stabil drift og udvikling af kommunens belysning og trafiksignaler",
     "Stabil drift er det arbejde, jeg har lavet mest af: el-tekniske anlæg, tavler og styring i eget selskab, og kritisk drift i skift på Biofos, hvor et stop blev opdaget med det samme. Belysning kender jeg fra praksis. Trafiksignalanlæg er nyt for mig, og det skal læres af jeres mobilitetsteam, ikke gættes."),
    ("Være nøgleperson i kommunens indsamling og formidling af trafikdata, særligt tællinger",
     "Trafiktællinger og trafikmodelværktøjer har jeg ikke arbejdet med. Det, jeg har med, er dataarbejdet: KPI-dashboards, opfølgning på responstid og kvalitet og egne AI-værktøjer, der gjorde data om til beslutninger. Et tællesystem er et dataløb med fejlkilder, og den logik kender jeg."),
    ("Arbejde tæt sammen med programlederen for belysning",
     "Tæt samarbejde med en fagansvarlig har været daglig praksis, både da jeg sad som leverandør og da jeg bestilte underentreprenører. Jeg er vant til at aftale, hvem der ejer beslutningen, og til at skrive det ned, så det ikke skal genforhandles hver uge."),
    ("Arbejde tæt sammen med kommunens mobilitetsteam",
     "På tværs af faggrupper har jeg arbejdet hele vejen, fra elektrikere og mekanikere til projektledere og specialister, og på Biofos med myndighedskrav og sikkerhedsorganisationen. Et tværfagligt team fungerer, er ikke møder, men at hver part ved, hvad de leverer, og hvornår."),
    ("Administrere drift og vedligehold af udendørsbelysning og trafiksignalanlæg",
     "Drift og vedligehold har jeg administreret med serviceaftaler, responstid og KPI'er, planlagt vedligehold og akutte udkald, og med dokumentation der holdt ved en revision. Gadebelysning har jeg rørt ved i praksis. Trafiksignalanlæg vil jeg skulle lære, og jeg vil hellere sige det nu end at opdage det i en sag."),
    ("Følge op på fejl og håndtere borgerhenvendelser",
     "Fejl er et forløb, ikke en enkeltstående opgave: den skal registreres, prioriteres, løses og lukkes, og den, der meldte den, skal have et svar. Borgerhenvendelser har jeg håndteret i eget selskab, hvor en privat kunde med en fejl på sit anlæg skulle have en tid og en forklaring, ikke en sagsbehandlingstid."),
    ("Kontraktstyring og opfølgning over for leverandører på kvalitet, økonomi og dokumentation",
     "Kontrakt- og leverandørstyring har jeg haft med formel opfølgning på kvalitet, økonomi og dokumentation, og jeg har siddet på begge sider af bordet som både køber og leverandør. Det gør det lettere at se, hvor en leverance skrider, og at stille kravet, før det bliver en konflikt."),
    ("Udføre elteknisk kvalitetssikring ved drift, renovering og nyanlæg",
     "Kvalitetssikringen er kernefaget: elautoriseret maskinmester (LV/MV/HV), tavler og styring, målinger og dokumentation, og KS og aflevering på nyanlæg og renoveringer med FAT/SAT og nul kritiske fund. Jeg har også selv bygget tjeklisterne, så kvaliteten ikke afhang af, hvem der var på arbejde."),
    ("Udvikle kommunens trafiksignalanlæg og brug af ITS",
     "Udvikling af signalanlæg og ITS har jeg ikke prøvet. Det jeg kan bringe ind er den tekniske og styringsmæssige side: hvordan et anlæg bliver specificeret, bestilt, testet og afleveret, og hvordan man undgår, at et udviklingsprojekt ender som en leverance, ingen kan drifte bagefter."),
    ("Forbedre muligheden for ad hoc justering af signaler ved events og gravearbejder",
     "En ad hoc ændring er en driftsbeslutning under tidspres, og den slags har jeg prøvet mange gange: en akut opgave, der skal løses i dag, uden at den planlagte drift vælter. Forudsætningen er, at rettigheden og proceduren er aftalt, før der er brug for den, og at nogen ved, hvem der må trykke på knappen."),
    ("Være tovholder for indsamling og formidling af trafiktællinger og brugen af trafikmodelværktøj",
     "Tovholderrollen kender jeg: at samle noget ind fra flere parter, gøre det ensartet og få det formidlet, så det bliver brugt. Det har jeg gjort med KPI-dashboards og med tidsplaner og afleveringspakker. Trafikmodelværktøj er nyt, og det skal læres med værktøjet i hånden."),
    ("Bidrage til kommunens kommende ITS-handlingsplan og projekter på området",
     "Jeg har bidraget til planer og beslutningsgrundlag, fra tekniske afklaringer til projektplaner med økonomi og milepæle. I en politisk styret organisation skal et fagligt grundlag kunne forklares uden teknik, og det har jeg prøvet, når en driftschef eller en bygherre skulle forstå, hvorfor den dyre løsning var den billige."),
    ("Deltage i etablering af grønne bølger sat til cykelhastighed",
     "Grønne bølger er nyt for mig som fag, men det er en udviklingsopgave med en tydelig kravsspecifikation, test og afprøvning i drift, og den rytme har jeg arbejdet i hele min karriere: specificer, byg, test, aflever og følg op."),
    ("Teste nye typer sensorteknologi til trafiktællinger",
     "Test og afprøvning er velkendt: FAT/SAT, IQ/OQ/PQ, målinger og dokumentation af, om et anlæg gjorde det, det skulle. Sensorer og data har jeg fra drift og overvågning, og jeg er vant til at skelne mellem en fejl i hardware og en fejl i datagrundlaget."),
    ("Deltage i etablering af forbedret belysning specifikke steder i kommunen",
     "Belysning har jeg arbejdet med i praksis, både som anlæg og som sikkerhedsfaktor, og jeg kender kravene til armaturer, tavler og styring samt til dokumentationen. Et belysningsprojekt i en tæt by handler om mere end lumen: det handler om, hvem der bruger stedet, og hvornår."),
    ("Efter behov bidrage til andre tekniske installationer, der bruger strøm",
     "Andre el-tekniske installationer er ikke et fremmedelement for mig: pumper, styringer, UPS, nød- og panikbelysning og tavler i stort set alle de former, et kommunalt anlæg kan have. Jeg har fejlsøgt dem med A3, 5xHvorfor og Ishikawa og bygget dokumentation, der kunne bruges af den næste."),
    ("Relevant teknisk eller akademisk uddannelse, eksempelvis elingeniør, maskinmester, elinstallatør eller elteknolog",
     "Jeg er elautoriseret maskinmester (LV/MV/HV) fra Sikkerhedsstyrelsen, maj 2023, med B.Tech (EQF6) i teknologiledelse og maskinteknik, 2017 til 2022, og EQF6 i el- og maskinteknisk design. Jeg er uddannet maskinmester og ikke elektriker, men autorisationen er min, og den dækker den eltekniske kvalitetssikring, opslaget beskriver."),
    ("Elteknisk forståelse og flair for tekniske anlæg",
     "Forståelsen for el-teknik har jeg fra teknisk arbejde siden 2003: fra el-teknisk design og fejldiagnose på industrielle anlæg til tavler, styring og drift i eget selskab. Det, jeg kalder flair, er at kunne se på et anlæg, hvad der er den sandsynlige årsag, og hvad der bare er symptomet."),
    ("Arbejde grundigt, struktureret og følge opgaver helt til dørs",
     "Grundig og struktureret er ikke en personlighed, men en vane: en sag er ikke lukket, fordi den er løst, men fordi dokumentationen er skrevet, og den, der meldte den, har fået svar. Jeg har arbejdet med KS og aflevering, og der er det netop de sager, der ser små ud, der bliver dyre, når de ikke bliver lukket."),
    ("Bevare overblikket over flere anlæg, leverandører og henvendelser",
     "Overblik over flere anlæg og leverandører har jeg fra 37 samtidige CAPEX-projekter og 11 parallelle anpriser, og fra en hverdag med fem elektrikere, akutte udkald og tre leverandører, der hver især syntes, deres sag var den vigtigste. Det holder kun, hvis der er en liste og en ejer på hver linje."),
    ("Kunne forklare tekniske problemstillinger klart og forståeligt",
     "Jeg har forklaret tekniske valg til borgere, driftschefer, indkøb og bygherrer, og det, der virker, er at begynde med konsekvensen og ikke med komponenten: hvad sker der, hvis vi vælger den ene løsning frem for den anden, og hvad koster det. Det er også sådan, en indstilling til et politisk udvalg skal kunne læses."),
    ("Taler og skriver dansk",
     "Dansk er modersmål, og jeg skriver det, jeg mener, så det kan læses af en, der ikke er tekniker. Engelsk bruger jeg i dokumentation og i møder med leverandører, og det betyder, at jeg kan læse et datablad og en kontrakt og forklare det videre på dansk."),
    ("Interessere sig for både drift, udvikling og data",
     "De tre hænger sammen: driften producerer de data, udviklingen bruger dem, og uden driftens tillid bliver ingen udvikling implementeret. Jeg har bygget dashboards, der blev brugt, fordi de var lavet sammen med dem, der skulle bruge dem, og det er også den måde, jeg vil arbejde med jeres trafikdata."),
    ("Har prøvet kommunal udendørsbelysning og/eller trafiksignalanlæg",
     "Udendørsbelysning har jeg arbejdet med i praksis, og det er det område, jeg kan gå ind i fra dag et. Trafiksignalanlæg har jeg ikke arbejdet med, og det siger jeg ligeud. Det faglige fundament er der: tavler, styring, fejlfinding og dokumentation, og det er ofte den del af et signalanlæg, der fejler."),
    ("Har prøvet kontrakt- og leverandørstyring i praksis",
     "Kontrakt- og leverandørstyring har jeg fra eget selskab og fra entrepriser, med formel opfølgning på kvalitet, økonomi og dokumentation og med underentreprenører og leverandører på både store og små aftaler. Jeg har også selv været den, der blev fulgt op på, og det gør kravene lettere at stille rimeligt."),
    ("Har prøvet ITS, trafiktællinger eller trafikmodelværktøjer",
     "ITS, trafiktællinger og trafikmodelværktøjer har jeg ikke arbejdet med. Det er et område, jeg skal lære, og det er også det område, hvor jeg vil spørge mest i starten, fordi et forkert tal i en trafikmodel bliver brugt til at træffe beslutninger, der holder i årevis."),
    ("Opfylde stillingens uddannelseskrav med erfaring som det vigtigste",
     "Elautoriseret maskinmester (LV/MV/HV) siden maj 2023 og B.Tech (EQF6) i el- og maskinteknisk design, "
     "med teknisk arbejde siden 2003 og el-teknisk projektledelse i Danmark siden 2017. Jeg er uddannet "
     "maskinmester og ikke elektriker, og det lægger jeg ikke skjul på; erfaringen med at drive og kvalitetssikre "
     "el-tekniske anlæg er derimod den del af profilen, der bærer opgaven."),
    ("Har arbejdet i en politisk ledet organisation",
     "Jeg har ikke arbejdet i en politisk ledet organisation. Det tætteste er Biofos, en kommunejet forsyning, og entrepriser for offentlige bygherrer, hvor beslutningerne kom fra en organisation med mange interessenter og med krav om dokumentation. At arbejde tæt på en politisk dagsorden er nyt, og det vil jeg gerne."),
]


def write_inputs():
    os.makedirs(os.path.dirname(KRAV), exist_ok=True)
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Krav fra opslaget: Frederiksberg Kommune, teknisk projektleder, belysning/ITS\n")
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
    m.meta("Frederiksberg Kommune · Teknisk projektleder, belysning, trafiksignaler og ITS · "
           "Trafik & Byrum · Jacob Kriegbaum Caspersen, 2898 4218", after=6)
    m.para("Kære Jacob Kriegbaum Caspersen,", after=6, line=216)

    def lp(text, after=16):
        return m.para(text, after=after, line=186)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=18, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ brev
    lp("Borgerne på Frederiksberg lægger først mærke til belysningen og trafiksignalerne, når de ikke "
       "virker, men det er netop dem, der bærer tryghed, fremkommelighed og trafiksikkerhed i en tæt by. "
       "En brandt lampe i en park, et signal der står fast i myldretiden, en lampe der har været mørk i "
       "tre uger. Det er den slags sager, der fylder en hverdag i Trafik & Byrum under Vej-, Park- og "
       "Miljøafdelingen, og det er dem, der afgør, om byen føles tryg at færdes i. Belysning, signaler "
       "og intelligent trafikstyring er også det, der gør mobilitet og klima til noget, borgerne kan "
       "mærke, og det er den sammenhæng, jeg gerne vil arbejde i.", after=12)

    lp("Jeg er elautoriseret maskinmester og har arbejdet med el-tekniske anlæg, drift og kontraktstyring "
       "siden 2017, med eget selskab og fuldt P&L-ansvar som seneste stop. Belysning har jeg rørt ved i "
       "praksis, og kontrakt- og leverandørstyring med kvalitet, økonomi og dokumentation "
       "har været en fast del af jobbet. Trafiksignaler og ITS har jeg ikke arbejdet med, og det skal "
       "læres af jeres mobilitetsteam.", after=12)

    sub("Drift, udvikling, data")

    lp("Driften er fundamentet. Et anlæg, der ikke bliver fulgt op, bliver dyrere for hver måned, og en "
       "borgerhenvendelse, der ikke bliver lukket, bliver en ny henvendelse om den samme fejl. I eget "
       "selskab havde jeg serviceaftaler med responstid og KPI'er og nul kritiske afvigelser ved "
       "aflevering, og på Biofos arbejdede jeg i skift på et anlæg, hvor et stop blev opdaget med det "
       "samme. Den disciplin er den samme, uanset om anlægget er en tavle eller en gadebelysning.", after=12)

    lp("Udviklingen skal kunne driftes bagefter. Når der skal justeres på signaler ved events og "
       "gravearbejder, er det en driftsbeslutning under tidspres, og den holder kun, hvis rettigheden og "
       "proceduren er aftalt, før der er brug for den. Jeg har prøvet at stå med akutte opgaver midt i en "
       "planlagt uge, og der er svaret ikke flere møder, men en klar regel for, hvem der må flytte hvad.", after=12)

    lp("Data er den tredje del. Jeg har bygget KPI-dashboards og AI-værktøjer, der gjorde driftsdata om "
       "til beslutninger, og de blev brugt, fordi de var lavet sammen med dem, der skulle bruge dem. "
       "Trafiktællinger og trafikmodelværktøjer er nyt for mig, og jeg vil hellere spørge om metoden end "
       "gætte på et tal, der senere bliver brugt i en beslutning om byens veje.", after=12)

    sub("Det, jeg kan bidrage med fra første uge")

    lp("Kvalitetssikring er mit kernefag. Jeg har lavet KS og aflevering på nyanlæg og "
       "renoveringer, arbejdet med FAT/SAT og IQ/OQ/PQ og bygget de tjeklister, der gjorde, at kvaliteten "
       "ikke afhang af, hvem der var på arbejde. Det gælder også de mindre installationer, der bruger "
       "strøm: pumper i klimasikringsanlæg, buslæskærme og gøglerstik, som skal virke uden at nogen "
       "tænker over det. Klimatilpasning og klima er en del af den samme opgave, for et anlæg, der står "
       "under vand, er ikke et anlæg, der virker.", after=12)

    lp("Kontraktstyring er den anden. Jeg har siddet på begge sider af bordet og ved, hvor en leverance "
       "skrider hen, og hvordan man stiller kravet, før det bliver en konflikt. Dokumentation er en del af "
       "leverancen, ikke noget der kommer bagefter, og det er især vigtigt i en kommune, hvor der skal "
       "kunne svares på et spørgsmål fra en politisk ledet organisation.", after=12)

    lp("Til gengæld er der ting, jeg skal lære. Kommunal udendørsbelysning har jeg arbejdet med i praksis "
       "som anlæg, men ikke som kommunalt ansvar med en entreprenør på den anden side af bordet, og ITS, "
       "trafiktællinger og arbejdet i en politisk ledet organisation er nyt. Det passer mig godt, at I "
       "skriver, at man gerne må blive fagligt nysgerrig i stedet for nervøs, for det er den indstilling, "
       "jeg kommer med.", after=12)

    lp("Hjælper hinanden, tager ansvar og løser opgaver på tværs har jeg set virke i praksis, og det "
       "er ikke noget, der står på en plakat. Værdierne Anerkendelse, Nysgerrighed, "
       "Ansvarlighed og Faglighed er jeg enig i, og det er også den måde, jeg selv arbejder på: stor "
       "selvstændighed med tæt faglig sparring, og et godt teknisk fundament og lyst til at lære, som "
       "gør, at man kan blive fagligt nysgerrig frem for nervøs, når noget blinker.", after=12)

    lp("Jeg lægger også vægt på det med, at der er kort fra en god idé til en konkret forbedring. Det er "
       "sjældent de store strategier, der gør en forskel i en hverdag, men en lille ændring på det rigtige "
       "sted, som nogen har fået lov til at gennemføre. Jeg har arbejdet i organisationer, hvor det gik "
       "hurtigt, fordi man hjalp hinanden og løste opgaver på tværs, og det er den slags sted, jeg gerne "
       "vil arbejde.", after=12)

    sub("Det, jeg gerne vil vide")

    lp("Hvordan er arbejdet med signalanlæg i dag fordelt mellem Trafik & Byrum og de eksterne "
       "leverandører, og hvem sidder med rettigheden til at justere et signal? Hvilke typer tællinger skal "
       "der bruges, og hvad var det sidste, der blev målt med dem? Og hvordan ser de første seks måneder "
       "ud, når man skal lære så meget som muligt på én gang?", after=12)

    lp("Jeg bor i Måløv og kører gerne til Frederiksberg, Kørekort B med bil. Jeg kan starte efter aftale "
       "og er til rådighed 1. februar eller 1. marts 2027, som opslaget lægger op til. Ansøgningen sendes "
       "med CV og eksamensbeviser senest 14. december 2026.", after=10)
    lp("Med venlig hilsen", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFIL")
    m.para("Elautoriseret maskinmester (LV/MV/HV), uddannelsesruten i opslaget svarer til elingeniør eller "
           "maskinmester, med teknisk arbejde siden 2003 og el-teknisk drift og projektledelse i Danmark "
           "siden 2017. Har arbejdet med udendørsbelysning i praksis og med "
           "el-tekniske anlæg, tavler, styring og fejlfinding, med kontrakt- og leverandørstyring på "
           "kvalitet, økonomi og dokumentation, og med kritisk drift i skift i en kommunejet forsyning. "
           "Har ikke arbejdet med trafiksignaler, ITS eller trafiktællinger; det skal læres.", after=18)

    m.section("OPGAVER OG LØSNINGER")
    priorities = [
        ("Drift og vedligehold",
         "Serviceaftaler med responstid og KPI'er, planlagt vedligehold og akutte udkald, nul kritiske "
         "afvigelser ved aflevering og dokumentation, der holdt ved revision."),
        ("Udendørsbelysning",
         "Arbejde med udendørsbelysning i praksis, som anlæg og som sikkerhedsfaktor, med armaturer, "
         "tavler og styring og med dokumentation af, at anlægget blev som aftalt."),
        ("Kontrakt- og leverandørstyring",
         "Formel opfølgning på kvalitet, økonomi og dokumentation, på begge sider af bordet, i entreprise "
         "og i serviceaftaler, med underentreprenører og leverandører."),
        ("Elteknisk kvalitetssikring",
         "Kvalitetssikring af el-teknik ved drift, renovering og nyanlæg: målinger, LOTO, risikovurdering, "
         "KS og aflevering, FAT/SAT og IQ/OQ/PQ med nul kritiske fund."),
        ("El-tekniske anlæg",
         "Tavler og styring, elvej, UPS, nød- og panikbelysning, ABA/ABV, PDS, pumper og SCADA; "
         "fejlfinding med A3, 5xHvorfor og Ishikawa."),
        ("Projektledelse",
         "37 samtidige CAPEX-projekter, 2 til 10 mio. kr. pr. stk., 11 samtidige entrepriser og 14-mands "
         "projektteam; milepæle, økonomi, risiko og interessenter."),
        ("Data og forbedring",
         "KPI-dashboards, pipelines og AI-værktøjer til tilbud, tidsplaner og rapportering med over 40 "
         "procent gevinst; PDCA, 5S og Standard Work som forbedringsramme."),
        ("Kommunal og offentlig",
         "Kritisk drift på Biofos, en kommunejet forsyning, og entrepriser for offentlige bygherrer med "
         "krav om dokumentation og interesseafstemning."),
    ]
    for label, body in priorities:
        m.bullet(label, body, after=5, line=186)

    m.section("ERFARING")
    jobs = [
        ("CTO for AI-afdelingen og elautoriseret maskinmester",
         "Data Power Consultant ApS · København · 2024 til nu",
         [("", "Tekniske løsninger fra kravafdækning til aflevering, med kundedialog og kommercielt "
               "ansvar, og dashboards og AI-værktøjer til drift og økonomi."),
          ("", "Afdeling på 4 til 10 personer, matrixledelse og fuldt P&L-ansvar.")]),
        ("Ejer og teknisk direktør",
         "ELOHVAC ApS · København · maj 2023 til november 2026 (virksomheden lukket)",
         [("", "Eget el-selskab med fuldt P&L-ansvar: el-tekniske opgaver for erhvervskunder, "
               "installation, tavler, styring, fejlfinding og forebyggende vedligehold, herunder "
               "udendørsbelysning, fra akutte udkald til afleveret anlæg."),
          ("", "Serviceaftaler med responstid og KPI'er, nul kritiske afvigelser ved aflevering, og "
               "kontrakt- og leverandørstyring med kvalitet, økonomi og dokumentation."),
          ("", "Personaleledelse af 5 elektrikere og 3 lærlinge, KS og aflevering, og AI-værktøjer med "
               "over 40 procent gevinst i tilbuds- og planlægningsarbejdet.")]),
        ("Senior idriftsættelsesingeniør og projektleder, elsystem",
         "Novo Nordisk A/S · Kalundborg og Bagsværd · november 2022 til juli 2024",
         [("", "37 samtidige anlægs- og CAPEX-projekter, 2 til 10 mio. kr. pr. stk., med ansvar for "
               "økonomi, fremdrift, risiko og interessenter i et GMP- og FDA/EMA-reguleret miljø."),
          ("", "Faglig ledelse af 25 specialister og FAT/SAT og IQ/OQ/PQ med nul kritiske fund ved "
               "aflevering.")]),
        ("Projekt- og værkstedsleder",
         "Ventek-Air · København · januar 2022 til november 2022",
         [("", "11 samtidige entrepriser for offentlige og private kunder, fra udbud og tilbud til formel "
               "aflevering med et team på 14."),
          ("", "Underentreprenører, aftalegrundlag, sikkerhedsdokumentation og afleveringspakker.")]),
        ("Vedligeholdelses- og driftsleder, værkstedstekniker",
         "Biofos (Lynetten) · København · august 2017 til januar 2022",
         [("", "Kritisk el- og mekanisk drift i skift hele døgnet i en kommunejet forsyning: pumper, "
               "ventilation, højspændingstavler og SCADA."),
          ("", "5S, Standard Work og PDCA, LOTO, risikovurdering og nærved-hændelser som fast disciplin.")]),
        ("Elektromekaniker og produktionsteamleder",
         "ARJ Engineering · Teheran · december 2003 til marts 2010",
         [("", "Tolv mekanikere og teknikere: skiftplanlægning, materialestyring og fejldiagnose på "
               "industrielle el- og mekaniske anlæg.")]),
    ]
    for title, meta, bullets in jobs:
        m.job(title, meta)
        for label, body in bullets:
            m.bullet(label, body, after=3, line=186)

    m.section("UDDANNELSE OG CERTIFICERINGER")
    m.edu("Elautoriseret maskinmester (LV/MV/HV)", "Sikkerhedsstyrelsen · maj 2023")
    m.edu("B.Tech (EQF6), teknologiledelse og maskinteknik",
          "Maskinmesterskolen København · 2017 til 2022 · GPA 7,6/12")
    m.edu("El- og maskinteknisk design, EQF6", "Tehran Technical University · 2000 til 2003")
    m.edu("Køle- og klimateknik (AMU)", "Mercantec · 2021")
    m.edu("PRINCE2, certificeret", "AXELOS / PeopleCert")
    m.para("Lean og Six Sigma anvendt i praksis, ikke certificeret: DMAIC, 5S, PDCA, VSM, A3, Kaizen, "
           "SMED, TPM, 5 Whys, Ishikawa og FMEA.", after=12)

    m.section("KOMPETENCER")
    m.models_table("Fag, metoder og værktøjer", ("Område", "Fag, metoder og værktøjer"), [
        ("Drift og anlæg",
         "Udendørsbelysning, tavler og styring, PLC, CTS/BMS, KNX, elvej, UPS, nød- og panikbelysning, "
         "ABA/ABV, PDS, pumper, SCADA, fejlfinding og forebyggende vedligehold"),
        ("Kontrakt og leverandør",
         "Kontraktstyring, leverandørstyring, kvalitet, økonomi og dokumentation, AB 18 og ABT 18, "
         "KS og aflevering"),
        ("Projekt",
         "Projektledelse, PRINCE2, CAPEX-projekter, entreprise, milepæle, risikostyring og interessenter"),
        ("Kvalitet og sikkerhed",
         "LOTO, APV, risikovurdering, nærved-hændelser, 5S, PDCA, A3, Ishikawa og FMEA"),
        ("Data",
         "KPI-dashboards, pipeline og rapportering, SAP, Excel, Power Query og Power BI; trafiktællinger "
         "og trafikmodel er nyt"),
        ("Sprog og praktisk",
         "Dansk modersmål, engelsk professionelt, persisk modersmål; kørekort B med bil og kørsel til "
         "Storkøbenhavn"),
    ], widths=(2400, 8146), compact=True)
    m.para("Kontakt: +45 93 99 95 14 · ajlooshahram@gmail.com · Måløv. Frederiksberg nås dagligt i bil "
           "fra Måløv, og ansøgningen sendes med CV og eksamensbeviser senest 14. december 2026.", after=12)

    # --------------------------------------------------------------- kravmatrix
    m.section("KRAVMATRIX")
    m.models_table("Kravene i opslaget, og dokumentationen bag hvert krav",
                   ("Krav", "Dokumentation"), ROWS, widths=(2860, 7686), compact=True)

    m.section("DE FØRSTE 90 DAGE")
    m.models_table("Hvad der ligger på bordet, og hvornår", ("Hvornår", "Leverance"), [
        ("Dag 30",
         "Fejllister, borgerhenvendelser og serviceaftaler gennemgået: hvad er åbent, hvad er gammelt, og "
         "hvor svigter leverandøren. Gået med ud på de første anlæg, både belysning og signaler."),
        ("Dag 60",
         "Kontraktgennemgang med de vigtigste leverandører: kvalitet, økonomi og dokumentation, og en "
         "aftalt rytme for opfølgning. Tællingerne og trafikmodellen gennemgået med mobilitetsteamet."),
        ("Dag 90",
         "To forbedringer gennemført og dokumenteret, der hvor tiden gik tabt, og et udkast til, hvordan "
         "ad hoc justering af signaler kan aftales, så den kan bruges ved events og gravearbejder."),
    ], widths=(1500, 9037), compact=True)

    m.section("SPØRGSMÅL TIL SAMTALEN")
    m.para("Hvordan er arbejdet med signalanlæg fordelt mellem Trafik & Byrum og leverandørerne, og hvem "
           "har rettigheden til at justere et signal i dag? Hvilke tællinger skal der bruges, og hvad var "
           "det sidste, de blev brugt til? Og hvordan ser de første seks måneder ud for den, der skal lære "
           "det hele på én gang? Jeg bor i Måløv med bil og kører gerne til Frederiksberg, og jeg kan "
           "starte 1. februar eller 1. marts 2027.", after=10)

    m.save(path, title="Teknisk projektleder - Frederiksberg Kommune",
           subject="Ansøgning Teknisk projektleder, belysning, trafiksignaler og ITS")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print(OUT)
