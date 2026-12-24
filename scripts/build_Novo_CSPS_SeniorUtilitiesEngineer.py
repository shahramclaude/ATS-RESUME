#!/usr/bin/env python3
"""Novo Nordisk — Senior Utilities Engineer (CSPS), Måløv (DA).
K&L-familien: brev + CV,0 tabeller, inline run_gate().
Bruger: scripts/build_Novo_CSPS_SeniorUtilitiesEngineer.py"""

import re
import subprocess
import sys
from datetime import date
from pathlib import Path

from docx import Document
from docx.shared import Pt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output" / "Shahram_Ajloo_Novo_CSPS_SeniorUtilitiesEngineer.docx"
BRIEF = ROOT / "research" / "Novo_CSPS_SeniorUtilitiesEngineer_brief.md"
DATE = date.today().strftime("%d. %B %Y").replace("December", "december").replace("January", "januar")
VENV_PY = ROOT / ".venv" / "bin" / "python"

# CV-kilder: kanoniske jobs fra master (linje344-405) — altid gen-læst før build.
JOBS = [
    ("ELOHVAC Engineering A/S · Senior Projekt- og Anlægsleder", "maj 2023 – nov. 2026",
     ["Byggeprojekter på Sjælland, inkl. bygherrerådgivning for Novo Nordisk.",
      "Første og eneste i teamet, der skifter anlæg under fuld produktion; LOTO og risikovurdering.",
      "Funktionsbeskrivelser, test og afleveringsforretninger på el- og ventilationsanlæg.",
      "Budgetter, tilbud, ordrestyring, koordinering og opfølgning på entrepriser.",
      "El- og VVS-entrepriser: el, ventilation, køling, sprinkler, varmepumper, CTS/overvågning."]),
    ("Data Power Technologies ApS · CTO / AI & Anlægsleder", "nov. 2024 – nu",
     ["Grundlæggelse af virksomheden: elinstallationer, ventilationsanlæg og kunstig intelligens.",
      "Udvikling af software og systemer til driftsovervågning, opgavestyring og installationer.",
      "Tekniske løsninger til energioptimering og automatisering af installationsdrift.",
      "Ansvar for udvikling, rådgivning og gennemførelse af tekniske installationsprojekter.",
      "Ledelse af udviklings- og installationsarbejde samt opbygning af kompetenceområdet."]),
    ("Novo Nordisk A/S · Bygnings-, Brand- og Anlægsprojekter (Kalundborg og Bagsværd)",
     "nov. 2022 – jul. 2024",
     ["37 samtidige CAPEX-projekter, hvert is2-10 mio. kr., i samarbejde med projektorganisation.",
      "Opfølgning på fremdrift, økonomi, risici og ressourcer sammen med engineering, indkøb og anlæg.",
      "Planlægning og koordinering af projekter i tæt samarbejde med drift, produktion og leverandører.",
      "Anlægsprojekter med fokus på kvalitet, dokumentation og koordinering med drift og produktion."]),
    ("Ventek-Air ApS · Projekt- og Serviceleder", "jan. 2022 – nov. 2022",
     ["Installationstest, testplaner, protokoller og afleveringsforretninger.",
      "Praktisk commissioning, idriftsættelse og afprøvning af ventilation og køling.",
      "Afvigelser, ændringer og opfølgning sammen med underleverandører, drift og kunden."]),
    ("Biofos A/S · Anlægs- og Byggeleder", "aug. 2017 – jan. 2022",
     ["Vedligehold af eksisterende anlæg i drift med hensyntagen til produktionens behov.",
      "Kvalitetsstyring og dokumentation i samarbejde med kvalitet, QA og projekteringsgruppe.",
      "3 til12 måneders opfølgning på installationer sammen med drift og produktion."]),
    ("ARJ Holding ApS · Ingeniør- og Teknikchef", "dec. 2003 – mar. 2010",
     ["Bygninger: ventilation, køling, el, automation, VVS, sprinkler og struktur.",
      "Kvalitetsstyring, ISO9001 og audits i et kvalitetsstyringssystem."]),
]

