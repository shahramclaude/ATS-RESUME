# -*- coding: utf-8 -*-
"""Newsec — Team Lead / Teamleder Energy Management (Property Asset Management).

Dansk opslag -> dansk dokument. ÉN .docx med brev først, hårdt sideskift,
derefter CV. Én kolonne, ingen tabeller, ingen sidehoved/-fod. Rigtige
overskriftsstile (Heading 1/2) og rigtige punkttegnslister (List Bullet).

Stil: register "Rammerne før resultaterne", åbning C (stedet: kl.08.00 ved
tavlen, hvor syv specialisters uge afgøres), struktur "Mennesker, kunder og
team" (JD'ets egen overskrift: ansvar for mennesker, kunder og udvikling)
— 3/3 vs #493, ulogget.

Fakta fra profil.md/master + brugerbekræftelser 21.–22.12.2026 og svar
22.12.2026: ALLE fire energiteknologier må nævnes (solceller, batterier,
varmepumper, ladestandere — brugerbekræftet svar "alle_fire"); Dalux FM
må nævnes (en linje, ingen workflows); ESG (CSRD, GHG-protokol, scope1,2,3)
UBUNDET — ingen arbejdsgiver, periode eller branche; INGEN MTH-nævnelse;
"alle emner i energi" siden2003; ventilation solid; ingen tal ud over
dokumenterede (−40 % energi, +40 % AI,37x2-10 mio., teams8-25, P&L).
Ingen pendlingspåstand (kun Avedøre/Skærbæk er bekræftet). Ingen em/en-
streger som tegnsætning; kulturudtryk står ordret; "ambitiøs" bruges aldrig.
"""
import os

