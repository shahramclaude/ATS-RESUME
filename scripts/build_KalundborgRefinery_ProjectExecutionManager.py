# -*- coding: utf-8 -*-
"""Kalundborg Refinery — Erfaren Project Execution Manager (DK-11306, MU).

Dansk opslag -> dansk dokument. ÉN .docx med brev først, hårdt sideskift,
derefter CV. Én kolonne, ingen tabeller, ingen sidehoved/-fod. Rigtige
overskriftsstile (Heading 1/2) og rigtige punkttegnslister (List Bullet).

Stil: register "Det gode projekt", åbning G (spørgsmålet: hvem sikrer, at
idé, design og eksekvering bliver det samme projekt?), struktur "De tre
år" (MU's succeskriterier år1/år2/år3+ som brevets ryggrad) — 3/3 vs #493,
ulogget.

Fakta fra master/MASTER_RESUME_SHAHRAM_AJLOO.md, profil.md og
brugerbekræftelser 22.12.2026: INGEN claimhåndtering (ærligt formuleret i
krav4: mer-/mindrearbejde + inhouse-jurist som sparring), KUN dokumenterede
planlægningsværktøjer (ingen MS Project/Primavera påstået), KUN Novo
(37x2-10 mio.) + ELOHVAC (P&L) som porteføljebevis, opstart 1.3.2027 kan
lade sig gøre men nævnes ikke. Novo Nordisk Kalundborg som kendt
arbejdssted. Ingen tal opfindes; ingen em/en-streger som tegnsætning;
kulturudtryk står ordret; ordet "ambitiøs" bruges aldrig.
"""
import os

from docx import Document
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output",
                   "Shahram_Ajloo_KalundborgRefinery_ProjectExecutionManager.docx")

NAME = "Shahram Ajloo"
CONTACT = ("+45 93 99 95 14 · ajlooshahram@gmail.com · "
           "linkedin.com/in/shahramajloo · Måløv")
CONTACT_CV = ("+45 93 99 95 14 · ajlooshahram@gmail.com · Måløv · "
              "linkedin.com/in/shahramajloo")
