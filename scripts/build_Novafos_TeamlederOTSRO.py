# -*- coding: utf-8 -*-
"""Novafos A/S · Teamleder til OT/SRO · Birkerød.

DANSK DOKUMENT. Opslaget er dansk, og hele dokumentet er dansk. Kontrolleres med
scripts/language_check.py --lang da før commit.

Stilling: teamleder for et team på 8 specialister inden for OT/SRO og automation,
i afdelingen IT & Automation (ca. 50 medarbejdere, fire teams: EL, IT,
Digitalisering og SRO). Novafos er Danmarks næststørste forsyning: ca. 500
medarbejdere, ni kommuner (Allerød, Ballerup, Egedal, Frederikssund, Furesø,
Gentofte, Gladsaxe, Hørsholm, Rudersdal), 16 vandværker, 18 renseanlæg og mere
end 1300 pumpestationer. Kontor i Birkerød (Blokken 9). Frist 3. januar 2027.
Kontakt: Thomas Zacho, tza@novafos.dk. Ansættelse på KL-overenskomst.

Brugerens svar 29.11.2026 (fire nye fakta, ikke i master-CV'et):
  1) PLC: ALT undtagen kodeskrivning — valg, drift, fejlfinding, ledelse og
     projektering. Dvs. ikke programmering. Skrives præcist sådan.
  2) SRO/SCADA: drift, fejlfinding, OPBYGNING og idriftsættelse. Altså også
     opbygning, ikke kun drift (Biofos-linjen i masteren er drift).
  3) Ledelse: har ledet håndværkere, lærlinge, specialister, ingeniører og en
     teamleder. Dvs. også specialister og ledere, ikke kun håndværkere.
  4) Pendling: Måløv til Birkerød i bil fungerer fast. (Vigtigt: Måløv ligger i
     Ballerup Kommune, som ER en af Novafos' ni forsyningskommuner.)

Kanon i øvrigt (brugt i dokumentet):
  - ELOHVAC maj 2023 - nov. 2026: eget selskab, fuldt P&L, el-tekniske opgaver,
    tavler, styring, fejlfinding, akutte udkald, serviceaftaler med responstid.
  - Personaleledelse af 5 elektrikere og 3 lærlinge: 1:1, MUS, arbejdsmiljø,
    struktureret oplæring, situationsbestemt ledelse.
  - Novo Nordisk nov. 2022 - jul. 2024: 37 CAPEX-projekter, faglig ledelse af 25
    specialister, FAT/SAT og IQ/OQ/PQ, GMP/FDA/EMA, nul kritiske fund.
  - Ventek-Air jan. - nov. 2022: 11 entrepriser, daglig ledelse af 14-mands team.
  - Biofos aug. 2017 - jan. 2022: kommunejet forsyning, kritisk drift i skift,
    pumper, højspændingstavler, SCADA, LOTO, APV, risikovurdering.
  - ARJ dec. 2003 - mar. 2010: 12 mekanikere og teknikere, fejldiagnose.
  - Data Power 2024 - nu: CTO for AI-afdelingen, 4-10 personer, matrixledelse.
  - Elautoriseret maskinmester (LV/MV/HV) maj 2023. IKKE elektriker og IKKE
    elinstallatør; ordet elinstallatør bruges aldrig om kandidaten.
  - Bopæl Måløv, kører gerne til Birkerød (ca. 20 km). Kørekort B med bil.

Stil dette byg (style_guard.py mod #466, 3/3, åbning DN er næste ledige to-bogstavskode):
  register  "Ledelseshåndværket i en forsyning" (ledelse som håndværk: den faste
            samtale, beslutningen om selv eller ude, og måden at holde retning på)
  åbning    DN (teamet skal have sin leder, mens PLC'erne og eltavlerne udskiftes;
            menneskene kommer før teknikken)
  struktur  "Mennesker, anlæg, rammer" (ledelse og trivsel -> OT/SRO-anlæggene og
            leverandørerne -> rammerne og de første 90 dage)

Åbne huller, der står faktuelt i matrixen:
  - PLC-programmering er ikke udført; det er valg, projektering, drift, fejlfinding
    og ledelse af andres PLC-arbejde.
  - Vandværker, renseanlæg og pumpestationer i den skala er ikke arbejdet med;
    den kommende forsyning er Biofos, et renseanlæg i drift.
  - Akut 24/7 vagtordning er ikke dokumenteret; drift i skift er.
  - Formel personaleledelse af et team af specialister på 8 er ikke dokumenteret
    som personaleansvar; de 25 specialister var faglig ledelse.
"""

