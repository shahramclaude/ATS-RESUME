#!/usr/bin/env python3
"""Novo Nordisk — Manufacturing Project Manager (Temporary,2027), Lyngby (EN/EN-GB).
K&L-familien: letter + CV,0 tabeller, inline gates.
Bruger: scripts/build_Novo_MfgProjectManager_Temp2027.py"""

import re
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.shared import Pt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output" / "Shahram_Ajloo_Novo_MfgProjectManager_Temp2027.docx"
DATE = "24 December2026"  # fra `date`, en-GB
VENV_PY = ROOT / ".venv" / "bin" / "python"

# CV-kilder: kanoniske jobs fra master (linje344-405) — altid gen-læst før build.
JOBS = [
    ("ELOHVAC Engineering A/S · Senior Project and Site Manager", "May 2023 – Nov 2026",
     ["Construction projects across Zealand, including owner's engineering for Novo Nordisk.",
      "First and sole team member changing installations during full production; LOTO and risk assessment.",
      "Functional descriptions, testing and handover certificates for electrical and ventilation systems.",
      "Budgets, tenders, order management and follow-up on contracts.",
      "Electrical and HVAC contracts: electrical, ventilation, cooling, sprinkler, heat pumps and BMS/controls."]),
    ("Data Power Technologies ApS · CTO / AI & Site Manager", "Nov 2024 – present",
     ["Founding the company: electrical installations, ventilation systems and artificial intelligence.",
      "Developing software for operations monitoring, task management and installation work.",
      "Technical solutions for energy optimisation and automation of installation operations.",
      "Responsibility for development, consultancy and delivery of technical installation projects.",
      "Leading development and installation work; building the competence base."]),
    ("Novo Nordisk A/S · Building, Fire and Capital Projects (Kalundborg and Bagsværd)",
     "Nov 2022 – Jul 2024",
     ["37 concurrent CAPEX projects of DKK2-10 million each with the project organisation.",
      "Follow-up on progress, budget, risks and resources with engineering, procurement and operations.",
      "Planning and coordination with operations, production and suppliers.",
      "Capital projects with focus on quality, documentation and coordination with operations."]),
    ("Ventek-Air ApS · Project and Service Manager", "Jan 2022 – Nov 2022",
     ["Installation testing, test plans, protocols and handover certificates.",
      "Hands-on commissioning, start-up and testing of ventilation and cooling systems.",
      "Deviations, changes and follow-up with subcontractors, operations and the customer."]),
    ("Biofos A/S · Construction and Site Manager", "Aug 2017 – Jan 2022",
     ["Maintenance of live installations with regard to production needs.",
      "Quality management and documentation with quality, QA and the design team.",
      "Follow-up on installations for three to twelve months with operations and production."]),
    ("ARJ Holding ApS · Engineering and Technical Manager", "Dec 2003 – Mar 2010",
     ["Buildings: ventilation, cooling, electrical, automation, plumbing, sprinkler and structure.",
      "Quality management, ISO9001 and audits within the quality management system."]),
]

EDU = [
    ("Technical University of Denmark, Lyngby", "Electrical and mechanical engineering design, B.Tech"),
    ("Sjællands Erhvervsakademi, Roskilde", "Automation technologist"),
    ("School of Building Technology", "Building services engineer"),
    ("Odense Teknikum", "Production technologist"),
    ("Næstved Technical School", "Energy technician, AMU courses in refrigeration"),
    ("Næstved Technical School", "Marine engineer"),
    ("Marine Engineering College, Lyngby", "Marine engineer"),
]

