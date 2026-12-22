# -*- coding: utf-8 -*-
"""Energinet — Afdelingsleder til udvikling af data og beslutningsgrundlag
for fremtidens elnet (Indsigt og Planlægningsgrundlag, Netudvikling).

Dansk opslag -> dansk dokument. ÉN .docx med brev først, hårdt sideskift,
derefter CV. Én kolonne, ingen tabeller, ingen sidehoved/-fod. Rigtige
overskriftsstile (Heading 1/2) og rigtige punkttegnslister (List Bullet).

Stil: register "Kilden før tallet", åbning B (negationen: et fremtidens
elnnet planlægges ikke på byggepladsen), struktur "Fra kilde til beslutning"
(kilde -> scenarier -> strømme -> transparens -> retning -> mennesker) —
3/3 vs #493, ulogget.

Fakta fra master/MASTER_RESUME_SHAHRAM_AJLOO.md, profil.md og
brugerbekræftelser 22.12.2026: INGEN Energinet/netselskab-ansættelse (byg
på bekræftet elmarked + erfaring fra elforsyningen uden attribution);
systemscenarier og internationalt/EU-samarbejde bekræftet UDETALJERET (kun
generiske påstande, ingen arbejdsgiver/periode/værktøjer opfundet); base
Ballerup (bruger: "Kun Ballerup"); "klar til" sikkerhedsgodkendelse;
baggrundstjek accepteret. Ingen tal opfindes; ingen em/en-streger som
tegnsætning; kulturudtryk står ordret.
"""
import os