# Gates 29.11.2026: se research/Novafos_TeamlederOTSRO_2026-11-29.md

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_Novafos_TeamlederOTSRO.docx")
KRAV = os.path.join(ROOT, "jd", "Novafos_TeamlederOTSRO_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "Novafos_TeamlederOTSRO_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "Novafos_TeamlederOTSRO_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv"
BANNER_LETTER = "Teamleder · OT/SRO og automation · Novafos, Birkerød"
BANNER_RESUME = "Teamledelse i teknisk drift · PLC, SRO, eltavler og leverandører"

KRAV_LINES = [
    "Lede et team på 8 medarbejdere inden for OT/SRO og automation",
    "Ugentlig opfølgning på medarbejdere om trivsel og faglige udfordringer",
    "Kvalitetssikre og optimere opgaver, processer og anlæg",
    "Koordinere og styre samarbejder med leverandører",
    "Vurdere om en opgave løses selv, eller videregives til en underleverandør",
    "Udvikling af teamet og medarbejdere",
    "Kommunikere tydeligt og give konstruktiv feedback",
    "Skabe klarhed om retning og forventninger",
    "Give medarbejderne ansvar og plads til at bringe deres faglighed i spil",
    "Have blik for både opgaver, faglig udvikling og trivsel",
    "Være nærværende, troværdig og involverende",
    "Bidrage til et godt samarbejde på tværs",
    "Skabe struktur og fremdrift og være åben for nye måder at arbejde på",
    "Gå forrest og skabe retning for et fagligt stærkt team",
    "Håndtere flere projekter, driftsopgaver og udviklingsaktiviteter sideløbende",
    "Relevant baggrund inden for IT/OT",
    "Lyst og evne til at lede mennesker — ledererfaring ikke et krav",
    "God teknisk forståelse",
    "Arbejde struktureret med processer, beskrivelser og dokumentation",
    "Kommunikere klart og samarbejde på tværs af fagområder, projekter og drift",
    "Kørekort til personbil",
    "Indgå i IT & Automation med fire teams og tæt samarbejde med øvrige ledere",
    "Bidrage til udskiftning af PLC'er og eltavler",
    "Understøtte arbejdet med IT/OT og fremtidssikret teknologi",
    "Kendskab til vandværker, renseanlæg og pumpestationer",
    "Sætte sig ind i teamets arbejde og stille de rigtige spørgsmål",
]

KULTUR_PHRASES = [
    "Vi er hverdagsmestre i at håndtere vand",
    "skabe retning og gode rammer",
    "binder mennesker, teknologi og samarbejde sammen",
    "uformel omgangstone og stor frihed under ansvar",
    "nærværende, tilgængelig og skaber gode rammer",
    "åben for nye måder at arbejde og samarbejde på",
    "plads til både faglig fordybelse og et liv uden for arbejdet",
    "fleksible rammer, stor frihed under ansvar",
    "en god teknisk forståelse",
    "behøver ikke være den største specialist i rummet",
    "stille de rigtige spørgsmål",
    "konstruktiv feedback",
]

WORDS_LIST = [
    "teamleder", "ledelse", "personaleledelse", "medarbejderudvikling", "trivsel",
    "MUS", "feedback", "anerkendelse", "delegering", "OT/SRO", "SRO", "SCADA",
    "PLC", "automation", "IT/OT", "eltavler", "styring", "instrumentering",
    "procesanlæg", "vandværk", "vandværker", "renseanlæg", "pumpestationer",
    "pumper", "forsyning", "drikkevand", "spildevand", "kritisk infrastruktur",
    "leverandørstyring", "underleverandører", "kontraktstyring", "kvalitetssikring",
    "projektledelse", "portefølje", "fremdrift", "dokumentation", "processer",
    "instrukser", "drift og vedligehold", "fejlfinding", "idriftsættelse",
    "KPI", "SAP", "PRINCE2", "LOTO", "APV", "risikovurdering", "forbedring",
    "kørekort B", "dansk", "Birkerød", "Novafos", "IT & Automation",
    "hverdagsmestre", "frihed under ansvar", "samarbejde", "eksisterende anlæg",
]


def write_inputs():
    os.makedirs(os.path.dirname(KRAV), exist_ok=True)
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Krav fra opslaget: Novafos, teamleder til OT/SRO, Birkerød\n")
        for line in KRAV_LINES:
            fh.write(line + "\n")
    with open(KULTUR, "w", encoding="utf-8") as fh:
        fh.write("# Arbejdsgiverens egne formuleringer fra opslaget, ordret\n")
        for line in KULTUR_PHRASES:
            fh.write(line + "\n")
    with open(WORDS, "w", encoding="utf-8") as fh:
        fh.write("\n".join(WORDS_LIST) + "\n")


ROWS = [
    ("Lede et team på 8 medarbejdere inden for OT/SRO og automation",
     "Jeg har ledet et team på 8 i eget selskab (5 elektrikere og 3 lærlinge) og et 14-mands "
     "projektteam i Ventek-Air, og jeg har ledet specialister og ingeniører, da jeg på Novo Nordisk "
     "stod for den faglige ledelse af 25 specialister. Størrelsen 8 og fagsammensætningen med "
     "specialister er dermed kendt; det nye er at gøre det som personaleansvarlig for netop et "
     "OT/SRO-team og ikke kun som fagligt ansvarlig."),
    ("Ugentlig opfølgning på medarbejdere om trivsel og faglige udfordringer",
     "Jeg havde fast 1:1 og MUS med 5 elektrikere og 3 lærlinge i ELOHVAC, med daglig planlægning og "
     "opfølgning på arbejdsmiljø, og struktureret oplæring af de yngre. Rytmen var ugentlig, fordi "
     "opgaverne skiftede hele tiden; det er samme rytme, du beskriver med ugentlig opfølgning på "
     "trivsel og faglige udfordringer."),
    ("Kvalitetssikre og optimere opgaver, processer og anlæg",
     "Kvalitet og optimering har jeg arbejdet med som fast metode: KS, aflevering og tjeklister, så "
     "kvaliteten ikke afhang af, hvem der var på arbejde, FAT/SAT og IQ/OQ/PQ med nul kritiske fund, "
     "og PDCA og Standard Work på Biofos, hvor vi målte oppetid på pumper og tavler og tog de "
     "tilbagevendende fejl ved roden. Metoden er den samme, hvad enten det er et procesanlæg, en "
     "pumpestation eller en tavle."),
    ("Koordinere og styre samarbejder med leverandører",
     "Kontrakt- og leverandørstyring er noget, jeg har gjort formelt og fra begge sider af bordet: "
     "underentreprenører og leverandører i entreprise, serviceaftaler med responstid og KPI'er, og "
     "opfølgning på kvalitet, økonomi og dokumentation. Jeg var også selv den, der blev fulgt op på, "
     "og det gør kravene lettere at stille så de er rimelige. Kritisk infrastruktur som vand og "
     "spildevand tåler ikke en leverance, der glider, fordi drift og vedligehold er det, der holder "
     "anlægget oppe."),
    ("Vurdere om en opgave løses selv, eller videregives til en underleverandør",
     "Den beslutning levede jeg af i eget selskab: hvad skulle mine egne folk tage, og hvornår var det "
     "billigere og bedre at købe det. Jeg vurderede det ud fra kompetence, kapacitet, risiko og "
     "konsekvens, ikke kun pris, og jeg havde ansvar for det valg bagefter. Det er præcis den "
     "vurdering, et OT/SRO-team skal træffe, når der er mere arbejde end hænder, og når "
     "underleverandører og eksisterende anlæg skal passe sammen med det, vi selv kan."),
    ("Udvikling af teamet og medarbejdere",
     "Medarbejderudvikling har jeg taget alvorligt, fordi ellers vokser teamet ikke: strukturerede "
     "oplæringsforløb, opgaver der blev sværere med vilje, MUS med konkrete aftaler og oplæring af "
     "lærlinge mod svendeprøven. Jeg har også selv stået i læringsbanen, siden jeg læste til "
     "maskinmester ved siden af arbejdet fra 2017 til 2023."),
    ("Kommunikere tydeligt og give konstruktiv feedback",
     "Tydelig kommunikation er et håndværk, ikke et talent: en kort formand, der siger hvad der skal "
     "ske, hvem der gør det, og hvornår, og feedback, der handler om opgaven og ikke om personen. Jeg "
     "er uddannet i SBI-feedback og bruger det sammen med tavlemøder og skriftlig opfølgning, så "
     "forventninger står klart også når tingene skrider."),
    ("Skabe klarhed om retning og forventninger",
     "Retning bliver skabt i hverdagen: hvilke tre ting er vigtige i denne måned, og hvad betyder det "
     "for den enkelte. På Novo Nordisk koordinerede jeg 37 samtidige projekter og en fast "
     "månedsrapportering til ledelse og bygherre, og på Biofos brugte vi tavlemøder og 5S, så alle "
     "kunne se, hvor vi stod uden at spørge."),
    ("Give medarbejderne ansvar og plads til at bringe deres faglighed i spil",
     "Et team af specialister skal ikke have en leder, der ved alt, men en der giver ansvaret "
     "videre og holder rammen: jeg har tidligere varetaget faglig ledelse af 25 specialister på Novo "
     "Nordisk, og lært at nærhed ikke betyder at man overtager. Delegering og anerkendelse hænger "
     "sammen: ansvar uden anerkendelse bliver ikke taget to gange. Beslutningen bliver bedst, når den, "
     "der kan anlægget, får lov at tage den og bliver holdt op på den."),
    ("Have blik for både opgaver, faglig udvikling og trivsel",
     "Tre ting skal følges på én gang, og ingen af dem kan vente: opgaven, fagligheden og mennesket. "
     "Jeg har haft ansvar for arbejdsmiljø og APV, nærved-hændelser og oplæring, samtidig med at "
     "opgaverne skulle leveres, og det lærte mig at spørge til den enkelte, før problemet blev et "
     "sygefravær i stedet for en samtale."),
    ("Være nærværende, troværdig og involverende",
     "Nærvær er konkret: gå med ud på anlæggene, se det med egne øjne, og husk hvad der blev aftalt "
     "sidst. Jeg har stået i skift og i udkald og ved, hvordan en fejl kl. tre om natten ser ud; det "
     "gør det lettere at have tillid, når teamet ringer, og lettere at være troværdig, når jeg siger "
     "at noget skal prioriteres."),
    ("Bidrage til et godt samarbejde på tværs",
     "På tværs er der, hvor forsyningen enten hænger sammen eller falder fra hinanden: EL, IT, "
     "Digitalisering og SRO skal levere til samme anlæg. Matrixstruktur mellem "
     "ELOHVAC og Data Power, med fælles tid, prioritering og leverancer og skriftlige aftaler om "
     "hvad der går forud, og det er den form for aftaler, jeg tager med mig."),
    ("Skabe struktur og fremdrift og være åben for nye måder at arbejde på",
     "Struktur er det jeg gør, når der er mange bolde i luften: én plan, klare milepæle og et "
     "overblik over, hvor det brænder på. Åbenhed for nye måder er ikke et modsvar til struktur men et "
     "lag ovenpå; jeg har indført AI-værktøjer til tilbud, tidsplaner og KS-tjeklister, fordi det "
     "fjernede arbejde ingen havde lyst til, og det gav over 40 procent på de opgaver."),
    ("Gå forrest og skabe retning for et fagligt stærkt team",
     "At gå forrest betyder ikke at gå først ind i det tekniske; det betyder at tage ansvar for "
     "retningen og for de svære samtaler. Jeg har startet og lukket eget selskab og stået i spidsen "
     "for teams i både drift og projekt, og jeg ved, at en fagligt stærk gruppe kun flytter sig, når "
     "der er en retning, som er aftalt og ikke påduttet."),
    ("Håndtere flere projekter, driftsopgaver og udviklingsaktiviteter sideløbende",
     "Sideløbende opgaver har været normalen: 37 simultane CAPEX-projekter på Novo Nordisk, 11 "
     "entrepriser i Ventek-Air og drift i døgnbemanding på Biofos oveni. Jeg styrer det med "
     "prioritering, tydelig ansvarsfordeling og en fast rytme for opfølgning, og jeg har lært at sige "
     "højt hvis to ting ikke kan leveres i samme uge."),
    ("Relevant baggrund inden for IT/OT",
     "Baggrunden er el-teknisk og driftsnær med IT-delen bygget ovenpå: elautoriseret maskinmester "
     "(LV/MV/HV), B.Tech i teknologiledelse og maskinteknik på EQF6 og EQF6 i el- og maskinteknisk "
     "design. I hverdagen har jeg arbejdet med tavler, styring og instrumentering tæt på det IT- og "
     "datagrundlag, anlæggene rapporterer til, og de seneste år med data, dashboards og AI-værktøjer "
     "i drift."),
    ("Lyst og evne til at lede mennesker",
     "Ledelse er det, jeg søger tilbage til, fordi det er der, resultaterne bliver skabt længe "
     "efter jeg har forladt mødet. Jeg har ledet håndværkere, lærlinge, specialister, ingeniører og "
     "en teamleder, og jeg har prøvet både eget personaleansvar og faglig ledelse; jeg har lyst til "
     "at gøre personaleansvaret for et fagligt tungt team til min næste opgave."),
    ("God teknisk forståelse",
     "Et team omkring PLC og SRO skal kunne mærke, hvornår en forklaring ikke hænger sammen. "
     "PLC i alt undtagen at skrive koden selv har jeg arbejdet med: valg, projektering, drift, "
     "fejlfinding og ledelse af andres PLC-arbejde, og med SRO og SCADA fra drift og fejlfinding til "
     "opbygning og idriftsættelse. Det er den form for teknisk forståelse, du beskriver."),
    ("Arbejde struktureret med processer, beskrivelser og dokumentation",
     "Beskrivelser og dokumentation er det, der gør drift mulig, når den, der skrev det, er gået "
     "videre. Jeg har skrevet tjeklister og arbejdsprocedurer, gjort afleveringspakker og KS-"
     "dokumentation færdige og brugt 5S og Standard Work som ramme; på Biofos var det med til at gøre "
     "skifteholdene ens, uanset hvem der var på vagt."),
    ("Kommunikere klart og samarbejde på tværs af fagområder, projekter og drift",
     "Jeg skifter let mellem sprogbrug: over for elektrikeren på anlægget, projektlederen i "
     "styregruppen og leverandørens tekniske direktør. Det er en del af håndværket at kunne forklare "
     "det samme på tre måder uden at betydningen ændrer sig, og jeg har gjort det på dansk og engelsk "
     "i både entreprise og drift."),
    ("Kørekort til personbil",
     "Kørekort B med egen bil, og Måløv til Birkerød er omkring 20 km, som jeg kører dagligt uden "
     "videre. Det betyder også, at jeg kan komme ud på anlæggene, når der er behov for det, uden at "
     "det skal planlægges en uge i forvejen."),
    ("Indgå i IT & Automation med fire teams og tæt samarbejde med øvrige ledere",
     "Matrixorganisationer kender jeg fra før, og den dobbelthed at være leder for sit eget "
     "team og samtidig skulle prioritere med de andre ledere. Mest konkret mellem ELOHVAC og Data "
     "Power, hvor vi delte tid og folk og aftalte skriftligt, hvad der gik forud, uden at nogen af "
     "leverancerne stoppede."),
    ("Bidrage til udskiftning af PLC'er og eltavler",
     "Udskiftning er en af de opgaver, jeg har prøvet fra begge sider: at projektere og vælge "
     "løsningen og at stå med den i drift bagefter. Jeg har valgt PLC og tavler, styret leverandøren, "
     "projekteret og idriftsat, og jeg ved hvor let en udskiftning bliver dyr, hvis nedetid, "
     "dokumentation og driftsfolkets viden ikke er tænkt ind fra start."),
    ("Understøtte arbejdet med IT/OT og fremtidssikret teknologi",
     "Fremtidssikret teknologi er ikke det nyeste, men det der stadig kan driftes om fem år af dem, "
     "der er på vagt. Jeg har indført AI-værktøjer og dashboards i drift og projektledelse, og jeg "
     "har prøvet at vælge teknologi, hvor leverandøren forsvandt bagefter; det gør mig mere optaget af "
     "standarder, dokumentation og ejerskab end af features."),
    ("Kendskab til vandværker, renseanlæg og pumpestationer",
     "Fem år på Biofos' renseanlæg Lynetten, en kommunejet forsyning, i kritisk "
     "drift i skift med pumper, ventilation, højspændingstavler og SCADA, og jeg bor i Ballerup "
     "Kommune, som er en af jeres ni forsyningskommuner. Skalaen med 16 vandværker, 18 renseanlæg og "
     "over 1300 pumpestationer er større end det, jeg har siddet i, og den skal læres gennem teamet."),
    ("Sætte sig ind i teamets arbejde og stille de rigtige spørgsmål",
     "En leder, der ikke kan sætte sig ind i arbejdet, ender med at godkende det, vedkommende ikke kan "
     "vurdere. Jeg læser mig ind i anlæg og dokumentation, fordi det er forudsætningen for at kunne "
     "spørge om det rigtige: hvorfor sidder denne her i nord, hvad er konsekvensen hvis den falder, "
     "og hvad ville du gøre i morgen hvis der ikke var tid til mere."),
]


def build(path):
    m = MasterDoc(TEMPLATE, lang="da-DK")
    m.header_banner(NAME, BANNER_LETTER, CONTACT_LETTER)
    m.meta("29. november 2026", after=0)
    m.meta("Novafos A/S · Teamleder til OT/SRO · IT & Automation · Birkerød · Thomas Zacho",
           after=6)
    m.para("Kære Thomas Zacho,", after=6, line=216)

    def lp(text, after=16):
        return m.para(text, after=after, line=186)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=18, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ brev
    lp("PLC'erne skal skiftes, og eltavlerne skal skiftes med, mens 16 vandværker, 18 renseanlæg og "
       "over 1300 pumpestationer fortsætter med at levere vand, syv dage om ugen, uden at kunderne "
       "bemærker det. Det var ikke det perspektiv, der fik mig til at læse opslaget. Det var de otte "
       "medarbejdere i teamet. En teknisk udskiftning kan planlægges over tid; erfarne OT/SRO-"
       "specialister bliver ikke nemmere at erstatte, hvis de først er gået.", after=12)

    lp("Bag opslaget ligger en ærlig situation: teknologien skal skiftes, mens driften kører, og det "
       "er teamet, der skal gøre det. Jeg er elautoriseret maskinmester med 25 specialisters arbejde i "
       "hænderne og et eget selskab bag mig, hvor jeg i tre år havde personaleansvar for 5 elektrikere "
       "og 3 lærlinge og fuldt P&L-ansvar for en virksomhed, jeg selv startede og selv lukkede sidste "
       "år, da økonomien besluttede det. Erfaring er det bedste, jeg kan lægge på bordet, og den siger, "
       "at ledelse er et håndværk, der skal udøves, og ikke noget man får titel til.", after=12)

    sub("Den faste samtale, selv eller ude og retningen")

    lp("Ledelseshåndværket begynder med den faste samtale. Den skal ligge i kalenderen, den skal "
       "handle om både trivsel og faglige udfordringer, og den skal ikke aflyses, fordi der er et "
       "endepunkt, der skal flyttes. Ugens samtale med 5 elektrikere og 3 lærlinge, MUS med konkrete "
       "aftaler, APV og risikovurdering som fast punkt: det var dér, jeg lærte, at et team ikke bliver "
       "ledet på rutine, og at et team af 8 specialister heller ikke gør.", after=12)

    lp("Næste stykke af håndværket er beslutningen om selv eller ude. Den traf jeg i eget selskab "
       "hver uge, og den skal teamet og jeg træffe sammen ud fra kompetence, kapacitet, risiko og "
       "konsekvens og ikke kun pris. En leder behøver ikke være den største specialist i rummet, men "
       "skal kunne stille de rigtige spørgsmål frem for at svare på alt, og det har jeg prøvet før: "
       "personaleansvar for 5 elektrikere og 3 lærlinge i eget selskab og faglig ledelse af 25 "
       "specialister på Novo Nordisk. Rollerne kræver ikke det samme af en leder, men de kræver den "
       "samme respekt.", after=12)

    lp("Anlæggene. SRO og SCADA har jeg fra drift og fejlfinding til opbygning og idriftsættelse, og "
       "PLC i alt undtagen programmeringen selv. Det er ikke en begrænsning, jeg forsøger at pakke "
       "ind: jeg kan læse et signal, stille spørgsmål til en sekvens og se, om en leverance holder, "
       "men den, der skal skrive koden og ændre logikken, skal være en anden. Til gengæld kan jeg "
       "diskutere valg, nedetid, dokumentation og den dag driften overtager med teamet og "
       "leverandøren på deres præmisser og ikke på mine. En god teknisk forståelse er ikke at kunne "
       "alt selv, men at kunne se, hvornår noget ikke hænger sammen.", after=12)

    lp("Det tredje stykke er, hvordan man holder retning. Både valgt og fyret leverandører, styret "
       "entrepriser og aftaler og forhandlet underleverancer i eget selskab. En kontrakt holder ikke af "
       "sig selv, men kun af den opfølgning der ligger bagved, og det skal være tydeligt for alle i "
       "teamet, hvad vi har sagt ja til, og hvad vi har sagt nej til. Retning er ikke et dokument, det "
       "er noget, der bliver holdt fast i hverdagen, også når der er en leverance, der glider.", after=12)

    lp("Rammerne. Det, der får et team til at blive, er ikke lønnen alene. Novafos lover plads til "
       "både faglig fordybelse og et liv uden for arbejdet, og fleksible rammer, stor frihed under "
       "ansvar og en uformel omgangstone og stor frihed under ansvar kommer ikke af sig selv; det "
       "kræver en leder, der er nærværende, tilgængelig og skaber gode rammer, og som er åben for nye "
       "måder at arbejde og samarbejde på. Min erfaring er, at den slags frihed kun fungerer, når "
       "rammerne er klare, og når der er en leder, der viser sig, når rammerne bliver presset. "
       "Samtidig skal en leder kunne skabe retning og gode rammer og binder mennesker, teknologi og "
       "samarbejde sammen, så medarbejderne og opgaverne ikke bliver to spor, der løber hver for sig. "
       "Jeg vil gerne være den leder, der giver konstruktiv feedback og siger tingene, som de er, "
       "også når det er svært.", after=12)

    lp("Det første halve år. De første uger går med at møde alle i teamet enkeltvis, læse "
       "anlægsdokumentation og være med ude så meget som muligt. Efter 60 dage er der et billede af, "
       "hvor de tre store risici ligger i PLC- og eltavleudskiftningen, og efter 90 dage er der en "
       "fast rytme for leverandøropfølgning og en første prioriteret liste over de opgaver, vi skal "
       "løse selv, og dem vi skal købe ude.", after=12)

    lp("Måløv ligger cirka 20 km fra jeres kontor i Birkerød, og turen kører jeg dagligt uden "
       "videre. Det er også derfor, jeg ved, at vandet i hanen derhjemme kommer fra Novafos, fordi min "
       "hjemkommune er en af de ni, I forsyner, og fordi Vi er hverdagsmestre i at håndtere vand. "
       "Ansøgningen er sendt inden fristen den 3. januar 2027.", after=10)

    lp("Med venlig hilsen", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFIL")
    m.para("Elautoriseret maskinmester (LV/MV/HV) med personaleansvar for 8 i eget selskab, faglig "
           "ledelse af 25 specialister på Novo Nordisk og fem år i kritisk drift på Biofos, en "
           "kommunejet forsyning. Har arbejdet med SRO og SCADA fra drift og fejlfinding til "
           "opbygning og idriftsættelse, og med PLC i alt undtagen programmering: valg, "
           "projektering, drift, fejlfinding og ledelse. Er ikke PLC-programmør og ikke elektriker; "
           "søger stillingen, fordi otte specialister skal have en leder, der kan anlægget og ikke "
           "nødvendigvis skrive koden.", after=18)

    m.section("OPGAVER OG LØSNINGER")
    priorities = [
        ("Team, trivsel og udvikling",
         "Ugentlige 1:1 og MUS med 5 elektrikere og 3 lærlinge, strukturerede oplæringsforløb, "
         "arbejdsmiljø og APV, og situationsbestemt ledelse på skiftende arbejdspladser."),
        ("Faglig ledelse af specialister",
         "Faglig ledelse af 25 specialister på Novo Nordisk og matrixledelse mellem ELOHVAC og Data "
         "Power med 4 til 10 personer, fælles prioritering og skriftlige aftaler om rækkefølgen."),
        ("SRO, SCADA og PLC",
         "SRO og SCADA fra drift og fejlfinding til opbygning og idriftsættelse. PLC: valg, "
         "projektering, drift, fejlfinding og ledelse af andres arbejde, ikke programmering."),
        ("Kvalitet og optimering",
         "Kvalitetssikring i form af KS, aflevering og tjeklister, FAT/SAT og IQ/OQ/PQ med nul kritiske fund, 5S og Standard "
         "Work, PDCA og A3 på tilbagevendende fejl."),
        ("Leverandører og kontrakt",
         "Kontrakt- og leverandørstyring med kvalitet, økonomi og dokumentation, serviceaftaler med "
         "responstid og KPI'er, underentreprenører i entreprise, valg og fravalg af leverandører."),
        ("Drift af forsyning",
         "Fem år i kritisk drift i skift på Biofos: pumper, ventilation, højspændingstavler og "
         "SCADA, oppetid, forebyggende vedligehold og akut fejlfinding døgnet rundt."),
        ("Projekt og portefølje",
         "37 samtidige CAPEX-projekter, 11 entrepriser og 14-mands projektteam, med milepæle, "
         "økonomi, risiko og interessenter på tværs af engineering, indkøb og anlæg."),
        ("Data og forbedring",
         "KPI-dashboards, pipelines og AI-værktøjer til tilbud, tidsplaner og rapportering, med over "
         "40 procent gevinst på de opgaver, værktøjerne fjernede arbejde fra."),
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
               "installation, tavler, styring, fejlfinding og forebyggende vedligehold, fra akutte "
               "udkald til afleveret anlæg."),
          ("", "Personaleledelse af 5 elektrikere og 3 lærlinge: daglig planlægning, 1:1 og MUS, "
               "arbejdsmiljø og struktureret oplæring."),
          ("", "Serviceaftaler med responstid og KPI'er, nul kritiske afvigelser ved aflevering, og "
               "kontrakt- og leverandørstyring med kvalitet, økonomi og dokumentation.")]),
        ("Senior idriftsættelsesingeniør og projektleder, elsystem",
         "Novo Nordisk A/S · Kalundborg og Bagsværd · november 2022 til juli 2024",
         [("", "37 samtidige anlægs- og CAPEX-projekter, 2 til 10 mio. kr. pr. stk., med ansvar for "
               "økonomi, fremdrift, risiko og interessenter i et GMP- og FDA/EMA-reguleret miljø."),
          ("", "Faglig ledelse af 25 specialister og FAT/SAT og IQ/OQ/PQ med nul kritiske fund ved "
               "aflevering.")]),
        ("Projekt- og værkstedsleder",
         "Ventek-Air · København · januar 2022 til november 2022",
         [("", "11 samtidige entrepriser for offentlige og private kunder, fra udbud og tilbud til "
               "formel aflevering med et team på 14."),
          ("", "Underentreprenører, aftalegrundlag, sikkerhedsdokumentation og afleveringspakker.")]),
        ("Vedligeholdelses- og driftsleder, værkstedstekniker",
         "Biofos (Lynetten) · København · august 2017 til januar 2022",
         [("", "Kritisk el- og mekanisk drift i skift hele døgnet i en kommunejet forsyning: pumper, "
               "ventilation, højspændingstavler og SCADA."),
          ("", "5S, Standard Work og PDCA, LOTO, risikovurdering og nærved-hændelser som fast "
               "disciplin.")]),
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
    m.para("Lean og Six Sigma anvendt i praksis, ikke certificeret: DMAIC, 5S, PDCA, VSM, A3, "
           "Kaizen, SMED, TPM, 5 Whys, Ishikawa og FMEA.", after=12)

    m.section("KOMPETENCER")
    m.models_table("Fag, metoder og værktøjer", ("Område", "Fag, metoder og værktøjer"), [
        ("Ledelse", "Personaleledelse, faglig ledelse, 1:1 og MUS, SLII, SBI-feedback, "
                    "delegeringstrappen, arbejdsmiljø og APV, oplæring af lærlinge"),
        ("OT/SRO og anlæg", "SRO og SCADA til drift, fejlfinding, opbygning og idriftsættelse; "
                            "PLC til valg, projektering, drift og fejlfinding; tavler, styring, "
                            "instrumentering, pumper og højspændingstavler"),
        ("Forsyning", "Renseanlæg i kritisk drift, drikkevand og spildevand som domæne, oppetid, "
                      "forebyggende vedligehold og akut fejlfinding i skift"),
        ("Leverandør og kontrakt", "Kontraktstyring, leverandørstyring, underentreprenører, AB 18 og "
                                   "ABT 18, KS og aflevering"),
        ("Projekt og portefølje", "Projektledelse, PRINCE2, CAPEX-portefølje, entreprise, milepæle, "
                                  "risikostyring og interessenter"),
        ("Processer og data", "Processer, beskrivelser og instrukser, 5S, PDCA, A3, KPI-dashboards, "
                              "SAP, Power Query og Power BI"),
        ("Sprog og praktisk", "Dansk modersmål, engelsk professionelt, persisk modersmål; kørekort B "
                              "med bil og ca. 20 km til Birkerød"),
    ], widths=(2400, 8146), compact=True)
    m.para("Kontakt: +45 93 99 95 14 · ajlooshahram@gmail.com · Måløv. Birkerød nås dagligt i bil "
           "(ca. 20 km), og ansøgningen sendes inden fristen 3. januar 2027.", after=12)

    # --------------------------------------------------------------- kravmatrix
    m.section("KRAVMATRIX")
    m.models_table("Kravene i opslaget, og dokumentationen bag hvert krav",
                   ("Krav", "Dokumentation"), ROWS, widths=(2860, 7686), compact=True)

    m.section("DE FØRSTE 90 DAGE")
    m.models_table("Hvad der ligger på bordet, og hvornår", ("Hvornår", "Leverance"), [
        ("Dag 30",
         "Alle otte medarbejdere mødt enkeltvis, introduceret til deres opgaver og til deres eget "
         "ansvar. Læst anlægsdokumentation og været ude på anlæggene med teamet, så jeg ved hvad der "
         "ligger på bordet og ikke kun hvad der står i planen."),
        ("Dag 60",
         "Gennemgang af leverandøraftalerne på PLC- og eltavleudskiftningen med kvalitet, økonomi og "
         "dokumentation, og en fast rytme for opfølgning. En første liste over opgaver, vi løser "
         "selv, og dem vi skal købe ude."),
        ("Dag 90",
         "En prioriteret plan for udskiftningen med nedetid, dokumentation og driftsoverdragelse "
         "skrevet ind fra start, og to forbedringer gennemført og dokumenteret i teamets egen "
         "arbejdsgang."),
    ], widths=(1500, 9037), compact=True)

    m.section("SPØRGSMÅL TIL SAMTALEN")
    m.para("Hvor langt er udskiftningen af PLC'er og eltavler kommet, og hvem sidder med ansvaret "
           "for nedetid og dokumentation i dag? Er teamets otte medarbejdere sammensat, så både "
           "platforme og anlægstyper er dækket, eller er der et sted, hvor en enkelt person bærer for "
           "meget? Og hvordan ser de første seks måneder ud for den leder, der skal have teamet med "
           "sig gennem en udskiftning, der ikke må stoppe vandet? Jeg bor i Måløv, kører til Birkerød "
           "dagligt og kan starte efter aftale.", after=10)

    m.save(path, title="Teamleder OT/SRO - Novafos",
           subject="Ansøgning Teamleder til OT/SRO, Novafos Birkerød")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print(OUT)
