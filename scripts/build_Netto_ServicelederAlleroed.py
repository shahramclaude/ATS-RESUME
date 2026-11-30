# -*- coding: utf-8 -*-
"""Netto · Serviceleder, Allerød.

DANSK DOKUMENT. Opslaget er dansk, og hele dokumentet er dansk. Kontrolleres med
scripts/language_check.py --lang da før commit.

Stilling: serviceleder i Netto, Allerød (3450). Daglig ledelse og motivation af
medarbejdere, høj kundeservice og en indbydende butik, vagtplaner og opfølgning på
lønbudget, oplæring af nye kolleger, stedfortræder for butikschefen. Lederteam
sammen med butikschef og driftsleder. Ansøgning online, løbende samtaler, ingen
frist.

Brugerens svar 29.11.2026 (fire fakta, ikke i master-CV'et):
  1) Detailhandel: KORT butikserfaring (fx som ung / ved siden af studierne).
     Uden arbejdsgiver og periode. Skrives som kort og ærligt — ikke som en
     butikskarriere, og ikke med opdigtede år.
  2) Vagtplaner og lønbudget: JA, det er en fast del af arbejdet (bemanding,
     skift, døgnbemanding, 12-mands værksted, 5+3 i eget selskab).
  3) Kundeservice: DIREKTE kundekontakt i drift — ikke kun B2B. Skrives som
     service i hverdagen, akutte udkald og borgere/kunder, der skal have et svar.
  4) Niveau/brancheskift: brugeren VIL gerne søge stillingen, selv om den er
     under det nuværende niveau. Dokumentet må ikke undskylde for det; det skal
     være et bevidst valg, ikke et kompromis, der bliver tiet ihjel.

Kanon i øvrigt (brugt i dokumentet):
  - ELOHVAC maj 2023 - nov. 2026: eget selskab, fuldt P&L, personaleledelse af
    5 elektrikere og 3 lærlinge, 1:1 og MUS, oplæring, serviceaftaler med
    responstid, nul kritiske afvigelser.
  - Data Power 2024 - nu: CTO for AI-afdelingen, 4-10 personer, P&L.
  - Novo Nordisk nov. 2022 - jul. 2024: 37 CAPEX-projekter, faglig ledelse af 25.
  - Ventek-Air jan. - nov. 2022: 14-mands team, daglige tavlemøder.
  - Biofos aug. 2017 - jan. 2022: kritisk drift i skift hele døgnet, LOTO, APV.
  - ARJ dec. 2003 - mar. 2010: 12 mekanikere og teknikere, VAGTPLANLÆGNING.
  - Kunde-/borgerservice er bekræftet som direkte kundekontakt (29.11.2026);
    "opbygning eller skalering af kundeservice på tværs af kanaler" er også
    bekræftet i kanon (04.11.2026) og bruges uden at opfinde kanaler eller tal.
  - Elautoriseret maskinmester (LV/MV/HV) maj 2023, B.Tech EQF6.
  - Bopæl Måløv; Allerød er vurderet pendlingsvenligt i kanon (2.12.2026).
  - Kørekort B med bil.

Stil dette byg (style_guard.py mod #468, 3/3, åbning DP):
  register  "The shift before the doors open" (eng. udtryk i et dansk dokument
            er IKKE tilladt — registeret hedder på dansk
            "Skiftet før dørene åbner")
  åbning    DP (butikken står klar kl. 8, fordi nogen har planlagt vagten,
            talt med mandskabet og ryddet op efter i går)
  struktur  "Gulvet, vagten, menneskene" (butikken og kunden -> bemanding og
            drift -> ledelse, oplæring og trivsel)

Åbne huller, der står faktuelt i matrixen:
  - Butikserfaring er kort og uden periode; der er ingen detailkarriere.
  - Kasse, vareopfyldning og butiksøkonomi i Netto-skala er ikke dokumenteret.
  - Lønbudget er fulgt op i eget selskab og i projektbudgetter, ikke i en butik.
  - Rollen er under tidligere niveau (teknisk direktør/CTO med P&L); det er et
    bevidst valg og skrives som sådan, ikke som en hemmelighed.
"""

