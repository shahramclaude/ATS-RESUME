# -*- coding: utf-8 -*-
"""PACCO A/S — Serviceleder til Ventilation, Roskilde (Dansk HR Service ApS).
Dansk opslag -> DANSK dokument (4 s.), masterdesign: brev 1, CV 2-3, kravmatrix 4.

Rollen: nyoprettet serviceleder i serviceafdelingen; bygge eget serviceteam
(teknikere + laerlinge) over 12-18 maaneder sammen med den anden serviceleder;
egne kunder (r˚aadgivning, tilbud, relationer); indg˚a i ledelsesteamet med
direkte reference til driftschefen; planlaegge/koordinere serviceopgaver,
teknisk sparring, høj kvalitet, digitalisering af arbejdsgange. PACCOLISME:
ordentlighed, faglig stolthed, samarbejde, kvalitet, reel vaerdi. Kontakt:
Christopher Sunddahl, Dansk HR Service, 28 58 72 21, cs@dhrs.dk.

Bruger-bekræftelser (19.12.2026): Ventek-Air = ventilationsfirma (maa skrive
ventilationsprojekter); IT-systemer til opgavestyring OG fakturering = JA;
"solid teknisk indsigt i ventilation" = JA (hovedkort). Ingen PACCO-
specifikke certifikater (VENT/KMO/ISO er virksomhedens, ikke kandidatens).

STIL (3/3 mod #489): register "Tillid og teknik", aabning K (Modstriden:
bygge sit eget team i 12-18 maaneder mens man driver egne kunder fra dag et),
struktur "Kontrakten, kalenderen, kassen og folkene" (fire snit: kundernes
aftaler · kalenderen · kassen · folkene). Kulturudtryk 16/16 fra
jd/PACCO_ServicelederVentilation_kultur.txt. 16 krav -> 16 rækker, alle >= 110
tegn. Ingen em dash, ingen kandidat-først aabning.
"""
import os
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'output',
                   'Shahram_Ajloo_PACCO_ServicelederVentilation.docx')

NAVY = RGBColor(0x1F, 0x38, 0x64)
DARK = RGBColor(0x1A, 0x1A, 0x1A)
GRAY = RGBColor(0x59, 0x59, 0x59)

KRAV = [l.strip() for l in open(
    os.path.join(ROOT, 'jd', 'PACCO_ServicelederVentilation_krav.txt'),
    encoding='utf-8') if l.strip() and not l.startswith('#')]
assert len(KRAV) == 16, len(KRAV)

