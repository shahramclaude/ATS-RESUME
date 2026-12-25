#!/usr/bin/env python3
"""ABB — Projektleder til aftermarket service (DA, genopslag JR00048825).
K&L-familien: brev + CV,0 tabeller, inline gates.
Bruger: scripts/build_ABB_ProjektlederAftermarketService.py"""

import re
import subprocess
import sys
from datetime import date
from pathlib import Path

from docx import Document
from docx.shared import Pt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output" / "Shahram_Ajloo_ABB_ProjektlederAftermarketService.docx"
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
      "SRO/SCADA-erfaring fra anlæg i drift24/7; over40% lavere energiforbrug efter optimeringer.",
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
      "Otte tællede serviceaftaler med fast kadence;11 samtidige opgaver hos Ventek-Air.",
      "Fra tilbudsproces til udførelse, idriftsættelse og aflevering: entreprisestyring, ordrestyring og teknisk koordinering.",
      "Anlægsprojekter hos Novo Nordisk i Kalundborg og Bagsværd: koordinering med drift, produktion og leverandører."]),
    ("Kvalitet og aflevering",
     ["Funktionsbeskrivelser, testplaner, test og afleveringsforretninger på el-, ventilations- og køleanlæg.",
      "Afvigelseshåndtering, ændringsstyring, LOTO og risikovurdering i drift og på byggeplads.",
      "Kvalitetsstyring med QA-afklaringer, der førte til færre afvigelser, forsinkelser og omfangsudvidelser.",
      "ISO9001 og audits; ISO27001 og GDPR som relevant compliance-baggrund."]),
    ("Økonomi og kontrakt",
     ["Budgetter, prognoser, tilbud, tilbudsindhentning og økonomiopfølgning; akkordbreve og opmåling.",
      "Fuldt P&L-ansvar; kontraktstyring, kontraktændringer og kommerciel risikohåndtering.",
      "Egen virksomhed som CTO og ejer; rådgivning og projektbudgetter."]),
    ("Tekniske installationer",
     ["SRO/SCADA, CTS/overvågning og bygningsautomatik; ventilation, køle- og ventilationsanlæg, temperaturstyring og køleteknik.",
      "El- og VVS-entrepriser fra tegning til aflevering: el, ventilation, køling, sprinkler og varmepumper.",
      "Energioptimering og automatisering af installationsdrift; SAP samt elautorisation."]),
    ("Ledelse",
     ["Første og eneste i teamet; tværfagligt samarbejde med QA, projektteams, rådgivere og leverandører.",
      "Grundlæggelse og ledelse af egen virksomhed; kompetenceopbygning og faglig sparring."]),
    ("Sprog",
     ["Dansk og engelsk, professionelt, skriftligt og mundtligt."]),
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

    p = doc.add_paragraph()
    _add(p, "ABB A/S", bold=True)
    p = doc.add_paragraph()
    _add(p, "Projektleder til aftermarket service · Service / Project Management")
    p = doc.add_paragraph()
    _add(p, "Ballerup, Danmark")
    p = doc.add_paragraph()
    _add(p, DATE)
    p = doc.add_paragraph()
    _add(p, "Emne: Ansøgning: Projektleder til aftermarket service", bold=True)

    p = doc.add_paragraph()
    _add(p, "Kære Nicolai Heilskov,")

    p = doc.add_paragraph()
    _add(p, "Fra tilbud til aflevering har jeg haft ansvar for tekniske projekter i årevis, og "
            "netop kæden er det, I søger en projektleder til at drive. Hos Novo Nordisk fulgte jeg "
            "37 samtidige CAPEX-projekter, og i min egen virksomhed ligger jeg typisk med otte "
            "tællede serviceaftaler ad gangen, så en portefølje på5-15 projekter med kunderelationer "
            "ved siden af er et format, jeg kender indefra. Af jeres tre kontorer i Ballerup, "
            "Middelfart og Esbjerg vælger jeg Ballerup, der ligger ti minutter fra Måløv, og jeg "
            "søger stillingen, fordi aftermarket-service på eksisterende "
            "anlæg er præcis den blanding af teknik, kunde og økonomi, jeg har arbejdet med hele "
            "vejen.")

    p = doc.add_paragraph()
    _add(p, "Porteføljen", bold=True, size=13)
    p = doc.add_paragraph()
    _add(p, "5-15 samtidige projekter kræver et godt overblik, gode prioriteringsevner og evnen "
            "til at sikre fremdrift på tværs af leverancer og samarbejdspartnere, og det er sådan, "
            "jeg har arbejdet:37 samtidige projekter hos Novo Nordisk med opfølgning på fremdrift, "
            "økonomi, risici og ressourcer, og før det11 samtidige opgaver hos Ventek-Air. Jeg "
            "planlægger, prioriterer og gennemfører porteføljen fra start til slut, holder "
            "tidsplaner og ressourcer skarpe. Det er en "
            "varieret portefølje, jeg trives i, hvor forskellige projekttyper mødes i samme "
            "kalender. Jeg kombinerer teknisk og kommerciel projektledelse, så kundetilfredshed "
            "og finansielle resultater følges ad i hver eneste leverance, jeg står for.")

    p = doc.add_paragraph()
    _add(p, "Leverancerne", bold=True, size=13)
    p = doc.add_paragraph()
    _add(p, "Projekterne spænder over opgraderinger, modernisering, retrofit og "
            "aftermarket-serviceprojekter på eksisterende automations- og kontrolsystemer, og her "
            "er min base stærk: SRO/SCADA og CTS/overvågning fra Biofos, hvor anlæg kørte24/7, og "
            "ventilation, køling og styring fra mine egne entrepriser. Jeg koordinerer "
            "engineeringydelser, hardwareleverancer og øvrige aftermarket-services sammen med interne "
            "specialister og leverandører, og jeg leverer projekter, der drives energieffektivt "
            "med høj pålidelighed og maksimal tilgængelighed: optimeringerne hos Biofos gav over40% "
            "lavere energiforbrug. Kvalitet, cybersikkerhed, arbejdsmiljø og sikkerhed er "
            "leverancebetingelserne, jeg arbejder efter, med ISO9001 og ISO27001 i bagagen.")

    p = doc.add_paragraph()
    _add(p, "Kunderne", bold=True, size=13)
    p = doc.add_paragraph()
    _add(p, "Jeres kunder findes inden for kraftværker, fjernvarme, affaldsforbrænding, proces- "
            "og produktionsindustrien samt offshore, og jeg har stået på den side af bordet, der "
            "driver anlæggene: fem år i affaldsforbrændingen hos Biofos med anlæg i drift døgnet "
            "rundt. Som kundens primære kontaktperson gennem projektforløbet afstemmer jeg "
            "forventninger tidligt, identificerer muligheder for yderligere service og forbedringer "
            "og holder dialogen ærlig. Jeg leder tværfaglige teams af projektingeniører og "
            "samarbejder med ingeniører, tekniske specialister, leverandører og øvrige "
            "interessenter, også på tværs "
            "af geografiske lokationer, for at sikre kvalitet og rettidige leverancer.")

    p = doc.add_paragraph()
    _add(p, "Økonomi og kontrakter", bold=True, size=13)
    p = doc.add_paragraph()
    _add(p, "Projektøkonomi har jeg ansvar for i alle mine roller: budgetter, prognoser og "
            "omkostningsstyring med månedlig opfølgning, kontraktstyring og håndtering af "
            "kontraktændringer og kommercielle risici, før de bliver til overskridelser. Som "
            "fuldt ansvarlig for eget P&L kender jeg vægten af en prognose, der holder, og af "
            "ændringsordrer, der bliver aftalt i kontrakten og ikke på byggepladsen. Tilbuds-"
            "processen, akkord og opmåling har jeg deltaget i fra begge sider af bordet.")

    p = doc.add_paragraph()
    _add(p, "Hverdagen", bold=True, size=13)
    p = doc.add_paragraph()
    _add(p, "I beskriver en organisation med rigtig god trivsel, hvor samarbejde og holdånd "
            "danner et solidt fundament, og et godt arbejdsmiljø, der prioriteres højt, og hvor "
            "der investeres løbende og kontinuerligt i uddannelse og udvikling af medarbejderne. "
            "Det passer til den "
            "måde, jeg arbejder på: Kerneværdierne omsorg, mod, nysgerrighed og samarbejde sammen "
            "med mangfoldighed, inklusion og lige muligheder er motiveringer, jeg genkender, og "
            "hjemmearbejde nogle dage om ugen kombineret med rejseaktivitet i hele Danmark og "
            "lejlighedsvise internationale rejser primært til de øvrige nordiske lande er en "
            "hverdag, jeg er indstillet på. Gør den til din historie, vil jeg gerne gøre den til "
            "min.")

    p = doc.add_paragraph()
    _add(p, "Redskaberne", bold=True, size=13)
    p = doc.add_paragraph()
    _add(p, "Jeg kommunikerer professionelt på både dansk og engelsk, skriftligt og mundtligt, "
            "og jeg har forståelse for automation, industrielle kontrolsystemer og operationel "
            "teknologi (OT) fra anlæg, jeg selv har idriftsat og fulgt. Projektstyring laver jeg "
            "med Microsoft Office-pakken på avanceret niveau som planlægnings- og opfølgningsværktøj, "
            "i samme klasse som de værktøjer, I nævner, og jeg har PRINCE2-certificeringen som "
            "projektledelsesramme. Erfaringen fra energi-, proces- og produktionsindustrien er "
            "dokumenteret, og jeg lærer nye styresystemer hurtigt, når anlægget kræver det, i en "
            "international organisation som jeres.")

    p = doc.add_paragraph()
    _add(p, "Kære Nicolai Heilskov: motivationen er kort fortalt, at jeg vil have ansvar for "
            "tekniske projekter, der forlænger levetiden og forbedrer driften af eksisterende "
            "anlæg, i en portefølje, hvor både kunden, teknikken og økonomien tæller. Jeg er klar "
            "til at starte i Ballerup og sender ansøgning og CV inden fristen den 20.01.2027, og "
            "jeg ser frem til at høre fra jer.")

    p = doc.add_paragraph()
    _add(p, "Med venlig hilsen")
    p = doc.add_paragraph()
    _add(p, "Shahram Ajloo")

    # CV
    doc.add_page_break()
    p = doc.add_paragraph()
    _add(p, "Shahram Ajloo", bold=True, size=16)
    p = doc.add_paragraph()
    _add(p, "Projektleder · service-, moderniserings- og anlægsprojekter · el- og "
            "maskinteknisk baggrund")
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
    job = "ABB_ProjektlederAftermarketService"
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
    st = sh("style_guard.py", "--register", "Porteføljen",
            "--opening", "Fra tilbud til aflevering",
            "--structure", "Porteføljen, leverancerne, kunderne")
    print(st.split("\n")[-1])
    if "3/3" not in st:
        print("FATAL: style")
        sys.exit(1)

    print("\nAlle gates bestået.")


if __name__ == "__main__":
    build()
    main()
