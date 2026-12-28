#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Bravida_ElInfrastruktur.py
Bravida (via Moment Professionals) - Projektleder til el-infrastruktur,
El-Infrastruktur Oest, Broendby (job nr. 205273).
Dansk brev plus CV, one DOCX. Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #542):
  register : Fra opstart til sidste regning
  aabning  : H (Dagsforloebet: morgenen begynder ved tavlen paa pladsen)
  struktur : Overtagelsen, pladsen, afleveringen

User confirmations 28.12.2026 (ask_user): ledelse af egne elektrikere
og montoerer paa pladsen direkte generelt (formaend som daglig
pladsledelse/samarbejde, ingen formandstitel paastaaet); hoejspaending
generelt med graenser (delprojektering af traecer, generelle MV/HV-omraader,
ingen navngivne stationer/niveauer); dansk brev + CV. Maskinmester-sporet
i opslaget; elautoriseret maskinmester, aldrig elinstallatoer.
Uddannelser kun i CVet uden niveau-paaastand (standing rule).
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Bravida_ElInfrastruktur.docx")

NAME = "Shahram Ajloo"
CONTACT = "+45 93 99 95 14 | ajlooshahram@gmail.com | M\u00e5l\u00f8v, Denmark | linkedin.com/in/shahramajloo"
CONTACT_CV = "M\u00e5l\u00f8v, Denmark \u00b7 ajlooshahram@gmail.com \u00b7 +45 93 99 95 14 \u00b7 linkedin.com/in/shahramajloo"