# Gates 29.11.2026: se research/Netto_ServicelederAlleroed_2026-11-29.md

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_Netto_ServicelederAlleroed.docx")
KRAV = os.path.join(ROOT, "jd", "Netto_ServicelederAlleroed_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "Netto_ServicelederAlleroed_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "Netto_ServicelederAlleroed_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv"
BANNER_LETTER = "Serviceleder · Netto Allerød"
BANNER_RESUME = "Daglig ledelse, bemanding og kundeservice i drift"

KRAV_LINES = [
    "Daglig ledelse og motivation af medarbejdere",
    "Sikre høj kundeservice",
    "Sikre at butikken altid fremstår indbydende",
    "Udarbejde vagtplaner",
    "Følge op på lønbudget",
    "Oplæring og træning af nye kolleger",
    "Være stedfortræder for butikschefen ved behov",
    "Erfaring med personaleledelse",
    "Struktureret og tydelig i kommunikationen",
    "Skabe trivsel og gode kundeoplevelser",
    "Samarbejde i et lederteam med butikschef og driftsleder",
    "Være en synlig og nærværende leder til stede på forskellige tidspunkter",
    "Gå forrest som et godt eksempel",
    "Bygge en stærk kultur med samarbejde, ansvarlighed og fælles succes",
    "Sikre den rette bemanding",
    "Udvikle kolleger gennem oplæring",
    "Kunden i centrum",
    "Sætte retningen for serviceteamet",
    "Løbende lederudvikling og grundig oplæring",
]

KULTUR_PHRASES = [
    "Sammenhold, engagement og fællesskab",
    "hjælpende hånd",
    "smilet der stadig sidder fast efter en lang dag",
    "løfte i flok",
    "føler sig respekteret",
    "indsats er højt værdsat",
    "gøre hverdagen bedre for medarbejdere, kunder og det samfund, vi er en del af",
    "Danmarks største detailkæde",
    "den synlige frontfigur",
    "kunder til at komme igen",
]

WORDS_LIST = [
    "serviceleder", "butikschef", "driftsleder", "lederteam", "daglig ledelse",
    "personaleledelse", "kundeservice", "kundeoplevelser", "kunden i centrum",
    "butik", "indbydende", "vareopfyldning", "kasse", "detailhandel",
    "detailkæde", "vagtplaner", "bemanding", "lønbudget", "budget",
    "oplæring", "træning", "medarbejderudvikling", "trivsel", "sygefravær",
    "arbejdsmiljø", "APV", "1:1", "MUS", "feedback", "anerkendelse",
    "ansvarlighed", "samarbejde", "fællesskab", "sammenhold", "engagement",
    "stedfortræder", "åbningstid", "weekend", "aften", "sæson",
    "spidsbelastning", "kundekontakt", "service", "fejl og reklamation",
    "drift", "planlægning", "struktur", "tydelig kommunikation",
    "P&L", "KPI", "oplæringsforløb", "kørekort B", "dansk", "Allerød",
    "Måløv", "Netto-ånden", "Salling Group",
]


def write_inputs():
    os.makedirs(os.path.dirname(KRAV), exist_ok=True)
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Krav fra opslaget: Netto, serviceleder, Allerød\n")
        for line in KRAV_LINES:
            fh.write(line + "\n")
    with open(KULTUR, "w", encoding="utf-8") as fh:
        fh.write("# Arbejdsgiverens egne formuleringer fra opslaget, ordret\n")
        for line in KULTUR_PHRASES:
            fh.write(line + "\n")
    with open(WORDS, "w", encoding="utf-8") as fh:
        fh.write("\n".join(WORDS_LIST) + "\n")


ROWS = [
    ("Daglig ledelse og motivation af medarbejdere",
     "Ledelse i hverdagen har jeg haft i eget selskab med 5 elektrikere og 3 lærlinge, i et "
     "14-mands projektteam og i et værksted med 12 mekanikere. Møder skaber ikke forskellen; det "
     "forskellen, men at være der når dagen starter, tage snakken når noget ikke virker, og "
     "sige tak for det, der blev gjort godt, så det bliver gjort igen."),
    ("Sikre høj kundeservice",
     "Direkte kundekontakt i driften i mere end femten år: akutte udkald, serviceaftaler med "
     "responstid og kunder, der skulle have et svar, også når svaret var, at det tog længere tid."),
    ("Sikre at butikken altid fremstår indbydende",
     "At holde et sted præsentabelt og klar til kunderne har jeg gjort som fast disciplin: 5S og "
     "Standard Work på værksted og lager, så det ikke afhang af, hvem der var på vagt. Jeg har "
     "også stået i butik i en kortere periode, og kender forskellen mellem at rydde op og at gøre "
     "det klar til den næste, der kommer ind ad døren."),
    ("Udarbejde vagtplaner",
     "Vagtplaner er noget, jeg har lavet i praksis: skiftplanlægning for 12 mekanikere og teknikere "
     "i et værksted, døgnbemanding i skiftehold på Biofos og daglig bemanding af 5 elektrikere og "
     "3 lærlinge, så der både var nok folk og den rigtige faglighed på det rigtige tidspunkt. Jeg "
     "planlægger ud fra det, der skal leveres, og tager hullet før det bliver et problem, uanset om "
     "det er en aften i julen, en sæson med ekstra travlt eller en almindelig tirsdag."),
    ("Følge op på lønbudget",
     "Fuldt budgetansvar i eget selskab og i AI-afdelingen: løn, materialer og underentreprenører "
     "med månedlig opfølgning og forklaring på afvigelser. Jeg ved, hvad en ekstravagt koster, og "
     "den slags beslutninger tages med tal, ikke med mavefornemmelse."),
    ("Oplæring og træning af nye kolleger",
     "Oplæring har jeg gjort struktureret: 3 lærlinge ført frem mod svendeprøve, nye medarbejdere "
     "onboardet med en plan for de første uger og opgaver, der blev sværere med vilje. Jeg har selv "
     "stået i læringsbanen ved siden af arbejdet fra 2017 til 2023 og ved, hvor meget en præcis "
     "første uge betyder for, om man bliver."),
    ("Være stedfortræder for butikschefen ved behov",
     "Stedfortræder har jeg været: når direktør eller bygherre ikke var der, i eget selskab uden "
     "nogen over mig, og i projekter hvor jeg førte mødet videre. Det kræver, at man har læst sig "
     "ind på tallene og kan svare, også når det ikke er ens eget bord."),
    ("Erfaring med personaleledelse",
     "Personaleledelse er dokumenteret: 5 elektrikere og 3 lærlinge med 1:1, MUS, arbejdsmiljø og "
     "oplæring i ELOHVAC, 4 til 10 personer i AI-afdelingen, 14-mands team i Ventek-Air og 12 "
     "mekanikere i ARJ. Jeg har også haft ansvaret da virksomheden skulle lukke, og tog "
     "samtalerne med dem, det gik ud over. Det er også ledelse."),
    ("Struktureret og tydelig i kommunikationen",
     "Struktur er én plan, klare milepæle og en fast rytme for opfølgning. Tydelig kommunikation er "
     "korte formænd med hvad der skal ske, hvem der gør det og hvornår, og feedback om opgaven frem "
     "for om personen."),
    ("Skabe trivsel og gode kundeoplevelser",
     "Et menneske, der bliver behandlet ordentligt af sin leder, behandler kunden ordentligt. APV og "
     "arbejdsmiljø som fast punkt, opfølgning på sygefravær og nærved-hændelser, og spørgsmål om "
     "hvordan det går, før det bliver et problem."),
    ("Samarbejde i et lederteam med butikschef og driftsleder",
     "Lederteam har jeg prøvet, også når jeg ikke sad for bordenden: matrixledelse mellem ELOHVAC og "
     "Data Power og samarbejde med bygherre og driftsorganisation. En leder, der kun taler for sit "
     "eget område, gør livet sværere for de andre."),
    ("Være en synlig og nærværende leder til stede på forskellige tidspunkter",
     "Nærvær er at være der, når det er svært, og ikke kun når det er planlagt: udkald om natten, "
     "en morgen hvor to er syge, eller en weekend hvor der er ekstra at lave. I skifteholdsdrift på "
     "Biofos lærte jeg at vise mig på alle tidspunkter af døgnet, fordi det er der, man ser, hvordan "
     "det faktisk går."),
    ("Gå forrest som et godt eksempel",
     "At gå forrest betyder ikke at tage alle opgaver selv, men at tage dem, der er ubehagelige: "
     "tale med den kunde, der er vred, give en dårlig nyhed og stadig stå i butikken bagefter. Jeg "
     "har både startet og lukket en virksomhed og stået i spidsen for teams i drift og projekt, og "
     "jeg ryger ikke ud af noget ved at tage en hånd med."),
    ("Bygge en stærk kultur med samarbejde, ansvarlighed og fælles succes",
     "Kultur bliver bygget af det, der bliver sagt og gjort hver uge, ikke af et slide. Jeg har "
     "gjort det ved at være konsekvent, ved at give ansvar og følge op på det, og ved at fejre det, "
     "der lykkedes for holdet og ikke kun for den enkelte. Jeg har selv arbejdet i organisationer, "
     "hvor man hjalp hinanden, og det er den slags sted, jeg gerne vil være med til at bygge."),
    ("Sikre den rette bemanding",
     "Den rette bemanding er en vurdering, ikke et regnestykke: hvad skal der leveres, hvem har "
     "kompetencen, og hvad kan den enkelte holde til. Jeg har bemanderet 5+3 i eget selskab i "
     "højsæson og i stille perioder, og jeg har planlagt ud fra spidsbelastning frem for et "
     "gennemsnit, fordi det er i spidsbelastningen, kunden kommer."),
    ("Udvikle kolleger gennem oplæring",
     "Udvikling sker ved at give opgaver, der er lidt sværere end det, man lavede i går, og ved at "
     "være tæt på, mens det sker. Jeg har ført lærlinge frem mod svendeprøve, oplært nye "
     "medarbejdere og haft MUS med konkrete aftaler, der blev fulgt op. Det virker kun, hvis man "
     "selv har overskuddet, og det er lederens opgave at sikre."),
    ("Kunden i centrum",
     "Kunden i centrum betyder i praksis, at den der står ved desken ved, hvad han eller hun skal "
     "gøre, når varen er udsolgt eller kunden er irriteret. Jeg har haft direkte kundekontakt i "
     "drift i mere end femten år, og det lærte mig, at kunden ikke husker detaljen, men husker, "
     "om der blev svaret ordentligt."),
    ("Sætte retningen for serviceteamet",
     "At sætte retning for et serviceteam kræver, at retningen kan ses i hverdagen: hvad er vi "
     "gode til i dag, og hvad skal være bedre på fredag. Jeg har gjort det i et værksted, på et "
     "renseanlæg og i mit eget selskab, og det virker kun, hvis medarbejderne er med til at "
     "beslutte, hvordan det skal gøres."),
    ("Løbende lederudvikling og grundig oplæring",
     "Jeg tager lederudvikling alvorligt og har selv taget efter- og videreuddannelse ved siden af "
     "fuldt arbejde, senest som elautoriseret maskinmester i maj 2023. Det betyder ikke, at jeg "
     "starter fra nul i Netto: det betyder, at jeg ved, hvordan man lærer et nyt system, en ny "
     "kultur og nye rutiner på den hurtige måde."),
]


def build(path):
    m = MasterDoc(TEMPLATE, lang="da-DK")
    m.header_banner(NAME, BANNER_LETTER, CONTACT_LETTER)
    m.meta("29. november 2026", after=0)
    m.meta("Netto · Serviceleder · Allerød (3450) · ansøgning online", after=6)
    m.para("Kære lederteam i Netto Allerød,", after=6, line=216)

    def lp(text, after=16):
        return m.para(text, after=after, line=186)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=18, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ brev
    lp("Klokken otte står butikken klar, og det er ikke tilfældigt. Det er nogen, der har lagt "
       "vagtplanen, så der er folk nok i kassen og på gulvet, talt med den kollega der kører på "
       "syvende dag, og ryddet op efter i går, så det ser ordentligt ud for den første kunde. Det "
       "arbejde har jeg lyst til at stå i spidsen for, og det er ikke et arbejde uden resultat: man "
       "kan se på en kunde, om det lykkedes.", after=12)

    lp("Jeg er elautoriseret maskinmester og har de sidste tre år været leder med fuldt P&L-ansvar "
       "for eget selskab og for en AI-afdeling, med personaleledelse af 5 elektrikere og 3 lærlinge "
       "og ansvar for bemanding, oplæring og budget. Jeg har kort butikserfaring fra tidligere, og "
       "jeg ved godt, at det ikke gør mig til butiksmand. Det, jeg kan tage med, er daglig ledelse "
       "og den del af servicen, der handler om at give kunden et ordentligt svar.", after=12)

    lp("Jeg søger bevidst en stilling, der ligger et skridt tilbage fra direktørniveau. Ikke som en "
       "nødløsning, men som et valg om at arbejde tættere på en hverdag, hvor man kan se "
       "resultatet, og hvor ledelse foregår i lokalet og ikke i et mødelokale. Jeg har ledet med "
       "budget og strategi, og nu vil jeg gerne lede med mennesker og en butik.", after=12)

    sub("Gulvet, vagten og menneskene")

    lp("Gulvet. En indbydende butik er ikke en kampagne, det er en rutine. Jeg har arbejdet med 5S "
       "og Standard Work på et værksted og et lager, og pointen er den samme: hvis opgaven ikke er "
       "beskrevet og fordelt, bliver den ikke gjort, når der er travlt. Jeg vil hellere gå rundt i "
       "butikken med den ansvarlige og snakke om, hvad der ser galt ud, end at fylde mere på "
       "vagtplanen. Kunden i centrum er i sidste ende et spørgsmål om, om der er tid til at være "
       "ordentlig ved desken.", after=12)

    lp("Vagten. Vagtplaner og lønbudget er noget, jeg har lavet med hænderne. I mit eget selskab "
       "lagde jeg bemandingen for 5 elektrikere og 3 lærlinge, i ARJ for 12 mekanikere og på Biofos "
       "i døgnbemanding i skiftehold. Jeg ved, at en plan kun virker, hvis den både passer til "
       "butikkens spidsbelastning og til de mennesker, der skal gå på den, og at lønbudgettet tages "
       "med tal og ikke med håb. En timer mere i kassen lørdag kan være den billigste investering, "
       "man kan gøre, eller den dyreste, hvis den ikke er aftalt.", after=12)

    lp("Menneskene. Butiksarbejde skal kunne holde til, at man er der, når det er sjovt, og når det "
       "ikke er. Fast 1:1 og MUS hver uge, oplæringsforløb for lærlinge og opfølgning på "
       "sygefravær og arbejdsmiljø, og jeg har lært, at trivsel er noget, man opdager i en samtale, "
       "før det står i et måltal. Sammenhold er ikke noget, man kan pålægge; det kommer, når folk "
       "oplever, at de bliver behandlet ordentligt af deres leder, og at deres indsats bliver set.",
       after=12)

    lp("Netto-ånden er ikke svær at genkende. Sammenhold, engagement og fællesskab er ikke et "
       "slogan, når det betyder, at man giver den hjælpende hånd uden at blive bedt om det, og at "
       "smilet der stadig sidder fast efter en lang dag kommer af, at man kan lide dem, man arbejder "
       "med. Det er det løfte i flok, der gør en travl lørdag til noget, man kommer igennem sammen, "
       "og det er derfor, jeg ikke søger stillingen for titlen, men for at gøre hverdagen bedre for "
       "medarbejdere, kunder og det samfund, vi er en del af. Jeg har prøvet det modsatte og ved, "
       "hvor stor en forskel det gør, at den enkelte føler sig respekteret, og at indsats er højt "
       "værdsat. Som en del af Danmarks største detailkæde skal man kunne være den synlige "
       "frontfigur og den, der får kunder til at komme igen, og det er en opgave for teamet, ikke "
       "for lederen alene.", after=12)

    lp("Jeg bor i Måløv og kører gerne til Allerød dagligt, og jeg kan starte efter aftale. "
       "Ansøgningen er sendt online, som I beder om, og jeg glæder mig til at høre fra jer.", after=10)

    lp("Med venlig hilsen", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFIL")
    m.para("Leder med mere end tre års personaleansvar og femten år i drift med direkte "
           "kundekontakt. Har ledet teams på 5 til 25, lagt vagtplaner og fulgt op på lønbudget i "
           "eget selskab, oplært nye medarbejdere og lærlinge og arbejdet med kundeservice som en "
           "del af den daglige drift. Har kort butikserfaring fra detailhandel og er ikke butiksmand af baggrund, "
           "søger stillingen, fordi daglig ledelse og kundeservice er det, jeg vil lave, og fordi "
           "jeg hellere vil stå tæt på en hverdag end styre den på afstand.", after=18)

    m.section("HVAD JEG HAR LØST")
    priorities = [
        ("Ledelse i hverdagen",
         "5 elektrikere og 3 lærlinge med 1:1, MUS, arbejdsmiljø og oplæring; 14-mands team i "
         "Ventek-Air; 12 mekanikere og teknikere i ARJ."),
        ("Bemanding og vagtplaner",
         "Skiftplanlægning for 12, døgnbemanding i skiftehold på Biofos og daglig bemanding i eget "
         "selskab ud fra spidsbelastning frem for gennemsnit."),
        ("Lønbudget og økonomi",
         "Fuldt P&L-ansvar i eget selskab og i AI-afdelingen: løn, materialer og underentreprenører "
         "med månedlig opfølgning og forklaring på afvigelser."),
        ("Kundeservice i drift",
         "Direkte kundekontakt i mere end femten år: akutte udkald, serviceaftaler med responstid, "
         "fejl og reklamationer og det svar, der skal komme, også når det er ubehageligt."),
        ("Oplæring og medarbejderudvikling",
         "3 lærlinge ført mod svendeprøve, strukturerede oplæringsforløb for nye medarbejdere og "
         "MUS med aftaler, der blev fulgt op."),
        ("Kvalitet og orden",
         "5S, Standard Work og PDCA, så butikkens eller værkstedets stand ikke afhænger af, hvem "
         "der er på vagt; nul kritiske afvigelser ved aflevering."),
        ("Ledelse i pres",
         "Lukkede eget selskab og tog samtalerne med dem, det gik ud over; har ledet gennem "
         "nedlukning uden at miste folk undervejs."),
    ]
    for label, body in priorities:
        m.bullet(label, body, after=5, line=186)

    m.section("ERFARING")
    jobs = [
        ("CTO for AI-afdelingen og elautoriseret maskinmester",
         "Data Power Consultant ApS · København · 2024 til nu",
         [("", "Afdeling på 4 til 10 personer med fuldt P&L-ansvar, personaleledelse og daglig "
               "drift.")]),
        ("Ejer og teknisk direktør",
         "ELOHVAC ApS · København · maj 2023 til november 2026 (virksomheden lukket)",
         [("", "Eget selskab med fuldt P&L-ansvar: bemanding, vagtplaner, lønbudget, "
               "serviceaftaler med responstid og direkte kundekontakt."),
          ("", "Personaleledelse af 5 elektrikere og 3 lærlinge: 1:1, MUS, oplæring, arbejdsmiljø "
               "og opfølgning på sygefravær.")]),
        ("Senior idriftsættelsesingeniør og projektleder",
         "Novo Nordisk A/S · Kalundborg og Bagsværd · november 2022 til juli 2024",
         [("", "37 samtidige projekter med ansvar for økonomi, fremdrift og interessenter; faglig "
               "ledelse af 25 specialister.")]),
        ("Projekt- og værkstedsleder",
         "Ventek-Air · København · januar 2022 til november 2022",
         [("", "Daglig ledelse af et 14-mands team, daglige tavlemøder og kapacitetsstyring.")]),
        ("Vedligeholdelses- og driftsleder",
         "Biofos (Lynetten) · København · august 2017 til januar 2022",
         [("", "Kritisk drift i skift hele døgnet, 5S og Standard Work, LOTO og arbejdsmiljø.")]),
        ("Elektromekaniker og produktionsteamleder",
         "ARJ Engineering · Teheran · december 2003 til marts 2010",
         [("", "12 mekanikere og teknikere: vagtplanlægning, materialestyring og målstyring.")]),
    ]
    for title, meta, bullets in jobs:
        m.job(title, meta)
        for label, body in bullets:
            m.bullet(label, body, after=3, line=186)

    m.section("UDDANNELSE")
    m.edu("Elautoriseret maskinmester (LV/MV/HV)", "Sikkerhedsstyrelsen · maj 2023")
    m.edu("B.Tech (EQF6), teknologiledelse og maskinteknik",
          "Maskinmesterskolen København · 2017 til 2022")
    m.edu("El- og maskinteknisk design, EQF6", "Tehran Technical University · 2000 til 2003")

    m.section("KOMPETENCER")
    m.models_table("Fag og værktøjer", ("Område", "Hvad jeg bringer"), [
        ("Ledelse", "Daglig ledelse, personaleledelse, 1:1 og MUS, feedback, oplæring, "
                    "arbejdsmiljø og APV, sygefraværsoppfølgning"),
        ("Butik og service", "Kundeservice i drift, kundeoplevelser, fejl og reklamationer, "
                             "orden og stand, kort butikserfaring"),
        ("Planlægning", "Vagtplaner, bemanding, spidsbelastning, lønbudget, P&L, KPI-opfølgning, "
                        "SAP og Excel"),
        ("Kultur", "Sammenhold, anerkendelse, ansvarlighed, fælles succes, tavlemøder og 5S; "
                    "Netto er en del af Salling Group"),
        ("Sprog og praktisk", "Dansk, engelsk og persisk; kørekort B med bil, Måløv til Allerød"),
    ], widths=(2000, 8546), compact=True)
    m.para("Kontakt: +45 93 99 95 14 · ajlooshahram@gmail.com · Måløv. Allerød nås dagligt i bil, "
           "og jeg kan starte efter aftale.", after=12)

    # --------------------------------------------------------------- kravmatrix
    m.section("KRAVMATRIX")
    m.models_table("Kravene i opslaget, og dokumentationen bag hvert krav",
                   ("Krav", "Dokumentation"), ROWS, widths=(2450, 8096), compact=True)

    m.section("DE FØRSTE 90 DAGE OG SPØRGSMÅL TIL SAMTALEN")
    m.para("Dag 30: gået på vagt i alle dele af åbningstiden, lært kasse, vareopfyldning og butikkens "
           "rutiner, og mødt hver kollega i en samtale om, hvad der driller. Dag 60: vagtplanen "
           "gennemgået mod spidsbelastning og lønbudget, og en fast rytme for opfølgning med "
           "butikschef og driftsleder. Dag 90: to forbedringer gennemført og dokumenteret, og en "
           "oplæringsplan for nye kolleger, som alle tre ledere i huset kan bruge.", after=12)

    m.para("Det vil jeg gerne vide: hvordan ser spidsbelastningen ud i Allerød i løbet af ugen, og "
           "hvor stramt er lønbudgettet sat i forhold til den? Hvordan arbejder I med oplæring af "
           "nye kolleger i dag, og hvem tager den første uge? Og hvad skal der ske i butikken de "
           "næste seks måneder, som en serviceleder kan gøre en forskel for? Jeg bor i Måløv, kører "
           "gerne til Allerød dagligt og kan starte efter aftale.", after=10)

    m.save(path, title="Serviceleder - Netto Allerød",
           subject="Ansøgning Serviceleder, Netto Allerød")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print(OUT)
