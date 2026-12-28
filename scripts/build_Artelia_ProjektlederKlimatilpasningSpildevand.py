#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Artelia_ProjektlederKlimatilpasningSpildevand.py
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

OUT = os.path.join("output", "Shahram_Ajloo_Artelia_ProjektlederKlimatilpasningSpildevand.docx")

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
    for line in ("Artelia",
                 "Afløb & Klima",
                 "Projektleder til klimatilpasning og spildevand"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære Lene Bisballe,", space_after=8)

    para(doc,
         "Et afløbssystem bliver sjældent rost den dag, det virker. "
         "Det bliver først synligt den dag, vandet ikke kan komme "
         "væk, og regnen står på terrænet. Netop derfor afgøres gode "
         "spildevands- og klimatilpasningsprojekter længe før "
         "skybruddet: i de tidlige analyser, i projekteringen og i "
         "den aflevering, der sikrer, at anlægget virker, når byen "
         "får brug for det. Det arbejde, at drive projekterne hele "
         "vejen, er kernen i min erfaring som projektleder.")

    h1(doc, "Analysen: de tidlige valg")

    para(doc,
         "Ledelse af projekter fra de indledende planlægningsfaser "
         "til gennemførelse og evaluering har været arbejdsformen i "
         "mere end 20 år, og beslutningsgrundlaget har været lagt "
         "frem samlet: scope, økonomi, tidsplan, antagelser og "
         "risici, så beslutninger kunne træffes på et oplyst "
         "grundlag. Projekter inden for afløb og klimatilpasning har "
         "været arbejdsfeltet: separering, bassinprojekter, "
         "LAR-løsninger og renovering af afløbssystemer på generelt "
         "niveau, oven på 4,5 års døgnbemanding som "
         "vedligeholdelses- og driftsleder hos Biofos på Lynetten i "
         "en kommunejet forsyning.")
    para(doc,
         "Under HOFORs rammeaftale og for andre forsyninger og "
         "offentlige bygherrer er opgaverne af samme karakter: byer, "
         "der skal tilpasses mere regn, afløbssystemer, der skal "
         "fremtidssikres, og vand, der skal håndteres og renses "
         "forsvarligt. Den samfundsmæssige vægt er en del af "
         "motivationen: projekterne mærkes af borgere, miljø og byens "
         "udvikling længe efter afleveringen.")

    h1(doc, "Projekteringen: faglig involvering med drift i tankerne")

    para(doc,
         "Projekteringen begynder ved tegnebordet, men den stopper "
         "ikke der. "
         "Maskinprojektering er udført som eget ansvar i flere "
         "projekter med dimensionering af pumper, røranlæg, ventiler "
         "og blæsere, pumpestationer indgår både fra drift og "
         "projekter, og udbudsmateriale og tekniske specifikationer "
         "er skrevet som eget arbejde. Design & Build er gennemført, "
         "byggeledelse og fagtilsyn har været eget ansvar på anlægs- "
         "og entreprenørprojekter, og afleveringspakker har lukket "
         "projekterne ordentligt.")
    para(doc,
         "Tekniske løsninger vægtes efter funktion, drift og "
         "miljøhensyn i samme rækkefølge, som driften mærker dem. "
         "Erfaringen fra Lynetten giver projekteringen et "
         "driftsperspektiv, der sjældent kommer fra tegnebrættet "
         "alene: pumper, SCADA og skifteholdsdrift døgnet rundt har "
         "været daglig virkelighed, og et PDCA-program i "
         "procesindustrien skar energiomkostningerne med 40 procent "
         "målt mod baseline. Miljøvurderinger (VVM og "
         "miljøtilladelser) og miljøhensyn indgår i erfaringen på "
         "generelt niveau, og myndighedsprocesser er en del af "
         "projektens vilkår fra begyndelsen.")

    h1(doc, "Afleveringen: fremdrift på tværs af fag og geografi")

    para(doc,
         "Fremdrift skabes med overblik og prioritering i komplekse "
         "projekter: 37 samtidige CAPEX-projekter på tværs af "
         "engineering, indkøb og anlæg og anlægsprojekter fra "
         "specifikation til formel aflevering, med mål, økonomi, "
         "tidsplan og risici fulgt op og rapportering til ledelse og "
         "styregrupper i samme struktur hver gang, så grundlaget "
         "forelå, når beslutningen skulle træffes.")
    para(doc,
         "Koordinering på tværs af fagdiscipliner og geografi er en "
         "del af arbejdsformen. Opgaver er styret til eksterne "
         "enheder med tildeling, deadlines og kvalitetstjek, og teams "
         "er ledet på tværs af lande og lokationer i "
         "matrixorganisationer med én samlet plan. I Artelias setup "
         "med outsourcing-enheden i Filippinerne er det samme "
         "håndværk, der skal til: klare opgaver, præcise leverancer "
         "og opfølgning, der fanger fejl, før kunden ser dem. Evnen "
         "til at kommunikere klart og præcist på dansk og engelsk, "
         "mundtligt og skriftligt, er dokumenteret i internationale "
         "fora, og dialogen med myndigheder, forsyninger og andre "
         "interessenter har været hverdag i en kommunejet forsyning "
         "med direkte myndighedskontakt og indberetninger.")
    para(doc,
         "Artelias værdier kvalitet, enkelhed, fællesskab, "
         "selvstændighed og passion og princippet frihed under ansvar "
         "passer til en arbejdsform, hvor tillid og ansvar går hånd i "
         "hånd. Afdelingen Afløb & Klima er en uformel, men ambitiøs "
         "afdeling, hvor videndeling og gensidig sparring prioriteres "
         "højt, og hvor mangfoldighed som en styrke er en del af "
         "hverdagen. Formålet er det samme som overskriften på "
         "stillingen: at gøre en forskel for by og miljø ved at "
         "udvikle fremtidens spildevands- og "
         "klimatilpasningsløsninger. Fra Måløv er København "
         "arbejdsområdet, og kontorbase aftales nærmere. Jeg ser frem "
         "til en samtale om rammeaftalens projekter og de første "
         "opgaver.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Projektleder og ingeniør med dokumenteret erfaring fra "
         "projekter for forsyningsselskaber: mere end 20 års samlet "
         "projektledelse af komplekse anlægs- og CAPEX-projekter fra "
         "tidlige analyser til aflevering, heraf 4,5 års "
         "døgnbemanding som vedligeholdelses- og driftsleder hos "
         "Biofos (Lynetten) i en kommunejet forsyning. Direkte "
         "erfaring med afløb og klimatilpasning på generelt niveau: "
         "separering, bassinprojekter, LAR-løsninger, renovering af "
         "afløbssystemer, pumpestationer, bassiner og bygværker "
         "samt miljøkonsekvensvurderinger. Faglig involvering i "
         "projekteringen med dimensionering af pumper, røranlæg, "
         "ventiler og blæsere som eget ansvar, udbudsmateriale og "
         "tekniske specifikationer skrevet selv og Design & Build "
         "gennemført. Styring af opgaver til eksterne enheder og "
         "teams på tværs af lande dokumenteret generelt. "
         "Kommunikerer klart og præcist på dansk og engelsk. Base i "
         "Måløv, København som arbejdsområde.")

    h1(doc, "Fokusområder")

    bullet(doc,
           "Alle faser og fremdrift: drive projekter sikkert gennem "
           "alle faser fra tidlige analyser og projektering til "
           "udførelse og aflevering, til tiden og inden for "
           "budgettet, med overblik og prioritering.")
    bullet(doc,
           "Afløb, klima og spildevand: planlægge og koordinere "
           "separering, bassinprojekter, LAR-løsninger og renovering "
           "af afløbssystemer for forsyninger og offentlige "
           "bygherrer, herunder under HOFORs rammeaftale som "
           "opgavetype.")
    bullet(doc,
           "Projektering og faglig involvering: bidrage med "
           "dimensionering af pumper, røranlæg, ventiler og blæsere, "
           "projektering af pumpestationer, bassiner og bygværker "
           "på generelt niveau samt udbudsmateriale og tekniske "
           "specifikationer skrevet selv.")
    bullet(doc,
           "Drift, funktion og miljøhensyn: tekniske løsninger med "
           "driftsperspektiv fra 4,5 års spildevandsdrift i "
           "døgnbemanding, miljøvurderinger (VVM og "
           "miljøtilladelser) og myndighedsprocesser fra begyndelsen.")
    bullet(doc,
           "Tværs af fag og geografi: koordinere opgaver med interne "
           "teams og eksterne enheder, lede teams på tværs af lande og "
           "lokationer og indgå i dialog med myndigheder, forsyninger "
           "og interessenter på dansk og engelsk.")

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
         "Projektledelse gennem alle faser: tidlige analyser, "
         "projektering, udførelse og aflevering med 37 samtidige "
         "CAPEX-projekter og 11 samtidige anlægsprojekter fra "
         "specifikation til formel aflevering, mål, økonomi, "
         "tidsplan, kvalitet og risici fulgt op på tværs. "
         "Udbudsmateriale og tekniske specifikationer skrevet som "
         "eget arbejde, Design & Build gennemført, byggeledelse og "
         "fagtilsyn som eget ansvar, kontraktarbejde efter AB 18 og "
         "ABT 18, styring af eksterne rådgivere efter ABR 18 samt "
         "rapportering til ledelse og styregrupper med selvstændigt "
         "formandskab af styregrupper.")
    para(doc,
         "Faglig projektering og drift: maskinprojektering med "
         "dimensionering af pumper, røranlæg, ventiler og blæsere i "
         "flere projekter, pumpestationer, bassiner og bygværker på "
         "generelt niveau samt erfaring med renseanlæg, "
         "slambehandling og biogasanlæg fra drift og projekter "
         "generelt. Spildevandsdrift hos Biofos/Lynetten i "
         "døgnbemanding med pumper, SCADA og sikkerhedsdisciplin, "
         "miljøvurderinger (VVM og miljøtilladelser), politiske "
         "beslutningsprocesser og direkte myndighedskontakt i "
         "reguleret sammenhæng uden navngivne myndigheder. AutoCAD "
         "fra el- og maskinteknisk design (delvis erfaring) og "
         "BIM/Revit praktisk erfaring på generelt niveau.")
    para(doc,
         "Globalt samarbejde og kommunikation: opgaver styret til "
         "eksterne enheder med tildeling, deadlines og kvalitetstjek "
         "på generelt niveau, teams ledet på tværs af lande og "
         "lokationer i matrixorganisationer med én samlet plan og "
         "skriftlige aftaler om prioritering. Dialog med myndigheder, "
         "forsyninger og interessenter som hverdag i en kommunejet "
         "forsyning. Evnen til at kommunikere klart og præcist, "
         "mundtligt og skriftligt på dansk og engelsk, dokumenteret "
         "i internationale fora. Base i Måløv, København som "
         "arbejdsområde og kontorbase efter aftale.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Projektleder klimatilpasning og spildevand, Artelia: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
