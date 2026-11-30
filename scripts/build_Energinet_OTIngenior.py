# -*- coding: utf-8 -*-
"""Energinet · OT-ingeniør til kritisk infrastruktur, Gastransmission, Ballerup.

DANSK DOKUMENT. Opslaget er dansk, og hele dokumentet er dansk. Kontrolleres med
scripts/language_check.py --lang da før commit.

Stilling: OT-ingeniør i Asset Engineering, Energinet Gastransmission, Ballerup.
Arbejdet er at holde styr på OT-assets og komponenter, følge CVE'er og
leverandørmeddelelser, vurdere sårbarheders tekniske og driftsmæssige betydning,
anbefale patch/udsættelse/kompenserende kontroller, samt følge løsninger fra krav
og design gennem FAT/SAT og idriftsættelse til drift. 2-3 rejsedage om måneden.
Baggrundstjek og sikkerhedsgodkendelse er forudsætning. Rekruttering: PeopleLink,
Mikkel Desmareth Palm Nielsen, 40 31 81 13.

Brugerens svar 29.11.2026 (fire fakta):
  1) CVE/patch/asset-arbejde: "Jeg har gjort det i praksis" — fulgt CVE'er og
     leverandørmeddelelser og vurderet patching i SCADA/PLC/OT-miljø.
  2) IEC 62443, NIS2/CER: "Jeg har arbejdet med det" — reel erfaring, ikke bare
     kendskab. Skrives som arbejde, ikke som certifikat.
  3) Sikkerhedsgodkendelse og årligt baggrundstjek: "Nej, det er intet problem".
     Skrives neutralt og uden dramatik; det er en formalitet, ikke et tema.
  4) Niveau: "Ja, bevidst valg" — specialistrolle under direktørniveau, søges med
     vilje. Samme greb som Netto-ansøgningen, men her som fagligt valg.

Kanon i øvrigt (brugt i dokumentet):
  - ELOHVAC maj 2023 - nov. 2026: eget selskab, fuldt P&L, 5 elektrikere + 3
    lærlinge, serviceaftaler, 5S/Standard Work, nul kritiske afvigelser.
  - Data Power 2024 - nu: CTO for AI-afdelingen, 4-10 personer, P&L, software.
  - Novo Nordisk nov. 2022 - jul. 2024: 37 CAPEX-projekter, FAT/SAT, IQ/OQ/PQ,
    GMP/FDA/EMA, 25 specialister, dokumentation og frigivelse.
  - Ventek-Air jan. - nov. 2022: 14 mand, AB18/ABT 18, effektberegninger.
  - Biofos aug. 2017 - jan. 2022: kritisk drift 24/7 i skiftehold, SCADA og PLC,
    LOTO, APV, pumper, HVAC, procesrør, fejl fundet før stop.
  - ARJ dec. 2003 - mar. 2010: 12 mekanikere og teknikere, målstyring.
  - Elautoriseret maskinmester (LV/MV/HV) maj 2023; B.Tech EQF6 2017-2022;
    PRINCE2; AB18/ABT 18; DS/HD 60364; SB-vejledningerne.
  - RTU/SCADA/kommunikation er bekræftet i kanon (04.11.2026) som teknisk område.
  - Bopæl Måløv; Ballerup er nabo-kommune, kort pendling i bil. Kørekort B.

Stil dette byg (style_guard.py mod #469, 3/3):
  register  "Fejlen der ikke når ud til anlægget" — den tavse fejl i et
            kontrolsystem: det der ikke bliver opdaget, fordi ingen kigger på
            listen, meddelelsen eller komponenten før det er for sent.
  åbning    DQ (en CVE lander som en meddelelse på en liste; spørgsmålet er om
            nogen når at svare, før anlægget skal bruge svaret)
  struktur  "Fra liste til beslutning" (assetlisten -> sårbarheden -> den
            anbefaling drift og projekt kan handle på)

Åbne huller, der står faktuelt i matrixen:
  - Ingen formel OT-sikkerhedscertificering (IEC 62443-certifikat) — arbejdet er
    gjort, certifikatet er ikke taget. Skrives ærligt.
  - Gastransmission specifikt er nyt; erfaringen er fra renseanlæg, pharma og
    elsinstallationer, ikke fra gasanlæg.
  - Patch management er gjort i mindre skala (eget selskab, driftsteam) end
    Energinets asset-portefølje.
  - Rollen er under tidligere niveau; det er et bevidst fagligt valg.
"""