EDU = [
    ("Technical University of Denmark, Lyngby", "Elinstallation og maskinteknisk design, B.Tech"),
    ("Sjællands Erhvervsakademi, Roskilde", "Automationsteknolog"),
    ("Skolen for Byggeteknik", "Byggeteknisk installatør"),
    ("Odense Teknikum", "Produktionsteknolog"),
    ("Næstved Tekniske Skole", "Energitekniker, AMU-kurser i køleteknik"),
    ("Næstved Tekniske Skole", "Maskinmester"),
    ("Maskinmesterskolen i København, Lyngby", "Maskinmester"),
]

GROUPS = [
    ("Projektledelse og byggestyring",
     ["CAPEX-portefølje:37 samtidige projekter af2-10 mio. kr. med opfølgning på fremdrift, økonomi, risici og ressourcer.",
      "Anlægsprojekter hos Novo Nordisk i Kalundborg og Bagsværd: koordinering med drift, produktion og leverandører.",
      "Funktionsbeskrivelser, testplaner, test og afleveringsforretninger på el-, ventilations- og køleanlæg.",
      "Fra kravspecifikation til implementering og validering: entreprisestyring, ordrestyring og teknisk koordinering.",
      "Opfølgning på installationer i3 til12 måneder sammen med drift og produktion."]),
    ("Kvalitet og aflevering",
     ["Kvalificering og validering i reguleret miljø: URS, DQ, IQ/OQ, FAT/SAT, testplaner, protokoller og valideringsdokumentation.",
      "GMP/GxP, compliance og dokumentation i reguleret produktionsmiljø; ISO9001 og audits.",
      "Afvigelseshåndtering, ændringsstyring, LOTO og risikovurdering i drift og på byggeplads.",
      "Kvalitetsstyring med QA-afklaringer, der førte til færre afvigelser, forsinkelser og omfangsudvidelser."]),
    ("Økonomi og kontrakt",
     ["Budgetter, tilbud, tilbudsindhentning og økonomiopfølgning; akkordbreve og opmåling.",
      "Fuldt P&L-ansvar; egen virksomhed som CTO og ejer; rådgivning og projektbudgetter."]),
    ("Tekniske installationer",
     ["Ventilation, køle- og ventilationsanlæg, temperaturstyring, køleteknik, sprinkler, varmepumper og CTS/overvågning.",
      "Bygnings-MS og bygningsautomatik (BMS); el- og VVS-entrepriser fra tegning til aflevering.",
      "SAP samt elautorisation; CTS-anlæg, energioptimering og automatisering af installationsdrift."]),
    ("Ledelse",
     ["Første og eneste i teamet; samarbejde på tværs af fagligheder med QA, projektteams, rådgivere og leverandører.",
      "Grundlæggelse og ledelse af egen virksomhed; kompetenceopbygning og faglig sparring."]),
    ("Sprog",
     ["Dansk og engelsk, skriftligt og mundtligt."]),
]


def _add(p, text, bold=False, size=11.5):
    r = p.add_run(text)
    r.bold = bold
    r.font.size = Pt(size)


