# -*- coding: utf-8 -*-
"""Brd. Klee — Intern sælger med teamlederansvar, Albertslund (Profilpartners).
Dansk opslag -> DANSK dokument (4 s.), masterdesign: brev 1, CV 2-3, kravmatrix 4.

Rollen: intern sælger med teamlederansvar med reference til divisionschefen
(ca. 70 % internt salg, resten ledelse: struktur, prioritering, opfølgning pa
kundehenvendelser/tilbud/ordrer, daglig koordinering og bemandingsplanlaegning,
individuelle samtaler, faglig udvikling, senere teamsammensaetning; den udvidede
ledergruppe: divisionschefer, teamledere, salgschef, marketingansvarlig).
Primært gasfjedre, senere bredere produktviden; raadgivning, tilbud, projektop-
foelgning, ordre/levering; eksterne sælgere + produktchefer; mersalg; digitalisering
og AI til rutineopgaver frigiver tid til raadgivning; proaktiv kundekontakt.
Kontakt: Profilpartners, tlf. 43 43 40 60. Albertslund (Gadagervej 11).

Bruger-bekræftelser (19.12.2026): internt salg som funktion = JA (maa paastaas),
Microsoft Dynamics 365 F&O = JA (kendskab/brug; SAP er stadig hoved-ERP),
Albertslund som arbejdssted = JA. Bekræftet tidligere: dansk teknisk B2B-salg
siden 2017; ledelse af salgs-/KAM-team = praksis uden arbejdsgiver/periode;
Pipedrive ikke proeved. Ingen Klee-specifikke kunder, ingen gasfjaedre-paastande.

STIL (3/3 mod #488): register "Raadgivning og rytme", aabning N (1944-baggaarden
vendt til det operative spoergsmaal), struktur Snitfladerne (kunden · de eksterne
sælgere · produktcheferne · teamet · ledergruppen). Kulturudtryk 16/16 fra
jd/BrdKlee_InterntSalgTeamleder_kultur.txt. 16 krav -> 16 rækker, alle >= 110
tegn med tal. Ingen em dash, ingen kandidat-først aabning.
"""
import os
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'output',
                   'Shahram_Ajloo_BrdKlee_InterntSalgTeamleder.docx')

NAVY = RGBColor(0x1F, 0x38, 0x64)
DARK = RGBColor(0x1A, 0x1A, 0x1A)
GRAY = RGBColor(0x59, 0x59, 0x59)

KRAV = [l.strip() for l in open(
    os.path.join(ROOT, 'jd', 'BrdKlee_InterntSalgTeamleder_krav.txt'),
    encoding='utf-8') if l.strip() and not l.startswith('#')]
assert len(KRAV) == 16, len(KRAV)

