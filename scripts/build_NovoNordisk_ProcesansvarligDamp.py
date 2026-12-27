#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_NovoNordisk_ProcesansvarligDamp.py
Novo Nordisk - Project Manager, Facility & Technical Projects,
NPI & PE (DMN), Hillerod (req 349826). English document, cover letter plus CV,
one DOCX. Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #525):
  register : Paa gulvet klokken 06.30
  aabning  : C (Stedet: 06.30 ved shop floor board)
  struktur : Diagnose, gennemfoerelse, forankring

Targeted in parallel with the Senior Project Manager, Operations
application delivered 25.12.2026 (PR #665, #495), adjusted to this
PM-level posting.

Confirmations carried over from 25.12.2026 (profil.md): travel up to
50% globally including longer stays around start-up/ramp-up, capacity
models built in Excel/Python, consulting-like customer deliveries,
master's handling (degree level not claimed in letter, two EQF6
educations stated truthfully in CV).

User confirmations 27.12.2026 (ask_user): parallel targeting,
ramp-up driven personally towards stable target performance,
cross-functional transformation assignments led as main responsible,
no automotive experience (not claimed). Ramp-up and transformation
points are written as general experience, no employer tied.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_NovoNordisk_ProcesansvarligDamp.docx")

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


def intro(doc):
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Kort om mig og motivationen for stillingen")

    para(doc,
         "Et nedbrud p\u00e5 et dampanl\u00e6g afg\u00f8res sj\u00e6ldent den morgen, hvor alarmen "
         "g\u00e5r. Det afg\u00f8res ved den tilstandsvurdering, der blev udskudt, den "
         "vedligeholdelsesopgave, der ikke fik vindue, eller den standard, der "
         "ikke blev fulgt i hverdagen. Procesansvar for damp og kondensat "
         "handler derfor om at se anl\u00e6ggenes tilstand l\u00e6nge f\u00f8r produktionen "
         "m\u00e6rker noget. Stabil drift bygges i de beslutninger, der tr\u00e6ffes ugerne "
         "f\u00f8r en fejl viser sig.")

    para(doc,
         "Motivationen for stillingen i Thermal Operations er netop "
         "kombinationen af selvst\u00e6ndigt procesansvar, daglig drift og "
         "langsigtet udvikling af utility-anl\u00e6g og tilh\u00f8rende "
         "forsyningsanl\u00e6g. Thermal Operations h\u00f8rer under Energy "
         "Solutions i API Business Support. Praktisk arbejde med kedler, damp og termiske "
         "anl\u00e6g fra Biofos/Lynetten og procesarbejde under GMP hos Novo Nordisk "
         "i Kalundborg giver et konkret udgangspunkt for stabil "
         "forsyningssikkerhed. Tilstandsvurderinger og levetidsanalyser til at "
         "prioritere vedligeholdelse og investeringer h\u00f8rer til det arbejde, "
         "der motiverer mest, fordi beslutningerne kan m\u00e5les i f\u00e6rre fejl og "
         "l\u00e6ngere levetid p\u00e5 anl\u00e6ggene.")

    h1(doc, "Drift og forsyningssikkerhed")

    bullet(doc,
           "Stabil og sikker drift af damp- og kondensatanl\u00e6g med praktisk "
           "erfaring med kedler, dampdistribution og kondensath\u00e5ndtering i "
           "d\u00f8gndrift hos Biofos/Lynetten.")
    bullet(doc,
           "Styring, regulering og overv\u00e5gning via SRO, PLC og SCADA, hvor "
           "anl\u00e6g b\u00e5de er betjent og tilpasset i drift, med alarmopf\u00f8lgning og "
           "trends gennemg\u00e5et systematisk.")
    bullet(doc,
           "Forebyggende vedligehold planl\u00e6gges med "
           "vedligeholdelsesorganisationen, s\u00e5 indgreb placeres i aftalte "
           "vinduer og kritiske komponenter f\u00e5r reservedel og dokumentation "
           "p\u00e5 plads f\u00f8r opgaven starter. Overblik bevares i komplekse "
           "situationer gennem samme ugentlige gennemgang, og m\u00e5let er "
           "langsigtet robusthed frem for hurtige lappel\u00f8sninger.")
    bullet(doc,
           "Praktisk kedelarbejde fra Biofos/Lynetten indg\u00e5r i baggrunden. "
           "Kedelpassercertifikat haves ikke og erhverves efter ans\u00e6ttelse, "
           "hvis det kr\u00e6ves i rollen.")

    h1(doc, "Tilstand, levetid og Asset Management")

    bullet(doc,
           "Tilstandsvurderinger og levetidsanalyser bruges til at prioritere "
           "vedligeholdelse og investeringer sammen med Asset Management, "
           "med risiko og restlevetid som f\u00e6lles m\u00e5lestok.")
    bullet(doc,
           "Driftsdata og tilstandsinformation samles i CMMS og SAP med "
           "opf\u00f8lgning p\u00e5 fejlhyppighed, MTBF, MTTR og tilbagevendende fejl. "
           "Datadrevet driftsoptimering bygger p\u00e5 de samme data frem for "
           "fornemmelser ved driftsm\u00f8der.")
    bullet(doc,
           "Forbedringer m\u00e5les mod baseline: damp- og kondensattab, "
           "energiforbrug og fejlminutter f\u00f8lges f\u00f8r og efter tiltag. "
           "Mindre damptab og bedre kondensatretur reducerer ogs\u00e5 CO2 pr. "
           "produceret enhed, og effekten opg\u00f8res pr. anl\u00e6gsomr\u00e5de i "
           "opf\u00f8lgningen i stedet for at blive lovet p\u00e5 forh\u00e5nd.")

    h1(doc, "Standarder, dokumentation og kvalitet")

    bullet(doc,
           "Tekniske standarder, processer og procedurer holdes ajour med "
           "ejer pr. omr\u00e5de, og \u00e6ndringer gennemg\u00e5s med h\u00e5ndv\u00e6rkere f\u00f8r "
           "de tr\u00e6der i kraft i driften.")
    bullet(doc,
           "Arbejde efter dokumentations- og kvalitetskrav i reguleret "
           "produktion med afvigelser, CAPA og \u00e6ndringsstyring som daglig "
           "praksis. Dokumentation under GMP hos Novo Nordisk lukkede med nul "
           "kritiske afvigelser ved overdragelse.")
    bullet(doc,
           "Fejlretning diagnosticeres systematisk med A3, 5 Whys og "
           "Ishikawa, s\u00e5 gentagne fejl f\u00e5r \u00e5rsag frem for symptombehandling. "
           "Uenighed mellem faggrupper afg\u00f8res med m\u00e5linger og tegninger "
           "p\u00e5 bordet, hvilket holder konflikter tekniske.")

    h1(doc, "Projekter og tv\u00e6rfagligt samarbejde")

    bullet(doc,
           "Teknisk r\u00e5dgivning og kvalitetssikring af dokumentation i "
           "projekter om udvikling og optimering af anl\u00e6g og udstyr, fra "
           "kravspecifikation til idrifts\u00e6ttelse og overdragelse.")
    bullet(doc,
           "Samarbejde med procesansvarlige, teknisk ansvarlige, "
           "h\u00e5ndv\u00e6rkere, vedligeholdelsesorganisationen og projektteams om "
           "praktiske og holdbare l\u00f8sninger med klare ejerskaber.")
    bullet(doc,
           "Tv\u00e6rfaglige teams af teknikere, ingeni\u00f8rer og specialister "
           "koordineres med \u00e9n plan og uge kadence, hvor medarbejdere "
           "motiveres gennem m\u00e5lbare delresultater og ansvar p\u00e5 egne "
           "processer.")

    h1(doc, "Sprog, IT og \u00f8vrige kompetencer")

    para(doc,
         "Sprog: dansk (modersm\u00e5l) og engelsk (professionelt, mundtligt og "
         "skriftligt), faglig kommunikation med forskellige faggrupper p\u00e5 "
         "begge sprog.")
    para(doc,
         "IT: Microsoft 365 i daglig brug, Excel og Power Query, Power "
         "BI-dashboards, Python og SQL til st\u00f8rre dataanalyser, SAP ERP, "
         "CMMS og Dalux FM. Claude Code bruges til prototypebygning med "
         "menneskelig kontrol af indhold.")
    para(doc,
         "\u00d8vrige metoder: PRINCE2 (certificeret), PDCA, Standard Work, 5S, "
         "RACI, OEE-opf\u00f8lgning og struktureret projektstyring med budgetter "
         "og milep\u00e6le.")


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)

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


def main():
    doc = Document()
    configure(doc)
    intro(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Procesansvarlig for damp, kondensat og utility-anl\u00e6g, Novo Nordisk: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
