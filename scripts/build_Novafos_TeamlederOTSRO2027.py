#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Novafos_TeamlederOTSRO2027.py
Novafos, teamleder til OT/SRO, IT & Automation, Birkerod.
Dansk brev plus CV, one DOCX. Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #548, also distinct from #467):
  register : Drift under fornyelse
  aabning  : F (konsekvensen: en styring der staar af om natten,
             konstateret i vandet foer det ses i et statusmoede)
  struktur : Driften, udskiftningen, holdet

User confirmations 28.12.2026 (ask_user): carry-over fra #467 som
generelt bekræftet (PLC alt undtagen kodeskrivning; SRO/SCADA drift,
fejlfinding, opbygning og idriftsaettelse; ledelse af haandvaerkere,
laerlinge, specialister, ingenioerer og en teamleder; Maaloev til
Birkerod dagligt i bil); OT direkte generelt med IT som samarbejde
(enterprise-IT ikke specialpaastand, NIS2 som ramme); frisk dansk
brev + CV til genopslaget (frist 03.01.2027). Uddannelser kun i CV'et,
ingen niveau-påstand (stående regel).
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Novafos_TeamlederOTSRO.docx")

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
    for line in ("Teamleder til OT/SRO",
                 "Novafos, IT & Automation, Birkerød",
                 "Ansøgning til stillingen som teamleder til OT/SRO"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære Thomas Zacho,", space_after=8)

    para(doc,
         "Når en styring står af på et renseanlæg om natten, "
         "mærkes det ikke først i et statusmøde. Det mærkes i "
         "vandet og hos vagthavende, der skal have anlægget i "
         "gang igen. Derfor er drift og fornyelse samme opgave "
         "hos jer. PLC'er og eltavler skal skiftes, mens 16 "
         "vandværker, 18 renseanlæg og over 1300 pumpestationer "
         "fortsætter med at levere drikkevand og rense spildevand. "
         "Rollen binder mennesker, teknologi og samarbejde sammen "
         "i den hverdag, og det er kernen i min erfaring med "
         "OT/SRO, automation og ledelse af specialister.")

    h1(doc, "Driften: udskiftning uden driftsstop")

    para(doc,
         "Rollen kræver en god teknisk forståelse af teamets "
         "arbejde. Man behøver ikke være den største specialist "
         "i rummet for at lede det, men man skal kunne stille de "
         "rigtige spørgsmål og understøtte gode beslutninger. "
         "SRO og SCADA har jeg arbejdet med fra drift og "
         "fejlfinding til opbygning og idriftsættelse. PLC hører "
         "med i samme erfaring i alt undtagen kodeskrivning: valg "
         "af styring, projektering, drift og fejlfinding. "
         "Eltavler har jeg haft det faglige ansvar for at "
         "projektere, sammen med forsyning og distribution til "
         "de anlæg, tavlerne betjener.")
    para(doc,
         "Ved Biofos kørte driften døgnet rundt med pumper, "
         "SCADA og tavler som en del af hverdagen, med "
         "forebyggende vedligehold og akut fejlfinding mellem "
         "skiftene. Kvalitetssikring af opgaver, processer og "
         "anlæg betyder i praksis, at dokumentation skrives, mens "
         "arbejdet foregår, og at afvigelser følges til lukning. "
         "LOTO og risikovurdering sidder i rutinen i stedet for i "
         "en mappe, og arbejdspladsvurderingerne følges op på "
         "samme måde. Skalaen hos Novafos er større end ved "
         "Biofos, så kendskabet til de mange anlæg opbygges "
         "gennem teamet i den første tid.")

    h1(doc, "Udskiftningen: selv eller ude")

    para(doc,
         "Udskiftningen af PLC'er og eltavler er i gang, og hver "
         "opgave skal vurderes: løses den af teamet her i huset, "
         "eller går den til en underleverandør? Kapacitet og "
         "risiko afgør det. Leverandører styres fra den tekniske "
         "side. Indkøb og udbud er en del af det arbejde, og "
         "kontrakter forhandles om omfang og pris, før opgaven "
         "sættes i gang. Leverandørernes design og dokumentation "
         "gennemgås, og serviceaftaler følges op på responstid og "
         "kvalitet. På den måde bliver selv eller ude en "
         "beslutning, der kan forklares, også når en leverandør "
         "skal udfordres.")
    para(doc,
         "Jeres arbejde med IT/OT og fremtidssikret teknologi "
         "foregår i en forsyning, der er omfattet af NIS2. "
         "Synlighed i OT-miljøet er en forudsætning for stabil "
         "drift. Min erfaring på OT-siden dækker SCADA og SRO, "
         "OT-segmentering, fiber og feltnet samt praktisk arbejde "
         "med PSIS og IT/OT. Enterprise-IT på specialniveau er "
         "ikke min baggrund, og det siger jeg åbent. Grænserne "
         "til EL, IT og Digitalisering er en samarbejdsflade, jeg "
         "kender fra projekter, hvor automation, el og drift "
         "skulle mødes i samme løsning.")

    h1(doc, "Holdet: otte specialister, fast rytme")

    para(doc,
         "Teamet består af otte medarbejdere med høj faglighed "
         "inden for OT/SRO og automation. Jeg følger ugentligt "
         "op på trivsel og faglige udfordringer, og jeg giver "
         "konstruktiv feedback i den rytme. Jeg har ledet "
         "håndværkere, lærlinge, specialister, ingeniører og en "
         "teamleder, med teams på op til 25 personer og "
         "elektrikere på skiftende pladser. Medarbejderne får "
         "ansvar og plads til at bringe deres faglighed i spil. "
         "Min del af arbejdet er at skabe retning og gode rammer "
         "for holdet og følge op, uden at tage opgaven fra dem.")
    para(doc,
         "Udvikling af den enkelte og af teamet som helhed "
         "hører til i samme rytme. Her er der en uformel "
         "omgangstone og stor frihed under ansvar, og det "
         "passer til måden, jeg leder på. Samarbejdet med de "
         "øvrige teams i IT & Automation og med drift og "
         "projekter uden for afdelingen kræver fælles "
         "prioriteringer. Dem tager jeg ind i ledergruppens "
         "arbejde fra uge ét.")
    para(doc,
         "Jeg bor i Måløv og har kørekort B med bil til "
         "rådighed. Måløv til Birkerød er omkring 20 kilometer, "
         "som jeg kører dagligt, og Ballerup Kommune er en af "
         "jeres ni ejerkommuner. I er hverdagsmestre i at "
         "håndtere vand, og rollen giver plads til både faglig "
         "fordybelse og et liv uden for arbejdet. Jeg kommer "
         "gerne forbi til en samtale, når det passer jer.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)

def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Teamleder til OT/SRO med maskinmesterbaggrund, "
         "elautorisation og mere end 20 års ledelse af teknikere, "
         "specialister og ingeniører. SRO og SCADA fra daglig "
         "drift til opbygning og idriftsættelse, med fejlfinding "
         "undervejs. PLC i alt undtagen kodeskrivning, eltavler "
         "projekteret med fagligt ansvar og egenkontrol. Fast "
         "ugentlig opfølgning på trivsel og faglige udfordringer, "
         "personaleledelse med tydelige forventninger, hvor "
         "medarbejderne får ansvar og plads til deres faglighed. "
         "Forsyningsdrift fra Biofos med døgndrift, LOTO og "
         "risikovurdering i rutinen. Kørekort B med bil, daglig "
         "kørsel fra Måløv til Birkerød.")
    h1(doc, "Fokusområder")

    bullet(doc,
           "Driften: holde SRO og SCADA stabile på vandværker, "
           "renseanlæg og pumpestationer med kvalitetssikring af "
           "opgaver, processer og anlæg og dokumentation, der "
           "skrives undervejs.")
    bullet(doc,
           "Udskiftningen: lede udskiftningen af PLC'er og "
           "eltavler i trin, så drift og fornyelse kan køre "
           "samtidig, med valg af styring, projektering, "
           "idriftsættelse og fejlfinding i teamet.")
    bullet(doc,
           "Selv eller ude: vurdere hver opgave mod kapacitet og "
           "risiko, koordinere leverandører og underleverandører "
           "og følge serviceaftaler op på responstid og kvalitet.")
    bullet(doc,
           "Holdet: ugeopfølgning på trivsel og faglige "
           "udfordringer, konstruktiv feedback og "
           "medarbejderudvikling, hvor folkene får ansvar og "
           "plads til deres faglighed.")
    bullet(doc,
           "Grænsefladerne: prioritere sammen med EL, IT, "
           "Digitalisering og SRO i IT & Automation, arbejde "
           "struktureret med processer og beskrivelser og "
           "understøtte IT/OT med OT-segmentering og feltnet.")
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
         "specialister samt elektrikere og lærlinge i daglig "
         "planlægning og opfølgning, ledelse af håndværkere, "
         "lærlinge, specialister, ingeniører og en teamleder "
         "generelt. Ugentlig opfølgning på den enkelte med 1:1 "
         "samtaler, coaching og konstruktiv feedback som fast "
         "rytme. Situational Leadership, OKR og klare mål og "
         "forventninger bruges til at give medarbejderne ansvar "
         "og plads, og medarbejderudvikling sker i den samme "
         "rytme, ikke ved siden af.")
    para(doc,
         "OT/SRO og anlæg: opbygning og idriftsættelse af SRO og "
         "SCADA hører til erfaringen, ved siden af drift og "
         "fejlfinding. PLC med valg, projektering, drift og "
         "fejlfinding, uden at jeg programmerer. Eltavler med "
         "fagligt projekteringsansvar, egenkontrol og "
         "dokumentation. OT-segmentering, fiber og feltnet, "
         "praktisk PSIS og IT/OT. Enterprise-IT skrives som "
         "samarbejdsflade, ikke som specialpåstand. "
         "Forsyningsdrift med drikkevand og spildevand ved "
         "Biofos/Lynetten, renseanlæg og pumpestationer "
         "generelt, døgndrift med LOTO og risikovurdering.")
    para(doc,
         "Leverandører, kvalitet og rammer: leverandørstyring "
         "fra teknisk side med indkøb, udbud og "
         "kontraktforhandling og serviceaftaler fulgt op på "
         "responstid og kvalitet. Kvalitetssikring med ISO "
         "9001-baseret styring, afvigelsesopfølgning til lukning "
         "og nul kritiske afvigelser ved overdragelser i "
         "regulerede projekter. NIS2 og synlighed i OT-miljøet "
         "er rammen for arbejdet med kritisk infrastruktur. "
         "Dansk og engelsk professionelt, kørekort B med bil "
         "til rådighed, base i Måløv og daglig tilstedeværelse "
         "i Birkerød.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Teamleder til OT/SRO, Novafos: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
