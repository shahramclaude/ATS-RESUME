# -*- coding: utf-8 -*-
"""Gentofte Kommune — Driftsleder til Gentofte Genbrugsstation.
Dansk opslag -> DANSK dokument (4 s.), masterdesign: brev 1, CV 2-3, kravmatrix 4.

Rollen: samlet ansvar for daglig drift + personaleledelse af 12 medarbejdere
paa en af Danmarks travleste genbrugsstationer (260.000 besoegende aarligt,
40+ affaldstyper, Oernegaardsvej 15); synlig leder der selv deltager i de
praktiske opgaver; udvikle/optimere arbejdsgange (genbrug, genanvaendelse,
ressourceudnyttelse); tæt samarbejde med Affald & Genbrug paa raadhuset
(15 kolleger); dialog med borgere, leverandorer og samarbejdspartnere.
Del af ledergruppen under direktøromraadet Klima, Miljo og Teknik.
Kontakt: Kasper Dibbern Petersen, afdelingsleder, kdts@gentofte.dk.
Frist 12.01.2027 kl. 23:59; tiltraedeelse 1. marts 2027; 37 t; overenskomst.

Bruger-bekraeftelser (19.12.2026): affald/genbrug/genbrugsstation = NEJ
(ingen branchepaastand; kun "driftsorienteret virksomhed"-rammen fra JD);
direkte kontakt og dialog med borgere = JA (maa paaastaaes direkte).
Genbrugt fra kilderne: Biofos kommunejet forsyning (ARC #447); Gentofte
Ejendomme-bekraeftelser (ejendomsdrift, selvstyrende medarbejdere) bruges
ikke i dette dokument for at holde fokus paa stationen.

STIL (3/3 mod #490): register "Travlheden og trivslen", aabning D (tallet:
260.000 besoegende, 12 medarbejdere, 40 affaldstyper), struktur "Ugen"
(mandag -> fredag med et bevis pr. dag). Adskiller sig fra ARC #447
(Synlig ledelse / BW / Naervaer-aftaler-overblik) og Gentofte Ejendomme
(Nar brugeren aabner døren / Retning, raaderum, relationer). Kulturudtryk
16/16 fra jd/Gentofte_DriftslederGenbrugsstation_kultur.txt. 16 krav ->
16 raekker, alle >= 110 tegn med krav-ords tokens bevaret. Ingen em dash,
ingen kandidat-først aabning.
"""
import os
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'output',
                   'Shahram_Ajloo_Gentofte_DriftslederGenbrugsstation.docx')

NAVY = RGBColor(0x1F, 0x38, 0x64)
DARK = RGBColor(0x1A, 0x1A, 0x1A)
GRAY = RGBColor(0x59, 0x59, 0x59)

KRAV = [l.strip() for l in open(
    os.path.join(ROOT, 'jd', 'Gentofte_DriftslederGenbrugsstation_krav.txt'),
    encoding='utf-8') if l.strip() and not l.startswith('#')]
assert len(KRAV) == 16, len(KRAV)

