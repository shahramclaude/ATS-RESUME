# -*- coding: utf-8 -*-
"""ChemoMetec A/S — Assisterende produktionsleder, Allerød: motiveret kort ansøgning + CV.

Dansk opslag -> DA dokument. Ét samlet DOCX,0 PDF,0 tabeller (K&L/Artelia-grenen,
godkendt ved #652/#654; opslaget beder om "CV og en kort ansøgning"). Dato fra
`date` (23. december2026). Frist22. januar2027.

Bruger-svar (23.12.2026): (1) Allerød = pendler (Måløv -> Gydevang43); (2)
tiltrædelse = hurtigst muligt; (3) instrument-/forbrugsproduktion = brug den
dokumenterede produktionserfaring (værksted ARJ12, ventilation Ventek14, pharma
Novo25, drift24/7 Biofos, el/ventilation ELOHVAC5+3) — INGEN instrument- eller
celletællingspåstand; oplæringsforløbet bærer "lær produkter/processer/
kvalitetssystem at kende"-delen ærligt.

Stil (style_guard 3/3 vs #493): register "Gulvet og rammerne", åbning H
(dagsforløbet), struktur "Mennesker, drift, teknik" (JD'ets egne tre). Undgår
#493's AC/"Butikkens energikort"/"Bruger -> måling -> tiltag -> drift".

Kultur (17) lever i brevprosa; krav (20) er opslagets egne linjer med >=110 tegn
dokumentation. BANNED (DA + dynamisk, ordgrænse). Policy: opgave/virksomhed-først
i åbningen. INTEL §288 skrevet. ATS-pitfall fra #491 respekteret: words-filen
bruger dokumentets præcise former (overblikket, kvalitetskravene, prioriterer).
"""
import os, re, subprocess, sys
from collections import Counter
from docx import Document
from docx.shared import Pt, Cm
from docx.oxml.ns import qn

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "Shahram Ajloo"
JOB_ID = "ChemoMetec_AssisterendeProduktionsleder"
DATE = "23. december 2026"  # fra `date`, IKKE systempromptens dato
OUT = os.path.join(ROOT, "output", f"Shahram_Ajloo_{JOB_ID}.docx")
JD_DIR = os.path.join(ROOT, "jd")

WORDS = [w.strip() for w in open(os.path.join(JD_DIR, f"{JOB_ID}_words.txt"), encoding="utf-8").read().split("\n") if w.strip()]
KRAV = [k.strip() for k in open(os.path.join(JD_DIR, f"{JOB_ID}_krav.txt"), encoding="utf-8").read().split("\n") if k.strip()]
KULTUR = [k.strip() for k in open(os.path.join(JD_DIR, f"{JOB_ID}_kultur.txt"), encoding="utf-8").read().split("\n") if k.strip()]

os.makedirs(os.path.dirname(OUT), exist_ok=True)

# ═══════════════════════════════════════════════════════════════════════════
# 1. FORBUD (DA, ordgrænse — "bæredygtighed" må ikke fange "dygtig")
# ═══════════════════════════════════════════════════════════════════════════
BANNED = ["ambitiøs", "synergi", "pioner", "passion for", "gården der aldrig sover",
          "dedikeret", "værdidrevet", "håndslag", "teamplayer", "proaktiv",
          "struktureret personlighed", "engageret medarbejder", "dygtig", "bæredygtig",
          "robust", "skarp", "hårdtarbejdende", "elsker at knokle", "MT Højgaard",
          "dynamisk"]

# ═══════════════════════════════════════════════════════════════════════════
# 2. ADRESSE / EMNE (navngiven kontakt fra opslaget; emne uden tankestreg)
# ═══════════════════════════════════════════════════════════════════════════
ADDRESS = ["ChemoMetec A/S",
           "Gydevang 43",
           "3450 Allerød"]
EMNE = "Ansøgning: Assisterende Produktionsleder hos ChemoMetec"