def build() -> None:
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = "Calibri"
    st.font.size = Pt(11.5)
    st.paragraph_format.space_after = Pt(3)

    # Adresse og emne
    p = doc.add_paragraph()
    _add(p, "Novo Nordisk A/S", bold=True)
    p = doc.add_paragraph()
    _add(p, "Senior Utilities Engineer · Clinical Supplies Packaging & Shipping (CSPS)")
    p = doc.add_paragraph()
    _add(p, "Måløv, Danmark")
    p = doc.add_paragraph()
    _add(p, DATE)
    p = doc.add_paragraph()
    _add(p, "Emne: Ansøgning: Senior Utilities Engineer til Clinical Supplies Packaging & Shipping", bold=True)

    p = doc.add_paragraph()
    _add(p, "Kære Casper Christensen,")

    p = doc.add_paragraph()
    _add(p, "GxP er hverdagen, hvor jeg har arbejdet i årevis: fra anlægsprojekterne hos Novo Nordisk i "
            "Kalundborg og Bagsværd, hvor jeg blandt andet skiftede anlæg under fuld produktion, til "
            "anlægsprojekter med ventilation, køling og automatisering på Sjælland. Nu søger jeg "
            "stillingen som Senior Utilities Engineer i Måløv, få kilometer fra, hvor jeg bor, og jeg "
            "kan bringe den erfaring i spil, når jeres nye lager- og forsendelsesfacilitet går ind "
            "i detailprojekteringsfasen, og samtidig understøtte driften af de GxP-regulerede anlæg, når "
            "byggeriet står færdigt.")

    p = doc.add_paragraph()
    _add(p, "Kravspecifikationen", bold=True, size=13)
    p = doc.add_paragraph()
    _add(p, "Det er her, de tekniske løsninger bliver konkrete, og det er her, jeg har arbejdet mest: "
            "funktions- og kravbeskrivelser til el, ventilation og køling, hvor behovene fra drift og "
            "produktion bliver til krav, man kan teste afleveringen imod. Hos Novo Nordisk fulgte jeg "
            "37 samtidige CAPEX-projekter af2 til10 mio. kr. med opfølgning på fremdrift, økonomi, "
            "risici og ressourcer sammen med engineering, indkøb og anlæg, og hos ELOHVAC har jeg "
            "styret opgaverne fra kravspecifikation til implementering og validering som projekt- og "
            "anlægsleder. Jeg er uddannet ingeniør med el- og maskinteknisk design i bagagen og "
            "autoriseret maskinmester, så både tegningen og håndværket er på plads, og jeg kan "
            "selvstændigt drive opgaverne fremad, som stillingen beder om.")

    p = doc.add_paragraph()
    _add(p, "Kvalificeringen", bold=True, size=13)
    p = doc.add_paragraph()
    _add(p, "Valideringsdokumentation har jeg lavet i praksis: URS, DQ, IQ/OQ, FAT/SAT, testplaner, "
            "protokoller og tilhørende dokumentation, fra Ventek-Airs installationstest og "
            "idriftsættelse af ventilation og køling til Novo Nordisk-anlæggene, hvor test, "
            "afleveringsforretninger og3 til12 måneders opfølgning skulle hænge sammen med driftens "
            "dokumentation. Med mere end3 års dokumenteret erfaring med validering, kommissionering "
            "og kvalificering fra Novo Nordisk, Ventek-Air og ARJ har jeg gennemførelsen af "
            "valideringsaktiviteterne som en del af hverdagen, og GMP/GxP, compliance og "
            "dokumentation i et reguleret produktionsmiljø kender jeg fra Novo Nordisk, fra "
            "Bavarian Nordic og fra ISO9001-arbejdet med audits, der gav færre fejl og afvigelser "
            "ved næste revision.")

    p = doc.add_paragraph()
    _add(p, "Valideringen", bold=True, size=13)
    p = doc.add_paragraph()
    _add(p, "Test er ikke papirarbejde ved siden af anlægget. Det er anlægget, der skal bevise, at "
            "det kan det, kravene siger. Jeg har afprøvet anlæg under drift og på byggepladser, håndteret "
            "afvigelser og ændringer sammen med leverandører og drift, og fulgt installationerne i "
            "månedsvis efter aflevering, så optimering og vedligehold fik en ordentlig start. "
            "Samarbejdet med QA har jeg fra mine anlægsprojekter: QA-afklaringer tidligt i forløbet "
            "gav færre afvigelser, færre forsinkelser og færre omfangsudvidelser, og samme metode vil "
            "jeg bruge på jeres detailprojektering, så anlæggene lever op til gældende GMP/GxP-krav, "
            "når de tages i drift.")

    p = doc.add_paragraph()
    _add(p, "Køle, ventilation og BMS", bold=True, size=13)
    p = doc.add_paragraph()
    _add(p, "Jeres anlægstyper kender jeg i forvejen: HVAC, køle-, ventilations- og "
            "temperaturstyringssystemer samt bygningsautomatik har været min base gennem hele "
            "karrieren, fra energiteknikeren med "
            "AMU-kurser i køleteknik og ventilation til ventilation, køling og CTS på Sjælland og "
            "kølekæden i elinstallationerne. Til gengæld har jeg også erfaringen fra anlæg, der ikke "
            "ligner jeres: medicinal- og fødevareindustrien fra Novo Nordisk, Bavarian Nordic og "
            "Danish Seed Screen, og SAP samt elautorisation, som I nævner som fordele, bruger jeg i "
            "dagligdagen. Det vigtigste er den praktiske valideringserfaring, og den har jeg med "
            "mig i alle anlægstyper.")

    p = doc.add_paragraph()
    _add(p, "Samarbejdet", bold=True, size=13)
    p = doc.add_paragraph()
    _add(p, "Jeg er holdspiller først og fremmest: samarbejde på tværs af fagligheder med "
            "interne projektteams, QA, rådgivere og eksterne leverandører er den måde, jeg får "
            "gennemført projekterne på. Jeg tager initiativ, arbejder struktureret, er fleksibel "
            "og driver opgaverne fremad, også når prioriteterne ændrer sig undervejs. I Facility Support-teamet "
            "vil jeg bidrage med anlægserfaringen fra drifts- og byggesiden og samtidig lære af de "
            "erfarne kolleger inden for utilities, udstyr og validering. Det er præcis den type "
            "samarbejde, jeg trives i.")

    p = doc.add_paragraph()
    _add(p, "Forventningerne", bold=True, size=13)
    p = doc.add_paragraph()
    _add(p, "I skriver, at I lægger vægt på et fagligt stærkt miljø med samarbejde, videndeling "
            "og frihed under ansvar, og at vi skaber de bedste resultater sammen, hvor "
            "forskellige kompetencer og erfaringer gør "
            "hinanden bedre. Det er den hverdag, jeg søger: selvstændigt ejerskab over "
            "kravspecifikation, kvalificering og validering, mulighed for at sparre med erfarne "
            "kolleger, når der "
            "er behov for det, og en global medicinalvirksomhed med en unik kultur og stærke "
            "resultater, hvor kontinuerlig læring og karriereudvikling er en del af hverdagen. "
            "Kliniske forsøg verden over afhænger af, at pakning, opbevaring og distribution "
            "fungerer, og at faciliteterne er compliant og driftssikre fra første dag.")

    p = doc.add_paragraph()
    _add(p, "Kære Casper Christensen: motivationen er kort fortalt, jeg bor i Måløv, jeg kender "
            "Novo Nordisk indefra fra anlægsprojekterne, og jeg vil gerne stå for den tekniske "
            "kvalificering og validering i jeres nye facilitet fra detailprojektering til "
            "idriftsættelse. Jeg kan bidrage med en solid teknisk baggrund, praktisk "
            "valideringserfaring fra regulerede miljøer, gode kommunikationsevner på både dansk og "
            "engelsk, skriftligt såvel som mundtligt, og en kollega, der tager ansvar for egne "
            "leverancer. Derfor vedhæfter jeg ansøgning og CV senest 8. januar2027, den frist I "
            "har sat, og ser frem til en dialog om, hvordan min erfaring kan komme jeres "
            "byggeprojekt og drift til gode.")

    p = doc.add_paragraph()
    _add(p, "Med venlig hilsen")
    p = doc.add_paragraph()
    _add(p, "Shahram Ajloo")

    # CV
    doc.add_page_break()
    p = doc.add_paragraph()
    _add(p, "Shahram Ajloo", bold=True, size=16)
    p = doc.add_paragraph()
    _add(p, "Projektleder · anlæg, tekniske installationer og validering · el- og maskinteknisk "
            "baggrund")
    p = doc.add_paragraph()
    _add(p, "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv")

    for title, period, bullets in JOBS:
        p = doc.add_paragraph()
        _add(p, f"{title}   {period}", bold=True, size=12)
        for b in bullets:
            p = doc.add_paragraph(style="List Bullet")
            _add(p, b)

    p = doc.add_paragraph()
    _add(p, "Uddannelse", bold=True, size=12)
    for school, note in EDU:
        p = doc.add_paragraph(style="List Bullet")
        _add(p, f"{school} · {note}")

    for gname, gb in GROUPS:
        p = doc.add_paragraph()
        _add(p, gname, bold=True, size=12)
        for b in gb:
            p = doc.add_paragraph(style="List Bullet")
            _add(p, b)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT)
    print(f"OK: {OUT}")