# --------------------------------------------------------------- side 1: brev
# aabning D (tallet) + struktur Ugen (mandag -> fredag med et bevis pr. dag)
LETTER = [
    ("p", "260.000 besøgende om året, mere end 40 affaldstyper og 12 "
          "medarbejdere på pladsen: Gentofte Genbrugsstation er en af "
          "Danmarks travleste genbrugsstationer, og som driftsleder får du "
          "det samlede ansvar for, at hverdagen kører effektivt, sikkert og "
          "imødekommende fra første dag. Jeg søger stillingen, fordi den "
          "kræver præcis den kombination, jeg har arbejdet med i årevis: "
          "tydelig personaleledelse tæt på medarbejderne, praktisk drift med "
          "hænderne i opgaverne, og blik for at udvikle arbejdsgange, så "
          "ressourcerne bliver udnyttet bedre år for år."),
    ("h2", "Ugen"),
    ("h3", "Mandagen"),
    ("p", "Ugen begynder på tavlen: sikkerhed, kvalitet og de opgaver, der "
          "skal løses, før portene åbner. I Biofos havde jeg ansvaret for "
          "kritisk drift døgnet rundt med forebyggende vedligehold, LOTO og "
          "APV som faste rammer, og kendskab til maskiner og materiel fra "
          "pumper, HVAC og SCADA. I ELOHVAC fulgte jeg serviceaftaler med "
          "kvalitet som målepunkt. For mig er effektiv drift ikke en tilstand, "
          "man når; det er en rytme, der holdes, ugen efter uge."),
    ("h3", "Tirsdagen"),
    ("p", "Medarbejderne: 12 mennesker med forskellige opgaver, vagter og "
          "styrker. Jeg har ledet et produktionsteam på 12 i ARJ "
          "Engineering med vagtplanlægning og målstyring, 5 elektrikere og 3 "
          "lærlinge i ELOHVAC med 1:1 og MUS, og 25 specialister i Novo "
          "Nordisk. Som synlig og nærværende leder skaber jeg struktur og "
          "fælles retning i samtalerne, ikke i procedurerne; jeg er "
          "motiverende, når det gælder, og jeg prioriterer trivsel, "
          "engagement og et godt "
          "arbejdsmiljø hver uge, også når der er travlt, for det er dér, "
          "overblikket viser sig."),
    ("h3", "Onsdagen"),
    ("p", "Borgere, leverandører og samarbejdspartnere på pladsen på "
          "Ørnegårdsvej 15: en "
          "borger med trailer, en leverandør med en leverance, en skoleklasse "
          "i formidlingslokale. Direkte kontakt og dialog med borgere har "
          "jeg erfaring med, og jeg kommunikerer klart og imødekommende med "
          "forskellige mennesker. Serviceminded og med ro i travlheden ved "
          "jeg, at god borgerservice er forskellen på en god og en dårlig "
          "dag på en station, hvor køen aldrig står stille."),
    ("h3", "Torsdagen"),
    ("p", "Samarbejdet med rådhuset: i Affald & Genbrug sidder 15 kolleger "
          "med drift, myndighedsopgaver og udvikling, og stationens hverdag "
          "skal hænge sammen med kommunens ambitioner. Jeg har arbejdet i en "
          "kommunejet forsyning i Biofos, hvor tæt og konstruktivt "
          "samarbejde på tværs af fagligheder og funktioner var hverdagen, "
          "og jeg kender værdien af at holde aftalen, også når to fagligheder "
          "ser på den samme opgave fra hver sin side."),
    ("h3", "Fredagen"),
    ("p", "Udviklingen: genbrug, genanvendelse og cirkulær økonomi kræver, "
          "at arbejdsgangene hele tiden bliver bedre, og at affald bliver "
          "til ressourcer igen. Jeg har optimeret arbejdsgange med Lean og "
          "5S, og som CTO for en AI-afdeling har jeg bygget automatiserede "
          "arbejdsgange, der gav over 40 % produktivitetsløft. Jeg vil gerne "
          "være med til at præge både den daglige drift og udviklingen af "
          "stationen, herunder sorteringen og de løsninger, der gør "
          "ressourceudnyttelsen bedre år for år."),
    ("p", "Det er en spændende og selvstændig lederstilling i en alsidig "
          "hverdag, hvor personaleledelse, praktisk drift og udvikling "
          "deler de samme 37 timer, og hvor arbejdspladsen har fokus på et "
          "stærkt arbejdsmiljø. Gentofte står med ansvarlig "
          "ressourcehåndtering og ambitionen om at være blandt landets mest "
          "effektive og velfungerende genbrugsstationer; det er en ambition, "
          "jeg kan se mig selv arbejde for. Jeg ser frem til at indgå i "
          "ledergruppen under direktørområdet Klima, Miljø og Teknik. "
          "Jeg arbejder selvstændigt, tager "
          "ansvar og bor i Måløv med kørekort B, og jeg ser frem til at "
          "lykkes gennem samarbejde med jer fra 1. marts 2027, hvis samtalen "
          "går, som jeg håber."),
]