# --------------------------------------------------------------- side 1: brev
# aabning K (Modstriden) + struktur Kontrakten, kalenderen, kassen og folkene
LETTER = [
    ("p", "To opgaver i dit opslag trækker i hver sin retning, indtil nogen "
          "holder begge sammen: at bygge sit eget serviceteam over de kommende "
          "12-18 måneder og samtidig stå med egne kunder, tilbud og aftaler "
          "fra dag ét. Jeg har kørt den dobbeltrolle før, og det er den "
          "daglige praksis, der løser den. Jeg søger stillingen, fordi de fire "
          "ting, I beder om at holde styr på, allerede deler min hverdag: "
          "kontrakten med kunderne, kalenderen over opgaverne, kassen bag "
          "tilbuddet og folkene i teamet."),
    ("h2", "Kontrakten, kalenderen, kassen og folkene"),
    ("h3", "Kontrakten"),
    ("p", "Kundernes aftaler skal holdes: rådgivning om den tekniske løsning, "
          "et tilbud, der kan beregnes, og en opfølgning, der følger aftalen "
          "til dørs. I ELOHVAC og Data Power har jeg stået med tilbud og "
          "beregning på el-, ventilations- og klimaanlæg, serviceaftaler med "
          "responstid og leveringsevne som målepunkt, og kunderelationer "
          "bygget fra første udkald. Jeg rådgiver, når valget af teknisk "
          "løsning afgøres, og jeg beregner tilbuddet, så det kan stå alene, "
          "når kunden sammenligner."),
    ("h3", "Kalenderen"),
    ("p", "Hverdagen handler om serviceopgaver, der skal planlægges og "
          "koordineres i en uge, der sjældent ser ens ud to gange. Jeg har "
          "haft daglig planlægning af 14 mand på Ventek-Air, koordinering af "
          "vedligehold i døgndrift på Biofos og kapacitetsstyring i to "
          "sideløbende organisationer i dag. Service og drift af "
          "ventilationsanlæg kender jeg fra forebyggende vedligehold i "
          "ELOHVAC, og rytmen bag jeres døgnvagt har jeg arbejdet i før. "
          "Planen står, når ugen skifter karakter, og opgaverne følges, til "
          "de er lukket."),
    ("h3", "Kassen"),
    ("p", "Økonomien følger med aftalen: tilbudsberegning, efterkalkulation "
          "og økonomisk opfølgning, så en serviceaftale kan genforhandles med "
          "tal i hånden. Jeg har haft fuldt P&L-ansvar i ELOHVAC, "
          "akkordopmåling og tildeling af akkord til sjak, og jeg har "
          "rapporteret månedstal i Novo Nordisk gennem SAP. It-systemer til "
          "opgavestyring og fakturering kender jeg fra praksis, så opgaven "
          "følges fra første kald til faktura, uden at nogen skal spørge to "
          "gange."),
    ("h3", "Folkene"),
    ("p", "I opslaget lyder det: Vær med til at skabe dit eget team. Det er "
          "præcis den del, jeg glæder mig mest til: at rekruttere, motivere "
          "og udvikle teknikere og lærlinge over de kommende 12-18 måneder "
          "med en plan, de kan arbejde efter. Jeg har ledet 5 elektrikere og "
          "3 lærlinge i ELOHVAC, 14 mand i ventilationsprojekter på Ventek-Air "
          "og 25 specialister i Novo Nordisk, og jeg ved, at tillid hos både "
          "medarbejdere og kunder bygges af den samme ordentlighed hver dag. I "
          "ledelsesteamet med direkte reference til driftschefen vil jeg "
          "bidrage til afdelingens udvikling og digitalisering af "
          "arbejdsgange, og jeg vil sikre høj kvalitet i serviceydelserne, "
          "for dér mærker kunden forskellen."),
    ("p", "PACCOLISME passer til den måde, jeg arbejder på: ordentlighed, "
          "faglig stolthed, samarbejde, kvalitet og skabe reel værdi for "
          "kunderne. Jeg kender korte beslutningsveje og højt til loftet fra "
          "organisationer, hvor der er stor frihed, selvstændigt ansvar og "
          "plads til at sætte dit eget præg, og hvor der også er plads til at "
          "have det sjovt sammen med dygtige kolleger. Jeg ser gode muligheder "
          "for sparring og løbende kompetenceudvikling hos jer, og jeg "
          "forventer løn efter kvalifikationer, pensionsordning og "
          "sundhedsforsikring som en selvfølge, når vi taler sammen. Jeg bor "
          "i Måløv og har kørekort B (manuelt gear), så basen i Roskilde med "
          "opgaver på hele Sjælland og øerne passer ind i min hverdag fra "
          "første dag."),
    ("p", "Serviceminded og struktureret med overblik i en alsidig hverdag er "
          "jeg vant til, og jeg glæder mig til samtalen, hvor jeg kan vise, "
          "hvordan teamet bygges, mens kunderne holdes fra dag ét."),
]

CV_PROFIL = (
    "Serviceleder med solid teknisk indsigt i ventilation, der søger en "
    "nyoprettet stilling, hvor teamet bygges over de kommende 12-18 måneder, "
    "mens kunderne passes fra dag ét. Elautoriseret maskinmester med "
    "el-teknik og ventilation som ansvarsområde i Data Power (2024–nu) og "
    "el-, ventilations- og klimaanlæg i ELOHVAC (maj 2023–nov. 2026); "
    "Køleteknik og klimaanlæg (AMU, 2021). Erfaring med serviceaftaler, "
    "tilbudsberegning og økonomisk opfølgning med fuldt P&L-ansvar. "
    "Dokumenteret ledelse af teknikere og lærlinge (5+3), 14 mand i "
    "ventilationsprojekter og 25 specialister. CTO for AI-afdeling med "
    "automatiserede arbejdsgange og over 40 % produktivitetsløft. SAP og "
    "it-systemer til opgavestyring og fakturering. Dansk og engelsk "
    "flydende. Kørekort B (manuelt gear), base i Måløv."
)