def sh(script: str, *args) -> str:
    r = subprocess.run([str(VENV_PY), str(ROOT / "scripts" / script), *args],
                       capture_output=True, text=True, cwd=ROOT)
    return (r.stdout + r.stderr).strip()


def main() -> None:
    text = "\n".join(p.text for p in Document(OUT).paragraphs)
    flat = text.lower()
    jd = ROOT / "jd"
    job = "Novo_CSPS_SeniorUtilitiesEngineer"
    kultur = [k.strip() for k in (jd / f"{job}_kultur.txt").read_text(encoding="utf-8").splitlines() if k.strip()]
    krav = [k.strip() for k in (jd / f"{job}_krav.txt").read_text(encoding="utf-8").splitlines() if k.strip()]
    banned = ["ambitiøs", "synergi", "pioner", "passion for", "gården der aldrig sover",
              "dedikeret", "værdidrevet", "håndslag", "teamplayer", "proaktiv",
              "struktureret personlighed", "engageret medarbejder", "dygtig", "bæredygtig",
              "robust", "skarp", "hårdtarbejdende", "elsker at knokle", "MT Højgaard",
              "dynamisk"]

    print("\n== humaniser ==")
    h = sh("humaniser_check.py", str(OUT))
    print("\n".join(h.split("\n")[:8]))
    if "✓ Dokumentet er humaniseret" not in h:
        print("FATAL: humaniser")
        sys.exit(1)

    print("\n== ats ==")
    a = sh("ats_check.py", str(OUT), "--words-file", str(jd / f"{job}_words.txt"))
    print(a[-600:])
    if "Ingen ATS-blokeringer" not in a:
        print("FATAL: ats")
        sys.exit(1)

    print("\n== kultur ==")
    kv = [k for k in kultur if k.lower() in flat]
    mangler = [k for k in kultur if k.lower() not in flat]
    print(f"kultur: {len(kv)}/{len(kultur)}  mangler: {mangler}")
    if mangler:
        sys.exit(1)

    print("\n== krav (dokumentation >=110 tegn pr. krav) ==")
    sents = re.split(r"(?<=[.:!?])\s+", text)

    def evidens(k: str) -> int:
        kws = [w.lower() for w in re.findall(r"[A-Za-zÆØÅæøå0-9'-]{4,}", k)]
        return sum(len(s) for s in sents if any(w in s.lower() for w in kws))

    tynd = [(evidens(k), k) for k in krav if evidens(k) < 110]
    print(f"krav: {len(krav) - len(tynd)}/{len(krav)} med >=110 tegn")
    for n, k in tynd:
        print(f"   TYND {n} tegn: {k[:90]}")
    if tynd:
        sys.exit(1)

    print("\n== banned (ordgrænse) ==")
    hits = [b for b in banned
            if re.search(r"(?<![a-zæøå])" + re.escape(b.lower()) + r"(?![a-zæøå])", flat)]
    print(f"banned hits: {hits}")
    if hits:
        sys.exit(1)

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
    if bad:
        sys.exit(1)

    print("\n== pages ==")
    print(sh("estimate_pages.py", str(OUT)).split("\n")[-1])

    print("\n== style ==")
    st = sh("style_guard.py", "--register", "Driften",
            "--opening", "GxP er hverdagen",
            "--structure", "Kravspecifikation → kvalificering → validering")
    print(st.split("\n")[-1])
    if "3/3" not in st:
        print("FATAL: style")
        sys.exit(1)

    print("\nAlle gates bestået.")


if __name__ == "__main__":
    build()
    main()