from docx import Document
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output",
                   "Shahram_Ajloo_Energinet_AfdelingslederIndsigtPlanlaegning.docx")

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
    para(doc, "Energinet A/S", after=0)
    para(doc, "Uldvej 1", after=0)
    para(doc, "7000 Fredericia", after=0)
    para(doc, "Att.: Kamilla Thingvad, områdeleder for Netudvikling",
         after=10)
    para(doc, "Kære Kamilla Thingvad,", after=8)

    # Åbning B: negationen, opgave først
    para(doc,
         "Et fremtidens elnet planlægges ikke på byggepladsen. Det "
         "planlægges i de data og de forudsætninger, beslutningerne "
         "træffes på, længe før gravearbejdet begynder, og her ligger den "
         "nyoprettede afdeling Indsigt og Planlægningsgrundlag. I skriver "
         "det selv: En robust udbygning af elnettet begynder længe før, vi "
         "bygger. Jeg søger stillingen som afdelingsleder under "
         "Netudvikling, "
         "fordi det "
         "grundlag har jeg bygget hele vejen gennem min karriere: data, der "
         "kan stoles på, analyser der kan forklares, og specialister der "
         "ved, hvorfor deres tal bliver brugt.")

    h2(doc, "Kilden")
    para(doc,
         "Retvisende data og forudsætninger er et håndværk, ikke en "
         "tilfældighed. Min metode er kedelig, og den virker: hvert tal "
         "får én kilde, én ejer og én frekvens dokumenteret lige ved "
         "siden af, afvigelser bliver behandlet som hændelser med "
         "forklaring, og modeller bygger på opdaterede og kvalitetssikrede "
         "data. Markeds- og netmodeller, der kan spores tilbage til "
         "forudsætningen bag hvert input, er den eneste model, en "
         "beslutning kan hvile på. Med myndigheder, netselskaber og "
         "kolleger på tværs af organisationen kender jeg dialogen omkring "
         "de data: VVM og miljøtilladelser fra anlægssiden, regulatorisk "
         "compliance i praksis, og erfaringen fra elforsyningen, der gør, "
         "at netselskabernes hverdag ikke er teori for mig.")

    h2(doc, "Scenarierne")
    para(doc,
         "Jeg er enig med jer i kæden: dataindsamling, scenarier, analyser "
         "og beslutningsgrundlag hører sammen, og den kæde skal kunne "
         "følges fra ende til anden. Scenariebaserede analyser har jeg "
         "arbejdet med i praksis, og investeringsmodellerne bag dem er "
         "mine egne: NPV, IRR, scenarier og følsomhed i Excel og Python, "
         "Monte Carlo-simulering, når usikkerheden skal med i beslutningen. "
         "Og så vi kan træffe beslutninger i dag, der også holder i "
         "morgen, bygger jeg videre på systemets egne modeller og deres "
         "brugere, når disciplinen er på plads.")

    h2(doc, "Strømmene")
    para(doc,
         "Modernisering af datastrømme er det arbejde, jeg gør bedst: jeg "
         "har bygget strømmen fra kilde til rapport i Python og Power BI, "
         "med SQL til datagrundlaget og dashboards, der opdaterer sig "
         "selv, i stedet for regneark, der skal rettes i hver måned. "
         "Arbejdsgange bliver bedre gennem det kedelige håndværk: PDCA, "
         "DMAIC og Standard Work, hvor trin, der ikke ændrer på et eneste "
         "tal, bliver taget væk. Og automatisering med AI-værktøjer har "
         "jeg dokumenteret virkning af: over40 procent produktivitetsløft "
         "i tilbudsgangen i min egen virksomhed. Jeg er nysgerrig, "
         "udviklingsorienteret, og jeg forbedrer eksisterende arbejdsgange, "
         "før jeg bygger nye oven på.")

    h2(doc, "Transparensen")
    para(doc,
         "Transparens om elnettets nuværende og fremtidige kapacitet er "
         "en formidlingsopgave lige så meget som en teknisk opgave. "
         "Kapacitetskortet skal kunne bruges af en kommuneplanlægger, en "
         "anlægsejer og en netselskabsingeniør uden, at de skal spørge "
         "tre gange, hvad tallene betyder. Den oversættelse kender jeg "
         "fra dashboards og rapporter, der skulle forklare et tal for en, "
         "der ikke arbejder med det til hverdag, og fra oplæg, hvor "
         "beslutningen skulle stå på egne ben over for både direktion og "
         "bestyrelse. Gør man kapaciteten synlig tidligt, bliver dialogen "
         "med netselskaber og interessenter bedre, og projekterne rykkes "
         "hen, hvor pladsen er.")

    h2(doc, "Retningen")
    para(doc,
         "Som leder for den nyoprettede afdeling sætter jeg retningen for "
         "digitalisering og internationalt samarbejde i samme bevægelse: "
         "nye planlægningsværktøjer, automatisering og AI prioriteres "
         "efter, hvad der giver størst værdi i beslutningen, ikke efter "
         "hvad der er nemmest at bygge. Prioriteringen sker sammen med "
         "fagområder og digitale teams, og afdelingen koordinerer på "
         "tværs af Netudvikling og Systemudvikling, når Systemudviklings "
         "internationale samarbejde skal prioriteres. Jeg har erfaring fra "
         "internationalt "
         "samarbejde og har koordineret leverandører og partnere på tværs "
         "af Norden og EMEA, og samarbejdsformen er den samme, uanset om "
         "rammen er europæisk netplanlægning eller en fælles dataaftale: "
         "fælles data, fælles sprog og aftalte beslutninger. Det samme "
         "gælder vurderinger af forsyningssikkerheden, hvor beslutningen "
         "først er robust, når data og interesser er vejet sammen.")

    h2(doc, "Menneskerne")
    para(doc,
         "Afdelingen består af specialister, og jeg trives med at arbejde "
         "tæt med specialister. Jeg leder gennem prioritering og "
         "udvikling: opgaverne prioriteres sammen, kompetencerne udvikles "
         "gennem1:1, MUS og kompetencematricer, og trivslen følges, som "
         "noget vi taler om, ikke noget vi måler bagefter. Jeg har ledet "
         "teams fra8 til25 mand på tværs af fagligheder, fra25 specialister "
         "i Novo Nordisk til elektrikere og lærlinge i min egen "
         "virksomhed, og den erfaring lærte mig at have fokus på helheden: "
         "forskellige faglige behov bliver til fælles prioriteringer, når "
         "alle ved, hvad beslutningen skal bruges til. Resultatet skal "
         "skabe værdi for både Energinet og vores samarbejdspartnere.")

    para(doc,
         "Jeg kommunikerer klart om komplekse emner og skaber fremdrift "
         "i samarbejdet med interne og eksterne partnere, og jeg læste "
         "jeres mangfoldighedspolitik: Vi ser mangfoldighed som en styrke, "
         "står der, og ansøgningen kommer derfor uden billede og uden "
         "oplysninger om alder og civilstand. Energinet løser "
         "samfundskritiske opgaver, så jeg er indstillet på baggrundstjek "
         "hvert år og på at gennemgå den sikkerhedsgodkendelse, rollen "
         "kræver. Jeg bor i Måløv og har base i Ballerup og er "
         "indstillet på den tilstedeværelse, opgaven kræver. Jeg ser "
         "frem til samtalen.", after=10)

    hilsen = para(doc, "Med venlig hilsen", after=0, before=6)
    _keep_next(hilsen)
    para(doc, NAME, after=10, bold=True)

    # --------------------------------------------------- SIDESKIFT + CV
    brk = doc.add_paragraph()
    brk.add_run().add_break(WD_BREAK.PAGE)

    name_block(doc, contact=CONTACT_CV)
    h1(doc, "Profil")
    para(doc,
         "Jeg søger som afdelingsleder, fordi mit arbejde altid har handlet "
         "om det samme: at gøre data til et beslutningsgrundlag, andre kan "
         "stole på. Jeg har bygget datastrømme fra kilde til rapport i "
         "Python og Power BI, arbejdet med scenariebaserede analyser og "
         "risikomodellering, og jeg har ledet specialister i teams fra8 "
         "til25 mand, hvor fagligheden skulle holdes samtidig med "
         "fremdriften. Min energifaglige indsigt kommer fra elmarkedet, "
         "fra erfaringen fra elforsyningen og fra anlægssiden: MV/HV-"
         "stationer, højspændingskabler, datacenter-infrastruktur samt "
         "solceller og batterier i drift. Jeg kender myndighedsdialogen "
         "fra VVM og miljøtilladelser, jeg kan formidle komplekse emner "
         "på direktions- og bestyrelsesniveau på dansk og engelsk, og jeg "
         "er klar til baggrundstjek og sikkerhedsgodkendelse.")

    h1(doc, "Opgaver og løsninger")
    bullet(doc,
           "Erfaring med at lede specialister og skabe faglig udvikling, "
           "samarbejde og trivsel. Beviserne er fra hverdagen:25 "
           "specialister på tværs af engineering, indkøb og anlæg i Novo "
           "Nordisk,8 til25 mand i ledelsesansvar gennem hele karrieren, "
           "kompetencematricer og MUS som faste redskaber samt "
           "arbejdsmiljøopfølgning, der følges i tavlemøderne og ikke til "
           "årsafslutningen.")
    bullet(doc,
           "Solid indsigt i energisystemet og forståelsen for "
           "sammenhængen mellem data, analyser og netplanlægning. "
           "Indsigten er fra elmarkedet, som jeg har arbejdet med i "
           "praksis, fra erfaringen fra elforsyningen og fra anlægssiden "
           "med MV/HV-stationer, højspændingskabler og VE-anlæg, så "
           "sammenhængen mellem et tal og en beslutning om nettet er "
           "ikke teori for mig.")
    bullet(doc,
           "Kunne prioritere på tværs af faglige interesser og sætte en "
           "tydelig retning for udviklingen af data, processer og digitale "
           "løsninger. Retningen er sat gennem matrixledelse med én samlet "
           "plan for to sideløbende organisationer, formandskab for "
           "styregrupper og porteføljestyring af37 samtidige projekter, "
           "hvor hver beslutning blev vejet mod det tekniske og det "
           "økonomiske.")
    bullet(doc,
           "Være nysgerrig, udviklingsorienteret og bidrage til at "
           "forbedre eksisterende arbejdsgange. Forbedringerne er "
           "dokumenterede: Lean-værktøjer brugt i praksis gennem PDCA, "
           "DMAIC og Standard Work, og AI-værktøjer i Python og Claude "
           "API, der gav et produktivitetsløft over40 procent i "
           "ELOHVAC's tilbudsgang.")
    bullet(doc,
           "Kommunikere klart om komplekse emner og skabe fremdrift i "
           "samarbejdet med interne og eksterne samarbejdspartnere. "
           "Kommunikationen er målrettet modtageren: månedsrapportering "
           "til ledelse og bygherre, styregruppepræsentationer med tal og "
           "konsekvenser, og dashboards, der kan forklare et tal for en, "
           "der ikke arbejder med det til hverdag.")
    bullet(doc,
           "Udvikle Energinets planlægningsgrundlag, herunder sikre "
           "retvisende data og forudsætninger i samarbejde med "
           "myndigheder, netselskaber og kolleger på tværs af "
           "organisationen. Metoden er min fra databearbejdet: hvert tal "
           "med kilde, ejer og frekvens ved siden af, afvigelser med "
           "forklaring, og min erfaring fra elforsyningen og "
           "myndighedsdialogen gennem VVM og miljøtilladelser gør, at "
           "samarbejdet med netselskaber og myndigheder har et "
           "gensidigt sprog.")
    bullet(doc,
           "Understøtte den scenariebaserede systemplanlægning, så "
           "Energinet kan træffe beslutninger på et solidt grundlag. "
           "Scenariebaserede analyser har jeg arbejdet med i praksis, og "
           "modellerne bag kender jeg fra eget byggeri: NPV, IRR, "
           "scenarier og følsomhed samt Monte Carlo-simulering, der viser "
           "konsekvensen, før beslutningen bliver truffet.")
    bullet(doc,
           "Modernisere datastrømme og arbejdsgange på tværs af analyser, "
           "kapacitetsstildeling og regionale områdeplaner. Strømmen fra "
           "kilde til rapport har jeg bygget i Python, Power BI og SQL, "
           "og arbejdsgangene er trimmet med PDCA og Standard Work, så "
           "trin, der ikke ændrer på et eneste tal, forsvinder, før "
           "systemet skal implementeres.")
    bullet(doc,
           "Skabe større transparens om elnettets kapacitet, blandt andet "
           "gennem kapacitetskort og tydelig information til eksterne "
           "interessenter. Oversættelsen af kompleks viden til noget, en "
           "kommuneplanlægger eller en anlægsejer kan bruge, har jeg "
           "øvet gennem rapporter, dashboards og oplæg, hvor tallet skulle "
           "holde uden forklaringen ved siden af.")
    bullet(doc,
           "Sætte retning for digitalisering og internationalt samarbejde, "
           "herunder prioritere nye planlægningsværktøjer, automatisering, "
           "AI og Energinets bidrag til europæisk netplanlægning. Jeg har "
           "erfaring fra internationalt samarbejde og har koordineret "
           "partnere og leverandører på tværs af Norden og EMEA, og inden "
           "for digitalisering prioriterer jeg efter værdi i beslutningen: "
           "automatisering og AI står aldrig alene.")
    bullet(doc,
           "Skabe sammenhæng mellem dataindsamling, scenarier, analyser "
           "og beslutningsgrundlag og i samarbejde med fagområder og "
           "digitale teams prioritere de løsninger, der giver størst "
           "værdi. Sammenhængen er bygget i praksis: KPI-dashboards med "
           "én kilde pr. tal, sparring med forretningsområderne om, hvad "
           "tallet skal bruges til, og prioriteringslister, der går videre "
           "i systemet.")
    bullet(doc,
           "Prioritere opgaverne, udvikle medarbejdernes kompetencer og "
           "sikre, at afdelingens arbejde skaber værdi for både Energinet "
           "og vores samarbejdspartnere. Prioriteringen sker sammen med "
           "chefer og specialister gennem kompetencematricer og faste "
           "1:1-forløb, og værdien måles i det, der bliver brugt: "
           "rapporter, der afløser manuelle trin, og tilbud, der blev til "
           "aftaler.")
    bullet(doc,
           "Skabe retning og fremdrift i et komplekst fagligt miljø. "
           "Miljøet har været komplekst før:37 samtidige anlægsprojekter "
           "med fire fagligheder omkring bordet i Novo Nordisk, to "
           "sideløbende organisationer med én plan i min egen "
           "virksomhed, og daglig ledelse af skiftende byggepladser, hvor "
           "planen holder, fordi den er lavet med dem, der skal udføre "
           "den.")
    bullet(doc,
           "Trives med at arbejde tæt med specialister og motiveres af at "
           "udvikle både mennesker, faglighed og arbejdsgange. Det er den "
           "del af ledelsen, jeg bruger mest tid på:1:1 og MUS med "
           "fagligt indhold, tavlemøder, hvor arbejdsgangen selv "
           "forbedrer sig, og oplæring, der giver folk noget med videre.")
    bullet(doc,
           "Have fokus på helheden og kunne omsætte forskellige faglige "
           "behov til fælles prioriteringer. Helheden kommer af at kende "
           "beslutningen, alle skal bruge: jeg sidder i den tidlige del "
           "af kæden, hvor ingeniør, planlægger og økonomi hver især har "
           "ret, og fælles prioriteringer bliver til, når formålet med "
           "beslutningen er fælles.")
    bullet(doc,
           "Kunne opnå og opretholde sikkerhedsgodkendelse. Jeg er klar "
           "til PET, TTJ, HEM og Fortroligt, indstillet på baggrundstjek "
           "hvert år, og ser sikkerhedsgodkendelsen som en selvfølge i "
           "et selskab, der løser samfundskritiske opgaver.")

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
    h2(doc, "Data og digital")
    para(doc,
         "Python · Power BI · SQL · Excel og Power Query · datastrømme fra "
         "kilde til rapport · KPI-dashboards · Monte Carlo-simulering · "
         "risikomodellering · investeringsmodeller (NPV, IRR, scenarier og "
         "følsomhed) · automatiseret rapportering · Claude Code og Claude "
         "API · LLM-API'er og AI-agenter", after=4)
    h2(doc, "Energi og net")
    para(doc,
         "Energisystemet og elmarkedet · netplanlægning og "
         "scenariebaseret systemplanlægning · kapacitet · "
         "MV/HV-stationer · højspændingskabler · datacenter-"
         "infrastruktur · solceller, batterier, varmepumper og "
         "ladestandere · VVM og miljøtilladelser · regulatorisk "
         "compliance · AB18 · KS · SAP ERP · HAZID, HAZOP og FMEA",
         after=4)
    h2(doc, "Sprog")
    para(doc, "Dansk (modersmål) · Engelsk (professionelt) · Persisk "
              "(modersmål)", after=4)

    cp = doc.core_properties
    cp.title = ("Ansøgning: Afdelingsleder, Indsigt og "
                "Planlægningsgrundlag · Energinet")
    cp.author = "Shahram Ajloo"
    cp.subject = "Ansøgning og CV"
    cp.keywords = ("Afdelingsleder; Energinet; datastrømme; "
                   "planlægningsgrundlag; scenariebaseret systemplanlægning; "
                   "netplanlægning; digitalisering; kapacitetskort")
    cp.comments = ("Frist 10. januar 2027. Base Ballerup. Systemscenarier "
                   "og internationalt/EU-samarbejde bekræftet uden "
                   "detaljer; ingen Energinet-ansættelse påstået.")

    doc.save(path)
    print("written:", path)


if __name__ == "__main__":
    build(OUT)