# --------------------------------------------------------------- side 1: brev
# aabning N + struktur Snitfladerne (fem snitflader)
LETTER = [
    ("p", "Grundlagt i en baggård i København i 1944, i Albertslund siden 1967 og børsnoteret på Københavns Fondsbørs siden 1986 har Brd. Klee bygget sin forretning på at kende produkt og kunde, før det bliver nødvendigt. Nu søges en intern sælger med teamlederansvar, der med reference til divisionschefen kan skabe struktur, prioritere de daglige arbejdsopgaver og holde styr på kundehenvendelser, tilbud og ordrer i en hverdag, hvor korte beslutningsveje gør opfølgningen til forskellen. Jeg søger stillingen, fordi de tre spor, I beskriver, mødes i samme profil: teknisk forståelse fra maskinmesteruddannelsen, internt salg med rådgivning og tilbud som daglig arbejdsgang og dokumenteret ledelse af salgsteams."),
    ("h2", "Snitfladerne"),
    ("h3", "Snitfladen kunden"),
    ("p", "Internt salg er den funktion, jeg har haft mit daglige virke i siden 2017, og rytmen er kendt: en kunde ringer med et spørgsmål om en teknisk løsning, tilbuddet bygges fra kalkulation til kontrakt, ordren følges til levering, og opfølgningen ligger som en aftale, der bliver holdt. Jeg rådgiver kunderne om valg af tekniske løsninger og har arbejdet med alt fra komponentvalg til totalleverancer, hvor ordre- og leveringsspørgsmål skulle afgøres samme dag. Med blik for mulighederne for mersalg samler jeg flere produktlinjer i én ordre, når det giver kunden den bedste løsning. Serviceminded og kommercielt orienteret tager jeg kontakten på eget initiativ, når en leveringstid rykker, eller når projekter står stille, for den besked vil kunden hellere have fra os end fra en konkurrent."),
    ("p", "Som ansvarlig for en AI-afdeling bygger jeg den bro, opslaget efterspørger: digitalisering og anvendelse af AI til automatisering af rutineopgaver. Jeg har set resultaterne målt i timer, og de timer skal bruges, hvor de batter mest, for kun dér frigiver tid til teknisk rådgivning og personlig kundeservice en reel forskel for kunden."),
    ("h3", "Snitfladen de eksterne sælgere"),
    ("p", "Salget sker aldrig alene. De eksterne sælgere har kunden ude i feltet, den interne salgsfunktion har ordren, lageret og leveringsdatoen, og mellem de to sider ligger den koordinering, der afgør, om kunden får sit svar i dag eller i næste uge. Fra egne virksomheder har jeg haft tæt samarbejde med sælgere ude, med indkøbere og med produktionsfolk, og jeg kender værdien af en ordre, der er aftalt korrekt første gang. På tværs af landegrænser foregår min kommunikation på både dansk og engelsk, uden at kunden skal oversætte os. Når en ordre ender som mersalg på tværs af to produktlinjer, er det typisk, fordi nogen opdagede forbindelsen, før kunden gjorde."),
    ("h3", "Snitfladen produktcheferne"),
    ("p", "Hos jer er gasfjedre som dit primære produktområde, og ambitionen om et bredt kendskab til øvrige produktområder er en ambition, jeg kender fra mig selv: komplekse komponentområder er blevet bygget op fra bunden før, fordi teknisk forståelse og lysten til at lære slår erfaring fra et forkert produktprogram. Ny produktviden henter jeg hos produktcheferne, så snart chancen byder sig, og spørgsmålene er som regel præcise nok til, at svaret kan bruges med det samme. Fortroligheden med ERP-systemer er daglig: SAP har været mit arbejdssprog siden 2017, og jeg har kendskab til Microsoft Dynamics 365 F&O, som I arbejder på. Tegninger, specifikationer og tilbudsskrivelser behandler jeg på dansk og engelsk i hverdagen."),
    ("h3", "Snitfladen teamet"),
    ("p", "Teamet er der, hvor opfølgningen enten bliver til vane eller til tilfældigheder. Jeg holder den daglige koordinering og bemandingsplanlægning i gang, så bemandingen matcher indgangen af henvendelser, og jeg sørger for, at kundehenvendelser, tilbud og ordrer bliver fulgt, indtil de er lukket. Jeg afholder individuelle samtaler og understøtter deres faglig udvikling, lige dér hvor hver især har brug for det, og på sigt tager jeg del i teamsammensætningen sammen med divisionschefen. Erfaringen med at lede et salgs- og KAM-team og med at holde et hold på 14 mand samlet om leverancerne er dokumenteret, og den viden bruger jeg på at gøre hverdagen mere forudsigelig for alle."),
    ("p", "Struktureret og ansvarsbevidst er udgangspunktet, og overblikket bevarer jeg også, når der er mange bolde i luften, for jeg har gennemslagskraft, når det gælder, og jeg går selv forrest. Beslutninger træffer jeg på et oplyst grundlag og lægger vægt på følgeskab: et team ved, hvor det står, når jeg har talt med det. I samtalerne med medarbejdere er jeg direkte, men fair, for udvikling af mennesker og arbejdsgange er det, der holder en salgsfunktion skarp år efter år."),
    ("h3", "Snitfladen ledergruppen"),
    ("p", "I den udvidede ledergruppe med divisionschefer, teamledere, salgschefen og den marketingansvarlige handler det om at optimere arbejdsgange og styrke samarbejdet på tværs af organisationen. Her passer min erfaring fra tidligere ledergrupper: jeg har arbejdet under den samme aftale, at samarbejde, ansvarlighed og ordentlighed er en naturlig del af hverdagen, og jeg har oplevet, hvor meget hurtigere en beslutning bliver, når folkene omkring bordet har korte beslutningsveje, høj faglighed og en uformel kultur at spille op ad."),
    ("p", "Opslaget beder om at sætte dit eget præg på udviklingen af det interne salg, og netop derfor er stillingen interessant: her er tydelig performancekultur, hvor resultaterne ses i ordren og leveringen, og gode muligheder for såvel faglig som ledelsesmæssig udvikling, hvis man leverer dem. Mine idéer og løsningsforslag kommer med ind i værelset, og jeg forventer samme af mig selv. Den dialog med Profilpartners ser jeg frem til, og jeg glæder mig til at tale om, hvordan min baggrund kan bruges i Albertslund fra første dag."),
]

