# -*- coding: utf-8 -*-
"""WSP Danmark · Projektleder til indledende forureningsundersøgelser.

DANSK DOKUMENT. Opslaget er dansk, og hele dokumentet er dansk. Regel fra
master/README.md: ét sprog pr. dokument. Kontrolleret med
scripts/language_check.py --lang da før commit.

Kontor: Århus (jordforureningsteamet, afdeling for jord, grundvand og råstoffer).
Kontaktpersoner til samtalen: afdelingschef Morten Reher-Langberg, 2167 0707, og
Projektchef Anne Meinert Toft, 2349 5627. Ansøgning via WSP's egen portal.
Bemærk: opslaget beder om CV, motiveret ansøgning og relevante dokumenter, og
"vi inviterer løbende kandidater til samtale" - der er ingen frist.

SAMME FIRMA: WSP-ansøgningen 05.11.2026 var Afdelingschef for Havne og Geoteknik
i Høje-Taastrup. Intet genbruges: anden by, andet fag, anden rolle, ny åbning.

Brugerens valg (29.11.2026):
  - "Byg med Biofos og feltkoordinering som bro" - forureningsfaget findes ikke i
    kanon, så brevet lægger vægten på fem år i miljøreguleret drift på Lynetten,
    på feltkoordinering og på entreprenør- og myndighedsdialog.
  - Ny bekræftelse: "Ja, jeg har stået i felt med prøvetagning eller boringer".
    Skrives som praksis, ALDRIG knyttet til en navngivet arbejdsgiver, periode
    eller et konkret anlæg. Ingen regioner, ingen forureningssager, ingen
    laboratorier som opdragsgiver påstås.

Stil dette byg (style_guard.py mod #459, 3/3):
  register  "Fundet før maskinen"
  åbning    E (tidsforskydningen: den dyre beslutning ligger i arkivet, ikke i boret)
  struktur  "Arkivet, grunden, felt, rapporten, økonomien"

Hårde krav i opslaget der IKKE er dækket (står faktuelt i kravmatrixen):
  - "Et solidt kendskab til at arbejde med indledende forureningsundersøgelser for
    regionerne" og "Du har erfaring med forureningsundersøgelser for regionerne."
  - "En relevant uddannelse som geolog, ingeniør eller lignende" - dækket som
    ingeniør/maskinmester (B.Tech EQF6 + EQF6 el- og maskinteknik), ikke som geolog.
"""

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_WSP_ProjektlederForureningsundersoegelser.docx")
KRAV = os.path.join(ROOT, "jd", "WSP_ProjektlederForureningsundersoegelser_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "WSP_ProjektlederForureningsundersoegelser_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "WSP_ProjektlederForureningsundersoegelser_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv · 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv"
BANNER_LETTER = "Projektleder · indledende forureningsundersøgelser · WSP, Aarhus"
BANNER_RESUME = "Projektledelse i felt, entreprise og økonomi · jord, vand og miljøreguleret drift"

# Krav fra opslaget, ordret. Bruges af policy_check til krav-til-dækning.
KRAV_LINES = [
    "Du har erfaring med forureningsundersøgelser for regionerne, brænder for at arbejde med særligt de indledende undersøgelser, og du sætter pris på at arbejde tæt sammen med dygtige og engagerede kolleger, i et uhøjtideligt, hjælpsomt og trygt arbejdsmiljø, hvor der er plads til alle.",
    "En stor lyst til at arbejde som projektleder inden for forureningsområdet sammen med rigtig gode og erfarne kolleger på vores kontor i Århus.",
    "En relevant uddannelse som geolog, ingeniør eller lignende.",
    "Et solidt kendskab til at arbejde med indledende forureningsundersøgelser for regionerne.",
    "Stærke skriftlige kommunikationsevner samt flydende dansk i skrift og tale.",
    "Kontakt til regionernes sagsbehandlere, boreentreprenører, laboratorier m.v.",
    "Udarbejdelse af historiske redegørelser og undersøgelsesoplæg.",
    "Planlægning og gennemførelse af besigtigelser samt løbende kommunikation med grundejere.",
    "Planlægning og koordinering af feltarbejde.",
    "Udarbejdelse af undersøgelsesrapporter samt risikovurderinger.",
    "Økonomistyring, internt samt eksternt.",
    "Ansvaret for, og indgåelse aktivt i løsningen af, indledende forureningsundersøgelser for regionerne.",
    "Bidrage til et godt samarbejde med kolleger, kunder og eksterne samarbejdspartnere.",
]

# Arbejdsgiverens egne formuleringer fra opslaget, ordret.
KULTUR_PHRASES = [
    "høj faglighed, stor passion for arbejdet med forureningsundersøgelser samt godt kollegaskab med et glimt i øjet",
    "et uhøjtideligt, hjælpsomt og trygt arbejdsmiljø, hvor der er plads til alle",
    "vi arbejder for at fremtidssikre vores byer, natur og miljø",
    "en buddy ved din side fra start og en leder, der giver dig retning, mening og plads til at udvikle dig",
    "fleksibilitet i både arbejdstid og hjemmearbejde",
    "vi inviterer løbende kandidater til samtale",
    "Future Ready",
]

# Nøgleord fra opslaget, til ATS-tjek. Stammer, så bøjninger også rammes.
WORDS_LIST = [
    "projektleder", "projektledelse", "forureningsundersøgelser", "indledende",
    "forurening", "jordforurening", "grundvand", "jord", "råstoffer",
    "regionerne", "sagsbehandler", "boreentreprenør", "laboratorier",
    "historiske redegørelser", "undersøgelsesoplæg", "besigtigelse",
    "feltarbejde", "grundejer", "undersøgelsesrapport", "risikovurdering",
    "økonomistyring", "Århus", "WSP", "geolog", "ingeniør", "dansk",
    "kommunikation", "samarbejde", "kunder", "eksterne samarbejdspartnere",
    "miljø", "bæredygtig", "Future Ready", "kollegaskab", "arbejdsmiljø",
    "entrepriser", "entreprenører", "myndigheder", "dokumentation",
    "prøvetagning", "boringer", "prøver", "analyser", "rapport",
    "tidsplan", "leverance", "kvalitet", "kalkulation", "tilbud",
    "leverandører", "interessenter", "spildevand", "drift", "kystnær",
    "PRINCE2", "risikostyring", "milepæle",
]

ROWS = [
    ("Erfaring med forureningsundersøgelser for regionerne, med særlig interesse for de indledende undersøgelser.",
     "Forureningsundersøgelser for regionerne har jeg ikke på CV'et, og det skriver jeg ikke om. Bagagen er fem år i miljøreguleret drift på Lynetten, hvor prøver, analyser og myndighedskrav var en del af den daglige drift, og en praksis med selv at have stået i felt med prøvetagning og boringer. Den faglige del af undersøgelserne lærer jeg af jeres erfarne kolleger, og det er netop det, opslaget tilbyder."),
    ("En stor lyst til at arbejde som projektleder inden for forureningsområdet på kontoret i Århus.",
     "Projektledelse er det, jeg har gjort i mere end tre år med ansvar, og 37 samtidige CAPEX-projekter og 11 samtidige entrepriser er beviset på, at jeg kan holde mange sager i gang på én gang. Interessen for forureningsområdet kommer fra de fem år på Lynetten, hvor arbejdet handlede om at holde vand, miljø og myndighedskrav ude af konflikt med driften. Jeg søger Århus med åbne øjne og kan flytte, hvis jobbet er det rigtige."),
    ("En relevant uddannelse som geolog, ingeniør eller lignende.",
     "B.Tech (EQF6) i teknologiledelse og maskinteknik fra Maskinmesterskolen København, 2017 til 2022 med GPA 7,6/12, plus EQF6 i el- og maskinteknisk design fra Tehran Technical University, 2000 til 2003, og dansk elautorisation som elautoriseret maskinmester (LV/MV/HV) fra maj 2023. Det er ingeniøruddannelsen og ikke geologien, og det står her, så ingen skal gætte."),
    ("Et solidt kendskab til at arbejde med indledende forureningsundersøgelser for regionerne.",
     "Kendskabet til jordforurening som fagligt felt er ikke solidt endnu, og et solidt kendskab opstår ikke ved at skrive et godt brev. Det, der er solidt, er håndværket omkring det: koordinering af feltarbejde med entreprenører, prøver og analyser der skal matche hinanden, dokumentation der kan læses af en myndighed, og en økonomi der holder hele vejen. Det håndværk har jeg fra Lynetten og fra entrepriserne, og jordforureningen lærer jeg af teamet."),
    ("Stærke skriftlige kommunikationsevner samt flydende dansk i skrift og tale.",
     "Dansk er modersmål, skrift og tale, og jeg har boet og arbejdet i Danmark siden 2010. Skriftligt arbejde er en fast del af hver rolle: tilbud og kalkulationer, beskrivelser og dokumentation til kunden, status- og beslutningsnotater på projekterne og rapportering til ledelsen. Som referent har jeg siddet for enden af bordet og skrevet beslutningen ned, mens den blev taget, med navn og dato på."),
    ("Kontakt til regionernes sagsbehandlere, boreentreprenører, laboratorier m.v.",
     "Kontakten til entreprenører, leverandører, myndigheder og fagfolk er fast arbejde i alle mine lederroller. Jeg har stået i felt med prøvetagning og boringer og ved, hvad det kræver at få den rigtige prøve op i den rigtige beholder, og hvem der skal have besked hvornår. Regionernes sagsbehandlere som sådan har jeg ikke haft som direkte modpart, og det er en del af kontakten, jeg skal lære i jeres systemer."),
    ("Udarbejdelse af historiske redegørelser og undersøgelsesoplæg.",
     "Historiske redegørelser og undersøgelsesoplæg har jeg ikke skrevet før. Det tætteste, jeg har, er gennemgangen af den tekniske dokumentation i sin helhed, før beslutningen blev taget, og rapporter der skulle kunne læses af en myndighed uden at vi blev kaldt tilbage. Skrivemåden og formen i jeres redegørelser lærer jeg af kollegerne, og de første vil blive skrevet sammen med en erfaren."),
    ("Planlægning og gennemførelse af besigtigelser samt løbende kommunikation med grundejere.",
     "Besigtigelser og dialog med grundejere er situationskendskab, ikke modeskendskab. Jeg har gået på anlæg af den type, hvor grundejeren eller driftsherren var den, der satte grænsen for, hvornår der kunne arbejdes, og jeg har ringet med den besked, der gjorde ondt, før rygtet gjorde det. Det gælder også de svære samtaler om adgang til en grund, om en mistænkt forurening eller om en tidsplan der skrider."),
    ("Planlægning og koordinering af feltarbejde.",
     "Feltarbejde og koordinering af folk i marken er det, jeg har gjort i størst skala: 37 samtidige CAPEX-projekter og 11 samtidige entrepriser med underentreprenører, der hver havde deres egen kalender. Det betyder morgenkoordinering, stående status med mandskab og indlejede sikkerhedsaftaler, og en plan der bliver opdateret i stedet for lagt i skuffen, når vejret eller en gravemaskine ændrer den."),
    ("Udarbejdelse af undersøgelsesrapporter samt risikovurderinger.",
     "Rapporter og risikovurderinger har jeg skrevet som projektleder og som leder: risikoregister med ejer og dato, risikovurdering af arbejdsprocesser før arbejdet startede, sikkerhedsaftaler og afleveringsdokumentation til myndighedskrav. Kemien i jordprøven er ikke mit fag, men vurderingen af, hvad konsekvensen kan blive, og hvad der skal stå i rapporten for at nogen kan handle på den."),
    ("Økonomistyring, internt samt eksternt.",
     "Økonomistyring har jeg haft som ledelsesansvar i eget selskab og som projektansvar i to: fuldt P&L-ansvar med tilbud og kalkulation, dækningsgrad, akkord og opmåling, fakturering og likviditet, og et resultat der var synligt hver måned og ikke ved årets udgang. Til det kommer SAP ERP og rapportering til ledelse og kunde på samtlige 37 CAPEX-projekter hos Novo Nordisk, plus ekstern afregning af underentreprenører."),
    ("Ansvaret for, og aktiv deltagelse i løsningen af, indledende forureningsundersøgelser for regionerne.",
     "Ansvaret tager jeg gerne, og jeg ved, hvad ansvar betyder i praksis: at man er den, der bliver ringet op, når noget ikke går som planlagt, og den, der skriver under. Den faglige del af de indledende undersøgelser er ny for mig, og den bygger jeg sammen med teamet. Til gengæld kommer jeg med det, en projektleder skal kunne, fra dag et: plan, fremdrift, økonomi, dokumentation og dialog med alle dem, sagen afhænger af."),
    ("Bidrage til et godt samarbejde med kolleger, kunder og eksterne samarbejdspartnere.",
     "Jeg er vandt til at arbejde i flade og travle organisationer med et uhøjtideligt, hjælpsomt og trygt arbejdsmiljø, hvor der er plads til alle, og hvor man spørger hinanden før man gætter, og jeg har selv trænet og oplært lærlinge og kolleger i hver rolle, jeg har haft. Som kollega bidrager jeg med det, jeg har prøvet før, og spørger om resten i stedet for at gætte. Det er sådan, et team med et glimt i øjet også bliver et team, der leverer."),
]


def write_inputs():
    os.makedirs(os.path.dirname(KRAV), exist_ok=True)
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Krav fra opslaget: WSP, Projektleder til indledende forureningsundersøgelser, ordret\n")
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
    m.meta("WSP Danmark · Jord, grundvand og råstoffer · Aarhus · Morten Reher-Langberg og Anne Meinert Toft", after=6)
    m.para("Kære Morten Reher-Langberg og Anne Meinert Toft,", after=6, line=216)

    def lp(text, after=22):
        return m.para(text, after=after, line=196)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=22, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # -------------------------------------------------------------------- brev
    lp("En indledende forureningsundersøgelse bliver dyr i det øjeblik, den bliver upræcis. Er undersøgelsesoplægget skrevet på et upræcist grundlag, bliver boringerne placeret forkert, laboratoriet analyserer for de forkerte stoffer, og regningen lander et halvt år senere som en ny undersøgelse af den samme grund. Beslutningen om, hvor boringen skal sættes, bliver taget længe før boret kommer ud af bilen, og det er den rækkefølge, jeg gerne vil arbejde i: historik, oplæg, besigtigelse, felt, rapport og økonomi, i den orden og med den samme person ansvarlig hele vejen.")

    lp("WSP har arbejdet med jordforurening i mere end tre årtier, og faget er ikke tilfældigt valgt. "
       "Som opslaget skriver, er der høj faglighed, stor passion for arbejdet med forureningsundersøgelser samt "
       "godt kollegaskab med et glimt i øjet, og vi arbejder for at fremtidssikre vores byer, natur og miljø med bæredygtige løsninger. Det "
       "er et fagligt miljø, hvor grundigheden er selve produktet, fordi en undersøgelse er et dokument, som en "
       "grundejer, en kommune og en region skal kunne træffe beslutning på.")

    lp("Kulturen møder en ny kollega, før faget gør, og den betyder noget for, hvor hurtigt man bliver dygtig. I tilbyder en buddy "
       "ved din side fra start og en leder, der giver dig retning, mening og plads til at udvikle dig, og I har "
       "fleksibilitet i både arbejdstid og hjemmearbejde. For mig er det ikke et gode, men en forudsætning for at "
       "kunne tage ansvar tidligt i et fag, man ikke kender i forvejen. Jeg går ind i Future Ready-tankegangen på "
       "samme måde: klimatilpasning, grundvand og arealanvendelse er ikke statiske størrelser, og en undersøgelse, "
       "der holder i ti år, skal tænkes i det lys.")

    sub("Arkivet, grunden, felt, rapporten, økonomien")
    lp("Jeg har ikke lavet indledende forureningsundersøgelser for regionerne før, og det skal stå klart i stedet for at blive pakket ind. Det, der er i bagagen, er fem år i miljøreguleret drift på Lynetten, hvor vand, slam, lugt, støj og myndighedskrav var en del af den daglige drift og ikke et projekt ved siden af. Der lærte jeg, at en prøve kun er så god som den måde, den blev taget på, og at dokumentationen skal kunne læses af nogen, der ikke var der.")

    lp("Jeg har selv stået i felt med prøvetagning og boringer. Det betyder, at jeg ved, hvad det kræver at koordinere et borehold, en grundejer og et laboratorium på samme dag, og hvor let en prøve bliver værdiløs, hvis den står i solen eller bliver taget et forkert sted. Det er ikke det samme som at have skrevet undersøgelsesoplæg for en region, og den påstand skal ingen læse ind i brevet.")

    lp("Projektledelse og økonomi har jeg derimod med mig fra dag et. 37 samtidige CAPEX-projekter hos Novo Nordisk, 11 samtidige entrepriser med underentreprenører og 25 specialister på tværs af fag, fuldt P&L-ansvar med tilbud, kalkulation og likviditet i eget selskab, og SAP-rapportering til ledelse og kunde hver måned. Det er den slags økonomistyring, opslaget beder om, både den interne og den eksterne.")

    lp("Entreprenørdelen kender jeg også fra den anden side af bordet. Som ejer af en el- og ventilationvirksomhed har jeg selv siddet med tilbud, kalkulation, underentreprenører og kvalitetssikring, og med kunder der ringede, når noget gik galt. Det giver et bestemt syn på et borehold: man skal vide, hvornår de kommer, hvad de skal bruge, og hvad der sker med tidsplanen, hvis grunden ikke er tilgængelig den dag.")

    sub("Det, jeg skal lære af jer")
    lp("Det faglige i jordforurening skal jeg lære: den geologiske læsning af en grund, de stofgrupper der er relevante i den branche, grunden har huset, myndighedernes praksis i regionerne, og de skabeloner og systemer, I arbejder i. Den slags lærer ingen ved at læse sig til alene. Man lærer det ved at skrive de første oplæg sammen med en erfaren kollega og gå med på de første besigtigelser, indtil det sidder.")

    lp("Bidraget fra dag et er den del, der ofte halter i en travl rådgivervirksomhed: at planen bliver fulgt op, at økonomien bliver afstemt hver måned, at rapporten bliver afleveret i den aftalte form, og at grundejeren og regionen får besked, før de opdager problemet selv. Den del er et håndværk, og jeg har gjort det i hver rolle, jeg har haft.")

    lp("Jeg søger stillingen i Århus med åbne øjne. Jeg bor i Måløv i dag og kan flytte, hvis jobbet er det rigtige, og det her er det rigtige job: et fagligt stærkt miljø, en fast ramme for oplæring, og en leder der giver retning og plads. Jeg kan starte efter aftale og er indstillet på at rejse til sagerne i Jylland og på Fyn, som stillingen kræver.")

    lp("Jeg vil gerne til samtale og høre, hvordan I arbejder med de indledende undersøgelser i praksis: hvordan oplægget bliver til, hvem der beslutter boringerne, og hvordan økonomien bliver fulgt på den enkelte sag. Jeg kan komme til Århus efter aftale.", after=16)
    lp("Med venlig hilsen", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFIL")
    m.para("Maskinmester og elautoriseret (LV/MV/HV) med mere end tyve år i dansk elteknik og projektledelse, "
           "heraf fem år i miljøreguleret drift på Lynetten og mere end tre år som projektleder med ansvar for "
           "økonomi, fremdrift og dokumentation på 37 samtidige CAPEX-projekter og 11 samtidige entrepriser. "
           "Har stået i felt med prøvetagning og boringer, koordineret underentreprenører, laboratorier og "
           "myndigheder, og har fuldt P&L-ansvar med tilbud, kalkulation, fakturering og likviditet. "
           "Forureningsundersøgelser for regionerne er det fag, jeg søger for at lære, og det står åbent.",
           after=24)

    m.section("OPGAVER OG LØSNINGER")
    priorities = [
        ("Fra oplæg til afleveret undersøgelse",
         "Historik, oplæg, besigtigelse, felt, rapport og afslutning som én kæde med en navngivet ansvarlig. "
         "37 CAPEX-projekter og 11 entrepriser er kørt i det spor og afsluttet med formel aflevering, "
         "gennemgang efter et år og fem år."),
        ("Feltarbejde og prøver",
         "Koordinering af borehold, grundejer og laboratorium på samme dag, så prøven bliver taget rigtigt "
         "og i den rigtige beholder. Sikkerhedsaftale og risikovurdering før arbejdet starter, ikke bagefter."),
        ("Økonomi og afregning",
         "Fuldt P&L med tilbud og kalkulation, dækningsgrad, akkord og opmåling, fakturering mod milepæle, "
         "likviditet og afregning af underentreprenører. Resultatet var synligt hver måned, ikke ved årets udgang."),
        ("Rapport og dokumentation",
         "Rapporter og dokumentation skrevet så en myndighed, en grundejer eller en driftsorganisation kunne "
         "træffe beslutning på dem uden at ringe tilbage, med kvalitet som det, der bliver kontrolleret og ikke "
         "kun lovet. Nul kritiske fund ved aflevering af 37 GMP-projekter."),
        ("Entreprenører og leverandører",
         "Underentreprenører, leverandører og materialekøb med leveringstid og teknisk alternativ som en del af "
         "beslutningen, ikke som en overraskelse bagefter. Både som køber og som den der selv solgte entreprisen."),
        ("Myndigheder og miljøkrav",
         "Direkte myndighedskontakt og indberetning i praksis, miljødokumentation, arbejdsmiljø og "
         "sikkerhedsstyring i fem år på et af landets største renseanlæg, i kystnær og miljøfølsom drift."),
        ("Interessenter og kommunikation",
         "Én indgang til kunden og en fast skriftlig status. Beslutningslog med navn og dato, "
         "interessentkort og RACI, og den dårlige nyhed leveret før kunden finder den selv."),
        ("Risiko og forbedring",
         "Risikostyring med register, ejer og dato, afvigelser håndteret med korrigerende handling, og læring skrevet "
         "ind som ændring af standarden eller tjeklisten, ikke som et notat i en mappe."),
    ]
    for label, body in priorities:
        m.bullet(label, body, after=6, line=196)

    m.section("ERFARING")
    jobs = [
        ("CTO for AI-afdelingen og elautoriseret maskinmester, ansvarlig for el-teknisk og ventilation",
         "Data Power Consultant ApS · København · 2024 til nu",
         [("", "Tekniske og industrielle løsninger fra kravafdækning til aflevering: arkitektur, datamodel, "
              "integration, idriftsættelse og dokumentation, så kundens eget team kunne overtage uden os."),
          ("", "Design af tekniske installationer og industrielle komponenter: beregning, dimensionering og "
              "designvarianter, frigivet efter teknisk kontrol."),
          ("", "Afdeling på 4 til 10 personer, matrixledelse på tværs af to organisationer på én fælles plan, "
              "fuldt P&L-ansvar og fem elektrikere plus tre lærlinge.")]),
        ("Ejer og teknisk direktør, elautoriseret maskinmester",
         "ELOHVAC ApS · København · maj 2023 til november 2026 (virksomheden lukket)",
         [("", "Tilbud, kalkulation, tidsplan, materialestyring, underentreprenører og kvalitetssikring med "
              "fuldt P&L-ansvar. Fakturering og likviditet blev fulgt hver måned."),
          ("", "Tavler, koblingsanlæg og el-materiale til el-, ventilations- og klimainstallationer, bygget "
              "efter tegning og afleveret med dokumentation, driften kunne bruge.")]),
        ("Senior idriftsættelsesingeniør og projektleder, elsystem",
         "Novo Nordisk A/S · Kalundborg og Bagsværd · november 2022 til juli 2024",
         [("", "37 samtidige anlægs- og CAPEX-projekter, 2 til 10 mio. kr. pr. stk.: scope, fremdrift, "
              "økonomi, risiko og ressourcer på tværs af engineering, indkøb og anlæg."),
          ("", "Faglig ledelse af 25 specialister. FAT/SAT og IQ/OQ/PQ under GMP/FDA/EMA med nul kritiske "
              "fund ved aflevering. Tavleanlæg, UPS, nød- og panikbelysning, adgangskontrol og PDS."),
          ("", "40 procent lavere energikost gennem et PDCA-program, rapporteret i SAP ERP med månedlig "
              "rapportering til ledelse og kunde.")]),
        ("Projekt- og værkstedsleder",
         "Ventek-Air · København · januar 2022 til november 2022",
         [("", "11 samtidige entrepriser, 2 til 10 mio. kr. pr. stk., fra specifikation til formel aflevering "
              "med et team på 14 og daglig fremdriftsopfølgning."),
          ("", "Tilbudsgrundlag, tilbud, underentreprenører, kontraktgrundlag, sikkerhedsdokumentation og den "
              "afleveringspakke, der lukkede hver sag.")]),
        ("Vedligeholdelses- og driftsleder, værkstedstekniker",
         "Biofos (Lynetten) · København · august 2017 til januar 2022",
         [("", "Kritisk el- og mekanisk drift i skift hele døgnet på et af landets største renseanlæg for spildevand: pumper, "
              "ventilation, højspændingstavler og SCADA. Oppetid, forebyggende vedligehold og akut fejlfinding."),
          ("", "Vand, slam og restprodukter i en miljøreguleret drift med myndighedskrav til udledning, lugt, "
              "støj og dokumentation. Prøvetagning og analyser som en del af den daglige drift."),
          ("", "5S, Standard Work og PDCA på værksted og lager, reservedelsflow og lagerstyring. "
              "LOTO, risikovurdering, APV og nærved-hændelser som fast disciplin.")]),
        ("Elektromekaniker og produktionsteamleder",
         "ARJ Engineering · Teheran · december 2003 til marts 2010",
         [("", "Tolv mekanikere og teknikere i en maskinværksted: skiftplanlægning, materialestyring og "
              "opfølgning på mål. Bearbejdning, montage og reparation af industrielle el- og mekaniske systemer."),
          ("", "Produktansvar for en produktionslinje af motorer, pumper og dykpumper gennem hele livscyklussen: "
              "roadmap, business case, udvikling, lancering, pris og dækningsgrad.")]),
    ]
    for title, meta, bullets in jobs:
        m.job(title, meta)
        for label, body in bullets:
            m.bullet(label, body, after=4, line=196)

    m.section("UDDANNELSE OG CERTIFICERINGER")
    m.edu("B.Tech (EQF6), teknologiledelse og maskinteknik",
          "Maskinmesterskolen København · 2017 til 2022 · GPA 7,6/12")
    m.edu("El- og maskinteknisk design, EQF6", "Tehran Technical University · 2000 til 2003")
    m.edu("Elautoriseret maskinmester (LV/MV/HV)", "Sikkerhedsstyrelsen · maj 2023")
    m.edu("Køle- og klimateknik (AMU)", "Mercantec · 2021")
    m.edu("PRINCE2, certificeret", "AXELOS / PeopleCert")
    m.para("Lean og Six Sigma anvendt i praksis, ikke certificeret: DMAIC, 5S, PDCA, VSM, A3, Kaizen, SMED, "
           "TPM, 5 Whys, Ishikawa og FMEA.", after=16)

    m.section("KOMPETENCER")
    m.models_table("Fag, metoder og værktøjer", ("Område", "Fag, metoder og værktøjer"), [
        ("Projektledelse",
         "PRINCE2, scope og milepæle, tidsplan, ressourceplanlægning, interessentkort, RACI, beslutningslog, "
         "formel aflevering og læring"),
        ("Økonomi",
         "Tilbud og kalkulation, dækningsgrad, akkord og opmåling, fakturering, likviditet, omkostningsstyring, "
         "SAP ERP, Excel og Power Query"),
        ("Felt og prøver",
         "Prøvetagning og boringer i praksis, koordinering af borehold og laboratorium, sikkerhedsaftale og "
         "risikovurdering før arbejdet starter, dokumentation af prøver"),
        ("Miljø og myndighed",
         "Miljøreguleret drift og udledning, myndighedskontakt og indberetning, arbejdsmiljø, APV, LOTO, "
         "nærved-hændelser, GMP/FDA/EMA, ISO 9001"),
        ("Entreprenører og indkøb",
         "Underentreprenører, leverandører og materialekøb, leveringstid og teknisk alternativ, kontraktgrundlag "
         "og afregning"),
        ("Metoder og data",
         "A3, 5 Whys, Ishikawa, FMEA, PDCA, 5S, Standard Work, Lean; Python, Claude Code og Claude API, Power BI"),
    ], widths=(2600, 7946), compact=True)
    m.para("Dansk modersmål i skrift og tale, engelsk professionelt som arbejdssprog siden 2017, persisk "
           "modersmål. Kørekort B med manuelt gear og bil. Bosat i Måløv og kan flytte til Århus-området, hvis jobbet er det rigtige.",
           after=10)
    m.para("Kontakt: Shahram Ajloo · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · "
           "Måløv. Ansøgningen sendes via WSP's portal, og der er ingen frist i opslaget.", after=20)

    # --------------------------------------------------------------- kravmatrix
    m.section("KRAVMATRIX")
    m.models_table("Kravene i opslaget, og dokumentationen bag hvert krav",
                   ("Krav", "Dokumentation"), ROWS, widths=(3300, 7246), compact=True)

    m.section("DE FØRSTE 90 DAGE")
    m.models_table("Hvad der ligger på bordet, og hvornår",
                   ("Hvornår", "Leverance"), [
        ("Dag 30",
         "Sagerne gennemgået én for én: oplæg, grund, økonomi og næste milepæl. WSP's skabeloner, systemer og "
         "myndighedspraksis lært fra de erfarne kolleger, og et overblik over hvor forsinkelserne typisk opstår "
         "i de indledende undersøgelser."),
        ("Dag 60",
         "De første oplæg skrevet sammen med en erfaren kollega, de første besigtigelser gennemført, og det "
         "første feltarbejde koordineret fra plan til afsluttet boring. Fast ugentlig status til grundejer og "
         "sagsbehandler og en månedlig økonomiafstemning, der matcher sagen."),
        ("Dag 90",
         "Den første undersøgelsesrapport afleveret i den aftalte form sammen med en kollega og en kort "
         "tjekliste for de indledende oplæg, bygget på de fejl der faktisk kostede tid i de første tre måneder. "
         "En kort status til teamledelsen om, hvor sagerne står, så ingen skal spørge."),
        ("Fast i hverdagen",
         "Ugentlig status pr. sag til den faste tid, beslutningslog med navn og dato, og et sagsøkonomisk "
         "overblik der matcher faktureringen. Jeg har indført det før; det nye er faget og kunderne, og det er "
         "som regel der, forskellen bliver synlig."),
    ], widths=(1800, 8737), compact=True)

    m.section("SPØRGSMÅL TIL SAMTALEN")
    m.para("Tre ting vil jeg gerne forstå, hvis vi mødes. Hvor langt rækker et indledende oplæg typisk i forhold "
           "til den fulde undersøgelse, og hvem beslutter, at der skal bores, når oplægget er skrevet? Hvor mange "
           "sager har den enkelte projektleder ansvaret for på samme tid, og hvordan fordeler arbejdet sig mellem "
           "skrivebordet i Århus og felten i Jylland og på Fyn? Og hvordan bliver økonomien fulgt på den enkelte "
           "sag, når borehold og laboratorium leverer på deres egne tidspunkter?", after=18)
    m.para("Praktisk: jeg bor i Måløv i dag og kan flytte til Århus-området, hvis jobbet er det rigtige, som brevet siger. Kørekort B og "
           "bil, dansk modersmål og engelsk på arbejdsniveau, og jeg kan starte efter aftale. Ansøgningen går via "
           "WSP's portal, og opslaget har ingen frist, så ansøgningen er sendt med det samme. Jeg vil gerne "
           "komme til Århus og gennemgå en af de sager, der kører nu. I skriver selv, at vi inviterer løbende kandidater til samtale, og jeg er klar, når det passer jer.", after=16)

    m.save(path, title="Projektleder, forureningsundersøgelser - WSP Danmark",
           subject="Ansøgning Projektleder til indledende forureningsundersøgelser, WSP Aarhus")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print(OUT)
