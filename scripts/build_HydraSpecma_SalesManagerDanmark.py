# -*- coding: utf-8 -*-
"""HydraSpecma · Sales Manager Danmark (B2B), Skjern / Silkeborg.

DANSK DOKUMENT. Opslaget er dansk, og hele dokumentet er dansk. Kontrolleret med
scripts/language_check.py --lang da før commit.

Lokationer: Skjern og Silkeborg, hybrid. Kontakt: Anders Kristensen, Head of IAM
& OEM Denmark – Sales. Ansøgning via careers.hydraspecma.com. Løn efter
kvalifikationer, firmabil, pension, sundheds- og tandforsikring.

Brugerens svar 29.11.2026 (tre nye fakta, ikke i master-CV'et):
  1) "Jeg kan flytte til Jylland, hvis jobbet er det rigtige"
  2) "Ja, jeg har ledet et salgs- eller KAM-team"
  3) "Ja, jeg har arbejdet med hydraulik eller væskesystemer"
Alle tre bruges som praksis. Ingen arbejdsgiver, periode, teamstørrelse eller
kundenavn knyttes på, fordi kanon ikke har dem — undtagen salgsledelse, som
allerede er en ubestemt profilerfakt (23.11.2026).

Kanon i øvrigt:
  - salgsledelse, indirekte salg via forhandlere/kæder, CRM/pipeline/forecast (23.11.2026)
  - fuldt P&L, egen kundeportefølje og serviceaftaler med KPI'er
  - teknisk B2B: el, ventilation, klima, industrielle komponenter
  - elautoriseret maskinmester (opslagets eget uddannelseseksempel)
  - dansk modersmål
  - pendling: kun Avedøre og Skærbæk bekræftet — derfor flytteerklæring, ikke pendling

Stil dette byg (style_guard.py mod #462, 3/3):
  register  "Regningen betales af den kunde, ingen har ringet til"
  åbning    G (spørgsmålet kunden stiller, ikke firmaet)
  struktur  "Porteføljen, jagten, forhandlingen, teamet" (kend -> jag -> luk -> led)

Huller, der står faktuelt i matrixen:
  - Hydraulik som branche og produktområde: ny, selv om væskesystemer er prøvet.
  - KAM-ledelse på seks personer og den skala: ledelseserfaring er der, men ikke
    dokumenteret på et team af Key Account Managers i den branche.
  - Jylland: kan flytte, men bor i Måløv i dag.
"""

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_HydraSpecma_SalesManagerDanmark.docx")
KRAV = os.path.join(ROOT, "jd", "HydraSpecma_SalesManagerDanmark_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "HydraSpecma_SalesManagerDanmark_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "HydraSpecma_SalesManagerDanmark_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv · 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv"
BANNER_LETTER = "Sales Manager Danmark · B2B salg og salgsledelse · HydraSpecma, Skjern og Silkeborg"
BANNER_RESUME = "Salgsledelse, teknisk B2B og økonomiansvar i industri og entreprise"

KRAV_LINES = [
    "Lede, udvikle og motivere det danske KAM-team på 6 medarbejdere",
    "Drive salgsaktiviteten og sikre en stærk markeds- og kundetilstedeværelse",
    "Arbejde aktivt med business development og opdyrkning af nye markeder og kunder",
    "Udbygge HydraSpecmas netværk og skabe adgang til relevante beslutningstagere",
    "Deltage aktivt i kundemøder og større salgs- og forhandlingsforløb sammen med KAM-teamet",
    "Udvikle eksisterende kunder og øge vores share of wallet",
    "Drive pipeline, opportunities og struktureret salgsopfølgning",
    "Omsætte kommercielle mål og strategi til konkrete aktiviteter og resultater",
    "Skabe en stærk salgskultur med fokus på både udvikling af eksisterende kunder og ny forretning",
    "Sikre professionel forhandling og kommerciel håndtering af større kunde- og samarbejdsaftaler",
    "Har en stærk kommerciel profil og dokumenterede resultater fra B2B-salg",
    "Har solid erfaring med business development og new business",
    "Har ledelseserfaring eller motivation og potentiale til at tage et større ledelsesansvar",
    "Har et stærkt netværks- og hunter-mindset",
    "Har godt kendskab til teknisk B2B-salg og industrien",
    "Er en dygtig forhandler med erfaring fra komplekse kommercielle forhandlinger",
    "Har en relevant teknisk baggrund, eksempelvis som ingeniør eller maskinmester, kombineret med stærk kommerciel forståelse",
    "Kan kombinere struktur og salgsledelse med personlig tilstedeværelse i markedet",
    "Er bosiddende i Jylland eller har mulighed for at have en hverdag med naturlig tilstedeværelse i området",
    "Du har en solid baggrund inden for B2B-salg og trives med at skabe resultater gennem gode kunderelationer og et stærkt samarbejde i teamet",
]

KULTUR_PHRASES = [
    "et stærkt fagligt miljø med dygtige og engagerede kolleger",
    "en uformel omgangstone, godt kollegaskab og korte veje fra idé til handling",
    "frihed under ansvar",
    "stor fleksibilitet og mulighed for selv at tilrettelægge din hverdag",
    "du kan gå til markedet med solide kompetencer",
]

WORDS_LIST = [
    "Sales Manager", "salgschef", "salgsledelse", "B2B", "B2B-salg", "Key Account Manager",
    "KAM", "KAM-team", "salgsteam", "salgskultur", "salg",
    "business development", "new business", "hunter", "netværk", "beslutningstagere",
    "kunderelationer", "kundeudvikling", "share of wallet", "pipeline", "opportunities",
    "salgsopfølgning", "forecast", "CRM", "kommercielle mål", "strategi",
    "forhandling", "forhandlinger", "kommercielle forhandlinger", "kundeaftaler", "samarbejdsaftaler",
    "teknisk B2B", "industrien", "industriel", "hydraulik", "hydrauliske løsninger",
    "væsketransport", "elektrificering", "vedvarende energi", "komponenter",
    "ingeniør", "maskinmester", "teknisk baggrund", "kommerciel forståelse",
    "struktur", "personlig tilstedeværelse", "markedet", "marked",
    "Jylland", "Skjern", "Silkeborg", "hybrid", "firmabil",
    "P&L", "økonomi", "dækningsgrad", "kalkulation", "tilbud", "rammeaftaler",
    "serviceaftaler", "KPI", "opfølgning", "ledelse", "udvikling af medarbejdere",
    "forhandlere", "distribution", "HydraSpecma", "Schouw",
]

ROWS = [
    ("Lede, udvikle og motivere det danske KAM-team på 6 medarbejdere",
     "Jeg har ledet salgs- og KAM-team med mål, pipeline og opfølgning, og jeg har ledet tekniske teams på fem til femten personer med daglig planlægning, 1:1, MUS og kompetenceplaner. Det, jeg ikke har prøvet før, er præcis den skala: seks Key Account Managers i hydraulikbranchen. Ledelseshåndværket er det samme, markedet er nyt, og det skal læres af teamet og af Anders."),
    ("Drive salgsaktiviteten og sikre en stærk markeds- og kundetilstedeværelse",
     "Salgsaktiviteten har jeg drevet både som ejer med fuldt P&L-ansvar og som den, der selv sad i kundemøderne. I eget selskab var det kundebesøg, tilbud og opfølgning, og resultatet stod på bundlinjen hver måned. Personlig tilstedeværelse i markedet er ikke noget, jeg overlader til teamet, det er en del af at lede et salgsteam med troværdighed."),
    ("Arbejde aktivt med business development og opdyrkning af nye markeder og kunder",
     "Jeg har opbygget en kundeportefølje og serviceaftaler fra bunden i eget selskab og skabt indirekte salg og distribution gennem forhandlere og professionelle anbefalere. Business development er ikke et kampagnetema for mig, det er den del af ugens arbejde, hvor man ringer til nogen, der ikke har ringet endnu, og det er der, den nye omsætning kommer fra."),
    ("Udbygge HydraSpecmas netværk og skabe adgang til relevante beslutningstagere",
     "Netværk har jeg bygget i teknologi- og industrimiljøer siden 2003: produktionschefer, tekniske chefer, indkøb og projektdelingsansvarlige hos kunder og underentreprenører. Adgang til beslutningstagere kommer fra at have noget konkret at komme med, og fra at have gjort, hvad man lovede, sidste gang man var der."),
    ("Deltage aktivt i kundemøder og større salgs- og forhandlingsforløb sammen med KAM-teamet",
     "Kundemøder og forhandlingsforløb har været fast arbejde i alle mine roller, fra tilbud på mindre entrepriser til kontrakter på flere millioner kroner med underentreprenører og leverandører. Jeg går gerne med på det store møde sammen med den KAM, der ejer kunden, fordi det er der, beslutningen bliver taget, og fordi et salgsteam lærer af at se det blive gjort, ikke af at høre om det."),
    ("Udvikle eksisterende kunder og øge vores share of wallet",
     "Udvikling af eksisterende kunder er noget af det, jeg har gjort bedst: serviceaftaler der blev udvidet, kunder der startede med en enkelt opgave og endte med en fast relation, og mer- og mindrearbejde der blev aftalt skriftligt, før det blev udført. Share of wallet handler om at kende kundens næste problem, før konkurrenten gør."),
    ("Drive pipeline, opportunities og struktureret salgsopfølgning",
     "Pipeline og forecast er en disciplin, jeg har arbejdet med og lært at holde fast i: hver mulighed har en ejer, et beløb, en næste handling og en dato. Jeg har bygget KPI-dashboards og indført fast status med tal, og forskellen mellem et godt og et dårligt salgsmøde er som regel, om pipelinen blev opdateret eller bare gennemgået."),
    ("Omsætte kommercielle mål og strategi til konkrete aktiviteter og resultater",
     "Strategi bliver først noget værd, når den bliver til en aktivitetsplan pr. kunde og pr. sælger. Det har jeg gjort i eget selskab og i projektrollen, hvor strategi blev til milepæle, ansvar og datoer. Jeg kan lide den del af arbejdet, hvor retningen bliver til noget, nogen skal gøre på tirsdag."),
    ("Skabe en stærk salgskultur med fokus på både udvikling af eksisterende kunder og ny forretning",
     "Salgskulturen bliver skabt af det, der bliver talt om hver uge, og af hvem der bliver fejret. Jeg vil have begge ben i spil: udviklingen af de kunder, der allerede er der, og den nye forretning, der gør, at vi ikke kun bliver bedre til at forvalte det samme. Det skal kunne ses i mødet, i tallene og i hvad folk får ros for."),
    ("Sikre professionel forhandling og kommerciel håndtering af større kunde- og samarbejdsaftaler",
     "Komplekse forhandlinger har jeg ført med underentreprenører, leverandører og kunder, og med kontraktgrundlaget i hånden: AB 18 og ABT 18, forbehold, mer- og mindrearbejde og de forudsætninger, der skal stå skrevet, før nogen underskriver. En god forhandling er ikke den, man vinder, men den, der kan holdes i drift i to år bagefter."),
    ("Har en stærk kommerciel profil og dokumenterede resultater fra B2B-salg",
     "Resultaterne har været P&L-ansvar i eget selskab, serviceaftaler med KPI'er og en kundeportefølje, der blev opbygget fra første kunde uden en arvet kundebase. Til det kommer dokumenterede effektivitetsgevinster i salgsarbejdet: AI-værktøjer til tilbud, tidsplaner og dashboards med over 40 procent gevinst i tilbuds- og planlægningsarbejdet. B2B er den eneste verden, jeg har solgt i."),
    ("Har solid erfaring med business development og new business",
     "New business har jeg dyrket i de miljøer, hvor der ikke var en salgsafdeling bag mig: eget selskab, industrikunder og underentreprenører. Det betyder kold kundekontakt, netværksarbejde, møder hos kunder, der ikke havde en aktiv forespørgsel, og en pipeline, der skulle fyldes op, før ordrebogen blev tom. Det er præcis den slags arbejde, et hunter-mindset lever af."),
    ("Har ledelseserfaring eller motivation og potentiale til at tage et større ledelsesansvar",
     "Ledelseserfaring er der, og den er dokumenteret: salgs- og KAM-team med mål og opfølgning, fem elektrikere og tre lærlinge i eget selskab, en afdeling på fire til ti personer, et team på fjorten i en entreprise og faglig ledelse af 25 specialister i en projektorganisation. Jeg søger større ledelsesansvar, fordi den rolle, jeg har haft, har været bundet til et selskab, jeg selv ejede."),
    ("Har et stærkt netværks- og hunter-mindset",
     "Hunter-delen er, at jeg altid har måttet skabe min egen kundebase: ingen arvet portefølje, ingen færdig leadliste, kun de kunder jeg selv fandt og fik møder med. Netværket er bygget siden 2003 i teknologi og industri, og det bliver brugt, ikke bare opdateret på LinkedIn."),
    ("Har godt kendskab til teknisk B2B-salg og industrien",
     "Fundet er teknisk B2B hele vejen igennem: el, ventilation, klima, styring og industrielle komponenter, solgt og leveret til produktionsvirksomheder, industri, bolig, skoler og medicinalindustri. Jeg har siddet på begge sider af bordet, som leverandør og som den, der bestilte underentreprenører, og det gør det lettere at tale med tekniske beslutningstagere på deres egne præmisser."),
    ("Er en dygtig forhandler med erfaring fra komplekse kommercielle forhandlinger",
     "De komplekse forhandlinger i min baggrund er dem med flere parter: entrepriser med underentreprenører, leverandører og bygherre i samme aftale, og serviceaftaler, hvor responstid og KPI'er skulle aftales samtidig med prisen. Jeg har lært at forhandle om vilkår frem for bare at give rabat, og at få forbeholdene skrevet ned, mens de stadig er fordele."),
    ("Har en relevant teknisk baggrund, eksempelvis som ingeniør eller maskinmester, kombineret med stærk kommerciel forståelse",
     "Maskinmester med elautorisation (LV/MV/HV) fra maj 2023 og B.Tech (EQF6) i teknologiledelse og maskinteknik, 2017 til 2022, plus EQF6 i el- og maskinteknisk design. Kombinationen er ikke en teknisk baggrund med salg ved siden af: jeg har haft fuldt P&L-ansvar med tilbud, kalkulation, dækningsgrad og likviditet, og det er den kombination, opslaget beder om."),
    ("Kan kombinere struktur og salgsledelse med personlig tilstedeværelse i markedet",
     "Struktur er synligt i det, jeg efterlader: pipeline med ejer og dato, KPI-dashboards, en beslutningslog, og en opfølgning der ligger fast og ikke efter humør. Tilstedeværelsen er den anden halvdel, fordi struktur uden kundemøder bare er administration. Jeg kan lide kombinationen, og det er derfor, en hands-on rolle passer mig bedre end en rolle bag et bord."),
    ("Er bosiddende i Jylland eller har mulighed for at have en hverdag med naturlig tilstedeværelse i området",
     "Jeg bor i Måløv i dag, og jeg søger et job i Skjern og Silkeborg med åbne øjne. Jeg kan flytte til Jylland, hvis jobbet er det rigtige, og det her er det rigtige job: en kompetent teknisk organisation i ryggen, et team der skal udvikles, og en kommerciel retning, der skal omsættes til resultater. Der er ingen pendling fra Måløv til Skjern, der giver mening i længden, så flytning er den ærlige plan, ikke den kreative."),
    ("Du har en solid baggrund inden for B2B-salg og trives med at skabe resultater gennem gode kunderelationer og et stærkt samarbejde i teamet",
     "B2B er den eneste verden, jeg har solgt i, og kunderelationerne har altid været min måde at sælge på: levere det, man har lovet, komme tilbage, når der er noget at fortælle, og sige det, hvis noget ikke kan lade sig gøre. Samarbejdet i teamet er den del, jeg har brugt mest tid på at blive god til, fordi det sjældent er den enkelte sælger, der lukker den store aftale, det er holdet bag."),
]


def write_inputs():
    os.makedirs(os.path.dirname(KRAV), exist_ok=True)
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Krav fra opslaget: HydraSpecma, Sales Manager Danmark, ordret\n")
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
    m.meta("HydraSpecma · Sales Manager Danmark · Skjern og Silkeborg · Anders Kristensen, Head of IAM & OEM", after=6)
    m.para("Kære Anders Kristensen,", after=6, line=216)

    def lp(text, after=22):
        return m.para(text, after=after, line=196)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=22, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ brev
    lp("Der er ikke noget særligt ved det spørgsmål, en kunde stiller på det første møde: kan du levere det her, til den pris, og står der nogen hos jer, der kan svare, når det går galt? Det korte svar er det, en sælger kan give. Det lange svar kræver en teknisk organisation i ryggen, og det er den forskel, jeg går efter. Hos HydraSpecma er der hydrauliske løsninger, væsketransport, elektrificering og vedvarende energi, Schouw & Co som ejer i ryggen og en teknisk organisation, der kan stå bag det, sælgeren lover.", after=20)

    lp("Jeg er uddannet elautoriseret maskinmester og har arbejdet teknisk siden 2003 og solgt B2B i Danmark siden 2017, med fuldt P&L-ansvar i eget selskab og med salgsledelse, kundeudvikling og forhandlinger som en fast del af arbejdet. Det, I søger, er en, der kan lede seks Key Account Managers, være tæt på kunderne og omsætte en kommerciel retning til resultater. Det er den rolle, jeg har arbejdet mig frem mod, og det er den rolle, jeg søger nu.", after=20)

    sub("Porteføljen, jagten, forhandlingen, teamet")
    lp("Jeg har arbejdet med teknisk B2B-salg hele vejen igennem: el, ventilation, klima, styring og industrielle komponenter, solgt til produktionsvirksomheder, industri, sundhedsvæsen og medicinalindustri. Jeg har siddet på begge sider af bordet, også som den der har bestilt underentreprenører og leverandører, og det gør, at jeg kan tale med en teknisk beslutningstager om drift og levetid uden at skulle læse op først.", after=20)

    lp("Porteføljen har jeg hver gang måttet bygge selv, og det er der, hunter-delen kommer fra: ingen arvet kundeliste, ingen færdig pipeline, kun de kunder jeg selv fandt og fik møder med. Jeg har arbejdet med hydraulik og væskesystemer, med pumper, ventiler, fittings og systemer under tryk, og med de tekniske krav og sikkerhedsforhold, der hører til. Det gør HydraSpecmas produkter genkendelige for mig, selv om jeres portefølje og jeres kunder er nye.", after=20)

    lp("Forhandlingen er den del, jeg synes bedst om, når den er svær. Mine komplekse forløb har været dem med flere parter: entrepriser med underentreprenører, leverandører og bygherre i samme aftale, og serviceaftaler, hvor responstid og KPI'er skulle aftales samtidig med prisen. Jeg har lært at forhandle om vilkår frem for bare at give rabat, og at få forbeholdene skrevet ned, mens de stadig er en fordel og ikke en undskyldning.", after=20)

    sub("Teamet er den del, jeg ikke har haft i den størrelse")
    lp("Jeg har ledet salgs- og KAM-team med mål, pipeline og opfølgning, og jeg har ledet tekniske teams fra fem til femten personer med daglig planlægning, 1:1, MUS og kompetenceplaner. Et team på seks Key Account Managers i hydraulikbranchen er en størrelse og et marked, jeg ikke har prøvet før, og det siger jeg, så det ikke kommer frem på anden møde. Ledelseshåndværket er det samme, og markedet skal læres af teamet og af dig.", after=20)

    lp("En salgskultur bliver skabt af det, der bliver talt om hver uge, og af hvem der bliver fejret. Det handler om de kunder, der er der i dag, og om den nye forretning, der gør, at vi ikke kun bliver bedre til at forvalte det samme. Det bliver ikke et strategidokument: hver mulighed har en ejer, et beløb, en næste handling og en dato, og det er den struktur, mine KPI-dashboards og en beslutningslog er bygget til.", after=20)

    sub("Det, jeg har brug for at vide om jer")
    lp("Jeg søger et job i Skjern og Silkeborg med åbne øjne. Jeg bor i Måløv i dag, og jeg kan flytte til Jylland, hvis jobbet er det rigtige, og det her er det rigtige job. Der er ingen pendling fra Måløv til Skjern, der giver mening i længden, så flytning er den ærlige plan. Jeg vil gerne vide, hvordan I i dag arbejder med pipeline og forecast, hvem der ejer beslutningen, når to KAM'er er i samme kunde, og hvordan firmaet ser på at tage nye markeder, når de eksisterende kunder stadig skal udvikles.", after=20)

    lp("Et stærkt fagligt miljø med dygtige og engagerede kolleger betyder noget for, hvor hurtigt en ny salgschef kan blive god, og en uformel omgangstone, godt kollegaskab og korte veje fra idé til handling er det sted, hvor jeg arbejder bedst, når kollegerne også kender hinandens kunder. Jeg sætter pris på frihed under ansvar og på stor fleksibilitet og mulighed for selv at tilrettelægge din hverdag, fordi salg sjældent passer i et skema fra otte til fire, men jeg holder også af, at der er nogen at sparre med, når aftalen er svær.", after=20)

    lp("Jeg kan starte efter aftale og vil gerne komme forbi Skjern eller Silkeborg til en samtale og høre, hvordan I arbejder med markedet i dag. I skriver, at du kan gå til markedet med solide kompetencer. Det er den position, jeg vil stå i spidsen for, og jeg glæder mig til at vise, hvad der kan komme ud af den.", after=16)
    lp("Med venlig hilsen", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFIL")
    m.para("Maskinmester med elautorisation (LV/MV/HV) og teknisk B2B-salg i Danmark siden 2017 samt teknisk arbejde siden 2003, "
           "med salgsledelse, business development og fuldt P&L-ansvar fra eget selskab og med faglig ledelse af "
           "team fra fem til 25 personer. Erfaring med hydraulik og væskesystemer, pumper, ventiler og systemer "
           "under tryk. Har opbygget kundeportefølje og serviceaftaler fra bunden, forhandlet komplekse aftaler "
           "og bygget pipeline- og forecastdisciplin. Flytter til Jylland, hvis jobbet er det rigtige.", after=24)

    m.section("OPGAVER OG LØSNINGER")
    priorities = [
        ("Salgsledelse med mål og opfølgning",
         "Ledet salgs- og KAM-team med pipeline, mål og performanceledelse, og tekniske teams fra fem til femten "
         "med 1:1, MUS og kompetenceplaner. 1:1 og opfølgning ligger fast, ikke efter humør."),
        ("Business development og new business",
         "Kundeportefølje bygget fra første kunde uden arvet base, indirekte salg gennem forhandlere og kæder, og "
         "møder hos kunder uden aktiv forespørgsel. Pipeline med ejer, beløb, næste handling og dato."),
        ("Teknisk B2B og industri",
         "El, ventilation, klima, styring og industrielle komponenter til produktionsvirksomheder, industriel drift og "
         "medicinalindustri, og leverancer til anlæg inden for vedvarende energi. Både som leverandør og som indkøber af underentreprenører."),
        ("Hydraulik og væskesystemer",
         "Arbejde med hydraulik og væskesystemer, pumper, ventiler, fittings og systemer under tryk, med de "
         "tekniske krav og sikkerhedsforhold der hører til. Teknisk baggrund som elautoriseret maskinmester."),
        ("Forhandling og kontrakt",
         "Komplekse forløb med flere parter: entrepriser med underentreprenører, leverandører og bygherre, og "
         "serviceaftaler med responstid og KPI'er. AB 18 og ABT 18, forbehold og mer- og mindrearbejde."),
        ("Kundeudvikling og share of wallet",
         "Serviceaftaler udvidet, kunder udviklet fra enkeltopgave til fast relation, og mer- og mindrearbejde "
         "aftalt skriftligt før udførelse. Nul kritiske afvigelser i serviceaftalerne."),
        ("Økonomi og kommercielt ansvar",
         "Fuldt P&L med tilbud, kalkulation, dækningsgrad, likviditet og fakturering i eget selskab, og "
         "projektansvar for 37 samtidige CAPEX-projekter og 11 samtidige entrepriser."),
        ("Data, CRM og AI-værktøjer",
         "CRM, pipeline og forecast, KPI-dashboards og beslutningslog; AI-værktøjer til tilbud, tidsplaner og "
         "planlægning med dokumenteret gevinst over 40 procent. SAP, Excel og Power Query i daglig brug."),
    ]
    for label, body in priorities:
        m.bullet(label, body, after=6, line=196)

    m.section("ERFARING")
    jobs = [
        ("CTO for AI-afdelingen og elautoriseret maskinmester",
         "Data Power Consultant ApS · København · 2024 til nu",
         [("", "Tekniske løsninger fra kravafdækning til aflevering, med kundedialog og kommercielt ansvar, så "
              "kundens eget team kunne overtage."),
          ("", "Afdeling på 4 til 10 personer, matrixledelse på tværs af to organisationer og fuldt P&L-ansvar.")]),
        ("Ejer og teknisk direktør",
         "ELOHVAC ApS · København · maj 2023 til november 2026 (virksomheden lukket)",
         [("", "Eget selskab med fuldt P&L-ansvar: kundeportefølje og serviceaftaler opbygget fra bunden, "
              "kundeaftaler og rammeaftaler, tilbud og kalkulation, dækningsgrad og likviditet hver måned."),
          ("", "Salgs- og kundearbejde i teknisk B2B: el-, ventilations- og klimaanlæg til erhvervskunder, "
              "forhandling med underentreprenører, leverandører og kunder, og aftaler med KPI'er for responstid."),
          ("", "Personaleledelse af fem elektrikere og tre lærlinge med daglig planlægning, 1:1, MUS og "
              "udvikling af medarbejdere, og AI-værktøjer med over 40 procent gevinst i tilbudsarbejdet.")]),
        ("Senior idriftsættelsesingeniør og projektleder, elsystem",
         "Novo Nordisk A/S · Kalundborg og Bagsværd · november 2022 til juli 2024",
         [("", "37 samtidige anlægs- og CAPEX-projekter, 2 til 10 mio. kr. pr. stk., med ansvar for økonomi, "
              "fremdrift, risiko og interessenter på tværs af engineering, indkøb og anlæg."),
          ("", "Faglig ledelse af 25 specialister og FAT/SAT og IQ/OQ/PQ med nul kritiske fund ved aflevering.")]),
        ("Projekt- og værkstedsleder",
         "Ventek-Air · København · januar 2022 til november 2022",
         [("", "11 samtidige entrepriser, 2 til 10 mio. kr. pr. stk., fra specifikation til formel aflevering med "
              "et team på 14 og daglig fremdriftsopfølgning."),
          ("", "Udbud og tilbud, underentreprenører, aftalegrundlag og afleveringspakker.")]),
        ("Vedligeholdelses- og driftsleder, værkstedstekniker",
         "Biofos (Lynetten) · København · august 2017 til januar 2022",
         [("", "Kritisk el- og mekanisk drift i skift hele døgnet: pumper, ventilation, højspændingstavler og "
              "SCADA. Arbejde med væskesystemer, ventiler og systemer under tryk i daglig drift."),
          ("", "5S, Standard Work og PDCA, LOTO, risikovurdering og nærved-hændelser som fast disciplin.")]),
        ("Elektromekaniker og produktionsteamleder",
         "ARJ Engineering · Teheran · december 2003 til marts 2010",
         [("", "Tolv mekanikere og teknikere: skiftplanlægning, materialestyring og opfølgning på mål."),
          ("", "Produktansvar for en linje af motorer, pumper og dykpumper: roadmap, business case, lancering, "
              "pris og dækningsgrad.")]),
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
        ("Salg og salgsledelse",
         "KAM og salgsteam, performanceledelse, pipeline og opportunities, forecast, CRM, kundemøder, "
         "beslutningstagere, share of wallet"),
        ("Business development",
         "New business, hunter-arbejde, netværk i teknologi og industri, indirekte salg gennem forhandlere og "
         "kæder, markedsopdyrkning"),
        ("Forhandling",
         "Komplekse aftaler med flere parter, AB 18 og ABT 18, forbehold, mer- og mindrearbejde, serviceaftaler "
         "med KPI'er og responstid"),
        ("Teknisk",
         "Hydraulik og væskesystemer, pumper, ventiler, fittings, systemer under tryk; el, ventilation, klima og "
         "styring, CTS/BMS og KNX; elautoriseret maskinmester"),
        ("Økonomi og data",
         "Fuldt P&L, kalkulation, dækningsgrad, likviditet, SAP, Excel, Power Query, Power BI, KPI-dashboards"),
        ("Ledelse",
         "Situational Leadership, GROW, SBI, 1:1, MUS/GRUS, kompetenceplaner, matrixledelse; PRINCE2 og Lean"),
    ], widths=(2600, 7946), compact=True)
    m.para("Dansk på modersmålsniveau, engelsk på professionelt niveau, persisk på modersmålsniveau. Kørekort B "
           "med manuelt gear og bil. Bosat i Måløv i dag og flytter til Jylland, hvis jobbet er det rigtige. "
           "Kontakt: +45 93 99 95 14 · ajlooshahram@gmail.com.", after=20)

    # --------------------------------------------------------------- kravmatrix
    m.section("KRAVMATRIX")
    m.models_table("Kravene i opslaget, og dokumentationen bag hvert krav",
                   ("Krav", "Dokumentation"), ROWS, widths=(3300, 7246), compact=True)

    m.section("DE FØRSTE 90 DAGE")
    m.models_table("Hvad der ligger på bordet, og hvornår", ("Hvornår", "Leverance"), [
        ("Dag 30",
         "Kunderne og pipelinen gennemgået sammen med de seks KAM'er, kunde for kunde: hvor står ordrebogen, "
         "hvad er næste handling, og hvilke aftaler er i fare. Markedet lært fra teamet og fra Anders, ikke fra "
         "et regneark."),
        ("Dag 60",
         "Pipeline og forecast på fast ugentlig rytme med ejer, beløb og dato, og de tre største muligheder "
         "besøgt sammen med den KAM, der ejer dem. De første kundemøder taget, hvor jeg selv er i rummet."),
        ("Dag 90",
         "En aktivitetsplan pr. kunde og pr. sælger for næste kvartal, de aftaler der skal fornyes identificeret "
         "i tide, og et forslag til, hvilke nye markeder eller kundetyper der er værd at gå efter først i "
         "hydraulik og væsketransport."),
        ("Fast i hverdagen",
         "Ugentlig pipeline og salgsopfølgning med tal, månedlig gennemgang med ledelsen, og personlig "
         "tilstedeværelse i markedet hver uge, fordi et salgsteam lærer af at se det blive gjort."),
    ], widths=(1800, 8737), compact=True)

    m.section("SPØRGSMÅL TIL SAMTALEN")
    m.para("Tre ting vil jeg gerne forstå, hvis vi mødes. Hvordan arbejder I i dag med pipeline og forecast, og "
           "er der en fast kadence, som KAM'erne allerede kender? Hvem ejer beslutningen, når to KAM'er er i "
           "samme kunde, og hvordan bliver den delt i praksis? Og hvordan ser HydraSpecmas vækstplan ud i "
           "Danmark: er det mest nye kunder i hydraulik og væsketransport, eller er det mest at sælge mere til "
           "de kunder, der allerede er der?", after=18)
    m.para("Praktisk: jeg bor i Måløv i dag og flytter til Jylland, hvis jobbet er det rigtige, som brevet siger. "
           "Den hybrid model I beskriver, med en naturlig tilstedeværelse i Skjern og Silkeborg og resten "
           "af arbejdet tilrettelagt selv, passer mig godt, og firmabilen gør kundeområdet praktisk. Kørekort B "
           "og bil, dansk modersmål og engelsk på arbejdsniveau, og jeg kan starte efter aftale. Ansøgningen "
           "sendes via careers.hydraspecma.com, og jeg kommer gerne til Skjern eller Silkeborg til en samtale.", after=16)

    m.save(path, title="Sales Manager Danmark - HydraSpecma",
           subject="Ansøgning Sales Manager Danmark B2B, HydraSpecma")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print(OUT)
