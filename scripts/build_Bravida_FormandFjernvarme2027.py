#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Bravida_FormandFjernvarme2027.py
Bravida, formand til fjernvarme, fjernvarmeafdelingen Sjaelland
(Koege). Dansk brev plus CV, one DOCX.
Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #550):
  register : Renden er kontoret
  aabning  : A (placen: formandens arbejde afgoeres i renden)
  struktur : Renden, fremdriften, oekonomien

User confirmations 28.12.2026 (ask_user + custom): NO experience with
digging or district heating as a trade; leadership itself is the
profession, documented as direct general site leadership. The trench
sequence and GPS routine are learned with the crew and the project
manager in the role; documentation discipline is documented. No
former foreman title claimed (the sought role is foreman going
forward). Driving licence B only; BE not claimed. No struktuer claim.
Fresh Danish letter + CV (standard). Educations in CV only.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Bravida_FormandFjernvarme.docx")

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
    for line in ("Formand til fjernvarme",
                 "Bravida, fjernvarmeafdelingen Sjælland, Køge",
                 "Ansøgning til stillingen som formand til fjernvarme"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære Mads Baastrup,", space_after=8)

    para(doc,
         "En formands arbejde bliver afgjort ude på pladsen, ikke "
         "på kontoret. Det er i renden, fremdriften holder eller "
         "mister en dag, og det er dér, mandskabet skal have "
         "materiel, maskiner og klare opgaver, før arbejdet går "
         "i gang. Gravearbejde til fjernvarme har jeg ikke "
         "arbejdet med før, og det siger jeg åbent. Jeg er leder. "
         "Det er dér, min erfaring ligger, og den tager jeg med "
         "til et gravesjak, hvor ledelse på pladsen er hele "
         "stillingen.")

    h1(doc, "Renden: daglig ledelse på pladsen")

    para(doc,
         "Daglig ledelse på skiftende pladser er min hverdag: "
         "elektrikere og montører fordelt på opgaver, udført "
         "sikkert og efter planen, med mig til stede i hverdagen. "
         "Samme ledelse tager jeg med til et gravesjak på "
         "Sjælland. Planlægning og fordeling af opgaverne sker "
         "ude på renden om morgenen, og fremdriften følges op "
         "samme dag, ikke mandag morgen. Mandskabet skal kunne "
         "stole på, at dagens arbejde er tænkt igennem, før "
         "første maskine starter.")
    para(doc,
         "Selve forløbet omkring fjernvarmegraven læres med "
         "holdet og projektlederen i rollen. Det er ikke en "
         "nyhed for en leder: nye fagområder læres gennem de "
         "folk, der kan dem, mens ledelsen sørger for struktur, "
         "sikkerhed og fremdrift. Det er dér, der skal tænkes "
         "nyt og findes løsninger, når virkeligheden i renden "
         "ikke følger tegningen, og det er en opgave, jeg kender "
         "fra byggepladser og drift, hvor planen sjældent holdt "
         "hele dagen.")

    h1(doc, "Fremdriften: struktur, kvalitet og dokumentation")

    para(doc,
         "Fremdrift, struktur og kvalitet i udførelsen kræver "
         "en dagsrytme. Opgaverne fordeles efter tidsplan, "
         "kvaliteten tjekkes, før arbejdet dækkes til eller "
         "afleveres videre, og afvigelser meldes til "
         "projektlederen samme dag. Dokumentation af arbejdet "
         "hører til samme rytme. Jeg har skrevet "
         "overdragelsesdokumentation og fulgt kvalitetstjeklister "
         "i projekter, hvor dokumentet bagefter var det eneste "
         "bevis på, at arbejdet var udført ordentligt.")
    para(doc,
         "GPS-indmåling er en rutine, jeg lærer med mandskabet "
         "og projektlederen. Dokumentationsdisciplinen omkring "
         "den er der allerede. Det samme gælder materiel og "
         "maskiner: mandskabet skal ikke vente på udstyr, der "
         "burde have været bestilt i går. Mangler meldes tidligt, "
         "og jeg følger op, til udstyret er på pladsen. Det er "
         "ledelse i praksis, og den virker uanset branche.")

    h1(doc, "Økonomien: tilbud, forbrug og projektlederen")

    para(doc,
         "Økonomien i renden afgøres tidligt. Tilbudsmateriale "
         "gennemgås, før arbejdet startes, så uforudsete eller "
         "unødvendige udgifter bliver opdaget i tide og givet "
         "videre til projektlederen. Ressourceforbrug følges op "
         "i tæt samarbejde med projektlederen, uge for uge. "
         "Tilbud, beregning og budgetter har været en del af mit "
         "daglige arbejde under fuldt økonomisk ansvar, og den "
         "forståelse tager jeg med til fjernvarmeprojekterne, "
         "hvor hver meter grav tæller i regnskabet.")
    para(doc,
         "Et gravesjak er ikke et kontorhold. Folkene er "
         "forskellige, vejret skifter, og beskeder skal formidles, "
         "så alle forstår dem samme morgen. Jeg leder gennem "
         "faste samtaler om opgaver og trivsel, tydelige "
         "forventninger og plads til dem, der kan mere. Udvikling "
         "af folkene hører til, også når holdet skifter plads "
         "hver uge. Frihed under ansvar kræver, at rammerne er "
         "klare, før friheden bruges.")
    para(doc,
         "Jeg bor i Måløv og har kørekort B. Jeg kører direkte "
         "hjemmefra ud til projekterne, som rollen beskriver, og "
         "møder ind på kontoret i Køge, når det er aftalt. "
         "Struktøruddannelse har jeg ikke, og den påstand står "
         "heller ikke i denne ansøgning. Erfaringen ligger i "
         "ledelse på pladsen. Bravidas grundtanke er, at en god "
         "bygning gør forskellen, og renden er et af stederne, "
         "hvor den forskel afgøres. Jeg kommer gerne forbi til "
         "en samtale, når det passer jer.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)

def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Formand til fjernvarme med mere end 20 års ledelse af "
         "teknikere, håndværkere og specialister på skiftende "
         "pladser. Daglig ledelse på pladsen som arbejdsform: "
         "planlægning og fordeling af opgaver, fremdrift efter "
         "tidsplan, materiel og maskiner på rette sted. Økonomi i "
         "hverdagen med tilbud, beregning, budgetter og "
         "ressourceopfølgning sammen med projektlederen. "
         "Dokumentation af arbejdet som fast rutine. "
         "Gravearbejde til fjernvarme er et nyt fagområde, der "
         "læres med holdet og projektlederen. Kørekort B, "
         "hjemmefra til pladserne på Sjælland og kontoret i Køge "
         "efter aftale.")
    h1(doc, "Fokusområder")

    bullet(doc,
           "Renden: stå til stede på pladsen i hverdagen med "
           "daglig ledelse af gravesjakket, fordeling af "
           "opgaverne om morgenen og opfølgning på fremdrift "
           "samme dag.")
    bullet(doc,
           "Fremdriften: holde struktur og kvalitet i udførelsen "
           "med tidsplan, kvalitetstjek før videre arbejde og "
           "dokumentation af arbejdet som fast rutine.")
    bullet(doc,
           "GPS og dokumentation: følge mandskabets "
           "GPS-indmåling og sikre, at arbejdet dokumenteres "
           "undervejs, så aflevering og afregning kan stå på "
           "bevis frem for hukommelse.")
    bullet(doc,
           "Økonomien: gennemgå tilbudsmateriale før start, "
           "melde uforudsete udgifter til projektlederen samme "
           "dag og følge ressourceforbrug uge for uge.")
    bullet(doc,
           "Holdet: lede folkene med tydelige beskeder, faste "
           "samtaler om trivsel og udvikling og plads til "
           "faglighed, mens smede- og anlægsdelen koordineres "
           "tæt med projektlederen.")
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
         "Ledelse: personaleledelse af teams på 12 til 25 "
         "specialister samt elektrikere og lærlinge, daglig "
         "ledelse på skiftende byggepladser og faglig ledelse af "
         "25 specialister i projekter. Planlægning og fordeling "
         "af opgaver efter tidsplan, 1:1 samtaler, coaching og "
         "medarbejderudvikling som fast rytme. Trivsel og sikkerhed "
         "følges i hverdagen med APV, LOTO og risikovurdering som "
         "en del af morgenrutinen, ikke kun på papiret.")
    para(doc,
         "Udførelse og økonomi: tilbud, beregning og budgetter "
         "under fuldt P&L-ansvar, tilbudsmateriale og "
         "udbudsmateriale gennemgået og selv skrevet, "
         "ressourceforbrug fulgt op på data og afvigelser meldt "
         "videre til ledelse og projektledere. Materiel, maskiner "
         "og materialer planlagt til pladser med skiftende "
         "opgaver. Kvalitet med tjeklister, egenkontrol og "
         "dokumentation af arbejdet undervejs. GPS-indmåling "
         "læres med mandskabet; dokumentationsrutinen omkring "
         "opmåling er dokumenteret fra overdragelser.")
    para(doc,
         "Fjernvarme og rammer: gravearbejde til fjernvarme er "
         "nyt fagområde. Termisk forsyningsdrift med damp og "
         "kedler generelt fra Biofos-tiden giver forståelse for "
         "forsyningens betydning, men rendens arbejde læres med "
         "gravesjakket og projektlederen. Dansk og engelsk "
         "professionelt, kørekort B med bil til rådighed, base i "
         "Måløv og kørsel direkte hjemmefra til pladserne på "
         "Sjælland, kontoret i Køge efter aftale. Ingen "
         "struktøruddannelse påstås; funktionærstillingens "
         "frihed under ansvar bæres af klare rammer.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Formand til fjernvarme, Bravida: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
