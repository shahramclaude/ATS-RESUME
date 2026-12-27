#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Boligkontoret_Driftschef.py
Boligkontoret Danmark — Driftschef, afdelingskontoret i Holte. Dansk brev + CV, 4 sider. Frist 17.01.2027.

Stilvalg (style_guard 3/3 mod #522):
  register : Vandhanen der virker (for en beboer er driften en vandhane, en opgang og en vicevært)
  åbning   : G (beboeren vurderer ikke driften på organisationen men på de tre ting, der virker)
  struktur : Menneskene, økonomien, bygningerne
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Boligkontoret_Driftschef.docx")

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
    for line in ("Boligkontoret Danmark", "Afdelingskontoret i Holte"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære rekrutteringsudvalg,", space_after=8)

    para(doc,
         "For en beboer er drift ikke en organisation. Det er en vandhane, der virker, en opgang der bliver "
         "gjort ren, og en ejendomsfunktionær der svarer, når man ringer om formiddagen. Alt det andet, "
         "planerne, budgetterne, møderne og leverandøraftalerne, findes for at gøre de tre ting mulige. Jeg "
         "søger stillingen som driftschef i Holte, fordi det er den sammenhæng, jeg gerne vil lede i: en "
         "drift, hvor kvaliteten bliver bedømt af nogen, der bor i bygningen og ikke af nogen, der læser "
         "en rapport om den.")

    para(doc,
         "Jeg har femten år med teknisk drift, vedligehold og ledelse bag mig, heraf de sidste år med "
         "eget P&L-ansvar og personaleansvar i en servicevirksomhed, hvor kunden kunne ringe og klage "
         "direkte til mig. Jeg har ledet håndværkere, teknikere og lærlinge, holdt "
         "regnskabs- og budgetopfølgning, udarbejdet anlægsbudgetter, indhentet tilbud og haft "
         "leverandørkontakten, og jeg har stået med fagtilsyn og koordinering af entreprenører i "
         "renoverings- og ombygningsprojekter. Det er den slags hverdag, hvor en eltavle, et ventilationsanlæg "
         "og et budget på samme tid kan være mit ansvar, og hvor det sjældent er den mest spændende opgave, "
         "der haster mest.")

    para(doc,
         "Det, jeg ikke bringer, er kendskab til den almene sektor. Jeg har arbejdet med bestyrelser og "
         "politiske udvalg i andre sammenhænge, og jeg kender forskellen mellem at træffe en faglig "
         "beslutning og at skulle have den godkendt, men beboerdemokrati, boliglovgivning og de aftaler, "
         "der styrer en almen boligafdeling, skal jeg lære. Det er også derfor, jeres formulering om, at "
         "kendskab til den almene sektor og beboerdemokrati, er det en fordel - ellers lærer du det hos os, "
         "er en af grundene til, at jeg søger: I skriver selv, at det kan læres, og det er en ærlig ramme at "
         "komme ind i.")

    para(doc,
         "Boligkontoret Danmark administrerer almene boliger for en lang række boligselskaber og "
         "boligforeninger. Daglig drift og vedligeholdelse løses tæt på beboervalgte bestyrelser og i de "
         "enkelte boligafdelinger, og den del af opgaven kommer jeg fra teknisk drift og ejendomsdrift. "
         "Beboerdemokratiet og den almene sektor er det kendskab, jeg skal opbygge.")

    h1(doc, "Menneskene")

    para(doc,
         "En driftschef bliver vurderet på, hvordan det går medarbejderne, ikke på hvor mange møder der "
         "blev holdt. Jeg har prøvet at lede både i medvind og i perioder, hvor der var for meget at lave og "
         "for få hænder, og det, der holdt folk, var forudsigelighed: klare rammer, en leder der kunne træffes, "
         "og en plan der ikke blev lavet om hver uge. Jeg har siddet med MUS-samtaler, udviklingsplaner, "
         "lærlinge og rekruttering, og jeg har selv været den, der tog telefonen, når en kunde klagede over "
         "en opgave, en medarbejder havde løst.")

    bullet(doc,
           "Personaleansvar med op til 25 medarbejdere, heraf håndværkere, teknikere, specialister og "
           "lærlinge, og med matrixansvar på tværs af fagområder.")
    bullet(doc,
           "Synlig leder i hverdagen: tavlemøder, rundering på anlæg og lokaler, og en fast tid hvor "
           "medarbejderne kunne komme uden at skulle booke den.")
    bullet(doc,
           "Klare rammer pr. medarbejder, med hvad man ejer, hvad der bliver målt, og hvem der dækker, når "
           "man er væk.")
    bullet(doc,
           "Kompetencer sat i spil på tværs af driftsområdet, så en dygtig håndværker også kunne bruges "
           "uden for sin egen afdeling, når der var brug for det.")
    bullet(doc,
           "Arbejdsmiljø prioriteret konkret: sikkerhedsrunderinger, nærved-hændelser registreret, APV fulgt "
           "op og lærlinge taget alvorligt fra dag et.")

    h1(doc, "Økonomien")

    para(doc,
         "Drift er også et regnestykke, og et regnestykke, der bliver forklaret ordentligt, holder længere. "
         "Jeg har haft fuldt P&L-ansvar i egen virksomhed og i en teknisk afdeling, med månedlig opfølgning, "
         "afvigelsesforklaringer og de beslutninger, der følger, når et tal ikke holder. Jeg har udarbejdet "
         "anlægsbudgetter til forbedringsarbejder, indhentet tilbud fra flere leverandører og skrevet "
         "sammenligningerne, så en godkendelse kunne gives på et oplyst grundlag.")

    bullet(doc,
           "Regnskabs- og budgetopfølgning med afvigelser forklaret i klartekst, så en bestyrelse uden "
           "teknisk baggrund kunne se, hvad pengene gik til.")
    bullet(doc,
           "Anlægsbudgetter til forbedrings- og renoveringsarbejder med tilbud, alternativer og den "
           "konsekvens, det ville få at vente et år.")
    bullet(doc,
           "Tilbudsindhentning og leverandørvurdering med pris, kvalitet og responstid i samme billede, og "
           "med en beslutning der kunne forsvares bagefter.")
    bullet(doc,
           "Leverandørkontakt og kontraktforhandling om omfang, pris, tidsplan og acceptkriterier, med "
           "opfølgning når en aftale ikke blev holdt.")
    bullet(doc,
           "Indkøb og reservedelsstyring, så en kritisk del var tilgængelig uden at binde kapital i dele, "
           "ingen havde brug for.")

    h1(doc, "Bygningerne")

    para(doc,
         "Jeg kommer fra det tekniske, og det er en fordel i en driftschefstilling, fordi jeg kan gå ind i en "
         "sag uden at vente på, at nogen oversætter den. El, varme, ventilation, "
         "CTS/BMS og KNX har været mit daglige terræn, sammen med højspænding, forsyningsanlæg, "
         "vedligeholdelsesplaner og "
         "anlægsgennemgange i miljøer, hvor rådighed var selve leverancen. Jeg har projekteret, "
         "koordineret og ført tilsyn, og jeg har set, hvad der sker med en bygning, når "
         "vedligeholdelsen bliver udskudt i tre år i træk.")

    bullet(doc,
           "Ejendoms- og anlægsdrift med el, varme, ventilation, CTS/BMS og KNX, og med det vedligehold, "
           "der skal til for at undgå, at små fejl bliver store regninger.")
    bullet(doc,
           "Fagtilsyn og koordinering af entreprenører i renoverings- og ombygningsprojekter, med "
           "kvalitetskontrol, sikkerhed og fremdrift på samme gennemgang.")
    bullet(doc,
           "Renoverings- og forbedringsarbejder beskrevet med tekniske krav og udbudsmateriale, så "
           "tilbuddene kunne sammenlignes og ikke bare summeres.")
    bullet(doc,
           "Vedligeholdelsesplaner og servicekontrakter fulgt op med intervaller, responstider og "
           "dokumentation, så en opgave blev lukket og ikke bare udskudt.")
    bullet(doc,
           "Sikkerhed i praksis: LOTO, risikovurdering og sikkerhedsrunderinger, også når opgaven skulle "
           "løses hurtigt.")

    para(doc,
         "Kulturen i Boligkontoret Danmark er beskrevet med ord, jeg genkender fra min egen hverdag. Vi "
         "prioriterer det sociale fællesskab og lægger vægt på mange gode grin i løbet af dagen, står der, "
         "og det er ikke en detalje i en driftsorganisation, hvor dagene kan være lange. At vi vægter "
         "grundig oplæring og løbende faglig sparring højt er den anden grund til, at jeg søger: jeg har "
         "selv haft mest glæde af de steder, hvor nogen tog sig tid til at forklare, hvorfor tingene bliver "
         "gjort, som de bliver.")

    para(doc,
         "Sætter det gode arbejdsmiljø for medarbejderne højt og værdien af at være en synlig leder, der "
         "lytter til medarbejdernes ønsker og behov er de krav, jeg selv ville have skrevet. At der er en "
         "høj medarbejdertrivsel kommer ikke af et program, men af at medarbejderne ved, hvad der "
         "forventes, og af at der bliver lyttet, før beslutningen er taget.")

    para(doc,
         "Jeg kan skelne mellem politik og drift, og det er den sværeste del af rollen: en bestyrelse skal "
         "have klare faglige oplæg, og driften skal ikke forveksles med en afstemning. Bestyrelser og "
         "udvalg har jeg arbejdet med i andre sammenhænge, så balancen mellem at rådgive og at beslutte "
         "kender jeg.")

    para(doc,
         "De første 100 dage vil jeg bruge på at komme rundt i boligafdelingerne, møde ejendomsfunktionærer "
         "og de lokale ledere, og læse de aftaler og budgetter, der styrer mit område, før jeg ændrer noget. "
         "Praktisk har jeg kørekort og bil til rådighed, og de 25-30 aftenmøder om året er en del af "
         "arbejdet, som jeg tager med.")

    para(doc,
         "Et uhøjtideligt arbejdsmiljø, godt humør og kollegial støtte er det, jeg selv prøver at skabe, og "
         "en driftschefsgruppe, der er præget af et tæt samarbejde, lyder som et sted, hvor man bliver "
         "dygtigere af at være ny. Den mangfoldighed ser vi som en styrke skriver I, og i en organisation "
         "med 24 kolleger og mange fagligheder er det ikke et princip, men en forudsætning for at løse "
         "opgaven.")

    para(doc,
         "I skriver, at I vil skabe en effektiv drift af høj kvalitet og leverer serviceydelser der "
         "afspejler vores høje ambitioner om ordentlighed og nærvær i opgaveløsningen. Det er den slags "
         "drift, jeg kan stå inde for, og jeg vil gerne gøre det sammen med et team, hvor der bliver grinet "
         "undervejs.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Drifts- og personalechef med femten års ansvar for teknisk drift, vedligehold og ledelse i "
         "serviceorienterede organisationer: el, varme, ventilation, CTS/BMS og KNX, forsyningsanlæg og "
         "bygningsdrift. Har haft fuldt P&L-ansvar, personaleansvar og kundekontakt i samme rolle, og er "
         "vant til at blive målt på rådighed, kvalitet og økonomi på én gang.")

    para(doc,
         "Økonomi i praksis: regnskabs- og budgetopfølgning med afvigelsesforklaringer, anlægsbudgetter til "
         "forbedrings- og renoveringsarbejder, tilbudsindhentning og leverandørkontakt med pris, kvalitet "
         "og responstid i samme beslutning.")

    para(doc,
         "Bygninger og projekter: vedligeholdelsesplaner, anlægsgennemgange, fagtilsyn og koordinering af "
         "entreprenører i renoverings- og ombygningsprojekter, med sikkerhed og dokumentation som en fast "
         "del af udførelsen. Dansk og engelsk på professionelt niveau, kørekort og bil til rådighed, og "
         "indstillet på de ca. 25-30 aftenmøder, rollen indebærer.")

    h1(doc, "Prioriteringer")

    bullet(doc,
           "Synlig ledelse med faste mødepunkter og en åben dør, så medarbejderne vidste, hvornår de kunne "
           "komme, og hvem der lyttede.")
    bullet(doc,
           "Klare rammer og tydelige forventninger pr. medarbejder, med ansvar, målinger og afløsning "
           "skrevet ned.")
    bullet(doc,
           "Kompetencer sat i spil på tværs af driftsområdet, så en specialist også kunne bruges uden for "
           "egen afdeling.")
    bullet(doc,
           "Arbejdsmiljø og sikkerhed som faste punkter, med nærved-hændelser registreret og lærlinge "
           "inddraget fra første dag.")
    bullet(doc,
           "Regnskabs- og budgetopfølgning med afvigelser forklaret i klartekst for både ledelse og "
           "bestyrelser.")
    bullet(doc,
           "Anlægsbudgetter og forbedringsarbejder med tilbud, alternativer og konsekvensen ved at vente.")
    bullet(doc,
           "Leverandørkontakt og tilbudsvurdering med pris, kvalitet og responstid i samme billede.")
    bullet(doc,
           "Projektledelse af renoveringsprojekter og forbedringsarbejder, med fagtilsyn, koordinering af "
           "entreprenører og kvalitetskontrol.")
    bullet(doc,
           "Vedligeholdelsesplaner og servicekontrakter fulgt op med intervaller, responstider og "
           "dokumentation.")
    bullet(doc,
           "Ejendoms- og anlægsdrift med el, varme, ventilation, CTS/BMS og KNX, og med øje for hvad "
           "udskudt vedligeholdelse koster senere.")
    bullet(doc,
           "Interessenter og kommunikation i organisationer med mange interesser, hvor den samme "
           "beslutning skulle forklares i flere retninger.")
    bullet(doc,
           "Samarbejde med bestyrelser og udvalg i andre sammenhænge, med respekt for forskellen mellem "
           "faglig rådgivning og politisk beslutning.")
    bullet(doc,
           "Administration og administrative opgaver samt ad hoc-sager håndteret uden at det planlagte "
           "arbejde blev glemt.")
    bullet(doc,
           "Udvikling af driften sammen med brugerne, med forbedringer prioriteret efter nytte og ikke "
           "efter hvem der spurgte først.")

    h1(doc, "Udvalgte leverancer")

    bullet(doc,
           "Egen servicevirksomhed drevet med fuldt P&L-ansvar, hvor responstider, kvalitet og "
           "medarbejdertrivsel blev fulgt månedligt med samme vægt som indtjeningen.")
    bullet(doc,
           "Anlægsbudgetter og tilbudsindhentning gennemført til forbedrings- og renoveringsarbejder, med "
           "beslutningsgrundlag der kunne godkendes uden møde.")
    bullet(doc,
           "Renoverings- og ombygningsprojekter ført med fagtilsyn og entreprenørkoordinering, fra "
           "tekniske krav til afleveret arbejde.")
    bullet(doc,
           "Kritisk teknisk drift døgnet rundt med vedligeholdelsesplaner og procedurer, der holdt "
           "anlægget kørende gennem ombygninger.")
    bullet(doc,
           "37 samtidige CAPEX-projekter i reguleret miljø med nul kritiske fund ved inspektion, fordi "
           "afvigelser blev rejst undervejs.")
    bullet(doc,
           "Håndværkere, teknikere og lærlinge uddannet og givet ansvar, med de fleste af dem stadig i "
           "faget flere år senere.")
    bullet(doc,
           "Sikkerhedskultur holdt ved lige gennem nærved-hændelser, APV og tavlemøder, med "
           "medarbejderne som dem, der rejste de fleste observationer.")
    bullet(doc,
           "Vedligeholdelses- og servicemodeller standardiseret på tværs af lokaliteter, så en løsning fra "
           "et sted blev til en procedure på de andre.")
    bullet(doc,
           "Leverandørkontrakter forhandlet med omfang, responstid og acceptkriterier, og fulgt op med "
           "eskalation når en aftale ikke blev holdt.")
    bullet(doc,
           "Besparelser og kvalitetsløft opnået ved at samle indkøb og serviceniveau frem for at spare på "
           "vedligeholdelsen.")
    bullet(doc,
           "Medarbejdertrivsel holdt høj gennem forudsigelighed, udviklingssamtaler og lærlinge, der blev "
           "og blev dygtige.")
    bullet(doc,
           "Rapportering og ledelsesoversigter bygget i Excel, Power BI og Python, hvor tal kunne spores "
           "tilbage til kilden.")

    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)

    h1(doc, "Erfaring")

    para(doc, "Data Power Consultant ApS · København · CTO for AI-afdelingen og ansvarlig for "
              "el- og ventilationsteknik (LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 til nu · fuldt P&L-ansvar, 4-10 specialister", space_after=3, keep_with_next=True)
    bullet(doc,
           "Personale- og driftsansvar for en teknisk afdeling, med budget, kunder og leverandører i "
           "samme rolle.")
    bullet(doc,
           "El- og ventilationsteknik projekteret og idriftsat, med fagtilsyn og koordinering af "
           "entreprenører.")
    bullet(doc,
           "Rapporter og ledelsesoversigter bygget i Python, SQL og Power BI, med data sporet tilbage til "
           "kilden.")

    para(doc, "ELOHVAC ApS · København · Ejer og teknisk direktør, elautoriseret maskinmester (LV/MV/HV)",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "Maj 2023 til november 2026 · fuldt P&L-ansvar, 5 elektrikere og 3 lærlinge", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Servicevirksomhed drevet med ansvar for økonomi, personale, kunder og leverandører, og "
           "responstider og kvalitet målt månedligt.")
    bullet(doc,
           "Tilbud, anlægsbudgetter og regnskabsopfølgning udarbejdet og fulgt op, med afvigelser "
           "forklaret.")
    bullet(doc,
           "Elektrikere og lærlinge rekrutteret, oplært og givet ansvar, med sikkerhedsdisciplin som fast "
           "punkt.")

    para(doc, "Novo Nordisk A/S · Kalundborg og Bagsværd · Senior idriftsættelsesingeniør og "
              "projektleder, elsystem", bold=True, space_after=2, keep_with_next=True)
    para(doc, "November 2022 til juli 2024 · 37 samtidige CAPEX-projekter, 2-10 mio. kr. hver",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Projekter med produktion, kvalitet, leverandører og myndigheder omkring sig, i et miljø hvor "
           "dokumentation og sporbarhed var betingelsen for at levere.")
    bullet(doc,
           "Afvigelser, CAPA og change control med rodårsag og lukning dokumenteret, og med "
           "investeringsforslag overdraget til projektledere.")
    bullet(doc,
           "Aflevering gennem FAT, SAT og IQ/OQ/PQ med nul kritiske fund ved inspektion.")

    para(doc, "Ventek-Air A/S · København · Projektleder, ventilation", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "Januar 2022 til november 2022 · 14 personer, 11 projekter", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Fjorten teknikere og montører ledet på tværs af elleve projekter, med én ressourceoversigt og "
           "én ugentlig gennemgang.")
    bullet(doc,
           "Ændringssager og kundemøder håndteret i grænsefladen mellem salg, teknik og montage.")

    para(doc, "Biofos A/S (Lynetten) · København · Drifts- og vedligeholdelsesleder, værkstedstekniker",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "2017 til 2022 · 24/7 kritisk infrastruktur, SCADA og højspænding", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Kritisk el- og mekanisk drift døgnet rundt: pumper, ventiler, HVAC, højspændingstavler og "
           "SCADA, med oppetid, forebyggende vedligehold og akut fejlfinding.")
    bullet(doc,
           "Skifteholdsdrift med sikkerhedsdisciplin: LOTO, risikovurdering, APV og nærved-hændelser "
           "registreret og fulgt op.")

    para(doc, "ARJ · Teheran · Produktions- og produktchef", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "2003 til 2010 · 12 personer, produktportefølje og lancering", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Tolv personer ledet i produktionen, med lanceringstidspunkt og kvalitetsopfølgning som eget "
           "ansvar.")
    bullet(doc,
           "Produktportefølje styret fra specifikation og leverandørdialog til produktionsstart og "
           "kundelevering.")

    h1(doc, "Uddannelse")

    para(doc, "Maskinmester, B.Tech (EQF6), teknologiledelse og maskinteknik · Maskinmesterskolen "
              "København · 2017-2022 · GPA 7,6/12", space_after=3)
    para(doc, "Elektromekanisk ingeniør (EQF6), el- og maskinanlæg · Teheran Tekniske Universitet · "
              "1999-2003", space_after=3)
    para(doc, "PRINCE2 Foundation · STCW A-III/1 · AMU Køleteknik og klimaanlæg (2021) · HF 2012-2017",
         space_after=3)

    h1(doc, "Kompetencer")

    para(doc, "Ledelse: personaleansvar · MUS og udviklingsplaner · rekruttering · lærlinge · "
              "arbejdsmiljø · APV · sikkerhedsrunderinger · tavlemøder · forandringsledelse", space_after=3)
    para(doc, "Økonomi: P&L-ansvar · økonomistyring · regnskabs- og budgetopfølgning · anlægsbudgetter · "
              "tilbudsindhentning · leverandørkontakt · indkøb · reservedelsstyring", space_after=3)
    para(doc, "Bygninger og drift: el · varme · ventilation · CTS/BMS · KNX · vedligeholdelsesplaner · "
              "anlægsgennemgang · fagtilsyn · entreprenørkoordinering · renovering", space_after=3)
    para(doc, "Sprog: dansk og engelsk på professionelt niveau, persisk som modersmål", space_after=3)
    para(doc, "Øvrigt: kørekort og bil til rådighed · ca. 25-30 aftenmøder om året accepteret · fast "
              "bopæl i Danmark siden 2010 med permanent opholdstilladelse", space_after=3)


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
