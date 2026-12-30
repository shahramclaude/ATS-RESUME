#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_ELCON_TeamlederGlostrup2027.py
ELCON, teamleder til E-mobility Kundecenter, Glostrup (rekv. 703).
Dansk brev plus CV, one DOCX.
Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #551):
  register : Back office med puls
  aabning  : D (tallet: 25 kolleger, ca. 10 medarbejdere,
             een central indgang)
  struktur : Driften, kunderne, automatiseringen

User confirmations 28.12.2026 (ask_user): reklamationer,
kundeservice across channels and helpdesk-style follow-up direct
general as documented; the customer-centre flow itself (booking,
rebooking, switchboard) is learned with the team and the centre
manager in the role; no call-centre claim. Process automation
direct general with the documented ELOHVAC +40% effect as proof of
method, not as a transfer guarantee. Deputy function built in the
role with the centre manager; no prior deputy claim. Fresh Danish
letter + CV, base Maaloev, Glostrup daily workplace as a condition
with no distance claim. Educations in CV only.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_ELCON_TeamlederGlostrup.docx")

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
    for line in ("Teamleder til E-mobility Kundecenter, Glostrup",
                 "ELCON, Kundecenter Glostrup",
                 "Ansøgning til stillingen som teamleder i E-mobility Kundecenter"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære Martin Lykke,", space_after=8)

    para(doc,
         "25 kolleger, et team på omkring 10 og én central "
         "indgang til ELCON. Hver dag lander henvendelser fra "
         "privat- og erhvervskunder med spørgsmål, bookinger og "
         "reklamationer, og hver sag skal ende et sted med ejer "
         "og frist, mens back office kører videre bag ved. "
         "Struktur, kvalitet og fremdrift i den hverdag er kernen "
         "i min erfaring som leder, og den tager jeg med til "
         "E-mobility Kundecenter.")

    h1(doc, "Driften: ti medarbejdere, én rytme")

    para(doc,
         "Den daglige drift i back office begynder med overblik: "
         "gårsdagens åbne sager, dagens henvendelser og "
         "bemandingen til at tage dem i en hverdag med mange "
         "kontaktflader. Jeg har ledet teams på 12 til 25 "
         "specialister og elektrikere med samme rytme: morgenen "
         "fordelt, opgaver fulgt op samme dag og afvigelser "
         "meldt videre, før de vokser. Helpdesk-lignende "
         "opfølgning på henvendelser og reklamationer har været "
         "en del af driftsarbejdet i systemer som Dalux FM, CMMS "
         "og SAP, og den disciplin tager jeg med til "
         "kundecenteret.")
    para(doc,
         "Teamet på ti medarbejdere følges tæt gennem løbende "
         "dialog og 1:1 samtaler, så nye og erfarne kolleger er "
         "klædt på til opgaverne. Det er samme rytme som på "
         "byggepladser og i projektteams: forventninger sagt "
         "højt, opgaver fordelt efter kompetence og belastning "
         "og opfølgning, før småting bliver til reklamationer. "
         "Udvikling af medarbejdere sker i den rytme, ikke i et "
         "årligt møde ved siden af.")

    h1(doc, "Kunderne: fra henvendelse til lukket sag")

    para(doc,
         "Kundens sag skal kunne følges fra første henvendelse "
         "til lukning. Reklamation, planlægning, koordinering, "
         "booking og ombooking og omstillingen til resten af "
         "organisationen er fire spor, som hver har brug for en "
         "fast vej. Jeg har arbejdet med reklamationer og "
         "garantisager på tværs af stillinger og med kundeservice "
         "på tværs af kanaler, generelt og uden at tilskrive det "
         "en bestemt arbejdsplads. Selve kundecenterflowet hos "
         "jer læres med teamet og kundecenterchefen i rollen.")
    para(doc,
         "Kvalitet og fremdrift måles i begge ender: i "
         "kundedialogen og i de administrative opgaver. Jeg har "
         "fulgt SLA og KPI med løbende rapportering og ved, at "
         "kvalitet i en indgang som denne ikke er venlighed alene, "
         "men svar til tiden og sager, der bliver lukket "
         "ordentligt. Som stedfortræder for den ansvarlige "
         "kundecenterchef holder jeg drift og kundedialog kørende "
         "i tæt samarbejde med kundecenterchefen og den anden "
         "teamleder. Beslutningslinjerne aftales med chefen fra "
         "uge ét, så teamet og kunderne møder én stemme.")

    h1(doc, "Automatiseringen: struktur der holder i travlhed")

    para(doc,
         "Automatisering af arbejdsprocesser er den del af "
         "lederarbejdet, hvor jeg har bygget mest. Gentagne "
         "administrative trin er automatiseret med AI-værktøjer i "
         "drift og tilbud, med KPI-dashboards til opfølgning på "
         "fremdriften. I ELOHVAC gav den måde at arbejde på over "
         "40 % højere produktivitet. Det tal overføres ikke som "
         "løfte til ELCON. Det viser metoden: find det gentagne "
         "trin, automatisér det sikkert, og følg resultatet på "
         "tal.")
    para(doc,
         "Implementering af nye kunder og nye løsninger skal ske, "
         "mens driften kører. Det har jeg ledet fra krav til "
         "overdragelse i kundeimplementeringer, med træning af "
         "brugerne og målt brug bagefter, så indførelsen ikke kun "
         "var et møde. I et kundecenter betyder det samme: nye "
         "flows trænes ind i holdet, adoption måles på tallene, "
         "og arbejdsgange forbedres i små trin frem for i én stor "
         "omlægning.")
    para(doc,
         "Jeg bor i Måløv, og Glostrup er daglig arbejdsplads i "
         "rollen. Hos ELCON er faglighed, ordentlighed og "
         "samarbejde fundamentet, og kundecenteret er den "
         "centrale indgang, hvor fundamentet møder kunden først. "
         "Jeg kommer gerne forbi til en samtale med Martin Lykke "
         "og kundecenterchefen, når det passer jer.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)

def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Teamleder til E-mobility Kundecenter i Glostrup med "
         "mere end 20 års ledelse af teams på 12 til 25 "
         "medarbejdere og drift med mange kontaktflader. Daglig "
         "drift i back office med struktur, bemanding og løbende "
         "opfølgning på henvendelser, reklamationer og "
         "administrative opgaver. Fremdriften i både kundedialog "
         "og administration følges på SLA og KPI. "
         "Arbejdsprocesser automatiseret med AI-værktøjer og fulgt "
         "på dashboards, med dokumenteret produktivitetsløft som "
         "bevis på metoden. 1:1 samtaler som fast rytme for nye "
         "og erfarne medarbejdere. Base i Måløv, Glostrup som "
         "daglig arbejdsplads.")
    h1(doc, "Fokusområder")

    bullet(doc,
           "Driften: skabe overblik i back office med "
           "morgenfordeling af henvendelser og sager, bemanding "
           "efter belastning og opfølgning samme dag.")
    bullet(doc,
           "Kunderne: give hver sag om reklamation, booking, "
           "ombooking og omstilling én fast vej med ejer og frist "
           "fra første henvendelse til lukning.")
    bullet(doc,
           "Kvaliteten: følge kundedialog og administrative "
           "opgaver på SLA og KPI, så fremdrift og kvalitet kan "
           "ses på tal og ikke kun på stemning.")
    bullet(doc,
           "Automatiseringen: automatisere gentagne administrative "
           "trin med AI-værktøjer og følge effekten på dashboards, "
           "så strukturen holder, når nye kunder kommer til.")
    bullet(doc,
           "Holdet og stedfortrædelsen: følge ti medarbejdere tæt "
           "med 1:1 samtaler og udvikling og fungere som "
           "stedfortræder for den ansvarlige kundecenterchef i "
           "tæt samarbejde med den anden teamleder.")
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
         "Ledelse og drift: personaleledelse af teams på 12 til "
         "25 specialister, elektrikere og lærlinge, daglig drift "
         "med bemanding, planlægning og koordinering af opgaver "
         "med mange kontaktflader. Helpdesk-lignende opfølgning "
         "på henvendelser og reklamationer i Dalux FM, CMMS og "
         "SAP som en del af driftsarbejdet. 1:1 samtaler, coaching "
         "og medarbejderudvikling som fast rytme for nye og "
         "erfarne medarbejdere.")
    para(doc,
         "Kunder og kvalitet: kundeservice på tværs af kanaler og "
         "ansvar for reklamationer og garantisager generelt på "
         "tværs af stillinger, uden tilskrivning til bestemt "
         "kundecenter. Kundecenterflowet med booking, ombooking "
         "og omstilling læres med teamet og den ansvarlige "
         "kundecenterchef. Kvalitet og fremdrift fulgt med SLA, "
         "KPI og løbende ledelsesrapportering; dansk og engelsk "
         "professionelt i dialog med kunder og kolleger på tværs "
         "af organisationen.")
    para(doc,
         "Automatisering og implementering: automatisering af "
         "arbejdsprocesser med AI-værktøjer dokumenteret fra drift "
         "og tilbud, med over 40 % produktivitetsløft i ELOHVAC "
         "som bevis på metoden og KPI-dashboards til opfølgning. "
         "Kundeimplementeringer ledet fra krav til overdragelse "
         "med træning og målt adoption. Arbejdsgange forbedret i "
         "små trin med struktur, optimering og løbende opfølgning "
         "som arbejdsform. Base i Måløv og Glostrup som daglig "
         "arbejdsplads i rollen som teamleder i kundecenteret.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Teamleder E-mobility Kundecenter Glostrup, ELCON: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