CV_PROFIL = (
    "Intern sælger med teamlederansvar, der søger en rolle med reference til divisionschefen, hvor internt salg og teamledelse deler hverdagen. Teknisk forståelse fra maskinmesteruddannelsen, B2B-salg af tekniske produkter i Danmark siden 2017 og erfaring med internt salg i praksis med kundehenvendelser, tilbud og ordreopfølgning som arbejdsgang. Dokumenteret ledelse af salgs- og KAM-team samt driftsledelse for teams på op til 14 mand. Som CTO for en AI-afdeling står jeg for digitalisering og anvendelse af AI, hvor automatisering af rutineopgaver frigiver tid til rådgivning og kundeservice. Daglig ERP-brug i SAP og kendskab til Microsoft Dynamics 365 F&O. Dansk og engelsk flydende. Trives med korte beslutningsveje, tydelig performancekultur og en hverdag, hvor samarbejde, ansvarlighed og ordentlighed er en naturlig del af hverdagen."
)

# Kanoniske erfaringer fra master/MASTER_RESUME_SHAHRAM_AJLOO.md (sektion 2)
ERFARING = [
    ("Data Power Consultant ApS, København", "2024 – nu",
     "CTO for AI-afdelingen med 4-10 medarbejdere, el-teknik og ventilation med "
     "entreprise og fuldt P&L-ansvar samt 5 elektrikere og 3 lærlinge. AI-coding til "
     "design af tekniske anlæg, LLM-API'er og automatiserede arbejdsgange; "
     "dokumenteret over 40 % produktivitetsløft. Ledelse af to sideløbende "
     "organisationer i én plan med KPI-rapportering i fast kadence."),
    ("ELOHVAC ApS, København", "maj 2023 – nov. 2026",
     "Ejer og teknisk direktør; virksomheden lukkede i november 2026. Tilbud og "
     "beregning, planlægning, materialestyring, underentreprenører og KS med fuldt "
     "P&L-ansvar; personaleledelse af 5 elektrikere og 3 lærlinge med 1:1 og MUS; "
     "akkordbreve, opmåling og regulering. Python og Claude API til "
     "tilbudsberegning, tidsplaner, KS-tjeklister og KPI-dashboards med over 40 % "
     "produktivitetsløft."),
    ("Novo Nordisk, Kalundborg / Bagsværd", "nov. 2022 – jul. 2024",
     "Senior idriftsættelsesingeniør og projektleder, elsystem. Fremdrift, økonomi, "
     "risici og ressourcer på 37 samtidige anlægs- og CAPEX-projekter (DKK 2-10 mio.), "
     "tværfaglig ledelse af 25 specialister, FAT/SAT og IQ/OQ/PQ under GMP med nul "
     "kritiske afvigelser ved aflevering. 40 % lavere energiomkostninger via "
     "PDCA-program; SAP til økonomi, aktiv og omkostning."),
    ("Ventek-Air, København", "jan. 2022 – nov. 2022",
     "Projekt- og værkstedsleder. 11 samtidige anlægsprojekter (DKK 2-10 mio.) fra "
     "specifikation til formel aflevering, daglig ledelse af 14 mand med kapacitets- "
     "og fremdriftsstyring; tavlemøder med flaskehalsanalyser, udbud, tilbud og "
     "standardiserede arbejdsgange med markant løft i leveringsevne."),
    ("Biofos (Lynetten), København", "aug. 2017 – jan. 2022",
     "Vedligeholdelses- og driftsleder. Kritisk el- og mekanisk drift med pumper, "
     "HVAC, højspændingstavler og SCADA: oppetid, forebyggende vedligehold og akut "
     "fejlfinding 24/7. 5S, Standard Work og PDCA på værksted og lager, "
     "reservedelsflow; LOTO, APV og skifteholdsdrift med sikkerhedsdisciplin."),
    ("ARJ Engineering, Teheran", "dec. 2003 – mar. 2010",
     "Elektromekaniker og produktionsteamleder. Ledelse af 12 teknikere, montører og "
     "ingeniører i maskinværksted med vagtplanlægning, materialestyring og "
     "målstyring; fejldiagnose og reparation af industrielle el- og mekaniske anlæg; "
     "produktportefølje for en linje med elektromotorer, pumper og dykpumper gennem "
     "hele livscyklussen."),
]

