#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_COWI_SpecialistProjektlederVand.py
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

OUT = os.path.join("output", "Shahram_Ajloo_COWI_SpecialistProjektlederVand.docx")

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

    h1(doc, "Hvorfor COWI, og hvorfor vand")

    para(doc,
         "Tre spor bærer den her profil: vandfaglighed fra "
         "spildevandsdrift i døgnbemanding, projektledelse af "
         "komplekse anlægsprojekter fra de første definitioner til "
         "aflevering, og tværfagligt samarbejde på tværs af fag og "
         "kontorer. Hos COWI samles de tre spor i afdelingen Vand "
         "og Klimatilpasning, hvor hele vandkredsløbet er "
         "arbejdsfeltet, og hvor projekterne går fra lokale opgaver "
         "med tæt kundekontakt til store tværfaglige projekter.")

    h1(doc, "Fagligheden: hele vandkredsløbet")

    para(doc,
         "Grunden er lagt i forsyningen inden for vand- og "
         "miljøområdet. Hos Biofos på Lynetten blev "
         "spildevandsanlægget drevet døgnet rundt i 4,5 år med "
         "pumper, SCADA, skifteholdsdrift og akut fejlfinding som "
         "daglig virkelighed i kritisk infrastruktur, hvor arbejdet "
         "med afvanding, klimatilpasning, renseanlæg og grundvand "
         "mødes i ét system. Oven på driftsgrundlaget kommer "
         "direkte erfaring med regn-, spildevands- og "
         "klimatilpasningsprojekter, herunder separeringsprojekter, "
         "fremtidssikring af afløbssystemer og håndtering af regn- "
         "og skybrudsvand på terræn.")
    para(doc,
         "Erfaringen spænder over områderne i opslaget: afløbs-, "
         "klima- og spildevandsprojekter; fremtidens renseanlæg og "
         "løsninger til rensning af spildevand; grundvandskortlægning "
         "og håndtering af terrænnært grundvand; blå-grønne "
         "løsninger på terræn; renovering og projektering af "
         "bygværker, bassiner og pumpestationer; skybrudstunneller "
         "og store infrastrukturprojekter; samt "
         "miljøkonsekvensvurderinger. Maskinprojektering er udført "
         "som eget ansvar i flere projekter med dimensionering af "
         "pumper, røranlæg, ventiler og blæsere, og pumpestationer "
         "indgår både fra drift og projekter på generelt niveau.")

    h1(doc, "Projektledelsen: overblik, rammer og fremdrift")

    para(doc,
         "Rollen i COWI skal primært være projektlederens: at "
         "skabe overblik, drive projekter fremad og samle de "
         "relevante fagligheder, så kundernes behov og projekternes "
         "rammer omsættes til konkrete løsninger. Erfaringen er 37 "
         "samtidige CAPEX-projekter på tværs af engineering, indkøb "
         "og anlæg, anlægsprojekter fra specifikation til formel "
         "aflevering, udbudsmateriale og tekniske specifikationer "
         "skrevet som eget arbejde og styregrupper ledet med "
         "selvstændigt formandskab. Som specialistgrundlag ligger "
         "den vandfaglige fordybelse i den anden ende af samme "
         "projekter: faglig fordybelse, rådgivning og sparring til "
         "projektledere og kollegaer på tværs af discipliner, hvor "
         "erfaringen fra driften kender anlæggets virkelighed.")
    para(doc,
         "Kundedialogen har været hverdag med offentlige ejere og "
         "aktører: Biofos ejes af kommunerne, og arbejdet foregik i "
         "en offentlig ejet forsyning med direkte myndighedskontakt "
         "og indberetninger i reguleret sammenhæng. Miljøvurderinger "
         "(VVM og miljøtilladelser), politiske beslutningsprocesser "
         "og samarbejde med offentlige myndigheder indgår i "
         "erfaringen på generelt niveau, og grænseflader mellem fag, "
         "rådgivere, entreprenører og myndigheder er styret gennem "
         "procesledelse på tværs af fagligheder og organisationer.")

    h1(doc, "Fællesskabet: sparring i hele landet")

    para(doc,
         "Det landsdækkende faglige fællesskab med ca. 180 kolleger "
         "er en styrke, jeg kender fra matrixarbejde på tværs af "
         "organisationer og fag, i en voksende projektportefølje, "
         "hvor videndeling og sparring på tværs af kontorer hører "
         "til hverdagen. Hos COWI går faglighed, socialt sammenhold "
         "og omsorg for hinanden hånd i hånd, og forskellige "
         "perspektiver og forestillinger ses som styrker. Den "
         "arbejdsform passer til projekter, hvor landskabsarkitekter "
         "og specialister inden for vej, bane og byggeri skal spille "
         "sammen med vandfagligheden om løsninger, der kan realiseres. "
         "Bæredygtige løsninger tænkes ind fra start: et "
         "PDCA-program i procesindustrien skar energiomkostningerne "
         "med 40 procent målt mod baseline, og samme måleprincip "
         "gælder vand, hvor løsningen skal kunne måles på drift og "
         "effekt. COWI arbejder for en bæredygtig og levende verden, "
         "og det fællesskab skaber tilhørsforhold og arbejdsglæde. "
         "Jeg ser frem til en samtale, hvor motivationen og "
         "retningen kan udfoldes ved bordet. Uanset kontor er "
         "fagmiljøet det samme: sparring på tværs af landet er en "
         "del af hverdagen, ikke en undtagelse.")


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)

    h1(doc, "Profil")

    para(doc,
         "Projektleder med specialistgrund i vand. Mere end 20 års "
         "samlet erfaring med at lede komplekse anlægs- og "
         "CAPEX-projekter fra tidlige definitioner til aflevering og "
         "drift, heraf 4,5 års døgnbemanding som vedligeholdelses- "
         "og driftsleder hos Biofos (Lynetten) i en kommunejet "
         "forsyning. Fagligheden spænder over afløb, klima og "
         "spildevand: regn- og skybrudsprojekter, separering og "
         "fremtidssikring af afløbssystemer, renseanlæg og rensning "
         "af spildevand, pumpestationer, bassiner og bygværker, "
         "grundvand og terrænnært grundvand, blå-grønne løsninger "
         "på terræn, skybrudstunneller og "
         "miljøkonsekvensvurderinger, beskrevet på generelt niveau "
         "uden arbejdsgiverbinding ud over det dokumenterede "
         "Biofos-forløb. Maskinprojektering af pumper, røranlæg, "
         "ventiler og blæsere er udført som eget ansvar. Stærk på "
         "overblik, fremdrift, økonomi, tidsplan og risici, "
         "styregrupper og dialog med kunder, kommuner og "
         "myndigheder. Kontorbase efter aftale; base i Måløv.")

    h1(doc, "Fokusområder")

    bullet(doc,
           "Projektledelse og fremdrift: drive projekter fremad med "
           "overblik i tæt dialog med kunder, interessenter og "
           "projektteamet, så kundens behov og projekternes rammer "
           "omsættes til konkrete løsninger.")
    bullet(doc,
           "Afløb, klima og spildevand: klimatilpasning, "
           "separeringsprojekter og fremtidssikring af "
           "afløbssystemer samt løsninger til rensning af spildevand "
           "og fremtidens renseanlæg.")
    bullet(doc,
           "Pumpestationer, bassiner og bygværker: renovering og "
           "projektering af pumpestationer, bassiner og bygværker "
           "på generelt niveau, herunder dimensionering af pumper, "
           "røranlæg, ventiler og blæsere som eget ansvar.")
    bullet(doc,
           "Grundvand, miljø og terræn: grundvandskortlægning og "
           "håndtering af terrænnært grundvand, regn- og "
           "skybrudsvand på terræn, blå-grønne løsninger og "
           "miljøkonsekvensvurderinger.")
    bullet(doc,
           "Kunder og fællesskab: rådgivning og sparring på tværs af "
           "discipliner i et landsdækkende fagligt fællesskab, med "
           "bæredygtige løsninger tænkt ind fra start.")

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
         "Projektledelse og økonomistyring: 37 samtidige "
         "CAPEX-projekter og 11 samtidige anlægsprojekter fra "
         "specifikation til formel aflevering, med mål, økonomi, "
         "tidsplan, kvalitet og risici fulgt op på tværs. "
         "Udbudsmateriale og tekniske specifikationer skrevet som "
         "eget arbejde, Design & Build gennemført, styring af "
         "eksterne rådgivere efter ABR 18, kontraktarbejde efter "
         "AB 18 og ABT 18 samt selvstændigt formandskab af "
         "styregrupper med rapportering til ledelse i samme struktur "
         "hver gang. Målbare resultater på drift og effekt er en del "
         "af samme opfølgning, ikke et separat rapporteringslag.")
    para(doc,
         "Vandfaglighed og projektering: 4,5 års spildevandsdrift "
         "hos Biofos/Lynetten i døgnbemanding med pumper, SCADA, "
         "skifteholdsdrift og sikkerhedsdisciplin, plus erfaring "
         "med renseanlæg, pumpestationer, slambehandling og "
         "biogasanlæg fra drift og projekter på generelt niveau. "
         "Maskinprojektering af pumper, røranlæg, ventiler og "
         "blæsere i flere projekter, byggeledelse og fagtilsyn som "
         "eget ansvar og arbejde med afløbssystemer, bassiner, "
         "bygværker, skybrudstunneller og terrænnært grundvand "
         "beskrevet som områder uden arbejdsgiverbinding. Erfaringen "
         "med drift i kritisk infrastruktur giver projekteringen et "
         "driftsperspektiv, der sjældent kommer fra tegnebrættet alene.")
    para(doc,
         "Samarbejde, miljø og kommunikation: tværfaglige projekter "
         "i samarbejde med landskabsarkitekter og specialister "
         "inden for vej, bane og byggeri som grænseflader i "
         "procesledelsen, myndighedsprocesser og miljøvurderinger "
         "(VVM og miljøtilladelser), politiske beslutningsprocesser "
         "og direkte myndighedskontakt i reguleret sammenhæng. "
         "Faglig fordybelse, rådgivning og sparring til kunder og "
         "kollegaer, mentoring og coaching i hverdagen og tydelig "
         "kommunikation på dansk og engelsk. Base i Måløv, kontor "
         "efter aftale.")


def main():
    doc = Document()
    configure(doc)
    intro(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Specialist / projektleder, vand og klimatilpasning, COWI: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