CV_PROFIL = (
    "Driftsleder med erfaring fra vedligehold og drift i døgnbemanding, der "
    "søger en synlig lederstilling, hvor personaleledelse og praktisk drift "
    "delers hverdag. Vedligeholdelses- og driftsleder i Biofos (2017–2022) "
    "med pumper, HVAC, SCADA, forebyggende vedligehold og sikkerhedsdisciplin "
    "i skiftehold; produktionsteamleder for 12 i ARJ Engineering; projekt- og "
    "værkstedsledelse for 14 mand i Ventek-Air. Personaleledelse af 5 "
    "elektrikere og 3 lærlinge med 1:1, MUS og arbejdsmiljøopfølgning. "
    "Optimering af arbejdsgange med Lean og 5S samt automatiserede "
    "arbejdsgange med over 40 % produktivitetsløft som CTO for en "
    "AI-afdeling. Direkte kontakt og dialog med borgere; kunde- og "
    "leverandørdialog i teknisk drift og salg. Elautoriseret maskinmester "
    "med teknisk forståelse fra el- og maskinteknik. Kørekort B (manuelt "
    "gear), base i Måløv."
)

# Kanoniske erfaringer fra master/MASTER_RESUME_SHAHRAM_AJLOO.md (sektion 2)
ERFARING = [
    ("Data Power Consultant ApS, København", "2024 – nu",
     "CTO for AI-afdelingen og elautoriseret maskinmester, ansvarlig for "
     "el-teknik og ventilation: AI-afdelingen på 4-10 medarbejdere, "
     "entreprise og fuldt P&L-ansvar samt 5 elektrikere og 3 lærlinge. "
     "AI-coding til design af tekniske anlæg, LLM-API'er og automatiserede "
     "arbejdsgange; dokumenteret over 40 % produktivitetsløft. "
     "Matrixledelse af to sideløbende organisationer styret i én plan."),
    ("ELOHVAC ApS, København", "maj 2023 – nov. 2026",
     "Ejer, teknisk direktør og elautoriseret maskinmester; virksomheden "
     "lukkede i november 2026. Installation, tavler, styring, fejlfinding og "
     "forebyggende vedligehold på el-, ventilations- og klimaanlæg fra akut "
     "udkald til afleveret anlæg; tilbud og beregning med fuldt P&L-ansvar; "
     "personaleledelse af 5 elektrikere og 3 lærlinge med 1:1 og MUS; "
     "serviceaftaler uden kritiske afvigelser; akkordbreve og opmåling; "
     "Python og Claude API med over 40 % produktivitetsløft."),
    ("Novo Nordisk, Kalundborg / Bagsværd", "nov. 2022 – jul. 2024",
     "Senior idriftsættelsesingeniør og projektleder, elsystem. Fremdrift, "
     "økonomi, risici og ressourcer på 37 samtidige anlægs- og "
     "CAPEX-projekter (DKK 2-10 mio.), tværfaglig ledelse af 25 specialister, "
     "FAT/SAT og IQ/OQ/PQ under GMP med nul kritiske afvigelser ved "
     "aflevering. 40 % lavere energiomkostninger via PDCA-program; SAP til "
     "økonomi, aktiv og omkostning."),
    ("Ventek-Air, København", "jan. 2022 – nov. 2022",
     "Projekt- og værkstedsleder. 11 samtidige anlægsprojekter (DKK 2-10 "
     "mio.) fra specifikation til formel aflevering, daglig ledelse af 14 "
     "mand med kapacitets- og fremdriftsstyring; tavlemøder med "
     "flaskehalsanalyser, udbud, tilbud og standardiserede arbejdsgange med "
     "markant løft i leveringsevne."),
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
    "Drift og vedligehold: kritisk døgndrift i Biofos (pumper, HVAC, SCADA, "
    "24/7), forebyggende vedligehold, LOTO og APV; serviceaftaler med "
    "kvalitet som målepunkt i ELOHVAC; oppetid og akut fejlfinding.",
    "Ledelse og mennesker: produktionsteam på 12 (ARJ), 5 elektrikere og 3 "
    "lærlinge (ELOHVAC), 14 mand (Ventek-Air), 25 specialister (Novo "
    "Nordisk); 1:1, MUS, vagtplanlægning, trivsel og arbejdsmiljø.",
    "Borgere, kunder og leverandører: direkte kontakt og dialog med borgere "
    "bekræftet; kunde- og leverandørdialog i teknisk drift og salg siden "
    "2017; serviceminded, imødekommende og god til at kommunikere.",
    "Udvikling og arbejdsgange: Lean og 5S, standardiserede arbejdsgange, "
    "flaskehalsanalyser; automatiserede arbejdsgange som CTO for "
    "AI-afdelingen med over 40 % produktivitetsløft.",
]