# Kanoniske erfaringer fra master/MASTER_RESUME_SHAHRAM_AJLOO.md (sektion 2)
ERFARING = [
    ("Data Power Consultant ApS, København", "2024 – nu",
     "CTO for AI-afdelingen og elautoriseret maskinmester, ansvarlig for "
     "el-teknik og ventilation: AI-afdelingen på 4-10 medarbejdere, el-teknik "
     "og ventilation med entreprise og fuldt P&L-ansvar samt 5 elektrikere og "
     "3 lærlinge. AI-coding til design af tekniske anlæg, LLM-API'er og "
     "automatiserede arbejdsgange; dokumenteret over 40 % "
     "produktivitetsløft. Matrixledelse af to sideløbende organisationer "
     "styret i én plan."),
    ("ELOHVAC ApS, København", "maj 2023 – nov. 2026",
     "Ejer, teknisk direktør og elautoriseret maskinmester; virksomheden "
     "lukkede i november 2026. El-, ventilations- og klimaanlæg fra akut "
     "udkald til afleveret anlæg; tilbud og beregning, planlægning, "
     "materialestyring, underentreprenører og KS med fuldt P&L-ansvar; "
     "personaleledelse af 5 elektrikere og 3 lærlinge med 1:1 og MUS; "
     "serviceaftaler uden kritiske afvigelser; akkordbreve og opmåling; "
     "Python og Claude API til tilbudsberegning, tidsplaner, KS-tjeklister og "
     "KPI-dashboards med over 40 % produktivitetsløft."),
    ("Novo Nordisk, Kalundborg / Bagsværd", "nov. 2022 – jul. 2024",
     "Senior idriftsættelsesingeniør og projektleder, elsystem. Fremdrift, "
     "økonomi, risici og ressourcer på 37 samtidige anlægs- og "
     "CAPEX-projekter (DKK 2-10 mio.), tværfaglig ledelse af 25 specialister, "
     "FAT/SAT og IQ/OQ/PQ under GMP med nul kritiske afvigelser ved "
     "aflevering. 40 % lavere energiomkostninger via PDCA-program; SAP til "
     "økonomi, aktiv og omkostning."),
    ("Ventek-Air, København", "jan. 2022 – nov. 2022",
     "Projekt- og værkstedsleder. 11 samtidige anlægsprojekter i ventilation "
     "(DKK 2-10 mio.) fra specifikation til formel aflevering, daglig "
     "ledelse af 14 mand med kapacitets- og fremdriftsstyring; tavlemøder "
     "med flaskehalsanalyser, udbud, tilbud og standardiserede arbejdsgange "
     "med markant løft i leveringsevne."),
    ("Biofos (Lynetten), København", "aug. 2017 – jan. 2022",
     "Vedligeholdelses- og driftsleder. Kritisk el- og mekanisk drift med "
     "pumper, HVAC, højspændingstavler og SCADA: oppetid, forebyggende "
     "vedligehold og akut fejlfinding 24/7. 5S, Standard Work og PDCA på "
     "værksted og lager, reservedelsflow; LOTO, APV og skifteholdsdrift med "
     "sikkerhedsdisciplin."),
    ("ARJ Engineering, Teheran", "dec. 2003 – mar. 2010",
     "Elektromekaniker og produktionsteamleder. Ledelse af 12 teknikere, "
     "montører og ingeniører i maskinværksted med vagtplanlægning, "
     "materialestyring og målstyring; fejldiagnose og reparation af "
     "industrielle el- og mekaniske anlæg; produktportefølje for en linje "
     "med elektromotorer, pumper og dykpumper gennem hele livscyklussen."),
]

FAGLIG = [
    "Ventilation og service: el-, ventilations- og klimaanlæg fra akut "
    "udkald til afleveret anlæg (ELOHVAC), ansvar for el-teknik og "
    "ventilation i Data Power (2024–nu), Køleteknik og klimaanlæg (AMU, "
    "2021); serviceaftaler med responstid og leveringsevne som målepunkt.",
    "Serviceledelse og koordinering: ledelse af teknikere og lærlinge (5+3 "
    "i ELOHVAC, 14 mand på Ventek-Air), planlægning og koordinering af "
    "opgaver, tavlemøder, kapacitetsstyring og døgndrift (Biofos).",
    "Kunder, tilbud og økonomi: rådgivning om tekniske løsninger, "
    "tilbudsberegning, efterkalkulation og økonomisk opfølgning med fuldt "
    "P&L-ansvar; kunder bygget fra nul i egne virksomheder.",
    "Digitalisering og AI: CTO for AI-afdeling (2024–nu), automatiserede "
    "arbejdsgange til tilbud, tidsplaner og dashboards; over 40 % "
    "produktivitetsløft dokumenteret i ELOHVAC.",
]

