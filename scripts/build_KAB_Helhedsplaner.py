#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_KAB_Helhedsplaner.py
KAB - Seniorbyggeprojektledere til stoerre helhedsplaner, Omraade for
Byggeri, KAB-huset Enghavevej, Koebenhavn. Frist 11. januar 2027.
Dansk brev plus CV, one DOCX. Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #544):
  register : Retningen foer delprojekterne
  aabning  : E (Tidsforskydningen: retningen afgoeres i programmeringen,
             laenge foer delprojekterne laases)
  struktur : Retningen, afhaengighederne, opfoelgningen

User confirmations 28.12.2026 (ask_user): samlet tovholder/projektleder
paa renoverings- og ombygningsprojekter direkte generelt (plan, budget,
entreprenoerer; Boligkontoret-graensen gjaldt kun den sag); beboerdemokrati
aabent baeret over fra KAB landskab-sagen samme dag (opbygges i rollen);
dansk brev + CV. Uddannelser kun i CVet uden niveau-paaastand (standing rule).
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_KAB_Helhedsplaner.docx")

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
                 "Seniorbyggeprojektleder til større helhedsplaner"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære KAB,", space_after=8)

    para(doc,
         "En helhedsplan bliver afgjort længe før det første "
         "stillads rejses. Den bliver afgjort i programmeringen, "
         "hvor retningen sættes, og hvor budget, tidsplan og "
         "risici endnu kan flyttes uden at koste beboerne noget. "
         "Når delprojekterne først låses fast, er det "
         "opfølgningen, der holder helheden samlet: aftaler fulgt "
         "til dørs, afhængigheder håndteret i tide og beslutninger "
         "truffet på et fælles grundlag. Den rækkefølge, retning "
         "før delprojekter, er arbejdsformen bag mere end 20 års "
         "ledelse af komplekse bygge- og renoveringsprojekter.")

    h1(doc, "Retningen: programmering og fælles grundlag")

    para(doc,
         "Samlet tovholder på renoverings- og "
         "ombygningsprojekter er dokumenteret arbejdsform: plan, "
         "budget og entreprenører samlet ét sted fra programmering "
         "til gennemførelse, med overordnet ansvar for tidsplan, "
         "budget, risici og forventet slutøkonomi. Komplekse "
         "transformations- og forandringsopgaver er ledet som "
         "hovedansvarlig på tværs af fagligheder og organisation. "
         "Porteføljen på 37 samtidige CAPEX-projekter i én samlet "
         "plan er samme logik i større målestok: retning og "
         "prioritering først, delprojekter derefter.")
    para(doc,
         "Retningen gøres fælles ved at samle rådgivere, "
         "entreprenører og interne kolleger om løsninger, når "
         "interesser og behov er forskellige. Rådgivere er styret "
         "efter ABR 18, entreprenører efter AB 18 og ABT 18, "
         "projekteringsledelse med fagdiscipliner og grænseflader "
         "som arbejdsform. Bindeledsrollen mellem "
         "boligorganisationer, beboervalgte, rådgivere og "
         "entreprenører kalder på netop den samlingsevne.")

    h1(doc, "Afhængighederne: delprojekter i fremdrift")

    para(doc,
         "Delprojekter og deres afhængigheder koordineres med "
         "overblik frem for brandslukning: scope, antagelser, "
         "økonomi, tidsplaner og risici fulgt som ét "
         "styringsgrundlag, budgetter, aftaler og ændringer fulgt "
         "op med konsekvenser for tid, økonomi og kvalitet gjort "
         "tydelige. Når interesser trækker adskillige veje, samles "
         "parterne om løsninger med samme materiale på bordet, så "
         "fremdriften holder.")
    para(doc,
         "Kvalitet sikres i processer, i projektmateriale og i det "
         "færdige byggeri: fagtilsyn og koordinering af "
         "entreprenører i udførelsen, KS og "
         "afleveringsdokumentation undervejs og aflevering med "
         "overdragelse til drift. Komplekse forhold gøres "
         "forståelige ved at oversætte teknik og økonomi til valg, "
         "der kan træffes, også når byggeriet sker i områder, der "
         "fortsat er i brug.")

    h1(doc, "Opfølgningen: beslutninger i tide")

    para(doc,
         "En del af kendskabet skal opbygges: erfaringen fra "
         "almene boliger og beboerdemokratiet er ikke medbragt, og "
         "rapportering og kommunikation med bygherre og "
         "beboervalgte læres indefra i rollen. Det dokumenterede "
         "grundlag er formidlingen til beslutningstagere generelt: "
         "beslutningsgrundlag og rapportering med økonomi, tidsplan, "
         "risici og antagelser samlet ét sted, præsenteret for "
         "ledelse og senior beslutningstagere, så beslutninger "
         "træffes i tide.")
    para(doc,
         "Aftaler bliver fulgt til dørs ved at følge op på ansvar, "
         "aftaler og ændringer og omsætte beslutninger til handling: "
         "hvem gør hvad, hvornår, og hvad det koster i tid og "
         "kroner, hvis det ventes. Tydelig kommunikation og lytning "
         "til forskellige perspektiver er arbejdsformen på tværs af "
         "fagligheder og interessenter, uanset bordenden.")
    para(doc,
         "Fællesskabet i Område for Byggeri, med teams for "
         "helhedsplaner, nybyggeri og renoveringsprojekter og "
         "sparring på tværs, er rammen. KAB-huset på Enghavevej "
         "bliver arbejdspladsen fra base i Måløv, København som "
         "arbejdsområde. Jeg ser frem til en samtale om, hvordan "
         "helhedsplanernes næste delprojekter sættes i retning.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Senior projektleder til større byggeprojekter og "
         "renoveringsprojekter samt transformationer af boligområder "
         "med mere end 20 års erfaring fra programmering til "
         "gennemførelse. Samlet tovholder på renoverings- og "
         "ombygningsprojekter med plan, budget og entreprenører "
         "samt overordnet ansvar for tidsplan, risici og forventet "
         "slutøkonomi, herunder 37 samtidige CAPEX-projekter i én "
         "samlet plan. Delprojekter og afhængigheder koordineres mod "
         "fælles mål, og hovedansvaret for komplekse forandringsopgaver "
         "på tværs af fagligheder indgår i samme erfaring. "
         "Beslutningsgrundlag og "
         "rapportering til ledelse og senior beslutningstagere "
         "dokumenteret generelt; kendskabet til almene boliger og "
         "beboerdemokratiet opbygges i rollen. Base i Måløv, "
         "København som arbejdsområde.")

    h1(doc, "Fokusområder")

    bullet(doc,
           "Retning: sætte retning og have det overordnede ansvar "
           "for tidsplan, budget, risici og forventet slutøkonomi "
           "fra programmering til gennemførelse af helhedsplaner.")
    bullet(doc,
           "Delprojekter: koordinere delprojekter og håndtere "
           "afhængigheder, så arbejdet skrider frem som aftalt, med "
           "budgetter, aftaler og ændringer fulgt op.")
    bullet(doc,
           "Parter: samle rådgivere, entreprenører og interne "
           "kolleger om løsninger, når interesser og behov er "
           "forskellige, som bindeled mellem boligorganisationer, "
           "beboervalgte, rådgivere og entreprenører.")
    bullet(doc,
           "Kvalitet: sikre kvalitet i processer, projektmateriale "
           "og det færdige byggeri med fagtilsyn, KS og "
           "afleveringsdokumentation undervejs.")
    bullet(doc,
           "Beslutninger: tilrettelægge klar rapportering og "
           "kommunikation med bygherre og beboervalgte, så "
           "beslutninger træffes i tide, med beboerdemokratiet som "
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
         "Retning og økonomi: samlet tovholder/projektleder på "
         "renoverings- og ombygningsprojekter generelt med plan, "
         "budget og entreprenører, overordnet ansvar for tidsplan, "
         "budget, risici og forventet slutøkonomi. 37 samtidige "
         "CAPEX-projekter og 11 samtidige anlægsprojekter i én "
         "samlet plan med selvbyggede kapacitetsmodeller i Excel og "
         "Python og Monte Carlo-simulering. Delprojekter og "
         "afhængigheder koordineret med scope, antagelser, økonomi "
         "og tidsplaner fulgt som ét styringsgrundlag.")
    para(doc,
         "Byggeri og kvalitet: ledelse af større bygge- og "
         "renoveringsprojekter generelt, fagtilsyn og koordinering "
         "af entreprenører i udførelsen uden samlet "
         "byggeledertitel, projekteringsledelse med fagdiscipliner "
         "og grænseflader fra rådgiverbranchen. Kvalitet i processer "
         "og projektmateriale med KS, afleveringsdokumentation og "
         "aflevering med overdragelse til drift. Store forandringsopgaver "
         "på tværs af fagligheder er ledet som hovedansvarlig med "
         "målbare resultater.")
    para(doc,
         "Parter og formidling: bindeled mellem rådgivere efter "
         "ABR 18, entreprenører efter AB 18 og ABT 18, interne "
         "kolleger, forsyningsselskaber og myndigheder, med "
         "politiske beslutningsgange og ejerforhold som ramme. "
         "Beslutningsgrundlag og rapportering til ledelse og senior "
         "beslutningstagere, tekniske og økonomiske forhold formidlet "
         "klart til fagfolk og beslutningstagere generelt; almene "
         "boliger og beboerdemokratiet er kendskab, der opbygges i "
         "rollen. Tydelig kommunikation på dansk, mundtligt og "
         "skriftligt, lytning til forskellige perspektiver og "
         "beslutninger omsat til handling, med base i Måløv og "
         "København som arbejdsområde.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Seniorbyggeprojektleder helhedsplaner, KAB: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
