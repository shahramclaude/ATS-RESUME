#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Novo_SeniorManagerQualitySupport.py
Novo Nordisk — Senior Manager, Quality Support, Hillerød. Dansk dokument, brev plus CV, 4 sider.

Stilvalg (style_guard 3/3 mod #511):
  register : Kvaliteten på gulvet (kvalitet afgøres ved pallen der står forkert, ikke i håndbogen)
  åbning   : AU (gulvet: den beslutning der tages klokken 03.20 på lageret, og som kvalitetsfunktionen skal gøre mulig)
  struktur : Gulvet, systemet, menneskerne
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Novo_SeniorManagerQualitySupport.docx")

NAME = "Shahram Ajloo"
CONTACT = "+45 93 99 95 14 | ajlooshahram@gmail.com | Måløv, Danmark | linkedin.com/in/shahramajloo"
CONTACT_CV = "Måløv, Danmark · ajlooshahram@gmail.com · +45 93 99 95 14 · linkedin.com/in/shahramajloo"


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
                hrpr.remove(el)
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
    for line in ("Novo Nordisk A/S", "Global Compliance & Transport Control, Global Manufacturing & Supply",
                 "Hillerød"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære rekrutterende team,", space_after=8)

    para(doc,
         "Kvalitet på et lager bliver ikke afgjort i kvalitetshåndbogen. Den bliver afgjort klokken 03.20, når "
         "en palle står det forkerte sted, en temperaturlog mangler et uddrag, og den person, der står med "
         "problemet, skal beslutte, om varen må flyttes, eller om der skal løftes en afvigelse. Kvalitetsstøtte "
         "findes for at gøre den beslutning mulig og dokumenteret. Det er den slags kvalitetsarbejde, jeg søger "
         "at lede: ikke dokumentation for dokumentationens skyld, men dokumentation der gør, at en kollega på "
         "gulvet kan handle rigtigt uden at ringe til nogen.")

    para(doc,
         "Novo Nordisk beskriver et arbejde, hvor kvalitet, compliance og operationel excellence går hånd i "
         "hånd, og hvor det, der leveres, skal være noget, mennesker med alvorlige kroniske sygdomme kan stole "
         "på det. Det er en høj standard at holde, og den holdes ikke af en enkelt leder, men af et team, der ved, "
         "hvorfor reglerne findes, og som tør sige til, når en genvej er ved at blive normal. Jeg søger rollen som "
         "Senior Manager for Quality Support, fordi den kombination af kvalitet, drift og ledelse er præcis den, "
         "jeg har arbejdet i.")

    para(doc,
         "Det handler om at holde kvaliteten i bevægelse, når driften samtidig skal levere, og det kræver et "
         "stærkt kvalitets- og compliance-mindset i hele teamet, ikke kun hos lederen. En kvalitetskultur og et "
         "kvalitetsmindset er ikke en plakat, det er summen af de beslutninger, folk tør tage, når de er alene "
         "om at tage dem. Jeg har været på begge "
         "sider af Novo-systemet: som senior commissioning engineer og projektleder i "
         "Kalundborg og Bagsværd med dokumentation under GMP, FDA og EMA og nul kritiske fund ved inspektion, "
         "og som leder af kvalitets- og laboratoriedrift med afvigelser, CAPA og change control som daglig "
         "praksis. Jeg har arbejdet under både GMP og GDP, med cLEAN og shop floor management, og jeg har "
         "deltaget i audits og inspektioner med dokumentation og svar. Jeg har ledet teams på tværs af "
         "lokationer, og jeg har bygget digitale løsninger, der fjernede manuelt arbejde, fordi jeg har svært "
         "ved at se en manuel proces uden at tænke på, hvad den koster i fejl. Det, jeg ikke kommer med, er en "
         "årelang QA-karriere i lager- og distributionsmiljøer. Det, jeg kommer med, er GMP-tyngde, "
         "driftsforståelse og en ledelsesform, der får et team til at holde standarden også på en travl dag.")

    h1(doc, "Gulvet")

    para(doc,
         "Quality Support leverer til lagerdrift, og det betyder, at svaret skal komme hurtigere end "
         "problemet bliver stort. Min erfaring er, at den slags support kun virker, hvis kvalitetsfunktionen "
         "kender arbejdsgangen på gulvet lige så godt som sin egen proces.")

    bullet(doc,
           "Afvigelser og ændringsanmodninger leveret rettidigt, med en afvigelseshåndtering der tager "
           "stilling til risiko i stedet for at vente på et møde i næste uge.")
    bullet(doc,
           "Lageroperationer og shop floor management set med kvalitetsbriller: runder og de samme tre "
           "spørgsmål hver uge, hvor svarene ændrer noget, før nogen skriver en rapport.")
    bullet(doc,
           "At være i inspektionsparathed som daglig tilstand: dokumentation der ligger klar, og kolleger der "
           "kan forklare den med selvtillid, fordi de har skrevet den selv.")
    bullet(doc,
           "Standard work og 5S på lagerområdet, hvor arbejdspladsen er indrettet, så den rigtige handling er "
           "den nemmeste.")

    h1(doc, "Systemet")

    para(doc,
         "Et kvalitetssystem er kun stærkt, hvis det leverer dokumentation der holder til granskning. Jeg har "
         "skrevet den slags dokumentation under tidspres, og jeg har lært forskellen på at have ret og på at "
         "kunne bevise det. At arbejde med kontinuerlig forbedring og simplificering er ikke et program ved "
         "siden af driften, det er den måde, dokumentationen bliver kortere og rigtigere år for år.")

    bullet(doc,
           "Kvalitetssystemer og SOP'er, der beskriver det arbejde, der faktisk udføres, og som bliver "
           "opdateret, når virkeligheden ændrer sig, med process owners som ejere i stedet for som "
           "godkendere.")
    bullet(doc,
           "Afvigelser, CAPA og change control med rodårsagsanalyse, effektivitetskontrol og lukning, der kan "
           "holde til en gennemgang to år senere.")
    bullet(doc,
           "Audits og inspektioner støttet med dokumentation, svar og opfølgning, og med læring ført tilbage "
           "til processen i stedet for til et arkiv, så kvalitetssikringen bliver stærkere af at blive "
           "gransket.")
    bullet(doc,
           "GMP og GDP i praksis, inklusive logistik og distribution, hvor kæden fra produktionslinje til "
           "kunde er en del af kvalitetsansvaret, og hvor transport- og distributionskrav skal kunne "
           "dokumenteres.")
    bullet(doc,
           "cLEAN og forbedringsarbejde, hvor simplificering er målet og ikke et biprodukt: færre trin, færre "
           "overleveringer og færre steder, hvor en fejl kan opstå. Validering og kvalitetsprojekter følger "
           "samme logik, for en ændring der ikke kan valideres, er ikke en forbedring.")

    h1(doc, "Menneskerne")

    para(doc,
         "Et team på omkring ni kolleger fordelt på Hillerød og Taastrup skal arbejde som ét team, selv om de "
         "ser forskellige opgaver. Det kræver klar retning, klare forventninger og ærlig feedback, en fast "
         "kadence og en leder, der er ærlig om forskellen på travlhed og prioritering. Jeg har ledet teams på tværs af lokationer og på tværs af "
         "lande, og jeg har prøvet, hvad der sker, når to lokationer hver især tror, at den anden har ansvaret.")

    bullet(doc,
           "Klar retning og klare forventninger, skrevet ned, så de kan læses af den, der kommer til i næste "
           "måned.")
    bullet(doc,
           "Coaching og performance management som en fast rytme, med klare forventninger, ærlig og "
           "konstruktiv feedback og svære samtaler taget i tide.")
    bullet(doc,
           "Kompetenceudvikling med en plan pr. person, så ingen bliver den eneste, der kan en proces.")
    bullet(doc,
           "Én kadence for begge lokationer, med fælles prioriteringer og en tydelig fordeling af, hvem der "
           "ejer hvad.")
    bullet(doc,
           "Ansvar hos den enkelte, og en leder der tager den svære beslutning, når to prioriteter ikke kan "
           "begge være først. At man bliver betroet at tage ejerskab, er noget, man giver videre, ikke noget "
           "man beholder.")

    para(doc,
         "People leadership er ikke et tillæg til kvalitetsarbejdet, det er forudsætningen. Et team, der ved "
         "hvad det bliver målt på, og som har fået træning i at sige fra, leverer bedre afvigelser end et "
         "team, der bliver målt på hastighed alene. Som leder har jeg samlet tværfaglige teams med teknikere, "
         "specialister og projektledere, og jeg har lært, at ansvarlighed vokser, når rammerne er klare, og "
         "governance er synlig.")

    h1(doc, "Digitalisering og data")

    para(doc,
         "Jeg har bygget AI- og dataløsninger, der medvirkede til at reducere manuelt arbejde i en "
         "teknologiafdeling, og jeg "
         "ved, hvor grænsen går: en løsning, der ikke kan valideres, er ikke en forbedring i et GMP-miljø. Derfor "
         "starter digitalisering for mig med processen og med data, ikke med værktøjet.")

    bullet(doc,
           "Manuelle trin identificeret og fjernet, hvor det var sikkert, og erstattet af automation, hvor "
           "det var dokumenterbart.")
    bullet(doc,
           "Datadrevet opfølgning i Power BI og Excel, så kvalitetsperformance kan læses af ledelsen uden en "
           "mellemregning.")
    bullet(doc,
           "AI anvendt, hvor den reducerer gentagelser, og aldrig som en erstatning for et godkendt system.")

    h1(doc, "Det vil jeg lære først")

    para(doc,
         "Jeg kommer ikke med et færdigt svar på, hvordan Quality Support i Hillerød og Taastrup skal "
         "organiseres. Jeg kommer med en rækkefølge, hvor jeg lærer, før jeg ændrer.")

    bullet(doc,
           "Hvor tiden går nu. Hvilke afvigelser, ændringsanmodninger og kvalitetsprojekter tager længst tid, "
           "og hvor i flowet venter de. Det er der, en forbedring har en effekt.")
    bullet(doc,
           "Hvad inspektionen ville spørge om i morgen. Hvilken dokumentation der er klar, hvem der kan "
           "forklare den, og hvor der stadig er huller.")
    bullet(doc,
           "Hvordan de to lokationer arbejder i dag, og hvor de to teams allerede gør hinanden bedre, for den "
           "del skal ikke ændres, bare fordi der kommer en ny leder.")
    bullet(doc,
           "Hvilke manuelle trin der kan fjernes med data og automation, og hvilke der ikke kan, fordi de "
           "kræver et menneske, der kender produktet.")

    h1(doc, "De første 90 dage")

    para(doc,
         "Dag 1 til 30: møde teamet i Hillerød og Taastrup, gå lageret igennem med driften, og læse de "
         "afvigelser og ændringer, der er åbne nu, for at se hvor tiden går. Dag 31 til 60: aftale "
         "prioriteringer og kadence med de vigtigste interessenter i QA, QC, supply chain og IT, og få "
         "overblik over, hvad der skal være klar til næste inspektion. Dag 61 til 90: have gennemført den "
         "første forbedring med cLEAN, have en plan for de manuelle trin der kan fjernes, og have et team, der "
         "ved hvad de bliver målt på, og hvorfor det betyder noget for patienterne.")

    para(doc,
         "Jeg bor i Måløv, er på plads i Hillerød som udgangspunkt og kører gerne til Taastrup de aftalte "
         "gange om måneden, så on-site er en del af hverdagen og ikke et tillæg. I den rolle skal man kunne "
         "gøre sin stemme hørt, når kvalitet og drift trækker i hver sin retning, og jeg har prøvet at holde "
         "økonomi og kvalitet i samme samtale uden at lade den ene spise den anden. Jeg fortæller gerne om en konkret afvigelse, hvor dokumentationen gjorde "
         "forskellen, og om hvordan jeg ville lede et team, der skal holde standarden på en travl dag.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Leder med kvalitets- og driftsbaggrund fra GMP- og GDP-miljøer, op til 25 direkte medarbejdere og "
         "teams ledet på tværs af lokationer. Har haft afvigelser, CAPA og change control som daglig praksis, "
         "arbejdet med cLEAN og shop floor management og deltaget i audits og inspektioner med dokumentation "
         "og svar.")

    para(doc,
         "Har leveret kvalitetsdokumentation under tidspres i et reguleret produktionsmiljø og har bygget "
         "digitale og AI-baserede løsninger, der fjernede manuelt arbejde. Dansk og engelsk på professionelt "
         "niveau, bosat i Måløv med Hillerød som naturligt arbejdssted.")

    para(doc,
         "Søger Senior Manager, Quality Support i Global Compliance & Transport Control for at lede et team, "
         "der holder kvaliteten kørende ved siden af lagerdriften, og som kan stå inde for dokumentationen, "
         "når der bliver spurgt.")

    h1(doc, "Prioriteringer og tilgang")

    bullet(doc,
           "Retning før tempo. Klare forventninger nedskrevet, så den enkelte kan vælge rigtigt uden at "
           "spørge hver gang.")
    bullet(doc,
           "Afvigelser behandlet på risiko. En sag, der kan få konsekvens for patienten, venter ikke på næste "
           "møderække.")
    bullet(doc,
           "Dokumentation der holder. Skrevet mens arbejdet sker, af dem der udfører det, så den kan "
           "forsvares to år senere.")
    bullet(doc,
           "Inspection readiness som hverdag, ikke som projekt. Klar betyder klar på en tilfældig tirsdag.")
    bullet(doc,
           "cLEAN og standard work brugt til at gøre den rigtige handling til den nemmeste, ikke til at "
           "pynte en proces.")
    bullet(doc,
           "Forbedring med en kø. Tiltag rangeret efter effekt og indsats, med ejer og dato, og listen "
           "revideret i stedet for genopfundet.")
    bullet(doc,
           "Digitalisering før automatisering. Processen skal forstås, før den automatiseres, og løsningen "
           "skal kunne valideres.")
    bullet(doc,
           "Data i samme version. Kvalitetsperformance vist med samme definition for begge lokationer og for "
           "ledelsen.")
    bullet(doc,
           "To lokationer, ét team. Fælles prioriteringer, én kadence og tydelig ejerskab pr. opgave.")
    bullet(doc,
           "Feedback tidligt og ærligt, også når det er ubehageligt, fordi alternativet er en overraskelse "
           "senere.")
    bullet(doc,
           "Rekruttering og oplæring med forventninger skrevet ned før første dag, så den nye kollega kan se, "
           "hvad godt arbejde er i den første uge.")
    bullet(doc,
           "Arbejdsmiljø og sikkerhed som en del af kvaliteten, med APV, instrukser og opfølgning på de "
           "forhold, der faktisk kan gøre nogen fortræd.")
    bullet(doc,
           "Interessenter inddraget i tide, med alignment på prioriteter: QA, QC, supply chain, IT og "
           "driften, med samme fakta i alle fora.")

    h1(doc, "Udvalgte leverancer")

    bullet(doc,
           "Kvalitets- og laboratoriedrift ledet med prøveflow, resultater og medarbejdere som eget ansvar, "
           "og med afvigelser og CAPA lukket efter rodårsag frem for efter symptom.")
    bullet(doc,
           "37 samtidige CAPEX-projekter i et GMP-reguleret miljø planlagt og fulgt til aflevering med nul "
           "kritiske fund ved inspektion.")
    bullet(doc,
           "Dokumentation skrevet mens arbejdet skete, så kvalificering og aflevering kunne gennemføres uden "
           "at rekonstruere historikken bagefter.")
    bullet(doc,
           "AI- og dataløsninger bygget og sat i drift til beregning, dokumentation og rapportering, med "
           "brugere uden for teknologiafdelingen som de første til at tage dem i brug.")
    bullet(doc,
           "Teams ledet på tværs af lokationer og lande med én plan, én kadence og fælles prioriteringer.")
    bullet(doc,
           "Forbedringsarbejde med standard work og 5S, hvor manuelt arbejde blev fjernet og arbejdspladsen "
           "indrettet efter den rigtige rækkefølge.")
    bullet(doc,
           "Kvalitetsdokumentation gjort læsbar for dem, der skal bruge den: kortere procedurer, færre "
           "henvisninger og en struktur, hvor den rette instruks kan findes på under et minut.")

    h1(doc, "Erfaring")

    para(doc, "Data Power Consultant ApS · København · CTO, AI-afdeling, og ansvarlig for el-teknik og "
              "ventilation (LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 til nu · fuldt P&L-ansvar, 4-10 specialister", space_after=3, keep_with_next=True)
    bullet(doc,
           "AI- og dataløsninger leveret fra krav til aflevering, med acceptkriterier aftalt før opstart og "
           "brug uden for afdelingen som succeskriterium.")
    bullet(doc,
           "Specialister prioriteret på tværs af to parallelle organisationer med én plan og ét sæt mål.")
    bullet(doc,
           "Kundedialog og leveranceansvar over for offentlige og private kunder.")

    para(doc, "ELOHVAC ApS · København · Ejer og teknisk direktør, elautoriseret maskinmester (LV/MV/HV)",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "Maj 2023 til november 2026 · fuldt P&L-ansvar, 5 elektrikere og 3 lærlinge",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Service- og installationsforretning ledet dagligt, med teknikere, lærlinge og leverandører "
           "koordineret mod samme plan.")
    bullet(doc,
           "Kvalitet, sikkerhed og arbejdsmiljø som eget ansvar, med APV, instrukser og opfølgning på de "
           "forhold, der betød noget i praksis.")
    bullet(doc,
           "Rekruttering, oplæring og udvikling af elektrikere og lærlinge, inklusive dem der blev i årevis.")

    para(doc, "Novo Nordisk A/S · Kalundborg og Bagsværd · Senior commissioning engineer og projektleder, "
              "elsystemer", bold=True, space_after=2, keep_with_next=True)
    para(doc, "November 2022 til juli 2024 · 37 samtidige CAPEX-projekter, 2-10 mio. kr. hver",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Commissioning, kvalificering og dokumentation under GMP, FDA og EMA, med afvigelser rejst mens de "
           "kunne rettes.")
    bullet(doc,
           "37 samtidige projekter planlagt og fulgt til aflevering, med afhængigheder mellem entreprenører, "
           "interne specialister og produktion i én plan.")
    bullet(doc,
           "Aflevering med nul kritiske fund ved inspektion, fordi dokumentationen blev skrevet undervejs.")

    para(doc, "Ventek-Air A/S · København · Projektleder, ventilation", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "Januar 2022 til november 2022 · 14 mand, 11 projekter", space_after=3, keep_with_next=True)
    bullet(doc,
           "Elleve projekter i parallel med én plan, ét ressourceoverblik og ét ugentligt gennemløb.")
    bullet(doc,
           "Ændringssager og kundemøder håndteret i snitfladen mellem projektering, montage og kundens egne "
           "entreprenører.")

    para(doc, "Biofos A/S (Lynetten) · København · Drifts- og vedligeholdelsesingeniør", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "2017 til 2022 · 24/7 kritisk infrastruktur, SCADA og højspænding", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Drift af kritisk infrastruktur i døgndrift, hvor dokumentation og procedurer var daglige krav.")
    bullet(doc,
           "Tværfagligt samarbejde med teknikere, entreprenører og myndigheder om optimering, afvigelser og "
           "tilsyn.")

    para(doc, "ARJ · Teheran · Produktions- og produktansvarlig", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "2003 til 2010 · 12 mand, produktportefølje og lancering", space_after=3, keep_with_next=True)
    bullet(doc,
           "Produktportefølje og lancering fra specifikation og leverandørdialog til produktionsstart og "
           "overdragelse til kunden.")
    bullet(doc,
           "Produktionsplanlægning og kvalitetsopfølgning for et team på tolv.")

    h1(doc, "Uddannelse")
    para(doc, "Maskinmester, B.Tech (EQF6), Technology Management and Mechanical Engineering · "
              "Maskinmesterskolen København · 2017-2022 · GPA 7,6/12", space_after=3)
    para(doc, "Elektromekanisk ingeniør (EQF6), el- og maskinteknisk anlægsdesign · Tehran Technical "
              "University · 1999-2003", space_after=3)
    para(doc, "Elautoriseret maskinmester (LV/MV/HV) · Sikkerhedsstyrelsen · maj 2023", space_after=3)
    para(doc, "PRINCE2, certificeret projektleder · AXELOS/PeopleCert", space_after=3)
    para(doc, "Køleteknik og klimaanlæg (AMU) · Mercantec · 2021", space_after=3)
    para(doc, "STCW, maskinrumskontrollant (A-III/1) · Søfartsstyrelsen · 2021-2023", space_after=3)
    para(doc, "HF, matematik og fysik · VUC · 2012-2017", space_after=3)

    h1(doc, "Kompetencer")
    para(doc, "Kvalitet: GMP og GDP, kvalitetssystemer, SOP'er, afvigelser, CAPA, change control, "
              "rodårsagsanalyse, audits og inspektioner, inspection readiness.")
    para(doc, "Forbedring: cLEAN, LEAN, standard work, 5S, shop floor management, forbedringskø med ejer og "
              "dato, simplificering af processer på tværs af lokationer.")
    para(doc, "Ledelse: op til 25 direkte medarbejdere, coaching, performance management, svære samtaler, "
              "kompetenceudvikling, succession og ledelse af teams på flere lokationer.")
    para(doc, "Drift og supply chain: lager- og driftsprocesser, transport- og distributionskrav, "
              "ressourceplanlægning, leverandører og tværfagligt samarbejde med QA, QC og supply chain.")
    para(doc, "Digitalisering: Power BI, Excel på avanceret niveau, Python, AI-løsninger til beregning og "
              "rapportering, SAP og Dynamics 365 F&O, datadrevet opfølgning og KPI-definition.")
    para(doc, "Projekt og metode: PRINCE2, tids- og ressourceplanlægning, interessenthåndtering, "
              "risikovurdering og opfølgning på handlelister fra runder og audits.")
    para(doc, "Sprog: dansk (modersmål), engelsk (professionelt niveau), persisk (modersmål).")
    para(doc, "Forhold: bosat i Måløv, dansk permanent opholdstilladelse, bosat og arbejdende i Danmark "
              "siden 2010, på plads i Hillerød som udgangspunkt og i Taastrup efter aftale.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