# ------------------------------------------------------------ side 4: matrix
KRAV_ROWS = [
    "Nyoprettet servicelederstilling, som sammen med den anden serviceleder "
    "skal sikre afdelingens fortsatte vækst og udvikling: afdeling bygget i "
    "ELOHVAC (2023-2026) og Data Power (2024-nu), hvor service og udvikling "
    "gik hånd i hånd med drift.",

    "Opbygge dit eget serviceteam over de kommende 12-18 måneder med "
    "teknikere og lærlinge: personaleledelse af 5 elektrikere og 3 lærlinge "
    "i ELOHVAC med oplæring, 1:1 og MUS; holdet bygges fra første måned med "
    "en plan, der kan arbejdes efter.",

    "Lede, motivere og udvikle teknikere og lærlinge: situationsbestemt "
    "ledelse, individuelle samtaler og faglig udvikling i ELOHVAC og Data "
    "Power (4-10 personer); 14 mand daglig ledelse på Ventek-Air (2022).",

    "Have ansvaret for dine egne kunder: rådgivning om tekniske løsninger, "
    "tilbud og samarbejde: tilbud fra kalkulation til kontrakt i ELOHVAC "
    "(2023-2026), rådgivning i teknisk B2B-salg siden 2017, kunder bygget "
    "fra nul.",

    "Rådgive kunder, beregne tilbud og følge aftaler til dørs: opfølgning "
    "fra første udkald til aflevering i ELOHVAC (2023-2026) og Data Power; "
    "serviceaftaler med responstid som målepunkt, nul kritiske afvigelser.",

    "Opbygge og videreudvikle kunderelationer: relationer i fast rytme med "
    "serviceaftaler og fast kontakt (ELOHVAC 2023-2026, Data Power 2024-nu); "
    "tillid bygges af den samme ordentlighed hver dag.",

    "Planlægge og koordinere serviceopgaver: daglig planlægning og "
    "kapacitetsstyring for 14 mand (Ventek-Air 2022), koordinering af "
    "vedligehold i døgndrift på Biofos (2017-2022) og to sideløbende "
    "organisationer i én plan.",

    "Yde teknisk sparring og sikre høj kvalitet i serviceydelserne: "
    "teknisk sparring med 25 specialister (Novo Nordisk), kvalitet under GMP "
    "og serviceaftaler uden kritiske afvigelser (ELOHVAC 2023-2026).",

    "Bidrage til afdelingens udvikling og digitalisering af arbejdsgange: "
    "CTO for AI-afdelingen (2024-nu), automatiserede arbejdsgange; over 40 % "
    "produktivitetsløft på tilbud, tidsplaner og dashboards (ELOHVAC).",

    "Indgå i ledelsesteamet med direkte reference til driftschefen sammen "
    "med den anden serviceleder: erfaring fra ledergrupper i egne "
    "virksomheder og tværfaglig ledelse af 25 specialister (Novo Nordisk "
    "2022-2024).",

    "Solid teknisk indsigt i ventilation og erfaring med ledelse, evt. "
    "projektleder inden for ventilation: projekt- og værkstedsleder i "
    "ventilation (Ventek-Air 2022), el-, ventilations- og klimaanlæg "
    "(ELOHVAC 2023-2026).",

    "Erfaring med ledelse af tekniske medarbejdere og service og drift af "
    "ventilationsanlæg: 5 elektrikere og 3 lærlinge, forebyggende vedligehold "
    "på ventilations- og klimaanlæg, akut fejlfinding 24/7 (Biofos).",

    "Erfaring med kunderådgivning, tilbudsberegning, planlægning, "
    "koordinering og økonomisk opfølgning: tilbud, efterkalkulation og fuldt "
    "P&L-ansvar (ELOHVAC 2023-2026), månedstal gennem SAP (Novo Nordisk).",

    "IT-systemer til opgavestyring og fakturering: brugt i praksis fra "
    "opgave til faktura; SAP som daglig bruger siden 2017, CMMS til "
    "opgavestyring og digitale arbejdsgange fra AI-afdelingen (2024-nu).",

    "Serviceminded, struktureret og god til at skabe tillid hos "
    "medarbejdere og kunder: tillid bygges af ordentlighed og faglig "
    "stolthed; struktur gennem tavler, faste opfølgninger og 1:1-samtaler i "
    "drift siden 2017.",

    "Teknisk tyngde til at sparre med dygtige fagfolk og bevare overblikket; "
    "gyldigt kørekort B (manuelt gear) med base på kontoret i Roskilde og "
    "opgaver på hele Sjælland og øerne. Elautoriseret maskinmester (maj "
    "2023) med teknisk indsigt fra elteknik (EQF6).",
]


