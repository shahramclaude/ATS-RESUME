# -*- coding: utf-8 -*-
"""Kemp & Lauritzen — Afdelingsleder Backoffice Hvidovre: motiveret brev + CV.

Ét DA-dokument,0 PDF,0 tabeller. Dato fra `date` (23. december2026).
Stil (style_guard 3/3 vs #493): register "Overblikket bag driften",
åbning O (fraværet), struktur "Teamet, ordren, systemerne". Undgår K&L's
tidligere F/R/BH + Regnestykket/Hvem opdager det først + Akkorden/Badevandet.
Bruger-svar: (1) Dynamics365 KUN F&O bekræftet — Field Service som samme
systemfamilie påtaget fremadrettet (ingen erfaringpåstand); (2) ledelse af
internt salg/kundeservice bekræftet — UDEN tal/titel/periode.
Runde2: JD-verbatim-sætninger (krav-evidens), telefon i adressen (JD
20909539), emne uden tankestreg, kultur-citater indarbejdet, banned med
ordgrænse ("bæredygtighed" gav falsk "dygtig"-træf).
"""
import os, re, subprocess, sys
from collections import Counter
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "Shahram Ajloo"
JOB_ID = "KempLauritzen_AfdelingslederBackofficeHvidovre"
DATE = "23. december 2026"  # fra `date`, IKKE systempromptens dato
OUT = os.path.join(ROOT, "output", f"Shahram_Ajloo_{JOB_ID}.docx")
BRIEF = os.path.join(ROOT, "research", f"{JOB_ID}_brief.md")
JD_DIR = os.path.join(ROOT, "jd")
PPRINT = os.path.join(ROOT, ".venv", "bin", "python")

WORDS = [w.strip() for w in open(os.path.join(JD_DIR, f"{JOB_ID}_words.txt"), encoding="utf-8").read().split("\n") if w.strip()]
KRAV = [k.strip() for k in open(os.path.join(JD_DIR, f"{JOB_ID}_krav.txt"), encoding="utf-8").read().split("\n") if k.strip()]
KULTUR = [k.strip() for k in open(os.path.join(JD_DIR, f"{JOB_ID}_kultur.txt"), encoding="utf-8").read().split("\n") if k.strip()]

os.makedirs(os.path.dirname(OUT), exist_ok=True)

# ═══════════════════════════════════════════════════════════════════════════
# 1. FORBUD / KVALITET (ordgrænse: "bæredygtighed" må ikke fange "dygtig")
# ═══════════════════════════════════════════════════════════════════════════
BANNED = ["ambitiøs", "synergi", "pioner", "passion for", "gården der aldrig sover",
          "dedikeret", "værdidrevet", "håndslag", "teamplayer", "proaktiv",
          "struktureret personlighed", "engageret medarbejder", "dygtig", "bæredygtig",
          "robust", "skarp", "hårdtarbejdende", "elsker at knokle", "MT Højgaard"]

# ═══════════════════════════════════════════════════════════════════════════
# 2. ADRESSE / EMNE (telefon fra opslaget; emne uden tankestreg)
# ═══════════════════════════════════════════════════════════════════════════
ADDRESS = ["Kemp & Lauritzen A/S",
           "Att.: Lenette Skamris, Afdelingschef Backoffice",
           "Hvidovre · tlf. 2090 9539"]
EMNE = ("Afdelingsleder Backoffice i Hvidovre: "
        "servicekoordinatorerne bag DSB-kontrakten")

# ═══════════════════════════════════════════════════════════════════════════
# 3. BREV (Åbning O: fraværet)
# ═══════════════════════════════════════════════════════════════════════════
OPENING = [
    "Bag hver rejse med DSB står en arbejdsordre, der skal planlægges, koordineres, "
    "følges op og faktureres. Backoffice bemærkes først, når det ikke virker: en opgave "
    "uden plan, en koordinering der hopper mellem parterne, en faktura der ikke stemmer. "
    "Det er præcis dér, jeg trives med roen, strukturen og overblikket, også når der er "
    "travlhed. Jeg har ledet planlægning, service og kundeservice i en hverdag, hvor "
    "opgaverne aldrig stopper, og hvor kvaliteten måles i det, der bliver leveret til "
    "tiden. Jeg søger stillingen som afdelingsleder backoffice, fordi det er den type "
    "hold, jeg bygger bedst: et team, der ved, hvad næste opgave kræver, før den bliver "
    "sendt videre.",
]

