#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_TEKNIQ_Direktionsunderstoettelse.py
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

OUT = os.path.join("output", "Shahram_Ajloo_TEKNIQ_Direktionsunderstoettelse.docx")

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
    for line in ("TEKNIQ",
                 "Ledelses- og direktionsunderstøttelse"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære TEKNIQ,", space_after=8)

    para(doc,
         "En direktionsbeslutning bliver sjældent til i selve "
         "mødelokalet. Den bliver til i ugerne før, når spørgsmålene "
         "er stillet skarpt, bidragene er samlet ind, og det står "
         "klart, hvad direktionen faktisk skal tage stilling til. "
         "Netop det arbejde kender jeg fra indersiden: ansvar for "
         "dagsordener og mødeforberedelse, beslutningsoplæg med samme "
         "struktur hver gang og opfølgning bagefter, så ansvar og "
         "frister var klare, når mødet var hævet.")

    h1(doc, "Før mødet: sagen gøres klar til at beslutte")

    para(doc,
         "Rollen begynder før mødet. Fagområderne skal vide, hvem "
         "der bidrager med hvad, og uafklarede spørgsmål skal frem "
         "i lyset, inden sagerne kommer på dagsordenen. "
         "Ledelsesrapportering, beslutningsoplæg, mødeopsummering "
         "og KPI-analyse har været udarbejdet med AI-assisterede "
         "arbejdsgange og samme struktur hver gang, så "
         "beslutningsgrundlaget forelå, når mødet startede. "
         "Tværfaglig koordinering på tværs af faggrænser hører til "
         "samme hverdag: én samlet plan, skriftlige aftaler om, hvad "
         "der går forud, og et arbejde på tværs af teams, "
         "fagligheder og perspektiver, fordi de bedste løsninger "
         "sjældent bor i ét fag.")
    para(doc,
         "Det relevante eksempel fra mit arbejde er investerings- "
         "og porteføljebeslutninger. Bidrag blev samlet fra flere "
         "fagområder, scope, økonomi, tidsplan, antagelser og risici "
         "blev lagt frem samlet, og valgene blev gjort tydelige for "
         "ledelsen, før beslutningen skulle træffes. Hvor et oplæg "
         "hvilede på antagelser, blev antagelserne lagt ved siden "
         "af tallene, så ledelsen selv kunne udfordre et oplæg "
         "konstruktivt og se, hvad en beslutning betød på tværs af "
         "organisationen. Herunder har der været "
         "investeringsbeslutninger i produktporteføljeansvar, hvor "
         "pris, margin og livscyklus skulle vejes mod hinanden, før "
         "der blev lagt en anbefaling på bordet.")

    h1(doc, "Under mødet: valgene gøres tydelige")

    para(doc,
         "Under mødet skal valgene stå skarpt. En kompleks sag "
         "sættes ind i en strategisk sammenhæng, konsekvenserne på "
         "tværs af organisationen lægges frem, og anbefalingen "
         "fremlægges fagligt funderet, så ledelses- og "
         "direktionsmøder kan beslutte på et oplyst grundlag. "
         "Erfaringen omfatter rapportering til og præsentation for "
         "direktion og bestyrelsesniveau samt rådgivning af "
         "direktion og seniorledelse om compliance- og regulatoriske "
         "risici efter tilsyns- og myndighedssager. Dømmekraften i "
         "rummet er praktisk: det, der kan løses direkte, løses "
         "direkte, og når der mangler et perspektiv, ringes der til "
         "kollegaen, der har det, i stedet for at lade mødet gætte "
         "sig frem. Sagen følges til dørs.")

    h1(doc, "Efter mødet: beslutningen følges til dørs")

    para(doc,
         "Efter mødet afgøres det, om beslutningen bliver virkelig. "
         "Opfølgning på beslutninger fra ledelses- og "
         "direktionsmøder betyder, at ansvar og frister er klare, at "
         "direktionens samlede portefølje af eksterne møder, rejser "
         "og øvrige opgaver er forberedt og fulgt op, og at intet "
         "falder ned mellem to møder. Arbejdsgangene gøres enklere, "
         "hvor der er noget at hente: standardiserede arbejdsgange, "
         "digitale tjeklister og automatiseret rapportering er "
         "dokumenteret i mit arbejde, ligesom faglig sparring eller "
         "mentorordninger på tværs af teams og erfaring har været "
         "en del af hverdagen.")
    para(doc,
         "TEKNIQ er drivkraften bag den bæredygtige og digitale "
         "vækst i Danmark, ligefremme, effektive og med ingen over "
         "medlemmerne som pejlemærke, og ambitionen om at sætte en "
         "ny standard for medlemsservice. Den virkelighed kender "
         "jeg fra medlemssiden som elautoriseret maskinmester med "
         "arbejde i installationsbranchen, hvor vi tror på de "
         "faglige uddannelser, fordi det er dem, der får arbejdet "
         "gjort. Fortrolige oplysninger hører til sådan et arbejde "
         "og håndteres med diskretion, også når sagen endnu er "
         "uafklaret, og over for folk, der venter på en beslutning. "
         "Jeg ser frem til en samtale om direktionens processer, "
         "sagerne før mødet og opfølgningen bagefter.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Ledelses- og direktionsunderstøttelse med ejet ansvar for "
         "dagsordener, mødeforberedelse og opfølgning på "
         "beslutninger, så ansvar og frister var klare bagefter. "
         "Beslutningsgrundlaget har været samlet tværfagligt: "
         "ledelsesrapportering, beslutningsoplæg, mødeopsummering "
         "og KPI-analyse med samme struktur hver gang, så "
         "grundlaget forelå, når mødet startede. Komplekse sager er "
         "analyseret og sat ind i en strategisk sammenhæng med "
         "fagligt funderet anbefaling til ledelsen, herunder "
         "investeringsbeslutninger med scope, økonomi, tidsplan, "
         "antagelser og risici lagt frem samlet, også i "
         "produktporteføljeansvar. Præsentation for direktion og "
         "bestyrelsesniveau og rådgivning af direktion og "
         "seniorledelse om compliance- og regulatoriske risici "
         "indgår i baggrunden. Arbejdsgangene gøres enklere med "
         "standardiserede arbejdsgange, digitale tjeklister og "
         "automatiseret rapportering, og fortrolige oplysninger "
         "håndteres med diskretion som en selvfølgelig del af "
         "ledelsesunderstøttelse. Baggrunden fra medlemssiden som "
         "elautoriseret maskinmester i installationsbranchen giver "
         "kendskab til den virkelighed, TEKNIQs medlemmer arbejder "
         "i hver dag.")

    h1(doc, "Fokusområder")

    bullet(doc,
           "Dagsordener og mødeforberedelse: holde styr på "
           "direktionens processer, samle bidrag fra fagområderne og "
           "få uafklarede spørgsmål frem, inden sagerne kommer på "
           "dagsordenen, så mødet kan beslutte.")
    bullet(doc,
           "Analyse og anbefaling: analysere komplekse sager, sætte "
           "dem ind i en strategisk sammenhæng og give ledelsen en "
           "fagligt funderet anbefaling med valgene gjort tydelige.")
    bullet(doc,
           "Opfølgning på beslutninger: følge beslutninger fra "
           "ledelses- og direktionsmøder til dørs, så ansvar og "
           "frister er klare, og direktionens opgaveportefølje med "
           "eksterne møder og rejser er forberedt og fulgt op.")
    bullet(doc,
           "Arbejdsgangene enklere: gøre arbejdsgangene enklere med "
           "standardiserede arbejdsgange, samme struktur i "
           "ledelsesmateriale og digitale tjeklister, hvor noget kan "
           "fungere bedre.")
    bullet(doc,
           "Diskretion og dømmekraft: håndtere fortrolige "
           "oplysninger med diskretion, afgøre hvad der løses "
           "direkte, og ringe til kollegaen, når et perspektiv "
           "mangler.")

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
         "Ledelsesunderstøttelse og beslutningsmateriale: ansvar for "
         "dagsordener og mødeforberedelse med bidrag indhentet fra "
         "fagområderne og uafklarede spørgsmål bragt frem før mødet. "
         "Ledelsesrapportering, beslutningsoplæg, mødeopsummering og "
         "KPI-analyse udarbejdet med samme struktur hver gang, så "
         "beslutningsgrundlaget forelå, når mødet startede. "
         "Beslutningsgrundlag med scope, økonomi, tidsplan, "
         "antagelser og risici præsenteret for ledelse og senior "
         "beslutningstagere, herunder investeringsbeslutninger i "
         "produktporteføljeansvar. Rapportering til og præsentation "
         "for direktion og bestyrelsesniveau.")
    para(doc,
         "Tværfaglig koordinering og opfølgning: bidrag samlet fra "
         "flere fagområder med tværfaglig koordinering som arbejdsform, "
         "herunder koordinering af leverancer på tværs af automation, "
         "HVAC, arkitektur og el som koordinering mellem fagene. "
         "Matrixledelse på tværs af to organisationer med én samlet "
         "plan og skriftlige aftaler om prioritering. Opfølgning på "
         "fremdrift, økonomi, risici og ressourcer i porteføljer, så "
         "ansvar og frister er klare, og beslutninger følges til dørs.")
    para(doc,
         "Processer, fortrolighed og branche: standardiserede "
         "arbejdsgange med markant løft i leveringsevnen, digitale "
         "tjeklister og automatiseret rapportering som fast del af "
         "arbejdet. Fortrolige oplysninger håndteres med diskretion, "
         "med erfaring fra GDPR, privacy og regulatorisk compliance i "
         "samarbejde med juridiske og andre faglige specialister samt "
         "tilsyns- og myndighedssager, hvor direktion og seniorledelse "
         "er rådgivet om risici. Klar til sikkerhedsgodkendelse på "
         "fortroligt niveau. Elautoriseret maskinmester LV/MV/HV med "
         "entreprise- og driftserfaring fra installationsbranchen. "
         "Skriftlig og mundtlig kommunikation på dansk og engelsk, "
         "med base i Måløv.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Ledelses- og direktionsunderstoettelse, TEKNIQ: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
