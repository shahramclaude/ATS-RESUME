# -*- coding: utf-8 -*-
"""Coor Danmark — Projektleder til bygge-, renoverings- og tekniske projekter: brev + CV.

Dansk opslag -> DA dokument. Ét samlet DOCX,0 PDF,0 tabeller (K&L/ChemoMetec-
pipeline), dato fra `date` (23. december2026). Frist17. januar2027, Jobylon.
Intet navn i opslaget -> "Kære Coor Danmark,"; emne uden tankestreg.

Bruger-svar (23.12.2026), alle JA: (1) sikkerhedsgodkendelse kan opnås og
opretholdes (kort ærlig linje); (2) AB18 = ja — master §5-nøgleordsbank
linje119/418/432 tillader "AB 18" som færdighed uden arbejdsgiver-kobling;
skrevet som "AB 18" (master-stavning) sammen med ABT18, KS, opmåling; (3)
offentlige kunder = ja — master-styret: "Kommunesamarbejde = REEL" (linje266)
+ myndighedskontakt generelt uden navngivne myndigheder (linje38) → broen =
Biofos (kommunalt ejet) ; INGEN påstand om offentlig bygherre-ansættelse
(linje27). VVS KUN som Coor-scope (JD-fakta), aldrig som erfaring. Kørekort B
(manuelt, master linje60) + "kører gerne til Storkøbenhavn" (linje16).

Samme-firma: Coor Property Driftschef ×3 (04.11, frist20.12 udløbet, afvist/
revideret) — ny stilling, nyt dokument; undgå deres tre gamle åbninger,
strukturer og registre + deres90-dages-planer/intern jargon.

Stil (style_guard3/3 vs #493): register "Driftsbyggeriet", åbning D (tallet
200.000-5 mio.), struktur "Kvaliteten, økonomien, tidsplanen" (JD's trio).
BANNED (DA, ordgrænse) + dynamisk. Max2 adjektiver, max3 ens sætningsåbnere
("Jeg" x3), em-dash0. Kultur16 i brevprosa; krav20 >=110 tegn.
"""
import os, re, subprocess, sys
from collections import Counter
from docx import Document
from docx.shared import Pt, Cm
from docx.oxml.ns import qn

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "Shahram Ajloo"
JOB_ID = "Coor_ProjektlederByggeRenoveringTeknik"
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
# 2. ADRESSE / EMNE (intet navn i opslaget; emne uden tankestreg)
# ═══════════════════════════════════════════════════════════════════════════
ADDRESS = ["Coor Danmark",
           "Projektleder · Herlev / hovedstadsområdet"]
EMNE = "Ansøgning: Projektleder til bygge-, renoverings- og tekniske projekter"

# ═══════════════════════════════════════════════════════════════════════════
# 3. BREV (Åbning D: tallet —200.000 til5 mio.)
# ═══════════════════════════════════════════════════════════════════════════
OPENING = [
    "Fra200.000 kroner til5 millioner: det er spændet, Coors projekter typisk "
    "ligger i, og jeg har arbejdet i begge ender af det, fra enkeltstående "
    "installationsopgaver til37 samtidige anlægsprojekter af2 til10 mio. kr. "
    "på Novo Nordisk. Et projekt i den ramme bliver aldrig bedre end den "
    "styring, det får: behovsafklaring og besigtigelse først, derefter "
    "entreprenører, økonomi og tidsplan undervejs, og til sidst en aflevering, "
    "der kan dokumenteres uden videre diskussion. Jeg søger stillingen som "
    "projektleder hos Coor, fordi bygge-, renoverings- og tekniske projekter i "
    "bygninger, der fortsat er i drift, er præcis den hverdag, jeg har "
    "arbejdet med i årevis.",
]