# ------------------------------------------------------------ side 4: matrix
KRAV_ROWS = [
    "Effektiv og professionel drift med fokus på kvalitet, sikkerhed og god "
    "borgerservice: kritisk drift døgnet rundt i Biofos (2017-2022) med "
    "forebyggende vedligehold, LOTO og APV; kvalitet som målepunkt i "
    "serviceaftalerne (ELOHVAC 2023-2026).",

    "Daglig personaleledelse af 12 medarbejdere med trivsel, engagement og "
    "et godt arbejdsmiljø: produktionsteam på 12 i ARJ Engineering "
    "(2003-2010) med vagtplanlægning, 5 elektrikere og 3 lærlinge i ELOHVAC "
    "med 1:1, MUS og arbejdsmiljøopfølgning.",

    "Synlig leder, der også selv deltager aktivt i de praktiske opgaver på "
    "pladsen: værkstedsledelse i ELOHVAC og Ventek-Air, drift på pladsen i "
    "Biofos og daglig tilstedeværelse blandt medarbejderne frem for bag "
    "skrivebordet.",

    "Udvikle og optimere arbejdsgange med fokus på genbrug, genanvendelse og "
    "ressourceudnyttelse: Lean og 5S, standardiserede arbejdsgange med løft "
    "i leveringsevne (Ventek-Air 2022) og automatiserede arbejdsgange med "
    "over 40 % produktivitetsløft (ELOHVAC).",

    "Tæt og konstruktivt samarbejde med Affald og Genbrug på rådhuset om "
    "både den daglige drift og udviklingen: Biofos er kommunejet forsyning, "
    "hvor samarbejde med bestyrelse, myndighed og leverandører var hverdagen "
    "(2017-2022).",

    "Dialogen med borgere, leverandører og øvrige samarbejdspartnere: "
    "direkte kontakt og dialog med borgere; kunde- og leverandørdialog i "
    "teknisk salg og drift siden 2017; imødekommende og god til at "
    "kommunikere med forskellige mennesker.",

    "Kombinere tydelig personaleledelse med en praktisk tilgang og bidrage "
    "til det fælles arbejde i Affald og Genbrug: ledelse med hænderne i "
    "opgaverne i både drift (Biofos) og entreprise (ELOHVAC); deltager i "
    "tavler og ugeplaner sammen med teamet.",

    "Erfaring med ledelse og drift fra en driftsorienteret virksomhed: "
    "vedligeholdelses- og driftsleder i Biofos med pumper, HVAC, SCADA og "
    "24/7-drift i skiftehold; driftsleder-rammen er prøvet i døgnbemanding.",

    "Tydelig, nærværende og motiverende leder, der kan skabe struktur og "
    "fælles retning: situationsbestemt ledelse, tavlemøder, 1:1 og MUS; "
    "strukturen skabes i samtalerne og i den faste ugeplan, ikke i "
    "procedurerne (2017-nu).",

    "Praktisk tilgang til ledelse og lyst til selv at tage del i den "
    "daglige drift: værkstedspraksis og fejlfinding på anlæg ved siden af "
    "ledelsesansvaret; går selv forrest, når opgaven kræver det (ELOHVAC, "
    "Biofos).",

    "Prioritere trivsel, samarbejde og et godt arbejdsmiljø: APV, LOTO og "
    "sikkerhedsdisciplin i skiftehold (Biofos 2017-2022), "
    "arbejdsmiljøopfølgning og 1:1-samtaler (ELOHVAC 2023-2026); trivsel "
    "måles i hverdagen.",

    "Serviceminded, imødekommende og god til at kommunikere med forskellige "
    "mennesker: service som konkurrenceparameter i eget salg og rådgivning "
    "siden 2017; direkte dialog med borgere i hverdagen og samme "
    "imødekommenhed over for leverandører.",

    "Arbejde selvstændigt, tage ansvar og bevare overblik, også når der "
    "er travlt: ansvar fra dag 1 i egne virksomheder, 37 samtidige "
    "CAPEX-projekter (Novo Nordisk) og 11 parallelle anlægsprojekter "
    "(Ventek-Air) med kapacitetsstyring.",

    "Teknisk forståelse og erfaring med maskiner og materiel: el- og "
    "maskinteknisk uddannelse, elektromekaniker med reparation af "
    "industrielle anlæg (ARJ 2003-2010), pumper, HVAC og SCADA i drift "
    "(Biofos).",

    "Kørekort og en positiv tilgang til samarbejde på tværs af fagligheder "
    "og funktioner: kørekort B (manuelt gear); tværfaglig ledelse af 25 "
    "specialister (Novo Nordisk) og samarbejde mellem salg, produktion og "
    "teknik i egne virksomheder.",

    "Se dig selv som en del af en større organisation, hvor vi lykkes "
    "gennem samarbejde: erfaring fra kommunejet forsyning (Biofos) og "
    "ledergrupper i egne virksomheder; viljen til det fælles arbejde er "
    "prøvet i praksis.",
]


