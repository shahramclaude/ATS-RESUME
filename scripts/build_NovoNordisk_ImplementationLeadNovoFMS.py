#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_NovoNordisk_ImplementationLeadNovoFMS.py
Novo Nordisk - Implementation Lead, novoFMS (Monitoring & Control
Solutions, Taastrup). Deadline 10 January 2027, rolling review.
Dansk brev plus CV, one DOCX. Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #546):
  register : En standard, anlaeg for anlaeg
  aabning  : I (Teserne: rulleplan, tillid, overdragelse afgoer udrulningen)
  struktur : Rulleplan, indfoerelse, overdragelse

User confirmations 28.12.2026 (ask_user): validation direct general
(GMP/GDP delivery, validation activities beyond IQ/OQ/PQ, zero critical
deviations at handover; no formal QA ownership); Danish letter + CV
chosen despite English posting (fluent English written as documented
skill). Educations in the CV only, no level claim (standing rule).
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_NovoNordisk_ImplementationLeadNovoFMS.docx")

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
    for line in ("Novo Nordisk",
                 "Monitoring & Control Solutions, Taastrup",
                 "Implementation Lead, novoFMS"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære Claus Veistrup,", space_after=8)

    para(doc,
         "Tre ting afgør, om en global standard lander på et "
         "anlæg: en rulleplan, der holder, når flere "
         "implementeringer kører parallelt; tillid til "
         "factory-IT og brugerne på stedet; og en overdragelse, "
         "hvor lokationen ejer systemet bagefter. NovoFMS "
         "erstatter lokale ældre systemer med én global standard "
         "for overvågning af temperatur, luftfugtighed, luftstrøm "
         "og tryk, hvor data understøtter produktsikring og "
         "frigivelsesbeslutninger. Præcis det arbejde, at styre "
         "indførelsen anlæg for anlæg uden at tabe hverken tempo "
         "eller kvalitet, er kernen i min erfaring.")

    h1(doc, "Rulleplanen: parallelle implementeringer med overblik")

    para(doc,
         "Standardiserede processer er rullet ud på tværs af "
         "flere anlæg og lande som dokumenteret arbejdsform, "
         "inkl. træning, dokumentation og forandringsledelse. "
         "Porteføljedriften er den samme logik: 37 samtidige "
         "CAPEX-projekter i én samlet plan, hvor rulleplanen "
         "viser, hvor mange implementeringer der kører parallelt, "
         "og hvor ressourcer prioriteres. Udrulningsplaner for "
         "opgraderinger og nye versioner hører til samme praksis: "
         "milepæle, tidsplan og økonomi fulgt op og rapporteret til "
         "styregrupper i samme struktur hver gang.")
    para(doc,
         "Agile arbejdsformer bruges i praksis: agile ritualer i "
         "hverdagen og direkte agile produktudviklingsforløb "
         "generelt, uden formelle titler tilført bagefter. Arbejdet "
         "med udrulningsplaner og produktportefølje, hvor lancering "
         "og investeringsbeslutninger blev styret på samme "
         "grundlag, indgår i den samlede planlægningserfaring.")

    h1(doc, "Indførelsen: tillid på tværs af IT, OT og anlæg")

    para(doc,
         "Tillid bygges ved at tale med factory-IT-operatørerne i "
         "deres sprog: IT- og OT-infrastruktur fra SCADA, BMS/CTS "
         "og PLC til EPMS og DCIM på datacentre har været daglig "
         "virkelighed, og tværfaglig formidling på tværs af "
         "fagligheder er arbejdsformen. Krav og ansvar aftales "
         "klart med anlæg, IT-kolleger, eksterne "
         "tjenesteudbydere og softwareleverandører, så intet "
         "forstås forskelligt, og roller mellem centralt "
         "produktteam og lokalt anlæg er skrevet ned i "
         "RACI-aftaler.")
    para(doc,
         "Leverandørstyring er dokumenteret: leverandørkontakt, "
         "udbud og kontraktforhandling om omfang, pris og tidsplan "
         "samt opgavestyring til eksterne enheder med tildeling, "
         "deadlines og kvalitetstjek generelt. Den globale "
         "softwareleverandør orkestreres med samme disciplin: klare "
         "opgaver, præcise leverancer og opfølgning, der fanger "
         "fejl, før anlæggene ser dem. Arbejde på tværs af kulturer "
         "og tidszoner med internationale teams og flydende engelsk "
         "mundtligt og skriftligt er en del af rytmen.")

    h1(doc, "Overdragelsen: værdi der kan dokumenteres")

    para(doc,
         "Reguleret levering er dokumenteret fra GMP-miljøet: "
         "projekter leveret i regulerede miljøer under GMP og GDP, "
         "valideringsaktiviteter ud over IQ/OQ/PQ-kvalificering og "
         "nul kritiske afvigelser ved overdragelse. Formelt "
         "QA-ejerskab påstås ikke; kvalitetskrav, afvigelser og "
         "dokumentation er fulgt og lukket som projektleder under "
         "GMP, i linje med interne kvalitetsstandarder og "
         "regulatoriske krav sammen med IT-sikkerhed.")
    para(doc,
         "Træning af kolleger, dokumentation af systemet og "
         "overdragelse af ejerskabet til line of business er en del "
         "af udrulningsformen, og opfølgning efter implementeringen "
         "bekræfter, om værdien er realiseret i driften. Erfaringen "
         "med overdragelse til drift og næste fase ligger i samme "
         "spor: det, der leveres, kan overtages, forstås og drives "
         "videre af modtageren.")
    para(doc,
         "Taastrup med fire dage på stedet om ugen og begrænset "
         "rejseaktivitet passer til base i Måløv med Danmark som "
         "arbejdsområde. Jeg ser frem til en samtale om, hvordan de "
         "næste anlæg kommer live på novoFMS.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Projektleder med mere end 20 års erfaring og dokumenteret "
         "udrulning af standardiserede processer på tværs af flere "
         "anlæg og lande, inkl. oplæring, dokumentation på stedet og "
         "forandringsledelse. Global indførelse anlæg for anlæg med "
         "rulleplan for parallelle implementeringer, prioritering af "
         "ressourcer og rapportering til styregrupper på milepæle, "
         "tidsplan og økonomi. IT- og OT-infrastruktur fra SCADA, "
         "BMS og PLC til EPMS og internationale teams på flydende "
         "engelsk. Levering i regulerede GMP-miljøer med "
         "valideringsaktiviteter ud over IQ/OQ/PQ og nul kritiske "
         "afvigelser ved overdragelse, uden formelt QA-ejerskab. "
         "Base i Måløv, Taastrup som arbejdsområde.")

    h1(doc, "Fokusområder")

    bullet(doc,
           "Rulleplan: opbygge og vedligeholde rulleplanen for alle "
           "implementeringer, vise hvor mange der kører parallelt "
           "og prioritere ressourcer, også ved planlægning af "
           "opgraderinger og nye versioner.")
    bullet(doc,
           "Indførelse: lede den globale indførelse af novoFMS fra "
           "planlægning til idriftsættelse og gøre klart, hvad "
           "anlægget selv ejer lokalt, og hvad det centrale "
           "produktteam ejer, i skriftlige RACI-aftaler.")
    bullet(doc,
           "Aftaler: holde anlæg, IT-kolleger, eksterne "
           "tjenesteudbydere og softwareleverandører samlet om krav "
           "og ansvar, orkestrere den globale softwareleverandør og "
           "styrke tillid på tværs af kulturer og tidszoner på "
           "flydende engelsk.")
    bullet(doc,
           "Styring: følge milepæle, tidsplan og økonomiske mål og "
           "opdatere styregrupper og øvrige ledelsesgrupper "
           "skriftligt og på møder, med agile arbejdsformer i "
           "hverdagen.")
    bullet(doc,
           "Overdragelse: træne kolleger, dokumentere systemet og "
           "overdrage ejerskabet til line of business, med opfølgning "
           "efter implementeringen, der bekræfter realiseret værdi, "
           "i linje med kvalitetsstandarder, regulatoriske krav og "
                       "IT-sikkerhed.")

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
         "Udrulning og rulleplan: standardiserede processer "
         "defineret og rullet ud på tværs af flere anlæg og lande, "
         "som dokumenteret praksis generelt, med træning, "
         "dokumentation og forandringsledelse som faste bestanddele. "
         "CAPEX-projekter og 11 samtidige anlægsprojekter i én "
         "samlet plan med selvbyggede kapacitetsmodeller og Monte "
         "Carlo-simulering. Agile ritualer i praksis og direkte "
         "agile produktudviklingsforløb generelt, produktportefølje "
         "med planer for lancering og investeringsbeslutninger uden "
         "opfundne resultater.")
    para(doc,
         "IT, OT og leverandører: IT- og OT-infrastruktur fra "
         "SCADA, BMS/CTS og PLC/SRO til EPMS, DCIM, CMMS, Dalux FM "
         "og SAP i daglig drift og projekter generelt. "
         "Leverandørstyring med udbud, kontraktforhandling om "
         "omfang, pris og tidsplan, gennemgang af leverandørers "
         "dokumentation og opgavestyring til eksterne enheder med "
         "kvalitetstjek generelt. Formidling på tværs af fagligheder "
         "og kulturer på flydende engelsk, mundtligt og skriftligt.")
    para(doc,
         "Regulering og overdragelse: levering i regulerede miljøer "
         "under GMP og GDP, valideringsaktiviteter ud over IQ/OQ/PQ "
         "og nul kritiske afvigelser ved overdragelse, uden formelt "
         "QA-ejerskab over godkendelser og afvigelser. "
         "Kvalitetsstandarder, regulatoriske krav og IT-sikkerhed "
         "indgår i implementeringerne, GDPR og compliance i "
         "samarbejde med faglige specialister generelt. Overdragelse "
         "til drift og næste fase dokumenteret, træning og "
         "dokumentation ved indførelse generelt, med base i Måløv og "
         "Taastrup som arbejdsområde.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Implementation Lead novoFMS, Novo Nordisk: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