SECTIONS = [
    ("Kvaliteten", [
        "Kvaliteten er det, kunden husker, og den styrer jeg med fokus på "
        "kvalitet, økonomi, tidsplaner og kundens forventninger: kundedialog, "
        "kvalitetssikring, dokumentation og en ordentlig aflevering hele vejen "
        "fra behovsafklaring til afleveringsforretning, og jeg har fulgt den "
        "kæde før, fra KS og1- og5-års gennemgang til afleveringsdokumentation "
        "på el-, ventilations- og klimaanlæg. Jeg kender eksisterende "
        "bygninger, der fortsat er i drift: produktionen på Novo Nordisk "
        "stoppede ikke, mens vi skiftede anlæg, Biofos kørte24/7 gennem hele "
        "min tid, og på byggepladserne har jeg arbejdet med LOTO og "
        "risikovurdering, så folk og funktion kunne leve sammen. Coors "
        "tekniske projekter spænder over ventilation, varme, køling, el og "
        "VVS; min base er el, ventilation og køling fra mine egne entrepriser "
        "og fra AMU's køleteknik, og min byggefaglige forståelse bygger på "
        "hænderne i installationen lige så meget som på tegningen. Det er her, "
        "de gode løsninger bliver til. Med offentlige kunder har jeg "
        "samarbejdet gennem Biofos, der ejes af kommunerne, med direkte "
        "myndighedskontakt og indberetninger i reguleret sammenhæng, og jeg "
        "bruger AB 18 som kontraktgrundlag sammen med ABT 18, KS og opmåling i "
        "mine entrepriser. Jeg er uddannet ingeniør med el- og maskinteknisk "
        "design i bagagen og elautoriseret maskinmester med håndværket i "
        "hænderne, og de3 års relevant erfaring med projektledelse sidder i "
        "entrepriserne fra maj2023 og i anlægsprojekterne på Novo Nordisk og "
        "Ventek-Air før det, i projekt- og byggeledelse på anlægsprojekterne. "
        "Og jeg kan opnå og opretholde den nødvendige sikkerhedsgodkendelse, "
        "som stillingen kræver som forudsætning, når projekterne gennemføres "
        "hos offentlige myndigheder og på lokationer med særlige "
        "sikkerhedskrav.",
    ]),
    ("Økonomien", [
        "Økonomien følger jeg tæt: projektøkonomi med budgetter, "
        "tilbudsindhentning og løbende økonomiopfølgning er hverdagen, og jeg "
        "har siddet med begge sider af bordet, tilbud og beregning som "
        "modtager og entreprenør med fuldt P&L-ansvar. Rammen spænder fra de "
        "små opgaver til de store: enkeltstående el- og serviceopgaver i "
        "tusindklassen ved jeg også, og37 samtidige CAPEX-projekter af2 til10 "
        "mio. kr. gav mig styringen på fremdrift, økonomi, risici og "
        "ressourcer sammen med engineering, indkøb og anlæg. Akkord og opmåling "
        "kender jeg indefra: akkordbreve, tildeling til sjak, regulering af "
        "mer- og mindrearbejde og opgørelse sammen med den, der udførte "
        "arbejdet, så tallene var til at stole på, før de kom i budgettet. "
        "Månedsrapportering til ledelse og bygherre og opfølgning på de "
        "aftalte rammer er den kadence, jeg har kørt i årevis.",
    ]),
    ("Tidsplanen", [
        "Tidsplanen er min: fra behovsafklaring og besigtigelse til udførelse "
        "og aflevering driver jeg projekterne selvstændigt, med kunden som "
        "naturlige kontaktperson gennem hele forløbet. God byggestyring i "
        "huse, der er i drift, kræver koordinering: entreprenører, rådgivere "
        "og øvrige samarbejdspartnere holdes sammen af tidsplaner, én fælles "
        "plan, faste tavlemøder og flaskehalsanalyser, som jeg har kørt på11 "
        "samtidige anlægsprojekter i Ventek-Air. Struktureret, ansvar og "
        "løsninger er måden, jeg arbejder på: jeg skaber overblik, når meget "
        "sker på én gang, tager dialogen med kunder, håndværkere og kolleger "
        "i øjenhøjde, og jeg følger projektet hele vejen fra idé til færdig "
        "aflevering. Coor tilbyder en hverdag med ansvar, variation og frihed, "
        "og det er de betingelser, jeg arbejder bedst under: en selvstændig "
        "stilling med ansvar for egne projekter i en varieret "
        "projektportefølje.",
    ]),
]

