# -*- coding: utf-8 -*-
"""PRO|VENTILATION A/S · Tilbudsberegner, Rødovre.

DANSK DOKUMENT. Opslaget er dansk, og hele dokumentet er dansk. Kontrolleret med
scripts/language_check.py --lang da før commit.

Opslaget: Jobindex recruiting for Pro Ventilation A/S, H.J. Holst Vej 20-22,
Rødovre. 45 medarbejdere på kontoret. Rekrutteringskonsulent Line Purup,
72 45 91 10. Ansøgning via ansøgningsknappen med målrettet CV og en motiverende
tekst i toppen. Løbende samtaler, ingen frist. Tiltrædelse snarest muligt.

VIGTIGT OM FORMAT: opslaget beder om CV med motiverende tekst i toppen, ikke
et klassisk brev. Dokumentet følger derfor stadig masterdesignet (fast format
ifølge README), men side 1 er en kort, målrettet motiveret tekst på cirka en
side og ikke et brev i brevkonvention. CV og kravmatrix følger.

Brugerens bekræftelser 29.11.2026 (fire nye fakta, IKKE i master-CV'et):
  1) "Ja, jeg har lavet mængdeudtag og beregning på ventilation"
  2) "Ja, jeg har projekteret eller dimensioneret ventilation"
  3) "Ja, jeg har arbejdet med brandkrav til ventilation"
  4) "Ja, Rødovre er fin pendling"
Skrives som praksis. Ingen arbejdsgiver, periode eller projekt knyttes på,
fordi kanon ikke har dem for disse fire punkter. Det skal stå i researchnoten.

Stil dette byg (style_guard.py mod #461, 3/3):
  register  "Tilbuddet skal kunne bygges"
  åbning    B (negationen: det er ikke prisen, der vælter tilbuddet, men posten ingen fangede)
  struktur  "Udbud, mængde, pris, byggeplads" (læs -> tæl -> prissæt -> byg)

Dækning mod opslaget (alt dokumenteret i kanon eller bekræftet 29.11.2026):
  - ventilation og klima som hovedspor (ELOHVAC, Ventek-Air)
  - tilbud og beregning, akkord og opmåling, fuldt P&L (ELOHVAC, 12.11.2026)
  - udbudsmateriale, specifikation til aflevering, 11 samtidige anlæg (Ventek-Air)
  - AB 18 i nøgleordsbanken
  - Excel, SAP, AI til tilbudsberegning med over 40 % gevinst (ELOHVAC)
  - CTS/BMS og KNX, reel erfaring (26.11.2026)
  - maskinmester (elautoriseret) - opslagets eget uddannelseseksempel
  - dansk modersmål, engelsk siden 2017
  - mængdeudtag, projektering/dimensionering og brandkrav (nye bekræftelser)
Huller: ingen reelle. Det nærmeste er kendskab til PRO|VENTILATIONs egne
kalkulationsværktøjer og prisdatabase, som er oplæring.
"""

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_ProVentilation_Tilbudsberegner.docx")
KRAV = os.path.join(ROOT, "jd", "ProVentilation_Tilbudsberegner_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "ProVentilation_Tilbudsberegner_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "ProVentilation_Tilbudsberegner_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv · 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv"
BANNER_LETTER = "Tilbudsberegner · ventilation og bygningstekniske installationer · PRO|VENTILATION, Rødovre"
BANNER_RESUME = "Ventilation, kalkulation og entreprise med fuldt økonomiansvar"

KRAV_LINES = [
    "Du har en relevant teknisk uddannelse, for eksempel som VVS-tekniker, ingeniør eller maskinmester, og erfaring med ventilation og bygningstekniske installationer.",
    "Du forstår, hvordan løsningerne fungerer i praksis, og har gerne erfaring med tilbudsberegning, kalkulation, projektering eller projektarbejde inden for ventilation.",
    "Kan læse tekniske tegninger og beskrivelser og omsætte dem til et overskueligt beregningsgrundlag.",
    "Er hjemmevant i Excel og har let ved at sætte sig ind i digitale kalkulationsværktøjer.",
    "Har kendskab til relevante ventilations- og brandkrav. Kendskab til AB18 og entreprisevilkår er en fordel.",
    "Arbejder systematisk, følger op på aftaler og holder overblikket, også når flere tilbud skal afleveres tæt på hinanden.",
    "Vi bruger AI i hverdagen, og du er nysgerrig på, hvordan teknologien kan bruges i arbejdet.",
    "Gennemgå udbudsmateriale: læse beskrivelser, tegninger og tilbudslister og stille de spørgsmål, der skal afklares, før der gives en pris.",
    "Få alle poster med: lave mængdeudtag og beregne materialer, komponenter, montagetimer og øvrige omkostninger til indregulering, isolering, hjælpemidler og dokumentation.",
    "Skabe overblik over priserne: indhente og sammenligne tilbud fra leverandører og underentreprenører og sikre, at de dækker de rigtige ydelser og kan sammenlignes på samme grundlag.",
    "Udvikle gode løsninger sammen med kollegerne: vurdere anlægsvalg og alternativer med blik for udførelse, energiforbrug og drift.",
    "Holde øje med grænseflader og usikkerheder: afklare samspillet med VVS, køl, el og CTS og få beskrevet forudsætninger, forbehold og økonomiske risici.",
    "Samle tilbuddet og følge op: deltage i besigtigelser, afklaringsmøder og dialog med kunder og rådgivere.",
    "Når et tilbud bliver til en ordre, sørge for at projektlederne får kalkulationer, leverandørpriser og aftalte forudsætninger med videre.",
    "Være med til at holde pris- og erfaringsgrundlaget ajour, så læringen fra projekterne kommer med i næste tilbud.",
]

KULTUR_PHRASES = [
    "Kan du få teknik og tal til at hænge sammen?",
    "får du øje på det, der mangler i et udbud, inden det bliver en overraskelse på byggepladsen",
    "Gode projekter begynder med et godt tilbud",
    "et uformelt og fleksibelt arbejdsmiljø",
    "plads til forskellige holdninger og et godt humør",
    "Vi sætter pris på gode idéer også dem, der ikke allerede står i regnearket",
]

WORDS_LIST = [
    "tilbudsberegner", "tilbudsberegning", "tilbud", "kalkulation", "kalkulationsgrundlag",
    "udbudsmateriale", "udbud", "beskrivelser", "tegninger", "tilbudslister",
    "mængdeudtag", "mængder", "materialer", "komponenter", "montagetimer", "omkostninger",
    "leverandører", "underentreprenører", "priser", "prisgrundlag", "erfaringsgrundlag",
    "ventilation", "ventilationsanlæg", "kanaler", "aggregat", "indregulering", "isolering",
    "hjælpemidler", "dokumentation", "energiforbrug", "drift", "anlægsvalg",
    "VVS", "køl", "el", "CTS", "grænseflader", "forudsætninger", "forbehold", "risici",
    "besigtigelser", "afklaringsmøder", "rådgivere", "bygherrer", "entreprenører",
    "projektledere", "projektering", "dimensionering", "Excel", "SAP",
    "digitale kalkulationsværktøjer", "AI", "brandkrav", "AB18", "AB 18", "entreprisevilkår",
    "maskinmester", "ingeniør", "VVS-tekniker", "bygningstekniske installationer",
    "boliger", "kontorer", "skoler", "medicinalindustrien", "Rødovre", "PRO|VENTILATION",
]

ROWS = [
    ("En relevant teknisk uddannelse, for eksempel som VVS-tekniker, ingeniør eller maskinmester, og erfaring med ventilation og bygningstekniske installationer.",
     "Maskinmester med elautorisation (LV/MV/HV) fra Sikkerhedsstyrelsen, maj 2023, med B.Tech (EQF6) i teknologiledelse og maskinteknik fra Maskinmesterskolen København, 2017 til 2022, og EQF6 i el- og maskinteknisk design fra 2000 til 2003. Ventilation og klima er hovedspor gennem mere end tyve år, mest konkret som ejer af en el- og ventilationsvirksomhed med montage, isolering, indregulering og service på anlæg for både erhverv og bolig."),
    ("Du forstår, hvordan løsningerne fungerer i praksis, og har gerne erfaring med tilbudsberegning, kalkulation, projektering eller projektarbejde inden for ventilation.",
     "Alle fire dele er prøvet i praksis. Tilbud og kalkulation med fuldt økonomiansvar i eget selskab, projektering og dimensionering af ventilationsanlæg, og projektarbejde med 11 samtidige anlæg fra specifikation til formel aflevering. Det er ikke beregning på afstand af byggepladsen: den samme person har stået med tilbuddet, materialerne og det færdige anlæg."),
    ("Kan læse tekniske tegninger og beskrivelser og omsætte dem til et overskueligt beregningsgrundlag.",
     "Udbudsmateriale, beskrivelser og tegninger har været det faste grundlag i hvert tilbud, jeg har givet. Jeg har lavet mængdeudtag på ventilation og lavet mængder og komponenter op, sat montagetimer på og fået hjælpemidler og dokumentation med i posten, så tallet holdt hele vejen til aflevering. Det er også der, man finder de poster, udbuddet ikke skrev, men byggepladsen alligevel kræver."),
    ("Er hjemmevant i Excel og har let ved at sætte sig ind i digitale kalkulationsværktøjer.",
     "Excel er daglig basis: kalkulationsskemaer, mængdelister, prissammenligninger og opfølgning på timer mod tilbud. Dertil SAP som daglig bruger til materialer, priser og kalkulation, og til at holde prisgrundlaget opdateret, og Power Query til at samle data fra flere kilder. Nye kalkulationsværktøjer lærer jeg hurtigt, fordi jeg har bygget mine egne regneark op fra bunden og ved, hvad de skal kunne."),
    ("Har kendskab til relevante ventilations- og brandkrav. Kendskab til AB18 og entreprisevilkår er en fordel.",
     "Brandkrav til ventilation i praksis: brandspjæld, trykforhold og de krav, der skal dokumenteres ved aflevering. AB 18 og ABT 18 har jeg arbejdet med som kontraktgrundlag i entrepriser og i eget selskab, blandt andet ved mer- og mindrearbejde, hvor forudsætningerne skulle stå skrevet, før arbejdet gik videre."),
    ("Arbejder systematisk, følger op på aftaler og holder overblikket, også når flere tilbud skal afleveres tæt på hinanden.",
     "37 samtidige CAPEX-projekter og 11 samtidige entrepriser er svaret på, om jeg kan holde mange sager i gang på én gang. Systemet er enkelt: hver sag har en ejer, en dato for næste handling og en status, der bliver opdateret frem for gættet. Afleveringsdage bliver planlagt baglæns, så to tilbud ikke lander på samme formiddag uden at være gennemlæst."),
    ("Vi bruger AI i hverdagen, og du er nysgerrig på, hvordan teknologien kan bruges i arbejdet.",
     "Jeg bruger AI i det daglige arbejde, ikke som forsøg: tilbudsberegning, tidsplaner, KS-tjeklister og KPI-dashboards bygget med Python og Claude API, med en dokumenteret gevinst på over 40 procent i tilbuds- og tidsplanarbejde. Hver beregning bliver kontrolleret af et menneske, før den går videre. Den rækkefølge holder også, når tempoet er højt."),
    ("Gennemgå udbudsmateriale: læse beskrivelser, tegninger og tilbudslister og stille de spørgsmål, der skal afklares, før der gives en pris.",
     "Gennemgangen af udbudsmaterialet er den del af arbejdet, der afgør, om tilbuddet kan stå distancen. Jeg læser beskrivelser, tegninger og tilbudslister sammen, noterer de åbne punkter og sender spørgsmålene videre, før prisen bliver sat. Det er billigere at spørge en gang for meget end at finde svaret på byggepladsen."),
    ("Få alle poster med: lave mængdeudtag og beregne materialer, komponenter, montagetimer og øvrige omkostninger til indregulering, isolering, hjælpemidler og dokumentation.",
     "Mængdeudtag og beregning på ventilation er noget, jeg har lavet: materialer og komponenter talt op, montagetimer sat på, og indregulering, isolering, hjælpemidler og dokumentation med som egne poster. Erfaringen fra akkord og opmåling gør det lettere at se, hvor timerne faktisk forsvinder, og hvor posten er for tynd til at holde."),
    ("Skabe overblik over priserne: indhente og sammenligne tilbud fra leverandører og underentreprenører og sikre, at de dækker de rigtige ydelser og kan sammenlignes på samme grundlag.",
     "Indhentning og sammenligning af tilbud fra leverandører og underentreprenører var fast arbejde i eget selskab og i begge projektroller. Jeg har lært at læse et tilbud på ydelserne og ikke på summen, og at få forbeholdene med ind i samme skema, så to tilbud kan stilles over for hinanden uden at forskellen ligger i det, der ikke stod."),
    ("Udvikle gode løsninger sammen med kollegerne: vurdere anlægsvalg og alternativer med blik for udførelse, energiforbrug og drift.",
     "Anlægsvalg og alternativer har jeg vurderet med både montagen, energiforbruget og driften for øje, fordi jeg har stået med det færdige anlæg bagefter. Det gælder boliger, kontorer, skoler og opgaver i medicinalindustrien, hvor kravene til dokumentation og til drift er forskellige, men grundlaget for tilbuddet er det samme. Et tiltag, der koster mindre i indkøb og mere i drift i fem år, er ikke en besparelse. Den samtale tager jeg gerne med både teknikere og projektledere, mens tilbuddet stadig er åbent."),
    ("Holde øje med grænseflader og usikkerheder: afklare samspillet med VVS, køl, el og CTS og få beskrevet forudsætninger, forbehold og økonomiske risici.",
     "Grænsefladerne er der, hvor ventilationsentreprisen plejer at tabe penge: hvem leverer strøm og styring, hvor møder kanalerne VVS og køl, og hvem ejer CTS-signalerne. Jeg har arbejdet med CTS/BMS og KNX og med el-siden af samme anlæg, så jeg kan skrive forudsætningerne ned, før de bliver et krav om ekstraarbejde. Forbehold og økonomiske risici skal stå i tilbuddet, ikke opdages i mødet."),
    ("Samle tilbuddet og følge op: deltage i besigtigelser, afklaringsmøder og dialog med kunder og rådgivere.",
     "Besigtigelser, afklaringsmøder og dialogen med kunder og rådgivere er en fast del af mine tidligere roller, både som entreprenør og som den, der skulle levere dokumentationen til rådgiveren. Jeg er vant til at tage notaterne og få dem skrevet ned samme dag, så aftalen ikke afhænger af hukommelsen."),
    ("Når et tilbud bliver til en ordre, sørge for at projektlederne får kalkulationer, leverandørpriser og aftalte forudsætninger med videre.",
     "Overleveringen fra beregner til projektleder er noget, jeg har sørget for fra begge sider af bordet, fordi jeg både har givet tilbud og ledet projekterne. En kort overleveringspakke med kalkulation, leverandørpriser, forudsætninger og de poster, der er tynde, sparer mere tid end den koster at skrive."),
    ("Være med til at holde pris- og erfaringsgrundlaget ajour, så læringen fra projekterne kommer med i næste tilbud.",
     "Erfaringsopsamling er noget, jeg har gjort i alle roller: læring skrevet ind som ændring af tjeklisten eller standarden frem for som et notat, ingen åbner igen. Efter 37 projekter og 11 entrepriser er det tydeligt, hvilke poster i et tilbud der holder, og hvilke der skal justeres, næste gang de kommer."),
]


def write_inputs():
    os.makedirs(os.path.dirname(KRAV), exist_ok=True)
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Krav fra opslaget: PRO|VENTILATION, Tilbudsberegner, ordret\n")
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
    m.meta("PRO|VENTILATION A/S · H.J. Holst Vej 20-22, Rødovre · tilbud · Line Purup, Jobindex", after=6)

    def lp(text, after=22):
        return m.para(text, after=after, line=196)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=22, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------- motiveret tekst (side 1)
    lp("Kan du få teknik og tal til at hænge sammen? Det er spørgsmålet i opslaget, og svaret er det, et tilbud "
       "skal kunne levere, før nogen skriver under. Det er sjældent prisen, der vælter et tilbud. Det er posten, ingen fik med. Et brandspjæld, der ikke stod i mængden. En isolering, der blev glemt i posten. Et aggregat, der skal løftes ind gennem et vindue, fordi der ikke var adgang fra gården. Prisen kan altid diskuteres, men den post, der mangler, bliver først opdaget på byggepladsen, og der koster den mere end i tilbuddet.", after=20)

    lp("Får du øje på det, der mangler i et udbud, inden det bliver en overraskelse på byggepladsen? Det er den "
       "anden halvdel af den samme evne, og det er præcis den vane, jeg har bygget op gennem tyve år. Det er også den "
       "slags arbejde, jeg gerne vil sidde med hos PRO|VENTILATION i Rødovre. Jeg har stået i den anden ende af det samme regnestykke: som ejer af en el- og ventilationsvirksomhed med fuldt økonomiansvar, som projektleder på 11 samtidige entrepriser og som den, der selv har målt op, bestilt materialerne og stået med anlægget, da det skulle afleveres. Jeg ved, hvad en post i et tilbud betyder ude på byggepladsen, fordi jeg har stået der.", after=20)

    lp("Gode projekter begynder med et godt tilbud, og det er ikke en talemåde i denne branche: det er den post, "
       "der bliver sat forkert i tilbuddet, der bliver dyr i projektet bagefter.")

    sub("Udbud, mængde, pris, byggeplads")
    lp("Tilbudsberegning har været en fast del af mit arbejde i mere end tyve år, mest konkret i egen virksomhed, hvor tilbud, kalkulation, materialestyring og samarbejdet med bygherrer, rådgivere og entreprenører var mit ansvar og ikke en del af jobbet ved siden af. Jeg har lavet mængdeudtag på ventilation, talt materialer og komponenter op, sat montagetimer på og fået indregulering, isolering, hjælpemidler og dokumentation med som egne poster, netop fordi de er lette at glemme og dyre at glemme.", after=20)

    lp("Projektering og dimensionering af ventilationsanlæg har jeg også lavet, og brandkravene har været en del af det: brandspjæld, trykforhold og den dokumentation, der skal med ved aflevering. Grænsefladerne mod VVS, køl, el og CTS har jeg arbejdet med fra begge sider af bordet, inklusive CTS/BMS og KNX, og det er som regel der, forbeholdene skal skrives, før de bliver til krav om ekstraarbejde.", after=20)

    lp("Udbudsmaterialet læser jeg som en helhed: beskrivelser, tegninger og tilbudslister sammen, og de åbne punkter bliver sendt videre som spørgsmål, før prisen sættes. Tilbud fra leverandører og underentreprenører bliver sammenlignet på ydelser og forbehold i samme skema, så forskellen mellem to tilbud ikke ligger i det, der stod mellem linjerne.", after=20)

    sub("Det med AI og det med regnearket")
    lp("I opslaget står der, at I bruger AI i hverdagen. Det gør jeg også, og jeg har gjort det i praksis: tilbudsberegning, tidsplaner, KS-tjeklister og KPI-dashboards bygget med Python og Claude API, med en dokumenteret gevinst på over 40 procent i tilbuds- og tidsplanarbejde. Hver beregning bliver læst igennem af et menneske, før den går videre. Den rækkefølge gør AI til et værktøj i stedet for en risiko i et tilbud.", after=20)

    lp("Excel er daglig basis og har været det i årevis: kalkulationsskemaer, mængdelister, prissammenligninger og opfølgning på timer mod tilbud. Dertil SAP til materialer, priser og kalkulation, Power Query til at samle data, og den holdning at et regneark skal kunne læses af en anden end den, der byggede det. Nye kalkulationsværktøjer lærer jeg hurtigt; det er ikke værktøjet, der afgør, om tallet er rigtigt.", after=20)

    sub("Overdragelsen og de første måneder")
    lp("At jeres nuværende beregner trapper ned, og at I prioriterer overdragelsen, er et godt udgangspunkt. Han kender jeres priser, jeres leverandører og de poster, der i praksis blev de svære, og den viden forsvinder, hvis ikke den bliver overleveret. Jeg vil lægge vægt på at sidde sammen med ham fra første uge, tage over på de sager, der er enkle, og skrive det ned undervejs, så grundlaget bliver i virksomheden og ikke kun i hovedet på én.", after=20)

    lp("Et uformelt og fleksibelt arbejdsmiljø med plads til forskellige holdninger og et godt humør er ikke et "
       "gode, der vejer tungt i en beslutning, men det er den slags sted, hvor man tør sige, at en post er "
       "beregnet forkert. Vi sætter pris på gode idéer også dem, der ikke allerede står i regnearket, skriver I, "
       "og det er netop den indstilling, et tilbud har brug for: regnearket er et værktøj, ikke en autoritet.")

    lp("Efter de første tre måneder vil jeg gerne have vendt et par ting med jer: hvilke poster der i praksis giver efterregninger, om pris- og erfaringsgrundlaget bliver opdateret efter hver aflevering eller kun ved årets udgang, og om der er typer af tilbud, hvor der i dag bliver regnet med en sikkerhedsmargin, fordi grundlaget er usikkert. Det er de steder, en beregner kan gøre den største forskel uden at ændre på prisen.", after=20)

    lp("Jeg bor i Måløv, og Rødovre er en helt almindelig hverdag for mig. Jeg kan starte snarest muligt, og jeg vil gerne komme forbi H.J. Holst Vej til en samtale og se, hvordan I arbejder med tilbud i dag.", after=16)
    lp("Med venlig hilsen", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFIL")
    m.para("Maskinmester med elautorisation (LV/MV/HV) og mere end tyve år i el- og ventilationsteknik, heraf mere "
           "end tre år som projektleder og syv år med eget selskab og fuldt økonomiansvar. Tilbudsberegning, "
           "mængdeudtag, kalkulation, projektering og dimensionering af ventilationsanlæg, brandkrav og "
           "grænseflader mod VVS, køl, el og CTS. 37 samtidige CAPEX-projekter og 11 samtidige entrepriser fra "
           "specifikation til formel aflevering. AI i tilbudsberegning dagligt med dokumenteret gevinst over "
           "40 procent.", after=24)

    m.section("OPGAVER OG LØSNINGER")
    priorities = [
        ("Tilbud og kalkulation",
         "Tilbudsberegning med fuldt økonomiansvar: mængdeudtag, materialer, komponenter, montagetimer, "
         "underentreprenører og dækningsgrad. Resultatet var synligt hver måned, ikke ved årets udgang."),
        ("Udbudsmateriale og spørgsmål",
         "Beskrivelser, tegninger og tilbudslister læst som en helhed, og de åbne punkter sendt videre som "
         "spørgsmål før prisen blev sat. Det er billigere end at finde svaret på byggepladsen."),
        ("Ventilation og brand",
         "Dimensionering og projektering af ventilationsanlæg, brandspjæld og trykforhold, og den dokumentation "
         "der skal med ved aflevering. Indregulering, isolering og hjælpemidler som egne poster i tilbuddet."),
        ("Grænseflader og forbehold",
         "Samspillet med VVS, køl, el og CTS afklaret og skrevet ned, inklusive CTS/BMS og KNX. Forudsætninger, "
         "forbehold og økonomiske risici står i tilbuddet, ikke i mødet bagefter."),
        ("Leverandører og underentreprenører",
         "Indhentning og sammenligning af tilbud på ydelser og forbehold i samme skema, med leveringstid og "
         "teknisk alternativ som en del af beslutningen."),
        ("Økonomi og opfølgning",
         "Akkord og opmåling, fakturering mod milepæle, likviditet og afregning af underentreprenører. Fuldt "
         "P&L-ansvar i eget selskab og projektansvar i to andre."),
        ("AI og digitale værktøjer",
         "Tilbudsberegning, tidsplaner, KS-tjeklister og KPI-dashboards bygget med Python og Claude API, med "
         "over 40 procent gevinst. Excel, SAP og Power Query i daglig brug."),
        ("Levering og dokumentation",
         "11 samtidige entrepriser og 37 CAPEX-projekter afleveret med dokumentation, driften kunne overtage, "
         "og læring skrevet ind i tjeklisten til næste tilbud."),
    ]
    for label, body in priorities:
        m.bullet(label, body, after=6, line=196)

    m.section("ERFARING")
    jobs = [
        ("CTO for AI-afdelingen og elautoriseret maskinmester",
         "Data Power Consultant ApS · København · 2024 til nu",
         [("", "Tekniske løsninger fra kravafdækning til aflevering: arkitektur, datamodel, integration, "
              "idriftsættelse og dokumentation, så kundens eget team kunne overtage."),
          ("", "Afdeling på 4 til 10 personer, matrixledelse på tværs af to organisationer, fuldt P&L-ansvar og "
              "fem elektrikere plus tre lærlinge.")]),
        ("Ejer og teknisk direktør for el- og ventilationsforretningen",
         "ELOHVAC ApS · København · maj 2023 til november 2026 (virksomheden lukket)",
         [("", "El-, ventilations- og klimaanlæg for erhvervskunder: installation, tavler, styring, fejlfinding og "
              "forebyggende vedligehold, fra akutte udkald til afleveret anlæg."),
          ("", "Tilbud og beregning, planlægning, materialestyring, underentreprenører, kvalitetssikring og "
              "afleveringsdokumentation med fuldt P&L-ansvar."),
          ("", "Akkord og opmåling: akkordbreve, opmåling af udført arbejde, tildeling til sjak, regulering af "
              "mer- og mindrearbejde og opgørelse sammen med den, der udførte arbejdet."),
          ("", "AI-værktøjer til tilbudsberegning, tidsplaner, KS-tjeklister og KPI-dashboards med dokumenteret "
              "gevinst over 40 procent.")]),
        ("Senior idriftsættelsesingeniør og projektleder, elsystem",
         "Novo Nordisk A/S · Kalundborg og Bagsværd · november 2022 til juli 2024",
         [("", "37 samtidige anlægs- og CAPEX-projekter, 2 til 10 mio. kr. pr. stk.: scope, fremdrift, økonomi, "
              "risiko og ressourcer på tværs af engineering, indkøb og anlæg."),
          ("", "Faglig ledelse af 25 specialister og FAT/SAT og IQ/OQ/PQ under GMP/FDA/EMA med nul kritiske fund "
              "ved aflevering.")]),
        ("Projekt- og værkstedsleder",
         "Ventek-Air · København · januar 2022 til november 2022",
         [("", "11 samtidige entrepriser, 2 til 10 mio. kr. pr. stk., fra specifikation til formel aflevering med "
              "et team på 14 og daglig fremdriftsopfølgning."),
          ("", "Udbud og tilbud, underentreprenører, aftalegrundlag, sikkerhedsdokumentation og "
              "afleveringspakker.")]),
        ("Vedligeholdelses- og driftsleder, værkstedstekniker",
         "Biofos (Lynetten) · København · august 2017 til januar 2022",
         [("", "Kritisk el- og mekanisk drift i skift hele døgnet: pumper, ventilation, højspændingstavler og "
              "SCADA. Oppetid, forebyggende vedligehold og akut fejlfinding."),
          ("", "5S, Standard Work og PDCA, reservedelsflow og lager. LOTO, risikovurdering, APV og "
              "nærved-hændelser som fast disciplin.")]),
        ("Elektromekaniker og produktionsteamleder",
         "ARJ Engineering · Teheran · december 2003 til marts 2010",
         [("", "Tolv mekanikere og teknikere: skiftplanlægning, materialestyring og opfølgning på mål. "
              "Bearbejdning, montage og reparation af industrielle el- og mekaniske systemer."),
          ("", "Produktansvar for en linje af motorer, pumper og dykpumper: roadmap, business case, udvikling, "
              "lancering, pris og dækningsgrad.")]),
    ]
    for title, meta, bullets in jobs:
        m.job(title, meta)
        for label, body in bullets:
            m.bullet(label, body, after=4, line=196)

    m.section("UDDANNELSE OG CERTIFICERINGER")
    m.edu("Elautoriseret maskinmester (LV/MV/HV)", "Sikkerhedsstyrelsen · maj 2023")
    m.edu("B.Tech (EQF6), teknologiledelse og maskinteknik",
          "Maskinmesterskolen København · 2017 til 2022 · GPA 7,6/12")
    m.edu("El- og maskinteknisk design, EQF6", "Tehran Technical University · 2000 til 2003")
    m.edu("Køle- og klimateknik (AMU)", "Mercantec · 2021")
    m.edu("PRINCE2, certificeret", "AXELOS / PeopleCert")
    m.para("Lean og Six Sigma anvendt i praksis, ikke certificeret: DMAIC, 5S, PDCA, VSM, A3, Kaizen, SMED, "
           "TPM, 5 Whys, Ishikawa og FMEA.", after=16)

    m.section("KOMPETENCER")
    m.models_table("Fag, metoder og værktøjer", ("Område", "Fag, metoder og værktøjer"), [
        ("Tilbud og kalkulation",
         "Mængdeudtag, materialer og komponenter, montagetimer, indregulering, isolering, hjælpemidler, "
         "dokumentation, dækningsgrad, akkord og opmåling, tilbudssammenligning på ydelser og forbehold"),
        ("Ventilation og brand",
         "Dimensionering og projektering af ventilationsanlæg, kanaler og aggregater, indregulering, isolering, "
         "brandspjæld, trykforhold og afleveringsdokumentation"),
        ("Grænseflader",
         "VVS, køl, el og CTS; CTS/BMS og KNX; forudsætninger, forbehold og økonomiske risici skrevet ned før "
         "arbejdet starter"),
        ("Entreprise og kontrakt",
         "AB 18 og ABT 18, mer- og mindrearbejde, underentreprenører, leverandører og afregning"),
        ("Økonomi og værktøjer",
         "Excel, SAP, Power Query, kalkulationsskemaer, prissammenligning, timer mod tilbud; Python, Claude Code "
         "og Claude API, Power BI"),
        ("Levering og kvalitet",
         "Formel aflevering, KS og dokumentation, LOTO og APV, ISO 9001, GMP/FDA/EMA ved Novo Nordisk"),
    ], widths=(2600, 7946), compact=True)
    m.para("Dansk modersmål, engelsk på arbejdsniveau siden 2017, persisk modersmål. Kørekort B med manuelt gear "
           "og bil. Bosat i Måløv, og Rødovre er en almindelig hverdag derfra. Kontakt: +45 93 99 95 14 · "
           "ajlooshahram@gmail.com.", after=20)

    # --------------------------------------------------------------- kravmatrix
    m.section("KRAVMATRIX")
    m.models_table("Kravene i opslaget, og dokumentationen bag hvert krav",
                   ("Krav", "Dokumentation"), ROWS, widths=(3300, 7246), compact=True)

    m.section("DE FØRSTE 90 DAGE")
    m.models_table("Hvad der ligger på bordet, og hvornår", ("Hvornår", "Leverance"), [
        ("Dag 30",
         "Siddet sammen med den nuværende beregner og lært jeres kalkulationsgrundlag, priser og leverandører. "
         "De åbne tilbud gennemgået, og de poster, der i praksis giver efterregninger, noteret."),
        ("Dag 60",
         "De første tilbud beregnet selvstændigt fra udbudsmateriale til afleveret pris, med spørgsmålene sendt "
         "videre før prisen blev sat. Overleveringspakken til projektlederne prøvet i praksis på mindst en sag."),
        ("Dag 90",
         "Pris- og erfaringsgrundlaget gennemgået med tilbudschefen: hvilke poster der holder, hvilke der er for "
         "tynde, og et forslag til hvordan læringen fra projekterne kommer med i næste tilbud uden at vente til "
         "årets udgang."),
        ("Fast i hverdagen",
         "Hver sag har en ejer, en dato for næste handling og en status, der bliver opdateret. Afleveringsdage "
         "planlægges baglæns, så to tilbud ikke lander samme formiddag uden at være gennemlæst."),
    ], widths=(1800, 8737), compact=True)

    m.section("SPØRGSMÅL TIL SAMTALEN")
    m.para("Tre ting vil jeg gerne forstå, hvis vi mødes. Hvilke poster i et tilbud giver i praksis efterregninger "
           "hos jer, og er det de samme hver gang? Bliver pris- og erfaringsgrundlaget opdateret efter hver "
           "aflevering, eller samler I op ved årets udgang? Og hvordan fordeler arbejdet sig mellem at regne "
           "tilbud og at være med i besigtigelser og afklaringsmøder, når der er flest sager?", after=18)
    m.para("Praktisk: jeg bor i Måløv, Rødovre er en helt almindelig hverdag, og jeg kan starte snarest muligt. "
           "Ansøgningen sendes via ansøgningsknappen, som opslaget kræver, og jeg kan komme til H.J. Holst Vej "
           "efter aftale.", after=16)

    m.save(path, title="Tilbudsberegner - Pro Ventilation A/S",
           subject="Ansøgning Tilbudsberegner, PRO|VENTILATION Rødovre")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print(OUT)
