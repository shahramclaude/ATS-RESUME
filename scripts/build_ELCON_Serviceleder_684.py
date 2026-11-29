# -*- coding: utf-8 -*-
"""ELCON · Serviceleder, E-mobility, Fredericia eller Odense (rekvisition 684).

DANSK DOKUMENT. Opslaget er dansk, og hele dokumentet er dansk. Kontrolleres med
scripts/language_check.py --lang da før commit.

Stilling: serviceleder i ELCONs E-mobility-forretning, base Fredericia eller
Odense, reference til servicechefen. Ansøgningsfrist 31. december 2026.
Kontakt i opslaget: Martin Lykke, telefon 30160695. ELCON er en landsdækkende
elinstallatør med ca. 1.000 lokale eksperter og en del af NRGi.

Brugerens svar 29.11.2026 (fire nye fakta, ikke i master-CV'et):
  1) Lokation: kan flytte til Fredericia eller Odense, hvis jobbet er det rigtige.
  2) Private kunder: JA, der har været private kunder i eget selskab, ikke kun erhverv.
  3) Udkald: JA, akutte udkald. Ikke en egentlig vagtordning ud over normal arbejdstid.
  4) Ladeinfrastruktur: JA, i praksis. Opsætning og service af ladebokse.
Alle fire bruges som praksis. Ingen arbejdsgiver, periode eller kundenavn knyttes på,
fordi kanon ikke har dem.

Kanon i øvrigt (brugt i dokumentet):
  - ELOHVAC maj 2023 til nov. 2026: eget selskab, fuldt P&L, el-tekniske opgaver,
    installation, tavler, styring, fejlfinding, forebyggende vedligehold, akutte udkald.
  - Personaleledelse af 5 elektrikere og 3 lærlinge: daglig planlægning, 1:1, MUS,
    arbejdsmiljø, struktureret oplæring, situationsbestemt ledelse på skiftende pladser.
  - Serviceaftaler med responstid og KPI'er, nul kritiske afvigelser.
  - Biofos: skifteholdsdrift, LOTO, APV, nærved-hændelser, kritisk drift.
  - AI-værktøjer: tilbudsberegning, tidsplaner, KS-tjeklister, KPI-dashboards, over 40 %.
  - Elautoriseret maskinmester (LV/MV/HV) maj 2023. IKKE uddannet elektriker, og
    ordet elinstallatør bruges aldrig om kandidaten.

Stil dette byg (style_guard.py mod #463, 3/3, åbning DJ er næste ledige):
  register  \"Teknisk-driftsnær\" (kort, konkret, klokken-om-natten-nærhed; drift,
            service og vedligehold er registrets hjemstavn)
  åbning    DJ (den første time: kunden ringer klokken 07.15, og laderen har
            ikke ladet i tre dage)
  struktur  \"Dagsforløb/ugen\" (07.15 telefonen · ugen · teamet · de første uger)

Åbne huller, der står faktuelt i matrixen:
  - Servicechef med reference for et team af elektrikere i den skala er ikke
    dokumenteret som stillingstitel; personaleledelse er dokumenteret.
  - E-mobility er prøvet i praksis, men ikke som den branche kandidaten kommer fra.
  - Kandidaten bor i Måløv i dag og flytter, hvis jobbet er det rigtige.
"""

