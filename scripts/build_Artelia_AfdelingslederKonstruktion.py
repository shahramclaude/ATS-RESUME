# -*- coding: utf-8 -*-
"""Artelia — Afdelingsleder, konstruktionsafdeling "Bæredygtighed & Design".

Dansk opslag -> dansk dokument. ÉN .docx med brev først, hårdt sideskift,
derefter CV. Én kolonne, ingen tabeller, ingen sidehoved/-fod. Rigtige
overskriftsstile (Heading 1/2) og rigtige punkttegnslister (List Bullet).

Stil: register "Klar til drift", åbning K (modstriden: lede ELLER
koordinere kan man ikke vælge imellem), struktur "De to spor"
(ledelsessporet · projektersporet) — 3/3 vs #493, ulogget. Undgår
Artelias tidligere A/Snitfladerne/Etaperne (#219/#238).

Brugerens svar23.12.2026: (1) PQ = JA (erfaring med PQ- og tilbudsarbejde
paastås, uden projektdetaljer); (2) konstruktionsfaget = AERLIG
håndtering: samarbejdspart fra installations-/entreprenørsiden, brænder
for ledelse og byggeriets fag, INGEN statik/konstruktør-paastande;
(3) INGEN årstal for byggeri-erfaring — bevis med konkrete projekter.
Bekræftet fra profil/master: BIM og Revit (05.12.2026), rådgivnings-/
konsulentprojekter uden detaljer (master478), egen teknisk rådgivning
ELOHVAC. MAA IKKE: "synergi" (staar i JD'et, BANNED), TRACE/LCA,
netværks-paastand, IQ/OQ/PQ i brevet (forveksles med prekvalifikation),
AB18, årstal8-10. Ingen em/en-streger som tegnsaetning; kulturudtryk
staar ordret; "ambitiøs" bruges aldrig.
"""
import os

from docx import Document
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output",
                   "Shahram_Ajloo_Artelia_AfdelingslederKonstruktion.docx")

NAME = "Shahram Ajloo"
CONTACT = ("+45 93 99 95 14 · ajlooshahram@gmail.com · "
           "linkedin.com/in/shahramajloo · Måløv")
CONTACT_CV = ("+45 93 99 95 14 · ajlooshahram@gmail.com · Måløv · "
              "linkedin.com/in/shahramajloo")
DATE = "23. december 2026"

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


def page_break(doc):
    p = doc.add_paragraph()
    p.add_run().add_break(WD_BREAK.PAGE)
    _widow(p)


