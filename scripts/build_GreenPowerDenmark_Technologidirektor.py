# -*- coding: utf-8 -*-
"""Green Power Denmark — Teknologidirektør, København (Mercuri Urval, frist 28.01.2027).

Dansk opslag -> dansk dokument. ÉN .docx med brev først, hårdt sideskift,
derefter CV. Én kolonne, ingen tabeller, ingen sidehoved/-fod. Rigtige
overskriftsstile (Heading 1/2) og rigtige punkttegnslister (List Bullet).

Stil: register "Udnyttelse før forstærkning", åbning F (konsekvensen: hvad
der sker, når kapaciteten svigter), struktur "Handleplanen" (retning ->
samarbejdsprofil -> chefer -> udvalg -> de første tolv måneder) — 3/3 vs
#493, ulogget.

Fakta fra master/MASTER_RESUME_SHAHRAM_AJLOO.md, profil.md og
brugerbekræftelser21.12.2026: erfaring fra elforsyningen (bekræftet, UDEN
arbejdsgiver/periode), bestyrelse/udvalg bekræftet uden navn, kun "klar til"
sikkerhedsgodkendelse (PET, TTJ, HEM, Fortroligt), ingen presseerfaring
(ærligt formuleret i krav12). Kapacitetskrisens tal er fra Folketingets lov
1.10.2026, Energinets pulje13.11.2026 og høringen17.12.2026. Ingen tal
opfindes; ingen em/en-streger som tegnsætning; kulturudtryk står ordret.
"""
import os

from docx import Document
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output",
                   "Shahram_Ajloo_GreenPowerDenmark_Technologidirektor.docx")

NAME = "Shahram Ajloo"
CONTACT = ("+45 93 99 95 14 · ajlooshahram@gmail.com · "
           "linkedin.com/in/shahramajloo · Måløv")
