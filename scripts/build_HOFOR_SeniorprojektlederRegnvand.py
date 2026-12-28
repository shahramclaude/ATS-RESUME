#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_HOFOR_SeniorprojektlederRegnvand.py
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

OUT = os.path.join("output", "Shahram_Ajloo_HOFOR_SeniorprojektlederRegnvand.docx")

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

    h1(doc, "Hvorfor denne stilling")

    para(doc,
         "Et skybrudsprojekt afgøres sjældent den dag, regnen "
         "falder. Det afgøres i de indledende faser, længe før "
         "grave- og borearbejdet står på pladsen: når målet er "
         "formuleret skarpt, interessenterne er samlet om bordet, "
         "og beslutningen kan træffes på et oplyst grundlag til "
         "tiden. Netop de tidlige faser er kernen i min erfaring "
         "som projektleder, og hos HOFOR får de en samfundsmæssig "
         "tyngde, som få andre projekter i Danmark har: "
         "klimatilpasning, forsyningssikkerhed og udviklingen af "
         "nye byområder.")

    h1(doc, "De tidlige faser: beslutninger før anlæg")

    para(doc,
         "At skabe fremdrift i komplekse projekter begynder i de "
         "første definitioner. Kravspecifikationer og tidlige "
         "tekniske valg, beslutningsgrundlag med scope, økonomi, "
         "tidsplan, antagelser og risici lagt frem for ledelsen, "
         "og fremdrift fulgt op på tværs af fagområder har båret "
         "37 samtidige CAPEX-projekter og anlægsprojekter fra "
         "specifikation til formel aflevering. Den samlede linje "
         "er ærlig: mere end 20 års projektledelse på tværs af "
         "brancher, heraf 4,5 år i døgnbemanding hos Biofos på "
         "Lynetten i København. Det er ikke 10 år udelukkende i "
         "forsyningsprojekter, og det påstår dokumentet heller ikke.")
    para(doc,
         "Erfaring med regn- og spildevandsprojekter er direkte "
         "oven på driftsgrundlaget fra Lynetten med pumper, SCADA "
         "og 24/7-beredskab i en kommunejet forsyning. Projekter "
         "inden for klimatilpasning og skybrudsprojekter er en del af "
         "samme vandfaglige praksis. Drikkevandsiden er derimod et "
         "nyt fagområde, "
         "og det siges åbent: styrken ligger i afløb og spildevand, "
         "i den ende af systemet, hvor vandet lander, og i de "
         "projekter, der får vandet sikkert derhen.")

    h1(doc, "Interessenterne: myndigheder, kommuner og fag")

    para(doc,
         "I HOFORs projekter mødes drift, miljø, jura og "
         "planlægning om samme sag, og uden for huset venter "
         "kommuner, myndigheder og borgere, der mærker resultatet. "
         "Kommunesamarbejde har været hverdag, ikke undtagelse: "
         "Biofos ejes af kommunerne, og driftslederrollen arbejdede "
         "i en offentlig ejet forsyning med direkte myndighedskontakt "
         "og indberetninger i reguleret sammenhæng under en "
         "spildevandsplan, der vedtages politisk. Erfaringen "
         "omfatter myndighedsprocesser, miljøvurderinger (VVM og "
         "miljøtilladelser) og politiske beslutningsprocesser samt "
         "samarbejde med offentlige myndigheder. Komplekse "
         "interessentlandskaber håndteres ved at bringe "
         "perspektiverne frem tidligt, før uenigheden bliver dyrere "
         "end løsningen. Kommunikationen er en del af styringen: "
         "tydelige kommunikative evner på dansk, mundtligt og "
         "skriftligt, er det, der skaber tillid og samarbejde på "
         "tværs af fagligheder og organisationer.")

    h1(doc, "Beslutningerne: økonomi, risiko og udbud")

    para(doc,
         "Fremdrift skabes med mål, økonomi, tidsplan, kvalitet og "
         "risici på én plan: målformulering ved start, "
         "økonomistyring undervejs, risikostyring med kvantitative "
         "modeller, hvor Monte Carlo-simulering er bekræftet "
         "praksis, og rapportering til ledelse og styregrupper med "
         "beslutningsoplæg i samme struktur hver gang, så "
         "grundlaget forelå, når beslutningen skulle træffes.")
    para(doc,
         "Udbud og tilbud, kontraktstyring og samarbejde med "
         "rådgivere hører til anlægsarbejdet: udbudsmateriale og "
         "aftalegrundlag fra entreprenørsiden, AB 18 og ABT 18 i "
         "kontrakterne og styring af eksterne rådgivere efter "
         "ABR 18 som bekræftet praksis. Grænsen siges lige så "
         "åbent: offentlige EU-udbud efter "
         "forsyningsvirksomhedsdirektivet er et oplæringsområde "
         "hos HOFOR, ikke selvstændig erfaring endnu.")
    para(doc,
         "HOFOR arbejder efter mottoet Hos os får du plads, og "
         "sektionen Vand Projektudvikling København i Vand "
         "Planlægning er præget af høj faglighed, stærkt samarbejde "
         "og en uformel omgangstone, hvor vi arbejder på tværs af "
         "fagligheder og organisationer for at finde de bedste "
         "løsninger i fællesskab. Det er den arbejdsform, jeg "
         "trives i, og forebyggelsen af oversvømmelser i "
         "hovedstadsområdet giver opgaven en vægt ud over den "
         "enkelte tidsplan. Jeg ser frem til en samtale om "
         "projekternes første faser.")


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)

    h1(doc, "Profil")

    para(doc,
         "Seniorprojektleder med 20+ års samlet erfaring med at "
         "lede komplekse anlægs- og CAPEX-projekter fra de tidlige "
         "faser til aflevering og drift, heraf 4,5 års "
         "døgnbemanding som vedligeholdelses- og driftsleder hos "
         "Biofos (Lynetten) i en kommunejet forsyning. Direkte "
         "erfaring med regn-, spildevands- og "
         "klimatilpasningsprojekter og med myndighedsprocesser, "
         "miljøvurderinger (VVM/miljøtilladelser), politiske "
         "beslutningsprocesser og samarbejde med offentlige "
         "myndigheder på generelt niveau. Stærk på målformulering, "
         "økonomistyring, risikostyring og rapportering til ledelse "
         "og styregrupper, herunder Monte Carlo-simulering som "
         "bekræftet praksis. Udbud og tilbud, kontraktstyring og "
         "styring af eksterne rådgivere (AB 18, ABT 18, ABR 18) "
         "dokumenteret fra anlægsarbejdet; offentlige EU-udbud "
         "efter forsyningsvirksomhedsdirektivet er et "
         "oplæringsområde. Drikkevandssiden er ny; afløb og "
         "spildevand er den dokumenterede side. Arbejdet på tværs af "
         "fagligheder og organisationer for at finde de bedste "
         "løsninger i fællesskab er den arbejdsform, der bærer "
         "komplekse projekter fra første skitse til drift.")

    h1(doc, "Fokusområder")

    bullet(doc,
           "De tidlige faser: lede komplekse anlægsprojekter i de "
           "indledende faser med kravspecifikation, tidlige valg og "
           "beslutningsgrundlag, så beslutninger træffes rettidigt "
           "på et oplyst grundlag.")
    bullet(doc,
           "Fremdrift, økonomi og risici: styre projekternes mål, "
           "økonomi, tidsplan, kvalitet og risici med "
           "målformulering, økonomistyring og risikostyring, "
           "herunder Monte Carlo-simulering og kvantitativ "
           "risikomodellering.")
    bullet(doc,
           "Tværgående koordinering: koordinere indsatser på tværs "
           "af fagområder og forretningsenheder, herunder drift, "
           "miljø, jura og planlægning, og grænseflader mellem fag, "
           "rådgivere, entreprenører og myndigheder.")
    bullet(doc,
           "Myndigheder og interessenter: varetage "
           "myndighedsprocesser, miljøvurderinger og politiske "
           "beslutningsprocesser samt HOFORs interesser i eksterne "
           "fora og tværgående samarbejder med solide "
           "samarbejdsrelationer.")
    bullet(doc,
           "Udbud, kontrakt og rådgivere: kendskab til udbud, "
           "kontraktstyring og samarbejde med rådgivere og "
           "anlægsarbejde efter AB 18, ABT 18 og ABR 18, med "
           "EU-udbud efter forsyningsvirksomhedsdirektivet som "
           "oplæringsområde.")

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
         "Projektledelse, økonomi og risiko: 37 samtidige "
         "CAPEX-projekter og 11 samtidige anlægsprojekter fra "
         "specifikation til formel aflevering, med fremdrift, "
         "økonomi, tidsplan, kvalitet og risici fulgt op på tværs. "
         "Målformulering, økonomistyring og risikostyring som "
         "kernekompetencer, med Monte Carlo-simulering og "
         "kvantitative sandsynlighedsbetragtninger som bekræftet "
         "praksis. Rapportering til ledelse og styregrupper med "
         "selvstændigt formandskab af styregrupper og "
         "ledelsesmateriale i samme struktur hver gang.")
    para(doc,
         "Forsyning, vand og miljø: 4,5 års spildevandsdrift hos "
         "Biofos/Lynetten i døgnbemanding med pumper, SCADA, "
         "skifteholdsdrift og sikkerhedsdisciplin, plus direkte "
         "erfaring med regn-, spildevands- og "
         "klimatilpasningsprojekter på generelt niveau. "
         "Myndighedsprocesser, miljøvurderinger (VVM og "
         "miljøtilladelser), politiske beslutningsprocesser og "
         "samarbejde med offentlige myndigheder i reguleret "
         "sammenhæng, herunder direkte myndighedskontakt og "
         "indberetninger generelt beskrevet uden navngivet "
         "myndighed. Systemkendskabet omfatter også den modtagende "
         "ende: renseanlæggets drift har været daglig virkelighed, "
         "ikke kun reference fra projektmøder.")
    para(doc,
         "Udbud, kontrakt og kommunikation: udbud og tilbud, "
         "underentreprenører, aftalegrundlag og afleveringspakker "
         "fra anlægsarbejdet, kontraktstyring efter AB 18 og "
         "ABT 18 og styring af eksterne rådgivere efter ABR 18. "
         "Grænsen står åbent: offentlige EU-udbud efter "
         "forsyningsvirksomhedsdirektivet er et oplæringsområde, "
         "ikke selvstændig erfaring. Tydelige kommunikative evner "
         "på dansk, mundtligt og skriftligt, og engelsk i "
         "internationale fora. Base i Måløv med København som "
         "arbejdsplads.")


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
