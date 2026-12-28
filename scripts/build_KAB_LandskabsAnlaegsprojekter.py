#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_KAB_LandskabsAnlaegsprojekter.py
KAB - Projektleder til landskabs- og anlaegsprojekter, Omraade for Byggeri,
KAB-huset Enghavevej, Koebenhavn. Frist 11. januar 2027.
Dansk brev plus CV, one DOCX. Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #543):
  register : Fremtidens boligomraader
  aabning  : C (Stedet: boligomraadet og terrrenet som praemis)
  struktur : Programmering, anlaeg, overdragelse

User confirmations 28.12.2026 (ask_user): beboerdemokrati aabent
(ingen erfaring almene boliger, profil.md-graensen staar; kendskabet
opbygges i rollen); landskab via terrren, bla-gronne loesninger og
skybrud paa terrren direkte generelt ved siden af LAR; dansk brev + CV.
Uddannelser kun i CVet uden niveau-paaastand (standing rule).
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_KAB_LandskabsAnlaegsprojekter.docx")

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
    for line in ("KAB",
                 "Område for Byggeri, Enghavevej",
                 "Projektleder til landskabs- og anlægsprojekter"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære KAB,", space_after=8)

    para(doc,
         "Et boligområde mærker klimaet på terrænet først. "
         "Regnvandet finder vej til kælderen, stien bliver til "
         "rende ved skybrud, og ledninger under jorden bærer "
         "resten. Det er på terrænet, i beplantningen og i "
         "anlæggene mellem blokkene, at fremtidssikring bliver "
         "konkret: LAR-anlæg, landskabsbearbejdning og "
         "omlægning af ledninger, der kan gennemføres, mens "
         "beboerne bor der. At lede den slags projekter fra "
         "programmering til aflevering og overdragelse, med "
         "fagligheder og interesser samlet om ét mål, er kernen "
         "i min erfaring.")

    h1(doc, "Programmeringen: overblik før anlæg")

    para(doc,
         "Overblikket skabes i programmeringen, før projektering "
         "og anlæg sætter retning. Tidlige faser er "
         "arbejdsformen: kravspecifikation, analyser og "
         "beslutningsgrundlag med scope, økonomi, tidsplaner, "
         "antagelser og risici fulgt som ét styringsgrundlag. "
         "Programmering til aflevering og overdragelse er "
         "gennemført på anlægs- og byggeprojekter i mere end 20 "
         "år, senest med 37 samtidige CAPEX-projekter i én "
         "samlet plan på tværs af engineering, indkøb og anlæg, "
         "hvor budgetter, aftaler og ændringer blev fulgt op i "
         "samme struktur hver gang.")
    para(doc,
         "Forskellige fagligheder og interesser samles om fælles "
         "mål ved at lede rådgivere, entreprenører og øvrige "
         "parter gennem projekternes faser med samme dagsorden: "
         "tid, økonomi, kvalitet og risici. Rådgivere er styret "
         "efter ABR 18, entreprenører efter AB 18 og ABT 18, og "
         "samarbejdet med forsyningsselskaber og myndigheder om "
         "tekniske løsninger er hverdag fra forsyningsprojekter "
         "og en kommunejet forsyning med direkte "
         "myndighedskontakt.")

    h1(doc, "Anlægget: LAR, landskab og ledninger")

    para(doc,
         "Klimatilpasning og LAR-projekter er direkte erfaring "
         "på generelt niveau: lokal afledning af regnvand (LAR), "
         "separering og renovering af afløbssystemer, bassiner "
         "og bygværker samt terrænnære løsninger. "
         "Landskabsarbejder og landskabsbearbejdning skrives ind "
         "i samme arbejdsfelt via terræn, blå-grønne løsninger og "
         "håndtering af skybrudsvand på terræn, så vandet får "
         "plads på overfladen, før det når ledningerne.")
    para(doc,
         "Omlægning af ledninger under jorden og anlægsarbejder "
         "i områder, der fortsat er i brug, kræver samme overblik "
         "som store anlægsprojekter: projekteringsledelse med "
         "fagdiscipliner og grænseflader, fagtilsyn og "
         "koordinering af entreprenører i udførelsen og "
         "udbudsmateriale skrevet som eget arbejde. Supplering "
         "med nybyggeri og renovering i specialiserede teams "
         "passer ind i den arbejdsform, hvor sparring på tværs af "
         "helhedsplaner, nybyggeri og renovering er en del af "
         "rytmen.")

    h1(doc, "Overdragelsen: beslutninger forklaret klart")

    para(doc,
         "En del af stillingens kendskab skal opbygges: "
         "erfaringen fra almene boliger og beboerdemokratiet er "
         "ikke medbragt, og formidlingen til boligorganisationer, "
         "beboervalgte og beslutningstagere i beboerdemokratiet "
         "læres indefra i rollen. Det, der medbringes, er "
         "formidlingen i sig selv: tekniske og økonomiske forhold "
         "forklaret klart til både fagfolk og beslutningstagere, "
         "dokumenteret fra ledelse, bestyrelser og udvalg i andre "
         "sammenhænge samt fra politiske beslutningsgange i en "
         "kommunejet forsyning.")
    para(doc,
         "Klare beslutninger og deres konsekvenser er det, "
         "kommunikationen skal levere, uanset bordenden: hvad "
         "anlægget koster, hvad det ændrer i området, og hvornår "
         "det sker. Overdragelsen lukker arbejdet: anlæg "
         "overdraget til drift og næste fase med dokumentation "
         "samlet, så boligområderne står med løsninger, der kan "
         "drives videre. Trivsel og fællesskab i gennemførelsen "
         "er en del af kvaliteten, ikke ved siden af den.")
    para(doc,
         "KAB-huset på Enghavevej bliver arbejdspladsen, "
         "fællesskabet i Område for Byggeri den daglige ramme. "
         "Fra Måløv er København arbejdsområdet. Jeg ser frem til "
         "en samtale om, hvordan boligområdernes næste anlæg "
         "programmeres og gennemføres sammen med beboerne.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Projektleder til landskabs-, anlægs- og byggeprojekter "
         "med mere end 20 års erfaring fra programmering til "
         "aflevering og overdragelse, heraf 37 samtidige "
         "CAPEX-projekter i én samlet plan. Klimatilpasning og "
         "LAR er direkte generelt arbejdsfelt: lokal afledning af "
         "regnvand, separering, bassiner og afløbssystemer samt "
         "terræn, blå-grønne løsninger, skybrudsvand på terræn og "
         "anlæg i boligområder. Styring af tid, økonomi, kvalitet, "
         "risici, budgetter, aftaler og ændringer med rådgivere "
         "efter ABR 18 og entreprenører efter AB 18, i samarbejde "
         "med forsyningsselskaber og myndigheder. Formidling til "
         "beslutningstagere dokumenteret generelt; kendskabet til "
         "almene boliger og beboerdemokratiet opbygges i rollen. "
         "Base i Måløv, København som arbejdsområde.")

    h1(doc, "Fokusområder")

    bullet(doc,
           "Programmering og overblik: sikre, at projekterne "
           "kommer godt fra programmering til aflevering og "
           "overdragelse, med forskellige fagligheder og "
           "interesser arbejdet mod fælles mål.")
    bullet(doc,
           "Anlæg og økonomi: lede landskabs-, anlægs- og "
           "byggeprojekter med styr på tid, økonomi, kvalitet og "
           "risici, følge op på budgetter, aftaler og ændringer.")
    bullet(doc,
           "Klimatilpasning: gennemføre klimatilpasnings- og "
           "LAR-projekter med landskabsarbejder, terræn og "
           "omlægning af ledninger under jorden.")
    bullet(doc,
           "Parter og myndigheder: lede rådgivere, entreprenører "
           "og øvrige parter og samarbejde med "
           "forsyningsselskaber og myndigheder om tekniske "
           "løsninger.")
    bullet(doc,
           "Kommunikation: sikre klar kommunikation med "
           "boligorganisationer og beboervalgte om beslutninger og "
           "konsekvenser, med det almene beboerdemokrati som "
           "kendskab, der opbygges i rollen.")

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
         "Programmering og styring: tidlige faser som direkte "
         "erfaring med kravspecifikation, analyser og "
         "beslutningsgrundlag, scope, økonomi, tidsplaner, "
         "antagelser og risici fulgt som ét styringsgrundlag. "
         "37 samtidige CAPEX-projekter og 11 samtidige "
         "anlægsprojekter i én samlet plan, budgetter, aftaler og "
         "ændringer fulgt op i samme struktur, frem mod "
         "aflevering og overdragelse til drift og næste fase.")
    para(doc,
         "Klima, landskab og anlæg: klimatilpasning og "
         "LAR-projekter med lokal afledning af regnvand, "
         "separering, bassiner, bygværker og renovering af "
         "afløbssystemer på generelt niveau. Landskabsarbejder og "
         "landskabsbearbejdning via terræn, blå-grønne løsninger "
         "og skybrudsvand på terræn. Omlægning af ledninger under "
         "jorden og anlægsarbejder generelt, projekteringsledelse "
         "med fagdiscipliner, fagtilsyn og koordinering af "
         "entreprenører samt udbudsmateriale skrevet selv ved siden "
         "af nybyggeri og renovering som arbejdsfelter.")
    para(doc,
         "Parter og formidling: rådgivere styret efter ABR 18, "
         "entreprenører efter AB 18 og ABT 18 og samarbejde med "
         "forsyningsselskaber, myndigheder, VVM og miljøtilladelser "
         "samt politiske beslutningsgange som dokumenteret ramme. "
         "Tekniske og økonomiske forhold formidlet klart til "
         "fagfolk og beslutningstagere generelt; almene boliger og "
         "beboerdemokratiet er kendskab, der opbygges i rollen. "
         "Tydelig kommunikation på dansk, mundtligt og skriftligt, "
         "med base i Måløv og København som arbejdsområde samt "
         "helhedsplaner som teamramme.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Projektleder landskabs- og anlægsprojekter, KAB: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