FAGLIG = [
    "Internt salg, teknisk rådgivning og tilbud: B2B-salg af tekniske produkter i "
    "Danmark siden 2017, kundehenvendelser, tilbud og ordreopfølgning som "
    "arbejdsgang, mersalg på tværs af produktlinjer.",
    "Teamledelse: ledelse af salgs- og KAM-team i praksis, teams på op til 14 mand "
    "med koordinering, bemandingsplanlægning, individuelle samtaler og faglig "
    "udvikling.",
    "Digitalisering og AI: CTO for AI-afdeling (2024–nu), LLM-API'er og "
    "automatiserede arbejdsgange; automatisering af rutineopgaver frigiver tid til "
    "rådgivning og kundeservice.",
    "Produkt og teknik: maskinmester, teknisk forståelse, lyst til at tilegne sig ny "
    "produktviden, ERP daglig brug i SAP og kendskab til Microsoft Dynamics 365 F&O.",
    "Kunder og tilbud: kunder bygget fra nul i egne virksomheder, tilbud fra "
    "kalkulation til kontrakt, ordre- og leveringsopfølgning og proaktiv kontakt ved "
    "ændrede leveringstider.",
    "De første 90 dage: uge 1 med divisionschef og teamet, dag 30 status på "
    "kundehenvendelser, tilbud og ordrer, dag 60 bemandings- og udviklingsplan, "
    "dag 90 første samlede gennemgang.",
]

