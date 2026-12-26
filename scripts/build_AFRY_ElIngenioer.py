#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_AFRY_ElIngenioer.py
AFRY — El-ingeniør, Projects & Engineering, Herlev. Dansk dokument, brev plus CV, 4 sider.

Stilvalg (style_guard 3/3 mod #513):
  register : Egenkontrol som faglighed (kvaliteten sidder i den kontrol, man laver på sit eget arbejde)
  åbning   : AW (egenkontrollen: tavlen der ser rigtig ud på tegningen og alligevel er forkert)
  struktur : Projektering, egenkontrol, drift
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_AFRY_ElIngenioer.docx")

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
    for line in ("AFRY Danmark", "Projects & Engineering", "Herlev"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære Jan Roos,", space_after=8)

    para(doc,
         "En eltavle kan se rigtig ud på en tegning og alligevel være forkert. Der er ikke noget at se på "
         "stregen, men der er noget at se på, når kortslutningsstrømmen, selektiviteten og "
         "kabeldimensioneringen skal hænge sammen med det, tavlen faktisk bliver sat til at drive, og når "
         "myndighedskravene skal kunne dokumenteres uden at nogen skal ringe til den, der tegnede den. "
         "Egenkontrol er for mig ikke en formular, der skal afkrydses til sidst. Det er den kontrol, en "
         "ingeniør laver på sit eget arbejde, før nogen andre ser det, og det er den, jeg bygger mine "
         "leverancer på.")

    para(doc,
         "AFRY beskriver et stærkt fagligt miljø, hvor rådgivning og projektering med fokus på kvalitet, "
         "sikkerhed og bæredygtige løsninger er selve arbejdet, og hvor et højt specialiseret teknisk miljø og "
         "tværfaglige projektteams er en del af hverdagen. Det er netop den slags hus, jeg søger hen imod: "
         "elteknisk projektering for industri og procesindustri, hvor løsningen skal være sikker, "
         "driftssikker og compliant, og hvor der er fagligt tunge kolleger at sparre med, når et anlæg skal "
         "moderniseres uden at produktionen stopper.")

    para(doc,
         "Opslaget nævner el-ingeniør, installatør eller maskinmester, og jeg kommer med den første og den "
         "tredje vej: elektromekanisk ingeniør med speciale i el- og maskinteknisk anlægsdesign, og "
         "desuden maskinmester, elautoriseret på LV, MV og HV. Jeg har haft det faglige ansvar for projektering af "
         "eltavler, forsyning, distribution og tekniske installationer, og jeg har udført egenkontrol og "
         "dokumenteret den i projekterne. Jeg har integreret el med BMS/CTS og SRO, og jeg har arbejdet "
         "med sikringsinstallationer. Jeg har projekteret i pharma- og industrimiljøer med "
         "myndighedskrav og kundekrav som fast ramme, og jeg har været på den anden side af bordet som "
         "entreprenør og set, hvad der sker, når en tavle er tegnet uden at tage højde for den, der skal "
         "bygge og drifte den. Det, jeg ikke kommer med, er installatøruddannelsen. Jeg kommer med "
         "elautorisationen og med projekteringsansvaret, og jeg siger det hellere, end at det skal komme "
         "frem i en samtale.")

    h1(doc, "Projekteringen")

    para(doc,
         "Projektering af elinstallationer til industrielle anlæg handler om at træffe beslutninger i den "
         "rigtige rækkefølge. "
         "Forsyningen skal være fastlagt, før tavlerne placeres, tavlerne skal være fastlagt, før "
         "kablerne dimensioneres, og alle tre skal kunne tåle at blive set efter i sømmene af en "
         "myndighed og af kundens egen drift.")

    bullet(doc,
           "Eltavler, forsyning, distribution og tekniske installationer projekteret med fagligt ansvar, "
           "fra hovedtavle til den enkelte afgang.")
    bullet(doc,
           "Dimensionering af elinstallationer og industriinstallationer, hvor belastning, "
           "kortslutningsforhold og kabelveje bliver regnet igennem og ikke skønnet.")
    bullet(doc,
           "Sikringsinstallationer projekteret og koordineret med de øvrige tekniske discipliner, så "
           "sikkerhed ikke bliver noget, der bliver sat på til sidst.")
    bullet(doc,
           "Projektering i EPLAN, AutoCAD, PCSCHEMATIC og SEE Electrical, med tegninger og lister der kan "
           "bruges af den, der skal bygge tavlen.")
    bullet(doc,
           "BMS/CTS og SRO tænkt ind fra starten, så el, styring og de øvrige fag har en fælles "
           "grænseflade og ikke tre forskellige sandheder.")

    h1(doc, "Egenkontrollen")

    para(doc,
         "Egenkontrol er den billigste kvalitetssikring, der findes, fordi den foregår, før fejlen bliver "
         "dyr. Den skal være skriftlig, ellers er den en mening, og den skal være lavet af den, der har "
         "tegnet, fordi det er der, fejlen sidder.")

    bullet(doc,
           "At udføre egenkontrol og dokumentere den på egne leverancer, med kontrolpunkter der følger "
           "myndighedskrav, kundekrav og de standarder, der er aftalt i projektet.")
    bullet(doc,
           "Kvalitetssikring af tegninger og lister, så det der bliver bygget, er det der blev godkendt, "
           "og så en ændring kan spores til den tegning, den ændrede.")
    bullet(doc,
           "Afleveringsdokumentation og opdateret som bygget undervejs, så driften får det anlæg, der "
           "faktisk står der, og ikke det der stod på tegningen i maj.")
    bullet(doc,
           "FAT/SAT og idriftsættelse brugt som den sidste kontrol af egne antagelser, med afvigelser "
           "skrevet ned og lukket, før anlægget bliver overdraget.")
    bullet(doc,
           "Tværfagligt samarbejde om systemer, der grænser op til el, så tavler, styring og ventilation "
           "bliver projekteret som én installation og ikke tre.")
    bullet(doc,
           "Tekniske beslutninger dokumenteret med begrundelse, så den næste ingeniør kan se, hvad der "
           "blev valgt, og hvad der blev fravalgt og hvorfor.")

    h1(doc, "Driften")

    para(doc,
         "Et anlæg, der er svært at drifte, er ikke færdigt, uanset hvor pænt det er tegnet, og det er "
         "baggrunden for, at jeg går efter sikre, driftssikre og compliant løsninger frem for den "
         "løsning, der er hurtigst at tegne. Jeg har "
         "arbejdet med kritisk infrastruktur i døgn drift, hvor et stop koster penge hver time, og det "
         "præger, hvordan jeg projekterer: adgang til komponenter, mærkning, reservedele og en "
         "fejlretning, der ikke kræver, at nogen finder den oprindelige tegning frem.")

    bullet(doc,
           "Driftssikre og compliant løsninger prioriteret over det, der er hurtigst at tegne, fordi "
           "driftsomkostningen ligger i tyve år og projekteringsbesparelsen i en uge.")
    bullet(doc,
           "Sikkerhed indbygget i designet: beskyttelse, adskillelse og dokumentation, så arbejde på "
           "anlægget kan udføres efter bogen.")
    bullet(doc,
           "Pharma og life science som ramme, hvor GMP-krav og dokumentation er en del af "
           "projekteringen og ikke et bilag bagefter.")
    bullet(doc,
           "Industri og procesindustri, hvor anlægget ofte skal moderniseres i drift, og hvor "
           "ændringer skal planlægges, så produktionen kan fortsætte.")
    bullet(doc,
           "Bæredygtige løsninger, hvor valget af komponenter, tab og levetid bliver regnet med, fordi "
           "energiforbruget er en del af anlæggets samlede økonomi.")

    h1(doc, "Kunden")

    para(doc,
         "I et rådgivende hus er kunden ikke en modtager af tegninger, men en part i beslutningerne. Jeg "
         "har siddet på begge sider af bordet, som entreprenør og som den, der købte rådgivning, og jeg "
         "ved, hvad der gør en ingeniør nem at arbejde med: at vedkommende siger til, når en løsning "
         "bliver dyrere end nødvendigt, og at kunne omsætte planer og tidslinjer til konkrete handlinger "
         "og resultater i stedet for til endnu et bilag.")

    bullet(doc,
           "Kundedialog og workshops, hvor tekniske beslutninger bliver taget med kunden og ikke over "
           "hovedet på driften.")
    bullet(doc,
           "Projektgennemførelse med fokus på kvalitet, tid og økonomi, og med en tydelig eskalering, når "
           "de tre ikke kan opfyldes samtidigt.")
    bullet(doc,
           "Interessenter og entreprenører holdt på samme dokumentation, så et tilbud kan sammenlignes "
           "med et andet uden en mellemregning.")
    bullet(doc,
           "Erfaring fra rådgivende projektering med ABR 18 og de gældende ydelsesbeskrivelser som "
           "aftalegrundlag.")
    bullet(doc,
           "Tidsplan og risiko fulgt i fast rytme, så forsinkelser bliver set, mens de stadig kan "
           "flyttes, og ikke når de er blevet en sag.")

    h1(doc, "Kulturen")

    para(doc,
         "AFRY skriver, at sparring, feedback og teamwork er nøgleord i hverdagen, og at I efterstræber "
         "en venlig og rummelig kultur med respekt for hinanden. For en ingeniør, der skal sige til, når "
         "en tavle ikke kan bygges som tegnet, betyder det noget, at uenigheden bliver faglig og ikke "
         "personlig. At I arbejder bevidst med inklusion og diversitet, og at hos os kan du være dig "
         "selv, er den slags formuleringer, der først viser sig i praksis, når nogen siger noget "
         "upopulært i et møde, og det ansvar tager jeg gerne med mig ind.")

    para(doc,
         "Jeg tror på, at trivsel skaber resultater, fordi et projekt med pres bliver båret af mennesker, "
         "der har det godt nok til at sige fra i tide. At sociale arrangementer er en fast del af huset, "
         "og at digitalisering og bæredygtighed er strategiske pejlemærker, passer godt til den måde, "
         "jeg arbejder på: projekter fra A-Z, og på tværs af fag og landegrænser, giver et globalt udsyn "
         "med lokal indsigt, og det er den kombination, der gør, at man kan skabe værdi for kommende "
         "generationer og være med til at drive omstillingen til et bæredygtigt og resilient samfund "
         "uden at glemme, at anlægget også skal kunne serviceres en tirsdag i februar.")

    h1(doc, "Det vil jeg lære først")

    para(doc,
         "Jeg kommer ikke med et færdigt svar på, hvordan AFRY skal projektere. Jeg kommer med en "
         "rækkefølge, hvor jeg lærer, før jeg foreslår.")

    bullet(doc,
           "Hvilke standarder og tavlekoncepter I bruger, og hvilke erfaringer I ikke vil gentage, for "
           "erfaring er billigere at arve end at gøre selv.")
    bullet(doc,
           "Hvordan egenkontrol og teknisk kvalitetssikring er organiseret i huset, så min praksis "
           "passer ind i jeres og ikke bliver et særtiltag.")
    bullet(doc,
           "Hvor i jeres projekter ændringerne plejer at komme, for det er der, rådgivningen kan spare "
           "kunden mest.")
    bullet(doc,
           "Hvilke kunder der arbejder i pharma og life science, og hvad de kræver ud over det "
           "almindelige, så jeg hurtigt kan blive den, der bliver sat på de opgaver.")

    h1(doc, "De første 90 dage")

    para(doc,
         "Dag 1 til 30: læse jeres standarder og tidligere leverancer, tage med på et igangværende "
         "projekt og møde de kolleger, jeg skal sparre med. Dag 31 til 60: have projekteret en del af en "
         "leverance selv, have været igennem jeres egenkontrol og have fået den læst af en erfaren "
         "kollega. Dag 61 til 90: stå med det faglige ansvar for en afgrænset pakke, levere tegninger og "
         "lister der kan bygges efter, og have en plan for, hvor jeg skal dybere ned, så jeg på sigt kan "
         "gå mod specialisering eller teknisk projektledelse i huset.")

    para(doc,
         "Jeg bor i Måløv, har kørekort og bil og har Herlev som et naturligt udgangspunkt, også når "
         "projekterne ligger andre steder på Sjælland. Jeg taler og skriver dansk og engelsk på "
         "professionelt niveau, så leverancer kan deles med kolleger og leverandører uden for Danmark. "
         "Jeg fortæller gerne om en tavle, hvor egenkontrollen fangede noget, der ellers var gået videre "
         "til bygning, og om hvordan jeg arbejder, når et anlæg skal moderniseres i drift.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Elteknisk ingeniør og maskinmester, elautoriseret på LV, MV og HV, med erfaring fra "
         "projektering af elinstallationer i pharma-, industri- og infrastrukturmiljøer. Har haft det "
         "faglige ansvar for eltavler, forsyning, distribution og tekniske installationer, og har udført "
         "egenkontrol og dokumenteret den i projekterne.")

    para(doc,
         "Har integreret el med BMS/CTS og SRO, arbejdet med sikringsinstallationer og projekteret med "
         "myndighedskrav, kundekrav og standarder som fast ramme. Har været på begge sider af bordet, som "
         "entreprenør og som rådgiver, og har derfor prøvet, hvad der sker, når en tavle er tegnet uden "
         "hensyn til den, der skal bygge og drifte den.")

    para(doc,
         "Søger rollen som El-ingeniør i AFRY Projects & Engineering for at projektere sikre, driftssikre "
         "og compliant elinstallationer til industri- og pharmaprojekter, i et fagligt miljø hvor teknisk "
         "kompleksitet og faglig udvikling går hånd i hånd.")

    h1(doc, "Prioriteringer og tilgang")

    bullet(doc, "Rækkefølgen før hastigheden. Forsyning, tavler og kabler besluttes i den orden, hvor "
                "beslutningerne kan holde.")
    bullet(doc, "Før aflevering er egenkontrol ikke en formalitet. Det, jeg ikke selv har set efter, er "
                "ikke færdigt.")
    bullet(doc, "Dokumentation skrevet mens arbejdet sker, så dokumentationen er en opdatering og ikke en "
                "rekonstruktion.")
    bullet(doc, "Myndighedskrav og kundekrav læst før designet, ikke efter, for et krav man først opdager "
                "til sidst, bliver dyrt.")
    bullet(doc, "Driftssikkerhed vejet tungere end tegningskomfort, fordi anlægget skal leve i tyve år.")
    bullet(doc, "Grænseflader til BMS/CTS, ventilation og de øvrige fag ejet af nogen, så de ikke falder "
                "mellem to møder.")
    bullet(doc, "Standardløsninger genbrugt, hvor de passer, og tilpasset, hvor de ikke gør.")
    bullet(doc, "Struktureret i leverancen, så en kollega kan overtage den uden en gennemgang på tre "
                "timer.")
    bullet(doc, "Løsningsorienteret, når et krav og en virkelighed ikke passer sammen, med alternativet "
                "skrevet ned og prissat.")
    bullet(doc, "Kunden inddraget tidligt, også når svaret er, at løsningen bliver dyrere end håbet.")
    bullet(doc, "Økonomi, tid og kvalitet holdt i samme samtale, for en leverance der kommer for sent, "
                "er sjældent billigere.")
    bullet(doc, "Sikkerhed indbygget fra første skitse, så arbejde på anlægget kan udføres efter bogen.")
    bullet(doc, "Erfaring delt med kolleger, så viden ikke bliver personafhængig.")
    bullet(doc, "Teknisk nysgerrighed holdt ved lige, for et rådgivende hus lever af at vide noget, der "
                "er nyere end sidste projekt.")
    bullet(doc, "Fremdrift fulgt på skrift, med risiko, tidsplan og økonomi gennemgået i fast rytme.")
    bullet(doc, "Dansk og engelsk brugt om hinanden, så leverancer kan læses af alle i projektet.")
    bullet(doc, "Tegninger og lister afleveret i en form, der kan bygges efter, med mærkning og "
                "kabelplaner der matcher den tavle, elektrikeren står med.")
    bullet(doc, "Erfaring med sikringsinstallationer brugt til at tænke sikkerhed ind tidligt, så "
                "anlægget ikke skal bygges om for at blive godkendt.")

    h1(doc, "Udvalgte leverancer")

    bullet(doc, "Eltavler, forsyning og distribution projekteret med fagligt ansvar, fra hovedtavle til "
                "den enkelte afgang.")
    bullet(doc, "Kontrol udført og dokumenteret på egne leverancer, med afvigelser lukket før aflevering.")
    bullet(doc, "El integreret med BMS/CTS og SRO, så styring, overvågning og de øvrige tekniske fag "
                "delte én grænseflade.")
    bullet(doc, "Sikringsinstallationer projekteret og koordineret med de øvrige discipliner.")
    bullet(doc, "37 samtidige CAPEX-projekter i GMP-regulerede miljøer planlagt og fulgt til aflevering "
                "med nul kritiske fund ved inspektion.")
    bullet(doc, "Anlæg idriftsat med FAT/SAT og IQ/OQ/PQ, med afleveringsdokumentation opdateret "
                "undervejs og overleveret som bygget.")
    bullet(doc, "Kontrolpaneler og tavler bygget og idriftsat selv, hvilket gør projekteringen konkret, "
                "når der skal tages hensyn til den, der skal bygge den.")
    bullet(doc, "Ventilations- og klimaanlæg projekteret og leveret til industri- og erhvervskunder, med "
                "indregulering og aflevering som dokumenteret proces.")
    bullet(doc, "El-tekniske anlæg i LV, MV og HV projekteret med myndighedsdokumentation og "
                "idriftsættelsesprotokol.")
    bullet(doc, "Digitale værktøjer bygget til beregning, dokumentation og rapportering, så forbedringer "
                "kunne følges på data frem for på fornemmelser.")
    bullet(doc, "Kundekrav og myndighedskrav gennemgået i fælles workshops, før projekteringen gik i gang, "
                "så ændringer i byggefasen blev færre.")

    h1(doc, "Erfaring")

    para(doc, "Data Power Consultant ApS · København · CTO, AI-afdeling, og ansvarlig for el-teknik og "
              "ventilation (LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 til nu · fuldt P&L-ansvar, 4-10 specialister", space_after=3, keep_with_next=True)
    bullet(doc, "El- og ventilationsteknik på industri- og erhvervsprojekter, med myndighedsforhold og "
                "dokumentation som eget ansvar.")
    bullet(doc, "Projektering og rådgivning med kundekrav og standarder som ramme, fra krav til "
                "aflevering.")
    bullet(doc, "AI- og dataløsninger leveret, med acceptkriterier aftalt før opstart.")

    para(doc, "ELOHVAC · Storkøbenhavn · Indehaver og teknisk direktør", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "maj 2023 til november 2026 · fuldt P&L-ansvar, 5 elektrikere og 3 lærlinge",
         space_after=3, keep_with_next=True)
    bullet(doc, "Elteknisk projektering og udførelse fra tilbud til aflevering, med udbud, aftalegrundlag "
                "og opfølgning som egen opgave.")
    bullet(doc, "Tavler, forsyning og tekniske installationer leveret med egenkontrol og "
                "afleveringsdokumentation.")
    bullet(doc, "Kvalitet og arbejdsmiljø styret via instrukser, dokumentation og faste gennemgange.")

    para(doc, "Novo Nordisk A/S · Kalundborg og Bagsværd · Senior idriftsættelsesingeniør og projektleder, "
              "elsystem", bold=True, space_after=2, keep_with_next=True)
    para(doc, "november 2022 til juli 2024 · 37 CAPEX-projekter, DKK 2-10 mio.", space_after=3,
         keep_with_next=True)
    bullet(doc, "Elsystemer og udstyr idriftsat under GMP, FDA og EMA med FAT/SAT og IQ/OQ/PQ og nul "
                "kritiske fund ved aflevering.")
    bullet(doc, "El integreret med proces, BMS/CTS og drift i pharma- og life science-miljøer.")
    bullet(doc, "Tværfaglig koordinering af op til 25 specialister gennem projekterne.")

    para(doc, "Ventek-Air A/S · Storkøbenhavn · Projektleder, ventilation og klima", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "januar 2022 til november 2022 · 14 personer, 11 projekter", space_after=3,
         keep_with_next=True)
    bullet(doc, "Ventilations- og klimaanlæg projekteret og leveret til industri- og erhvervskunder.")
    bullet(doc, "Fremdrift, økonomi og kvalitet fulgt på 11 samtidige projekter.")

    para(doc, "Biofos og Lynetten · København · Vedligeholdelses- og driftsleder", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "2017 til 2022 · døgnbemandet kritisk infrastruktur", space_after=3, keep_with_next=True)
    bullet(doc, "24/7 drift og vedligehold på procesanlæg, pumper, ventiler, kedler og "
                "højspændingsanlæg, med SCADA og SRO som arbejdsredskab.")
    bullet(doc, "Skiftehold ledet med klare forventninger og dokumenteret opfølgning.")

    para(doc, "ARJ · Teheran · Projektleder og mekanikansvarlig", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "2003 til 2010 · 12 mekanikere og teknikere", space_after=3, keep_with_next=True)
    bullet(doc, "Mekaniske og eltekniske anlæg designet, dimensioneret og idriftsat til industrikunder.")
    bullet(doc, "Teknisk dokumentation og frigivelse af anlæg som eget ansvar.")

    h1(doc, "Uddannelse")

    bullet(doc, "Elektromekanisk ingeniør (EQF6), el- og maskinteknisk anlægsdesign, Tehran Technical "
                "University, 1999-2003.")
    bullet(doc, "Maskinmester, B.Tech (EQF6), Technology Management and Mechanical Engineering, "
                "Copenhagen School of Marine Engineering & Technology Management, 2017-2022.")
    bullet(doc, "Elautoriseret maskinmester (LV/MV/HV), Sikkerhedsstyrelsen, maj 2023.")
    bullet(doc, "PRINCE2 Foundation, projektledelse.")
    bullet(doc, "STCW A-III/1, maskinpasser, maritim basisuddannelse.")
    bullet(doc, "Køleteknik og klimaanlæg (AMU), Mercantec, 2021.")
    bullet(doc, "HF, matematik og fysik, VUC, 2012-2017.")

    h1(doc, "Kompetencer")

    para(doc, "Elteknisk projektering: eltavler, hovedtavle, forsyning, distribution, tekniske "
              "installationer, industriinstallationer, dimensionering af elinstallationer, "
              "sikringsinstallationer, elautorisation LV/MV/HV.")
    para(doc, "Værktøjer: EPLAN, AutoCAD, PCSCHEMATIC, SEE Electrical, dokumentation og som bygget samt "
              "beregning og rapportering i Excel og Power BI.")
    para(doc, "Styring og integration: BMS/CTS, SRO, SCADA, PLC og automatisering, grænseflader til "
              "ventilation, køl og de øvrige tekniske fag.")
    para(doc, "Reguleret miljø: GMP i pharma og life science, myndighedskrav, kundekrav, standarder, "
              "egenkontrol, kvalitetssikring og afleveringsdokumentation.")
    para(doc, "Projekt og rådgivning: teknisk rådgivning, projektledelse, PRINCE2, ABR 18 og "
              "ydelsesbeskrivelser, interessenter, tidsplan, risiko, økonomi og kundedialog.")
    para(doc, "Sprog: dansk (modersmål), engelsk (professionelt niveau, skrift og tale), persisk "
              "(modersmål).")
    para(doc, "Forhold: bosat i Måløv, kørekort og bil, Herlev som naturligt udgangspunkt og projekter "
              "på Sjælland inden for rækkevidde.")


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
