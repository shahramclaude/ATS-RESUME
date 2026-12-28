#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Hvidovre_EnergiKlimaprojekter.py
Hvidovre Kommune - Erfaren projektleder til energi- og klimaprojekter ved
ejendomsomraadet (Drift og Vedligehold, Center for Trafik og Ejendomme).
Dansk brev plus CV, one DOCX. Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #540):
  register : Energi og vedligehold i eet greb
  aabning  : D (Tallet: 18-25 mio. kr. om aaret som indgang)
  struktur : Klimaplanen, synergierne, opfoelgningen

User confirmations 28.12.2026 (ask_user): erfaring i alle energiomraader
direkte generelt (EMS/Ento-typen, energimaerker, energirenoveringer,
bygningsdrift); politisk/kommunal direkte generelt (Biofos kommunejet +
politiske beslutningsprocesser, ingen kommuneansaettelse paastaaet);
udbud/projektering/byggeledelse direkte generelt med EU-udbud aabent og
fagtilsyns-graensen staaende; dansk brev + CV. Uddannelser kun i CVet
uden niveau-paaastand (standing rule).
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Hvidovre_EnergiKlimaprojekter.docx")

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
    for line in ("Hvidovre Kommune",
                 "Drift og Vedligehold, Center for Trafik og Ejendomme",
                 "Erfaren projektleder til energi- og klimaprojekter ved ejendomsområdet"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære Theis Rasmussen,", space_after=8)

    para(doc,
         "18-25 mio. kr. investeres hvert år i energi- og "
         "klimaprojekter på kommunens ejendomme. Beløbets "
         "størrelse er ikke det svære. Det svære er at få hver "
         "investering til at spille sammen med de "
         "vedligeholdelsesplaner, der allerede ligger for "
         "bygningerne, så samme krone både sænker "
         "energiforbruget og løser et vedligeholdelsesbehov. "
         "Prioriteringen af energiinvesteringer, fra klimaplan "
         "til færdigt anlæg og opfølgning på effekten, er kernen "
         "i min projektledererfaring.")

    h1(doc, "Klimaplanen: prioritering i lange planer")

    para(doc,
         "At prioritere klimaplanens investeringsmidler kræver "
         "overblik over både projekternes økonomi og bygningernes "
         "tilstand over årtier. Vedligeholdelsesplaner og "
         "servicekontrakter har været eget ansvar, som jeg selv "
         "har ejet og opbygget, og en portefølje på 37 samtidige "
         "CAPEX-projekter er styret i én samlet plan på tværs af "
         "engineering, indkøb og anlæg, hvor valg mellem "
         "projekter var hverdagen frem for styring af det enkelte "
         "projekt. Samme struktur går igen i beslutningsoplæg "
         "til ledelse og politiske udvalg: scope, økonomi, "
         "tidsplan, antagelser og risici samlet ét sted, så "
         "prioriteringen kan forsvares og dokumenteres.")
    para(doc,
         "Den politiske virkelighed er velkendt fra en kommunejet "
         "forsyning. Fire og et halvt år som vedligeholdelses- og "
         "driftsleder i døgnbemanding hos Biofos på Lynetten "
         "betød kommuner som ejere, politiske "
         "beslutningsprocesser som ramme og myndigheder som "
         "daglig modpart. Arbejdet i en politisk styret "
         "organisation, med åbenhed om prioriteringer og "
         "investeringer, er den kontekst, beslutningsgrundlagene "
         "er skrevet ind i.")

    h1(doc, "Synergierne: energi og vedligehold i samme projekt")

    para(doc,
         "Et energiprojekt i en bygning, der alligevel skal have "
         "nyt tag eller nye installationer, er to opgaver løst i "
         "én entreprise. Erfaringen dækker alle energiområder i "
         "bygninger og drift: energioptimering, energidata og "
         "forbrugsopfølgning i EMS-systemer som Ento, "
         "energimærkerne som prioriteringsgrundlag og den "
         "daglige bygningsdrift i Dalux FM med opgaver, eftersyn "
         "og tilstand. Et PDCA-program i procesindustrien skar "
         "energiomkostningerne med 40 procent målt mod baseline, "
         "og ventilations- og elteknik i bygninger har været "
         "daglig praksis i egen virksomhed med fuldt "
         "P&L-ansvar.")
    para(doc,
         "Data omsættes til beslutningsgrundlag med analyser i "
         "Python og SQL samt budgetlægning og business cases på "
         "tal, der kan kontrolleres. Når energidata, tilstand "
         "og energimærker ligger i samme billede, bliver det "
         "synligt, hvor en energirenovering samtidig løser et "
         "vedligeholdelsesbehov, og hvor rækkefølgen i den "
         "30-årige vedligeholdelsesplan skal ændres. Det er den "
         "synergi, stillingen skal skabe, og den kræver både "
         "teknikforståelse og økonomistyring i samme person.")

    h1(doc, "Opfølgningen: fra udbud til dokumenteret effekt")

    para(doc,
         "Projekterne planlægges, udbydes og kontraheres med "
         "projekteringsledelse med fagdiscipliner og grænseflader "
         "fra rådgiverbranchen, fagtilsyn og koordinering af "
         "entreprenører i udførelsesfasen og udbudsmateriale og "
         "tekniske specifikationer skrevet som eget arbejde. "
         "Kontraktgrundlaget har været AB 18 og ABT 18 med "
         "styring af eksterne rådgivere efter ABR 18. Offentlige "
         "EU-udbud efter udbudsloven står åbent som et "
         "oplæringsområde, der skal læres i stillingen.")
    para(doc,
         "Kvalitet, tid og økonomi styres gennem hele forløbet i "
         "projekttrekanten, og effekterne følges op bagefter: "
         "energiforbrug mod baseline, økonomien mod budgettet og "
         "gevinsten mod business casen. Samarbejdet med brugere, "
         "rådgivere, entreprenører og øvrige centre er hverdag "
         "fra tværfaglige projekter, hvor leverancer på tværs af "
         "automation, HVAC, arkitektur og el er koordineret med "
         "én samlet plan. Bidraget til udviklingen af kommunens "
         "strategiske energiindsats hentes i samme data, med "
         "energikonsulenten som faglig makker og brugerne i "
         "bygningerne som dem, resultatet skal virke for.")
    para(doc,
         "Hvidovres to hjørnesten, struktur og åbenhed om "
         "beslutninger samt klassisk projektledelse i "
         "projekttrekanten, er en arbejdsform, der passer til den "
         "måde, jeg selv har ledet projekter på. Fra Måløv er "
         "Hvidovre arbejdsområdet med fleksibel arbejdstid og "
         "hjemmearbejde efter aftale. Jeg ser frem til en samtale "
         "om, hvordan klimaplanens næste investeringer "
         "prioriteres bedst.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Autoriseret maskinmester og projektleder med mere end "
         "20 års erfaring med komplekse bygge-, energi- og "
         "anlægsprojekter fra idé til aflevering, heraf 37 "
         "samtidige CAPEX-projekter styret i én samlet plan. "
         "Energi i bygninger og drift er et samlet arbejdsfelt: "
         "energioptimering med dokumenteret besparelse på 40 "
         "procent af energiomkostningerne, energidata og "
         "forbrugsopfølgning i EMS-systemer, energimærker, "
         "Dalux FM i daglig drift samt vedligeholdelsesplaner "
         "og servicekontrakter ejet og opbygget selv. 4,5 års "
         "døgnbemanding som vedligeholdelses- og driftsleder hos "
         "Biofos (Lynetten) i en kommunejet forsyning med "
         "kommuner som ejere, politiske beslutningsprocesser og "
         "direkte myndighedskontakt. Beslutningsgrundlag til "
         "ledelse og politiske udvalg med scope, økonomi, "
         "tidsplan, antagelser og risici. Base i Måløv, "
         "Hvidovre som arbejdsområde.")

    h1(doc, "Fokusområder")

    bullet(doc,
           "Klimaplanens investeringer: prioritere anvendelsen af "
           "18-25 mio. kr. årligt i tæt sammenhæng med kommunens "
           "30-årige vedligeholdelsesplaner og langsigtede "
           "vedligeholdelsesstrategi, så energiprojekter og "
           "vedligehold understøtter hinanden.")
    bullet(doc,
           "Synergi i bygningerne: identificere og realisere "
           "synergier mellem energirenoveringer og "
           "vedligeholdelsesprojekter via energidata i Ento, "
           "tilstand og opgaver i Dalux FM og energimærkerne som "
           "grundlag for rækkefølge og timing.")
    bullet(doc,
           "Analyser og beslutningsgrundlag: gennemføre analyser, "
           "budgetlægning og business cases og omsætte data til "
           "beslutningsoplæg til ledelse og politiske udvalg med "
           "dokumenterede prioriteringer.")
    bullet(doc,
           "Udbud, projektering og byggeledelse: planlægge og "
           "kontrahere projekter med udbudsmateriale skrevet "
           "selv, projekteringsledelse med fagdiscipliner og "
           "grænseflader samt fagtilsyn og koordinering af "
           "entreprenører i udførelsesfasen.")
    bullet(doc,
           "Opfølgning og gevinstrealisering: styre kvalitet, tid "
           "og økonomi i projekttrekanten gennem hele forløbet "
           "og følge op på projekternes effekter mod baseline, "
           "budget og business case.")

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
         "Portefølje, økonomi og beslutninger: 37 samtidige "
         "CAPEX-projekter og 11 samtidige anlægsprojekter i én "
         "samlet plan med økonomistyring, tidsplanlægning og "
         "risikostyring som kerne. Budgetlægning og business "
         "cases på dokumenteret grundlag med dataanalyser i "
         "Python og SQL, og beslutningsoplæg til ledelse og "
         "politiske udvalg om investeringer, prioriteringer og "
         "timing i samme struktur hver gang. Politisk styret "
         "virkelighed fra en kommunejet forsyning med kommuner "
         "som ejere og politiske beslutningsprocesser som ramme.")
    para(doc,
         "Energi, bygninger og drift: energioptimering og "
         "bygningsdrift med alle energiområder dækket generelt, "
         "herunder energidata og forbrugsopfølgning i "
         "EMS-systemer som Ento, energimærker og "
         "energirenoveringer. Dalux FM i daglig drift med "
         "opgaver, eftersyn og tilstand samt tilsvarende CMMS- "
         "og SAP-arbejde. Vedligeholdelsesplaner og "
         "servicekontrakter ejet og opbygget selv. "
         "Energibesparelse på 40 procent af energiomkostningerne "
         "dokumenteret i et PDCA-program, målt mod baseline. "
         "Driftsgrundlaget er 4,5 år hos Biofos/Lynetten i "
         "døgnbemanding som vedligeholdelses- og driftsleder.")
    para(doc,
         "Udbud, kontrakt og samarbejde: udbudsmateriale og "
         "tekniske specifikationer skrevet som eget arbejde, "
         "kontraktarbejde efter AB 18 og ABT 18, styring af "
         "eksterne rådgivere efter ABR 18 og fagtilsyn og "
         "koordinering af entreprenører på byggepladsen. "
         "Offentlige EU-udbud efter udbudsloven står åbent som "
         "oplæringsområde. Samarbejde med brugere, rådgivere, "
         "entreprenører og øvrige centre på tværs af fagligheder "
         "med tydelig kommunikation på dansk, mundtligt og "
         "skriftligt, med base i Måløv og Hvidovre som "
         "arbejdsområde.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Projektleder energi- og klimaprojekter, Hvidovre Kommune: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