from docx import Document
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output",
                   "Shahram_Ajloo_Newsec_TeamLeadEnergyManagement.docx")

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

    para(doc, "Newsec Property Asset Management Denmark A/S", after=0)
    para(doc, "Att.: Sine Kallesteup Sørensen", after=0)
    para(doc, "Lyngby Hovedgade 4 · 2800 Kongens Lyngby", after=10)
    para(doc, "Kære Sine Kallesteup Sørensen,", after=8)

    # Åbning C: stedet — kl.08.00 ved tavlen
    para(doc,
         "Kl. 08.00 ved tavlen bliver syv specialisters uge afgjort: "
         "kundens deadline, det nye krav og kapaciteten trækker hver sin "
         "vej, og valget er teamlederens. Det er det sted, hvor et ESG-krav "
         "i en ejendomsportefølje bliver til noget, kunden kan måle, og "
         "derfor søger jeg stillingen som teamleder for Energy Management "
         "hos Newsec. I skriver, at det vigtigste er en leder, der kan "
         "skabe resultater gennem andre, og at opgaven er at skabe "
         "rammerne for, at teamets specialister kan lykkes. Det er "
         "præcis den opgave, jeg har levet af i hele min karriere.")

    h2(doc, "Menneskerne")
    para(doc,
         "Resultater sammen med andre er jobbet i sin kerne, og rammerne "
         "før resultaterne er tydelig retning, synlig prioritering og en "
         "leder, der er nærværende, når det bliver svært. Jeg har ledet "
         "specialister i teams fra8 til25 mand gennem hele karrieren, fra"
         "14 mand i ventilationsprojekter hos Ventek-Air til25 specialister "
         "i Novo Nordisk og et hold på8 i ELOHVAC og Data Power, med1:1 og "
         "MUS med fagligt indhold, GROW og SBI som samtaleværktøjer, "
         "kompetencematricer, der viser, hvor næste udvikling skal ligge, "
         "og tavlemøder, hvor afvigelser bliver fanget, inden de vokser.")
    para(doc,
         "Tillid, engagement og gode resultater kommer af, at "
         "prioriteringen er synlig: alle kan se, hvad der vinder, og "
         "hvorfor. Jeg formår at skabe overblik, træffe beslutninger og "
         "sætte en tydelig retning, samtidig med at jeg giver plads til "
         "faglighed og forskellige perspektiver, og motivation og trivsel "
         "følges som en del af hverdagen, ikke som en årsafslutning.")

    h2(doc, "Kunderne")
    para(doc,
         "Kunderne er nogle af Danmarks største ejendomsejere og "
         "porteføljeforvaltere, og værdi for kunderne opstår, når jeg kan "
         "gøre komplekse problemstillinger forståelige for både kunder og "
         "kolleger. Kommerciel forståelse er dokumenteret i hverdagen: "
         "fuldt P&L-ansvar i min egen virksomhed, tilbud og beregning, der "
         "skal holde, og en forretning, der vokser gennem relationer fra "
         "bygherre og rådgivere til B2B-kunder, der ringer igen.")
    para(doc,
         "Høj kvalitet og værdi til vores kunder leveres kun, når aftalen "
         "holdes: leverancer til aftalt tid, dokumentation der kan følges, "
         "og en opgavefordeling, der respekterer både deadline og "
         "kapacitet. Jeg har stået med den handel før, fra "
         "månedsrapportering til bygherre over tilbudsgangen, hvor et "
         "AI-værktøj løftede produktiviteten med over40 procent, til "
         "afleveringer, hvor kunden fik det, der stod i aftalen.")

    h2(doc, "Teamet")
    para(doc,
         "I skriver, at jeg ikke behøver have svarene på alle tekniske "
         "spørgsmål, men at den faglige baggrund giver et fundament for at "
         "sætte sig ind i problemstillingerne. Mit fundament er energi i "
         "bygninger: jeg har arbejdet med alle emner i energi siden2003, "
         "komfort, luftkvalitet og bygningers ydeevne gennem ventilation, "
         "klimaanlæg og el, og indsigt i ventilation følger af titlen som "
         "ansvarlig for el-teknik og ventilation, af Ventek-Air-årene og "
         "af køleteknik-kurset i2021. Energiteknologierne "
         "kender jeg fra praksis: solceller, batterier, ladestandere og "
         "varmepumpe, og hos Novo Nordisk gav et PDCA-program40 procent "
         "lavere energiomkostninger.")
    para(doc,
         "Branchen, hvor kravene til energieffektivitet, bæredygtighed og "
         "dokumentation er under konstant udvikling, er også min: jeg har "
         "praktisk erfaring med CSRD-rapportering, GHG-protokollen og "
         "scope1,2 og3, indsamling, validering og rapportering af "
         "klimadata, og jeg bruger Excel og PowerPoint på avanceret niveau "
         "til netop den type beslutningsgrundlag. Kendskab til Dalux FM "
         "har jeg også, og det er den slags værktøj, der binder "
         "rådgivning og drift sammen i en ejendomsportefølje.")
    para(doc,
         "At udvikle teamet er at udvikle struktur, processer og "
         "arbejdsgange, så de holder, når nye krav kommer: færre "
         "standarder, skarpere krav og én vej at gøre det på kender jeg "
         "fra Standard Work-gennemgange og DMAIC, hvor trin, der ikke "
         "ændrede på et eneste resultat, blev taget væk. Jeg trives i en "
         "organisation med forskellige fagligheder, højt engagement og "
         "mulighed for at påvirke udviklingen, jeg kender værdien af "
         "frihed under ansvar med gode kollegaer omkring mig, og jeg "
         "søger ind til et "
         "sted med fokus på bæredygtige løsninger, for det er dér, min "
         "faglighed og min ledelse mødes.")
    para(doc,
         "Samarbejde på tværs er hverdagen i mit fag: drift og vedligehold "
         "talte sammen hver dag i24/7-anlægget hos Biofos, og i Novo "
         "Nordisk sad jeg i samme snitflader med engineering, indkøb og "
         "anlæg. Dansk er mit modersmål, engelsk er hverdagen på anlæg og "
         "i dokumentation, og jeg holder af en hverdag, hvor forskellige "
         "fagligheder skal finde samme sprog. I holder juleferie til og "
         "med4. januar, og ansøgningen ligger klar, når samtalerne begynder "
         "i januar. Jeg ser frem til samtalen.")

    # ── CV ────────────────────────────────────────────────────────────
    page_break(doc)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")
    para(doc,
         "Jeg søger som teamleder for Energy Management, fordi "
         "teamledelse og personaleledelse er det, jeg har levet af i hele "
         "min karriere: at skabe rammerne, så specialister kan lykkes, og "
         "at omsætte energi og krav til noget, kunderne kan måle. "
         "Projekter og mennesker har jeg ledet i teams fra8 til25 mand, "
         "jeg står med fuldt P&L og tilbud i min egen virksomhed, og "
         "teknik, forretning og drift hænger sammen i min baggrund: "
         "elteknik og elautoriseret maskinmester, driftsleder i24/7-miljø "
         "og teknisk direktør med ansvar for både tilbud og bundlinje. "
         "Jeg har arbejdet med alle emner i energi siden2003, har "
         "praktisk erfaring med CSRD-rapportering, GHG-protokollen og "
         "scope1,2 og3, og jeg lever med frihed under ansvar som den "
         "ledelsesform, der virker.")

    h1(doc, "Opgaver og løsninger")
    bullet(doc,
           "Det daglige personaleansvar med skabelse af retning, "
           "motivation og trivsel i et team af specialister. Beviset er "
           "teams fra8 til25 mand:14 i ventilationsprojekter hos "
           "Ventek-Air,25 specialister i Novo Nordisk,8 medarbejdere i "
           "ELOHVAC og Data Power samt12 teknikere i Teheran, med1:1, MUS, "
           "kompetencematricer og opfølgning på arbejdsmiljø som faste "
           "redskaber.")
    bullet(doc,
           "Hensigtsmæssig opgavefordeling, god ressourceudnyttelse og "
           "leverancer af høj kvalitet til aftalt tid. Porteføljen taler "
           "for sig selv:37 samtidige "
           "anlægs- og CAPEX-projekter af2 til10 mio. kr. i Novo Nordisk "
           "blev prioriteret efter samme skala hver måned med fremdrift, "
           "økonomi, risici og ressourcer side om side, og afleveringerne "
           "blev holdt til aftalt tid uden kritiske afvigelser.")
    bullet(doc,
           "Understøttelse af teamets faglige udvikling, facilitering af "
           "videndeling og kompetencer bragt bedst muligt i spil. "
           "Tavlemøder, Standard Work-gennemgange og "
           "kompetencematricer er mine faste redskaber, og udviklingen af "
           "den enkelte sker gennem1:1 og MUS med fagligt indhold, "
           "faglig sparring om det konkrete arbejde, GROW og SBI, så "
           "kompetencerne bringes i spil, hvor behovet er størst.")
    bullet(doc,
           "Stærke kunderelationer, identificering af nye muligheder og "
           "udvikling af forretningen. Relationerne er bygget gennem "
           "tilbud, beregning og aflevering i min egen virksomhed, "
           "månedsrapportering til bygherre og rådgivere i Novo Nordisk, "
           "og en tilbudsgang, hvor AI-værktøjer gav et dokumenteret "
           "produktivitetsløft over40 procent.")
    bullet(doc,
           "Videreudvikling af struktur, processer og arbejdsgange, så "
           "teamet står stærkt i takt med nye krav og muligheder. "
           "Oprydningen kender jeg fra Standard Work, hvor trin, der ikke "
           "ændrede på et eneste resultat, blev taget væk, og fra "
           "DMAIC-forløb, der efterlod færre standarder, skarpere krav og "
           "én vej at gøre det på.")
    bullet(doc,
           "Tæt samarbejde med kolleger i øvrige forretningsområder og "
           "sammenhængende løsninger for kunderne. Snitfladerne er "
           "hverdag: drift og vedligehold talte sammen dagligt i "
           "24/7-anlægget hos Biofos, og i Novo Nordisk samledes "
           "engineering, indkøb og anlæg om samme månedsrapport og samme "
           "prioritering.")
    bullet(doc,
           "En tydelig og nærværende leder, der skaber tillid, engagement "
           "og gode resultater. Situationstilpasset ledelse, synlig "
           "prioritering og1:1 med fagligt indhold er min måde at skabe "
           "tillid på, og trivsel følges som en del af hverdagen gennem "
           "arbejdsmiljøopfølgning og samtaler, der bliver holdt, også "
           "når hverdagen er travl.")
    bullet(doc,
           "Struktureret prioritering af ressourcer og opgaver i en "
           "hverdag med mange interessenter. Prioriteringen skete, når to "
           "projekter ville have samme mand i Novo Nordisk, og i "
           "tilbudsgangen vægtes kapacitet, deadline og risiko, før "
           "opgaven tages ind, med tavlemøder, der viser, hvor "
           "ressourcerne faktisk står.")
    bullet(doc,
           "Kommerciel forståelse og motivation for at skabe værdi for "
           "kunderne. Kommerciel forståelse er dokumenteret ved fuldt "
           "P&L-ansvar, tilbud og beregning med margin for øje, og ved "
           "afleveringer, hvor scope, økonomi og kundens forventning "
           "skulle holde hele vejen.")
    bullet(doc,
           "Klar kommunikation, der gør komplekse problemstillinger "
           "forståelige for både kunder og kolleger. Rapporter, oplæg og "
           "møder er oversat fra teknik til valg gennem hele karrieren, på "
           "direktions- og bestyrelsesniveau og over for håndværkere, der "
           "skal bruge beslutningen samme dag, på dansk og engelsk.")
    bullet(doc,
           "Trivsel i en organisation med forskellige fagligheder, højt "
           "engagement og mulighed for at påvirke udviklingen. Jeg har "
           "siddet i teams med meget forskellige fagligheder, fra "
           "laboratorier og ingeniører til elektrikere og lærlinge, og jeg "
           "trives bedst dér, hvor indflydelsen er høj og fagligheden får "
           "plads.")
    bullet(doc,
           "Dagligt ledelsansvar for syv ESG- og energikonsulenter med "
           "forskellige faglige baggrunde og erfaringsniveauer. Syv "
           "specialister er en størrelse, jeg kender: jeg har ledet8 til25 "
           "mand i teams med blandede erfaringer og har brugt "
           "kompetencematricer til at placere opgaver efter erfaring og "
           "udviklingsbehov.")
    bullet(doc,
           "Arbejde med energioptimering, bæredygtighed og ESG-relaterede "
           "løsninger til kunders ejendomsporteføljer. Energioptimering "
           "har jeg leveret i praksis med40 procent lavere "
           "energiomkostninger gennem et PDCA-program, og ESG-relaterede "
           "løsninger kender jeg fra klimadata, CSRD-rapportering og "
           "GHG-protokol, hvor tallene skal kunne følges.")
    bullet(doc,
           "Udvikling af medarbejdere, prioritering af opgaver, sikring af "
           "fremdrift og fastholdelse af fokus på kundernes behov. "
           "Udvikling sker gennem1:1, MUS og kompetencematricer, fremdrift "
           "gennem tavlemøder og månedsrapportering, og kundefokus holdes "
           "ved lige gennem afleveringer, der matcher det, der blev "
           "lovet.")
    bullet(doc,
           "Faglig baggrund og erfaring som fundament for at sætte sig ind "
           "i problemstillingerne uden at have svarene på alle tekniske "
           "spørgsmål. Mit fundament er energi i bygninger siden2003, "
           "elteknik og elautoriseret maskinmester, ventilation og "
           "køleteknik, og jeg sætter mig ind i nye fagområder gennem "
           "strukturerede forløb frem for at nøjes med overfladen.")
    bullet(doc,
           "En leder, der kan skabe resultater gennem andre og har den "
           "faglige forståelse, der skal til for at sætte retning. "
           "Resultater gennem andre er målt i37 samtidige projekter,14 "
           "mand i ventilationsprojekter, en AI-afdeling på4 til10 "
           "personer og et el-hold på8, hvor teamet leverede, når jeg "
           "satte retningen og ryddede vejen.")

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
         "Situationsbestemt ledelse (SLII) · teamledelse og "
         "personaleledelse · MUS og1:1 · GROW · SBI · OKR · RACI · "
         "matrixledelse · kompetencematricer · tavlemøder · Gemba · "
         "30-60-90-dages plan · Lean · Six Sigma · DMAIC ·5S · PDCA · "
         "VSM · A3 · Kaizen · Standard Work · SMED · TPM · PRINCE2",
         after=4)
    h2(doc, "Energi og bæredygtighed")
    para(doc,
         "Energioptimering og alle emner i energi (komfort, luftkvalitet, "
         "bygningers ydeevne) · ventilation og klimaanlæg · varmepumpe · "
         "solceller · batterier · ladestandere · køleteknik · "
         "el-tekniske anlæg · ABA/ABV · SCADA · anlæg i drift24/7 · "
         "PDCA-forløb med målt effekt",
         after=4)
    h2(doc, "ESG og klimadata")
    para(doc,
         "CSRD-rapportering · GHG-protokollen · scope1,2 og3 · "
         "indsamling, validering og rapportering af klimadata · Dalux FM · "
         "Office-pakken på avanceret niveau (Excel, PowerPoint)",
         after=4)
    h2(doc, "Projekt og forretning")
    para(doc,
         "Fuldt P&L-ansvar · tilbud og beregning · udbud og "
         "underentreprenører · KS og aflevering · månedsrapportering og "
         "KPI-dashboards · Power BI · SAP ERP · IT-systemer til "
         "opgavestyring og fakturering",
         after=4)
    h2(doc, "Sprog")
    para(doc,
         "Dansk (modersmål) · Engelsk (professionelt) · Persisk "
         "(modersmål)",
         after=4)

    cp = doc.core_properties
    cp.title = "Ansøgning: Teamleder Energy Management · Newsec"
    cp.author = "Shahram Ajloo"
    cp.keywords = ("Teamleder; Energy Management; Newsec; ESG; "
                   "energioptimering; personaleledelse; bæredygtighed")

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    doc.save(OUT)
    print("written:", OUT)


if __name__ == "__main__":
    build()
