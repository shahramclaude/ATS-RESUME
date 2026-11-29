# -*- coding: utf-8 -*-
"""ABB · Associate Project Manager, Medium Voltage Products (JR00053272), Middelfart.

Dansk eller engelsk? Opslaget er engelsk, men rollen er dansk marked og brugeren søger
et dansk ABB-dokument i samme serie (Produktchef v2). Valgt: dansk, som de to andre
ABB-ansøgninger i denne serie. Kan byttes til engelsk på ét ord, hvis brugeren vil.

Frist 10.12.2026. Kontakt: Product Marketing Director Morten Hellesøe, +45 40 27 83 87.

SAMME-FIRMA (tredje ABB-ansøgning i serien): intet genbruges fra Produktchef v2 (#458)
eller Project Manager Automation Service (07.11.2026). Ny åbning, nyt register, ny struktur.

Stil dette byg (style_guard.py mod #458, 3/3):
  register  "Små projekter falder på detaljerne"
  åbning    DI (mandagens opgave bliver først et projekt, når nogen holder øje med datoen)
  struktur  "Mandag, milepæl, månedsslut" (uge → milepæl → økonomi → luk)

Brugerbekræftelser hentet fra kanon (ingen nye spørgsmål, alt står allerede):
  MV/HV: kabler, transformere, koblingsanlæg, beskyttelsesrelæer, RTU/SCADA (DIS/CREADIS 04.11.2026)
  MV/HV-stationer: design af hele eller dele (samme kilde), generelt beskrevet
  Projektledelse og entreprisestyring: mindst tre år (04.11.2026)

Skrevet som gap: MV-produkter som produktkategori hos ABB, Middelfart-basen (ingen
bekræftelse af flytning til Fyn i kanon - kun Skærbæk-pendling og Fredericia-ansøgningen).
"""

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_ABB_AssociateProjectManager_MediumVoltage.docx")
KRAV = os.path.join(ROOT, "jd", "ABB_AssociateProjectManager_MediumVoltage_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "ABB_AssociateProjectManager_MediumVoltage_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "ABB_AssociateProjectManager_MediumVoltage_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv"
BANNER_LETTER = "Associate Project Manager, Medium Voltage Products · ABB, Middelfart"
BANNER_RESUME = "Projektledelse, mellemspænding og kommercielt ansvar i dansk el-branche"

KRAV_LINES = [
    "A relevant technical or commercial education combined with an interest in project management and project execution.",
    "Some experience with project management, project coordination or similar work. We also welcome candidates who are still building their project management experience.",
    "Ability to plan and coordinate activities and follow them through together with colleagues, customers and suppliers.",
    "An understanding of basic project economics, schedules and risk management, or an interest in developing these skills.",
    "Comfortable communicating with different stakeholders and keeping relevant people informed when priorities, deadlines or project conditions change.",
    "Comfortable working in English.",
    "Plan, coordinate and follow up on projects, ensuring activities and milestones progress according to the agreed scope and schedule.",
    "Act as a key contact for customers and coordinate across internal teams, suppliers and other project stakeholders.",
    "Monitor project financials, including costs, invoicing, cash flow and resource utilization.",
    "Identify and follow up on project risks, opportunities and changes, escalating when needed and taking corrective action together with the relevant stakeholders.",
    "Coordinate procurement of services, materials and equipment and support dialogue with suppliers throughout project execution.",
    "Maintain project schedules, track progress and promptly address potential delays that could affect on-time delivery.",
    "Ensure required project documentation, contractual obligations, quality requirements and HSE standards are followed.",
    "Support project acceptance and close-out and capture relevant lessons learned for future projects.",
]

KULTUR_PHRASES = [
    "take responsibility for smaller projects from planning through delivery and close-out",
    "keep projects moving according to scope, schedule, quality and financial targets",
    "Collaboration and team spirit are key words for us",
    "we prioritize a good working environment highly",
    "continuously invest in the education and development of you and your colleagues",
    "an organization that emphasizes employee well-being",
    "the possibility of working from home a few days a week",
    "we welcome candidates who are still building their project management experience",
]

WORDS_LIST = [
    "projektledelse", "projektleder", "associate project manager", "projektkoordinering",
    "projekter", "milepæle", "tidsplan", "scope", "leverance", "aflevering",
    "projektøkonomi", "økonomi", "fakturering", "cash flow", "ressourceudnyttelse",
    "risici", "risikostyring", "ændringer", "eskalering", "korrigerende handlinger",
    "indkøb", "leverandører", "underentreprenører", "kontrakt", "kontraktlige forpligtelser",
    "kvalitetskrav", "HSE", "arbejdsmiljø", "dokumentation", "close-out", "lessons learned",
    "kunder", "interessenter", "salg", "engineering", "operations", "mellemspænding",
    "MV", "medium voltage", "koblingsanlæg", "transformere", "beskyttelsesrelæer",
    "RTU", "SCADA", "el-teknisk", "elautoriseret maskinmester", "maskinmester",
    "P&L", "CAPEX", "PRINCE2", "A3", "PDCA", "RACI", "SAP", "engelsk", "dansk",
    "Middelfart", "ABB", "Lean", "FAT/SAT", "IQ/OQ/PQ",
]

ROWS = [
    ("A relevant technical or commercial education combined with an interest in project management and project execution.",
     "B.Tech (EQF6) i teknologiledelse og maskinteknik, 2017 til 2022, plus EQF6 i el- og maskinteknisk design, 2000 til 2003, og elautorisation LV/MV/HV fra Sikkerhedsstyrelsen, maj 2023. Den kommercielle del er ikke et kursus, men otte års ansvar for tilbud, kalkule, prissætning og dækningsgrad. Dokumenteret."),

    ("Some experience with project management, project coordination or similar work. We also welcome candidates who are still building their project management experience.",
     "Projektledelse er ikke noget, jeg er ved at bygge op, det er det, jeg har lavet i over tyve år: 37 samtidige CAPEX-projekter hos Novo Nordisk, 11 samtidige anlægsprojekter hos Ventek-Air, et 14-mands entrepriseteam og et værkstedsteam på tolv. PRINCE2 er certificeret, og metoden er brugt i praksis, ikke bare på papiret. Jeg søger ikke rollen for at lære at lede projekter; jeg søger den for at lede ABB-projekter, hvor kunden, produktet og kravene er nye for mig. Dokumenteret."),

    ("Ability to plan and coordinate activities and follow them through together with colleagues, customers and suppliers.",
     "Planen er kun et dokument, indtil nogen følger den op, og projektkoordinering er navnet på det arbejde. Jeg har kørt ugentlige tavlemøder, daglig fremdrift på 11 parallelle projekter, koordinering af 25 specialister på tværs af engineering, indkøb og anlæg, og underentreprenører med egen tidsplan og eget incitament. Opfølgning betyder et navn, en dato og en konsekvens. Dokumenteret."),

    ("An understanding of basic project economics, schedules and risk management, or an interest in developing these skills.",
     "Projektøkonomi er den del, jeg har haft ansvaret for, ikke den, jeg har kigget på: fuldt P&L, tilbud og kalkule, dækningsgrad, akkord og opmåling, fakturering og cash flow i eget selskab med fem elektrikere og tre lærlinge på lønningslisten, og SAP ERP til økonomi og omkostning på 37 CAPEX-projekter hos Novo Nordisk. Risiko blev håndteret med risikovurdering ved pladsopstart og APV, før arbejdet gik i gang. Dokumenteret."),

    ("Comfortable communicating with different stakeholders and keeping relevant people informed when priorities, deadlines or project conditions change.",
     "Når en dato flytter sig, skal kunden høre det fra mig, før han hører det fra sin egen organisation. Det har betydet ugentlig skriftlig status på 11 og 37 samtidige projekter, beslutningslog med navn og dato, og ændringsregulering skrevet inden arbejdet fortsatte. Interessentkort og RACI er arbejdsredskaber, ikke mødeunderholdning, og mødet med 25 specialister hos Novo Nordisk havde dagsorden og beslutning skrevet ned, før det sluttede. Dokumenteret."),

    ("Comfortable working in English.",
     "Engelsk er arbejdssproget i internationale projekter siden 2017: rapporter, beslutningsoplæg, teknisk dokumentation og møder med leverandører uden for Danmark. Skriftligt og mundtligt, og dansk er modersmål i mødet med den danske kunde. Dokumenteret."),

    ("Plan, coordinate and follow up on projects, ensuring activities and milestones progress according to the agreed scope and schedule.",
     "Rytmen er den samme, uanset projektets størrelse: mandagens opgave, ugens milepæl, månedens opgørelse. Hos Ventek-Air betød det 11 projekter i parallel med hver sin afleveringsdato, og hos Novo Nordisk 37 CAPEX-projekter, hvor fremdrift, økonomi og ressource blev fulgt på samme tavle. Dokumenteret."),

    ("Act as a key contact for customers and coordinate across internal teams, suppliers and other project stakeholders.",
     "Kunden havde én indgang, og det var mig, både i entreprise og i teknisk salg. Indvendigt betød det koordinering mellem engineering, indkøb og operations, og udvendigt underentreprenører og grossister, der hver især skulle have en klar besked om, hvad der gælder nu. Dokumenteret."),

    ("Monitor project financials, including costs, invoicing, cash flow and resource utilization.",
     "Fakturering efter aftale, omkostning styret mod kalkulen, og ressourceudnyttelse set mod den planlagte bemanding, så en overbemandet uge blev set, inden den blev dyr. I eget selskab var det hele kæden fra tilbud til sidste faktura og moms, og resultatet var synligt hver måned, ikke først ved årsafslutningen. Hos Novo Nordisk blev det rapporteret i SAP ERP og gennemgået med ledelse og bygherre. Dokumenteret."),

    ("Identify and follow up on project risks, opportunities and changes, escalating when needed and taking corrective action together with the relevant stakeholders.",
     "Risikostyring begynder ved pladsopstart, hvor risici blev skrevet ned sammen med dem, der skulle udføre arbejdet, fordi det er dem, der ser dem først. Korrigerende handlinger blev aftalt med en ejer og en dato, ændringen reguleret skriftligt og godkendt før arbejdet fortsatte, og en risiko over min kompetence blev eskaleret med et oplæg, ikke med et spørgsmål. Dokumenteret."),

    ("Coordinate procurement of services, materials and equipment and support dialogue with suppliers throughout project execution.",
     "Indkøb af el-materiel, tavler, pumper og HVAC-komponenter gennem danske grossister og underleverandører, med leveringstid og alternativ som en del af beslutningen, ikke en overraskelse bagefter. Forsinkede leverancer blev håndteret med et teknisk godkendt alternativ, inden kunden hørte om problemet. Dokumenteret."),

    ("Maintain project schedules, track progress and promptly address potential delays that could affect on-time delivery.",
     "Tidsplanen blev opdateret, ikke gemt. Ved 37 parallelle projekter var det den eneste måde at se, hvilke to der ville ramme samme uge, og flytte ressourcen inden det blev et problem. Leveringsevne som KPI i serviceaftalerne gjorde det målbart. Dokumenteret."),

    ("Ensure required project documentation, contractual obligations, quality requirements and HSE standards are followed.",
     "Afleveringsdokumentation, KS, LOTO, APV og arbejdsmiljø i øvrigt er standard i hver leverance, og hos Novo Nordisk kom det oveni GMP/FDA/EMA med FAT/SAT og IQ/OQ/PQ og nul kritiske afvigelser ved aflevering. Kontraktlige forpligtelser og AB 18 er læst og brugt, ikke bare henvist til, og en ændring i kontraktgrundlaget blev altid behandlet skriftligt. Dokumenteret."),

    ("Support project acceptance and close-out and capture relevant lessons learned for future projects.",
     "Formel aflevering med afleveringsforretning, 1- og 5-års gennemgang og en pakke, driften kunne overtage uden os. Lessons learned blev skrevet som ændringer i standarden eller tjeklisten, ikke som en note i en mappe, der aldrig blev åbnet igen. A3 og 5 x hvorfor blev brugt, når noget gik galt, så næste projekt startede med rettelsen. Dokumenteret."),
]


def write_inputs():
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Krav fra ABB · Associate Project Manager, Medium Voltage Products, JR00053272, ordret\n")
        for line in KRAV_LINES:
            fh.write(line + "\n")
    with open(KULTUR, "w", encoding="utf-8") as fh:
        fh.write("# Arbejdsgiverens egne udtryk fra opslaget (engelsk, ordret). Skal stå ordret i dokumentet.\n")
        for line in KULTUR_PHRASES:
            fh.write(line + "\n")
    with open(WORDS, "w", encoding="utf-8") as fh:
        fh.write("\n".join(WORDS_LIST) + "\n")


def build(path):
    m = MasterDoc(TEMPLATE, lang="da-DK")
    m.header_banner(NAME, BANNER_LETTER, CONTACT_LETTER)
    m.meta("30. november 2026", after=0)
    m.meta("ABB A/S · Medium Voltage Products · Middelfart · Morten Hellesøe · JR00053272", after=6)
    m.para("Til Morten Hellesøe,", after=6, line=216)

    def lp(text, after=22):
        return m.para(text, after=after, line=196)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=22, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ brev
    lp("Et lille projekt bliver sjældent svært på grund af teknikken. Det bliver svært, fordi der er tyve små ting, der "
       "hver især ser ud som en detalje: en leverance, der glider tre dage, et kabel, der ikke er bestilt, en kunde, der "
       "skifter mening om tilslutningen, og en faktura, der bliver sendt for sent til at ramme måneden. Associate Project "
       "Manager er den rolle, hvor de tyve ting bliver set, før de bliver til et problem, og hvor man keep projects moving "
       "according to scope, schedule, quality and financial targets, selv når detaljerne ikke gør det.")

    lp("ABB's Medium Voltage Products er en produktkategori, jeg kender fra anlægssiden og ikke fra produktsiden. Det "
       "skriver jeg ligeud. Det, jeg kender, er at levere projekter med mellemspænding i: koblingsanlæg, transformere, "
       "beskyttelsesrelæer, kabler og RTU/SCADA-kommunikation, koordineret med kunder, underentreprenører og grossister. "
       "Og det, der gør rollen interessant, er, at den er bygget til at lære: take responsibility for smaller projects from "
       "planning through delivery and close-out, med erfarne kolleger omkring sig, og we welcome candidates who are still "
       "building their project management experience, står der i opslaget. Det er præcis den indgang, jeg søger.")

    sub("Mandag, milepæl, månedsslut")
    lp("Jeg har styret projekter i den rytme i over tyve år. Mandag: hvad skal være færdigt i denne uge, og hvem ejer det. "
       "Milepæl: hvad er den næste beslutning, og hvad kræver den af dokumentation og godkendelse, før den kan tages. "
       "Månedsslut: hvad er faktureret, hvad er brugt af timer og materialer, og hvad står tilbage som risiko. Det er ikke "
       "et tungt system, men rytmen er fast, og den holder projekter i gang, når der er mange af dem samtidig.")

    lp("Ved 37 samtidige CAPEX-projekter hos Novo Nordisk var det den eneste måde at se, hvilke to projekter der ville ramme "
       "den samme uge. Ved 11 samtidige anlægsprojekter hos Ventek-Air betød det, at 14 mand havde en plan, der passede "
       "sammen, og at underentreprenørerne vidste, hvornår de skulle være der. Ved Biofos var det døgndrift, og der var "
       "ingen månedsslut, der kunne vente til mandag.")

    lp("Økonomien er ikke et regneark, der kommer bagefter. I eget selskab var jeg ansvarlig for fuldt P&L: tilbud og "
       "kalkule, dækningsgrad, akkord og opmåling, fakturering og cash flow, og resultatet var synligt hver måned. Når en "
       "ændring kom, blev den reguleret skriftligt, inden arbejdet fortsatte, fordi en mundtlig aftale om merarbejde er "
       "den dyreste form for aftale, der findes.")

    lp("Indkøb og leverandører er en del af tidsplanen og ikke et selvstændigt spor. Elektrisk materiel, tavler, pumper og "
       "HVAC-komponenter er købt gennem danske grossister og underleverandører i alle stillinger, og når en leverance "
       "glider, er svaret et teknisk godkendt alternativ, ikke en undskyldning til kunden. Det er også derfor, at jeg lægger "
       "risici på bordet ved pladsopstart sammen med dem, der skal udføre arbejdet: de ser dem, før jeg gør.")

    lp("Mellemspænding er ikke et nyt område for mig. Jeg har arbejdet med MV/HV-kabler, transformere, koblingsanlæg, "
       "beskyttelsesrelæer og relæsystemer, RTU/SCADA-kommunikation, jording og potentialudligning og design af hele eller "
       "dele af mellemspændingsstationer. Det er den tekniske baggrund, jeg kommer med, og den betyder, at jeg kan læse "
       "kundens anlæg og forstå, hvad der er en teknisk diskussion, og hvad der er en kommerciel.")

    sub("Det, jeg gerne vil lære af jer")
    lp("Det, jeg ikke har gjort før, er at levere ABB's produktkategori inden for mellemspænding som projektleder, og at "
       "gøre det i ABB's systemer og med ABB's kvalitetskrav. Det er et spørgsmål om uger med de rigtige kolleger ved "
       "siden af, ikke om år. Jeg har lært nyt udstyr og nye processer i hver eneste stilling, jeg har haft, og jeg har "
       "lært det ved at arbejde sammen med dem, der kunne det, ikke ved at læse mig til det alene.")

    lp("Et lille projekt er også et sted, hvor man kan gøre en forskel uden at vente på et budget: en bedre tjekliste ved "
       "aflevering, en fast status til kunden på et fast tidspunkt, og en lukkerutine der fanger de samme fejl næste gang. "
       "Den slags har jeg gjort i alle mine stillinger, og det gør et projekt lettere at gentage.")

    lp("Jeg søger hos ABB, fordi I har en organisation, hvor Collaboration and team spirit are key words for us, og fordi I "
       "we prioritize a good working environment highly og continuously invest in the education and development of you and "
       "your colleagues. At komme ind i an organization that emphasizes employee well-being er ikke et plaster på en "
       "krævende hverdag; det er forudsætningen for at levere et projekt, hvor der er mange mennesker involveret. Jeg har selv "
       "oplært lærlinge og kolleger, og et projekt bliver kun leveret, hvis de mennesker, der skal udføre det, har lyst til at "
       "gøre det ordentligt.")

    lp("Jeg bor i Måløv og søger en stilling med base i Middelfart. Det betyder flytning eller en hverdag med lang transport, "
       "og jeg vil hellere sige det nu end i en samtale. Jeg kan pendle til Skærbæk i dag og har prøvet, hvad afstanden "
       "gør ved en arbejdsuge. At der er the possibility of working from home a few days a week gør det lettere at få en "
       "hverdag til at hænge sammen, men den erstatter ikke "
       "at være der, hvor projektet bliver leveret.")

    lp("Et samarbejde med jer vil starte med, at jeg lærer de små projekter at kende, først som observatør og derefter som "
       "ansvarlig, og at jeg bruger de erfarne kolleger, til det de er bedst til. Jeg kommer gerne forbi Middelfart til en "
       "samtale og en gennemgang af et af de projekter, der er i gang nu.", after=16)
    lp("Med venlig hilsen", after=4)
    lp("Shahram Ajloo", after=4)

    # ------------------------------------------------------------------ CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFIL")
    m.para("Elautoriseret maskinmester (LV/MV/HV) med mere end tyve år i dansk el-branche og over tyve års projektledelse: "
           "37 samtidige CAPEX-projekter, 11 samtidige anlægsprojekter og fuldt P&L-ansvar med tilbud, kalkule, fakturering "
           "og cash flow. Mellemspænding i praksis gennem arbejde med kabler, transformere, koblingsanlæg, beskyttelsesrelæer "
           "og RTU/SCADA. PRINCE2 certificeret. ABB's produktkategori inden for mellemspænding og base i Middelfart er nyt "
           "for mig og står som det, jeg skal lære.", after=24)

    m.section("OPGAVER OG LØSNINGER")
    priorities = [
        ("Projektet fra plan til aflevering",
         "Mandagens opgave, ugens milepæl, månedens opgørelse. 37 CAPEX-projekter og 11 anlægsprojekter kørt i den rytme, "
         "med afleveringsforretning og 1- og 5-års gennemgang som afslutning."),
        ("Økonomi og cash flow",
         "Fuldt P&L med tilbud, kalkule, dækningsgrad, akkord og opmåling, fakturering efter aftale og omkostning styret mod "
         "kalkulen. Resultatet var synligt hver måned, ikke først ved årsafslutning."),
        ("Leverandører og indkøb",
         "El-materiel, tavler, pumper og HVAC-komponenter gennem danske grossister og underleverandører, med leveringstid og "
         "teknisk alternativ som en del af beslutningen, ikke som en overraskelse bagefter."),
        ("Risiko, ændringer og eskalering",
         "Risici skrevet ned ved pladsopstart sammen med dem, der udfører arbejdet. Ændringer reguleret skriftligt og "
         "godkendt, før arbejdet fortsatte. Eskalering med et oplæg, ikke med et spørgsmål."),
        ("Mellemspænding og anlæg",
         "MV/HV-kabler, transformere, koblingsanlæg, beskyttelsesrelæer og relæsystemer, RTU/SCADA-kommunikation, jording og "
         "potentialudligning og design af hele eller dele af mellemspændingsstationer."),
        ("Dokumentation, kvalitet og HSE",
         "Afleveringsdokumentation, KS, LOTO, APV og risikovurdering i hver leverance, og GMP/FDA/EMA med FAT/SAT og "
         "IQ/OQ/PQ hos Novo Nordisk, med nul kritiske afvigelser ved aflevering."),
        ("Kunder og interessenter",
         "Én indgang for kunden og fast skriftlig status. Beslutningslog med navn og dato, interessentkort og RACI, og "
         "dårligt nyt leveret før kunden selv opdager det."),
        ("Læring og forbedring",
         "Lessons learned skrevet som ændringer i standarden eller tjeklisten, ikke som en note i en mappe. A3 og 5 x "
         "hvorfor brugt, når noget gik galt, så næste projekt startede med rettelsen."),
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
         [("", "Tilbud, kalkule, tidsplan, materialestyring, underentreprenører og kvalitetssikring med fuldt P&L. Fakturering "
              "og cash flow fulgt hver måned."),
          ("", "Tavler, styring og el-materiel til el-, ventilations- og klimaanlæg, bygget efter tegning og afleveret med "
              "dokumentation, driften kunne bruge. AI-værktøjer gav over 40 procent gevinst på tilbud og tidsplaner.")]),
        ("Senior idriftsættelsesingeniør og projektleder, elsystem",
         "Novo Nordisk A/S · Kalundborg og Bagsværd · november 2022 til juli 2024",
         [("", "37 samtidige anlægs- og CAPEX-projekter, 2 til 10 mio. kr. pr. stk.: scope, tidsplan, økonomi, risici og "
              "ressourcer på tværs af engineering, indkøb og anlæg."),
          ("", "Tværfaglig ledelse af 25 specialister. FAT/SAT og IQ/OQ/PQ under GMP/FDA/EMA med nul kritiske afvigelser ved "
              "aflevering. Tavler, UPS, nød- og panikbelysning, ABA/ABV og PDS."),
          ("", "40 procent lavere energiomkostning gennem et PDCA-program, rapporteret i SAP ERP med månedsrapportering til "
              "ledelse og bygherre.")]),
        ("Projekt- og værkstedsleder",
         "Ventek-Air · København · januar 2022 til november 2022",
         [("", "11 samtidige anlægsprojekter, 2 til 10 mio. kr. pr. stk., fra specifikation til formel aflevering med et "
              "14-mands team og daglig fremdrift."),
          ("", "Udbud, tilbud, underentreprenører, aftalegrundlag, sikkerhedsdokumentation og afleveringspakken, der lukkede "
              "hvert projekt.")]),
        ("Vedligeholdelses- og driftsleder, værkstedstekniker",
         "Biofos (Lynetten) · København · august 2017 til januar 2022",
         [("", "Kritisk el- og mekanisk drift i skiftehold døgnet rundt: pumper, HVAC, højspændingstavler og SCADA. 5S, "
              "Standard Work og PDCA på værksted og lager. LOTO, APV og nærved-hændelser.")]),
        ("Elektromekaniker og produktionsteamleder",
         "ARJ Engineering · Teheran · december 2003 til marts 2010",
         [("", "Tolv mekanikere og teknikere i maskinværksted: vagtplanlægning, materialestyring og målopfølgning. "
              "Bearbejdning, tilpasning og reparation af industrielle el- og mekaniske anlæg."),
          ("", "Produktansvar for en produktionslinje med elmotorer, pumper og dykpumper gennem livscyklus: roadmap, business "
              "case, udvikling, lancering, pris og margin.")]),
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
    m.para("Lean og Six Sigma anvendt i praksis, ikke certificeret: DMAIC, 5S, PDCA, VSM, A3, Kaizen, SMED, TPM, "
           "5 x hvorfor, Ishikawa og FMEA.", after=16)

    m.section("KOMPETENCER")
    m.models_table("Værktøjer og metoder", ("Område", "Værktøjer og metoder"), [
        ("Projektledelse",
         "PRINCE2, scope og milepæle, tidsplan, ressourceplanlægning, interessentkort, RACI, beslutningslog, "
         "afleveringsforretning og lessons learned"),
        ("Projektøkonomi",
         "Tilbud og kalkule, dækningsgrad, akkord og opmåling, fakturering, cash flow, omkostningsstyring, "
         "SAP ERP, Excel og Power Query"),
        ("El-teknisk",
         "Elautoriseret maskinmester LV/MV/HV, MV/HV-kabler, transformere, koblingsanlæg, beskyttelsesrelæer, RTU/SCADA, "
         "jording og potentialudligning, tavler, UPS, PDS, ABA/ABV"),
        ("Kvalitet og HSE",
         "KS, LOTO, APV, risikovurdering ved pladsopstart, nærved-hændelser, GMP/FDA/EMA, FAT/SAT, IQ/OQ/PQ, ISO 9001"),
        ("Metoder og data",
         "A3, 5 x hvorfor, Ishikawa, FMEA, PDCA, 5S, Standard Work, Lean; Python, Claude Code og Claude API, Power BI"),
    ], widths=(3000, 7546), compact=True)
    m.para("Dansk modersmål, engelsk professionelt som arbejdssprog siden 2017, persisk modersmål. Kørekort B, manuelt gear. "
           "Måløv til Middelfart kræver flytning eller pendling, og det står i brevet.", after=20)

    # ------------------------------------------------------------ kravmatrix
    m.section("KRAVMATRIX")
    m.models_table("Kravene i opslaget, og dokumentationen bag hvert enkelt",
                   ("Krav", "Dokumentation"), ROWS, widths=(3400, 7146), compact=True)

    m.section("DE FØRSTE 90 DAGE")
    m.models_table("Hvad der ligger på bordet, og hvornår",
                   ("Hvornår", "Leverance"), [
        ("Dag 30",
         "De små projekter gennemgået et for et: kontrakt, tidsplan, økonomi og næste milepæl. ABB's systemer og "
         "kvalitetskrav lært af de erfarne kolleger, og et overblik over, hvor de typiske forsinkelser opstår."),
        ("Dag 60",
         "Det første projekt ført selvstændigt fra plan til aflevering, med fast ugentlig status til kunden og en "
         "månedsopgørelse, der stemmer med økonomien. Leverandør- og underentreprenørkontakt overtaget på de aftaler, "
         "jeg har ansvaret for."),
        ("Dag 90",
         "To projekter afleveret og lukket med dokumentation og lessons learned skrevet ind i standarden. Et forslag til "
         "en fast tjekliste for små projekter, baseret på de fejl, der faktisk kostede tid i de første tre måneder, og "
         "en kort status til salg og ledelse på, hvor de små projekter står, så ingen skal spørge efter den."),
        ("Fast i hverdagen",
         "Ugentlig status til hver kunde på et fast tidspunkt, en beslutningslog med navn og dato, og en økonomiopgørelse "
         "pr. projekt, der stemmer med faktureringen. Den slags har jeg indført før; det nye er kunden og produktet, og det er som "
         "regel der, forskellen bliver synlig."),
    ], widths=(1600, 8937), compact=True)

    m.section("SPØRGSMÅL TIL SAMTALEN")
    m.para("Tre ting vil jeg gerne forstå, hvis vi mødes. Hvordan er et lille projekt typisk afgrænset hos jer: er det en ordre "
           "med en leverance, eller er det en kunde med et anlæg, der skal ændres over flere måneder? Hvor mange projekter "
           "har den enkelte projektleder ansvar for samtidig, og hvem tager beslutningen, når to af dem rammer samme uge? Og "
           "hvor langt er der fra en teknisk ændring hos kunden, til den er reguleret i kontrakten og i faktureringen?",
           after=18)
    m.para("Praktisk: jeg bor i Måløv i dag og flytter eller pendler for at være i Middelfart, som det står i brevet. "
           "Kørekort B og bil, dansk modersmål og engelsk på arbejdsniveau, og jeg kan tiltræde efter aftale. Ansøgningen "
           "sendes via ABB's system, og jeg gennemgår gerne et af de projekter, der er i gang, som en del af samtalen.",
           after=16)

    m.save(path, title="Associate Project Manager, Medium Voltage Products - ABB (JR00053272)",
           subject="Ansøgning Associate Project Manager, Medium Voltage Products, ABB Middelfart")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print(OUT)