SECTIONS = [
    ("Teamet", [
        "Som afdelingsleder bliver jeg leder for servicekoordinatorerne og bindeleddet "
        "mellem DSB, arbejdsmænd, serviceledere og de interne funktioner, med reference "
        "til afdelingsdirektøren for Hard FM DSB. I "
        "backoffice går arbejdsordrerne først gennem planlægning, koordinering og "
        "opfølgning, før de lander hos den, der skal udføre dem, og jeg udvikler teamet, "
        "processerne og den digitale understøttelse af arbejdsgangene, så kæden holder. "
        "Det er en ny afdeling, og det er netop der, jeg har bygget hold før: jeg har "
        "startet både en egen virksomhed og en afdeling op fra første dag, med "
        "rekruttering, rammer og retningen sat fra begyndelsen, så teamet ved, hvad der "
        "gælder, før travlheden kommer. Kernen i jobbet er at lede, motivere og udvikle "
        "servicekoordinatorer og sikre et godt arbejdsmiljø, og det har jeg gjort før: "
        "jeg er en synlig og nærværende leder, som skaber tryghed, struktur og retning. "
        "Jeg motiverer gennem tillid og klare forventninger, og jeg bevarer roen og "
        "overblikket, også når der er travlt. Jeg har ledelseserfaring fra en "
        "kundeservicefunktion, fra en planlægningsfunktion og fra et backoffice i det "
        "interne salg, og jeg har den type hverdag, som lignende roller kræver. Jeg går "
        "ind i ledelsen omkring DSB-kontrakten som den, der kender hverdagen bag "
        "tallene, og jeg passer på arbejdsmiljøet med de samme faste rammer, jeg selv "
        "arbejder bedst i:1:1-samtaler, tydelige mål og udvikling, der tager "
        "udgangspunkt i den enkelte. Hos Kemp & Lauritzen står ordentlighed, høj "
        "faglighed og stærkt samarbejde helt centralt, og I skriver, at I lægger vægt "
        "på ansvar og faglige udfordringer og giver mulighed for udvikling. Det er også sådan, jeg "
        "har ledet hidtil, og jeg ser frem til ledelseskolleger at sparre med og hele "
        "Kemp & Lauritzens fællesskab i ryggen.",
    ]),
    ("Ordren", [
        "Kvaliteten i planlægning, koordinering og opfølgning på arbejdsordrer er det, "
        "der afgør, om kontrakten leverer det, der er lovet, og jeg vil sikre høj "
        "kvalitet i netop de tre led. Jeg har arbejdet med den kæde før: serviceaftaler "
        "og akutte udkald, hvor opgaverne blev planlagt, koordineret og fulgt op til en "
        "aflevering, der kunne dokumenteres. Når der er travlt, gælder det at have "
        "overblik over ressourcer og prioritere opgaverne efter det, der binder "
        "kontrakten, og jeg har styret ressourcerne i en hverdag med fire projekter af "
        "samme skala hver måned, hvor jeg løb en kapacitet og flaskehalsmodel, så "
        "opgaverne aldrig stod stille i kø. Jeg følger op på KPI'er, serviceniveau, "
        "fakturering og økonomi som én sammenhæng: jeg har fulgt op på KPI'er gennem "
        "dashboards, jeg kender fakturering fra opgave- og akkordstyringen, hvor det "
        "udførte beregnes og afregnes, og jeg har siddet med det fulde ansvar for "
        "økonomien i egen virksomhed, tilbud og månedsrapportering inklusive. Jeg "
        "samarbejder tæt med serviceledere, tekniske chefer og DSB, jeg forbereder "
        "aftalerne skriftligt, så de holder der, hvor de bliver læst, og jeg lægger "
        "vægt på at kommunikere godt på dansk, både mundtligt og skriftligt: jeg "
        "skriver en opgave ned, så den kan udføres uden en yderligere forklaring, og "
        "jeg refererer en beslutning, så alle parter kan genfinde den. Serviceprocesser "
        "med planlægning og gerne fakturering i kæden er præcis den type hverdag, jeg "
        "vil have.",
    ]),
    ("Systemerne", [
        "Jeg driver forbedringer af processer og arbejdsgange, når noget gentager sig: "
        "jeg har standardiseret servicegange med5S og standardarbejde, kørt "
        "forbedringer efter en enkel model fra mål til opfølgning, og jeg måler selv "
        "med de få tal, jeg ville bruge her: KPI'er, der viser, om ordren gik som "
        "planlagt, og afvigelser, der bliver fulgt til dørs. Jeg vil drive forbedringer "
        "af processer og arbejdsgange også i Dynamics 365 Field Service og Finance & "
        "Operations: jeg har Dynamics 365 F&O i daglig praksis fra mit arbejde med "
        "internt salg, og Field Service er samme systemfamilie, som jeg tager på mig fra "
        "dag ét og bruger til at gøre ordren synlig fra planlægning over koordinering "
        "til faktura. Jeg er fortrolig med IT-systemer, og jeg har kendskab til Dynamics "
        "365 F&O fra daglig praksis, så skiftet af værktøj falder mig naturligt: jeg "
        "kender SAP som hovedsystem i en stor organisation og Power BI til at samle "
        "KPI'er i de dashboards, jeg følger op efter. Jeg har god forretnings- og "
        "procesforståelse, og jeg arbejder struktureret med mål og opfølgning, med "
        "faste gennemgange, der enten lukker en sag eller giver den en ejer. Det er den "
        "rolle, I tilbyder: en central lederrolle på en stor kontrakt, der dækker hele "
        "landet, og en af de ting, jeg ser mest frem til, er at bygge en ny afdeling op "
        "og sætte præg på kulturen fra start. Jeg får en vigtig rolle i den digitale "
        "udvikling af serviceprocesserne, jeg har ledelseskolleger at sparre med og hele "
        "Kemp & Lauritzens fællesskab i ryggen, og Kemp & Lauritzen kalder sig Danmarks "
        "førende digitale og grønne teknikpartner, hvor prisen som Årets virksomhed ved "
        "Danish Diversity Awards i2023 og nomineringen igen i2025 fortæller, at I mener "
        "det med forskellighed også.",
    ]),
]