# ═══════════════════════════════════════════════════════════════════════════
# 3. BREV (Åbning H: dagsforløbet — opgave/virksomhed-først, ikke kandidat-først)
# ═══════════════════════════════════════════════════════════════════════════
OPENING = [
    "En dag som assisterende produktionsleder på Gydevang har en rytme, jeg kender: "
    "produktionen skal levere til tiden og i den rette kvalitet, aftalerne skal "
    "holdes, og overblikket skal bevares, mens meget sker på én gang. Jeg har levet "
    "med den rytme i årevis som værksteds- og projektleder, driftsleder og med "
    "drifts- og personaleansvar i egen virksomhed: på gulvet, tæt på medarbejderne, "
    "med opfølgning på mål og resultater som den faste takt. ChemoMetec søger "
    "produktionschefens højre hånd, og I lægger mere vægt på kompetencer og det "
    "rette match end på erfaring fra en lignende stilling; det passer, fordi den "
    "rolle, jeg har øvet mig i, netop er mennesker, drift og teknik i én og samme "
    "hverdag.",
]

SECTIONS = [
    ("Mennesker", [
        "Mennesker først: som assisterende produktionsleder hjælper du "
        "produktionschefen med den daglige ledelse, og det er præcis den del, jeg "
        "har gjort mest, med fokus på motivation, effektivitet og klare "
        "forventninger i et hold, der ved, hvad der gælder. Jeg har ledet 14 mand i "
        "ventilationsprojekter, 12 i et maskinværksted, 5 elektrikere med 3 lærlinge "
        "og 25 specialister i matrix på Novo Nordisk, og jeg har gjort det med 1:1, "
        "MUS og situationsbestemt ledelse som faste værktøjer. Hos ChemoMetec er der "
        "højt tempo og korte beslutningsveje, og I tilbyder en lederrolle med reelt "
        "ansvar, hvor du arbejder med både mennesker, drift og teknik, og det er "
        "præcis de betingelser, jeg arbejder bedst under. Jeg stiller krav til mig "
        "selv og til andre, jeg smøger selv ærmerne op, når noget skal løses, og jeg "
        "ser, hvad der skal gøres, og handler uden at vente på at blive bedt om det. "
        "Jeg kommunikerer klart og ligefremt på både dansk og engelsk, jeg er "
        "struktureret og bevarer overblikket, når meget sker på én gang, og jeg "
        "følger opgaverne til dørs, når der er fart på. Jeg arbejder bedst med "
        "frihed under ansvar i en kultur, der er baseret på at være agile og "
        "løsningsorienterede, og jeg sætter de klare forventninger, der gør friheden "
        "mulig; en uformel og afslappet atmosfære er også der, jeg yder mest. Og så "
        "tager jeg oplæringen alvorligt: et grundigt oplæringsforløb, hvor jeg lærer "
        "produkter, processer og kvalitetssystem at kende, helt ned i, hvordan "
        "instrumenterne fungerer, er ikke en byrde for mig, men måden, jeg kan sætte "
        "de tydelige rammer på.",
    ]),
    ("Drift", [
        "Drift er den anden halvdel: sammen med produktionschefen er ansvaret, at I "
        "leverer til tiden og i den rette kvalitet, og jeg har stået med det ansvar "
        "før. På 11 samtidige anlægsprojekter fra specifikation til formel "
        "aflevering styrrede jeg kapacitet og fremdrift, så opgaverne aldrig stod "
        "stille i kø, og jeg planlægger og prioriterer produktionen, så leveringen "
        "holder. Daglige tavlemøder, flaskehalsanalyser og standardiserede "
        "arbejdsgange med markant løft i leveringsevne er min hverdag fra "
        "Ventek-Air, og opfølgning på produktivitet, mål og resultater kører jeg "
        "via KPI'er i dashboards, jeg selv bygger. Kapacitetsplanlægning og budget "
        "har jeg siddet med fra begge sider: fuldt P&L-ansvar i egen virksomhed, "
        "kapacitetsstyring i projekterne og månedsrapportering til ledelsen sammen "
        "med engineering, indkøb og anlæg på Novo Nordisk, og samarbejdet med "
        "logistikchefen ville være en naturlig del af det hold. Optimering af "
        "processer og arbejdsgange gør jeg, når noget gentager sig: 5S, Standard "
        "Work, PDCA og SMED har jeg brugt til at standardisere værksted og lager, og "
        "jeg følger op, til forbedringen sidder i hverdagen.",
    ]),
    ("Teknik", [
        "Teknik og kvalitet er den tredje del: jeg sikrer, at produktionen lever op "
        "til kvalitetskravene, som jeg har gjort under GMP-, FDA- og "
        "EMA-afleveringer på Novo Nordisk med FAT, SAT, IQ/OQ/PQ og nul kritiske "
        "afvigelser, og jeg følger afvigelser til dørs, til de er lukket. "
        "Samarbejdet med QC, PE, indkøb, service og udvikling kender jeg fra den "
        "anden side af bordet: kvalitetsfunktion, tekniske afdelinger, leverandører "
        "og service har været faste partnere i alle mine roller, og jeg ved, at de "
        "aftaler, der bliver indgået på gulvet, er dem, der holder. Jeg er uddannet "
        "ingeniør med teknologiledelse og maskinteknik samt el- og maskinteknisk "
        "design i bagagen, og min produktionstekniske erfaring kommer fra "
        "værksted, ventilationsprojekter, pharma-anlæg og kritisk drift 24/7; den "
        "base bringer jeg, og resten lærer jeg hos jer. Jeg smøger ærmerne op ved "
        "maskinen, når det er det, der skal til, og jeg fejlfinder på industrielle "
        "anlæg med rodårsagsanalyse og korrigerende handlinger, før noget gentager "
        "sig. Og så er der det, I selv skriver: I lægger mere vægt på kompetencer og "
        "det rette match end på erfaring fra en lignende stilling. Jeg søger, fordi "
        "jeg kan det, der skal til i hverdagen: ledelse, planlægning, kvalitet og "
        "optimering, og fordi jeg lærer nye produkter hurtigt, når nogen viser mig, "
        "hvordan de fungerer.",
    ]),
]