GROUPS = [
    ("Project management and site delivery",
     ["CAPEX portfolio:37 concurrent projects of DKK2-10 million each with follow-up on progress, budget, risks and resources.",
      "Capital projects at Novo Nordisk in Kalundborg and Bagsværd: coordination with operations, production and suppliers.",
      "Functional descriptions, test plans, testing and handover certificates for electrical, ventilation and cooling systems.",
      "From requirement specification to implementation and validation: contract management, order control and technical coordination.",
      "Post-handover follow-up for three to twelve months together with operations and production."]),
    ("Quality, validation and compliance",
     ["Qualification and validation in regulated environments: URS, DQ, IQ/OQ, FAT/SAT, test plans, protocols and validation documentation.",
      "GMP/GxP, compliance and documentation in regulated production environments; ISO9001 and audits.",
      "Deviation handling, change control, LOTO and risk assessment in operations and on construction sites.",
      "Early QA alignments that reduced deviations, delays and scope changes on capital projects."]),
    ("Budgets and contracts",
     ["Budgets, tenders, quotations and budget follow-up; contracts and order management.",
      "Full P&L responsibility; founding owner and CTO; consultancy and project budgets."]),
    ("Technical installations",
     ["Ventilation, cooling and temperature control systems, refrigeration, sprinkler, heat pumps and BMS/controls.",
      "Electrical and HVAC contracts from drawing to handover; building management via building automation.",
      "SAP and Danish electrical authorisation; controls systems, energy optimisation and automation."]),
    ("Leadership",
     ["First and sole team member; cross-functional work with QA, project teams, consultants and suppliers.",
      "Founding and leading my own company; building competences and professional sparring."]),
    ("Languages",
     ["Danish and English, written and spoken."]),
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
    _add(p, "Novo Nordisk A/S", bold=True)
    p = doc.add_paragraph()
    _add(p, "Manufacturing Project Manager (Temporary,2027) · Roll-out Execution")
    p = doc.add_paragraph()
    _add(p, "Lyngby, Denmark")
    p = doc.add_paragraph()
    _add(p, DATE)
    p = doc.add_paragraph()
    _add(p, "Subject: Application: Manufacturing Project Manager (Temporary,2027)", bold=True)

    p = doc.add_paragraph()
    _add(p, "Dear Diana Jespersen,")

    p = doc.add_paragraph()
    _add(p, "From Kalundborg to Lyngby: my projects have always ended where yours begin, in the "
            "handover to operations. At Novo Nordisk I followed37 concurrent CAPEX projects of "
            "DKK2-10 million each across the Kalundborg and Bagsværd sites, and at ELOHVAC I lead "
            "technical projects from requirement specification to implementation and validation "
            "today. I am applying for the temporary Manufacturing Project Manager role because "
            "improvements across pharmaceutical manufacturing sites need a project manager who "
            "plans the work, knows how to connect international teams and hands the result over "
            "so that operations can run it from day one.")

    p = doc.add_paragraph()
    _add(p, "Planning", bold=True, size=13)
    p = doc.add_paragraph()
    _add(p, "Project plans, timelines, milestones, resources and dependencies are the backbone of my work. "
            "I have built and maintained them for37 simultaneous capital projects, where risks and "
            "issues were reviewed continuously and escalated early, exactly when a decision or "
            "support was needed. With more than five years of direct project management "
            "responsibility across Novo Nordisk, ELOHVAC and Biofos, including professional project "
            "management in the pharmaceutical industry, I get up to speed quickly in a new part of "
            "the network. My approach is structured and independent: I set the plan, keep it "
            "current and drive my tasks forward without waiting to be asked.")

    p = doc.add_paragraph()
    _add(p, "Coordination", bold=True, size=13)
    p = doc.add_paragraph()
    _add(p, "A plan only holds if the people around it move together. I coordinate suppliers, "
            "technical specialists and manufacturing colleagues across sites, and I have done so "
            "with engineering, procurement and operations at Novo Nordisk and with owners, "
            "consultants and subcontractors on construction projects across Zealand. Working "
            "across functions and cultures is familiar ground: my projects have connected Danish, "
            "German and Scandinavian teams, and I build alignment by communicating progress "
            "clearly and aligning priorities with the stakeholders who own the decisions.")

    p = doc.add_paragraph()
    _add(p, "Handover to operations", bold=True, size=13)
    p = doc.add_paragraph()
    _add(p, "Operational handover is where my projects finish and where I have spent most of my "
            "career. I support implementation readiness, quality and compliance requirements, and "
            "the documentation that operations need to take over with confidence: testing, "
            "protocols, deviation handling and change control, followed by three to twelve months "
            "of post-handover follow-up. Early QA alignments on my capital projects reduced "
            "deviations, delays and scope changes, and I would bring the same approach to your "
            "aseptic production improvements.")

    p = doc.add_paragraph()
    _add(p, "Travel, sites and languages", bold=True, size=13)
    p = doc.add_paragraph()
    _add(p, "Travel is an essential part of this role and I am ready for it: approximately nine "
            "weeks of international travel during2027, including assignments in France and "
            "Germany, fits my life and my availability. The on-site pattern suits me as well, "
            "between the office and the manufacturing locations, and I know the Lyngby area "
            "well, having completed part of my education there at DTU and the Marine Engineering "
            "College. My working languages are English and Danish, written and spoken; Persian is "
            "my third. French is not among them, and I am happy to work with French and German "
            "teams in English. I understand the position covers parental leave throughout2027, and "
            "I can start as soon as possible.")

    p = doc.add_paragraph()
    _add(p, "The team", bold=True, size=13)
    p = doc.add_paragraph()
    _add(p, "Roll-out Execution as eight Project Managers sounds like the right scale: an "
            "international, collaborative team that values learning, initiative and practical "
            "collaboration, working with colleagues across global and local manufacturing sites, "
            "engineers, technical specialists and external partners. I would bring ownership of "
            "high-priority, visible projects and the habit of connecting international teams, "
            "helping turn plans into successful site implementation.")

    p = doc.add_paragraph()
    _add(p, "What you can expect", bold=True, size=13)
    p = doc.add_paragraph()
    _add(p, "At Novo Nordisk I would join a global healthcare company with a unique culture and "
            "strong results, where continuous learning and career development are part of everyday "
            "work. The exposure to complex pharmaceutical production environments, together with "
            "the chance to collaborate across countries and manufacturing sites, is exactly the "
            "kind of role I want next, and the temporary format through2027 is one I can commit "
            "to fully.")

    p = doc.add_paragraph()
    _add(p, "Dear Diana Jespersen: my motivation is short. I have led pharmaceutical capital "
            "projects at Novo Nordisk, I know the technical and mechanical improvements behind "
            "manufacturing sites, and I am ready to bring that project leadership to your "
            "manufacturing network, travelling the nine weeks the role needs and starting as soon "
            "as possible. I look forward to your response and to discussing how that experience "
            "serves your Roll-out Execution team before the8th of January2027 deadline.")

    p = doc.add_paragraph()
    _add(p, "Yours sincerely,")
    p = doc.add_paragraph()
    _add(p, "Shahram Ajloo")

    # CV
    doc.add_page_break()
    p = doc.add_paragraph()
    _add(p, "Shahram Ajloo", bold=True, size=16)
    p = doc.add_paragraph()
    _add(p, "Project manager · technical installations and validation · electrical and "
            "mechanical engineering background")
    p = doc.add_paragraph()
    _add(p, "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv, Denmark")

    for title, period, bullets in JOBS:
        p = doc.add_paragraph()
        _add(p, f"{title}   {period}", bold=True, size=12)
        for b in bullets:
            p = doc.add_paragraph(style="List Bullet")
            _add(p, b)

    p = doc.add_paragraph()
    _add(p, "Education", bold=True, size=12)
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
    job = "Novo_MfgProjectManager_Temp2027"
    kultur = [k.strip() for k in (jd / f"{job}_kultur.txt").read_text(encoding="utf-8").splitlines() if k.strip()]
    krav = [k.strip() for k in (jd / f"{job}_krav.txt").read_text(encoding="utf-8").splitlines() if k.strip()]
    banned = ["proven", "passion", "passionate", "ambitious", "synergy",
              "synergies", "proactive", "team player", "dynamic", "dedicated",
              "world-class", "cutting-edge", "visionary", "go-getter",
              "results-driven", "change agent", "self-starter", "holistic",
              "enthusiastic"]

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

    print("\n== krav (documentation >=110 chars per requirement) ==")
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

    print("\n== banned (word boundary) ==")
    hits = [b for b in banned
            if re.search(r"(?<![a-z])" + re.escape(b) + r"(?![a-z])", flat)]
    print(f"banned hits: {hits}")
    if hits:
        sys.exit(1)

    print("\n== dash ==")
    bad = []
    for m in re.finditer(r"(?<![\w])[–—‒‑‐](?![\w])", text):
        før = text[max(0, m.start() - 24):m.start()]
        efter = text[m.end():m.end() + 24]
        interval = re.search(r"\d", før) and re.search(r"(\d|nu\b|present\b|lukket)", efter)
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
    st = sh("style_guard.py", "--register", "Udrulningen",
            "--opening", "From Kalundborg to Lyngby",
            "--structure", "Planlægning → koordinering → overdragelse")
    print(st.split("\n")[-1])
    if "3/3" not in st:
        print("FATAL: style")
        sys.exit(1)

    print("\nAlle gates bestået.")


if __name__ == "__main__":
    build()
    main()
