# -*- coding: utf-8 -*-
"""MT Højgaard Holding A/S — ESG Controller, klimadata (12-måneders barselsvikariat).

Dansk opslag -> dansk dokument. ÉN .docx med brev først, hårdt sideskift,
derefter CV. Én kolonne, ingen tabeller, ingen sidehoved/-fod. Rigtige
overskriftsstile (Heading 1/2) og rigtige punkttegnslister (List Bullet).

Stil: register "Aflæsningen", åbning AD (datoer i deres egen historie),
struktur "Dokumentrækken" (ét dokument pr. afsnit) — 3/3 vs #493, ulogget.

Fakta fra master/MASTER_RESUME_SHAHRAM_AJLOO.md, profil.md og
brugerbekræftelser21.12.2026: CSRD/GHG-protokol/scope1-3 i praksis UDEN
arbejdsgiver/periode, Excel/PowerPoint dagligt avanceret, opstart1.3.2027 og
12-måneders vikariat accepteret. Ingen tal opfindes; forskrifter holdes
adskilt fra dokumenterede resultater. Ingen em/en-streger som tegnsætning.
"""
import os

from docx import Document
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output",
                   "Shahram_Ajloo_MTHoejgaard_ESGController.docx")

NAME = "Shahram Ajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv"
CONTACT_CV = "+45 93 99 95 14 · ajlooshahram@gmail.com · Måløv · linkedin.com/in/shahramajloo"
DATE = "21. december 2026"

INK = RGBColor(0x1A, 0x1A, 0x1A)
GREY = RGBColor(0x44, 0x44, 0x44)


def _widow(p):
    pPr = p._p.get_or_add_pPr()
    el = OxmlElement("w:widowControl")
    pPr.append(el)


def _keep_next(p):
    pPr = p._p.get_or_add_pPr()
    el = OxmlElement("w:keepNext")
    pPr.append(el)


def setup(doc):
    for sec in doc.sections:
        sec.top_margin = Cm(2)
        sec.bottom_margin = Cm(2)
        sec.left_margin = Cm(2)
        sec.right_margin = Cm(2)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = INK
    rpr = normal.element.get_or_add_rPr()
    rf = rpr.get_or_add_rFonts()
    rf.set(qn("w:eastAsia"), "Calibri")
    pf = normal.paragraph_format
    pf.line_spacing = 1.15
    pf.space_after = Pt(6)
    pf.space_before = Pt(0)

    for hname in ("Heading 1", "Heading 2"):
        h = doc.styles[hname]
        h.font.name = "Calibri"
        h.font.size = Pt(12)
        h.font.bold = True
        h.font.color.rgb = INK
        h.paragraph_format.space_before = Pt(12 if hname == "Heading 1" else 9)
        h.paragraph_format.space_after = Pt(4)
        h.paragraph_format.line_spacing = 1.15

    lb = doc.styles["List Bullet"]
    lb.font.name = "Calibri"
    lb.font.size = Pt(10.5)
    lb.font.color.rgb = INK
    lb.paragraph_format.line_spacing = 1.15
    lb.paragraph_format.space_after = Pt(3)


def para(doc, text, after=6, before=0, size=None, bold=False, color=None,
         align=None):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    if size:
        run.font.size = Pt(size)
    if color is not None:
        run.font.color.rgb = color
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.space_before = Pt(before)
    _widow(p)
    if align is not None:
        p.alignment = align
    return p


def h1(doc, text):
    p = doc.add_heading(text, level=1)
    _keep_next(p)
    _widow(p)
    return p


def h2(doc, text):
    p = doc.add_heading(text, level=2)
    _keep_next(p)
    _widow(p)
    return p


def bullet(doc, text):
    p = doc.add_paragraph(text, style="List Bullet")
    _widow(p)
    return p


def name_block(doc, contact=CONTACT):
    p = doc.add_paragraph()
    r = p.add_run(NAME)
    r.bold = True
    r.font.size = Pt(17)
    r.font.color.rgb = INK
    p.paragraph_format.space_after = Pt(2)
    _widow(p)
    para(doc, contact, after=10, size=10, color=GREY)