CLOSING = [
    "ChemoMetec er globalt førende producent af udstyr til celletælling og "
    "celleanalyse, I oplever markant vækst mod ambitionen om at blive den førende "
    "leverandør inden for Life Science, og jeres instrumenter og forbrugsvarer "
    "leverer pålidelige og ensartede data til tusindvis af kunder inden for "
    "bioteknologi, medicinalindustrien og akademisk forskning; alt sammen udviklet, "
    "produceret og testet i Danmark med præcision i alle led og faglig ekspertise. "
    "Der er kort vej fra tanke til handling hos jer, og det er sådan, jeg også "
    "gerne vil arbejde. Jeg bor i Måløv, pendler til Allerød og kan tiltræde "
    "hurtigst muligt; fristen er 22. januar 2027, og jeg ser frem til at høre fra "
    "dig.",
]

# ═══════════════════════════════════════════════════════════════════════════
# 4. CV — seks kanoniske jobs (master §2, gen-læst23.12) + §3 uddannelse
# ═══════════════════════════════════════════════════════════════════════════
JOBS = [
    ("Data Power Consultant ApS · København", "2024 – nu (sideløbende med ELOHVAC)",
     "CTO for AI-afdelingen og elautoriseret maskinmester, ansvarlig for el-teknik og ventilation",
     ["Ansvarlig for AI- og AI coding-afdelingen med4-10 personer og for hele den el-tekniske pakke fra ELOHVAC: entreprise med fuldt P&L-ansvar, personaleledelse af5 elektrikere og3 lærlinge samt akkord og opmåling",
      "Implementering af tekniske og industrielle applikationer for kunder: kravafdækning, arkitektur, datamodel, integration mod kundens systemer og idriftsættelse, afsluttet med dokumentation og overdragelse",
      "Kundeløsninger med LLM-API'er og AI-agenter fra proceskortlægning til produktionssat løsning, med måling på, om løsningen blev brugt i kundens hverdag",
      "AI som værktøj i ledelsesarbejdet: rapportering, beslutningsoplæg og KPI-analyse med samme struktur hver gang, så beslutningsgrundlaget lå klar, når mødet startede",
      "Matrixledelse med én samlet plan og skriftlige aftaler for to sideløbende organisationer; ELOHVAC kørte uafbrudt gennem hele perioden"]),
    ("ELOHVAC ApS · København", "maj 2023 – nov. 2026 (virksomheden lukket)",
     "Ejer, teknisk direktør og elautoriseret maskinmester",
     ["Entreprise- og projektstyring på el-, ventilations- og klimaanlæg med tilbud og beregning, planlægning, materialestyring, underentreprenører, KS og afleveringsdokumentation med fuldt P&L-ansvar",
      "Akkord og opmåling: akkordbreve, opmåling af udført arbejde, tildeling af akkord til sjak, regulering af mer- og mindrearbejde og opgørelse sammen med den, der udførte arbejdet",
      "Personaleledelse af5 elektrikere og3 lærlinge med daglig planlægning,1:1 og MUS, arbejdsmiljøopfølgning og situationsbestemt ledelse på skiftende byggepladser",
      "AI-værktøjer i Python og Claude API til tilbudsberegning, tidsplaner, KS-tjeklister og KPI-dashboards: dokumenteret produktivitetsløft over40 procent",
      "Sikkerhed og kvalitet med LOTO, APV og risikovurdering ved pladsopstart; nul kritiske afvigelser i serviceaftalerne"]),
    ("Novo Nordisk A/S · Kalundborg og Bagsværd", "nov. 2022 – jul. 2024",
     "Senior idriftsættelsesingeniør og projektleder, elsystem",
     ["37 samtidige anlægs- og CAPEX-projekter af2 til10 mio. kr. pr. styk: fremdrift, økonomi, risici og ressourcer sammen med engineering, indkøb og anlæg",
      "Tværfaglig ledelse af25 specialister; FAT/SAT og IQ/OQ/PQ under GMP/FDA/EMA uden kritiske afvigelser ved aflevering",
      "40 procent lavere energiomkostninger via PDCA-program, SAP ERP til økonomi, aktiv og omkostning og månedsrapportering til ledelse og bygherre",
      "El-tekniske anlæg med tavler og styring, UPS, ABA/ABV og PDS; fejlfinding med A3,5xHvorfor og Ishikawa"]),
    ("Ventek-Air · København", "jan. 2022 – nov. 2022", "Projekt- og værkstedsleder",
     ["Ledelse af14 mand i ventilationsprojekter med IT-systemer til opgavestyring og fakturering i hverdagen",
      "11 samtidige anlægsprojekter af2 til10 mio. kr. fra specifikation til formel aflevering med styring af kapacitet og fremdrift",
      "Udbud og tilbud, underentreprenører, aftalegrundlag, sikkerhedsdokumentation og afleveringspakker; daglige tavlemøder og flaskehalsanalyser"]),
    ("Biofos (Lynetten) · København", "aug. 2017 – jan. 2022",
     "Vedligeholdelses- og driftsleder",
     ["Kritisk el- og mekanisk drift24/7 med pumper, HVAC, højspændingstavler og SCADA: oppetid, forebyggende vedligehold og akut fejlfinding",
      "5S, Standard Work og PDCA på værksted og lager med reservedelsflow og lagerstyring",
      "Skifteholdsdrift med sikkerhedsdisciplin: LOTO, risikovurdering, APV og nærved-hændelser"]),
    ("ARJ Engineering · Teheran", "dec. 2003 – mar. 2010",
     "Elektromekaniker og produktionsteamleder",
     ["Ledelse af12 teknikere, montører og ingeniører i maskinværksted med vagtplanlægning, materialestyring og målstyring",
      "Fejldiagnose og reparation af industrielle el- og mekaniske anlæg med rodårsagsanalyse og korrigerende handlinger"]),
]

