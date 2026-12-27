#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_NovoNordisk_SeniorFacilityOperationsTechnician.py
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

OUT = os.path.join("output", "Shahram_Ajloo_NovoNordisk_SeniorFacilityOperationsTechnician.docx")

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

    para(doc, "27. december 2026", space_after=8)
    for line in ("Novo Nordisk A/S",
                 "Senior Facility Operations Technician",
                 "Kalundborg"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære Novo Nordisk,", space_after=8)

    para(doc,
         "Hvornår er en bygning sikker nok til, at ingen tænker på den? "
         "Svaret afgøres sjældent på selve dagen. Det afgøres i de "
         "eftersyn, der blev gennemført til tiden, i den aftale, der blev "
         "fulgt op, og i den henvendelse fra en bruger, der blev lukket "
         "ordentligt. Stillingen som Senior Facility Operations Technician "
         "handler om netop det stille grundarbejde: drift, funktionalitet "
         "og kravholdelse for bygninger, installationer og sikringsanlæg, "
         "så kollegerne i API-området kan koncentrere deres arbejde om "
         "alt andet end bygningen.")

    h1(doc, "Bygning, drift og stand")

    para(doc,
         "Direkte ansvar for bygningers drift og vedligehold hører til den "
         "bekræftede erfaring: ejendomsdrift og vedligeholdelse over en "
         "portefølje med mange lokationer, installerede og servicerede "
         "anlæg hos erhvervskunder samt døgndrift hos Biofos/Lynetten. "
         "Bygningernes stand følges med planlagte eftersyn og forebyggende "
         "vedligehold, og afvigelser lukkes med dokumentation frem for med "
         "gode hensigter. DaluxFM bruges dagligt til driftopgaver, eftersyn "
         "og tilstand, suppleret af CMMS og SAP i service- og "
         "projektarbejdet. Brugerhenvendelser behandles som driftsopgaver "
         "med ejer og opfølgning på reklamationer, til sagen er lukket i "
         "systemet og hos brugeren.")

    h1(doc, "Sikkerhed, krav og aftaler")

    para(doc,
         "Praktisk arbejde med brandsikkerhed, sikringsanlæg og "
         "adgangskontrol indgår i baggrunden på generelt niveau, sammen "
         "med ABA/ABV, nød- og panikbelysning og UPS fra el-omfanget hos "
         "Novo Nordisk og i installationsarbejdet. Et Safety First-mindset "
         "er ikke en plakat i den sammenhæng. LOTO, APV, risikovurdering "
         "ved pladsopstart, sikkerhedsrunderinger og "
         "nærved-hændelsesrapportering er daglig praksis.")
    para(doc,
         "Myndighedskrav følges gennem el-autorisationen som maskinmester "
         "(LV/MV/HV) og arbejde efter DS/HD 60364 med dokumentation, der "
         "kan tåle et opsyn. DBI som direkte modpart påstås ikke som "
         "tidligere erfaring; myndighedsdelen bygges op gennem teamets "
         "procedurer. Serviceaftaler med eksterne leverandører er fulgt "
         "op med responstid, kvalitet og leveringsevne som KPI'er, og "
         "økonomiske aftaler er indgået inden for aftalte budgetter under "
         "fuldt P&L-ansvar. Vilkår overholdes ved at følge aftalen i "
         "kalenderen, ikke ved at opdage den ved en reklamation.")

    h1(doc, "Bruger, kolleger og standarder")

    para(doc,
         "Renoverings- og ombygningsprojekter har facility-ekspertise fra "
         "den tekniske side: plan, budget, entreprenører og dokumentation "
         "holdt sammen som tovholder, og mindre og mellemstore opgaver "
         "på tværs af el, ventilation, klima og bygning. Standarder og "
         "procedurer implementeres gennem Standard Work, 5S og PDCA, hvor "
         "nye rutiner trænes med folkene, før de gælder i driften. "
         "Oplæring af kolleger i systemer og procedurer hører til "
         "sikkerhedsarbejdet: elektrikere og lærlinge er oplært "
         "struktureret med daglig planlægning og opfølgning på pladserne. "
         "Kommunikation på dansk i hverdagen og engelsk i internationale "
         "fora giver klare aftaler på alle niveauer, og beslutninger "
         "følges til dørs med budget, tidsplan og detaljer på plads.")

    para(doc,
         "Fra Måløv er Kalundborg en overskuelig pendling. Jeg ser frem "
         "til en samtale om bygningsansvar, sikkerhed og serviceaftaler "
         "i API-området.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Teknisk seniorprofil med direkte ansvar for bygningers drift og "
         "vedligehold, installationer og sikringsanlæg. Som faglig "
         "reference i API Business Support og API Infrastructure kræves "
         "selvstændigt ansvar og gode samarbejdsrelationer på alle "
         "niveauer. Dokumenteret "
         "erfaring omfatter ejendomsdrift over mange lokationer, "
         "døgndrift hos Biofos/Lynetten, GMP-commissioning hos Novo "
         "Nordisk i Kalundborg og installations- og servicedrift hos "
         "ELOHVAC og Data Power. DaluxFM bruges dagligt til driftopgaver "
         "og eftersyn, og serviceaftaler følges op med KPI'er inden for "
         "aftalte budgetter under fuldt P&L-ansvar. Fagligheden deles "
         "med kolleger gennem oplæring, så standarderne holder i "
         "hverdagen.")

    h1(doc, "Fokusområder")

    bullet(doc,
           "Bygningsansvarlig for bygningerne: sikre drift, "
           "funktionalitet og overholdelse af krav for bygninger, "
           "installationer og sikringsanlæg, med opfølgning på henvendelser "
           "i helpdesk-systemet samt på reklamationer og eftersyn.")
    bullet(doc,
           "Brandsikkerhed, forsyningsanlæg, sikringsanlæg og "
           "adgangskontrol med praktisk erfaring fra el- og "
           "installationsarbejde, planlagte eftersyn og Safety First i "
           "den daglige praksis.")
    bullet(doc,
           "Serviceaftaler med eksterne leverandører fulgt op på "
           "responstid, kvalitet og leveringsevne, med økonomiske "
           "beslutninger inden for aftalt budget og tidsplan.")
    bullet(doc,
           "Facility management-ekspertise i renoverings- og "
           "ombygningsprojekter samt mindre og mellemstore "
           "facility-projekter på tværs af discipliner, med standarder "
           "og procedurer implementeret gennem Standard Work, 5S og "
           "PDCA og med blik for at digitalisere driften.")
    bullet(doc,
           "Oplære kolleger i facility-systemer og -procedurer, med "
           "struktureret onboarding og daglig planlægning, så rutinerne "
           "sidder i hverdagen og ikke kun i manualen.")

    bullet(doc,
           "Digitalisering af facility-processer: tilstand og "
           "omkostninger analyseret i Excel, Power Query og Power BI, "
           "så vedligehold kan prioriteres på data frem for "
           "fornemmelser ved driftsmøder.")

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
         "Bygninger og drift: ejendomsdrift og vedligehold over mange "
         "lokationer, bygningsansvar-lignende drift med eftersyn og "
         "stand, forebyggende vedligehold, installationer samt "
         "renoverings- og ombygningsprojekter med plan, budget og "
         "entreprenører. Samarbejdsrelationer med reception, security, "
         "projekter og leverandører bygges gennem klare aftaler og "
         "opfølgning til dørs. Akutte henvendelser prioriteres i "
         "samme rækkefølge som driften: sikkerhed først, kritiske "
         "funktioner næst, resten i aftalt plan.")
    para(doc,
         "Sikkerhed og myndighed: brandsikkerhed, sikringsanlæg og "
         "adgangskontrol i praktisk arbejde, ABA/ABV, nød- og "
         "panikbelysning, UPS, Safety First i praksis med LOTO, APV, "
         "risikovurdering, sikkerhedsrunderinger og nærved-hændelser. "
         "Myndighedskrav gennem el-autorisation (LV/MV/HV) og DS/HD "
         "60364. Sikkerhedsrunderinger og eftersyn dokumenteres, "
         "så tilstanden kan følges over tid og afvigelser får ejer "
         "og dato.")
    para(doc,
         "Systemer og sprog: DaluxFM dagligt til driftopgaver og "
         "eftersyn, CMMS, SAP ERP, Microsoft Office og Microsoft 365 i "
         "daglig brug, Excel og Power Query, Power BI samt Python og SQL "
         "til større analyser med menneskelig kontrol af indholdet. "
         "Dansk (modersmål) og engelsk (professionelt, mundtligt og "
         "skriftligt). Base i Måløv, Kalundborg som arbejdsplads.")
    para(doc,
         "Planlægning og økonomi: tilbud og beregning, tidsplaner med "
         "risici og detaljer fulgt op i kalenderen, økonomiske aftaler "
         "indgået inden for aftalt budget og beslutninger fulgt til "
         "dørs, så bygningerne får den vedligehold, der er planlagt, "
         "og økonomien holder det samme løfte. Detaljer i tidsplanen "
         "afgør, om et eftersyn bliver til tiden eller til en "
         "reklamation. Reklamationer lukkes først, når brugeren har "
         "meldt tilbage, at problemet er væk.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Senior Facility Operations Technician, Novo Nordisk: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