def configure(doc):
    st = doc.styles

    normal = st["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.line_spacing = 1.08

    rpr = normal.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for a in ("w:ascii", "w:hAnsi", "w:cs"):
        rfonts.set(qn(a), "Calibri")

    for hname, before, after in (("Heading 1", 12, 3), ("Heading 2", 10, 3)):
        h = st[hname]
        h.font.name = "Calibri"
        h.font.size = Pt(12)
        h.font.bold = True
        h.font.italic = False
        h.font.color.rgb = RGBColor(0, 0, 0)
        h.paragraph_format.space_before = Pt(before)
        h.paragraph_format.space_after = Pt(after)
        h.paragraph_format.keep_with_next = True
        h.paragraph_format.line_spacing = 1.0
        hrpr = h.element.get_or_add_rPr()
        hrfonts = hrpr.find(qn("w:rFonts"))
        if hrfonts is None:
            hrfonts = OxmlElement("w:rFonts")
            hrpr.append(hrfonts)
        for a in ("w:ascii", "w:hAnsi", "w:cs"):
            hrfonts.set(qn(a), "Calibri")
        for tag in ("w:color", "w:sz", "w:szCs", "w:u"):
            el = hrpr.find(qn(tag))
            if el is not None:
                h.element.get_or_add_rPr().remove(el)
                hrpr.append(el)

    lb = st["List Bullet"]
    lb.font.name = "Calibri"
    lb.font.size = Pt(10.5)
    lb.font.color.rgb = RGBColor(0, 0, 0)
    lb.paragraph_format.space_after = Pt(3)
    lb.paragraph_format.line_spacing = 1.05

    for section in doc.sections:
        section.top_margin = Cm(2)
        section.bottom_margin = Cm(2)
        section.left_margin = Cm(2)
        section.right_margin = Cm(2)


def para(doc, text, style=None, bold=False, size=None, align=None,
         space_after=None, keep_with_next=None):
    p = doc.add_paragraph(style=style)
    r = p.add_run(text)
    if bold:
        r.bold = True
    if size:
        r.font.size = Pt(size)
    if align is not None:
        p.alignment = align
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    if keep_with_next is not None:
        p.paragraph_format.keep_with_next = keep_with_next
    return p


def h1(doc, text):
    pg = doc.add_paragraph(text, style="Heading 1")
    pg.paragraph_format.keep_with_next = True
    return pg


def bullet(doc, text):
    return doc.add_paragraph(text, style="List Bullet")


def name_block(doc, contact=CONTACT):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(NAME)
    r.bold = True
    r.font.size = Pt(17)
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(10)
    r2 = p2.add_run(contact)
    r2.font.size = Pt(9.5)


def letter(doc):
    name_block(doc)

    para(doc, "28. december 2026", space_after=8)
    for line in ("Bravida",
                 "El-Infrastruktur Øst, Brøndby",
                 "Projektleder til el-infrastruktur"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære Liv Skakfjord Magnussen,", space_after=8)

    para(doc,
         "Morgenen på en byggeplads begynder sjældent ved "
         "skrivebordet. Den begynder ved tavlen, hvor dagens "
         "montage ligger, og hvor formanden og jeg er enige om, "
         "hvad der skal nås, før stilladset flyttes. Resten af "
         "ugen bæres af de samme beslutninger: økonomien fulgt "
         "til sidste regning, ændringer prissat i det øjeblik, de "
         "opstår, og en kunde, der ringer igen, fordi "
         "afleveringen holdt. Det er den hverdag, rollen i "
         "El-Infrastruktur Øst beskrives med, og det er den "
         "arbejdsform, entrepriserne er drevet efter i egen "
         "virksomhed med fuldt P&L-ansvar.")

    h1(doc, "Overtagelsen: vundet projekt, samlet ansvar")

    para(doc,
         "Når et projekt er vundet, overtager projektlederen "
         "ansvaret for kunde, økonomi, planlægning og udførelse "
         "i én rolle. Den overtagelse er kendt fra den udførende "
         "side: tilbud og beregning på eget ansvar, opstart med "
         "udbudsmateriale, indkøb og aftaler med leverandører og "
         "underentreprenører, kontrakter fulgt efter AB 18 og "
         "ABT 18. Baggrunden er maskinmester med elautorisation "
         "og elektrikerhåndværk fra bunden, så tilbuddet og "
         "udførelsen taler samme sprog.")
    para(doc,
         "Fem Bravida-afdelinger arbejder sammen om "
         "el-entreprisen på det humanitære varelager i Nordhavn, "
         "og netop den form, flere afdelinger om ét projekt, "
         "kræver, at overtagelsen er skarp: grænseflader mellem "
         "afdelingerne, én økonomistyring og én tidsplan, som "
         "alle kan regne på.")

    h1(doc, "Pladsen: formænd, montører og produktion")

    para(doc,
         "Formændene leder arbejdet derude, og projektlederen er "
         "på pladsen, når produktionen har brug for det, en "
         "tredjedel til halvdelen af ugen. Ledelse af egne "
         "elektrikere og montører på skiftende byggepladser har "
         "været daglig praksis: planlægning af dagen, akkord og "
         "opmåling sammen med dem, der udførte arbejdet, og "
         "opfølgning på kvalitet og sikkerhed tæt på montagen. "
         "Spørgsmålene til formænd og montører stilles på "
         "pladsen, ikke fra kontoret, og svarene bruges samme dag.")
    para(doc,
         "Montører deles på tværs af afdelingens projekter "
         "efter, hvor behovet er størst, og viden deles med "
         "kollegerne, så afdelingens projekter lykkes, også dem, "
         "der ikke er ens egne. Den prioritering er kendt fra "
         "porteføljedrift med 37 samtidige projekter i én samlet "
         "plan, hvor ressourcer og folk blev fordelt efter behov "
         "frem for efter ejerforhold til det enkelte projekt.")

    h1(doc, "Afleveringen: kontrakten holdt til sidste regning")

    para(doc,
         "Kontraktens vilkår holdes fast, og ændringer "
         "prissættes, også over for en kunde med god relation. "
         "Regulering af mer- og mindrearbejde, opmåling af "
         "udført arbejde og opgørelse sammen med den udførende "
         "er det daglige håndværk bag den sætning, med "
         "afleveringsdokumentation og KS som styring undervejs "
         "frem mod afleveringsforretningen. Målet er en "
         "aflevering, hvor kunden ringer igen med den næste "
         "opgave, fordi økonomien, kvaliteten og tidsplanen "
         "holdt hele vejen.")
    para(doc,
         "El-infrastrukturen i afdelingen spænder fra "
         "højspændingskabler og stationer til elkedler til "
         "fjernvarme og el-installationer i større byggerier. "
         "Erfaringen dækker højspændingsområdet på generelt "
         "niveau: praktisk arbejde med MV/HV-stationer, "
         "delprojektering af højspændingskabeltracéer mellem "
         "stationer uden ansvar for hele tracéet, og de generelle "
         "MV/HV-områder som kabler, transformere, koblingsanlæg, "
         "relæer, RTU og SCADA, jording og overspændingsbeskyttelse. "
         "Opslaget behøver ingen specialist på området, og det er "
         "styrken ved at lære af formænd og kolleger, der kan "
         "noget andet.")
    para(doc,
         "Afdelingen tilbyder uddannelse og værktøjer, så "
         "projektlederen bliver klædt på i hverdagen. Den "
         "indstilling, at kompetencer bygges sammen på holdet, "
         "passer til en baggrund, hvor tværfaglig sparring har "
         "været arbejdsformen. Fra Måløv er Brøndby "
         "arbejdsområdet, med pladsen som den anden arbejdsplads. "
         "Jeg ser frem til en samtale om overtagelsen af "
         "entreprisen i Nordhavn og de næste opgaver i afdelingen.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Entreprenør-projektleder og elautoriseret maskinmester "
         "(LV/MV/HV) med fuldt P&L-ansvar for el-, service- og "
         "entrepriseopgaver. Entrepriser er drevet fra tilbud til "
         "aflevering hos udførende entreprenør, herunder tilbud "
         "og beregning, indkøb, underentreprenører og "
         "kontrakter efter AB 18. Ledelse af egne elektrikere og "
         "montører på skiftende byggepladser som daglig praksis, "
         "med formænd som daglig ledelse på pladsen. Akkord, "
         "opmåling og regulering af mer- og mindrearbejde som "
         "dokumenteret håndværk frem mod aflevering, hvor kunden "
         "ringer igen. Højspænding på generelt niveau: praktisk "
         "arbejde med MV/HV-stationer, delprojektering af "
         "kabeltracéer og de generelle MV/HV-områder. Base i "
         "Måløv, Brøndby som arbejdsområde.")

    h1(doc, "Fokusområder")

    bullet(doc,
           "Overtagelsen: tage ejerskab fra overdragelsen, når "
           "projektet er vundet, med ansvar for kunde, økonomi, "
           "planlægning og udførelse i én rolle frem til den "
           "sidste regning er betalt.")
    bullet(doc,
           "Opstart og kontrakter: udbudsmateriale, indkøb og "
           "aftaler med leverandører og underentreprenører i "
           "opstarten, kontrakter efter AB 18 holdt fast i "
           "udførelsen, ændringer prissat også over for en god "
           "kunde.")
    bullet(doc,
           "Pladsen: være på byggepladsen en tredjedel til "
           "halvdelen af tiden, lede egne elektrikere og montører "
           "i det daglige og stille de rigtige spørgsmål til "
           "formænd og montører, når produktionen har brug for det.")
    bullet(doc,
           "El-infrastruktur: højspændingskabler, stationer og "
           "forsyningsanlæg på generelt niveau, herunder "
           "MV/HV-stationer i drift og anlæg, delprojektering af "
           "tracéer og elkedler til fjernvarme som arbejdsfelt.")
    bullet(doc,
           "Aflevering og holdet: dele montører og viden med "
           "kollegerne, så afdelingens projekter lykkes, og "
           "aflevere projekter, hvor kunden ringer igen med den "
           "næste opgave.")

    h1(doc, "Erfaring")

    para(doc, "Data Power Consultant ApS \u00b7 K\u00f8benhavn \u00b7 CTO for AI-afdelingen og autoriseret maskinmester, ansvarlig for elteknik og ventilation",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 til nu \u00b7 fuldt P&L-ansvar \u00b7 f\u00f8rte elaktiviteterne videre fra ELOHVAC fra november 2026",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Ledte en AI-afdeling p\u00e5 4 til 10 personer i matrix over to parallelle organisationer med \u00e9n f\u00e6lles plan og skriftlige prioriteringer.")
    bullet(doc,
           "Kundeimplementeringer k\u00f8rte fra krav og arkitektur til idrifts\u00e6ttelse, dokumentation og overdragelse til kundedrift med modtagersiden involveret fra start.")
    bullet(doc,
           "LLM-API'er og AI-agenter gik fra proceskortl\u00e6gning til produktionsbrug med opf\u00f8lgning p\u00e5 nyttev\u00e6rdien i hverdagen.")
    bullet(doc,
           "Elteknik og ventilation forts\u00e6tter i Data Power med fem elektrikere, tre l\u00e6rlinge, tilbud, opm\u00e5ling og kvalitetsdokumentation.")

    para(doc, "ELOHVAC ApS \u00b7 K\u00f8benhavn \u00b7 Indehaver, teknisk direkt\u00f8r og autoriseret maskinmester (LV/MV/HV)",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "maj 2023 til november 2026 (virksomhed lukket) \u00b7 fuldt P&L-ansvar",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "El-, ventilations- og klimainstallationer til erhvervskunder, fra akutte udkald til overdragede anl\u00e6g.")
    bullet(doc,
           "Tilbud, beregning, planl\u00e6gning, materialer og underentrepren\u00f8rer l\u00e5 under \u00e9n plan med kvalitetskontrol og overdragelsesdokumentation til sidst.")
    bullet(doc,
           "Fem elektrikere og tre l\u00e6rlinge blev ledet gennem daglig planl\u00e6gning, 1:1-samtaler, performancereviews, struktureret opl\u00e6ring og sikkerhedsopf\u00f8lgning p\u00e5 skiftende pladser.")
    bullet(doc,
           "Tilbudsberegning, tidsplaner, kvalitetstjeklister og KPI-dashboards k\u00f8rte med AI-underst\u00f8ttelse og l\u00f8ftede produktiviteten med over 40 %.")

    para(doc, "Novo Nordisk A/S \u00b7 Kalundborg og Bagsv\u00e6rd \u00b7 Senior Commissioning Engineer og Project Manager, Electrical Systems",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "november 2022 til juli 2024 \u00b7 37 samtidige CAPEX-projekter, DKK 2-10 mio. hver",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "CIP/SIP-anl\u00e6g, tanke, procesr\u00f8r og instrumentering blev idriftsat og testet i GMP-milj\u00f8 med FAT/SAT inde i IQ/OQ/PQ-kvalificering.")
    bullet(doc,
           "37 projekter blev fulgt p\u00e5 fremdrift, \u00f8konomi, risici og ressourcer p\u00e5 tv\u00e6rs af engineering, indk\u00f8b og anl\u00e6g.")
    bullet(doc,
           "Nul kritiske afvigelser ved overdragelse, fordi dokumentation blev skrevet, mens arbejdet foregik.")
    bullet(doc,
           "Tv\u00e6rfaglig ledelse af 25 specialister holdt afh\u00e6ngigheder mellem projekter i \u00e9n plan.")
    bullet(doc,
           "Tavler og styresystemer l\u00e5 i omfanget sammen med UPS, n\u00f8dbelysning, ABA/ABV og PDS. Gentagne fejl blev arbejdet med A3, 5 Whys og Ishikawa.")
    bullet(doc,
           "Energiomkostninger faldt 40 % gennem et PDCA-program, m\u00e5lt mod den tidligere baseline.")
    bullet(doc,
           "SAP d\u00e6kkede \u00f8konomi, aktiver og omkostninger med m\u00e5nedlig rapportering til ledelse og klientorganisation.")

    para(doc, "Ventek-Air \u00b7 K\u00f8benhavn \u00b7 Projekt- og v\u00e6rkstedsmanager",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "januar 2022 til november 2022 \u00b7 ventilationsanl\u00e6g \u00b7 team p\u00e5 14",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "11 samtidige anl\u00e6gsprojekter fra specifikation til formel overdragelse, ledet i dagligt arbejde med et team p\u00e5 14.")
    bullet(doc,
           "Tilbud, underentrepren\u00f8rer, aftalegrundlag og sikkerhedsdokumentation delte \u00e9n ugerytme med daglige tavlem\u00f8der.")
    bullet(doc,
           "Standardiserede rutiner gav et markant l\u00f8ft i leveringskapaciteten, hvor flaskehalsene havde ligget.")

    para(doc, "Biofos (Lynetten) \u00b7 K\u00f8benhavn \u00b7 Drifts- og vedligeholdelsesleder / v\u00e6rkstedstekniker",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "august 2017 til januar 2022 \u00b7 24/7-drift",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Kritisk elektrisk og mekanisk drift hele d\u00f8gnet: pumper, HVAC, h\u00f8jsp\u00e6ndingstavler og SCADA, herunder praktisk kedel- og damparbejde.")
    bullet(doc,
           "Forebyggende vedligehold, akut fejlfinding og reservedelsflow holdt anl\u00e6gget klar til n\u00e6ste skift.")
    bullet(doc,
           "5S, Standard Work og PDCA p\u00e5 v\u00e6rksted og lager. Skiftdisciplin d\u00e6kkede LOTO, risikovurdering, arbejdspladsvurderinger og n\u00e6rved-h\u00e6ndelsesrapportering.")

    para(doc, "ARJ Engineering \u00b7 Teheran \u00b7 Elektromekanisk ingeni\u00f8r og produktionsteamsleder",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "december 2003 til marts 2010 \u00b7 maskinv\u00e6rkstedsteam p\u00e5 12",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Produktionsledelse af teknikere, mont\u00f8rer og ingeni\u00f8rer med skifteplanl\u00e6gning, materialer og m\u00e5lopf\u00f8lgning.")
    bullet(doc,
           "Fejldiagnosticering og reparation p\u00e5 industrielle elektriske og mekaniske anl\u00e6g. Produktportef\u00f8ljearbejde d\u00e6kkede motorer, pumper og nedd\u00e6nkbare pumper over produktets livscyklus.")

    h1(doc, "Uddannelse og certificeringer")

    para(doc, "B.Tech (EQF6), Technology Management og Mechanical Engineering, Copenhagen School of Marine Engineering og Technology Management, 2017-2022, GPA 7,6/12",
         space_after=3)
    para(doc, "Elektromekanisk ingeni\u00f8r (EQF6), Electrical og Mechanical Plant Design, Tehran Technical University, 1999-2003",
         space_after=3)
    para(doc, "Dansk el-autorisation (LV/MV/HV) som autoriseret maskinmester, Sikkerhedsstyrelsen, maj 2023",
         space_after=3)
    para(doc, "PRINCE2 Certified Project Leader, AXELOS/PeopleCert",
         space_after=3)
    para(doc, "K\u00f8leteknik og klimaanl\u00e6g (AMU), Mercantec, 2021",
         space_after=3)
    para(doc, "HF, matematik og fysik, VUC, 2012-2017",
         space_after=3)
    para(doc, "STCW-certifikater (A-III/1, VI/5, VI/6, VI/6-1, V/1-1, V/1-2), Danish Maritime Authority, 2021-2023",
         space_after=3)



    h1(doc, "Kompetencer og systemer")

    para(doc,
         "Entreprise og økonomi: tilbud og beregning, planlægning, "
         "materialestyring, indkøb og underentreprenører med "
         "fuldt P&L-ansvar hos udførende entreprenør. Kontrakter "
         "efter AB 18 og ABT 18 med udbudsmateriale og tekniske "
         "specifikationer skrevet som eget arbejde. Akkordbreve, "
         "opmåling af udført arbejde, tildeling af akkord til sjak "
         "og regulering af mer- og mindrearbejde som dokumenteret "
         "praksis frem mod afleveringsforretning med KS og "
         "afleveringsdokumentation.")
    para(doc,
         "El-teknik og højspænding: fagligt ansvar for "
         "projektering af eltavler, forsyning, distribution og "
         "tekniske installationer. Højspændingsanlæg og stationer "
         "i anlægsprojekter generelt, praktisk arbejde med "
         "MV/HV-stationer og delprojektering af "
         "højspændingskabeltracéer mellem stationer, uden ansvar "
         "for hele tracéet og uden navngivne anlæg eller "
         "spændingsniveauer. De generelle MV/HV-områder, kabler, "
         "transformere, koblingsanlæg, beskyttelsesrelæer, "
         "RTU/SCADA, jording og overspændingsbeskyttelse, indgår "
         "som faglig indsigt. Afdelingens arbejdsfelt med elkedler "
         "til fjernvarme og el-installationer i tunneller og "
         "større byggerier matches af den brede eltekniske praksis.")
    para(doc,
         "Plads og ledelse: ledelse af egne elektrikere og "
         "montører på skiftende byggepladser med daglig "
         "planlægning, kvalitetssikring og sikkerhedsopfølgning "
         "tæt på montagen, formændene som daglig ledelse derude. "
         "Fordeling af montører og ressourcer på tværs af "
         "projekter efter behov, kendt fra porteføljestyring med "
         "én samlet plan. Dansk sprog mundtligt og skriftligt i "
         "daglig kontakt med kunder, formænd og kolleger, med "
         "base i Måløv og Brøndby som arbejdsområde, pladsen som "
         "den anden arbejdsplads.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Projektleder el-infrastruktur, Bravida: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