GROUPS = [
    ("Ledelse og mennesker",
     ["Tværfaglig ledelse af25 specialister på Novo Nordisk og daglig ledelse af14 mand i ventilationsprojekter",
      "Personaleledelse af5 elektrikere og3 lærlinge med1:1, MUS og situationsbestemt ledelse",
      "Produktionsteamledelse af12 i maskinværksted; opbygning af virksomhed og afdeling fra start",
      "Oplæring og kompetenceudvikling med tydelige rammer og klare forventninger"]),
    ("Produktion og drift",
     ["Kritisk drift24/7 med oppetid, forebyggende vedligehold og akut fejlfinding",
      "Kapacitets- og fremdriftsstyring på11 samtidige projekter; daglige tavlemøder og flaskehalsanalyser",
      "Standardiserede arbejdsgange med5S, Standard Work og SMED med markant løft i leveringsevne",
      "Værksted, lager og reservedelsflow; akkord og opmåling med opgørelse sammen med udfører"]),
    ("Kvalitet og teknik",
     ["FAT/SAT og IQ/OQ/PQ under GMP/FDA/EMA uden kritiske afvigelser ved aflevering",
      "ISO9001-baseret kvalitetsstyring med dokumenterede projekt- og procesaudits",
      "Rodårsagsanalyse: A3,5xHvorfor, Ishikawa og FMEA med korrigerende handlinger",
      "El-, maskin- og mekaniske anlæg: tavler, styring, HVAC, højspænding og ventilation"]),
    ("Styring og økonomi",
     ["Fuldt P&L-ansvar, tilbud og beregning, månedsrapportering til ledelse og bygherre",
      "Kapacitetsplanlægning og budget i tæt dialog med drift og logistik",
      "KPI-dashboards i Power BI; SAP ERP til økonomi, aktiv og omkostning",
      "PRINCE2: certificeret projektleder;30-60-90-dages plan og RACI"]),
    ("Digitalisering",
     ["AI-afdeling bygget fra proceskortlægning til produktionssatte løsninger",
      "Python og Claude API: dokumenteret produktivitetsløft over40 procent",
      "AI-assisteret ledelsesrapportering, beslutningsoplæg og KPI-analyse"]),
    ("Sprog",
     ["Dansk: modersmål (mundtligt og skriftligt)",
      "Engelsk: professionelt (arbejdssprog i internationale projekter)",
      "Persisk/farsi: modersmål"]),
]

