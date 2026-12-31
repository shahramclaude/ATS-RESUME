#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Sterigenics_OperationsManager.py
Sterigenics (Sotera Health), Operations Manager, Espergaerde,
R-2026-1229. Dansk brev plus CV, one DOCX.
Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #554):
  register : Stabil drift, synlig ledelse
  aabning  : E (tidsforskydningen: beslutningen traeffes uger foer)
  struktur : Holdene, flowet, vedligeholdet

User confirmations 28.12.2026 (ask_user): sterilisation/E-beam and
ISO 13485 open, no claim; GMP-regulated production direct general,
ISO 13485/EudraLex/21 CFR worked with QA in the role. Production,
maintenance and warehouse incl. goods receipt direct general as
documented; Shipping & Receiving flow and the E-beam technical core
built with Shift Leads and QA in the role; visible leadership on
night/weekend teams at least monthly accepted. Fresh Danish letter
+ CV; Malov base, Espergaerde daily workplace as a condition, no
commute claim. Lean/5S/Standard Work/PDCA direct general as method
used in practice; 6S as standardisation logic built with the global
OPEX teams, no 6S certification claimed. Deviations/CAPA in close
collaboration with QA; no formal QA ownership (boundary profil:420
stands). Educations in CV only.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Sterigenics_OperationsManager.docx")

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
    for line in ("Operations Manager",
                 "Sterigenics, Esperg\u00e6rde (R-2026-1229)",
                 "Ans\u00f8gning til stillingen som Operations Manager"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "K\u00e6re Madelene Worm Andersson,", space_after=8)

    para(doc,
         "En ordre, der forlader Esperg\u00e6rde til aftalt tid, "
         "bliver afgjort l\u00e6nge f\u00f8r lastbilen holder ved kajen. "
         "Den afg\u00f8res i kapacitetsplanen uger f\u00f8r, i "
         "vedligeholdelsesvinduet, der blev holdt i stedet for udskudt, "
         "og i overleveringen mellem dagholdet og natholdet. D\u00e9r "
         "h\u00f8rer ledelsen af drift til. Jeg har ledet d\u00f8gnbemandede "
         "driftsteams i regulerede milj\u00f8er i mere end tyve \u00e5r, og "
         "beslutningerne blev taget, mens der stadig var tid til at "
         "rette dem.")

    h1(doc, "Holdene: ledelse i alle tre skift")

    para(doc,
         "21 medarbejdere fordelt p\u00e5 tre hold og fire funktioner "
         "kan ikke ledes fra \u00e9t kontorvindue. Jeg arbejder prim\u00e6rt "
         "med dagholdet, men m\u00f8der nat- og weekendholdene personligt "
         "mindst \u00e9n gang om m\u00e5neden, i deres tempo og p\u00e5 deres "
         "tidspunkt. Gennemgangen ligner den fra d\u00f8gnbemandingen p\u00e5 "
         "Biofos: hvad gik godt i nat, hvor sidder flaskehalsen, og "
         "hvilken aftale fra sidste uge venter stadig p\u00e5 en beslutning.")
    para(doc,
         "Med Shift Leads aftaler jeg m\u00e5l, ansvar og opf\u00f8lgning i "
         "faste 1:1 samtaler. Situationsbestemt ledelse giver et "
         "f\u00e6lles sprog for, hvor meget retning den enkelte opgave "
         "kr\u00e6ver, og en kompetencematrix viser, hvem der kan tr\u00e6ne "
         "hvem, f\u00f8r en sygemelding bliver til kapacitetsmangel. "
         "Feedback gives t\u00e6t p\u00e5 arbejdet.")

    h1(doc, "Flowet: k\u00f8en f\u00f8r acceleratoren fort\u00e6ller sandheden")

    para(doc,
         "Hver kundeordre har sit eget krav og sin egen frist. Planen "
         "skal kunne vise, hvor k\u00f8en st\u00e5r, f\u00f8r nogen lover en ny "
         "leveringstid. Jeg har bygget kapacitetsmodeller i Excel og "
         "Python, der regner genneml\u00f8b, flaskehalse og scenarier "
         "igennem. Til Sterigenics h\u00f8rer samme regnestykke i "
         "ugeplanen: booket E-beam-tid p\u00e5 Rhodotronen mod tilg\u00e6ngelig tid, "
         "efter vedligeholdelsesvinduer og den buffer, afvigelser "
         "altid kr\u00e6ver. En effektiv ugeplan holder k\u00f8en synlig, f\u00f8r kunderne m\u00e6rker den.")
    para(doc,
         "Produktion, Shipping & Receiving, Lager og Maintenance f\u00f8lges som \u00e9n "
         "k\u00e6de. Min/max-styring, reservedelsflow og arbejde under "
         "b\u00e5de GMP og GDP er dokumenteret drift hos mig. "
         "Shipping & Receiving-flowet hos jer bygges med Shift Leads "
         "og QA fra dag \u00e9t, med sporbarhed hele vejen. Flaskehalsen "
         "findes i tallene og p\u00e5 gangen, i den r\u00e6kkef\u00f8lge.")

    h1(doc, "Vedligeholdet: tilg\u00e6ngelighed afg\u00f8res f\u00f8r fejlen")

    para(doc,
         "Planlagt vedligeholdelse er driftens forsikring mod det "
         "uplanlagte stop. Jeg har opbygget og ejet "
         "vedligeholdelsesplaner og servicekontrakter og prioriteret "
         "arbejdet p\u00e5 tilstand, levetid og konsekvens, med MTBF, "
         "MTTR og OEE fulgt i CMMS. Vinduet v\u00e6lges, mens anl\u00e6gget "
         "k\u00f8rer, ikke den morgen det st\u00e5r stille. Driften skal v\u00e6re robust, ogs\u00e5 p\u00e5 natholdet.")
    para(doc,
         "Samme rytme g\u00e6lder kvaliteten under cGMP. Afvigelser, CAPA og "
         "proces\u00e6ndringer har v\u00e6ret daglig praksis i regulerede "
         "milj\u00f8er, med rod\u00e5rsager i A3, 5 Whys og Ishikawa og "
         "effektverificering efter lukning. QA ejer godkendelserne. "
         "Mit ansvar er, at produktion, lager og vedligehold leverer "
         "det besluttede til tiden og kan vise det i dokumentationen. "
         "ISO 13485, EudraLex og 21 CFR er rammerne, jeg arbejder "
         "efter med QA i rollen, og steriliseringens faglige kerne "
         "ligger hos specialisterne. Hos Novo Nordisk kom nul "
         "kritiske afvigelser ved overdragelse af, at dokumentationen "
         "fulgte arbejdet samme dag.")
    para(doc,
         "Lean og Operational Excellence bliver hverdag, n\u00e5r "
         "standarderne er korte nok til at blive brugt: 5S, Standard "
         "Work og PDCA p\u00e5 de gentagne opgaver gennem kontinuerlige forbedringer efter standardiserede procedurer, med globale OPEX- og "
         "Engineering-teams som sparring p\u00e5 udstyrsprojekterne. "
         "6S-logikken bygges oven p\u00e5 samme standardisering sammen "
         "med dem. Sikkerheden f\u00f8lger i APV, LOTO og "
         "sikkerhedsrunderinger, s\u00e5 EH&S bliver en beslutning i "
         "arbejdet. F\u00f8rste m\u00e5ned g\u00e5r med holdene og flowet p\u00e5 "
         "gulvet, anden m\u00e5ned med vedligeholdelsesplanen og "
         "afvigelseslisten, og ved dag 90 ligger gennemgangen af "
         "kapacitet, tilg\u00e6ngelighed og leveringstid p\u00e5 bordet med "
         "General Manager og ledelsesteamet. Jeg bor i M\u00e5l\u00f8v og "
         "tager Esperg\u00e6rde som daglig arbejdsplads. En samtale hos "
         "jer passer mig, n\u00e5r det passer jer.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)

def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Operations Manager med personaleledelse af teams p\u00e5 12 "
         "til 25 medarbejdere og mere end tyve \u00e5rs erfaring med "
         "drift, vedligeholdelse og projekter i regulerede "
         "produktions- og procesmilj\u00f8er. Daglig drift fulgt p\u00e5 "
         "kapacitet, leveringstid og driftsn\u00f8gletal; "
         "kapacitetsmodeller bygget i Excel og Python. "
         "Vedligeholdelse planlagt og prioriteret med CMMS, OEE og "
         "tilstandsvurderinger. Afvigelser og CAPA i daglig praksis "
         "med QA, nul kritiske afvigelser ved overdragelse under "
         "GMP. E-beam-sterilisering og ISO 13485 som rammer, der l\u00e6res "
         "med specialisterne i rollen. Base i M\u00e5l\u00f8v, "
         "Esperg\u00e6rde som daglig arbejdsplads.")
    h1(doc, "Fokusomr\u00e5der")

    bullet(doc,
           "M\u00f8der dag-, nat- og weekendholdene med faste 1:1 "
           "samtaler med Shift Leads, kompetencematrix og opf\u00f8lgning "
           "p\u00e5 m\u00e5l og ansvar, med synlig tilstedev\u00e6relse p\u00e5 nat- og "
           "weekendhold mindst \u00e9n gang om m\u00e5neden.")
    bullet(doc,
           "Planl\u00e6gger kapaciteten med ugeplan mod booket og "
           "tilg\u00e6ngelig tid, kapacitetsmodel p\u00e5 genneml\u00f8b og "
           "flaskehalse og driftsn\u00f8gletal for leveringstid, "
           "produktivitet og omkostninger.")
    bullet(doc,
           "Prioriterer vedligeholdet p\u00e5 kritikalitet, tilstand og "
           "levetid med planlagte vinduer, MTBF/MTTR/OEE i CMMS og "
           "reservedelsflow, s\u00e5 tilg\u00e6ngeligheden holder uden "
           "uplanlagte stop, s\u00e5 driften forbliver stabil.")
    bullet(doc,
           "F\u00f8lger afvigelser, CAPA og proces\u00e6ndringer i fast rytme "
           "med QA, rod\u00e5rsager med A3, 5 Whys og Ishikawa og "
           "dokumentation, der f\u00f8lger arbejdet samme dag.")
    bullet(doc,
           "Bygger standardisering med 5S, Standard Work og PDCA i "
           "produktion, lager og vedligehold, 6S-logikken videre med "
           "de globale OPEX-teams og EH&S med sikkerhed og arbejdsmilj\u00f8 i APV, LOTO og "
           "sikkerhedsrunderinger p\u00e5 holdene.")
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
           "Standardiserede rutiner og daglige tavlem\u00f8der gav et markant l\u00f8ft i leveringskapaciteten, hvor flaskehalsene havde ligget.")

    para(doc, "Biofos (Lynetten) \u00b7 K\u00f8benhavn \u00b7 Drifts- og vedligeholdelsesleder / v\u00e6rkstedstekniker",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "august 2017 til januar 2022 \u00b7 24/7-drift",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Kritisk elektrisk og mekanisk drift hele d\u00f8gnet: pumper, HVAC, h\u00f8jsp\u00e6ndingstavler og SCADA, herunder praktisk kedel- og damparbejde.")
    bullet(doc,
           "Forebyggende vedligehold p\u00e5 vedligeholdelsesplaner, akut fejlfinding og reservedelsflow holdt anl\u00e6gget klar til n\u00e6ste skift.")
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
         "Ledelse: personaleledelse af teams p\u00e5 12 til 25 "
         "medarbejdere samt faglig ledelse af 25 specialister i "
         "matrix. Faste 1:1 samtaler, coaching, kompetencematrixer, "
         "MUS/GRUS og situationsbestemt ledelse (SLII) som daglig "
         "rytme, med tydelige m\u00e5l, delegering efter kompetence og "
         "opf\u00f8lgning p\u00e5 ansvar og resultater. Konflikter l\u00f8ses t\u00e6t "
         "p\u00e5 arbejdet, teknisk s\u00e5vel som personalesm\u00e6ssigt.")
    para(doc,
         "Drift, kapacitet og vedligeholdelse: "
         "produktionsplanl\u00e6gning, kapacitetsstyring og fremdrift "
         "med selvbyggede kapacitetsmodeller i Excel/Python "
         "(genneml\u00f8b, flaskehalse, scenarier) og KPI-dashboards. "
         "Arbejdet under b\u00e5de GMP og GDP inklusive distribution og "
         "lager; lagerstyring med min/max, varemodtagelse og "
         "reservedelsflow. Vedligeholdelsesplaner og "
         "servicekontrakter opbygget og ejet, prioriteret p\u00e5 "
         "tilstand og levetid med downtime-, fejl- og OEE-data "
         "(MTBF/MTTR) i CMMS. Systemer: SAP, IBM Maximo, CMMS, "
         "Dalux FM, MS Project, Excel/Power Query, Power BI.")
    para(doc,
         "Kvalitet og forbedring: afvigelser, CAPA og change "
         "control som daglig praksis i reguleret milj\u00f8, tekniske "
         "CAPA-\u00e6ndringer defineret og effektverificeret i projekter "
         "og drift, uden formelt QA-ejerskab. Lean anvendt i praksis "
         "med 5S, Standard Work, PDCA, A3, 5 Whys, Ishikawa, cLEAN "
         "og shop floor management. ISO 9001-baseret kvalitetsarbejde "
         "og procesaudits som dokumenteret erfaring; ISO 13485, "
         "EudraLex og 21 CFR som rammer i rollen. AI-underst\u00f8ttede "
         "rutiner dokumenteret i drift med over 40 % "
         "produktivitetsl\u00f8ft i ELOHVAC som bevis p\u00e5 metoden. "
         "Dansk og engelsk professionelt. Base i M\u00e5l\u00f8v med "
         "Esperg\u00e6rde som daglig arbejdsplads.")




def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Operations Manager, Sterigenics Espergaerde: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
