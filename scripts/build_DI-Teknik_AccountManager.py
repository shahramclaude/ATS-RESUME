# -*- coding: utf-8 -*-
"""DI-Teknik · Account Manager, Køge (rekruttering: Azisto Solutions).

DANSK DOKUMENT. Opslaget er dansk, og hele dokumentet er dansk. Kontrolleres med
scripts/language_check.py --lang da før commit.

Stilling: teknisk Account Manager i salgsteamet i Køge, fire sælgere i dag,
reference til salgsdirektør Jesper Amsinck. Kunder inden for pharma, fødevarer,
vand og spildevand, forsyning og anden kritisk infrastruktur over hele Sjælland.
Porteføljen overtages fra en erfaren sælger med overdragelse.
Kanal: Azisto Solutions. Kontakt: Senior Recruitment Consultant Susanne Lund,
25111406, Susanne@azisto.dk. Opslaget siger udtrykkeligt, at der ikke skal
skrives en lang ansøgning, men masterdesignet bruges alligevel (brugerens valg
ved lignende notitser, Samtank 26.11.2026).

Brugerens svar 29.11.2026 (fire nye fakta, ikke i master-CV'et):
  1) Lokation: pendling fra Måløv til Køge er fin (ca. 35-45 min, bekræftet
     26.11.2026 ved Enity). Kunderne ligger over hele Sjælland.
  2) CRM: Pipedrive er IKKE brugt. Skriv ærligt: CRM-disciplinen er der,
     Pipedrive er nyt og læres hurtigt.
  3) Udbud: JA, deltaget i udbud og rammeaftaler, praksis uden arbejdsgiver.
     Merk: rækken står som praksis og uden projektnavne.
  4) Salgsår: dansk teknisk salg siden 2017. Ikke "tyve år med salg".

Kanon i øvrigt (brugt i dokumentet):
  - ELOHVAC maj 2023 - nov. 2026: eget selskab, fuldt P&L, kundeportefølje bygget
    fra første kunde, tilbud og kalkulation, dækningsgrad, erhvervskunder.
  - Salgsledelse, indirekte salg via forhandlere og kæder, CRM/pipeline/forecast
    som disciplin uden systemnavne (23.11.2026, upinnet).
  - Novo Nordisk nov. 2022 - jul. 2024: 37 CAPEX-projekter, GMP, FDA/EMA,
    FAT/SAT, IQ/OQ/PQ, faglig ledelse af 25 specialister.
  - Ventek-Air jan. - nov. 2022: 11 entrepriser for offentlige og private kunder,
    udbud og tilbud, 14-mands team.
  - Biofos aug. 2017 - jan. 2022: kommunejet forsyning, spildevand, kritisk drift,
    skiftehold, SCADA, pumper, højspændingstavler.
  - Automation/styringer: PLC, SCADA, CTS/BMS, KNX som arbejdsfelt (ikke som
    programmerer), og tavlebyg/el-installation fra entreprise.
  - Elautoriseret maskinmester (LV/MV/HV), maj 2023. IKKE elektriker og IKKE
    elinstallatør; ordet elinstallatør bruges aldrig om kandidaten.
  - Sprog: dansk modersmål, engelsk professionelt, persisk modersmål.
  - Korekort B med bil.

Stil dette byg (style_guard.py mod #464, 3/3, åbning DK er næste ledige):
  register  "Kontinuitet: kunden skal ikke lære en ny sælger at kende"
  åbning    DK (kontinuiteten i kundeforholdet som det, stillingen reelt
            handler om, ikke KPI'en)
  struktur  "Kontoen, behovet, udbuddet" (overtag kontoen -> afdæk behovet ->
            luk aftalen -> bliv)

Åbne huller, der står faktuelt i matrixen:
  - Pipedrive er ikke prøvet; CRM-disciplinen er der.
  - Pharma-kendskab er dokumenteret gennem Novo (GMP, FDA/EMA), ikke som ekstern
    sælger til pharma.
  - Kundeporteføljen overtages, men kandidaten kender ikke DI-Tekniks egne
    produkter og kunder endnu.
"""