def build():
    doc = Document()
    setup(doc)

    # ── BREV ──────────────────────────────────────────────────────────
    name_block(doc)
    para(doc, DATE, after=10, color=GREY)

    para(doc, "Artelia A/S", after=0)
    para(doc, "Att.: Dennis Cornelius Pedersen", after=0)
    para(doc, "Buddingevej 272 · 2860 Søborg", after=10)
    para(doc, "Kære Dennis Cornelius Pedersen,", after=8)

    # Åbning K: modstriden — lede eller koordinere kan man ikke vælge
    para(doc,
         "En afdelingsleder i projektering kan ikke vælge mellem at lede "
         "og at koordinere: strategien implementerer ikke sig selv, og "
         "projekterne koordinerer heller ikke sig selv, mens ugen går. De "
         "to mål løses kun sammen gennem den daglige praksis, og derfor "
         "søger jeg stillingen som afdelingsleder for konstruktionsafdeling "
         "i Artelia. I skriver, at en leder skal balancere "
         "ledelsesaktiviteter med den daglige koordinering, og den balance "
         "har jeg levet med i teams fra8 til25 mand gennem hele min "
         "karriere.")

    h2(doc, "Ledelsessporet")
    para(doc,
         "Et hold på cirka12 medarbejdere, der hver dag bidrager med "
         "ekspertise og engagement, kræver en leder, der skaber rammerne: "
         "jeg har ledet specialister i teams fra8 til25 mand, fra14 mand "
         "i ventilationsprojekter til25 specialister i Novo Nordisk, med1:1 "
         "og MUS med fagligt indhold, GROW og SBI som samtaleværktøjer og "
         "kompetencematricer, der viser, hvor de rette kompetencer skal "
         "bruges henne.")
    para(doc,
         "Strategien bliver til resultater gennem handleplaner, alle kan "
         "følge: OKR, målstyring og30-60-90-planer har jeg brugt til at "
         "oversætte retning til ugepraksis, og opfølgningen sker med "
         "tavlemøder, hvor afvigelser bliver fanget, inden de vokser. En "
         "kultur præget af samarbejde og videndeling, hvor alle arbejder "
         "mod fælles mål, er bygget af den slags rutiner, ikke af "
         "plakater.")
    para(doc,
         "Jeg inspirerer mennesker gennem hverdagen: en positiv og "
         "udviklende arbejdsplads opstår, når trivsel følges som en del "
         "af hverdagen, når udviklingssamtaler bliver holdt, også når det "
         "bliver travlt, og når der er rig mulighed for personlig "
         "udvikling for den, der griber den. Jeg har ledt konsulenter og "
         "leveret rådgivningsprojekter, og jeg har været rådgiver for "
         "kunderne i min egen virksomhed, så sparringen med specialister "
         "er velkendt.")

    h2(doc, "Projektersporet")
    para(doc,
         "Projekterne spænder fra nybyggeri til om- og tilbygning, og jeg "
         "kender byggets anden side: jeg kommer fra entreprenør- og "
         "driftssiden, hvor installationerne på el, ventilation og klima "
         "har været mit fag gennem14 mand i ventilationsprojekter,11 "
         "samtidige anlægsprojekter og37 CAPEX-projekter under "
         "idriftsættelse i en GMP-fabrik. Konstruktionsprojektering har "
         "jeg stået tæt på som samarbejdspart fra den anden side af samme "
         "projekter, og jeg har siden været rådgiver for egne kunder.")
    para(doc,
         "Erfaring med PQ- og tilbudsarbejde har jeg, og tilbudsgangen "
         "kender jeg fra begge sider: fra min egen beregning med margin "
         "for øje til udbud, hvor prisen skal kunne holdes hele vejen til "
         "aflevering. Afdelingen beskrives som kendetegnet ved høj "
         "faglighed, stærkt samarbejde og en innovativ tilgang til "
         "konstruktionsprojektering, og det er den kultur, jeg vil være "
         "med til at holde fast i, også når deadline presser.")
    para(doc,
         "Tværfaglig koordinering er bindeledet mellem to "
         "konstruktionsafdelinger, to HVAC-afdelinger og én el-afdeling "
         "i samme division, og jeg har siddet i de samme snitflader hele vejen: drift og "
         "vedligehold talte sammen hver dag i24/7-anlægget, og i Novo "
         "Nordisk samledes engineering, indkøb og anlæg om samme "
         "prioritering. Jeg er udadvendt, løsningsorienteret og "
         "entusiastisk, med gode kommunikations- og samarbejdsevner, og "
         "for mig er klar kommunikation ikke et tillæg men en del af "
         "jobbet: komplekse problemstillinger skal kunne forstås af både "
         "kunder og kolleger.")

    para(doc,
         "Det, jeg søger, er en arbejdsplads, hvor frihed under ansvar er "
         "en kerneværdi, og hvor trivsel, samarbejde og arbejdsforhold "
         "prioriteres højt, præcis som I skriver det. I lægger vægt på "
         "bæredygtighed og optimalt design i alle projekter og "
         "konstant søger at forbedre metoder og resultater gennem "
         "gode og effektive løsninger, og det er den retning, jeg vil "
         "bidrage til fra første uge. Et stærkt fagligt netværk med "
         "engagerede og kompetente kollegaer finder man i Artelia, og "
         "det interne Akademi med kurser i ledelse og projektstyring er "
         "præcis den type ramme, jeg selv arbejder med. Fristen er snarest muligt, "
         "og jeg ser frem til samtalen.")

    # ── CV ────────────────────────────────────────────────────────────
    page_break(doc)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")
    para(doc,
         "Jeg søger som afdelingsleder for konstruktionsafdeling, fordi "
         "ledelse og byggeriets projekter er de to spor, jeg har levet af "
         "i hele min karriere: at skabe rammerne for specialister og at "
         "få projekter fra første krav til aflevering og ibrugtagning. "
         "Projekter og mennesker har jeg ledet i teams fra8 til25 mand, "
         "jeg står med fuldt P&L og tilbud i min egen virksomhed, og "
         "teknik, forretning og drift hænger sammen i min baggrund: "
         "elteknik og elautoriseret maskinmester, driftsleder i24/7-miljø "
         "og teknisk direktør med ansvar for både tilbud og bundlinje. "
         "Jeg kommer fra entreprenør- og driftssiden, har været rådgiver "
         "for egne kunder og har praktisk erfaring med BIM og Revit, og "
         "jeg er udadvendt, løsningsorienteret og entusiastisk med gode "
         "kommunikations- og samarbejdsevner.")

    h1(doc, "Opgaver og løsninger")
    bullet(doc,
           "Ledelse og udvikling af medarbejdere, sikring af de rette "
           "kompetencer og skabelse af en positiv og udviklende "
           "arbejdsplads. Beviset er teams fra8 til25 mand gennem hele "
           "karrieren, fra14 mand i ventilationsprojekter og12 teknikere "
           "i Teheran til25 specialister i Novo Nordisk, med1:1, MUS, "
           "kompetencematricer og arbejdsmiljø opfulgt som en del af "
           "hverdagen.")
    bullet(doc,
           "Udarbejdelse af handleplaner ud fra en meddefineret strategi "
           "og sikring af implementering for at skabe langsigtede "
           "resultater. Strategi blev til ugepraksis gennem OKR og "
           "målstyring i min egen virksomhed,30-60-90-planer for nye "
           "forløb og PDCA-programmer med målt effekt, herunder40 "
           "procent lavere energiomkostninger i Novo Nordisk.")
    bullet(doc,
           "Projektledelse på udvalgte projekter samt central rolle i "
           "koordineringen og udarbejdelsen af PQ'er og tilbud. PQ og "
           "tilbud har jeg arbejdet med gennem tilbudsgange med beregning "
           "og margin for øje, og projektledelsen sidder i37 samtidige "
           "anlægs- og CAPEX-projekter af2 til10 mio. kr. samt entrepriser "
           "med KS og aflevering.")
    bullet(doc,
           "Tværfaglig koordinering på tværs af "
           "byggeri-konstruktionsafdelingerne som vigtig brik i "
           "samarbejdet. Tværs er hverdagen: drift og vedligehold talte "
           "sammen dagligt i24/7-anlægget hos Biofos, engineering, indkøb "
           "og anlæg samledes om samme månedsrapport i Novo Nordisk, og "
           "installationerne forbinder fagene i hvert byggeri.")
    bullet(doc,
           "Daglig ledelse balanceret med koordinering af projekter og "
           "medarbejdere. Dagen balanceres mellem tavlemøder,1:1 og "
           "koordinering af underentreprenører på skiftende "
           "byggepladser, og prioriteringen sker synligt, så både "
           "medarbejdere og projekter ved, hvad der vinder denne uge.")
    bullet(doc,
           "Ledelseserfaring og evne til at inspirere mennesker "
           "gennem hverdagen. Inspiration sker gennem fælles gennemgange, "
           "Standard Work og fejldiagnose sammen med folkene, ikke "
           "gennem memos: jeg har ledt konsulenter og stået med "
           "udviklingssamtaler, der blev holdt, også når hverdagen var "
           "travl.")
    bullet(doc,
           "Erfaring indenfor byggeriområdet med projektledelse fra "
           "byggets projekter. Byggeriets projekter er mine fra "
           "indersiden: entrepriser på el-, ventilation- og klimaanlæg,11 "
           "samtidige anlægsprojekter hos Ventek-Air og37 CAPEX-projekter "
           "under idriftsættelse i Novo Nordisk, alle med aflevering som "
           "mål.")
    bullet(doc,
           "Godt overblik over projekteringsfaser og flair for kritiske "
           "elementer i projekter fra start til ibrugtagning. "
           "Projekteringsfaserne kender jeg fra den tekniske side: krav "
           "og design lukkes først, når driften kan overtage, og "
           "FAT/SAT samt idriftsættelse i Novo Nordisk lærte mig, hvor de "
           "kritiske elementer typisk gemmer sig.")
    bullet(doc,
           "Erfaring med PQ- og tilbudsarbejde. Grundlaget er egne "
           "tilbudsgange med beregning, materialestyring og "
           "underentreprenører i ELOHVAC og Ventek-Air, hvor tilbuddet "
           "skulle holde hele vejen til aflevering uden at slide på "
           "kvaliteten.")
    bullet(doc,
           "Udadvendt, løsningsorienteret og entusiastisk med gode "
           "kommunikations- og samarbejdsevner. Kommunikationen er øvet "
           "på direktions- og bestyrelsesniveau og over for håndværkere, "
           "der skal bruge beslutningen samme dag, på dansk og engelsk, "
           "og løsningsorientering er målt på, at tingene blev afleveret.")
    bullet(doc,
           "Lyst til at bidrage til afdelingens og virksomhedens "
           "udvikling. Udviklingen sker i begge ender: virksomhedens "
           "gennem handleplaner og ledelsesarbejdet, og min egen gennem "
           "certificeringer som PRINCE2 og en elautoriseret maskinmester, "
           "der blev taget ved siden af fuldtidsarbejdet.")
    bullet(doc,
           "Lede et team på cirka12 medarbejdere med "
           "konstruktionsingeniører, certificerede statikere i alle "
           "klasser, projektledere, BIM-operatører og kompetencechefer. "
           "Størrelsen kender jeg:8 til25 medarbejdere i teams med meget "
           "forskellige fagligheder, fra elektrikere og lærlinge til "
           "specialister i GMP-miljø, placeret efter erfaring og "
           "udviklingsbehov med kompetencematricer som redskab.")
    bullet(doc,
           "Tæt samarbejde i forretningsenhedens og divisionens "
           "ledelsesteam på tværs af konstruktions-, HVAC- og "
           "el-afdelinger. Snitfladerne er vante: installationerne er "
           "bindeledet mellem konstruktion, HVAC og el i hvert projekt, "
           "og i Novo Nordisk samledes engineering, indkøb og anlæg om "
           "samme prioritering og samme månedsrapport.")
    bullet(doc,
           "Vægt på bæredygtighed og optimalt design i alle projekter "
           "med konstant forbedring af metoder og resultater. "
           "Bæredygtighed har jeg leveret som målbar effekt med40 "
           "procent lavere energiomkostninger gennem et PDCA-program, og "
           "effektive løsninger er Standard Work-gennemgange, hvor "
           "unødvendige trin blev taget væk.")
    bullet(doc,
           "Høj faglighed, stærkt samarbejde og en innovativ tilgang til "
           "konstruktionsprojektering. Fagligheden er dokumenteret "
           "gennem25 specialister ledet under GMP/FDA/EMA uden kritiske "
           "afvigelser, samarbejdet gennem daglig koordinering på "
           "byggepladser, og den innovative side gennem AI-værktøjer med40 "
           "procent produktivitetsløft i tilbudsgangen.")
    bullet(doc,
           "En kultur præget af samarbejde og videndeling, hvor alle "
           "arbejder mod fælles mål. Samarbejdet og videndelingen er "
           "bygget af tavlemøder, fælles gennemgange og1:1 med fagligt "
           "indhold, og de fælles mål blev målt måned for måned i "
           "månedsrapporter, alle kunne læse.")

    h1(doc, "Erfaring")
    job(doc, "Data Power Consultant ApS · København",
        "CTO for AI-afdelingen og elautoriseret maskinmester, ansvarlig "
        "for el-teknik og ventilation · 2024 – nu (sideløbende "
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
           "Kundeløsninger med LLM-API'er og AI-agenter fra "
           "proceskortlægning til produktionssat løsning, med måling på, "
           "om løsningen blev brugt i kundens hverdag.")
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
           "sideløbende organisationer; ELOHVAC kørte uafbrudt gennem "
           "hele perioden.")

    job(doc, "ELOHVAC ApS · København",
        "Ejer, teknisk direktør og elautoriseret maskinmester · maj 2023 "
        "– nov. 2026 (virksomheden lukket)")
    bullet(doc,
           "Entreprise- og projektstyring på el-, ventilations- og "
           "klimaanlæg med tilbud og beregning, planlægning, "
           "materialestyring, underentreprenører, KS og "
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

    job(doc, "Novo Nordisk A/S · Kalundborg og Bagsværd",
        "Senior idriftsættelsesingeniør og projektleder, elsystem · nov. "
        "2022 – jul. 2024")
    bullet(doc,
           "37 samtidige anlægs- og CAPEX-projekter af2 til10 mio. kr. "
           "pr. styk: fremdrift, økonomi, risici og ressourcer sammen med "
           "engineering, indkøb og anlæg.")
    bullet(doc,
           "Tværfaglig ledelse af25 specialister; FAT/SAT og IQ/OQ/PQ "
           "under GMP/FDA/EMA uden kritiske afvigelser ved aflevering.")
    bullet(doc,
           "40 procent lavere energiomkostninger via PDCA-program, SAP "
           "ERP til økonomi, aktiv og omkostning og månedsrapportering til "
           "ledelse og bygherre.")
    bullet(doc,
           "El-tekniske anlæg med tavler og styring, UPS, ABA/ABV og PDS; "
           "fejlfinding med A3,5xHvorfor og Ishikawa.")

    job(doc, "Ventek-Air · København",
        "Projekt- og værkstedsleder · jan. 2022 – nov. 2022")
    bullet(doc,
           "Ledelse af14 mand i ventilationsprojekter med IT-systemer til "
           "opgavestyring og fakturering i hverdagen.")
    bullet(doc,
           "11 samtidige anlægsprojekter af2 til10 mio. kr. fra "
           "specifikation til formel aflevering med daglig ledelse af et "
           "14-mands team og styring af kapacitet og fremdrift.")
    bullet(doc,
           "Udbud og tilbud, underentreprenører, aftalegrundlag, "
           "sikkerhedsdokumentation og afleveringspakker; daglige "
           "tavlemøder og flaskehalsanalyser.")

    job(doc, "Biofos (Lynetten) · København",
        "Vedligeholdelses- og driftsleder · aug. 2017 – jan. 2022")
    bullet(doc,
           "Kritisk el- og mekanisk drift24/7 med pumper, HVAC, "
           "højspændingstavler og SCADA: oppetid, forebyggende "
           "vedligehold og akut fejlfinding.")
    bullet(doc,
           "5S, Standard Work og PDCA på værksted og lager med "
           "reservedelsflow og lagerstyring.")
    bullet(doc,
           "Skifteholdsdrift med sikkerhedsdisciplin: LOTO, "
           "risikovurdering, APV og nærved-hændelser.")

    job(doc, "ARJ Engineering · Teheran",
        "Elektromekaniker og produktionsteamleder · dec. 2003 – mar. 2010")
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
    bullet(doc, "Elautoriseret maskinmester (LV/MV/HV) · "
                "Sikkerhedsstyrelsen · maj 2023")
    bullet(doc, "B.Tech (EQF6), teknologiledelse og maskinteknik · "
                "Copenhagen School of Marine Engineering & Technology "
                "Management · 2017–2022 · karakter7,6/12")
    bullet(doc, "El- og maskinteknisk design, elteknik (EQF6) · "
                "Tehran Technical University · januar1999 – "
                "december2003")
    bullet(doc, "Køleteknik og klimaanlæg (AMU) · Mercantec ·2021")
    bullet(doc, "HF med matematik og fysik · VUC ·2012–2017")
    bullet(doc, "STCW: vagt i maskinrummet, udpegede "
                "sikkerhedsopgaver, skibssikkerhedsofficer, "
                "sikkerhedsbevidsthed og tankskib · Søfartsstyrelsen · "
                "2021–2023")
    bullet(doc, "PRINCE2: certificeret projektleder · AXELOS/PeopleCert")

    h1(doc, "Kompetencer")
    h2(doc, "Ledelse og metoder")
    para(doc,
         "Afdelingsleder · konstruktionsafdeling · tværfaglig koordinering "
         "· situationsbestemt ledelse (SLII) · MUS og1:1 · GROW · SBI · "
         "OKR · RACI · matrixledelse · kompetencematricer · tavlemøder · "
         "30-60-90-dages plan · Lean · Six Sigma · DMAIC ·5S · PDCA · "
         "Standard Work · PRINCE2",
         after=4)
    h2(doc, "Byggeri og projektering")
    para(doc,
         "PQ- og tilbudsarbejde · udbud og tilbud · entreprisestyring · "
         "KS og aflevering · underentreprenører · projekteringsfaser til "
         "ibrugtagning · BIM og Revit · IT-systemer til opgavestyring og "
         "fakturering · idriftsættelse (FAT/SAT) · ventilation og "
         "klimaanlæg · el-tekniske anlæg",
         after=4)
    h2(doc, "Energi og bæredygtighed")
    para(doc,
         "Energioptimering og alle emner i energi (komfort, luftkvalitet, "
         "bygningers ydeevne) · køleteknik · solceller · batterier · "
         "ladestandere · varmepumpe · ABA/ABV · SCADA · anlæg i "
         "drift24/7 · PDCA-forløb med målt effekt",
         after=4)
    h2(doc, "Forretning og styring")
    para(doc,
         "Fuldt P&L-ansvar · tilbud og beregning · månedsrapportering og "
         "KPI-dashboards · Power BI · SAP ERP · Monte Carlo og "
         "risikomodellering",
         after=4)
    h2(doc, "Sprog")
    para(doc,
         "Dansk (modersmål) · Engelsk (professionelt) · Persisk "
         "(modersmål)",
         after=4)

    cp = doc.core_properties
    cp.title = "Ansøgning: Afdelingsleder konstruktionsafdeling · Artelia"
    cp.author = "Shahram Ajloo"
    cp.keywords = ("Afdelingsleder; konstruktionsafdeling; Artelia; "
                   "projektering; PQ; tilbud; bæredygtighed; BIM; "
                   "personaleledelse")

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    doc.save(OUT)
    print("written:", OUT)


if __name__ == "__main__":
    build()