UDDANNELSE = [
    "Elautoriseret maskinmester (LV/MV/HV) · Sikkerhedsstyrelsen · maj 2023",
    "B.Tech (EQF6), teknologiledelse og maskinteknik · Copenhagen School of Marine Engineering & Technology Management · 2017–2022 · karakter7,6/12",
    "El- og maskinteknisk design, elteknik (EQF6) · Tehran Technical University · januar1999 – december2003",
    "Køleteknik og klimaanlæg (AMU) · Mercantec ·2021",
    "HF med matematik og fysik · VUC ·2012–2017",
    "STCW: vagt i maskinrummet, udpegede sikkerhedsopgaver, skibssikkerhedsofficer, sikkerhedsbevidsthed og tankskib · Søfartsstyrelsen · 2021–2023",
    "PRINCE2: certificeret projektleder · AXELOS/PeopleCert",
]

# ═══════════════════════════════════════════════════════════════════════════
# 5. HJÆLPETFUNKTIONER
# ═══════════════════════════════════════════════════════════════════════════
def set_style(run, font="Calibri", size=11, bold=False, italic=False, color=None):
    run.font.name = font
    run._element.rPr.rFonts.set(qn("w:eastAsia"), font)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        from docx.shared import RGBColor
        run.font.color.rgb = RGBColor(*color)