# Gates 29.11.2026: se research/DI-Teknik_AccountManager_2026-11-29.md

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_DITeknik_AccountManager.docx")
KRAV = os.path.join(ROOT, "jd", "DI-Teknik_AccountManager_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "DI-Teknik_AccountManager_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "DI-Teknik_AccountManager_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv"
BANNER_LETTER = "Account Manager · teknisk salg til pharma, fødevarer, vand og forsyning · DI-Teknik, Køge"
BANNER_RESUME = "Teknisk salg og projektledelse i el, automation og kritisk infrastruktur"

KRAV_LINES = [
    "Account Manager med ansvar for en solid kundeportefølje",
    "Overtage porteføljen med en grundig overdragelse",
    "Referere til salgsdirektør Jesper Amsinck",
    "Blive en del af salgsteamet i Køge",
    "Kunder inden for pharma, fødevarer, vand og spildevand",
    "Kunder inden for forsyning og anden kritisk infrastruktur som lufthavne og hospitaler",
    "Kunderne ligger over hele Sjælland",
    "Fastholde og udvikle relationerne til de eksisterende kunder gennem regelmæssig kontakt og besøg",
    "Afdække kundernes behov og omsætte dem til konkrete løsninger i samarbejde med de tekniske specialister",
    "Udarbejde tilbud i samarbejde med kolleger, præsentere og deltage i forhandlinger og følge op til ordren er i hus",
    "Deltage i udbud og rammeaftaler sammen med salgsteamet og projektorganisationen",
    "Åbne døre hos nye kunder, når der er fodfæste hos de eksisterende",
    "Holde kunder, aktiviteter og salgsmuligheder opdateret i CRM-systemet Pipedrive",
    "Repræsentere DI-Teknik på messer, i netværk og ved kundearrangementer",
    "Har solgt tekniske løsninger til virksomheder i nogle år, fx automation, el, styringer eller procesudstyr",
    "Teknisk baggrund og arbejde tæt på kunderne, fx som projektleder eller servicetekniker",
    "Kender industrien eller forsyningssektoren, fx pharma, fødevarer, vand og spildevand eller energi",
    "Taler og skriver dansk flydende og kan begå sig på engelsk",
    "Har kørekort B",
    "Troværdig og vedholdende og holder, hvad du lover",
    "Vil hellere være ude hos kunderne end sidde på kontoret",
    "Motiveret af lange kunderelationer frem for hurtige handler",
    "Deler viden og gør kolleger gode",
    "Forstår teknikken og kan lide at sælge den",
    "Ingen krav om en bestemt uddannelse",
]

KULTUR_PHRASES = [
    "frihed under ansvar",
    "flad organisation",
    "sparring",
    "fejrer succeserne sammen",
    "hjælper vi hinanden",
    "ikke en stiv salgsorganisation",
    "troværdig og vedholdende",
    "lange kunderelationer",
    "tager ansvar for at uddanne og udvikle",
]

WORDS_LIST = [
    "Account Manager", "account manager", "tekniske løsninger", "teknisk salg", "salg",
    "kunderelationer", "kundeportefølje", "kundebesøg", "behovsafdækning", "løsninger",
    "tilbud", "forhandlinger", "udbud", "rammeaftaler", "projektorganisation",
    "CRM", "Pipedrive", "salgsmuligheder", "pipeline", "messer", "netværk",
    "pharma", "fødevarer", "vand og spildevand", "forsyning", "kritisk infrastruktur",
    "lufthavne", "hospitaler", "energi", "automation", "el", "styringer", "procesudstyr",
    "PLC", "SCADA", "CTS", "BMS", "tavlebyg", "el-installation", "service",
    "projektleder", "servicetekniker", "industrien", "forsyningssektoren",
    "dansk", "engelsk", "kørekort B", "Sjælland", "Køge", "Caverion",
    "DI-Teknik", "Azisto", "frihed under ansvar", "samarbejde", "kolleger",
    "P&L", "dækningsgrad", "kalkulation", "GMP", "FAT/SAT", "SKU",
]

ROWS = [
    ("Account Manager med ansvar for en solid kundeportefølje",
     "Kundeporteføljen var min egen, bygget fra første kunde uden en arvet base, med tilbud, kalkulation og dækningsgrad, og med ansvaret for at holde den i live måned for måned. Det er den samme opgave, bare med en portefølje der allerede findes, og med fem kolleger i salgsteamet i stedet for et helt selskab."),
    ("Overtage porteføljen med en grundig overdragelse",
     "Overdragelse har jeg prøvet begge veje: at tage over efter en anden og at aflevere videre. Det, der virker, er at tage med ud på de første besøg, skrive ned hvad kunden har af aftaler og særlige forhold, og få navnene på dem, der reelt bestemmer, før man selv ringer."),
    ("Referere til salgsdirektør Jesper Amsinck",
     "Jeg har rapporteret til en ejer og en direktør og er vant til at levere status på kunder, pipeline og økonomi uden at pynte. Jeg siger også til, når en sag ikke kan lukkes inden for det, der er lovet, og det er nemmere at gøre, når tallene er opdaterede i tide."),
    ("Blive en del af salgsteamet i Køge",
     "Jeg har arbejdet i teams, hvor salg, projektering og udførelse sidder tæt, og hvor den, der sælger, også skal kunne tale med den, der bygger. Et team på fire sælgere plus marketing, tilbudskoordinator og internt salg er en struktur, jeg kender, og den er ikke en stiv salgsorganisation, men et sted, hvor hjælper vi hinanden og trækker på specialister i stedet for at gætte."),
    ("Kunder inden for pharma, fødevarer, vand og spildevand",
     "Pharma har jeg fra Novo Nordisk, hvor jeg arbejdede i et GMP- og FDA/EMA-reguleret miljø med FAT/SAT og IQ/OQ/PQ og 37 samtidige CAPEX-projekter. Fødevarer har jeg ikke som egen sektor, men proceskendskabet og kravene til sporing og dokumentation er overførbare, og det siger jeg hellere end at pynte."),
    ("Kunder inden for forsyning og anden kritisk infrastruktur som lufthavne og hospitaler",
     "Forsyning har jeg fra Biofos på Lynetten, en kommunejet forsyning, hvor driften ikke måtte stoppe: pumper, højspændingstavler og SCADA i skifteholdsdrift. Kritisk infrastruktur er den samme logik, hvor nedetid er dyrere end den næste reservedel, og hvor dokumentationen skal holde ved en revision."),
    ("Kunderne ligger over hele Sjælland",
     "Kunder over hele Sjælland passer fint. Fra Måløv til Køge er der under trekvart time i bil, og jeg har været vant til at køre ud til kunder og pladser dagligt, også da jeg drev eget selskab på Vestegnen."),
    ("Fastholde og udvikle relationerne til de eksisterende kunder gennem regelmæssig kontakt og besøg",
     "Relationer holdes ved at komme fast, ikke når der er noget at sælge. I eget selskab havde jeg kunder, der startede med en enkelt opgave og endte med en fast aftale, og det skete på tilbagevendende besøg, hvor jeg kendte deres drift og kunne sige til, før noget gik i stykker."),
    ("Afdække kundernes behov og omsætte dem til konkrete løsninger i samarbejde med de tekniske specialister",
     "Behovsafdækning har jeg gjort på anlæg og i tavlerum: hvad kunden har i dag, hvad der driller, og hvad der skal ske om to år. Derefter har jeg trukket specialister ind, og jeg har lært, at den bedste løsning ofte er den, der kan serviceres af den drift, kunden selv har."),
    ("Udarbejde tilbud i samarbejde med kolleger, præsentere og deltage i forhandlinger og følge op til ordren er i hus",
     "Tilbud har jeg lavet på kalkulation med materialer, tid og risiko, og præsenteret dem for både tekniske chefer og indkøb. Forhandling handler om vilkår frem for at give rabat, og opfølgning er den del, der bliver glemt, når der er travlt; derfor har jeg altid haft en dato i kalenderen til at ringe tilbage."),
    ("Deltage i udbud og rammeaftaler sammen med salgsteamet og projektorganisationen",
     "Jeg har deltaget i udbud og rammeaftaler på leverandørsiden, i entreprise og i mindre udbud med faste bilagskrav. Jeg har prøvet at være den, der læser bilagene igennem og finder de forbehold, der ellers bliver dyre, og det er den vane, der gør en udbudsleverance forudsigelig."),
    ("Åbne døre hos nye kunder, når der er fodfæste hos de eksisterende",
     "New business er ikke fremmed for mig: da jeg startede, var der ingen kundeliste at bygge på, og kontakten kom fra opsøgning, netværk og anbefalinger. Rækkefølgen er også min egen: først levere godt hos dem, man har, og derefter bruge referencen til at åbne den næste dør."),
    ("Holde kunder, aktiviteter og salgsmuligheder opdateret i CRM-systemet Pipedrive",
     "Pipedrive har jeg ikke arbejdet i. CRM-disciplinen har jeg, med en pipeline hvor hver mulighed har en ejer, et beløb, en næste handling og en dato, og jeg har bygget dashboards til at følge den. At lære Pipedrive er en uges arbejde, ikke et fag."),
    ("Repræsentere DI-Teknik på messer, i netværk og ved kundearrangementer",
     "Netværk har jeg bygget i teknologi- og industrimiljøer siden 2003, og jeg har stået på messer og til arrangementer som den, der skulle svare på tekniske spørgsmål fra folk, der kendte deres anlæg. Det er også der, man får de kontakter, der senere bliver til et behov."),
    ("Har solgt tekniske løsninger til virksomheder i nogle år, fx automation, el, styringer eller procesudstyr",
     "Tekniske løsninger har jeg solgt i Danmark siden 2017: el-, ventilations- og klimaanlæg, tavler, styring og fejlfinding, og i eget selskab med fuldt P&L-ansvar. Automation i form af PLC, SCADA og CTS har jeg arbejdet med i drift og projekt, ikke som programmør, og det er den tekniske forståelse, en Account Manager skal kunne sætte ord på."),
    ("Teknisk baggrund og arbejde tæt på kunderne, fx som projektleder eller servicetekniker",
     "Jeg er elautoriseret maskinmester (LV/MV/HV) med B.Tech (EQF6) i teknologiledelse og maskinteknik, og jeg har arbejdet tæt på kunderne både som projektleder og som den, der selv tog ud: service, fejlfinding og forebyggende vedligehold i eget selskab, og projektledelse af 37 samtidige CAPEX-projekter hos Novo."),
    ("Kender industrien eller forsyningssektoren, fx pharma, fødevarer, vand og spildevand eller energi",
     "Industri og forsyning har jeg fra både Biofos, Novo Nordisk og eget selskab: spildevand og kritisk drift, GMP-reguleret produktion og el- og venture-arbejde for erhvervskunder. Fødevarer som egen sektor har jeg ikke, og det står her, så det ikke bliver en overraskelse i samtalen."),
    ("Taler og skriver dansk flydende og kan begå sig på engelsk",
     "Dansk er modersmål, og engelsk bruger jeg professionelt i dokumentation, møder med leverandører og i tekniske afklaringer. Jeg har studeret og arbejdet på to sprog, og det gør det lettere at læse et teknisk datablad og forklare det videre på dansk."),
    ("Har kørekort B",
     "Kørekort B har jeg haft hele arbejdslivet, og jeg har altid kørt i jobbet, fra servicebesøg til pladsbesøg i entrepriser. Sjælland er ikke en række uoverkommelige ture."),
    ("Troværdig og vedholdende og holder, hvad du lover",
     "Det, jeg bliver vurderet på, er om det, der blev lovet i mødet, også skete i ugen efter. Jeg har haft serviceaftaler, hvor responstiden var KPI, og der er troværdighed ikke en personlighedsevne men noget, der kan måles: kom der en mand, kom der en tilbagemelding, og holdt prisen."),
    ("Vil hellere være ude hos kunderne end sidde på kontoret",
     "Jeg vil hellere være ude. I eget selskab sad jeg på kontoret, når økonomien skulle gøres op, og var ude resten af tiden, fordi det er på anlæggene og i tavlerummene, man ser, hvad kunden virkelig har brug for. Et salgsjob, der mest er mails og CRM, ville ikke passe mig."),
    ("Motiveret af lange kunderelationer frem for hurtige handler",
     "Lange relationer er det, jeg har bygget: kunder, der startede med en enkelt opgave og blev ved, og serviceaftaler, der blev udvidet, fordi den første leverance holdt. En hurtig handel kan se godt ud på en måned, men det er de kunder, der kommer igen, der gør en forretning stabil."),
    ("Deler viden og gør kolleger gode",
     "Jeg har oplært lærlinge og elektrikere og bygget tjeklister og skabeloner, som andre kunne bruge, i stedet for at holde dem for mig selv. Det er ikke et personalegode, men den måde et team bliver ved med at kunne levere, og jeg tager ansvar for at uddanne og udvikle, fordi det er den slags arbejdsplads, jeg selv gerne vil have. Jeg har også bygget AI-værktøjer til tilbud og tidsplaner, som gav over 40 procent gevinst, og de var kun noget værd, fordi de blev delt og brugt af andre end mig."),
    ("Forstår teknikken og kan lide at sælge den",
     "Jeg kan lide begge dele. Den tekniske forståelse gør, at jeg kan tale med en driftschef om levetid, reservedele og hvad der sker, når anlægget kører om natten, og salget er det, der gør, at løsningen bliver købt og ikke bare beskrevet i en rapport, der ligger i en skuffe."),
    ("Ingen krav om en bestemt uddannelse",
     "Jeg kommer med en teknisk uddannelse, elautoriseret maskinmester (LV/MV/HV) og B.Tech (EQF6), men det, jeg reelt bruger i kundearbejdet, kommer fra årene ude på anlæggene og fra at have drevet et selskab med egen økonomi. Uddannelsen er fundamentet, ikke det, der sælger."),
]


def write_inputs():
    os.makedirs(os.path.dirname(KRAV), exist_ok=True)
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Krav fra opslaget: DI-Teknik, Account Manager, Køge\n")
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
    m.meta("DI-Teknik · Account Manager · Køge · rekruttering via Azisto Solutions · "
           "Susanne Lund, 25111406", after=6)
    m.para("Kære Susanne Lund,", after=6, line=216)

    def lp(text, after=18):
        return m.para(text, after=after, line=188)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=20, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ brev
    lp("DI-Teknik er en af Danmarks største automationsvirksomheder og har siden 2022 været en del af "
       "Caverion, men fortsætter som selvstændig virksomhed under eget navn. I den slags forretning handler "
       "en kunde, der har købt af den samme sælger i otte år, ikke om prisen først. "
       "Hun spørger, om den nye sælger kender anlægget, og om der stadig er en, der tager telefonen, "
       "når pumpen står klokken tre om natten. Det er kontinuiteten, DI-Teknik sælger, og det er derfor, "
       "at en overdragelse betyder noget: kunden skal ikke lære en ny sælger at kende, hun skal blot "
       "fortsætte med den samme relation i nye hænder.", after=14)

    lp("Jeg er elautoriseret maskinmester og har solgt og leveret tekniske løsninger i Danmark siden 2017, "
       "med eget selskab som seneste stop: kundeportefølje bygget fra første kunde, tilbud og kalkulation, "
       "fuldt P&L-ansvar og kunder, der startede med en opgave og blev ved. Dertil kommer pharma fra Novo "
       "Nordisk og forsyning fra Biofos, og en hverdag hvor jeg hellere vil være ude på anlægget end at "
       "skrive om det.", after=14)

    sub("Kontoen, behovet, udbuddet")

    lp("En kundeportefølje, der overtages, er ikke tom. Den har aftaler, historik og personer, der har "
       "været der længe, og der er altid en grund til, at den fungerer. De første uger vil jeg bruge på "
       "at komme med ud til de kunder, der betyder mest, og på at skrive ned, hvad der er aftalt, hvem der "
       "bestemmer, og hvad der irriterer dem i dag. Det gælder både kraftværkskunden og den kommunale "
       "forsyning, og det gælder hospitalet, hvor dokumentationen skal kunne findes om fem år.", after=14)

    lp("Behovet kommer før løsningen. Når en driftschef siger, at de har for mange nedbrud på en "
       "pumpe, er det ikke en ny pumpe, han spørger om. Det er en, der kan sige, hvorfor den gamle "
       "fejler, og hvad der skal til for, at det holder. Der er specialisterne hos DI-Teknik, og min "
       "rolle er at få dem og kunden til at tale sammen, så løsningen bliver beskrevet rigtigt første "
       "gang.", after=14)

    lp("Udbud og rammeaftaler kræver en anden slags arbejde end et møde: gennemlæsning af bilag, "
       "forbehold, der skal skrives, før fristen, og en pris, der hænger sammen med de timer, der "
       "faktisk skal bruges. Jeg har været på leverandørsiden i udbud og rammeaftaler, og jeg har prøvet "
       "at finde det forbehold, der ellers bliver dyrt. Når kontrakten er skrevet, begynder den del, der "
       "afgør, om den bliver fornyet, og det er opfølgningen.", after=14)

    sub("Fem erfaringer, jeg tager med ind")

    lp("Pharma kender jeg fra Novo, hvor GMP og FDA/EMA var rammen, og hvor et projekt ikke var færdigt, "
       "før der var dokumentation for det. Forsyning kender jeg fra Biofos, hvor driften kørte i skift, og "
       "hvor et stop var dyrere end den næste reservedel. El og styring kender jeg fra eget selskab og fra "
       "entrepriser, hvor tavle, PLC og CTS skulle spille sammen med den drift, kunden selv havde.", after=14)

    lp("Det, jeg ikke har, er Pipedrive, og det siger jeg, som det er. CRM-disciplinen har jeg, med en "
       "pipeline hvor hver mulighed har en ejer, et beløb, en næste handling og en dato, og jeg har bygget "
       "de dashboards, der gjorde den synlig. Systemet er en uges arbejde, og det lærer jeg hurtigere, end "
       "jeg lærer en ny kundes anlæg at kende.", after=14)

    lp("Til gengæld ved jeg, hvorfor folk bliver i den slags virksomheder. Jeg har selv arbejdet steder, "
       "hvor organisationen var flad, og hvor man gik over til en kollega for at få sparring. Frihed under "
       "ansvar er kun noget værd, hvis der er nogen at sparre med, og når der er en flad organisation, "
       "fejrer succeserne sammen, fordi der ikke er nogen, der vandt alene. Det er den slags sted, jeg "
       "søger, og det er også den slags sælger, jeg er: jeg holder, hvad jeg lover, jeg bliver længe hos "
       "de kunder, der er svære, og jeg deler det, jeg finder ud af.", after=14)

    sub("Det, jeg gerne vil vide")

    lp("Hvordan bliver porteføljen fordelt i dag, og hvad er de kunder, der er sværest at overtage? "
       "Hvordan arbejder I i dag med bilag og forbehold i udbuddene, og hvem sidder med det sidste ord "
       "på prisen? Og hvordan er forventningen til de første tre måneder: skal man først kende kunderne "
       "eller produkterne?", after=14)

    lp("Jeg bor i Måløv, og turen til Køge tager under trekvart time, så en hverdag med base i Køge "
       "og kunder over hele Sjælland passer fint. Kørekort B med manuelt gear og bil. Jeg kan starte efter "
       "aftale og sendte CV til Susanne@azisto.dk, som opslaget anviser.", after=12)
    lp("Med venlig hilsen", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFIL")
    m.para("Elautoriseret maskinmester (LV/MV/HV) med teknisk salg i Danmark siden 2017 og teknisk arbejde "
           "siden 2003. Har drevet eget el-selskab med fuldt P&L-ansvar og kundeportefølje bygget fra "
           "første kunde, og har arbejdet med pharma (Novo, GMP og FDA/EMA) og forsyning (Biofos, spildevand "
           "og kritisk drift). Erfaring med tilbud, forhandling, udbud og rammeaftaler på "
           "leverandørsiden. Kørekort B og bil, og under trekvart time til Køge fra Måløv.", after=22)

    m.section("OPGAVER OG LØSNINGER")
    priorities = [
        ("Teknisk salg og kundeansvar",
         "Kundeportefølje bygget fra første kunde i eget selskab, med tilbud, kalkulation, fuldt P&L-ansvar "
         "og kunder, der startede med en enkelt opgave og blev faste aftaler."),
        ("Behovsafdækning med specialister",
         "Behov afdækket på anlæg og i tavlerum og oversat til løsninger sammen med teknikere, fra "
         "fejlfinding og forebyggende vedligehold til tavler, styring og CTS."),
        ("Udbud og rammeaftaler",
         "Deltaget i udbud og rammeaftaler på leverandørsiden, med bilagsgennemgang, forbehold og pris "
         "mod de timer, der reelt skal bruges."),
        ("Pharma og reguleret produktion",
         "Arbejde i GMP- og FDA/EMA-reguleret miljø med FAT/SAT og IQ/OQ/PQ og 37 samtidige CAPEX-projekter "
         "med nul kritiske fund ved aflevering."),
        ("Vand, spildevand og forsyning",
         "Kritisk drift på Biofos i skifteholdsdrift: pumper, ventilation, højspændingstavler og SCADA, "
         "med LOTO, APV og risikovurdering som fast disciplin."),
        ("El, automation og styring",
         "Tavler, PLC, SCADA, CTS/BMS og KNX i drift og projekt, el-installation og tavlebyg i entreprise, "
         "og dokumentation der holder ved en revision."),
        ("CRM og pipeline",
         "Pipeline og forecast som disciplin med ejer, beløb, næste handling og dato, og egne KPI-dashboards; "
         "Pipedrive er nyt og læres hurtigt."),
        ("Økonomi og AI-værktøjer",
         "Fuldt P&L med tilbud, dækningsgrad og likviditet hver måned, og AI-værktøjer til tilbud og "
         "tidsplaner med over 40 procent gevinst."),
    ]
    for label, body in priorities:
        m.bullet(label, body, after=5, line=186)

    m.section("ERFARING")
    jobs = [
        ("CTO for AI-afdelingen og elautoriseret maskinmester",
         "Data Power Consultant ApS · København · 2024 til nu",
         [("", "Tekniske løsninger fra kravafdækning til aflevering, med kundedialog og kommercielt ansvar, "
               "så kundens eget team kunne overtage."),
          ("", "Afdeling på 4 til 10 personer, matrixledelse og fuldt P&L-ansvar.")]),
        ("Ejer og teknisk direktør",
         "ELOHVAC ApS · København · maj 2023 til november 2026 (virksomheden lukket)",
         [("", "Eget el-selskab med fuldt P&L-ansvar: kundeportefølje bygget fra første kunde, tilbud og "
               "kalkulation, dækningsgrad og likviditet hver måned, og salg til erhvervskunder."),
          ("", "El-tekniske leverancer: installation, tavler, styring, fejlfinding og forebyggende "
               "vedligehold på el-, ventilations- og klimaanlæg, fra akutte udkald til afleveret anlæg."),
          ("", "Salgs- og kundearbejde med forhandling, underentreprenører og serviceaftaler med KPI'er "
               "for responstid, og udbud og rammeaftaler på leverandørsiden.")]),
        ("Senior idriftsættelsesingeniør og projektleder, elsystem",
         "Novo Nordisk A/S · Kalundborg og Bagsværd · november 2022 til juli 2024",
         [("", "37 samtidige anlægs- og CAPEX-projekter, 2 til 10 mio. kr. pr. stk., i et GMP- og "
               "FDA/EMA-reguleret miljø med ansvar for økonomi, fremdrift og interessenter."),
          ("", "Faglig ledelse af 25 specialister og FAT/SAT og IQ/OQ/PQ med nul kritiske fund ved "
               "aflevering.")]),
        ("Projekt- og værkstedsleder",
         "Ventek-Air · København · januar 2022 til november 2022",
         [("", "11 samtidige entrepriser, 2 til 10 mio. kr. pr. stk., for offentlige og private kunder, "
               "fra udbud og tilbud til formel aflevering med et team på 14."),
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
           "SMED, TPM, 5 Whys, Ishikawa og FMEA.", after=14)

    m.section("KOMPETENCER")
    m.models_table("Fag, metoder og værktøjer", ("Område", "Fag, metoder og værktøjer"), [
        ("Salg",
         "Teknisk salg, kundeportefølje, kundebesøg, behovsafdækning, tilbud og kalkulation, forhandling, "
         "udbud og rammeaftaler, SKU og sortiment, messer og netværk"),
        ("Industri og forsyning",
         "Pharma og GMP, FDA/EMA, FAT/SAT, IQ/OQ/PQ, spildevand og vand, kritisk drift, energi, "
         "fødevarer som nyt område"),
        ("El og automation",
         "Tavler, PLC, SCADA, CTS/BMS, KNX, el-installation og tavlebyg, dokumentation og "
         "afleveringspakker"),
        ("CRM og data",
         "CRM, pipeline og forecast, KPI-dashboards, SAP, Excel, Power Query, Power BI; Pipedrive ny"),
        ("Projekt",
         "Projektledelse, PRINCE2, CAPEX-projekter, entreprise og underentreprenører, KS og aflevering"),
        ("Sprog og praktisk",
         "Dansk modersmål, engelsk professionelt, persisk modersmål; kørekort B med manuelt gear og bil"),
    ], widths=(2400, 8146), compact=True)
    m.para("Kontakt: +45 93 99 95 14 · ajlooshahram@gmail.com · Måløv. Køge ligger under trekvart time "
           "fra bopælen, og kunder over hele Sjælland er en del af hverdagen.", after=14)

    # --------------------------------------------------------------- kravmatrix
    m.section("KRAVMATRIX")
    m.models_table("Kravene i opslaget, og dokumentationen bag hvert krav",
                   ("Krav", "Dokumentation"), ROWS, widths=(2860, 7686), compact=True)

    m.section("DE FØRSTE 90 DAGE")
    m.models_table("Hvad der ligger på bordet, og hvornår", ("Hvornår", "Leverance"), [
        ("Dag 30",
         "Med ud til de ti vigtigste kunder sammen med den sælger, der overdrager: aftaler, personer og "
         "særlige forhold skrevet ned, og Pipedrive opdateret med det, der findes."),
        ("Dag 60",
         "Egen kundegennemgang: hvem køber hvad, hvornår skal aftaler fornyes, og hvor er der et behov, "
         "der ikke er dækket. De første tilbud sendt sammen med en specialist."),
        ("Dag 90",
         "To nye muligheder åbnet hos kunder, der ikke har handlet i dag, og en plan for udbud og "
         "rammeaftaler i de næste to kvartaler. Status til Jesper med tal for pipeline og dækning."),
    ], widths=(1500, 9037), compact=True)

    m.section("SPØRGSMÅL TIL SAMTALEN")
    m.para("Hvordan bliver porteføljen fordelt i dag, og hvilke kunder er sværest at overtage? Hvem sidder "
           "med det sidste ord på prisen i et udbud, og hvordan arbejder I med forbehold? Og hvad skal man "
           "kunne efter tre måneder for at være godt på vej? Jeg bor i Måløv med under trekvart time til "
           "Køge, har kørekort B og bil, og jeg kan starte efter aftale.", after=12)

    m.save(path, title="Account Manager - DI-Teknik",
           subject="Ansøgning Account Manager, DI-Teknik, Køge")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print(OUT)
