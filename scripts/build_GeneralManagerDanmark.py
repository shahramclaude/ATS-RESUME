#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_GeneralManagerDanmark.py
General Manager Danmark (via KAR+CO, anonymous company, workplace
Vestsjaelland, approx. 80 employees). Dansk brev plus CV, one DOCX.
Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #547):
  register : Fra produktion til forretning
  aabning  : G (Spoergsmaalet: hvem ejer sammenhaengen mellem salg,
             planlaegning, produktion og oekonomi?)
  struktur : Ledelse, flow, oekonomi

User confirmations 28.12.2026 (ask_user): full P&L responsibility and
business leadership direct general (the step is organisation size, not
responsibility type); S&OP/SCM stands, no CMO claim; standard location
handling (base Maaloev in CV, Vestsjaelland as workplace, daily presence
as a role condition, no commute/relocation claims); Danish letter + CV.
Educations in the CV only, no level claim (standing rule).
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_GeneralManagerDanmark.docx")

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
    for line in ("General Manager Danmark",
                 "via KAR+CO",
                 "Ansøgning til stillingen som General Manager Danmark"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære Christian Bonde,", space_after=8)

    para(doc,
         "Hvem ejer sammenhængen mellem salg, planlægning, "
         "produktion og økonomi, når alle fire trækker i hver sin "
         "retning? I en produktionsforretning er det spørgsmål det "
         "daglige arbejde: salgsprognoser skal møde "
         "produktionsplaner, kapaciteten skal bære volumen, og "
         "økonomien skal kunne ses i omkostninger og indtjening, "
         "mens driften kører. At samle den sammenhæng i én ledelse, "
         "med fuldt P&L-ansvar og resultater gennem andre, er kernen "
         "i min erfaring fra produktion, supply chain og "
         "virksomhedsledelse.")

    h1(doc, "Ledelsen: retning, mål og plads til lederne")

    para(doc,
         "Det samlede ansvar forretningen kræver, resultater og "
         "organisation i samme hånd, er dokumenteret arbejdsform: "
         "fuldt P&L-ansvar som indehaver og teknisk direktør og "
         "videre i Data Power, tilbud, drift og økonomi fulgt til "
         "dørs. Ledelse gennem andre er metoden: teams på 12 til 25 "
         "specialister, elektrikere og lærlinge ledet med klare mål "
         "og forventninger, og ledere og projektledere udviklet "
         "gennem sparring, coaching og opfølgning, der giver ansvar "
         "og plads til at løse opgaverne.")
    para(doc,
         "Strategiske projekter kræver kontinuitet i overdragelsen: "
         "igangværende forandringer videreføres med samme retning, "
         "mens ledergruppen udvikles i processen. Overdragelse "
         "mellem ledelseslag og eksekvering af beslutninger til "
         "handling er arbejdsformen, dokumenteret fra "
         "porteføljestyring med 37 samtidige projekter i én samlet "
         "plan, hvor retning og prioritering blev holdt samlet ét "
         "sted. Tydelig kommunikation og synlighed i organisationen "
         "skaber opbakning til forandringer, også når tempoet er "
         "højt.")

    h1(doc, "Flowet: produktion, SCM og flaskehalse")

    para(doc,
         "Produktion og SCM er håndværket: S&OP, S&OE og demand "
         "planning som direkte erfaring, supply chain og "
         "lagerstyring fra den praktiske side og sammenhængen "
         "mellem sourcing, produktionsplaner, kapacitet og "
         "salgsprognoser som styringsopgave. Daglige tavlemøder og "
         "flaskehalsanalyser har været rytmen, standardiserede "
         "arbejdsgange har løftet leveringsevnen, og Lean-værktøjer "
         "er anvendt i praksis til at prioritere forbedringer frem "
         "for at behandle alt på én gang.")
    para(doc,
         "Datadrevet styring kommer fra selvbyggede "
         "kapacitetsmodeller i Excel og Python, hvor gennemløb, "
         "flaskehalse og scenarier beregnes, før beslutningerne "
         "træffes. Kapacitetsudnyttelse og produktionskapacitet "
         "følges på driftsdata, flaskehalse identificeres og "
         "prioriteres, så volumen og effektivitet styrkes i den "
         "rækkefølge, tallene viser. De strategiske spor, "
         "kapacitetsudvidelse, teknisk udvikling af produktionen "
         "mod nye produktområder og udnyttelse af AI-teknologi, "
         "spejler samme rækkefølge: måling først, investering "
         "derefter.")

    h1(doc, "Økonomien: controlling, HSE og til dørs")

    para(doc,
         "Økonomistyring og produktionscontrolling er det grundlag, "
         "beslutningerne hviler på: omkostninger og indtjening fulgt "
         "på nøgletal, budgetter og afvigelser gjort synlige, så "
         "prioriteringer kan forsvares i ledergruppen og over for "
         "koncernchefen. Produktionsøkonomien er ikke et regnskab "
         "bagefter, men styring undervejs, hvor kapacitet, flow og "
         "omkostninger ses i samme billede.")
    para(doc,
         "HSE og kvalitet følger samme spor: praktisk erfaring med "
         "ISO 14001 og ISO 45001, ISO 9001-baseret kvalitetsstyring "
         "med PDCA og standardiserede arbejdsgange samt APV, LOTO og "
         "sikkerhedsrundering i driften. Afvigelser følges op til "
         "lukning, standarder efterleves i hverdagen, og etableringen "
         "af en egentlig kvalitetsorganisation understøttes med samme "
         "systematik. EU-reguleringer som CSRD har været del af "
         "arbejdet med klimadata og rapportering, og forretningsmæssig "
         "udnyttelse af nye krav begynder med at kende tallene i egen "
         "drift.")
    para(doc,
         "Rollen kræver daglig tilstedeværelse på arbejdspladsen og "
         "nærhed til medarbejdere og produktion. Det vilkår tages "
         "alvorligt fra base i Måløv, med Vestsjælland som "
         "arbejdsplads. En produktion, der bidrager til den cirkulære "
         "økonomi, med kapitalstærkt ejerskab og korte beslutningsveje, "
         "er en ramme, hvor ledelsesmæssig tyngde og driftsnærhed kan "
         "gøre en konkret forskel. Jeg ser frem til en samtale om "
         "retningen for den danske forretning.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "General Manager-profil med ingeniørbaggrund, fuldt "
         "P&L-ansvar og mere end 20 års produktionsledelse, supply "
         "chain og projekter i industri- og procesvirksomheder. "
         "S&OP, S&OE og demand planning direkte generelt, "
         "datadrevet kapacitetsstyring med selvbyggede modeller i "
         "Excel og Python, flaskehalsanalyser og Lean i praksis. "
         "Personaleledelse gennem lederne med klare mål, ansvar og "
         "plads, resultater gennem andre som arbejdsform. HSE og "
         "kvalitet med ISO 14001, ISO 45001 og ISO 9001-baseret "
         "styring, AI-værktøjer med dokumenteret produktivitetsløft. "
         "Base i Måløv, Vestsjælland som arbejdsområde med daglig "
         "tilstedeværelse på pladsen.")

    h1(doc, "Fokusområder")

    bullet(doc,
           "Ledelse: sætte retning for organisationen, udvikle "
           "ledergruppen og skabe klare mål og forventninger med "
           "personaleledelse gennem lederne og opbakning til "
           "forandringer.")
    bullet(doc,
           "Produktion og flow: forbedre produktionsflow, "
           "produktivitet og kapacitetsudnyttelse med driftsdata og "
           "Lean, identificere flaskehalse og prioritere "
           "forbedringer efter volumen og effektivitet.")
    bullet(doc,
           "S&OP og SCM: sikre sammenhæng mellem sourcing, "
           "produktionsplaner og kapacitet over for salgsprognoser "
           "med S&OP og supply chain som dokumenteret erfaring.")
    bullet(doc,
           "Økonomi: bruge produktionscontrolling og økonomiske "
           "nøgletal til overblik over omkostninger og indtjening og "
           "et solidt beslutningsgrundlag i ledergruppen.")
    bullet(doc,
           "HSE og kvalitet: fastholde fokus på arbejdsmiljø, "
           "sikkerhed og kvalitet med ISO 14001, ISO 45001 og "
           "ISO 9001, understøtte certificering og følge op på "
           "afvigelser til dørs.")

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
         "Ledelse og forretning: fuldt P&L-ansvar som indehaver, "
         "teknisk direktør og CTO med tilbud, drift og økonomi fulgt "
         "til dørs, personaleledelse af teams på 12 til 25 "
         "specialister samt elektrikere og lærlinge i daglig "
         "planlægning og opfølgning. Udvikling af ledere og "
         "projektledere gennem sparring og coaching generelt, "
         "resultater gennem andre som dokumenteret arbejdsform, 37 "
         "samtidige CAPEX-projekter i én samlet plan. Eksekvering af "
         "igangværende strategiske projekter med kontinuitet ved "
         "ledelsesoverdragelse generelt.")
    para(doc,
         "Produktion, SCM og S&OP: S&OP, SCM, S&OE og demand "
         "planning som direkte generel erfaring, supply chain, "
         "lagerstyring og ordreflow fra den praktiske side, sourcing "
         "og produktionsplaner styret mod kapacitet og "
         "salgsprognoser. Datadrevet produktionsledelse med "
         "selvbyggede kapacitetsmodeller i Excel og Python til "
         "gennemløb, flaskehalse og scenarier, daglige tavlemøder, "
         "flaskehalsanalyser og Lean i praksis. Kapacitetsudvidelse "
         "og teknisk udvikling af produktionen begrundes i samme "
         "målinger.")
    para(doc,
         "Økonomi, HSE og regulering: produktionscontrolling med "
         "omkostninger og indtjening på nøgletal, budgetopfølgning "
         "og beslutningsgrundlag for ledelse og koncernledelse "
         "generelt. HSE med ISO 14001 og ISO 45001 i praksis, ISO "
         "9001-baseret kvalitetsstyring med afvigelsesopfølgning, "
         "APV, LOTO og sikkerhedsrundering i driften. AI-værktøjer "
         "med dokumenteret produktivitetsløft på over 40 procent i "
         "ELOHVAC, CSRD og EU-reguleringer med klimadata og "
         "rapportering som praktisk erfaring, dansk og engelsk "
         "professionelt, med base i Måløv og Vestsjælland som "
         "arbejdsområde og daglig tilstedeværelse på pladsen.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "General Manager Danmark: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