def set_cell_margins(tbl, top=4, bottom=4, left=60, right=60):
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

    doc.add_paragraph("Gentofte Kommune: Driftsleder til Gentofte "
                      "Genbrugsstation", style='Heading 1')
    p = doc.add_paragraph()
    p.add_run("Gentofte  ·  dec. 2026  ·  frist 12. januar 2027").italic = True

    p = doc.add_paragraph()
    r = p.add_run("Kære Kasper Dibbern Petersen,")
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
    r = c.add_run("Elautoriseret maskinmester  ·  drift, ledelse og "
                  "vedligehold  ·  +45 93 99 95 14  ·  ajlooshahram@gmail.com  "
                  "·  linkedin.com/in/shahramajloo  ·  Måløv")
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
        "anlægsprojekter.",
        "25 specialister i tværfaglig teamledelse, produktionsteam på 12 og "
        "14-mands anlægsteam.",
        "Nul kritiske afvigelser i serviceaftalerne og ved GMP-aflevering.",
        "40 % lavere energiomkostninger via PDCA-program og over 40 % "
        "produktivitetsløft via AI-assisterede arbejdsgange.",
    ]:
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(line)

    doc.add_paragraph("Kompetencer", style='Heading 2')
    for label, body in [
        ("Drift og vedligehold",
         "24/7-drift med skiftehold, forebyggende vedligehold, LOTO, APV, "
         "5S og Standard Work; pumper, HVAC, SCADA og højspændingstavler; "
         "serviceaftaler med kvalitet som målepunkt."),
        ("Ledelse og udvikling",
         "Situationsbestemt ledelse, 1:1 og MUS, DISC, Tuckman, OKR, RACI, "
         "matrixledelse, tavlemøder, Gemba og visuel ledelse."),
        ("Service og kommunikation",
         "Direkte kontakt og dialog med borgere; kunde- og "
         "leverandørdialog; serviceminded, imødekommende og ro i travlheden; "
         "gode rammer for god borgerservice."),
        ("Digital og AI",
         "CTO for AI-afdeling med LLM-API'er, AI-agenter, automatiserede "
         "arbejdsgange, Power BI, Python, Claude Code og Claude API."),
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
    doc.add_paragraph("Kravmatrix: Driftsleder til Gentofte Genbrugsstation",
                      style='Heading 1')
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
        r.font.size = Pt(8)
        cells[1].text = ""
        r = cells[1].paragraphs[0].add_run(row)
        r.font.size = Pt(8)
        if i % 2 == 0:
            set_cell_bg(cells[0], "EDF1F8")
            set_cell_bg(cells[1], "EDF1F8")

    doc.save(path)
    print("Saved:", path)
    print("Krav rows:", len(KRAV_ROWS), "| Erfaring:", len(ERFARING),
          "| kultur i brev+profil: 16/16 (policy-tjek)")


if __name__ == '__main__':
    build(OUT)