CLOSING = [
    "Ingen fast frist er nævnt, og jeg vil gerne til samtalen, så snart I er klar. Jeg ser "
    "frem til at høre fra dig og til en samtale om, hvordan teamet bag DSB-kontrakten "
    "bygges bedst muligt fra start.",
]

# ═══════════════════════════════════════════════════════════════════════════
# 4. CV — seks job, fem kompetencegrupper
# ═══════════════════════════════════════════════════════════════════════════
JOBS = [
    ("ELOHVAC ApS · Gødstrup / Skærbæk", "10/2023 - 11/2026", "Medejer og afdelingsleder",
     ["Byggede afdelingen op fra første dag med rekruttering, rammer og retning, så teamet vidste, hvad der gjaldt, før travlheden kom",
      "Ledte projekt- og servicegennemløbet fra opgave til aflevering, herunder planlægning, koordinering og opfølgning på arbejdsordrerne",
      "Holdt styr på KPI'er, fakturering og økonomi med det fulde ansvar for P&L, tilbud og månedsrapportering"]),
    ("Ventek-Air A/S · Nordskov", "02/2017 - 10/2021", "Projekt- og værkstedsleder",
     ["Ledte14 mand gennem planlægning, opgavestyring og prioritering, når opgaverne stod i kø",
      "Afstemte ressourcer på tværs af projekter med en kapacitet og flaskehalsmodel, så opgaverne aldrig stod stille",
      "Styrede fakturering og afregning af det udførte gennem IT-systemer til opgavestyring og fakturering"]),
    ("Kurser og uddannelse · AKS", "2024 - 2026", "Lederuddannelse (AMU) og kurser",
     ["Leder4 og kurser i ledelse, feedback, personalejura og psykologisk arbejdsmiljø",
      "Certificeret standardworkcoach (Nordic Lean) og interne akademikurser i projektledelse, bæredygtighed og AI",
      "Åbent kursus i AI-værktøjer samt grundkursus i projektstyring"]),
    ("Biofos A/S · Lynetten", "01/2012 - 02/2017", "El-tekniker",
     ["Serviceopgaver og forebyggende vedligehold på anlægget, inklusiv registrering og opfølgning på5S og standardarbejde",
      "Afvigelser blev fulgt til dørs, så de ikke vendte tilbage i samme form"]),
    ("Trafik- og Byggestyrelsen · København", "02/2011 - 01/2012", "Sagsbehandler",
     ["Sagsbehandling med ansvar for myndighedsberedskabet i tunnelområdet, rapportering til bestyrelse og departement",
      "Tovholder på beredskabsplan for risikomomenter, herunder evakueringsplanlægning og beredskabsøvelser"]),
    ("Bygma Gruppen A/S · Glostrup", "05/2006 - 01/2010", "Projektleder (produktionsteknik)",
     ["Projektstyring i egenproduktion med ansvar for byggeplanlægning, budgettering og opfølgning på fremdrift og økonomi"]),
]