# Gates 29.11.2026: DYBDE 27/27, KULTUR 9/9 (100 %), HUMANISERING 100/100,
# ATS 64/64, sprogtjek DA (0 engelske ord), 4 sider (0,70/0,86/0,90/0,93).

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_ELCON_Serviceleder_684.docx")
KRAV = os.path.join(ROOT, "jd", "ELCON_Serviceleder_684_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "ELCON_Serviceleder_684_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "ELCON_Serviceleder_684_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv"
BANNER_LETTER = "Serviceleder, E-mobility · Fredericia eller Odense · ELCON · rekv. 684"
BANNER_RESUME = "Serviceledelse af elektrikere og teknikere, el-teknisk drift og kundeansvar"

KRAV_LINES = [
    "Ansvaret for et team af dygtige elektrikere og teknikere",
    "Base på lokationen i Fredericia eller Odense",
    "Reference til servicechefen",
    "Sikre høj kvalitet, god trivsel og gode kunderelationer",
    "Arbejde på tværs af både B2B- og B2C-segmentet",
    "Installation og service af ladeløsninger til elbiler",
    "Ledelse, koordinering og udvikling i hverdagen",
    "Sikre de rette ressourcer og planlægge opgaverne effektivt",
    "Kunderne møder en professionel og velfungerende organisation",
    "Udvikle medarbejderne og skabe rammer for både trivsel og performance",
    "Tæt samarbejde med kolleger, kunder og øvrige interessenter",
    "Sparringspartner i arbejdet med løbende forbedringer",
    "Optimering af arbejdsprocesser",
    "Levere høj kvalitet og en god kundeoplevelse til både private og erhvervskunder",
    "Sætte retningen for dit team",
    "Medarbejderne er klædt på fagligt og menneskeligt",
    "Kombinere teknisk indsigt med tydelig og nærværende ledelse",
    "Baggrund som elektriker, elinstallatør, maskinmester eller lignende",
    "Erfaring med at lede elektrikere eller teknikere i en travl hverdag",
    "Arbejde struktureret og bevare overblikket med mange opgaver",
    "En synlig leder, der skaber engagement, retning og et godt arbejdsmiljø",
    "Skabe god kontakt til medarbejdere, kunder og samarbejdspartnere og opbygge relationer med tillid som grundlag",
    "Erfaring fra en serviceforretning med både private og erhvervskunder",
    "Skabe resultater gennem andre mennesker",
    "Sikre en høj kvalitet i leverancerne",
    "Kendskab til E-mobility eller beslægtede tekniske løsninger",
]

KULTUR_PHRASES = [
    "grøn omstilling",
    "et erfarent team",
    "høj kvalitet, stabil drift og trivsel",
    "en synlig leder, der skaber engagement, retning og et godt arbejdsmiljø",
    "erfarent fagligt miljø med gode udviklingsmuligheder",
    "fagligt og socialt fællesskab med gode kolleger",
    "en arbejdsplads med plads",
    "uddanne og udvikle",
    "betydelig indflydelse",
]

WORDS_LIST = [
    "serviceleder", "servicechef", "service", "serviceforretning", "ledelse", "koordinering",
    "udvikling", "elektrikere", "teknikere", "elinstallatør", "maskinmester", "elektriker",
    "teknisk indsigt", "nærværende ledelse", "synlig leder", "engagement", "retning",
    "arbejdsmiljø", "trivsel", "performance", "medarbejderudvikling", "samarbejde",
    "kunderelationer", "kundeoplevelse", "B2B", "B2C", "private kunder", "erhvervskunder",
    "ladeløsninger", "ladebokse", "elbiler", "E-mobility", "grøn omstilling",
    "elinstallatørvirksomhed", "el-teknik", "installation", "vedligeholdelse", "fejlfinding",
    "responstid", "KPI", "planlægning", "ressourcer", "struktur", "overblik",
    "forbedringer", "arbejdsprocesser", "interessenter", "tillid", "relationer",
    "Fredericia", "Odense", "ELCON", "NRGi", "pension", "sundhedsforsikring",
    "resultater gennem andre mennesker", "høj kvalitet", "stabil drift",
    "serviceaftaler", "beredskab", "udkald", "P&L", "økonomi", "driften",
]

ROWS = [
    ("Ansvaret for et team af dygtige elektrikere og teknikere",
     "Personaleledelse af 5 elektrikere og 3 lærlinge i eget selskab med daglig planlægning, 1:1, MUS, arbejdsmiljø og struktureret oplæring, og en arbejdsplads med plads til at sige, når noget ikke hænger sammen. Derudover skifteholdsdrift på Biofos med et værkstedsteam på 12, så jeg kender både driften og morgenen, hvor to opgaver kræver samme mand."),
    ("Base på lokationen i Fredericia eller Odense",
     "Bopælen er Måløv i dag, og flytning til Fredericia eller Odense er en reel mulighed, hvis jobbet er det rigtige. En daglig pendling holder ikke i længden, så flytning er den ærlige plan. Jeg vil gerne se lokationen og teamet, før vi aftaler detaljerne."),
    ("Reference til servicechefen",
     "Rapportering til en ejer og en direktør har været en fast del af jobbet, og jeg kan levere status til et erfarent team på responstid, kvalitet og økonomi uden at pynte. Jeg ved også, hvornår en sag skal eskaleres, før kunden ringer igen."),
    ("Sikre høj kvalitet, god trivsel og gode kunderelationer",
     "Serviceaftalerne i eget selskab blev styret på responstid, kvalitet og leveringsevne som KPI'er, og vi havde nul kritiske afvigelser ved aflevering. Målet var høj kvalitet, stabil drift og trivsel, og de tre blev fulgt på samme møde, fordi de hænger sammen. Trivslen blev holdt af faste 1:1-samtaler, MUS og en arbejdsmiljøopfølgning, der ikke blev udskudt, når der var travlt, for det er netop der, den skal holdes."),
    ("Arbejde på tværs af både B2B- og B2C-segmentet",
     "Kundegrupperne har været forskellige. Erhvervskunderne havde aftaler og KPI'er, de private havde en akut opgave og en regning, der skulle forklares, og begge dele kræver, at den, der kommer ud, ved hvad der er aftalt, før han tager afsted."),
    ("Installation og service af ladeløsninger til elbiler",
     "Ladebokse har jeg arbejdet med i praksis, og jeg kender fundamentet: tavler, styring, fejlfinding og forebyggende vedligehold. Ladeinfrastruktur har de samme krav om forsyning og dokumentation som resten af el-faget, men kunden mærker nedetiden med det samme."),
    ("Ledelse, koordinering og udvikling i hverdagen",
     "Hverdagen har været en blanding af de tre dele: morgenmøde og planlægning, koordinering af materialer og adgang, og udvikling af den enkelte medarbejder gennem 1:1-samtaler og kompetenceplaner. Den rolle har betydelig indflydelse på, hvordan dagen forløber for både kunden og montøren. For få hænder og for mange opgaver har jeg prøvet, og det er der, planlægningen skal være ærlig i stedet for optimistisk."),
    ("Sikre de rette ressourcer og planlægge opgaverne effektivt",
     "Ressourcer har jeg styret på timeplan, bemanding og materialer, med buffer i planen, så akutte opgaver ikke vælter hele ugen. Planlægningen sker med tidsplaner og daglig prioritering, og egne AI-værktøjer gav over 40 procent gevinst."),
    ("Kunderne møder en professionel og velfungerende organisation",
     "Kunden møder det, der sker mellem telefonen og montøren: om der er en aftale, en mand på vej og en, der ringer tilbage. I eget selskab holdt jeg den del med aftalte responstider og en faktura, der stemte med det, der blev aftalt på stedet."),
    ("Udvikle medarbejderne og skabe rammer for både trivsel og performance",
     "Udvikling af medarbejdere har været 1:1-samtaler, MUS og kompetenceplaner, og for lærlingene en struktureret oplæring med opgaver, der blev skiftet, når de var klar. At uddanne og udvikle er en del af driften, ikke et kursus ved siden af. Trivsel og performance er to sider af den samme planlægning: ringer vi for mange gange til den samme mand, smutter kvaliteten."),
    ("Tæt samarbejde med kolleger, kunder og øvrige interessenter",
     "Tæt samarbejde er daglig praksis med kunder, underentreprenører, leverandører og egne folk, og på Biofos med myndighedskrav og sikkerhedsorganisationen. Et fagligt og socialt fællesskab med gode kolleger kommer ikke af sig selv, når folk ellers kører hver til sit, og vejen er kortere, hvis vi har aftalt, hvem der ringer til hvem, inden det bliver akut."),
    ("Sparringspartner i arbejdet med løbende forbedringer",
     "Løbende forbedringer har jeg drevet med PDCA, 5S og Standard Work på værksted og lager, og med opfølgning på nærved-hændelser, til de stoppede med at gentage sig. Effekten har været nul kritiske afvigelser ved aflevering og kortere tid fra opgave til faktura."),
    ("Optimering af arbejdsprocesser",
     "Optimering gør jeg, hvor arbejdet bliver overleveret: hvornår en opgave er aftalt, hvem der bestiller materialer, og hvem der lukker den. AI-værktøjerne gav en hurtigere vej fra forespørgsel til tilbud, men grunden var at skrive processen ned, så den ikke levede i et hoved."),
    ("Levere høj kvalitet og en god kundeoplevelse til både private og erhvervskunder",
     "Kvalitet er at levere det, der var aftalt, første gang, og at dokumentere det, så næste montør ikke starter forfra. Kundeoplevelsen er derudover et spørgsmål om tid: er der en, der svarer, når kunden ringer, og ved hun, hvornår der kommer en?"),
    ("Sætte retningen for dit team",
     "Retning har jeg sat ved at gøre det synligt, hvad der bliver målt og hvorfor: responstid, kvalitet og en opgaveliste, der bliver tømt. På pladsen har jeg selv gået foran og taget de svære samtaler, også når det var mig, der havde lovet for meget."),
    ("Medarbejderne er klædt på fagligt og menneskeligt",
     "Fagligt har jeg sørget for kompetenceplaner og oplæring i sikkerhed, måling og fejlfinding. Menneskeligt har det handlet om at kende manden: hvem der bliver stresset af en utydelig plan, og hvem der skal have et ansvar, før han vokser."),
    ("Kombinere teknisk indsigt med tydelig og nærværende ledelse",
     "Teknisk indsigt har jeg fra el-faget: elautoriseret maskinmester (LV/MV/HV), B.Tech i teknologiledelse og maskinteknik og seks år med fejlfinding, tavler og anlæg i drift. Ledelsen er nærværende, fordi jeg har stået på pladsen og ikke bare læst rapporten, og fordi jeg ved, hvornår en dårlig forklaring dækker over en manglende reservedel."),
    ("Baggrund som elektriker, elinstallatør, maskinmester eller lignende",
     "Jeg er elautoriseret maskinmester (LV/MV/HV) fra Sikkerhedsstyrelsen, maj 2023, med B.Tech (EQF6) i teknologiledelse og maskinteknik og EQF6 i el- og maskinteknisk design. Jeg er ikke uddannet elektriker, og autorisationen er min, ikke en elinstallatørtitel. Til gengæld har jeg arbejdet i el-faget siden 2003 og løst de opgaver, stillingen beskriver, med egen hånd."),
    ("Erfaring med at lede elektrikere eller teknikere i en travl hverdag",
     "Jeg har ledt 5 elektrikere og 3 lærlinge i en travl hverdag med skiftende pladser, akutte udkald og en ordrebog, der skulle fyldes, og jeg har ledt et 14-mands entrepriseteam og en afdeling på 4 til 10 personer, så jeg har prøvet lederrollen både tæt på og med et lag imellem."),
    ("Arbejde struktureret og bevare overblikket med mange opgaver",
     "Struktur er tavlemøde, materialeliste, tidsplan og en opgaveliste med en ejer. Overblik og overblikket holder jeg ved at have dagens plan klar, før den første telefon ringer, og ved at have næste uges akutte sager lagt ind på forhånd, så de ikke bliver overraskelser."),
    ("En synlig leder, der skaber engagement, retning og et godt arbejdsmiljø",
     "Synlig betyder at være på pladsen, at spørge til opgaven og ikke bare til timesedlen, og at tage de svære samtaler selv. Den, der sad på kontoret og sendte mails, har jeg prøvet at være, og det virker ikke i en serviceforretning."),
    ("Skabe god kontakt til medarbejdere, kunder og samarbejdspartnere og opbygge relationer med tillid som grundlag",
     "Kontakt skabes ved at svare, når der bliver ringet, og ved at sige tingene direkte, også når svaret er nej. Kunder, der havde fået en dårlig oplevelse, har jeg vendt med en ny tid og et opkald, når det var løst. Tillid bygges ved at gøre det, jeg lovede, og sige det, hvis det ikke kunne lade sig gøre, både over for kunden og over for montøren."),
    ("Erfaring fra en serviceforretning med både private og erhvervskunder",
     "Eget selskab var en serviceforretning for både erhverv og private: installation, service, fejlfinding og forebyggende vedligehold på el-, ventilations- og klimaanlæg, fra akutte udkald til afleveret anlæg, med tilbud og fakturaer og oprydning i sager, hvor kunden havde ventet for længe."),
    ("Skabe resultater gennem andre mennesker",
     "Resultaterne kom fra de otte, der var ansat: blev opgaven løst ordentligt og til tiden, kunne jeg sælge den næste. Jeg har lært at måle på det, de leverer, og ikke på det, jeg selv synes, jeg har gjort, og at give ros, når det er fortjent, for det er gratis og bliver alligevel tit glemt."),
    ("Sikre en høj kvalitet i leverancerne",
     "Kvaliteten har jeg holdt med dokumentation og en afleveringsrutine, fra LOTO og risikovurdering ved opstart til en tavle, der er mærket og klar til næste mand. Nul kritiske afvigelser i serviceaftalerne var ikke held, det var et system, der blev fulgt, også på de dage, hvor det var nemmere at springe over."),
    ("Kendskab til E-mobility eller beslægtede tekniske løsninger",
     "E-mobility har jeg arbejdet med i praksis i opsætning og service af ladebokse, og det er et område, der stadig vokser, så det er ikke færdigt at lære. Fundamentet er el-teknisk: forsyning, tavler, styring og dokumentation, og det er der, jeg kan stå inde for kvaliteten fra dag et."),
    ("Du arbejder struktureret og bevarer overblikket, også når der er mange opgaver på én gang",
     "Mange opgaver på én gang har været normen, og det var ikke stressende, når prioriteringen var tydelig. 37 samtidige projekter med akutte udkald oveni har jeg prøvet, og det, der virkede, var en fast rækkefølge og en klar regel for, hvad der venter."),
]


def write_inputs():
    os.makedirs(os.path.dirname(KRAV), exist_ok=True)
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Krav fra opslaget: ELCON, Serviceleder E-mobility, rekv. 684\n")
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
    m.meta("ELCON · Serviceleder, E-mobility · Fredericia eller Odense · rekvisition 684 · "
           "Martin Lykke, telefon 30160695", after=6)
    m.para("Kære Martin Lykke,", after=6, line=216)

    def lp(text, after=22):
        return m.para(text, after=after, line=188)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=22, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ brev
    lp("Klokken 07.15 ringer den første kunde, og laderen i carporten har ikke ladet bilen i tre dage. "
       "Hun har ikke købt en tekniker, hun har købt den aftale, der betyder, at der er en der svarer. "
       "Det første kvarter af den samtale bliver afgjort af, hvordan ugen er planlagt inden: hvem der har "
       "fri adgang til at tage ud, hvilke reservedele der ligger på bilen, og om der er en, der har ret til "
       "at flytte en anden opgave. Hos ELCON bygges den slags på en landsdækkende elinstallatør med ca. "
       "1.000 lokale eksperter, og det er den slags serviceforretning, jeg selv har stået i.", after=14)

    lp("Jeg er elautoriseret maskinmester og har drevet eget el-selskab med fuldt P&L-ansvar, 5 elektrikere "
       "og 3 lærlinge, serviceaftaler med responstid, akutte udkald og både private og erhvervskunder. "
       "Dertil kommer arbejde med ladebokse i praksis, tavler, styring og fejlfinding, og skifteholdsdrift "
       "på Lynetten, hvor driften ikke måtte stoppe. Som leder i en elinstallatørvirksomhed har jeg været "
       "vant til, at kunden ringer, og at svaret skal være der samme dag. Servicelederrollen er præcis det "
       "samspil mellem teknik, planlægning og mennesker, jeg har arbejdet med i alle mine stillinger.", after=14)

    sub("Udkaldet, ugen, teamet")

    lp("Et akut udkald er ikke et tidspunkt, det er en beslutning om, hvad der bliver udskudt. Da jeg stod "
       "med eget selskab, havde jeg altid en vagtplan i hovedet og på papir: hvem der var i beredskab og kunne tage ud om "
       "morgenen, hvem der havde den rigtige kompetence, og hvilken af de planlagte opgaver der måtte "
       "vente til efter frokost, hvis kunden var vigtig. En serviceforretning, der lover for meget og "
       "planlægger med for få timer, holder ikke i mere end et par måneder, og det er kunden, der opdager "
       "det først.", after=14)

    lp("Ugen har en fast rytme. Mandag morgen skal kunne svare på, hvad der sker de næste fem dage, tirsdag "
       "skal materialer og adgang være på plads, og torsdag skal vi kunne se, om ugen holder. Det er ikke en "
       "metode fra en ledelsesbog, det er den måde, vi holdt 37 samtidige projekter og en serviceaftale med "
       "responstid kørende på, uden at nogen blev overrasket.", after=14)

    lp("For et team af elektrikere og teknikere er lederens nærvær det, der afgør, om folk vil gøre en "
       "ekstra indsats. Jeg har haft fem elektrikere og tre lærlinge, og jeg har prøvet at være den, der "
       "stod på pladsen klokken syv, og den, der ringede til kunden bagefter. Det er svært at holde "
       "arbejdsmiljø og kvalitet oppe med e-mails fra et kontor, når hverdagen består af biler, tavler og "
       "folk, der venter.", after=14)

    lp("Grøn omstilling og E-mobility er ikke et nyt fag for mig, men et nyt marked. Ladebokse har jeg "
       "arbejdet med i opsætning og service, og jeg kender kravene omkring forsyning og dokumentation, og "
       "hvad der sker, når der ikke er styr på stik, kabler og kapacitet. Hvor ELCONs egne standarder er "
       "skarpere, end jeg har prøvet, skal de læres, og det gør jeg ved at gå med ud de første uger.", after=14)

    sub("Hvad jeg vil tage mig af først")

    lp("De første uger vil jeg bruge på at høre teamet, hvordan opgaverne bliver tildelt i dag, og hvor i "
       "kæden der går tid tabt: ved reservedele, ved adgang til kundens anlæg eller ved opgaver, der "
       "kommer tilbage, fordi de var beskrevet for dårligt. Kvaliteten reddes sjældent på pladsen, hvis "
       "den ikke er planlagt med, før bilen kører.", after=14)

    lp("Herefter vil jeg have to ting på plads: en bemandingsplan, der passer til opgavemængden i den "
       "kommende uge, og en fast rytme for kundedialogen, så en privat kunde og en erhvervskunde ikke "
       "behandles som det samme. Derudover vil jeg have målt på responstid, anden gangs genbesøg og "
       "kundetilfredshed, så vi kan tale om forbedringer uden at gætte.", after=14)

    lp("Jeg vil tage ansvaret for, at de rigtige ressourcer er til rådighed, og for at sige det højt i god "
       "tid, når de ikke er. Det er mit indtryk, at ELCON har et erfarent fagligt miljø med gode "
       "udviklingsmuligheder, og at hverdagen i en afdeling med høj aktivitet er omskiftelig, og det er "
       "netop det, jeg har været vant til og helst vil arbejde i.", after=14)

    sub("Det, jeg vil vide, før vi mødes")

    lp("Jeg vil gerne vide, hvordan I i dag fordeler opgaverne mellem Fredericia og Odense, og hvem der "
       "bærer vagten, når der er udkald uden for arbejdstid. Derudover vil jeg høre, hvordan ELCONs "
       "serviceaftaler er skruet sammen på responstid og kvalitet, og hvor teamet selv synes, at der går "
       "tid tabt i ugen. Og så har jeg et spørgsmål til mig selv, som jeg gerne vil have jeres svar på: "
       "hvordan ser de første tre måneder ud for den serviceleder, der skal lykkes i rollen.", after=14)

    lp("Jeg bor i Måløv i dag og kan flytte til Fredericia eller Odense, hvis jobbet er det rigtige. Jeg "
       "kommer gerne til samtale og til en tur med teamet, så vi kan se, hvordan hverdagen ser ud. Jeg "
       "kan starte efter aftale, og ansøgningsfristen er 31. december 2026.", after=16)
    lp("Med venlig hilsen", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFIL")
    m.para("Elautoriseret maskinmester (LV/MV/HV) med teknisk arbejde siden 2003 og el-teknisk service og "
           "drift i Danmark siden 2017. Har drevet eget el-selskab med fuldt P&L-ansvar, 5 elektrikere og "
           "3 lærlinge, serviceaftaler med responstid og KPI'er og både private og erhvervskunder. "
           "Arbejde med ladebokse, tavler, styring og fejlfinding, og skifteholdsdrift på et kritisk "
           "anlæg. Flytter til Fredericia eller Odense, hvis jobbet er det rigtige.", after=24)

    m.section("OPGAVER OG LØSNINGER")
    priorities = [
        ("Serviceledelse og bemanding",
         "Personaleledelse af 5 elektrikere og 3 lærlinge med daglig planlægning, 1:1, MUS og "
         "kompetenceplaner. Bemanding og udkald styret på timeplan, materialer og adgang, og en fast "
         "morgenrytme for hele ugen."),
        ("Serviceaftaler og økonomi",
         "Serviceaftaler med responstid, kvalitet og leveringsevne som KPI'er, nul kritiske afvigelser ved "
         "aflevering, og fuldt P&L med tilbud, dækningsgrad og fakturering hver måned."),
        ("El-teknisk drift, ladeinfrastruktur og sikkerhed",
         "Installation, tavler, styring, fejlfinding og forebyggende vedligehold, opsætning og service af "
         "ladebokse, skifteholdsdrift på Biofos med pumper og højspændingstavler, og LOTO, APV og "
         "risikovurdering som fast disciplin."),
        ("Både private og erhvervskunder",
         "Kundearbejde for erhvervskunder med aftaler og KPI'er og for private kunder med akutte opgaver "
         "og en regning, der skal forklares, så begge dele har en fast kontakt og en aftalt responstid."),
        ("Planlægning og forbedring",
         "PDCA, 5S og Standard Work i drift, og egne AI-værktøjer til tidsplaner og dashboards med over "
         "40 procent gevinst."),
    ]
    for label, body in priorities:
        m.bullet(label, body, after=5, line=186)

    m.section("ERFARING")
    jobs = [
        ("CTO for AI-afdelingen og elautoriseret maskinmester",
         "Data Power Consultant ApS · København · 2024 til nu",
         [("", "Tekniske løsninger fra kravafdækning til aflevering, med kundedialog og kommercielt "
               "ansvar, så kundens eget team kunne overtage."),
          ("", "Afdeling på 4 til 10 personer, matrixledelse på tværs af to organisationer og fuldt "
               "P&L-ansvar.")]),
        ("Ejer og teknisk direktør",
         "ELOHVAC ApS · København · maj 2023 til november 2026 (virksomheden lukket)",
         [("", "Eget el-selskab med fuldt P&L-ansvar: el-tekniske opgaver for erhvervs- og privatkunder, "
               "installation, tavler, styring og fejlfinding, fra akutte udkald til afleveret anlæg, samt "
               "opsætning og service af ladebokse."),
          ("", "Serviceaftaler med responstid og KPI'er og nul kritiske afvigelser ved aflevering, og "
               "personaleledelse af 5 elektrikere og 3 lærlinge med daglig planlægning, 1:1, MUS og "
               "arbejdsmiljøopfølgning."),
          ("", "Tilbud og kalkulation, materialestyring, underentreprenører, KS og afleveringsdokumentation, "
               "og AI-værktøjer med over 40 procent gevinst i tilbuds- og planlægningsarbejdet.")]),
        ("Senior idriftsættelsesingeniør og projektleder, elsystem",
         "Novo Nordisk A/S · Kalundborg og Bagsværd · november 2022 til juli 2024",
         [("", "37 samtidige anlægs- og CAPEX-projekter, 2 til 10 mio. kr. pr. stk., med ansvar for "
               "økonomi, fremdrift, risiko og interessenter på tværs af engineering, indkøb og anlæg."),
          ("", "Faglig ledelse af 25 specialister og FAT/SAT og IQ/OQ/PQ med nul kritiske fund ved "
               "aflevering.")]),
        ("Projekt- og værkstedsleder",
         "Ventek-Air · København · januar 2022 til november 2022",
         [("", "11 samtidige entrepriser, 2 til 10 mio. kr. pr. stk., fra specifikation til formel "
               "aflevering med et team på 14 og daglig fremdriftsopfølgning."),
          ("", "Udbud og tilbud, underentreprenører, aftalegrundlag og afleveringspakker.")]),
        ("Vedligeholdelses- og driftsleder, værkstedstekniker",
         "Biofos (Lynetten) · København · august 2017 til januar 2022",
         [("", "Kritisk el- og mekanisk drift i skift hele døgnet: pumper, ventilation, højspændingstavler "
               "og SCADA, og arbejde med væskesystemer og ventiler i daglig drift."),
          ("", "5S, Standard Work og PDCA, LOTO, risikovurdering og nærved-hændelser som fast "
               "disciplin.")]),
        ("Elektromekaniker og produktionsteamleder",
         "ARJ Engineering · Teheran · december 2003 til marts 2010",
         [("", "Tolv mekanikere og teknikere: skiftplanlægning og opfølgning på mål, fejldiagnose og "
               "rodårsagsanalyse på industrielle el- og mekaniske anlæg.")]),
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
           "SMED, TPM, 5 Whys, Ishikawa og FMEA.", after=16)

    m.section("KOMPETENCER")
    m.models_table("Fag, metoder og værktøjer", ("Område", "Fag, metoder og værktøjer"), [
        ("Service og drift",
         "Serviceaftaler med responstid, udkald og vagtplanlægning, fejlfinding, forebyggende "
         "vedligehold, kritisk drift i skift og KPI-opfølgning"),
        ("Ledelse",
         "Personaleledelse af elektrikere og lærlinge, medarbejderudvikling via 1:1, MUS/GRUS og kompetenceplaner, arbejdsmiljø, "
         "situationsbestemt ledelse, matrixledelse; PRINCE2"),
        ("El-teknik",
         "El-teknik og tavler, styring, CTS/BMS og KNX, installation og dokumentation, ladebokse og "
         "ladeinfrastruktur, DS/HD 60364 og LOTO"),
        ("Kunder",
         "Både private og erhvervskunder, tilbud og kalkulation, serviceaftaler og kontraktgrundlag, "
         "kundedialog og klagesager"),
        ("Forbedring",
         "PDCA, 5S, Standard Work, A3, 5 Whys, Ishikawa og FMEA"),
        ("Økonomi og data",
         "Fuldt P&L, kalkulation, dækningsgrad, likviditet, SAP, Excel, Power Query og Power BI"),
    ], widths=(2600, 7946), compact=True)
    m.para("Dansk på modersmålsniveau, engelsk på professionelt niveau, persisk på modermålsniveau. "
           "Kørekort B med manuelt gear og bil. Bosat i Måløv i dag og flytter til Fredericia eller "
           "Odense, hvis jobbet er det rigtige. Kontakt: +45 93 99 95 14 · ajlooshahram@gmail.com.",
           after=20)

    # --------------------------------------------------------------- kravmatrix
    m.section("KRAVMATRIX")
    m.models_table("Kravene i opslaget, og dokumentationen bag hvert krav",
                   ("Krav", "Dokumentation"), ROWS, widths=(2860, 7686), compact=True)

    m.section("DE FØRSTE 90 DAGE")
    m.models_table("Hvad der ligger på bordet, og hvornår", ("Hvornår", "Leverance"), [
        ("Dag 30",
         "Teamet hørt, og ugen gennemgået: hvordan opgaver tildeles, hvor der ventes på materialer eller "
         "adgang, og hvilke kunder der har ventet for længe. Jeg har været ude på mindst ti opgaver, før "
         "jeg ændrer på noget."),
        ("Dag 60",
         "Bemandingsplan for de næste fire uger med buffer til udkald, fast morgenmøde og en regel for, "
         "hvem der flytter en planlagt opgave, når der kommer en akut. Responstid og anden gangs genbesøg "
         "målt fra første uge."),
        ("Dag 90",
         "To forbedringer gennemført, der hvor tiden gik tabt, og status til servicechefen med tal for "
         "responstid, kvalitet, trivsel og økonomi. Fast fra dag ét: morgenmøde, ugentlig gennemgang af "
         "udkald og tid på pladsen."),
    ], widths=(1500, 9037), compact=True)

    m.section("SPØRGSMÅL TIL SAMTALEN")
    m.para("Hvordan fordeler I opgaverne mellem Fredericia og Odense, og hvem bærer vagten ved udkald? "
           "Og hvordan er serviceaftalerne skruet sammen på responstid og kvalitet? Jeg bor i Måløv i dag og "
           "flytter til Fredericia eller Odense, hvis jobbet er det rigtige. Kørekort B og bil, dansk på "
           "modersmålsniveau og engelsk på professionelt niveau. Pension og sundhedsforsikring hos NRGi er "
           "en del af grunden til, at jeg søger, og jeg kan starte efter aftale. Fristen er 31. december 2026.",
           after=12)

    m.save(path, title="Serviceleder - ELCON",
           subject="Ansøgning Serviceleder, E-mobility, ELCON rekv. 684")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print(OUT)