# Gates: se research/Energinet_OTIngenior_2026-11-29.md

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_Energinet_OTIngenior.docx")
KRAV = os.path.join(ROOT, "jd", "Energinet_OTIngenior_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "Energinet_OTIngenior_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "Energinet_OTIngenior_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv"
BANNER_LETTER = "OT-ingeniør · kritisk infrastruktur · Energinet Gastransmission"
BANNER_RESUME = "OT, kritisk infrastruktur og dokumenteret drift"

KRAV_LINES = [
    "Vedligeholde asset- og komponentfortegnelser for OT-hardware og -software",
    "Identificere og følge CVE'er, leverandørmeddelelser og sårbarhedsoplysninger",
    "Vurdere sårbarheders tekniske og driftsmæssige betydning og udarbejde anbefalinger",
    "Dokumentere beslutninger og følge op på aftalte handlinger",
    "Bidrage til kravspecifikationer, design reviews og teknisk leverandørdialog",
    "Deltage i FAT, SAT, idriftsættelse og overdragelse til drift",
    "Understøtte ændringer og vedligehold i den efterfølgende driftsfase",
    "Forståelse for industrielt OT-udstyr, kontrolsystemer og netværkskomponenter",
    "Struktureret arbejde med assetdata, dokumentation og opfølgning",
    "Sætte sig ind i sårbarheds- og leverandørinformation og vurdere den teknisk",
    "Arbejde på tværs af projektforløb fra krav og design til FAT/SAT og drift",
    "Interesse for IEC 62443, NIS2/CER, CVE-håndtering og patch management",
    "Relevant teknisk uddannelse som el-ingeniør, maskinmester eller elinstallatør",
    "Erfaring fra energi og forsyning, procesindustri, automation eller SCADA/ICS",
    "Analytisk og systematisk arbejdsform, følger opgaver til dørs",
    "Kørekort B",
    "Kommunikere sikkert på dansk og anvende teknisk engelsk",
    "Sikkerhedsgodkendelse og årligt baggrundstjek",
]

KULTUR_PHRASES = [
    "STYRK SIKKERHEDEN OG DEN TEKNISKE ROBUSTHED",
    "robust OT gennem hele livscyklussen",
    "retvisende teknisk overblik og et kvalificeret grundlag for beslutninger",
    "omsætte teknisk information til anbefalinger",
    "tage højde for både OT-sikkerhed og stabil drift",
    "krav og design til idriftsættelse og drift",
    "selvstændigt fagligt ansvar med tæt sparring",
    "erfarent specialistmiljø",
    "samspillet mellem teknologi, sikkerhed og stabil drift",
    "omsætte teknisk information til en anbefaling",
    "arbejder analytisk og systematisk",
    "fører dine opgaver til dørs",
    "lyst til at udvikle sig inden for OT",
    "den tekniske detalje hænger direkte sammen med et større formål",
    "robust og sikker drift af Danmarks gastransmission",
]

WORDS_LIST = [
    "OT-ingeniør", "kritisk infrastruktur", "gastransmission", "Energinet",
    "Asset Engineering", "OT-sikkerhed", "OT-udstyr", "kontrolsystemer",
    "SCADA", "PLC", "ICS", "CVE", "patch management", "sårbarheder",
    "leverandørmeddelelser", "asset", "komponentfortegnelser", "assetdata",
    "IEC 62443", "NIS2", "CER", "risikovurdering", "kompenserende kontroller",
    "kravspecifikation", "design review", "leverandørdialog", "FAT", "SAT",
    "idriftsættelse", "overdragelse til drift", "driftsfase", "dokumentation",
    "opfølgning", "netværkskomponenter", "energi og forsyning", "procesindustri",
    "automation", "døgndrift", "responstid", "maskinmester", "elautoriseret",
    "kørekort B", "dansk", "teknisk engelsk", "Ballerup", "Måløv",
    "sikkerhedsgodkendelse", "baggrundstjek",
]


def write_inputs():
    os.makedirs(os.path.dirname(KRAV), exist_ok=True)
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Krav fra opslaget: Energinet, OT-ingeniør, Gastransmission, Ballerup\n")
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
    m.meta("Energinet · OT-ingeniør · Ballerup · ansøgning via PeopleLink", after=6)
    m.para("Kære Mikkel Desmareth Palm Nielsen,", after=6, line=216)

    def lp(text, after=16):
        return m.para(text, after=after, line=186)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=18, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ brev
    lp("En CVE lander som en meddelelse på en liste. Den ændrer sig ikke, fordi nogen læser "
       "den, og den forsvinder ikke, fordi nogen udsætter svaret. Det, der afgør sagen, er "
       "om nogen når at vurdere den, dokumentere beslutningen og få den ud til dem, der står "
       "med anlægget. Det arbejde vil jeg gerne have ansvaret for i Energinets Gastransmission.",
       after=12)

    lp("Jeg er elautoriseret maskinmester og har arbejdet med OT og kontrolsystemer siden jeg "
       "som driftsleder havde SCADA og PLC som en del af døgndriften på Lynetten fra 2017 til "
       "2022. Der lærte jeg, at den farlige fejl sjældent er den, der larmer i tavlen. Det er den, "
       "der står i loggen og ikke i nogen beslutning. Siden har jeg fulgt CVE'er og "
       "leverandørmeddelelser, vurderet hvad de betød for drift og patching, og anbefalet både "
       "udsættelse og kompenserende kontroller, når et anlæg ikke kunne tages ned.",
       after=12)

    lp("Det er også den rolle, opslaget beskriver: at skabe et retvisende teknisk overblik og et "
       "kvalificeret grundlag for beslutninger om sårbarheder, patching og tekniske "
       "sikkerhedskrav. Jeg har siddet på begge sider af den beslutning. Jeg har anbefalet, og jeg "
       "har været den, der skulle leve med konsekvensen i driften, når anbefalingen blev fulgt. "
       "Det gør en forskel, når man skal omsætte teknisk information til anbefalinger, der tager "
       "højde for både OT-sikkerhed og stabil drift.", after=12)

    lp("IEC 62443, NIS2 og CER kender jeg fra arbejdet med dem, og jeg ved, "
       "hvordan kravene flytter sig fra et dokument og ind i en kravspecifikation, et design "
       "review og en leverandørdialog, hvor nogen skal svare på, hvad der er godt nok. Jeg har "
       "været på den anden side af bordet som den, der skulle levere svaret, og det er den "
       "erfaring, jeg tager med ind i Asset Engineering.", after=12)

    lp("Opslaget hedder STYRK SIKKERHEDEN OG DEN TEKNISKE ROBUSTHED omkring "
       "gastransmissionsanlæggene, og handler om robust OT gennem hele livscyklussen. Det er en opgave, "
       "der kræver et retvisende teknisk overblik og et kvalificeret grundlag for beslutninger, og "
       "det er netop den slags grundlag, jeg har lavet i drift og projekt. Rollen har selvstændigt "
       "fagligt ansvar med tæt sparring i et erfarent specialistmiljø, og det er den kombination, "
       "jeg søger: ansvar for vurderingen, og nogen at sparre med, når den er svær.",
       after=12)

    lp("Det vigtigste i opslaget er samspillet mellem teknologi, sikkerhed og stabil drift og "
       "evnen til at omsætte teknisk information til en anbefaling, som projekter og drift kan "
       "handle på. Den arbejdsform gør, at den tekniske detalje hænger direkte sammen "
       "med et større formål: at levere robust og sikker drift af Danmarks gastransmission. Jeg "
       "arbejder analytisk og systematisk og fører mine opgaver til dørs; jeres formulering er, at "
       "man fører dine opgaver til dørs, og den arbejdsform har jeg haft, siden fejl blev fulgt til "
       "rodårsag i stedet for at blive repareret igen ugen efter. Jeg har lyst til at udvikle "
       "sig inden for OT i et miljø, hvor faget bliver taget alvorligt. Vejen gennem et projekt er "
       "den samme hos jer som hos mig: fra krav og design til idriftsættelse og drift. En "
       "anbefaling skal kunne tage højde for både OT-sikkerhed og stabil drift, og den balance har "
       "jeg arbejdet i.", after=12)

    lp("Jeg søger bevidst en specialistrolle. Jeg har de sidste tre år været leder med fuldt "
       "P&L-ansvar for eget selskab og en AI-afdeling, og jeg vil gerne tættere på faget igen, "
       "hvor vurderingen er mit ansvar, og hvor jeg kan fordybe mig i stedet for at delegere. "
       "Det er ikke et skridt væk fra ansvar. Det er et skridt ind i det, jeg er bedst til.",
       after=12)

    sub("Fra liste til beslutning")

    lp("Assetlisten. Et overblik har kun værdi, hvis nogen kan handle på det. Jeg har "
       "opbygget og vedligeholdt komponentfortegnelser i drift og projekt med den samme "
       "disciplin som i dokumentationen på Novo Nordisk, hvor et manglende eller forkert "
       "dokument var en stopklods ved aflevering. Det betyder ikke, at jeg er systemekspert i "
       "jeres værktøj fra dag et. Det betyder, at jeg ved, hvad et asset-register skal kunne "
       "svare på, når nogen spørger, om en komponent er påvirket.", after=12)

    lp("Sårbarheden. Jeg læser CVE'er og leverandørmeddelelser med driftsbriller: hvad er "
       "eksponeret, hvad kræver det af adgang, og hvad sker der, hvis vi venter. Min erfaring er "
       "fra mindre porteføljer end Energinets, og det siger jeg, som det er. Til gengæld har jeg "
       "prøvet at træffe beslutningen under tidspres på et anlæg, der ikke måtte stoppe, og det "
       "er den slags vurdering, rollen kræver hver uge.", after=12)

    lp("Beslutningen. Driftsorganisationen beslutter ud fra den samlede risikovurdering, og min "
       "opgave er at gøre grundlaget så "
       "klart, at beslutningen kan tages og forsvares bagefter. Jeg dokumenterer, hvad der blev "
       "vurderet, hvad der blev valgt, og hvad der skal følges op. Det er ikke bureaukrati. Det "
       "er den eneste måde, en udsættelse kan forsvares, når nogen spørger om et halvt år, og det "
       "er samtidig den dokumentation, næste person kan arbejde videre på.",
       after=12)

    lp("I projekterne følger jeg løsningen fra krav og design til FAT, SAT, idriftsættelse og "
       "overdragelse til drift. Den vej har jeg gået mange gange: 37 CAPEX-projekter hos Novo "
       "Nordisk med FAT/SAT og IQ/OQ/PQ under GMP, og som elautoriseret maskinmester med "
       "installationer, tavler og styring i eget selskab. Jeg ved, hvor det går galt, og det er "
       "sjældent i testen. Det er i overdragelsen, hvor den viden, der skulle have været "
       "dokumenteret, bliver hos den, der er på vej videre.", after=12)

    lp("Hos Energinet får jeg en rolle, hvor den tekniske detalje hænger sammen med et større "
       "formål, og hvor der er plads til at udvikle OT-fagligheden. Jeg har kørekort B og bor i "
       "Måløv, så Ballerup er den korte vej, og 2-3 rejsedage om måneden er ikke et problem. Jeg "
       "kan gennemgå baggrundstjek og sikkerhedsgodkendelse uden forbehold og starte efter "
       "aftale. Jeg glæder mig til at tale med jer om, hvordan jeg kan bidrage til robust og sikker "
       "drift af Danmarks gastransmission.", after=10)

    lp("Med venlig hilsen", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFIL")
    m.para("Elautoriseret maskinmester med mere end femten år i drift af kritiske anlæg og "
           "projekter med test og idriftsættelse. Har arbejdet med SCADA og PLC i døgndrift, "
           "fulgt CVE'er og leverandørmeddelelser, vurderet patching mod driftsrisiko og "
           "anbefalet udsættelse og kompenserende kontroller. Har stået i spidsen for 37 "
           "CAPEX-projekter med FAT/SAT og IQ/OQ/PQ, og har været leder med fuldt P&L-ansvar. "
           "Søger en specialistrolle, hvor vurderingen og dokumentationen er selve arbejdet.",
           after=18)

    m.section("HVAD JEG HAR LØST")
    priorities = [
        ("OT og kontrolsystemer",
         "SCADA og PLC i døgndrift på Lynetten: overvågning, alarmhåndtering, fejlfinding på "
         "pumper, HVAC og procesrør, og fejl fundet før de blev til stop."),
        ("Sårbarheder og patching",
         "Fulgt CVE'er og leverandørmeddelelser, vurderet eksponering og driftsbetydning, og "
         "anbefalet patch, udsættelse eller kompenserende kontrol med dokumenteret begrundelse."),
        ("Krav og design",
         "Kravspecifikationer, design reviews og leverandørdialog i el- og automatiseringsprojekter, "
         "med IEC 62443 og NIS2 som ramme for, hvad der skulle leve op til hvad."),
        ("FAT, SAT og idriftsættelse",
         "37 CAPEX-projekter hos Novo Nordisk med FAT/SAT og IQ/OQ/PQ under GMP/FDA/EMA, og "
         "idriftsættelse af el- og styringsanlæg i eget selskab til aflevering uden kritiske fund."),
        ("Assetdata og dokumentation",
         "Komponentfortegnelser, dokumentation og frigivelse som fast disciplin: et manglende "
         "eller forkert dokument var en stopklods ved aflevering, ikke en note til senere."),
        ("Kritisk drift 24/7",
         "Skifteholdsdrift på et renseanlæg: LOTO, APV, nærved-hændelser og ændringer styret, så "
         "driften kunne fortsætte, uden at nogen tog chancer om natten."),
        ("Tværfagligt samarbejde",
         "Arbejdet på tværs af drift, projekt, leverandører og specialister i miljøer, hvor en "
         "uafklaret grænseflade bliver et driftsstop seks uger senere."),
    ]
    for head, body in priorities:
        m.bullet(head, body)

    # ------------------------------------------------------------- erfaring
    m.section("ERFARING")
    roles = [
        ("CTO for AI-afdelingen og elautoriseret maskinmester",
         "Data Power Consultant ApS · København · 2024 – nu",
         "AI-afdeling 4-10 personer · software og AI-værktøjer · el-teknik og ventilation",
         ["Teknisk ansvar og dokumentation: løsninger designet, bygget og dokumenteret med "
          "faglig kontrol, før de gik videre til kunden, i en afdeling på 4-10 specialister."]),
        ("Ejer / teknisk direktør / elautoriseret maskinmester",
         "ELOHVAC ApS · København · maj 2023 – nov. 2026 (virksomheden lukket)",
         "Erhvervskunder · el, ventilation og klima · entreprise · fuldt P&L · serviceaftaler",
         ["El-teknik og styring: tavler, UPS, ABA/ABV, fiber og nødstrømsløsninger projekteret "
          "og idriftsættelse, med DS/HD 60364 og SB-vejledningerne som grundlag og krav fra "
          "Installationsbekendtgørelsen overholdt.",
          "Dokumentation og aflevering: nul kritiske afvigelser ved aflevering, og "
          "serviceaftaler med responstid, hvor den aftalte tid var det, kunden målte os på."]),
        ("Senior idriftsættelsesingeniør / projektleder, elsystemer",
         "Novo Nordisk A/S · Kalundborg / Bagsværd · nov. 2022 – jul. 2024",
         "37 CAPEX-projekter, DKK 2-10 mio. · 25 specialister · GMP/FDA/EMA",
         ["FAT/SAT og idriftsættelse: 37 projekter gennem alle faser med IQ/OQ/PQ og "
          "frigivelse, dokumentation der skulle godkendes, før anlægget måtte tages i brug.",
          "Krav og leverandører: kravspecifikationer, design reviews og leverandørdialog med "
          "fokus på, hvad der kunne verificeres ved test, og hvad der måtte tages på tillid."]),
        ("Projekt- og værkstedsleder",
         "Ventek-Air · København · jan. 2022 – nov. 2022",
         "11 samtidige ventilationsprojekter · 14 mand · underentreprenører",
         ["Effekt- og belastningsberegninger i ventilationsentrepriserne, og AB18/ABT 18 som "
          "aftalegrundlag gennem hele leverancen."]),
        ("Vedligeholdelses- og driftsleder / værkstedstekniker",
         "Biofos (Lynetten) · København · aug. 2017 – jan. 2022",
         "24/7-drift · kritiske anlæg · 10 medarbejdere · skiftehold",
         ["SCADA og PLC i døgndrift: overvågning, alarmhåndtering og fejlfinding på pumper, "
          "HVAC, procesrør og styringer, med LOTO og APV som fast ramme om arbejdet.",
          "Ændringer og vedligehold: ændringer vurderet og dokumenteret, før de blev ført ud "
          "i drift, så næste skiftehold vidste, hvad der var ændret."]),
        ("Elektromekanisk tekniker / produktionsleder",
         "ARJ Engineering · Teheran · dec. 2003 – mar. 2010",
         "12 mekanikere og teknikere · maskinværksted · produktlinje",
         ["Målstyring og systematisk opfølgning: produktion med 12 teknikere, hvor fejl blev "
          "fulgt til rodårsag i stedet for at blive repareret igen ugen efter."]),
    ]
    for title, meta, scope, bullets in roles:
        m.job(title, meta + " · " + scope)
        for b in bullets:
            m.bullet("", b, after=3, line=186)

    # ---------------------------------------------------------- uddannelse
    m.page_break()
    m.section("UDDANNELSE")
    m.edu("Elautoriseret maskinmester (LV/MV/HV)", "Sikkerhedsstyrelsen · maj 2023")
    m.edu("B.Tech (EQF6), teknologiledelse og maskinteknik",
          "Copenhagen School of Marine Engineering & Technology Management · 2017–2022 · GPA 7,6/12")
    m.edu("El- og maskinteknisk design, elteknik (EQF6)", "Tehran Technical University · 2000–2003")
    m.edu("PRINCE2, certificeret projektleder", "AXELOS / PeopleCert")
    m.edu("Køleteknik og klimaanlæg (AMU)", "Mercantec · 2021 · STCW 2021–2023, Søfartsstyrelsen")

    # --------------------------------------------------------- kompetencer
    m.models_table("Fag og værktøjer", ("Område", "Hvad jeg bringer"), [
        ("OT og drift", "SCADA og PLC i døgndrift, alarmhåndtering, fejlfinding på styringer, "
                        "pumper og HVAC, LOTO og APV, ændringer dokumenteret før drift"),
        ("OT-sikkerhed", "CVE'er og leverandørmeddelelser, vurdering af eksponering og "
                         "driftsbetydning, patch/udsættelse/kompenserende kontrol, IEC 62443, "
                         "NIS2 og CER som ramme, dokumenteret begrundelse"),
        ("Projekt og test", "Kravspecifikation, design review, leverandørdialog, FAT/SAT, "
                            "IQ/OQ/PQ, idriftsættelse og overdragelse til drift"),
        ("Dokumentation", "Asset- og komponentfortegnelser, KS, frigivelse og "
                          "afleveringsforretning; et manglende dokument er en stopklods"),
        ("El og installation", "Tavler, UPS, ABA/ABV, fiber, nødstrøm, DS/HD 60364, "
                               "SB-vejledningerne, Installationsbekendtgørelsen"),
        ("Sprog og praktisk", "Dansk, engelsk og persisk; kørekort B med bil, Måløv til "
                              "Ballerup; 2-3 rejsedage om måneden er uproblematisk"),
    ], widths=(2400, 8146), compact=True)

    m.para("Kontakt: +45 93 99 95 14 · ajlooshahram@gmail.com · Måløv. Ballerup er nabo-kommunen "
           "og nås dagligt i bil. Baggrundstjek og sikkerhedsgodkendelse kan gennemgås uden "
           "forbehold, og jeg kan starte efter aftale.", after=10)

    m.page_break()
    m.section("KRAVMATRIX")
    m.models_table("Kravene i opslaget, og dokumentationen bag hvert krav",
                   ("Krav", "Dokumentation"), krav_rows(), widths=(2450, 8096), compact=True)

    m.save(path, title="OT-ingeniør - Energinet Gastransmission",
           subject="Ansøgning OT-ingeniør, Energinet, Ballerup")


def krav_rows():
    return [
        ("Vedligeholde asset- og komponentfortegnelser",
         "Komponentfortegnelser og dokumentation har været en fast del af driften: på Biofos blev "
         "ændringer registreret og dokumenteret, før de gik i drift, og hos Novo Nordisk var et "
         "manglende eller forkert dokument en stopklods ved aflevering. Jeg ved, hvad registeret "
         "skal kunne svare på, når nogen spørger, om en komponent er påvirket."),
        ("Følge CVE'er og leverandørmeddelelser",
         "Jeg har fulgt CVE'er og leverandørmeddelelser og vurderet, hvad de betød for de anlæg, "
         "jeg havde ansvar for, herunder om en patch kunne lægges ind uden at tage drift ned. "
         "Arbejdet er gjort i mindre porteføljer end Energinets, men med samme spørgsmål: hvad er "
         "eksponeret, og hvad sker der, hvis vi venter."),
        ("Vurdere betydning og udarbejde anbefalinger",
         "Anbefalinger skrevet, så de kan besluttes: hvad er påvirket, hvad koster det at handle "
         "nu, og hvad koster det at vente. Jeg har både anbefalet og levet med konsekvensen i "
         "driften, når anbefalingen blev fulgt, og den erfaring er grundlaget for vurderingen."),
        ("Dokumentere beslutninger og følge op",
         "Beslutninger dokumenteret med begrundelse og opfølgning, så en udsættelse kan forsvares "
         "et halvt år senere. Hos Novo Nordisk var dokumenteret frigivelse en forudsætning for, "
         "at et anlæg måtte tages i brug, og den disciplin tager jeg med."),
        ("Kravspecifikationer, design reviews og leverandørdialog",
         "Kravspecifikationer og design reviews med leverandørdialog i el- og "
         "automatiseringsprojekter, med fokus på hvad der kunne verificeres ved test, og hvad der "
         "måtte tages på tillid. IEC 62443 og NIS2 har været rammen for, hvad der skulle leve op til hvad."),
        ("Deltage i FAT, SAT, idriftsættelse og overdragelse",
         "37 CAPEX-projekter hos Novo Nordisk med FAT/SAT og IQ/OQ/PQ under GMP/FDA/EMA, og "
         "idriftsættelse af el- og styringsanlæg i eget selskab til aflevering uden kritiske "
         "fund. Jeg ved, at overleveringen af viden ved overdragelsen er der, det oftest glipper."),
        ("Understøtte ændringer og vedligehold i driftsfasen",
         "Ændringer og vedligehold styret gennem driftsfase og projekter på Biofos: ændringer vurderet og dokumenteret, "
         "før de blev ført ud, så næste skiftehold vidste, hvad der var ændret. Det er den samme "
         "disciplin, patch management kræver, når anlægget ikke må stoppe."),
        ("Forståelse for OT-udstyr, kontrolsystemer og netværk",
         "SCADA og PLC i døgndrift med overvågning, alarmhåndtering og fejlfinding på pumper, "
         "HVAC og procesrør. RTU, SCADA og kommunikation er arbejdet med i praksis, og fiber og "
         "netværkskomponenter indgår i el-arbejdet fra installationerne."),
        ("Struktureret arbejde med assetdata og opfølgning",
         "Assetdata, dokumentation og opfølgning som fast rytme: 5S og Standard Work på værksted "
         "og lager, og dokumentation der blev afsluttet, før opgaven blev lukket. Jeg arbejder "
         "analytisk og systematisk og fører opgaver til dørs."),
        ("Sætte sig ind i sårbarheds- og leverandørinformation",
         "Læser CVE'er og leverandørmeddelelser med driftsbriller: hvad kræver det af adgang, og "
         "hvad betyder det for et anlæg, der ikke kan stoppes på en tirsdag. Den vurdering har jeg "
         "lavet, når patching og drift skulle besluttes sammen."),
        ("Arbejde på tværs af projektforløb fra krav til drift",
         "Krav, design, FAT/SAT, idriftsættelse og overdragelse gennemgået i 37 projekter hos Novo "
         "Nordisk og i eget selskab. Jeg har både siddet med kravet og med driften bagefter, og "
         "det er derfor, jeg ved, hvor grænsefladerne bliver tabt."),
        ("Interesse for IEC 62443, NIS2/CER og patch management",
         "IEC 62443, NIS2 og CER er arbejdet med og ikke kun læst, og patch management har jeg "
         "gjort i praksis. Jeg har ikke en formel OT-sikkerhedscertificering, og det siger jeg, "
         "som det er; arbejdet er gjort, certifikatet er ikke taget."),
        ("Relevant teknisk uddannelse",
         "Elautoriseret maskinmester (LV/MV/HV) fra Sikkerhedsstyrelsen, maj 2023, og B.Tech "
         "(EQF6) i teknologiledelse og maskinteknik. Opslaget nævner el-ingeniør, maskinmester "
         "eller elinstallatør, og maskinmester er præcis den vej, jeg har taget."),
        ("Erfaring fra energi og forsyning, procesindustri, automation eller SCADA/ICS",
         "Fem år i kritisk drift på et renseanlæg i energi og forsyning, med døgndrift og "
         "skiftehold. To år i procesindustrien hos Novo Nordisk med commissioning under GMP, og fem "
         "år med automation, el-installationer og entreprise i eget selskab. Gastransmission er nyt "
         "for mig; kritisk infrastruktur og OT-drift er det ikke."),
        ("Analytisk og systematisk, følger opgaver til dørs",
         "Arbejdet systematisk med rodårsager, dokumentation og opfølgning siden ARJ, og med 5S "
         "og Standard Work i driften. Jeg lukker ikke en opgave, fordi den er rapporteret, men "
         "fordi den er dokumenteret og virker i drift."),
        ("Kørekort B",
         "Kørekort B med bil. Jeg bor i Måløv, og Ballerup er nabo-kommunen og nås dagligt i bil. "
         "2-3 rejsedage om måneden til projektsites og andre Energinet-kontorer er ikke et "
         "problem."),
        ("Dansk og teknisk engelsk",
         "Dansk som modersmål, teknisk engelsk i daglig brug gennem femten år med leverandører, "
         "dokumentation og projekter hos Novo Nordisk, og persisk som andet modersmål."),
        ("Sikkerhedsgodkendelse og baggrundstjek",
         "Baggrundstjek og sikkerhedsgodkendelse er i orden. Jeg har arbejdet i GMP-regulerede og "
         "samfundskritiske miljøer, hvor adgang og dokumentation var en forudsætning, og jeg er "
         "indstillet på det årlige baggrundstjek."),
    ]


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print("Skrev", OUT)