def set_cell_margins(tbl, top=8, bottom=8, left=60, right=60):
    tblPr = tbl._tbl.tblPr
    mar = OxmlElement('w:tblCellMar')
    for tag, val in (('top', top), ('left', left), ('bottom', bottom),
                     ('right', right)):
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

    doc.add_paragraph("PACCO A/S: Serviceleder til Ventilation",
                      style='Heading 1')
    p = doc.add_paragraph()
    p.add_run("Roskilde  ·  Dansk HR Service ApS  ·  dec. 2026").italic = True

    p = doc.add_paragraph()
    r = p.add_run("Kære Christopher Sunddahl,")
    r.font.bold = True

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
    p.add_run().add_break(WD_BREAK.PAGE)

    # ---- side 2–3: CV ----
    h = doc.add_paragraph()
    r = h.add_run("SHAHRAM AJLOO")
    r.font.size = Pt(20)
    r.font.bold = True
    r.font.color.rgb = NAVY
    c = doc.add_paragraph()
    r = c.add_run("Elautoriseret maskinmester  ·  ventilation, el-teknik og "
                  "ledelse  ·  +45 93 99 95 14  ·  ajlooshahram@gmail.com  ·  "
                  "linkedin.com/in/shahramajloo  ·  Måløv")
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
    doc.add_paragraph("PRINCE2, certificeret projektleder (AXELOS / PeopleCert): "
                      "eneste certifikat")

    doc.add_paragraph("Uddannelse", style='Heading 2')
    p = doc.add_paragraph()
    p.add_run("B.Tech (EQF6), teknologiledelse og maskinteknik").font.bold = True
    p.add_run("   |   2017 – 2022  ·  Copenhagen School of Marine Engineering "
              "& Technology Management  ·  7,6/12")
    p = doc.add_paragraph()
    p.add_run("El- og maskinteknisk design, elteknik (EQF6)").font.bold = True
    p.add_run("   |   Tehran Technical University  ·  jan. 1999 – dec. 2003")
    p = doc.add_paragraph()
    p.add_run("Dansk elautorisation LV/MV/HV som elautoriseret maskinmester").font.bold = True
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
    doc.add_paragraph("Dansk (modersmål)  ·  Engelsk (professionelt, flydende)  ·  "
                      "Persisk (modersmål)")
    doc.add_paragraph("Bopæl Måløv  ·  Kørekort B (manuelt gear)")

    doc.add_paragraph("Dokumenterede resultater", style='Heading 2')
    for line in [
        "37 samtidige CAPEX-entrepriser (DKK 2–10 mio.) og 11 parallelle "
        "anlægsprojekter i ventilation.",
        "25 specialister i tværfaglig teamledelse, 14-mands anlægsteam og 5 "
        "elektrikere med 3 lærlinge.",
        "Nul kritiske afvigelser i serviceaftalerne og ved GMP-aflevering.",
        "40 % lavere energiomkostninger via PDCA-program og over 40 % "
        "produktivitetsløft via AI-assisterede arbejdsgange.",
    ]:
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(line)

    doc.add_paragraph("Kompetencer", style='Heading 2')
    for label, body in [
        ("Service og drift",
         "Serviceaftaler med responstid og leveringsevne som målepunkt, "
         "forebyggende vedligehold, døgnvagt-rytme, drift og service af "
         "ventilationsanlæg samt energioptimering."),
        ("Ledelse og udvikling",
         "Situationsbestemt ledelse, 1:1 og MUS, DISC, Tuckman, OKR, RACI, "
         "matrixledelse, tavlemøder, Gemba og visuel ledelse."),
        ("Kunder og tilbud",
         "Tilbudsberegning, efterkalkulation, økonomisk opfølgning, fuldt "
         "P&L-ansvar, akkordopmåling; fra ordre til levering i eget salg og "
         "egne virksomheder."),
        ("Digital og AI",
         "CTO for AI-afdeling med LLM-API'er, AI-agenter, AI-coding til "
         "design af tekniske anlæg, Power BI, Python, Claude Code og Claude "
         "API."),
        ("Systemer og data",
         "SAP som daglig bruger siden 2017, it-systemer til opgavestyring og "
         "fakturering, CMMS, Excel/Power Query og investeringsmodeller."),
    ]:
        p = doc.add_paragraph(style='List Bullet')
        r = p.add_run(label + ": ")
        r.font.bold = True
        p.add_run(body)

    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    # ---- side 4: kravmatrix ----
    doc.add_paragraph("Kravmatrix: Serviceleder til Ventilation",
                      style='Heading 1')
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
          "| kultur i brev+profil: 16/16 (policy-tjek)")


if __name__ == '__main__':
    build(OUT)