def job(doc, company, meta):
    p = doc.add_paragraph()
    r1 = p.add_run(company)
    r1.bold = True
    r1.font.size = Pt(10.5)
    r2 = p.add_run(" · " + meta)
    r2.font.size = Pt(10.5)
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    _keep_next(p)
    _widow(p)
    return p


def build(path):
    doc = Document()
    setup(doc)

    # ---------------------------------------------------------- BREV
    name_block(doc)
    para(doc, DATE, after=10, color=GREY)
    para(doc, "MT Højgaard Holding A/S", after=0)
    para(doc, "Koncernøkonomi · ESG Rapportering & Controlling", after=0)
    para(doc, "Knud Højgaards Vej 7", after=0)
    para(doc, "2860 Søborg", after=0)
    para(doc, "Att.: Julie Mindrup", after=10)
    para(doc, "Kære Julie Mindrup,", after=8)

    # Åbning AD: datoer i deres egen historie
    para(doc,
         "I 2023 gennemførte I den dobbelte væsentlighedsanalyse. I 2024 kom "
         "den første CSRD-rapport. De to datoer stiller det spørgsmål, som "
         "stillingen lever af: kan hvert tal i den næste rapportering følges "
         "tilbage til sit målepunkt og holde gennem både sparring og "
         "revision? Jeg har arbejdet med CSRD-rapportering, GHG-protokollen "
         "og scope1,2 og3 i praksis, og jeg søger rollen, fordi det arbejde "
         "er jeg vant til at sidde med fra ende til anden.")
    para(doc,
         "ESG-data er et vigtigt grundlag for koncernens strategiske "
         "beslutninger, som I selv skriver det. I arbejder derfor løbende "
         "med kvaliteten, pålideligheden og anvendeligheden af vores data, "
         "og det gør datakvaliteten til en forretningssag: hvert tal skal "
         "kunne forklares på to minutter hos det forretningsområde, der "
         "leverer det, og forsvares over for revisor bagefter. "
         "Stillingsopslaget kalder rollen en, der kombinerer analyse, "
         "formidling og udvikling af processer, og jeg vil tage ansvaret "
         "for klimaregnskabet den vej. Brevet her følger de seks "
         "dokumenter, jobbet består af.")

    h2(doc, "Klimaregnskabet: scope1,2 og3")
    para(doc,
         "Et klimaregnskab vedligeholdes ikke én gang om året. Det holdes i "
         "live måned for måned. Scope1 og scope2 handler om forbrug, der "
         "bliver målt, hvor det sker, og ændringer, der bliver fanget i "
         "samme måned, de sker. Hos jer er den tunge del scope3: 417.091 "
         "ton i 2025, og 91,7 procent af den ligger i én kategori, indkøbte "
         "varer og ydelser. Jeg har arbejdet med scope1,2 og3 i praksis, og "
         "jeg ville bygge videreudviklingen på en fast datavej med kilde, "
         "ejer, frekvens og dokumentation ved siden af hvert tal.")

    h2(doc, "Datagrundlaget: indsamling, validering og faktorer")
    para(doc,
         "Validering er det arbejde, ingen lægger mærke til, før revisor "
         "gør. Min metode er kedelig, og den virker: hvert målepunkt får en "
         "ejer, en frekvens og en kilde dokumenteret lige ved siden af "
         "tallet. To tal, der ikke passer sammen, bliver behandlet som en "
         "hændelse med forklaring, ikke som en afrunding. Emissionsfaktorer "
         "hører til samme kæde, for GHG-protokollen kræver, at faktor, kilde "
         "og årstal følger med tallet. Den disciplin har jeg fra det "
         "praktiske scope-arbejde.")

    h2(doc, "Kontrolarket: interne kontroller")
    para(doc,
         "Udvikling, implementering og dokumentation af interne kontroller er "
         "et håndværk, jeg har brugt i en anden dragt: GDPR og regulatorisk "
         "compliance med opfølgning på eksisterende governance-rammer, "
         "ISO 9001-audits jeg har gennemført og været igennem, og "
         "kvalitetssikring, hvor dokumentationen er en del af arbejdet og "
         "ikke en fil til sidst. I har skrevet det ind i kulturen: Hvis du "
         "ser noget, der ikke fungerer, så ejer du det. Det er også min "
         "definition på en god kontrol: den gør nogen ansvarlig, før nogen "
         "spørger.")

    h2(doc, "Manualen: KPI'er og rapporteringspraksis")
    para(doc,
         "KPI'er og rapporteringspraksis er det sprog, teamet taler sammen "
         "om. Samme måltal med to definitioner er to måltal, og den fejl "
         "koster en ny gennemgang og en forklaring, ingen bad om. Jeg ville "
         "skrive definitionerne ned med én kilde pr. tal og et opslag, enhver "
         "kan svare på: hvor kommer tallet fra, hvornår blev det sidst "
         "justeret, hvem ejer det. Modellerne bag bygger jeg selv i Python "
         "og Power BI, og Excel er mit daglige værktøj på avanceret niveau.")

    h2(doc, "Revisionsmappen: dokumentation før revisor spørger")
    para(doc,
         "Revisionsprocessen handler om, at dokumentationen findes, længe "
         "før revisor spørger. Den disciplin kender jeg fra audits i "
         "kvalitetsstyring, hvor jeg har siddet på begge sider af bordet, og "
         "fra CSRD-arbejdet, hvor data skal kunne følges fra kilde til "
         "rapport. Jeg ville holde mappen ajour løbende med version, kilde, "
         "godkendelse og forklaring ved hvert tal, så revisionen bliver en "
         "gennemgang og ikke en jagt.")

    h2(doc, "Sparringsprotokollen: forretningsområderne")
    para(doc,
         "Sparring med forretningsområderne er der, data bliver brugt eller "
         "glemt. Rollen giver en bred kontaktflade til interne og eksterne "
         "interessenter, herunder leverandører og revisorer. I står i et "
         "dedikeret team, der arbejder på tværs af koncernens "
         "forretningsområder, med høj faglighed, videndeling og "
         "tværgående samarbejde som hverdagen. Jeg er vant til at oversætte "
         "mellem fagligheder: 25 specialister på tværs af engineering, "
         "indkøb og anlæg i Novo Nordisk, månedsrapportering til ledelse og "
         "bygherre, og møder hvor hver faglighed møder op med sit tal. Min "
         "tilgang er fast: én dagsorden, beslutninger skrevet ned bagefter, "
         "og en prioriteringsliste, der går videre til koncernøkonomi.")
    para(doc,
         "I har projekterne øverst og én økonomisk kasse pr. projekt, så "
         "koncernen i praksis arbejder som én samlet virksomhed uden "
         "siloer. Den struktur er den rigtige for et datafællesskab, hvor "
         "alle bruger samme tal. Optimeringen ligger i rytmen. Jeg "
         "gennemgår rapporteringsprocessen løbende og tager de trin væk, "
         "der ikke ændrer på et eneste tal, i stedet for at bygge oven på "
         "trin, alle er vant til at springe over.",
         after=8)

    para(doc,
         "Jeg kan starte 1. marts 2027. Et tolv-måneders barselsvikariat er "
         "præcis den horisont, hvor et datagrundlag kan nå at blive både "
         "rutine og forbedret: de første måneder lægges datavejen og "
         "kontrolarkene fast, de næste kører rapporteringsprocessen af sig "
         "selv, og den sidste måned overleveres det hele skriftligt. I "
         "tilbyder et selvstændigt ansvarsområde i en ambitiøs koncern med "
         "et godt kollegialt fællesskab og løbende faglig sparring, og I "
         "formulerer kravet sådan: du tager ejerskab for dine opgaver. "
         "Samarbejde, fællesskab og ordentlighed er jeres kerneværdier, og "
         "det er også den måde, jeg får tal til at holde på: de skal kunne "
         "forklares, før de kan bruges.", after=10)

    hilsen = para(doc, "Med venlig hilsen", after=0, before=6)
    _keep_next(hilsen)
    para(doc, NAME, after=10, bold=True)

    # --------------------------------------------------- SIDESKIFT + CV
    brk = doc.add_paragraph()
    brk.add_run().add_break(WD_BREAK.PAGE)

    name_block(doc, contact=CONTACT_CV)
    h1(doc, "Profil")
    para(doc,
         "Jeg arbejder med data, der skal kunne forsvares gennem sparring og "
         "revision. CSRD-rapportering, GHG-protokollen og scope1,2 og3 har "
         "jeg arbejdet med i praksis, og jeg bygger selv de modeller, tallene "
         "bliver til, i Python og Power BI, med Excel som dagligt værktøj på "
         "avanceret niveau. Jeg motiveres af databaseret arbejde, analyse, "
         "formidling og udvikling af processer. Ved siden af data "
         "står den tekniske baggrund: ISO 14001 og ISO 9001 i praksis, "
         "compliance med opfølgning på governance-rammer, over 20 års samlet "
         "anlægs-, teknik- og projektledelse samt ledelse af hold fra 8 til "
         "25 mand. Jeg er vant til at sidde, hvor tallene bliver til "
         "beslutninger: månedsrapportering til ledelse, dashboards til "
         "driften og dokumentation, der kan overleve et audit.")

    h1(doc, "Opgaver og løsninger")
    bullet(doc,
           "Vedligeholdelse og videreudvikling af koncernens "
           "klimaregnskab (scope 1, 2 og 3). Arbejdsgangen er min fra "
           "CSRD- og GHG-praksis: "
           "målepunkter med ejer, frekvens og kilde, ændringer fanget i samme "
           "måned, og scope3 behandlet som den prioritet, det er, når 91,7 "
           "procent ligger i indkøbte varer og ydelser.")
    bullet(doc,
           "Indsamling, behandling, validering og kvalitetssikring af "
           "klimadata. To tal, der ikke passer sammen, er en hændelse med "
           "forklaring, ikke en afrunding. Hvert tal har én kilde, der "
           "dokumenteres lige ved siden af, og afvigelser mellem målinger "
           "bliver fulgt op, før rapporten lukkes.")
    bullet(doc,
           "Opdatering og kvalitetssikring af emissionsfaktorer og "
           "datagrundlag. GHG-protokollen kræver, at faktor, kilde og årstal "
           "følger med tallet; den kæde dokumenteres i samme versionstyring "
           "som resten af datagrundlaget.")
    bullet(doc,
           "Analyse og rapportering af klimadata på koncernniveau. Power BI "
           "og Python til de modeller, der skal bygges om ofte, SAP til "
           "økonomi, aktiv og omkostning fra Novo Nordisk, og "
           "månedsrapportering til ledelse som fast rytme. Tallene leveres "
           "med forklaring på hver afvigelse.")
    bullet(doc,
           "Bidrag til udvikling af KPI'er, ESG-regnskabspraksis og "
           "rapporteringsmanualer. Samme måltal med to definitioner er to "
           "måltal, så definitionerne skrives ned med én kilde pr. tal. Jeg "
           "har bygget KPI-dashboards i praksis, og manualformen er kendt fra "
           "kvalitetsstyring, hvor procedurer skal kunne bruges af den, der "
           "ikke skrev dem.")
    bullet(doc,
           "Udvikling, implementering og dokumentation af interne kontroller. "
           "Erfaringen kommer fra GDPR og regulatorisk compliance med "
           "opfølgning på governance-rammer samt ISO 9001-audits, jeg har "
           "gennemført og været igennem. En kontrol beskriver, hvem der gør "
           "hvad, hvornår, og hvad beviset er, og den skrives, så den kan "
           "bruges i hverdagen.")
    bullet(doc,
           "Optimering af rapporteringsprocesser hører til hverdagen og "
           "ikke til årsafslutningen. Lean-værktøjer brugt i praksis, ikke "
           "på et certifikat: PDCA, DMAIC, Standard Work og tavlemøder, plus "
           "AI-automatisering af rapportering og tjeklister med dokumenteret "
           "produktivitetsløft over 40 procent i ELOHVAC. Jeg tager de trin "
           "ud, der ikke ændrer på et eneste tal.")
    bullet(doc,
           "Sparring med forretningsområderne om data og "
           "optimeringsmuligheder. Erfaringen er tværfaglig ledelse af 25 "
           "specialister på tværs af engineering, indkøb og anlæg i Novo "
           "Nordisk, månedsrapportering til ledelse og bygherre, og "
           "formandskab for styregrupper. Oversættelsen går begge veje: data "
           "ned til fagligheden, og fagligheden op til koncernniveauet.")
    bullet(doc,
           "Deltagelse i revisionsprocessen med ansvar for dokumentation af "
           "klimadata. Jeg har siddet på begge sider af bordet i audits, og "
           "CSRD-arbejdet har lært mig, at revisionen begynder ved kilden. "
           "Mappen holdes ajour løbende med version, kilde og godkendelse "
           "ved hvert tal.")
    bullet(doc,
           "Erfaring med klimaregnskab og ESG-rapportering (scope 1, 2 og 3). "
           "Kendskab til GHG-protokollen og relevante "
           "rapporteringskrav, herunder CSRD. Det er det arbejde, jeg søger "
           "rollen for at "
           "fortsætte i, og jeg har ikke brug for en introduktion til "
           "rammen.")
    bullet(doc,
           "Stærke analytiske kompetencer og erfaring med håndtering af "
           "større datamængder. Python, Power BI, SQL og Excel i daglig brug; "
           "Monte Carlo-simulering og kvantitativ risikomodellering i "
           "værktøjskassen; og et datagrundlag på 417.091 ton scope3, der "
           "bliver prioriteret efter, hvor meget af det der faktisk kan "
           "flyttes.")
    bullet(doc,
           "Struktureret i metoden, proaktiv i opfølgningen og med "
           "kvalitetsbevidsthed i det, jeg leverer. Beviserne er kedelige "
           "og de virker: dokumentation som en del af arbejdet, "
           "månedsrapportering der møder sin deadline, audits hvor "
           "forberedelsen lå uger før, og målepunkter der bliver målt, hvor "
           "de sker.")
    bullet(doc,
           "Godt kendskab til Office-pakken, særligt Excel og PowerPoint. "
           "Det er dagligt værktøj på avanceret niveau: Excel til "
           "datagrundlaget og "
           "afstemningen, PowerPoint "
           "til de præsentationer, der skal forklare et tal for en, der ikke "
           "arbejder med det til hverdag.")
    bullet(doc,
           "En relevant videregående uddannelse. Maskinmester (EQF6) og "
           "ingeniør (EQF6), med teknologiledelse og maskinteknik som "
           "baggrund for både regnskab og anlæg. Analyse, formidling og "
           "procesudvikling er de tre dele af rollen, jeg har arbejdet med "
           "samtidig i hele min karriere.")
    bullet(doc,
           "Analytisk og selvstændig profil, der tager ejerskab og arbejder "
           "struktureret og kvalitetsbevidst. Jeg starter "
           "med at lægge datavejen og kontrolarkene fast, sparrer med "
           "forretningsområderne i faste rytmer, og overleverer det, jeg har "
           "bygget, skriftligt til den, der kommer efter.")

    h1(doc, "Erfaring")
    job(doc, "Data Power Consultant ApS",
        "København · CTO for AI-afdelingen og elautoriseret maskinmester, "
        "ansvarlig for el-teknik og ventilation · 2024 – nu (sideløbende med "
        "ELOHVAC)")
    bullet(doc,
           "Ansvarlig for AI- og AI coding-afdelingen med 4-10 personer og for "
           "hele den el-tekniske pakke fra ELOHVAC: entreprise med fuldt "
           "P&L-ansvar, personaleledelse af 5 elektrikere og 3 lærlinge samt "
           "akkord og opmåling.")
    bullet(doc,
           "Implementering af tekniske og industrielle applikationer for "
           "kunder: kravafdækning, arkitektur, datamodel, integration mod "
           "kundens systemer og idriftsættelse, afsluttet med dokumentation "
           "og overdragelse, så kundens egen drift kunne overtage.")
    bullet(doc,
           "Kundeløsninger med LLM-API'er og AI-agenter fra proceskortlægning "
           "til produktionssat løsning, med måling på, om løsningen blev "
           "brugt i kundens hverdag.")
    bullet(doc,
           "AI-assisteret softwareudvikling som fast del af afdelingens "
           "udviklingsproces: kodegenerering, review og test med fælles "
           "standarder for, hvornår AI-output accepteres.")
    bullet(doc,
           "AI som værktøj i ledelsesarbejdet: rapportering, "
           "beslutningsoplæg og KPI-analyse med samme struktur hver gang, så "
           "beslutningsgrundlaget lå klar, når mødet startede.")
    bullet(doc,
           "Matrixledelse med én samlet plan og skriftlige aftaler for to "
           "sideløbende organisationer; ELOHVAC kørte uafbrudt gennem hele "
           "perioden.")

    job(doc, "ELOHVAC ApS",
        "København · Ejer, teknisk direktør og elautoriseret maskinmester · "
        "maj 2023 – nov. 2026 (virksomheden lukket)")
    bullet(doc,
           "Entreprise- og projektstyring med tilbud og beregning, "
           "planlægning, materialestyring, underentreprenører, KS og "
           "afleveringsdokumentation med fuldt P&L-ansvar.")
    bullet(doc,
           "Akkord og opmåling: akkordbreve, opmåling af udført arbejde, "
           "tildeling af akkord til sjak, regulering af mer- og "
           "mindrearbejde og opgørelse sammen med den, der udførte "
           "arbejdet.")
    bullet(doc,
           "Personaleledelse af 5 elektrikere og 3 lærlinge med daglig "
           "planlægning, 1:1 og MUS, arbejdsmiljøopfølgning og "
           "situationsbestemt ledelse på skiftende byggepladser.")
    bullet(doc,
           "AI-værktøjer i Python og Claude API til tilbudsberegning, "
           "tidsplaner, KS-tjeklister og KPI-dashboards: dokumenteret "
           "produktivitetsløft over 40 procent.")
    bullet(doc,
           "Sikkerhed og kvalitet med LOTO, APV og risikovurdering ved "
           "pladsopstart; nul kritiske afvigelser i serviceaftalerne.")

    job(doc, "Novo Nordisk A/S",
        "Kalundborg og Bagsværd · Senior idriftsættelsesingeniør og "
        "projektleder, elsystem · nov. 2022 – jul. 2024")
    bullet(doc,
           "37 samtidige anlægs- og CAPEX-projekter af 2 til 10 mio. kr. pr. "
           "styk: fremdrift, økonomi, risici og ressourcer sammen med "
           "engineering, indkøb og anlæg.")
    bullet(doc,
           "Tværfaglig ledelse af 25 specialister; FAT/SAT og IQ/OQ/PQ under "
           "GMP/FDA/EMA uden kritiske afvigelser ved aflevering.")
    bullet(doc,
           "40 procent lavere energiomkostninger via PDCA-program, SAP ERP "
           "til økonomi, aktiv og omkostning og månedsrapportering til "
           "ledelse og bygherre.")
    bullet(doc,
           "El-tekniske anlæg med tavler og styring, UPS, ABA/ABV og PDS; "
           "fejlfinding med A3, 5xHvorfor og Ishikawa.")

    job(doc, "Ventek-Air",
        "København · Projekt- og værkstedsleder · jan. 2022 – nov. 2022")
    bullet(doc,
           "11 samtidige anlægsprojekter af 2 til 10 mio. kr. fra "
           "specifikation til formel aflevering med daglig ledelse af et "
           "14-mands team og styring af kapacitet og fremdrift.")
    bullet(doc,
           "Ledelse af 14 mand i ventilationsprojekter med IT-systemer til "
           "opgavestyring og fakturering i hverdagen.")
    bullet(doc,
           "Udbud og tilbud, underentreprenører, aftalegrundlag, "
           "sikkerhedsdokumentation og afleveringspakker; daglige "
           "tavlemøder og flaskehalsanalyser.")

    job(doc, "Biofos (Lynetten)",
        "København · Vedligeholdelses- og driftsleder · aug. 2017 – jan. "
        "2022")
    bullet(doc,
           "Kritisk el- og mekanisk drift 24/7 med pumper, HVAC, "
           "højspændingstavler og SCADA: oppetid, forebyggende vedligehold "
           "og akut fejlfinding.")
    bullet(doc,
           "5S, Standard Work og PDCA på værksted og lager med "
           "reservedelsflow og lagerstyring.")
    bullet(doc,
           "Skifteholdsdrift med sikkerhedsdisciplin: LOTO, risikovurdering, "
           "APV og nærved-hændelser.")

    job(doc, "ARJ Engineering",
        "Teheran · Elektromekaniker og produktionsteamleder · dec. 2003 – "
        "mar. 2010")
    bullet(doc,
           "Ledelse af 12 teknikere, montører og ingeniører i "
           "maskinværksted med vagtplanlægning, materialestyring og "
           "målstyring.")
    bullet(doc,
           "Produktportefølje for en produktionslinje med elektromotorer, "
           "pumper og dykpumper: roadmap, forretningscases, pris og margin "
           "samt investeringsbeslutninger gennem hele livscyklussen.")
    bullet(doc,
           "Fejldiagnose og reparation af industrielle el- og mekaniske "
           "anlæg med rodårsagsanalyse og korrigerende handlinger.")

    h1(doc, "Uddannelse")
    bullet(doc,
           "Elautoriseret maskinmester (LV/MV/HV) · Sikkerhedsstyrelsen · "
           "maj 2023")
    bullet(doc,
           "B.Tech (EQF6), teknologiledelse og maskinteknik · Copenhagen "
           "School of Marine Engineering & Technology Management · "
           "2017–2022 · karakter 7,6/12")
    bullet(doc,
           "El- og maskinteknisk design, elteknik (EQF6) · Tehran Technical "
           "University · januar 1999 – december 2003")
    bullet(doc,
           "Køleteknik og klimaanlæg (AMU) · Mercantec · 2021")
    bullet(doc, "HF med matematik og fysik · VUC · 2012–2017")
    bullet(doc,
           "STCW: vagt i maskinrummet, udpegede sikkerhedsopgaver, "
           "skibssikkerhedsofficer, sikkerhedsbevidsthed og tankskib · "
           "Søfartsstyrelsen · 2021–2023")
    bullet(doc, "PRINCE2: certificeret projektleder · AXELOS/PeopleCert")

    h1(doc, "Kompetencer")
    h2(doc, "Ledelse og metoder")
    para(doc,
         "Situationsbestemt ledelse (SLII) · MUS og 1:1 · GROW · SBI · OKR · "
         "RACI · matrixledelse · kompetencematricer · tavlemøder · Gemba · "
         "30-60-90-dages plan · Lean · Six Sigma · DMAIC · 5S · PDCA · VSM · "
         "A3 · Kaizen · Standard Work · SMED · TPM · PRINCE2", after=4)
    h2(doc, "ESG og rapportering")
    para(doc,
         "GHG-protokollen og CSRD i praksis · scope1,2 og3 · "
         "klimadataindsamling og validering · emissionsfaktorer · "
         "interne kontroller og governance-fuldfølgelse · "
         "revisionsdokumentation · rapporteringsmanualer og "
         "KPI-definitioner · ISO 9001 og ISO 14001 · "
         "månedsrapportering og afstemning", after=4)
    h2(doc, "Teknisk")
    para(doc,
         "El-tekniske anlæg · tavler og styring · ABA og ABV · UPS · PDS · "
         "MV/HV-stationer · datacenter-infrastruktur (UPS, batterier, EPMS "
         "og DCIM) · fiber · ventilation og klima · akkord og opmåling · "
         "AB 18 · KS · SAP ERP · LOTO og APV · HAZID, HAZOP og FMEA", after=4)
    h2(doc, "Digital og AI")
    para(doc,
         "CTO for AI-afdelingen · Claude Code og Claude API · Python · "
         "LLM-API'er og AI-agenter · prompt- og agentdesign · Power BI · "
         "Excel og Power Query · SQL · Monte Carlo-simulering · "
         "investeringsmodeller (NPV, IRR, scenarier og følsomhed) · "
         "automatiseret rapportering og KPI-dashboards", after=4)
    h2(doc, "Sprog")
    para(doc,
         "Dansk (modersmål) · Engelsk (professionelt) · Persisk (modersmål)",
         after=4)

    cp = doc.core_properties
    cp.title = "Ansøgning: ESG Controller · MT Højgaard Holding A/S"
    cp.author = "Shahram Ajloo"
    cp.subject = "Ansøgning og CV"
    cp.keywords = ("ESG Controller; MT Højgaard; klimaregnskab; CSRD; "
                   "GHG-protokol; scope 1-3; klimadata; interne kontroller")
    cp.comments = ("12-måneders barselsvikariat, ønsket opstart 1. marts "
                   "2027")

    doc.save(path)
    print("written:", path)


if __name__ == "__main__":
    build(OUT)