def para(doc, text="", font="Calibri", size=11, bold=False, italic=False,
         align=None, space_after=6, space_before=0, color=None, line_spacing=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    if line_spacing:
        p.paragraph_format.line_spacing = line_spacing
    if align:
        p.alignment = align
    if text:
        r = p.add_run(text)
        set_style(r, font, size, bold, italic, color)
    return p

def hr(doc, color="D9D9D9", size=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(6)
    pPr = p._p.get_or_add_pPr()
    from docx.oxml import OxmlElement
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(size))
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), color)
    pbdr.append(bottom)
    pPr.append(pbdr)
    return p

def bullet(doc, text, size=10.5):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.left_indent = Cm(0.6)
    r = p.add_run(text)
    set_style(r, "Calibri", size)
    return p

# ═══════════════════════════════════════════════════════════════════════════
# 6. DOKUMENT
# ═══════════════════════════════════════════════════════════════════════════
doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21.0)
sec.page_height = Cm(29.7)
sec.top_margin = Cm(2.0)
sec.bottom_margin = Cm(1.8)
sec.left_margin = Cm(2.4)
sec.right_margin = Cm(2.4)

# ── Side 1: Ansøgning ──────────────────────────────────────────────────────
para(doc, NAME, font="Georgia", size=20, bold=True, space_after=0, color=(0x1F, 0x38, 0x64))
para(doc, "Produktions- og afdelingsleder · drift, mennesker og teknik · el- og maskinteknisk baggrund",
     size=10, italic=True, space_after=2, color=(0x59, 0x59, 0x59))
para(doc, "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv",
     size=10, space_after=4, color=(0x59, 0x59, 0x59))
hr(doc, "1F3864", 10)

for i, ln in enumerate(ADDRESS):
    para(doc, ln, size=10.5, space_after=0 if i < len(ADDRESS) - 1 else 4)
para(doc, DATE, size=10.5, space_after=8)
p = para(doc, space_after=8)
r = p.add_run("Emne: ")
set_style(r, "Calibri", 10.5, bold=True)
r = p.add_run(EMNE)
set_style(r, "Calibri", 10.5)

para(doc, "Kære Frederikke Hvidberg,", size=11, space_after=8)

for t in OPENING:
    para(doc, t, size=11, space_after=6, line_spacing=1.08)

for h2, sents in SECTIONS:
    para(doc, h2, font="Georgia", size=13, bold=True, space_before=8, space_after=3,
         color=(0x1F, 0x38, 0x64))
    for s in sents:
        para(doc, s, size=11, space_after=6, line_spacing=1.08)

for t in CLOSING:
    para(doc, t, size=11, space_after=8, line_spacing=1.08)

para(doc, "Venlig hilsen", size=11, space_after=14)
para(doc, NAME, font="Georgia", size=13, bold=True, space_after=0, color=(0x1F, 0x38, 0x64))
para(doc, "Bilag: Curriculum Vitae", size=9.5, italic=True, space_after=0,
     color=(0x59, 0x59, 0x59))

# ── Side 2+: CV ────────────────────────────────────────────────────────────
doc.add_page_break()
para(doc, "Curriculum Vitae", font="Georgia", size=17, bold=True, space_after=2,
     color=(0x1F, 0x38, 0x64))
hr(doc, "1F3864", 10)
para(doc, NAME, size=11.5, bold=True, space_after=0)
para(doc, "Ingeniør (EQF6) · projekt- og afdelingsleder · produktion, kvalitet og optimering",
     size=10, italic=True, space_after=6, color=(0x59, 0x59, 0x59))