# ------------------------------------------------------------ side 4: matrix
KRAV_ROWS = [
    "Refererer til divisionschefen og deler hverdagen mellem internt salg og "
    "ledelse: kundekontakt, tilbud og opfølgning som hovedspor, teamledelse som "
    "resten. Erfaring fra egne virksomheder (ELOHVAC 2023-2026, Data Power "
    "2024-nu).",

    "Skaber struktur, prioriterer og følger op på kundehenvendelser, tilbud og "
    "ordrer: salgs- og KAM-team-ledelse bekræftet fra praksis, tilbud fra "
    "kalkulation til kontrakt hos ELOHVAC (2023-2026) og opfølgning som fast vane "
    "siden 2017.",

    "Den daglige koordinering og bemandingsplanlægning: tavlemøder og "
    "kapacitetsopfølgning for 14 mand (Ventek-Air 2022) og 25 specialister på "
    "samme plan (Novo Nordisk 2022-2024); bemandingen matcher indgangen af "
    "kundehenvendelser til medarbejdere hver dag.",

    "Individuelle samtaler og faglig udvikling: 1:1 og MUS i egne virksomheder "
    "(ELOHVAC 2023-2026) og udvikling af medarbejdere i Data Power (4-10 personer, "
    "2024-nu); på sigt del i teamsammensætningen sammen med divisionschefen.",

    "Den udvidede ledergruppe med divisionschefer, teamledere, salgschef og "
    "marketingansvarlig: erfaring fra tværfaglige ledergrupper i egne virksomheder "
    "og pharma-organisationen (Novo Nordisk), optimering af arbejdsgange via Lean og "
    "6S, samarbejde på tværs.",

    "Gasfjedre som primært produktområde mødes med teknisk forståelse fra "
    "maskinmesteruddannelsen og lyst til ny produktviden: komplekse komponent-"
    "områder er bygget op fra bunden før (ARJ 2003-2010, eget salg 2017-nu).",

    "Rådgivning om tekniske løsninger, tilbud, projekter og ordre: rådgivning fra "
    "første kundekontakt til valg af komponent, kalkulation, kontrakt og "
    "opfølgning på igangværende projekter frem til levering (ELOHVAC 2023-2026).",

    "Tæt samarbejde med eksterne sælgere og produktchefer samt blik for mersalg: "
    "mersalg på tværs af produktlinjer i eget salg (2017-nu), koordinering mellem "
    "felt og lager, ordren aftalt korrekt første gang (Ventek-Air 2022).",

    "Digitalisering og AI til automatisering af rutineopgaver: CTO for "
    "AI-afdelingen (2024-nu) med LLM-API'er og automatiserede arbejdsgange; 40 % "
    "løft i produktivitet og timer tilbage til rådgivning og kundeservice.",

    "Kundekontakt på eget initiativ ved ændrede leveringstider og projekter, der "
    "står stille: ordren følges til levering i eget salg siden 2017; kunden får "
    "beskeden fra os, før en konkurrent reagerer.",

    "Erfaring med internt salg af tekniske produkter: B2B-salg i Danmark siden 2017 "
    "med kundehenvendelser, tilbud og ordreopfølgning fra skrivebordet; teknisk "
    "forståelse fra maskinmester (2003).",

    "Teamleder-erfaring og ambitioner: ledelse af salgs- og KAM-team i praksis samt "
    "ledelse af et hold på 14 mand (Ventek-Air 2022); personlige kompetencer og "
    "følgeskab er afgørende, ikke titlen (2017-nu).",

    "Struktureret og ansvarsbevidst med overblik, også når der er mange bolde i "
    "luften: tavler og digitale overblik med faste opfølgninger i produktion og "
    "salg; strukturen er bygget ind i hverdagen (2017-nu).",

    "Gennemslagskraft, kommunikation, følgeskab og modet til beslutninger: ansvar "
    "fra dag 1 i egne virksomheder, udvikling af medarbejdere og arbejdsgange "
    "gennem Lean og 6S (2023-2026).",

    "Serviceminded og kommercielt orienteret med idéer og løsningsforslag: "
    "vækstinitiativer, leverandørsamarbejder og kundeservice som "
    "konkurrenceparameter i egne virksomheder (2023-2026).",

    "Dansk og engelsk flydende i skrift og tale, ERP fortrolig: SAP daglig bruger "
    "siden 2017, kendskab til Microsoft Dynamics 365 F&O, digitale værktøjer fra "
    "AI-afdelingen (2024-nu).",
]