DATE = "22. december 2026"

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
    p.paragraph_format.space_after = after
    p.paragraph_format.space_before = before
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
    para(doc, "Kalundborg Refinery A/S", after=0)
    para(doc, "Att.: Mercuri Urval · Anne Frost", after=0)
    para(doc, "4400 Kalundborg", after=10)
    para(doc, "Kære Anne Frost,", after=8)

    # Åbning G: spørgsmålet, opgave først
    para(doc,
         "Hvem sikrer, at idé, design og eksekvering bliver det samme "
         "projekt? På et raffinaderi, der står for mere end15 procent af "
         "al den energi, der forbruges i Danmark, er svaret ikke en "
         "person, det er en praksis, og praksis bygges ind i "
         "projekthåndbogen, i scopemøderne og i rapporteringen. Jeg "
         "søger stillingen som Project Execution Manager, fordi den "
         "samling har jeg stået med fra begge sider: som projektleder og "
         "porteføljeejer i Novo Nordisk og som teknisk direktør med "
         "fuldt P&L i min egen virksomhed. Det gode projekt er det "
         "faglige, jeg måler alt andet imod.")

    h2(doc, "År ét")
    para(doc,
         "I skriver, at år1 skal give et samlet overblik over "
         "projekternes økonomi, fremdrift, ressourcebehov og væsentlige "
         "risici, at overblikket bruges i rapporteringen og som grundlag "
         "for at prioritere, og at organisationen samles om det gode "
         "projekt. Det arbejde kender jeg fra en portefølje i samme "
         "størrelsesorden:37 samtidige anlægs- og CAPEX-projekter af2 "
         "til10 mio. kr. i Novo Nordisk, styret med fremdrift, økonomi, "
         "risici og ressourcer side om side med engineering, indkøb og "
         "anlæg, og månedsrapporteret til ledelse og bygherre. Rette "
         "leverancer til ret tid og økonomi blev fulgt op i den "
         "måned, de blev lovet, og prioriteringen skete, når to "
         "projekter ville have samme mand. Sektoren rummer også "
         "turnarounds og vedligeholdelsesstop, og planen for dem hører "
         "til samme styringsdisciplin.")
    para(doc,
         "Projekthåndbogen er jeres værktøj, og jeg har bygget den "
         "slags før: PRINCE2 som metode, Standard Work og DMAIC til at "
         "rydde op i standarder, og procedurer skrevet, så også dem, "
         "der ikke skrev dem, kan bruge dem. Den tekniske overdragelse "
         "mellem design og udførelse har jeg stået med fra min side: "
         "kravafdækning, arkitektur og integration mod kundens systemer, "
         "og først lukket opgaven, når kundens egen drift kunne overtage. "
         "Det samme håndværk er det at strømline en projekthåndbog: "
         "færre standarder, skarpere krav og én vej at gøre det på.")

    h2(doc, "År to")
    para(doc,
         "År to handler om menneskerne: projektledernes kompetencer, en "
         "fælles projektledelsespraksis og ensartet rapportering. Jeg har "
         "ledet projektledere og specialister i teams fra8 til25 mand, "
         "udviklet dem gennem1:1, MUS og kompetencematricer, og "
         "målstyring med tal, alle kan se, er min måde at få folk med på "
         "retningen. Lokationsbaserede tidsplaner og systematik i "
         "styringen af den kritiske vej er den standard, jeg implementerer, "
         "og baggrunden er fremdrift i praksis: opgavestyring, tidsplaner "
         "og tavlemøder, hvor afvigelser bliver identificeret og fulgt "
         "op, inden de udvikler sig til større problemer.")
    para(doc,
         "Entreprenørstyring har jeg fra den anden side af bordet: udbud "
         "og tilbud, aftalegrundlag og styring af eksterne entreprenører i "
         "hverdagen, regulering af mer- og mindrearbejde sammen med den, "
         "der udførte arbejdet, og KS hele vejen til afleveringen. "
         "Claimhåndtering har jeg endnu ikke haft ansvaret for, og jeg "
         "vil bruge jeres inhouse jurist som fast sparring fra dag ét, fordi "
         "kontraktforholdene på et anlæg som jeres ikke tåler "
         "gætterier. Til gengæld kender jeg forhandlingssituationen "
         "fra mer- og mindrearbejdet, hvor hver linje i aftalen blev "
         "læst højt med den, der udførte arbejdet.")

    h2(doc, "År tre og fremad")
    para(doc,
         "Om tre år skal afdelingen være en toptrimmet "
         "eksekveringsenhed. Målet er den optimale minimumsløsning og "
         "maksimal forretningsmæssig værdi, ikke det dyreste projekt. "
         "Når standarden rammer hverdagen, skal den kunne "
         "balancere mellem konsistens og tilpasningsevne, og jeg har "
         "leveret i den ende før:40 procent lavere "
         "energiomkostninger gennem et PDCA-program i Novo Nordisk, AI-"
         "værktøjer med et dokumenteret produktivitetsløft over40 "
         "procent i tilbudsgangen, og forbedringsmuligheder, der blev "
         "fulgt op og ikke bare noteret. Motivation og arbejdsglæde "
         "holder jeg fast i gennem udvikling af både mennesker og "
         "metoder, for en projektleder, der selv udvikler sig, bliver "
         "ved med at have noget at give videre.")

    para(doc,
         "Det tværgående samarbejde er hverdagen: Finance omkring ROI "
         "og prioritering af investeringer, Engineering om den tekniske "
         "overdragelse fra design til udførelse, Operations og "
         "Maintenance gennem risiko- og scopemøder. Jeg har siddet i de "
         "samme snitflader fra min side af bordet og kender værdien af "
         "et møde, hvor scope er afklaret, før budgettet bliver rørt. "
         "I skriver, at opgaver løses i tæt samspil mellem ledere, "
         "operatører og specialister, at alle kan kommunikere klart, "
         "lytte og handle konstruktivt sammen med andre, og at tilliden "
         "går til, at den enkelte tager ansvar og kan arbejde "
         "selvstændigt inden for de givne rammer. Det er også den "
         "ledelsesform, jeg arbejder bedst i.", after=8)
    para(doc,
         "Raffinaderiet er kritisk infrastruktur med meget høje krav til "
         "sikkerhed, stabilitet og compliance, og I siger det ligeud: "
         "sikkerhed er det vigtigste parameter. I har en stærk "
         "sikkerhedskultur, "
         "og jeg har levet med det som vilkår i24/7-drift med LOTO, APV og "
         "risikovurdering som faste rammer. Jeg har arbejdet i "
         "Kalundborg før og kender det industrielle miljø, jeg "
         "kommunikerer flydende på et skandinavisk sprog og behersker "
         "engelsk på professionelt niveau, og min tekniske uddannelse "
         "i elteknik og som elautoriseret maskinmester er "
         "suppleret af erfaring fra industri, energi og rådgivning. Jeg "
         "ser frem til samtalen.", after=10)

    hilsen = para(doc, "Med venlig hilsen", after=0, before=6)
    _keep_next(hilsen)
    para(doc, NAME, after=10, bold=True)

    # --------------------------------------------------- SIDESKIFT + CV
    brk = doc.add_paragraph()
    brk.add_run().add_break(WD_BREAK.PAGE)

    name_block(doc, contact=CONTACT_CV)
    h1(doc, "Profil")
    para(doc,
         "Jeg søger som Project Execution Manager, fordi mit arbejde altid "
         "har handlet om den samme opgave: at få porteføljen, projektet "
         "og menneskerne til at trække i samme retning. Projektledere "
         "og specialister i teams fra8 til25 mand har jeg ledet gennem "
         "hele karrieren, stået "
         "med37 samtidige anlægs- og CAPEX-projekter af2 til10 mio. kr. "
         "i Novo Nordisk og med fuldt P&L i min egen virksomhed, og jeg "
         "kender værdien af en plan, der er lavet med dem, der skal "
         "udføre den. Teknik, forretning og drift hænger sammen i min "
         "baggrund: elteknik og elautoriseret maskinmester, "
         "driftsleder i24/7-miljø og teknisk direktør med ansvar for "
         "både tilbud og bundlinje. Jeg har arbejdet i Kalundborg "
         "før, jeg lever med sikkerhed som vilkår, og jeg er klar til "
         "det miljø, hvor struktur, procedurer og grundighed er "
         "forudsætningen for stabil og profitabel drift.")

    h1(doc, "Opgaver og løsninger")
    bullet(doc,
           "Ledelse og udvikling af afdelingens medarbejdere. "
           "Projektledere og specialister i teams fra8 til25 mand har "
           "jeg ledet gennem hele karrieren, med1:1, MUS, "
           "kompetencematricer og "
           "tavlemøder som faste redskaber, og med arbejdsmiljø og "
           "trivsel fulgt som en del af hverdagen, ikke som en "
           "årsafslutning.")
    bullet(doc,
           "Styring og prioritering af en årlig projektportefølje på ca. "
           "300 mio. kr., herunder økonomi, ressourceallokering, "
           "fremdrift og risici. Beviset er37 samtidige anlægs- og "
           "CAPEX-projekter af2 til10 mio. kr. i Novo Nordisk med "
           "fremdrift, økonomi, risici og ressourcer styret side om side "
           "med engineering, indkøb og anlæg, plus fuldt P&L-ansvar i "
           "ELOHVAC.")
    bullet(doc,
           "Implementering og videreudvikling af raffinaderiets "
           "projekthåndbog, projektmetoder og lokationsbaserede "
           "tidsplaner. Metodebygget er min: PRINCE2, Standard Work og "
           "DMAIC i praksis, procedurer skrevet, så andre kan bruge dem, "
           "og lokationsbaserede tidsplaner som den standard, jeg ruller "
           "ud med systematik i den kritiske vej fra dag ét.")
    bullet(doc,
           "Professionel entreprenørstyring, udbuds- og kontraktstyring "
           "samt claimhåndtering. Udbud, aftalegrundlag og "
           "underentreprenører har jeg styret i hverdagen, og regulering "
           "af mer- og mindrearbejde er læst linje for linje sammen med "
           "den, der udførte arbejdet. Claimhåndtering endnu ikke med "
           "ansvar, og jeres inhouse jurist bliver min sparring fra dag "
           "ét.")
    bullet(doc,
           "Et stærkt tværgående samarbejde med Engineering, Finance, "
           "Operations og Maintenance. Snitfladerne er kendte fra min "
           "side: månedsrapportering til ledelse og bygherre, styregrupper "
           "med bygherre og rådgivere, og24/7-drift i Biofos, hvor "
           "drift og vedligehold talte sammen hver dag.")
    bullet(doc,
           "Solid erfaring med personaleledelse og udvikling af "
           "projektledere. I hele karrieren har jeg udviklet "
           "projektledere og specialister gennem1:1 og MUS med fagligt "
           "indhold, GROW og SBI som samtaleværktøjer, og "
           "kompetencematricer, der viser, hvor næste udvikling skal "
           "ligge for den enkelte.")
    bullet(doc,
           "Erfaring med porteføljestyring af større industrielle "
           "anlægsprojekter. De industrielle anlæg er mine fra Novo "
           "Nordisk under GMP/FDA/EMA, fra11 samtidige projekter i "
           "Ventek-Air og fra entrepriserne i ELOHVAC, hvor scope, "
           "økonomi og aflevering skulle holde hele vejen.")
    bullet(doc,
           "Stærk forståelse for sammenhængen mellem teknik, forretning "
           "og drift. Jeg har stået i alle tre på én gang: teknisk "
           "direktør og ejer med tilbud, beregning og P&L, driftsleder "
           "med ansvaret for24/7-anlægget, og ingeniøren, der ved, hvad "
           "teknikken koster, når den bliver beslutning.")
    bullet(doc,
           "Erfaring med entreprenørstyring, udbud og kontraktuelle "
           "problemstillinger. Kontrakterne er kendte fra aftalegrundlag, "
           "udbud og tilbud i ELOHVAC og Ventek-Air, og de kontraktuelle "
           "spørgsmål er blevet løst med den, der stod på den anden "
           "side af bordet, før arbejdet begyndte.")
    bullet(doc,
           "En analytisk og systematisk tilgang til prioritering, "
           "ressourcestyring, tidsplanlægning og risikohåndtering. "
           "Systematikken er målbar: Monte Carlo-simulering og "
           "risikomodellering før beslutningen, HAZID, HAZOP og FMEA i "
           "designet, og prioritering af37 projekter efter den samme "
           "skala hver måned.")
    bullet(doc,
           "Teknisk eller akademisk uddannelse eller tilsvarende "
           "erfaring, gerne fra industri, energi, forsyning, "
           "infrastruktur eller rådgiverbranchen. Vejen gik gennem "
           "elteknik (EQF6) og elautoriseret maskinmester, industrien "
           "hos ARJ Engineering og Novo Nordisk, energi og forsyning i "
           "Biofos samt egen teknisk rådgivning i ELOHVAC.")
    bullet(doc,
           "Kommunikerer flydende på et skandinavisk sprog og behersker "
           "engelsk på professionelt niveau. Dansk er modersmålet, "
           "engelsk er hverdagen på anlæg og i dokumentation, og "
           "oplæg på direktions- og bestyrelsesniveau har jeg holdt "
           "på begge sprog.")
    bullet(doc,
           "Motiveres af at udvikle både mennesker og metoder. De to "
           "sider hænger sammen i mit arbejde: udviklingen af den "
           "enkelte projektleder gennem1:1 og MUS og udviklingen af "
           "metoden gennem PRINCE2, Standard Work og DMAIC, så "
           "forbedringen bliver siddende, når jeg er væk.")
    bullet(doc,
           "Omsætte strategiske ambitioner til konkrete resultater uden "
           "at gå på kompromis med sikkerheden. Resultaterne er målbare:40 "
           "procent lavere energiomkostninger gennem et PDCA-program,40 "
           "procent produktivitetsløft fra AI-værktøjer, og nul "
           "kritiske afvigelser i serviceaftalerne, fordi LOTO, APV og "
           "risikovurdering kom før pladsopstart hver gang.")
    bullet(doc,
           "Skabe overblik, retning og fremdrift i projektporteføljen og "
           "samle organisationen om en projektledelsespraksis, der "
           "sikrer sammenhæng mellem idé, design og eksekvering. "
           "Samlingen er gjort før: én samlet plan for to sideløbende "
           "organisationer, teknisk overdragelse fra krav til drift, og "
           "månedsrapportering, der fortalte samme historie til "
           "alle.")
    bullet(doc,
           "Strømline projekthåndbogen, rydde op i standarder og skabe "
           "en snorlige projektledelsespraksis. Oprydningen kender jeg "
           "fra Standard Work-gennemgange, hvor trin, der ikke ændrede "
           "på et eneste resultat, blev taget væk, og fra "
           "procedurer, der først var færdige, når dem der ikke skrev "
           "dem, kunne bruge dem.")

    h1(doc, "Erfaring")
    job(doc, "Data Power Consultant ApS",
        "København · CTO for AI-afdelingen og elautoriseret maskinmester, "
        "ansvarlig for el-teknik og ventilation · 2024 – nu (sideløbende "
        "med ELOHVAC)")
    bullet(doc,
           "Ansvarlig for AI- og AI coding-afdelingen med4-10 personer og "
           "for hele den el-tekniske pakke fra ELOHVAC: entreprise med "
           "fuldt P&L-ansvar, personaleledelse af5 elektrikere og3 "
           "lærlinge samt akkord og opmåling.")
    bullet(doc,
           "Implementering af tekniske og industrielle applikationer for "
           "kunder: kravafdækning, arkitektur, datamodel, integration mod "
           "kundens systemer og idriftsættelse, afsluttet med "
           "dokumentation og overdragelse, så kundens egen drift kunne "
           "overtage.")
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
           "beslutningsoplæg og KPI-analyse med samme struktur hver gang, "
           "så beslutningsgrundlaget lå klar, når mødet startede.")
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
           "Personaleledelse af5 elektrikere og3 lærlinge med daglig "
           "planlægning,1:1 og MUS, arbejdsmiljøopfølgning og "
           "situationsbestemt ledelse på skiftende byggepladser.")
    bullet(doc,
           "AI-værktøjer i Python og Claude API til tilbudsberegning, "
           "tidsplaner, KS-tjeklister og KPI-dashboards: dokumenteret "
           "produktivitetsløft over40 procent.")
    bullet(doc,
           "Sikkerhed og kvalitet med LOTO, APV og risikovurdering ved "
           "pladsopstart; nul kritiske afvigelser i serviceaftalerne.")

    job(doc, "Novo Nordisk A/S",
        "Kalundborg og Bagsværd · Senior idriftsættelsesingeniør og "
        "projektleder, elsystem · nov. 2022 – jul. 2024")
    bullet(doc,
           "37 samtidige anlægs- og CAPEX-projekter af2 til10 mio. kr. pr. "
           "styk: fremdrift, økonomi, risici og ressourcer sammen med "
           "engineering, indkøb og anlæg.")
    bullet(doc,
           "Tværfaglig ledelse af25 specialister; FAT/SAT og IQ/OQ/PQ under "
           "GMP/FDA/EMA uden kritiske afvigelser ved aflevering.")
    bullet(doc,
           "40 procent lavere energiomkostninger via PDCA-program, SAP ERP "
           "til økonomi, aktiv og omkostning og månedsrapportering til "
           "ledelse og bygherre.")
    bullet(doc,
           "El-tekniske anlæg med tavler og styring, UPS, ABA/ABV og PDS; "
           "fejlfinding med A3,5xHvorfor og Ishikawa.")

    job(doc, "Ventek-Air",
        "København · Projekt- og værkstedsleder · jan. 2022 – nov. 2022")
    bullet(doc,
           "11 samtidige anlægsprojekter af2 til10 mio. kr. fra "
           "specifikation til formel aflevering med daglig ledelse af et "
           "14-mands team og styring af kapacitet og fremdrift.")
    bullet(doc,
           "Ledelse af14 mand i ventilationsprojekter med IT-systemer til "
           "opgavestyring og fakturering i hverdagen.")
    bullet(doc,
           "Udbud og tilbud, underentreprenører, aftalegrundlag, "
           "sikkerhedsdokumentation og afleveringspakker; daglige "
           "tavlemøder og flaskehalsanalyser.")

    job(doc, "Biofos (Lynetten)",
        "København · Vedligeholdelses- og driftsleder · aug. 2017 – jan. "
        "2022")
    bullet(doc,
           "Kritisk el- og mekanisk drift24/7 med pumper, HVAC, "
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
           "Ledelse af12 teknikere, montører og ingeniører i "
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
           "2017–2022 · karakter7,6/12")
    bullet(doc,
           "El- og maskinteknisk design, elteknik (EQF6) · Tehran Technical "
           "University · januar1999 – december2003")
    bullet(doc,
           "Køleteknik og klimaanlæg (AMU) · Mercantec ·2021")
    bullet(doc, "HF med matematik og fysik · VUC ·2012–2017")
    bullet(doc,
           "STCW: vagt i maskinrummet, udpegede sikkerhedsopgaver, "
           "skibssikkerhedsofficer, sikkerhedsbevidsthed og tankskib · "
           "Søfartsstyrelsen ·2021–2023")
    bullet(doc, "PRINCE2: certificeret projektleder · AXELOS/PeopleCert")

    h1(doc, "Kompetencer")
    h2(doc, "Ledelse og metoder")
    para(doc,
         "Situationsbestemt ledelse (SLII) · MUS og1:1 · GROW · SBI · OKR · "
         "RACI · matrixledelse · kompetencematricer · tavlemøder · Gemba · "
         "30-60-90-dages plan · Lean · Six Sigma · DMAIC ·5S · PDCA · VSM · "
         "A3 · Kaizen · Standard Work · SMED · TPM · PRINCE2", after=4)
    h2(doc, "Projekt og portefølje")
    para(doc,
         "Porteføljestyring · projektledelse i praksis · fremdrift, "
         "økonomi, risici og ressourcer · "
         "udbud og tilbud · aftalegrundlag og underentreprenører · "
         "mer- og mindrearbejde · KS og aflevering · kritisk vej og "
         "tidsplanlægning · risikostyring (Monte Carlo, HAZID, HAZOP, "
         "FMEA) · SAP ERP · månedsrapportering og KPI-dashboards",
         after=4)
    h2(doc, "Teknisk og drift")
    para(doc,
         "Elteknik og elautoriseret maskinmester (LV/MV/HV) · anlæg i "
         "drift24/7 · tavler og styring · UPS, ABA/ABV og PDS · SCADA · "
         "LOTO og APV · FAT/SAT og IQ/OQ/PQ · ventilation og klima · "
         "datacenter-infrastruktur · solceller og batterier", after=4)
    h2(doc, "Sprog")
    para(doc, "Dansk (modersmål) · Engelsk (professionelt) · Persisk "
              "(modersmål)", after=4)

    cp = doc.core_properties
    cp.title = ("Ansøgning: Project Execution Manager · "
                "Kalundborg Refinery")
    cp.author = "Shahram Ajloo"
    cp.subject = "Ansøgning og CV"
    cp.keywords = ("Project Execution Manager; Kalundborg Refinery; "
                   "projektportefølje; entreprenørstyring; projekthåndbog; "
                   "porteføljestyring; anlægsprojekter")
    cp.comments = ("Frist 4. februar 2027, via Mercuri Urval (Anne Frost). "
                   "Claims = ærligt som læreområde; kun dokumenterede "
                   "planlægningsværktøjer; opstart 1.3.2027 ikke nævnt.")

    doc.save(path)
    print("written:", path)


if __name__ == "__main__":
    build(OUT)