CLOSING = [
    "Hverdagen vil primært foregå hos kunder i hovedstadsområdet og på "
    "hovedkontoret i Herlev; jeg bor i Måløv, har kørekort til personbil og "
    "kører gerne på Sjælland, så logistikken passer fra dag ét. Coor er Nordens "
    "førende Facility Management-virksomhed, og her er faglighed, samarbejde "
    "og ansvar går hånd i hånd, med mulighed for faglig og personlig "
    "udvikling, plads til gode relationer og en hverdag, hvor man kan gøre en "
    "forskel i et stærkt fagligt fællesskab. En arbejdsuge på37 timer med "
    "fleksibilitet og mulighed for hjemmearbejde, ferieboliger i Danmark og "
    "Spanien og en arbejdsplads, hvor man kan føle sig tryg, sikker og "
    "værdsat hver dag lyder som de rigtige rammer; fristen er17. januar2027, "
    "og jeg glæder mig til at bygge noget godt sammen med jer.",
]

# ═══════════════════════════════════════════════════════════════════════════
# 4. CV — seks kanoniske jobs (master §2, frisk-læst23.12) + §3 uddannelse
# ═══════════════════════════════════════════════════════════════════════════
PROFILE = [
    "Projektleder med byggefaglig baggrund:3+ års relevant projektledelse i "
    "egne entrepriser,11 samtidige anlægsprojekter og37 CAPEX-projekter i "
    "spændet fra enkeltopgaver til10 mio. kr., drevet fra besigtigelse til "
    "dokumenteret aflevering. Teknisk base i el, ventilation og køling, AB 18 "
    "som kontraktgrundlag og økonomien fulgt fra tilbud til "
    "månedsrapportering. Hvorfor Coor: bygge-, renoverings- og tekniske "
    "projekter i bygninger i drift, kundens kontaktperson hele vejen, og et "
    "fagligt fællesskab, hvor faglighed, samarbejde og ansvar går hånd i hånd.",
]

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
    ("Projektledelse og byggestyring",
     ["37 samtidige CAPEX-projekter af2 til10 mio. kr. og11 samtidige anlægsprojekter",
      "Fra behovsafklaring og besigtigelse til udførelse og dokumenteret aflevering",
      "Bygge- og renoveringsprojekter: ombygning af kontorer og renovering af lokaler",
      "Kapacitets- og fremdriftsstyring; tavlemøder, flaskehalsanalyser og tidsplaner"]),
    ("Økonomi og kontrakt",
     ["Fuldt P&L-ansvar, tilbud og beregning, udbud og underentreprenører",
      "AB 18 og ABT 18 som kontraktgrundlag; KS, opmåling og afleveringsforretning",
      "Akkordbreve, tildeling til sjak og regulering af mer- og mindrearbejde",
      "Budgetter, månedsrapportering til ledelse og bygherre, SAP ERP"]),
    ("Tekniske installationer",
     ["El, ventilation, køling og klimaanlæg fra egen entrepriservirkelighed og AMU køleteknik",
      "Tavler, styring, SCADA og CTS; ABA/ABV, UPS og PDS",
      "Idriftsættelse med FAT/SAT og IQ/OQ/PQ under GMP/FDA/EMA",
      "Driftssikkerhed i bygninger i funktion: LOTO, APV og risikovurdering"]),
    ("Kvalitet og aflevering",
     ["KS, dokumentation og1- og5-års gennemgang på anlæg",
      "Nul kritiske afvigelser ved aflevering; ISO9001-baseret kvalitetsstyring med audits",
      "Rodårsagsanalyse: A3,5xHvorfor, Ishikawa og FMEA"]),
    ("Ledelse",
     ["Tværfaglig ledelse af25 specialister på Novo Nordisk",
      "Direkte ledelse af14,12 og5+3 personer på tværs af projekter, værksted og service",
      "1:1, MUS og situationsbestemt ledelse; kompetenceudvikling af lærlinge og specialister"]),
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
para(doc, "Projektleder · byggeri, renovering og tekniske installationer · el- og maskinteknisk baggrund",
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

para(doc, "Kære Coor Danmark,", size=11, space_after=8)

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
para(doc, "Projekt- og entreprisestyring · tekniske installationer · økonomi og aflevering",
     size=10, italic=True, space_after=6, color=(0x59, 0x59, 0x59))
for t in PROFILE:
    para(doc, t, size=10, space_after=4, line_spacing=1.03)

para(doc, "Erfaring", font="Georgia", size=12, bold=True, space_before=6, space_after=4,
     color=(0x1F, 0x38, 0x64))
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
print(run_gate("style_guard.py", "--register", "Driftsbyggeriet",
               "--opening", "D", "--structure", "Kvaliteten, økonomien, tidsplanen").split("\n")[-1])