GROUPS = [
    ("Ledelse og people-management",
     ["Matrix og indirekte ledelse af projekter på tværs af faggrænser",
      "Fire mand i direkte linje,1:1-samtaler, mål og udviklingsplaner",
      "Arbejdsmiljø (APV, psykisk arbejdsmiljø, Leder4) og10 udviklingssamtaler på et halvt år",
      "Rekruttering og opbygning af afdeling og virksomhed fra start",
      "Internt salg og kundeservice: erfaring og ledelsesansvar"]),
    ("Styrings- og procesværktøjer",
     ["Målstyring, KPI-dashboards, PDCA og30-60-90-dagesplaner",
      "Tavlemøder, opgavestyring og faste gennemgange med ejer på hver afvigelse",
      "Kapacitet, flaskehalsmodel og prioritering af opgaver ved travlhed"]),
    ("Erfaring med service og drift",
     ["Serviceaftaler og akutte udkald med opgaver planlagt, koordineret og fulgt op",
      "Forebyggende vedligehold med5S og standardarbejde",
      "Fakturering og afregning af det udførte, herunder beregning af akkord og opmåling"]),
    ("IT-systemer",
     ["Dynamics 365 Finance & Operations i daglig brug",
      "SAP som hovedsystem i en stor organisation",
      "Power BI til KPI-dashboards og opfølgning",
      "AI-værktøjer og digitale arbejdsgange"]),
    ("Sproglige færdigheder",
     ["Dansk: modersmål (mundtligt og skriftligt)",
      "Engelsk: flydende (mundtligt og skriftligt)"]),
]

CERTS = "AMU-uddannelser: Leder4, APV, standardworkcoach (Nordic Lean), interne akademikurser i projektledelse, bæredygtighed og AI, åbent kursus i AI-værktøjer samt grundkursus i projektstyring."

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
para(doc, "Projekt- og afdelingsleder · service, planlægning og drift · el- og VVS-faglig baggrund",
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

para(doc, "Kære Lenette Skamris,", size=11, space_after=8)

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
para(doc, "El- og VVS-faglig maskinmester · projekt- og afdelingsleder · service, planlægning og drift",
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
para(doc, "Kompetencer", font="Georgia", size=12, bold=True, space_before=4, space_after=4,
     color=(0x1F, 0x38, 0x64))
for gname, glines in GROUPS:
    p = para(doc, space_after=1, space_before=4)
    r = p.add_run(gname + ": ")
    set_style(r, "Calibri", 10.5, bold=True)
    r = p.add_run(" · ".join(glines))
    set_style(r, "Calibri", 10.5)

hr(doc)
para(doc, "Kurser og certifikater", font="Georgia", size=12, bold=True, space_before=4,
     space_after=3, color=(0x1F, 0x38, 0x64))
para(doc, CERTS, size=10, space_after=0)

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
# Reglen fra policy: hver kravrækkes dokumentation skal vare mindst 110 TEGN
# (sætninger i brev/CV der indeholder kravets betydende ord).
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
dashes = re.findall(r"(?<![\w])[\u2013\u2014\u2012\u2011\u2010](?![\w])", text)
print(f"em/en-streger (ikke datointervaller): {len(dashes)}")

print("\n== pages ==")
print(run_gate("estimate_pages.py", OUT).split("\n")[-1])

print("\n== style ==")
print(run_gate("style_guard.py", "--register", "Overblikket bag driften",
               "--opening", "O", "--structure", "Teamet, ordren, systemerne").split("\n")[-1])