for i, (place, period, title, bullets) in enumerate(JOBS):
    p = para(doc, space_after=0, space_before=6 if i else 2)
    r = p.add_run(place)
    set_style(r, "Calibri", 11, bold=True, color=(0x1F, 0x38, 0x64))
    r = p.add_run("   " + period)
    set_style(r, "Calibri", 9.5, italic=True, color=(0x59, 0x59, 0x59))
    para(doc, title, size=10.5, bold=True, space_after=2, space_before=0)
    for b in bullets:
        bullet(doc, b)

hr(doc)
para(doc, "Uddannelse", font="Georgia", size=12, bold=True, space_before=4, space_after=4,
     color=(0x1F, 0x38, 0x64))
for line in UDDANNELSE:
    bullet(doc, line)

hr(doc)
para(doc, "Kompetencer", font="Georgia", size=12, bold=True, space_before=4, space_after=4,
     color=(0x1F, 0x38, 0x64))
for gname, glines in GROUPS:
    p = para(doc, space_after=1, space_before=4)
    r = p.add_run(gname + ": ")
    set_style(r, "Calibri", 10.5, bold=True)
    r = p.add_run(" · ".join(glines))
    set_style(r, "Calibri", 10.5)

doc.save(OUT)
print(f"OK: {OUT}")

# ═══════════════════════════════════════════════════════════════════════════
# 7. GATES
# ═══════════════════════════════════════════════════════════════════════════
text = "\n".join(p.text for p in Document(OUT).paragraphs)
flat = text.lower()

def run_gate(script, *args):
    p = os.path.join(ROOT, "scripts", script)
    r = subprocess.run([sys.executable, p, *args], capture_output=True, text=True, cwd=ROOT)
    return (r.stdout + r.stderr).strip()

print("\n== humaniser ==")
h = run_gate("humaniser_check.py", OUT)
print("\n".join(h.split("\n")[:8]))

print("\n== ats ==")
ats_out = run_gate("ats_check.py", OUT, "--words-file",
                   os.path.join(JD_DIR, f"{JOB_ID}_words.txt"))
print(ats_out[-600:])

print("\n== kultur ==")
kv = [k for k in KULTUR if k.lower() in flat]
print(f"kultur: {len(kv)}/{len(KULTUR)}  mangler: {[k for k in KULTUR if k.lower() not in flat]}")

print("\n== krav (dokumentation >=110 tegn pr. krav) ==")
SENTS = re.split(r"(?<=[.:!?])\s+", text)
def evidens_tegn(k):
    kw = [w.lower() for w in re.findall(r"[A-Za-zÆØÅæøå0-9'-]{4,}", k)]
    return sum(len(s) for s in SENTS
              if any(w in s.lower() for w in kw))
missing = []
for k in KRAV:
    n = evidens_tegn(k)
    if n < 110:
        missing.append((n, k))
print(f"krav: {len(KRAV) - len(missing)}/{len(KRAV)} med >=110 tegn")
for n, k in missing:
    print(f"   TYND {n} tegn: {k[:90]}")

print("\n== banned (ordgrænse) ==")
hits = [b for b in BANNED if re.search(r"(?<![a-zæøå])" + re.escape(b.lower()) + r"(?![a-zæøå])", flat)]
print(f"banned hits: {hits}")

print("\n== dash ==")
bad = []
for m in re.finditer(r"(?<![\w])[–—‒‑‐](?![\w])", text):
    før = text[max(0, m.start() - 24):m.start()]
    efter = text[m.end():m.end() + 24]
    interval = re.search(r"\d", før) and re.search(r"(\d|nu\b|lukket)", efter)
    if not interval:
        bad.append((før, efter))
print(f"em/en-streger udenfor datointervaller: {len(bad)}")
for f, e in bad:
    print("   ", repr("…" + f + "·" + e + "…"))

print("\n== pages ==")
print(run_gate("estimate_pages.py", OUT).split("\n")[-1])

print("\n== style ==")
print(run_gate("style_guard.py", "--register", "Gulvet og rammerne",
               "--opening", "H", "--structure", "Mennesker, drift, teknik").split("\n")[-1])