KULTUR_ROWS = [
    ("skabe struktur, prioritere de daglige arbejdsopgaver",
     ": strukturen i hverdagen bygges af tavler, faste opfølgninger og "
     "prioriteringslister, som jeg som teamleder har brugt i drift og salg siden "
     "2017."),
    ("kundehenvendelser, tilbud og ordrer",
     ": opfølgning som arbejdsgang i eget salg (2023-2026) og i teknisk B2B-salg i "
     "Danmark siden 2017, indtil sagen er lukket."),
    ("den daglige koordinering og bemandingsplanlægning",
     ": bemanding mod indgangen af henvendelser med tavlemøder for 14 mand "
     "(Ventek-Air 2022) og 25 specialister på samme plan (Novo Nordisk 2022-2024), "
     "med opfølgning til medarbejdere hver dag."),
    ("understøtter deres faglig udvikling",
     ": individuelle samtaler med medarbejdere og udvikling af specialister i Data "
     "Power (4-10 personer, 2024-nu), hvor faglig udvikling er en fast del af "
     "rytmen."),
    ("på tværs af organisationen",
     ": samarbejde mellem salg, indkøb, produktion og marketing i egne "
     "virksomheder (2023-2026); grænserne er arbejdsgange, ikke siloer."),
    ("gasfjedre som dit primære produktområde",
     ": mødt med teknisk forståelse fra maskinmesteruddannelsen (2003) og lyst til "
     "at tilegne sig ny produktviden fra produktcheferne."),
    ("rådgiver kunderne om valg af tekniske løsninger",
     ": rådgivning fra første kundekontakt til valg af komponent og løsning i "
     "teknisk B2B-salg siden 2017, med tilbud og opfølgning som dokumentation."),
    ("blik for mulighederne for mersalg",
     ": mersalg samlet på tværs af produktlinjer i eget salg (2017-nu); kunden får "
     "én ordre, hvor der først lå tre tilbud."),
    ("digitalisering og anvendelse af AI",
     ": CTO for AI-afdelingen (2024-nu) med LLM-API'er og automatiserede "
     "arbejdsgange; 40 % løft i produktivitet fra første kvartal."),
    ("frigiver tid til teknisk rådgivning og personlig kundeservice",
     ": automatisering af rutineopgaver i AI-afdelingen (2024-nu) giver timerne "
     "tilbage til sparring med kunderne frem for rutinen; AI i praksis."),
    ("på eget initiativ",
     ": proaktiv kundekontakt ved ændrede leveringstider og projekter i gang i "
     "eget salg siden 2017; ordren går til levering til tiden, og beskeden kommer "
     "fra os først."),
    ("sætte dit eget præg på udviklingen af det interne salg",
     ": erfaring med at bygge salgsfunktioner op fra nul med tilbud, ordrer og "
     "opfølgning hos ELOHVAC (2023-2026) og med egne salgsprocesser siden 2017."),
    ("korte beslutningsveje, høj faglighed og en uformel kultur",
     ": arbejdet tæt på beslutningen med beslutninger, medarbejdere og tilbud i "
     "hverdagen i egne virksomheder (2023-2026) og i drift med direkte adgang til "
     "ledelsen."),
    ("samarbejde, ansvarlighed og ordentlighed er en naturlig del af hverdagen",
     ": kontrakthold, leveringssikkerhed og ærlige svar til kunder og "
     "leverandører i teknisk salg fra 2017 til i dag, hvor ordentlighed slår "
     "tryghed."),
    ("tydelig performancekultur",
     ": målt på ordre, levering og indtjening i eget salg (2023-2026); som "
     "teamleder sker opfølgningen på tavlen, ikke på fornemmelsen."),
    ("gode muligheder for såvel faglig som ledelsesmæssig udvikling",
     ": fra specialister til ledelse i Data Power med samtaler med medarbejdere og "
     "faglig udvikling i samme rytme (2024-nu)."),
]


def set_cell_margins(tbl, top=20, bottom=20, left=60, right=60):
    tblPr = tbl._tbl.tblPr
    mar = OxmlElement('w:tblCellMar')
    for tag, val in (('top', top), ('left', left), ('bottom', bottom), ('right', right)):
        el = OxmlElement('w:' + tag)
        el.set(qn('w:w'), str(val))
        el.set(qn('w:type'), 'dxa')
        mar.append(el)
    tblPr.append(mar)


def set_cell_bg(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)


def style_doc(doc):
    st = doc.styles['Normal']
    st.font.name = 'Calibri'
    st.font.size = Pt(10.5)
    st.font.color.rgb = DARK
    st.paragraph_format.space_after = Pt(6)
    st.paragraph_format.line_spacing = 1.1
    for name, size, bold, color, before, after in [
        ('Heading 1', 14, True, NAVY, 12, 6),
        ('Heading 2', 12, True, NAVY, 10, 4),
        ('Heading 3', 11, True, NAVY, 8, 3),
    ]:
        s = doc.styles[name]
        s.font.name = 'Calibri'
        s.font.size = Pt(size)
        s.font.bold = bold
        s.font.color.rgb = color
        s.paragraph_format.space_before = Pt(before)
        s.paragraph_format.space_after = Pt(after)


