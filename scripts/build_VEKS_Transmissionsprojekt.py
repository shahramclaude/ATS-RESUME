#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_VEKS_Transmissionsprojekt.py
VEKS - Projektleder til stort transmissionsprojekt (overskudsvarme fra
Kalundborg oestover mod hovedstaden), Plan & Kontrakt, Glostrup.
Dansk brev plus CV, one DOCX. Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #541):
  register : Varme paa tvaers af Sjaelland
  aabning  : A (Placen: varmen opstaar i Kalundborg, vaerdien og
             beslutningen ligger oestpaa)
  struktur : Idefasen, beslutningsgrundlaget, interessenterne

User confirmations 28.12.2026 (ask_user): termisk erfaring direkte
generelt (kedler, damp, fjernvarme; varmeregulering som reguleret
forsyningsvirkelighed, ingen kraftvaerksansaettelse); bestyrelsesniveau
direkte generelt uden sekretariatstitel; aeerlig skala (metode generelt,
ingen milliardprojekt-paaastand); dansk brev + CV uden alder/foto.
Uddannelser kun i CVet uden niveau-paaastand (standing rule).
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_VEKS_Transmissionsprojekt.docx")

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
    for line in ("VEKS",
                 "Plan & Kontrakt, Glostrup",
                 "Projektleder til transmissionsprojekt"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære Sanne Rendal,", space_after=8)

    para(doc,
         "En fjernvarmeledning fra Kalundborg bliver ikke til i "
         "Kalundborg. Overskudsvarme opstår i industriklyngen "
         "vestpå, og værdien afgøres østover på Sjælland, "
         "hvor husstandene og nettet er. Det er i idéfasen, den "
         "afgørelse formes: i analyserne, i usikkerhederne der "
         "afklares, og i det beslutningsgrundlag, som ledelse og "
         "bestyrelse kan træffe beslutning på, når tallene "
         "holder. Præcis det arbejde, at drive idé- og "
         "analysefaser frem til beslutning, er kernen i min "
         "erfaring.")

    h1(doc, "Idéfasen: afklaring før anlæg")

    para(doc,
         "De tidlige faser er arbejdsformen: kravspecifikation "
         "og tidlige tekniske definitioner, analyser og "
         "beregninger med fremdrift og retning, myndigheds- og "
         "interessentprocesser før anlægget er besluttet. "
         "Projekter er ledet fra idé til aflevering i mere end "
         "20 år, senest med 37 samtidige CAPEX-projekter samlet "
         "i én plan på tværs af engineering, indkøb og anlæg, "
         "hvor kompleksitet blev omsat til risici og "
         "beslutningsgrundlag med selvbyggede kapacitetsmodeller "
         "i Excel og Python og Monte Carlo-simulering. "
         "Krone-skalaen er en anden end transmissionsledningens, "
         "men spørgsmålene er de samme: Hvad koster det, hvad "
         "risikerer det, og hvad skal besluttes nu for at holde "
         "retningen?")
    para(doc,
         "Sideløbende opgaver prioriteres med struktur frem for "
         "temposkift: scope, antagelser, økonomi, tidsplan og "
         "risici fulgt som ét styringsgrundlag, så arbejdet hele "
         "tiden bevæger sig i den rigtige retning, også når "
         "interessenterne trækker adskillige veje. "
         "Selvstændighed og vedholdenhed i den fase er det, der "
         "senere sparer anlægsfasen for omveje.")

    h1(doc, "Beslutningsgrundlaget: ledelse og bestyrelse")

    para(doc,
         "Beslutningsgrundlag til ledelse og bestyrelse er "
         "skrevet og præsenteret på direktion/bestyrelsesniveau "
         "som dokumenteret arbejdsform: investeringsbeslutninger "
         "lagt frem med scope, økonomi, tidsplan, antagelser og "
         "risici samlet tværfagligt fra fagområderne, uafklarede "
         "spørgsmål afklaret før mødet og valgene gjort "
         "tydelige. Dagsorden, mødemateriale og opfølgning har "
         "været eget ansvar, så beslutninger og frister var "
         "klare bagefter.")
    para(doc,
         "De store termiske værkers ændrede rolle i takt med "
         "elektrificeringen af fjernvarmen betyder, at "
         "infrastrukturen i milliardklassen skal tænkes sammen "
         "på tværs af regionen frem for projekt for projekt, så "
         "det sammenhængende østdanske varmesystem hænger sammen "
         "også om ti og tyve år. Enkeltløsninger ind i det større "
         "perspektiv er den tilrettelæggelsesmåde, analyserne "
         "herfra er bygget på: hvert valg belyst for, hvad det "
         "betyder for helheden, økonomien og tiden. Bidrag til "
         "den strategiske retning hentes i samme materiale, ikke "
         "ved siden af det.")

    h1(doc, "Interessenterne: mange bordender, én retning")

    para(doc,
         "Et komplekst interessentlandskab med kommuner som "
         "ejere, myndigheder, rådgivere og forsyninger er hverdag "
         "fra en kommunejet forsyning. Fire og et halvt år som "
         "vedligeholdelses- og driftsleder i døgnbemanding hos "
         "Biofos på Lynetten betød politiske beslutningsgange, "
         "reguleret drift og daglig myndighedskontakt som ramme "
         "for projekter og drift. Strategisk "
         "interessenthåndtering på tværs af fag og organisationer "
         "er skrevet ind i samme erfaring, med dansk formidling "
         "mundtligt og skriftligt som skarp daglig disciplin.")
    para(doc,
         "Termisk drift er praktisk kendt fra gulvet: kedler, "
         "damp- og kondensatanlæg og fjernvarme som drift og "
         "vedligehold, med varmeforsyning blandt anlægstyperne i "
         "projekteringen og energioptimering dokumenteret med 40 "
         "procent lavere energiomkostninger målt mod baseline. "
         "Kombineret med projekteringsledelse, fagtilsyn og "
         "koordinering af entreprenører giver det en "
         "projektleder, der kan følge en analyse fra regneark til "
         "anlæg uden at miste jordforbindelsen.")
    para(doc,
         "Plan & Kontrakt er beskrevet som et team, hvor ansvar "
         "tages i egne opgaver og faglig sparring deles åbent. "
         "Det er den arbejdsform, jeg trives i. Arbejdsstedet i "
         "Glostrup er arbejdsområdet fra base i Måløv, med "
         "fleksible rammer og hjemmearbejde efter behov. Jeg ser "
         "frem til en samtale om afklaringsarbejdet frem mod "
         "beslutningen om transmissionsledningen.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Projektleder og maskinmester med mere end 20 års "
         "erfaring med komplekse anlægs- og "
         "infrastrukturprojekter fra idé til aflevering, heraf 37 "
         "samtidige CAPEX-projekter i én samlet plan. Tidlige "
         "faser er kerneområdet: kravspecifikation, analyser og "
         "beregninger, myndigheds- og interessentprocesser før "
         "anlæg samt beslutningsgrundlag til ledelse og "
         "bestyrelse med scope, økonomi, tidsplan, antagelser og "
         "risici, dokumenteret på direktion/bestyrelsesniveau. "
         "Praktisk termisk erfaring med kedler, damp og "
         "fjernvarme fra drift og vedligehold generelt, oven på "
         "4,5 års døgnbemanding som vedligeholdelses- og "
         "driftsleder hos Biofos (Lynetten) i en kommunejet "
         "forsyning. Base i Måløv, Glostrup som arbejdsområde.")

    h1(doc, "Fokusområder")

    bullet(doc,
           "Idé- og analysefaser: drive og tilrettelægge "
           "idé- og analysefaser i større projekter internt og "
           "eksternt, med fremdrift og retning på analyser og "
           "beregninger, før anlægget besluttes.")
    bullet(doc,
           "Beslutningsgrundlag: udarbejde materiale, der danner "
           "beslutningsgrundlag for VEKS' ledelse og bestyrelse, "
           "med investeringsbeslutninger lagt frem i samme "
           "struktur hver gang og uafklarede spørgsmål afklaret "
           "før mødet.")
    bullet(doc,
           "Interessenter: navigere i et komplekst "
           "interessentlandskab med ejerkommuner, myndigheder, "
           "rådgivere og forsyninger som samtidige modparter, "
           "med politiske beslutningsgange som en del af rammen.")
    bullet(doc,
           "Energisystemer og termisk: indsigt i energisystemer "
           "og energiinfrastruktur med varmereguleringen som "
           "reguleret ramme, bygget på praktisk erfaring med "
           "kedler, damp og fjernvarme fra drift og vedligehold "
           "generelt.")
    bullet(doc,
           "Større perspektiv: tænke enkeltløsninger ind i et "
           "større perspektiv, så transmissionsledningen fra "
           "Kalundborg ind mod hovedstaden understøtter en "
           "helhedsorienteret varmeplanlægning og VEKS' strategi.")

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
         "Tidlige faser og beslutninger: kravspecifikation, "
         "tidlige tekniske definitioner og beslutningsgrundlag "
         "som direkte erfaring uden formel FEED- eller "
         "Gate-titel, med scope, antagelser, budget og tidsplan "
         "fulgt som styringsgrundlag på tværs af engineering, "
         "indkøb og anlæg. 37 samtidige CAPEX-projekter og 11 "
         "samtidige anlægsprojekter i én samlet plan med "
         "selvbyggede kapacitetsmodeller i Excel og Python samt "
         "Monte Carlo-simulering. Beslutningsoplæg og rapportering "
         "på direktion/bestyrelsesniveau, herunder "
         "investeringsbeslutninger i porteføljeansvar, med "
         "dagsorden og opfølgning som eget ansvar.")
    para(doc,
         "Energi og termisk drift: praktisk erfaring med kedler, "
         "damp- og kondensatanlæg og fjernvarme fra drift og "
         "vedligehold på generelt niveau. Varmeforsyning, "
         "varmepumper, køleanlæg, trykluft og vandbehandling "
         "indgår som anlægstyper i projektering og drift, mens "
         "kedelanlæg ikke er projekteret af egen hånd; "
         "kedelerfaringen er praktisk arbejde i driften. "
         "Energibesparelse på 40 procent af energiomkostningerne "
         "dokumenteret i et PDCA-program, målt mod baseline. "
         "Driftsledelse hos Biofos/Lynetten i en kommunejet "
         "forsyning med reguleret drift og direkte "
         "myndighedskontakt.")
    para(doc,
         "Interessenter og formidling: strategisk "
         "interessenthåndtering med kommuner, myndigheder, "
         "rådgivere efter ABR 18 og forsyninger som modparter, "
         "politiske beslutningsgange og ejerforhold som ramme. "
         "Styring af eksterne rådgivere, projekteringsledelse med "
         "fagdiscipliner og fagtilsyn og koordinering af "
         "entreprenører på anlægsprojekter. Skarp formidling på "
         "dansk, mundtligt og skriftligt, med engelsk i "
         "internationale fora. Skalaen i kroner på de "
         "dokumenterede projekter er mindre end "
         "transmissionsledningens, mens kompleksiteten og "
         "beslutningsformen er den samme, med base i Måløv og "
         "Glostrup som arbejdsområde.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Projektleder transmissionsprojekt, VEKS: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