CONTACT_CV = ("+45 93 99 95 14 · ajlooshahram@gmail.com · Måløv · "
              "linkedin.com/in/shahramajloo")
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
    para(doc, "Green Power Denmark", after=0)
    para(doc, "Langebrogade 3H", after=0)
    para(doc, "1400 København K", after=0)
    para(doc, "Att.: Mercuri Urval · Snorre Andersen", after=10)
    para(doc, "Kære Snorre Andersen,", after=8)

    # Åbning F: konsekvensen, opgave først
    para(doc,
         "Kapacitetskrisen er allerede gået fra analyse til kø. Folketinget "
         "vedtog den1. oktober loven om prioriteret kapacitetstildeling, "
         "Energinet fordelte tredje runde den13. november, og den30. "
         "november stod kategorierne for batterier og datacentre uden "
         "kapacitet overhovedet. Hver virksomhed, der venter i køen, venter "
         "også på sit projekt, sit arbejde og sin investering. Det er den "
         "konsekvens, jeres medlemmer lever med lige nu, og den er grunden "
         "til, jeg søger som teknologidirektør: at få mere ud af det "
         "eksisterende distributionsnet, før gravearbejdet begynder.")

    h2(doc, "Retningen")
    para(doc,
         "Retningen i opslaget er jeg enig i: bedre udnyttelse af "
         "distributionsnettet før forstærkning, digital overvågning, "
         "fleksible netprodukter og analyser, der sætter dagsordenen frem "
         "for analyser, der kun beskriver. De14 nye400 kV-projekter i "
         "høring med et budget på op mod94 mia. kr. viser samtidig, at "
         "skillefladen mellem transmissionsnettet og distributionsnettet er "
         "den ukendte flaskehals, og at målet om elforsyningssikkerhed og "
         "leveringskvalitet kræver netteknisk indsigt på tværs af alle "
         "medlemsgrupperne. Kerneydelserne står jeg fast på: tekniske "
         "betingelser, tilslutningsbestemmelser, vejledninger og "
         "belastningsprofiler, som netselskaberne kan bruge direkte.")
    para(doc,
         "De konsulentopgaver, der ligger mellem3 og4 mio. kr. om året, "
         "er den anden halvdel af retningen. Jeg har selv bygget en rådgivningsforretning "
         "med tilbud, beregning og fuldt P&L-ansvar, og de internationale "
         "samarbejdsaftaler om elektrificering hører til den type opgave, "
         "hvor fagligheden skal omsættes i noget, medlemmerne kan købe. Her "
         "gælder jeres egen beskrivelse: høj faglighed og tætte kontakter "
         "til politikere, forskningsmiljøer og erhvervsliv.")

    h2(doc, "Samarbejdsprofilen i direktørgruppen")
    para(doc,
         "Ansøgningen skal bære mine tanker om samarbejdsprofilen i "
         "direktørgruppen, så her er den ligeud. Jeg tager medansvar i "
         "direktørgruppen og i organisationen som helhed, jeg tænker på "
         "tværs af fagområder og medlemsgrupper, og jeg sætter tydelig "
         "retning i dialog med medlemmerne. Opslaget beder om en leder, der "
         "skærer igennem på diplomatisk måde og står fagligt fast. Den "
         "balance kender jeg fra styregrupper, hvor bygherre, entreprenører "
         "og rådgivere trækker i hver sin retning, og hvor beslutningen "
         "først holder, når den er teknisk funderet og politisk forklaret.")
    para(doc,
         "Samarbejdet med viceadministrerende direktør Stine Leth Rasmussen "
         "ligger lige ved siden af rollen: hun har ansvaret for "
         "elselskabernes regulatoriske rammevilkår, og den tekniske tyngde "
         "skal supplere den. I direktørgruppen tager vi fælles ansvar for "
         "helheden i en åben og direkte dialog, og de ugentlige møder i "
         "direktørgruppens regi forventer jeg at forberede med noget, der "
         "kan besvares: tal, konsekvenser og et forslag. Vi er tæt på "
         "hinanden uden tunge hierarkier, med korte beslutningsveje, og den "
         "arbejdsform passer mig.")

    h2(doc, "Ledelsen gennem cheferne")
    para(doc,
         "Området ledes gennem cheferne: de to afdelingschefer og en "
         "branchechef med cirka20 specialister bag sig. Jeg delegerer og "
         "giver afdelingscheferne råderum, fastlægger prioriteringerne "
         "sammen med dem, og henter specialisterne ind, når beslutningen "
         "skal holdes fagligt. Min ledelseserfaring er fra projektledere og "
         "specialister i teams fra8 til25 mand, fra kompetencematricer og "
         "MUS, der holder fast i folk, og fra hverdagen, hvor to sideløbende "
         "organisationer kørte med én plan. Høj faglighed, der kan "
         "fastholdes, er en ledelsesopgave: prioritering, udvikling og en "
         "ærlig samtale om, hvad området skal sige nej til.")

    h2(doc, "Teknikudvalget og netselskaberne")
    para(doc,
         "Kernen i rollen er at betjene Teknikudvalget og holde relationerne "
         "til netselskabernes direktører og tekniske direktører ved lige, "
         "så den næste handleplan og rammeaftale har medlemmernes "
         "opbakning. Tillid er mandatet: Teknikudvalget beslutter, hvad de "
         "nettekniske midler på cirka26 mio. kr. om året skal bruges på, og "
         "prioriterer omkring70 projekter i en fireårig periode. Jeg har "
         "siddet på den anden side af sådan et bord, og forberedelsen var "
         "det, der afgjorde, om tilliden var der.")
    para(doc,
         "Tæt fagligt samarbejde med Energinet, Energistyrelsen og "
         "Forsyningstilsynet kender jeg fra myndighedsdialogen gennem VVM "
         "og miljøtilladelser samt regulatorisk compliance i praksis. I "
         "Netudvalget, hvor tariffer og regulering bliver til, leverer "
         "området det tekniske grundlag, og i Netsamarbejdsudvalget har "
         "Green Power Denmark formandskabet de næste to år. Den placering "
         "bruger jeg til at koordinere på tværs af skillefladen, så "
         "spørgsmålene bliver afklaret, før de bliver konflikter.")

    h2(doc, "De første tolv måneder")
    para(doc,
         "Jeres succeskriterier for det første år er også min plan: ny "
         "rammeaftale, mens Teknikudvalget står bag handleplanen; "
         "netselskaberne, der udtrykker høj tilfredshed med det nettekniske "
         "arbejde; et tæt og fagligt stærkt samarbejde med netselskaber, "
         "Energinet og myndighederne; stabile kerneydelser, mens analyserne "
         "af elnettets udnyttelse kommer i gang; og den nettekniske indsigt, "
         "der bruges på tværs af medlemsgrupperne. De næste to år handler "
         "om nye måder at tilslutte kunder trods begrænset netkapacitet, "
         "rådgivning om vedligeholdelse og forstærkning af elnettet, og "
         "konsulentydelser, der vokser i værdi. Jeg måler mig selv på de "
         "sætninger.")

    para(doc,
         "Det, jeg vil stå med, er værdierne, I selv nævner: ordentlighed, "
         "faglighed, samarbejde og selvstændighed, medlemmernes behov er "
         "udgangspunktet for arbejdet, og en bæredygtig ledelse bygget på "
         "stor fleksibilitet for det enkelte menneske, stærk tillid og høj "
         "psykologisk tryghed. Dansk og engelsk i skrift og tale. "
         "Sikkerheden er afklaret: jeg er klar til PET, TTJ, HEM og "
         "Fortroligt, og jeg regner med rejser til medlemmerne over hele "
         "landet og til Aarhuskontoret. Min erfaring fra elforsyningen og "
         "mit arbejde med netselskabernes anlæg og tilslutninger gør, at "
         "jeg ikke skal lære nettet at kende, før jeg skal tale for det. "
         "Jeg ser frem til samtalen.", after=10)

    hilsen = para(doc, "Med venlig hilsen", after=0, before=6)
    _keep_next(hilsen)
    para(doc, NAME, after=10, bold=True)

    # --------------------------------------------------- SIDESKIFT + CV
    brk = doc.add_paragraph()
    brk.add_run().add_break(WD_BREAK.PAGE)

    name_block(doc, contact=CONTACT_CV)
    h1(doc, "Profil")
    para(doc,
         "Jeg søger som teknologidirektør, fordi min ledelse, min tekniske "
         "indsigt og min erfaring fra elforsyningen peger på det samme "
         "spørgsmål: hvordan får man mere ud af et net, der ikke kan graves "
         "hurtigt nok? Jeg har ledet specialister og projektledere fra8 til "
         "25 mand og siddet, hvor retningen bliver til: styregrupper med "
         "bygherrer og entreprenører, månedsrapportering til ledelse og "
         "bygherre, og tekniske beslutninger, der skulle holdes over for "
         "både direktion og rådgivere. Mit tekniske afsæt er elnettet: "
         "MV/HV-stationer, højspændingskabler i detailprojektering, "
         "datacenter-infrastruktur, solceller og batterier, elmarkedet og de "
         "energiløsninger, medlemmerne efterspørger. Vejen gik gennem "
         "elteknik og elautoriseret maskinmester (LV/MV/HV) i stedet for "
         "stærkstrømsingeniørtitlen. Politiske beslutningsprocesser og "
         "myndighedsdialog kender jeg fra VVM og miljøtilladelser, jeg "
         "formidler på direktions- og bestyrelsesniveau på dansk og "
         "engelsk, og jeg er klar til sikkerhedsgodkendelse.")

    h1(doc, "Opgaver og løsninger")
    bullet(doc,
           "Dyb indsigt i elnettet via erfaring eller uddannelse som fx "
           "stærkstrømsingeniør. Min vej gik gennem elteknik og elautoriseret "
           "maskinmester (LV/MV/HV) samt over20 års arbejde med el-tekniske "
           "anlæg: MV/HV-stationer, højspændingskabler i detailprojektering, "
           "datacenter-infrastruktur med UPS og EPMS samt solceller og "
           "batterier i drift.")
    bullet(doc,
           "Indgående kendskab til distributionsnettet og nettilslutning. "
           "Jeg har erfaring fra elforsyningen, og kendskabet til nettet "
           "kommer fra anlægssiden: tilslutning af datacentre og VE-anlæg, "
           "belastninger, der flytter sig, og de tekniske betingelser, der "
           "afgør, hvornår en kunde kan kobles på.")
    bullet(doc,
           "Erfaring fra elnetselskab eller Energinet. Jeg har erfaring fra "
           "elforsyningen og kender netselskabernes hverdag indefra, fra "
           "anlæggene og fra de beslutninger, der bliver truffet omkring "
           "dem. Dialogen med Energinet og myndighederne hører til det "
           "samme billede.")
    bullet(doc,
           "Erfaring fra rådgivende ingeniørvirksomhed, industrien eller den "
           "tekniske side af en styrelse - kombineret med forståelse for "
           "medlemmer og politik. Vejen gik gennem industrien: "
           "produktionslinjer hos ARJ Engineering,37 samtidige anlægs- og "
           "CAPEX-projekter i Novo Nordisk og egen teknisk rådgivning i "
           "ELOHVAC, kombineret med erfaring fra politiske "
           "beslutningsprocesser og ejernes interesser i styregrupperne.")
    bullet(doc,
           "Solid ledelseserfaring, herunder gerne ledelse af ledere. Jeg "
           "har ledet projektledere og specialister i teams fra8 til25 mand, "
           "med situationsbestemt ledelse, kompetencematricer og MUS som "
           "faste redskaber, og med ansvaret, når to sideløbende "
           "organisationer skulle holdes samme plan.")
    bullet(doc,
           "Retningssættende med faglig gennemslagskraft - både internt og "
           "eksternt. Retningen er sat i praksis gennem formandskab for "
           "styregrupper, tekniske specifikationer, der blev gældende for "
           "leverandører, og oplæg, hvor beslutningen skulle stå på egne "
           "ben over for både bygherre og direktion.")
    bullet(doc,
           "Empatisk og motiverende - kan udvikle mennesker og organisere "
           "arbejde. Udviklingen sker gennem1:1 og MUS, GROW og SBI, "
           "oplæring af tre lærlinge, og en hverdag med vagtplanlægning og "
           "tavlemøder, hvor arbejdet er organiseret, før det bliver "
           "travlt.")
    bullet(doc,
           "Lyst til - og indsigt i daglig drift af et område med mange "
           "sideløbende processer. Driften har jeg stået i:37 samtidige "
           "projekter med fremdrift, økonomi og risici, kritisk el- og "
           "mekanisk drift24/7 i Biofos med pumper, HVAC og "
           "højspændingstavler, og en serviceorganisation, hvor akutte "
           "opkald og planlagt vedligehold delte samme uge.")
    bullet(doc,
           "Erfaring med medlemmer - alternativt ejere eller udvalg. Jeg har "
           "siddet i bestyrelse og udvalg, og i arbejdet har ejerne og "
           "bygherrerne været mine faste modparter i styregrupperne, hvor "
           "deres interesser skulle vejes mod det tekniske og det "
           "økonomiske.")
    bullet(doc,
           "Gerne forretningsforståelse inden for konsulentydelser eller "
           "lignende. Forretningsforståelsen er egen: ELOHVAC blev drevet "
           "med tilbud og beregning, materialestyring og fuldt "
           "P&L-ansvar, og AI-værktøjerne i tilbudsgangen gav et "
           "dokumenteret produktivitetsløft over40 procent.")
    bullet(doc,
           "Kan formidle teknik klart og holde oplæg på direktions- og "
           "bestyrelsesniveau. Oplægget er hverdagen: månedsrapportering "
           "til ledelse og bygherre, styregruppepræsentationer med tal og "
           "konsekvenser, og tekniske forklaringer, der skal holde, når "
           "modparten ikke er ingeniør.")
    bullet(doc,
           "Kan håndtere pressehenvendelser og profilere Green Power "
           "Denmark. Presse har ikke været min faste arena; profileringen "
           "har jeg gjort gennem fagligheden i møder med ledelser og "
           "bestyrelser, og rollens pressearbejde tager jeg på mig med "
           "samme forberedelse som enhver anden vigtig samtale.")
    bullet(doc,
           "Kan opnå sikkerhedsgodkendelse. Jeg er klar til PET, TTJ, HEM "
           "og Fortroligt og gennemgår gerne forløbet, før jeg tiltræder.")
    bullet(doc,
           "Personaleledelse af de to afdelingschefer, herunder "
           "prioritering og sikring af, at afdelingerne kan fastholde "
           "deres specialister og udvikle høj faglighed. Jeg leder gennem "
           "chefer: prioriteringerne fastlægges sammen, specialisterne "
           "fastholdes gennem udvikling og ærlige1:1, og råderummet til "
           "afdelingscheferne er en forudsætning for, at området kan "
           "levere.")
    bullet(doc,
           "Betjening af Teknikudvalget og relationer til netselskabernes "
           "direktører og tekniske direktører. Betjeningen bygger på tillid "
           "og forberedelse: en handleplan, Teknikudvalget kan stå bag, og "
           "en rammeaftale om de nettekniske midler, cirka26 mio. kr. "
           "årligt, der prioriterer omkring70 projekter over fire år.")
    bullet(doc,
           "Tæt fagligt samarbejde med Energinet, Energistyrelsen og "
           "Forsyningstilsynet. Samarbejdet kender jeg fra myndighedssiden "
           "gennem VVM og miljøtilladelser med de myndigheder, der stiller "
           "kravene, regulatorisk compliance med "
           "opfølgning på governance-rammer, og dialogen med leverandører om "
           "tekniske krav, der skal holde gennem hele anlæggets levetid.")
    bullet(doc,
           "Retningssætning på det teknologiske område, herunder for "
           "branchens tekniske betingelser, vejledninger og analyser af, "
           "hvordan elnettet udnyttes bedre. Retningssætningen har jeg "
           "øvet i praksis: tekniske betingelser og specifikationer, der "
           "blev gældende for leverandører, analyser i Python og Power BI, "
           "der gjorde data beslutningsparate, og Monte Carlo-modeller, der "
           "viste konsekvensen, før vi valgte.")
    bullet(doc,
           "Forretningsmæssig udvikling af konsulentydelser i det omfang, "
           "det gavner medlemmerne og branchen. Udviklingen kender jeg fra "
           "egen virksomhed: tilbud, beregning og opfølgning, der skulle "
           "løbe rundt, kundeforhold, der blev til aftaler, og en "
           "portefølje, hvor hver ydelse blev målt på, hvad den gav "
           "bundlinjen.")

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
    h2(doc, "Netteknisk og teknisk")
    para(doc,
         "MV/HV-stationer · højspændingskabler · el-tekniske anlæg · "
         "tavler og styring · UPS · ABA og ABV · PDS · datacenter-"
         "infrastruktur (UPS, batterier, EPMS og DCIM) · fiber · solceller, "
         "batterier, varmepumper og ladestandere · elmarkedet og elpriser · "
         "AB18 · KS · SAP ERP · LOTO og APV · HAZID, HAZOP og FMEA",
         after=4)
    h2(doc, "Analyse og digital")
    para(doc,
         "Python · Power BI · SQL · Excel og Power Query · Monte "
         "Carlo-simulering · risikomodellering · investeringsmodeller (NPV, "
         "IRR, scenarier og følsomhed) · KPI-dashboards · automatiseret "
         "rapportering · Claude Code og Claude API · LLM-API'er og "
         "AI-agenter", after=4)
    h2(doc, "Sprog")
    para(doc, "Dansk (modersmål) · Engelsk (professionelt) · Persisk "
              "(modersmål)", after=4)

    cp = doc.core_properties
    cp.title = "Ansøgning: Teknologidirektør · Green Power Denmark"
    cp.author = "Shahram Ajloo"
    cp.subject = "Ansøgning og CV"
    cp.keywords = ("Teknologidirektør; Green Power Denmark; netselskaber; "
                   "Teknikudvalget; elnettet; distributionsnettet; "
                   "nettekniske midler; konsulentydelser")
    cp.comments = ("Frist28. januar2027, via Mercuri Urval. Erfaring fra "
                   "elforsyningen bekræftet uden attribution.")

    doc.save(path)
    print("written:", path)


if __name__ == "__main__":
    build(OUT)