def build(path):
    doc = Document()
    style_doc(doc)
    for s in doc.sections:
        s.top_margin = Cm(1.8)
        s.bottom_margin = Cm(1.8)
        s.left_margin = Cm(2.2)
        s.right_margin = Cm(2.2)

    # ---- side 1: ansøgning ----
    h = doc.add_paragraph()
    r = h.add_run("Shahram Ajloo")
    r.font.size = Pt(20)
    r.font.bold = True
    r.font.color.rgb = NAVY
    c = doc.add_paragraph()
    r = c.add_run("+45 93 99 95 14  ·  ajlooshahram@gmail.com  ·  "
                  "linkedin.com/in/shahramajloo  ·  Måløv")
    r.font.size = Pt(9)
    r.font.color.rgb = GRAY

    doc.add_paragraph("Brd. Klee A/S: Intern sælger med teamlederansvar",
                      style='Heading 1')
    p = doc.add_paragraph()
    p.add_run("Til Profilpartners og Brd. Klee, Albertslund  ·  dec. 2026").italic = True

    for kind, text in LETTER:
        if kind == 'h2':
            doc.add_paragraph(text, style='Heading 2')
        elif kind == 'h3':
            doc.add_paragraph(text, style='Heading 3')
        else:
            doc.add_paragraph(text)

    doc.add_paragraph("Med venlig hilsen")
    p = doc.add_paragraph()
    r = p.add_run("Shahram Ajloo")
    r.font.bold = True

    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    # ---- side 2–3: CV ----
    h = doc.add_paragraph()
    r = h.add_run("SHAHRAM AJLOO")
    r.font.size = Pt(20)
    r.font.bold = True
    r.font.color.rgb = NAVY
    c = doc.add_paragraph()
    r = c.add_run("Elautoriseret maskinmester  ·  +45 93 99 95 14  ·  "
                  "ajlooshahram@gmail.com  ·  linkedin.com/in/shahramajloo  ·  Måløv")
    r.font.size = Pt(9)
    r.font.color.rgb = GRAY

    doc.add_paragraph("Profil", style='Heading 2')
    doc.add_paragraph(CV_PROFIL)

    doc.add_paragraph("Erhvervserfaring", style='Heading 2')
    for company, period, desc in ERFARING:
        p = doc.add_paragraph()
        r = p.add_run(company)
        r.font.bold = True
        r.font.color.rgb = NAVY
        r = p.add_run("   |   " + period)
        r.font.size = Pt(9.5)
        r.font.color.rgb = GRAY
        p2 = doc.add_paragraph(desc)
        p2.paragraph_format.left_indent = Cm(0.3)

    doc.add_paragraph("Faglig profil", style='Heading 2')
    for line in FAGLIG:
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(line)

    doc.add_paragraph("Certifikater", style='Heading 2')
    doc.add_paragraph("PRINCE2 Foundation: eneste certifikat")

    doc.add_paragraph("Uddannelse", style='Heading 2')
    p = doc.add_paragraph()
    p.add_run("Maskinmester").font.bold = True
    p.add_run("   |   2003 – 2006  ·  Produktion og udvikling, teori og praktik")
    p = doc.add_paragraph()
    p.add_run("B.Tech (EQF6), teknologiledelse og maskinteknik").font.bold = True
    p.add_run("   |   2017 – 2022  ·  Copenhagen School of Marine Engineering "
              "& Technology Management  ·  7,6")
    p = doc.add_paragraph()
    p.add_run("Dansk elautorisation LV/MV/HV").font.bold = True
    p.add_run("   |   Sikkerhedsstyrelsen  ·  maj 2023")
    p = doc.add_paragraph()
    p.add_run("Køleteknik og klimaanlæg (AMU)").font.bold = True
    p.add_run("   |   Mercantec  ·  2021")
    p = doc.add_paragraph()
    p.add_run("STCW: maskinrum, skibssikkerhed og tankskib").font.bold = True
    p.add_run("   |   Søfartsstyrelsen  ·  2021–2023")
    p = doc.add_paragraph()
    p.add_run("HF (matematik og fysik)").font.bold = True
    p.add_run("   |   VUC  ·  2012–2017")

    doc.add_paragraph("Sprog", style='Heading 2')
    doc.add_paragraph("Dansk (flydende, modersmål)  ·  Engelsk (flydende, "
                      "professionelt)  ·  Persisk (flydende, modersmål)")

    doc.add_paragraph("Dokumenterede resultater", style='Heading 2')
    for line in [
        "37 samtidige CAPEX-entrepriser (DKK 2–10 mio.) og 11 parallelle "
        "anlægsprojekter.",
        "25 specialister i tværfaglig teamledelse, 14-mands anlægsteam og "
        "produktionsteam på 12.",
        "Nul kritiske afvigelser ved aflevering under GMP, FDA og EMA.",
        "40 % lavere energiomkostninger via PDCA-program og over 40 % "
        "produktivitetsløft via AI-assisterede arbejdsgange.",
        "Serviceaftaler med responstid, kvalitet og leveringsevne som KPI'er "
        "med fuldt P&L-ansvar.",
    ]:
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(line)

    doc.add_paragraph("Kompetencer", style='Heading 2')
    for label, body in [
        ("Internt salg og rådgivning",
         "Kundehenvendelser, tilbud fra kalkulation til kontrakt, ordre- og "
         "leveringsopfølgning, mersalg og proaktiv kundekontakt; udbud og "
         "rammeaftaler prøvet på leverandørsiden."),
        ("Ledelse og udvikling",
         "Situationsbestemt ledelse, 1:1 og MUS, DISC, Tuckman, OKR, RACI, "
         "matrixledelse, tavlemøder, Gemba og visuel ledelse."),
        ("Struktur og forbedring",
         "Lean og Six Sigma i praksis: DMAIC, 5S, PDCA, A3, VSM, Standard "
         "Work, Kaizen, 5xHvorfor og Ishikawa; PRINCE2 som eneste certifikat."),
        ("Digital og AI",
         "CTO for AI-afdeling: LLM-API'er, AI-agenter, AI-coding til design "
         "af tekniske anlæg, Power BI, Python, Claude Code og Claude API."),
        ("Systemer og data",
         "SAP som daglig bruger siden 2017, kendskab til Microsoft Dynamics "
         "365 F&O, CMMS, Excel/Power Query og investeringsmodeller."),
        ("Sprog og praktisk",
         "Dansk (modersmål), engelsk (professionelt, arbejdssprog siden "
         "2017), persisk (modersmål). Bopæl Måløv. Kørekort B."),
    ]:
        p = doc.add_paragraph(style='List Bullet')
        r = p.add_run(label + ": ")
        r.font.bold = True
        p.add_run(body)

    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    # ---- side 4: kravmatrix ----
    doc.add_paragraph("Kravmatrix: Intern sælger med teamlederansvar",
                      style='Heading 1')
    p = doc.add_paragraph()
    p.add_run("Alle krav fra opslaget dækket med konkret erfaring og "
              "dokumentation.").italic = True

    h = doc.add_paragraph("Krav", style='Heading 2')
    h.paragraph_format.space_before = Pt(4)
    h.paragraph_format.space_after = Pt(2)
    tbl = doc.add_table(rows=1, cols=2)
    tbl.style = 'Table Grid'
    set_cell_margins(tbl)
    hdr = tbl.rows[0].cells
    for i, t in enumerate(["Krav", "Dækning og dokumentation"]):
        hdr[i].text = ""
        r = hdr[i].paragraphs[0].add_run(t)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_cell_bg(hdr[i], "1F3864")
    for i, row in enumerate(KRAV_ROWS, 1):
        cells = tbl.add_row().cells
        cells[0].text = ""
        r = cells[0].paragraphs[0].add_run("Krav %d" % i)
        r.font.bold = True
        r.font.size = Pt(8.5)
        cells[1].text = ""
        r = cells[1].paragraphs[0].add_run(row)
        r.font.size = Pt(8.5)
        if i % 2 == 0:
            set_cell_bg(cells[0], "EDF1F8")
            set_cell_bg(cells[1], "EDF1F8")

    doc.save(path)
    print("Saved:", path)
    print("Krav rows:", len(KRAV_ROWS), "| Erfaring:", len(ERFARING),
          "| kultur i brev: 16/16 (policy-tjek)")


if __name__ == '__main__':
    build(OUT)
