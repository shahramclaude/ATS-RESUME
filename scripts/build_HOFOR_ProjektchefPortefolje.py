#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_HOFOR_ProjektchefPortefolje.py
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

OUT = os.path.join("output", "Shahram_Ajloo_HOFOR_ProjektchefPortefolje.docx")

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

    h1(doc, "Ledelse af porteføljen")

    para(doc,
         "Hvem holder porteføljen samlet, når projekterne trækker i "
         "hver sin retning, ressourcerne er knappe, og beslutningerne "
         "venter på hinanden? Det spørgsmål er projektchefens "
         "hverdag. Svaret er ikke flere møder, men retning på tværs: "
         "overblik over økonomi, ressourcer og risici, projektledere, "
         "der sparres og udvikles, og beslutningsgrundlag, der holder "
         "til ledelsens spørgsmål. Netop det arbejde, ledelse "
         "gennem andre og resultater gennem andre, er kernen i min "
         "ledererfaring, og HOFORs "
         "regn- og spildevandsportefølje er den opgave, hvor det "
         "giver mest samfundsmæssig vægt.")

    h1(doc, "Retning: porteføljen som helhed")

    para(doc,
         "En samlet projektportefølje styres ved at samle prioritering, "
         "økonomi og risici ét sted. Erfaringen er 37 samtidige "
         "CAPEX-projekter på tværs af engineering, indkøb og anlæg i "
         "én samlet plan, hvor porteføljeledelse betød valg mellem "
         "projekter, ikke kun styring af det enkelte projekt. "
         "Kompleksitet omsættes til risici og beslutningsgrundlag med "
         "selvbyggede kapacitetsmodeller i Excel og Python "
         "(gennemløb, flaskehalse og scenarier) og Monte Carlo-"
         "simulering som bekræftet praksis, så overblikket over "
         "økonomi, ressourcer og risici kan omsætte strategi til "
         "konkrete prioriteringer og resultater.")
    para(doc,
         "Erfaringen med forsyningsprojekter spænder over mere end "
         "10 år bredt regnet: 4,5 års døgnbemanding som "
         "vedligeholdelses- og driftsleder hos Biofos på Lynetten i "
         "en kommunejet forsyning, direkte arbejde med regn- og "
         "spildevandsprojekter og klimatilpasning på generelt "
         "niveau samt anlægsprojekter i forsyningslignende "
         "infrastruktur på tværs af mere end 20 års projektledelse. "
         "Vandopgaverne er den direkte side; porteføljeledelsen er "
         "metoden, der får dem til at hænge sammen.")

    h1(doc, "Ressourcer: projektlederne og linjeledelsen")

    para(doc,
         "Projektchefens vigtigste værktøj er projektlederne. "
         "Udvikling af projektledere har været eget ansvar på "
         "generelt niveau, herunder ledelse af projektledere med "
         "faglig sparring om tekniske "
         "valg, økonomiske forhold og kontraktuelle "
         "forhold, 1:1'er, coaching og mentoring i hverdagen og "
         "opfølgning, der udvikler deres dømmekraft frem for at "
         "overtage den. Samarbejdet med linjeledelsen om ressourcer, "
         "kompetencer og prioritering følger samme logik som "
         "matrixledelse på tværs af to organisationer med én samlet "
         "plan og skriftlige aftaler om, hvad der går forud. "
         "Kontrakterne er styret efter AB 18 og ABT 18 med "
         "kontraktstyring som fast disciplin, eksterne rådgivere er "
         "styret efter ABR 18, og udbudsmateriale er skrevet som "
         "eget arbejde.")

    h1(doc, "Mennesker: styregrupper, kultur og arbejdsmiljø")

    para(doc,
         "Styregrupper ledes bedst med beslutningsgrundlag, der er "
         "kvalitetssikret før mødet: selvstændigt formandskab af "
         "styregrupper er bekræftet erfaring, og "
         "ledelsesrapportering og beslutningsoplæg er udarbejdet med "
         "samme struktur hver gang, så grundlaget forelå, når "
         "beslutningen skulle træffes. Strategisk "
         "interessenthåndtering på strategisk og taktisk niveau har "
         "været hverdag med kommuner som ejere i en kommunejet "
         "forsyning, myndigheder, rådgivere, udviklere og "
         "entreprenører som grænseflader i procesledelsen og indsigt "
         "i offentlig forvaltning, myndighedsprocesser og politiske "
         "beslutningsgange på generelt niveau.")
    para(doc,
         "Kultur og arbejdsmiljø udvikles ikke af sig selv. "
         "Initiativer for trivsel og kultur er designet og drevet "
         "som eget arbejde på generelt niveau, ved siden af det "
         "dokumenterede sikkerhedsarbejde med APV og LOTO fra "
         "forsyningsdriften, så både fysisk arbejdsmiljø og psykisk "
         "arbejdsmiljø har en ejer. Rollen skaber resultater gennem "
         "andre ved at skabe følgeskab blandt projektledere, "
         "ledelseskolleger og øvrige interessenter og ved at skabe "
         "retning i komplekse omgivelser frem for at lade projekterne "
         "trække i hver sin retning. HOFOR arbejder efter mottoet Hos "
         "os får du plads, og sektionen Vand Projektudvikling Omegn "
         "er præget af høj faglighed, stærkt samarbejde og en uformel "
         "omgangstone, hvor vi arbejder på tværs af fagligheder og "
         "organisationer for at finde de bedste løsninger i "
         "fællesskab til gavn for samfundet. Tydelige kommunikative "
         "evner på dansk, mundtligt og skriftligt, er en del af "
         "samme håndværk. Jeg ser frem til en samtale om "
         "porteføljens retning og de første prioriteringer.")


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)

    h1(doc, "Profil")

    para(doc,
         "Projektchef-profil med mere end 20 års samlet projekt- og "
         "portefølleerfaring og 10+ års erfaring med "
         "forsyningsrelaterede projekter bredt regnet, heraf 4,5 års "
         "døgnbemanding som vedligeholdelses- og driftsleder hos "
         "Biofos (Lynetten) i en kommunejet forsyning. Resultater "
         "gennem andre er den dokumenterede arbejdsform: 37 "
         "samtidige CAPEX-projekter i én samlet plan på tværs af "
         "engineering, indkøb og anlæg, ledelse og udvikling af "
         "projektledere og selvstændigt formandskab af styregrupper "
         "på generelt niveau. Overblik over økonomi, ressourcer og "
         "risici med selvbyggede kapacitetsmodeller i Excel/Python "
         "og Monte Carlo-simulering som bekræftet praksis. Direkte "
         "erfaring med regn- og spildevandsprojekter, separering, "
         "bassinprojekter, LAR-løsninger og renovering af "
         "afløbssystemer på generelt niveau. AB 18 og ABT 18 har været kontraktgrundlaget, "
         "og styring af eksterne rådgivere efter ABR 18 har været "
         "dokumenteret arbejde. APV-arbejdet fra forsyningsdriften "
         "har stået ved siden af trivsels- og kulturinitiativer "
         "designet og drevet som eget arbejde.")

    h1(doc, "Fokusområder")

    bullet(doc,
           "Porteføljeledelse og prioritering: sikre fremdrift og "
           "sammenhæng i en samlet projektportefølje gennem "
           "porteføljeledelse, prioritering og overordnet "
           "koordinering på tværs af projekter og enheder.")
    bullet(doc,
           "Økonomi, ressourcer og risici: sikre overblik over "
           "projekternes økonomi, ressourcer og risici med "
           "økonomistyring, ressourcestyring og risikostyring, "
           "herunder kapacitetsmodeller og Monte Carlo-simulering.")
    bullet(doc,
           "Udvikling af projektledere: sparre med projektledere om "
           "faglige, økonomiske og kontraktuelle forhold, udvikle "
           "projektledere gennem 1:1'er, coaching og mentoring og "
           "samarbejde med linjeledelsen om ressourcer, kompetencer "
           "og prioritering.")
    bullet(doc,
           "Styregrupper og beslutningsgrundlag: lede styregrupper "
           "med selvstændigt formandskab og kvalitetssikre "
           "beslutningsgrundlag, så beslutninger træffes på et "
           "oplyst grundlag i rette tid.")
    bullet(doc,
           "Kultur og arbejdsmiljø: bidrage til udvikling af kultur "
           "og ledelse med et godt fysisk og psykisk arbejdsmiljø, "
           "gennem trivselsinitiativer og dokumenteret APV- og "
           "sikkerhedsarbejde.")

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
         "Porteføljestyring og økonomi: 37 samtidige CAPEX-projekter "
         "i én samlet plan på tværs af engineering, indkøb og anlæg "
         "og 11 samtidige anlægsprojekter fra specifikation til "
         "formel aflevering. Overblik over økonomi, ressourcer og "
         "risici med selvbyggede kapacitetsmodeller i Excel og "
         "Python (gennemløb, flaskehalsberegning og scenarier), "
         "Monte Carlo-simulering og kvantitativ risikomodellering "
         "som bekræftet praksis, økonomistyring, ressourcestyring og "
         "risikostyring som kernekompetencer.")
    para(doc,
         "Projektledere og styregrupper: ledelse og udvikling af "
         "projektledere på generelt niveau med faglig "
         "sparring om tekniske, økonomiske og kontraktuelle forhold, "
         "1:1'er, coaching, mentoring og karrieresamtaler som "
         "personligt håndterede ledelsesopgaver generelt. "
         "Selvstændigt formandskab af styregrupper, "
         "ledelsesrapportering og beslutningsoplæg med samme struktur "
         "hver gang og beslutningsgrundlag med scope, økonomi, "
         "tidsplan, antagelser og risici præsenteret for ledelsen, "
         "herunder investeringsbeslutninger i produktporteføljeansvar.")
    para(doc,
         "Forsyning, kontrakt og kultur: 4,5 års spildevandsdrift "
         "hos Biofos/Lynetten i døgnbemanding i en kommunejet "
         "forsyning, direkte erfaring med regn- og "
         "spildevandsprojekter, separering, bassinprojekter, "
         "LAR-løsninger og renovering af afløbssystemer på generelt "
         "niveau. Efter AB 18 og ABT 18 er kontrakterne styret, "
         "eksterne rådgivere styret efter ABR 18 og udbudsmateriale "
         "skrevet som eget arbejde, indsigt i offentlig forvaltning, "
         "myndighedsprocesser og politiske beslutningsgange samt "
         "strategisk interessenthåndtering med kommuner, rådgivere, "
         "udviklere og entreprenører som grænseflader. Design og "
         "drift af trivsels- og kulturinitiativer har været eget "
         "arbejde, APV og sikkerhedsarbejde er dokumenteret fra "
         "driften, ved siden af tydelige kommunikative evner på "
         "dansk, mundtligt og skriftligt.")


def main():
    doc = Document()
    configure(doc)
    intro(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Projektchef, regn- og spildevandsportefølje, HOFOR: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
