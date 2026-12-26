#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_AFRY_ByggelederElInfra.py
AFRY — Byggeleder til El-infrastrukturprojekter. Dansk dokument, brev plus CV, 4 sider.

Stilvalg (style_guard 3/3 mod #514):
  register : Byggepladsen som kontor (aftalerne gælder kun, hvis de kan holdes på pladsen)
  åbning   : AX (morgenmødet klokken syv, hvor sikkerhed, fremdrift og kvalitet mødes i samme rum)
  struktur : Pladsen, kontrakten, afleveringen
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_AFRY_ByggelederElInfra.docx")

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
    for line in ("AFRY Danmark", "Transmission & Distribution", "Herlev"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære Karl-Emil Steenholt Eliassen,", space_after=8)

    para(doc,
         "Klokken syv om morgenen på en byggeplads bliver dagens sandhed afgjort. Der står "
         "entreprenøren, elektrikerne, kranføreren og tilsynet, og på ti minutter skal nogen kunne svare "
         "på, om arbejdet i dag kan udføres sikkert, om den leverance der mangler, flytter "
         "fremdriften, og hvem der tager ansvar for det. Det møde er ikke en formalitet, og det er ikke "
         "noget, man kan lede fra et regneark. Byggeledelse er at være til stede, hvor arbejdet sker, og "
         "sørge for, at sikkerhed, kvalitet og fremdrift går hånd i hånd, også den dag hvor de tre "
         "ønsker hver sin beslutning.")

    para(doc,
         "AFRY beskriver et engageret fagligt miljø, der rådgiver og gennemfører projekter inden for "
         "højspændingsanlæg, energiforsyning og kritisk infrastruktur. Det er præcis den slags projekter, "
         "jeg gerne vil stå på, fordi de ikke kan løses halvt: et højspændingsanlæg er først færdigt, når "
         "det er testet, dokumenteret og godkendt, og når den, der skal drive det, kan se, hvad der blev "
         "bygget. At der samtidig er mulighed for ansvar og indflydelse på hele projektforløbet, og at "
         "huset har et højt fagligt niveau inden for højspænding, commissioning og "
         "energiinfrastruktur, gør rollen interessant for mig.")

    para(doc,
         "Opslaget nævner ingeniør, maskinmester, el-installatør eller bygningskonstruktør, og jeg kommer "
         "med de to første: jeg er maskinmester og elektromekanisk ingeniør, elautoriseret på MV og HV. "
         "Jeg er en erfaren byggepladsmand i den forstand, at jeg har arbejdet på byggepladsen som fagtilsyn og som den, der koordinerede entreprenører, leverandører og "
         "kundens folk. Jeg har arbejdet med el-tekniske installationer og el-infrastruktur, herunder "
         "transformerstationer og højspændingsanlæg i anlægsprojekter, og jeg har fulgt op på tidsplan, "
         "kvalitet, test, commissioning og aflevering. Jeg skal være ærlig om én ting: jeg har ikke båret "
         "titlen byggeleder. Jeg har båret opgaven, som fagtilsyn, som tilsyn med installationer og som "
         "den, der holdt entreprenørerne til aftalen, og jeg har ledet entrepriser med op til 14 mand og "
         "koordineret tværfaglige projektteams med op til 25 specialister. Det er den erfaring, jeg tager "
         "med ind i byggeledelsen, og den er praktisk, ikke teoretisk.")

    h1(doc, "Pladsen")

    para(doc,
         "En byggeplads belønner den, der kommer tidligt og ser efter. Min erfaring er, at de fleste "
         "konflikter på en plads er varslet tre uger i forvejen, men varslet i en mail, ingen læste, eller "
         "i en tegning, der var tegnet om uden at nogen fortalte det. Derfor går jeg efter den daglige "
         "koordinering og opfølgning på aktiviteterne, hvor aftaler bliver til noget, der kan holdes.")

    bullet(doc,
           "Daglig koordinering på byggepladsen med mødeledelse om morgenen, runder på pladsen og en "
           "opgave liste, der bliver lukket, før den bliver lang.")
    bullet(doc,
           "Entreprenører, leverandører, rådgivere, kundens repræsentanter og øvrige interessenter holdt i "
           "samme version, med én aftale og én dato pr. leverance.")
    bullet(doc,
           "Eltekniske installationer og el-infrastruktur koordineret med de byggetekniske arbejder, så "
           "kabler, fundamenter og stålkonstruktioner ikke venter på hinanden i den forkerte rækkefølge.")
    bullet(doc,
           "Højspændingsanlæg og transformerstationer koordineret med leverandør og netejer, med "
           "klarmelding, spændingssættelse og sikkerhedsafstande aftalt, før arbejdet begynder.")
    bullet(doc,
           "Sikkerhed først i praksis: arbejdsmiljø på pladsen, instrukser der bliver fulgt, og en "
           "sikkerhedsorienteret tilgang, der ikke bliver mindre, fordi tidsplanen strammer.")
    bullet(doc,
           "Systemer og grænseflader mellem el, byggeri og drift gennemgået, så et anlæg ikke bliver "
           "bygget færdigt uden den styring, det skal forbindes til.")

    h1(doc, "Kontrakten")

    para(doc,
         "En byggesag er også en kontrakt, og den del bliver ofte overset, når teknikken fylder. Jeg har "
         "arbejdet med udbud og tilbud, med aftalegrundlag og med de ændringer og ekstraarbejder, der "
         "altid kommer, og jeg ved, at en sag bliver dyr, når den bliver behandlet som en "
         "diskussion i stedet for som en dokumenteret ændring.")

    bullet(doc,
           "Kontrakter, standarder, myndighedskrav og projektmateriale fulgt som rammen for arbejdet, "
           "med afvigelser skrevet ned i stedet for aftalt mundtligt.")
    bullet(doc,
           "Ændringer og ekstraarbejder håndteret med dokumentation, begrundelse og økonomi, så "
           "kontraktuelle forhold bliver afklaret, mens arbejdet er i gang.")
    bullet(doc,
           "Rapportering til projektorganisationen i fast rytme, med fremdrift, risici og "
           "beslutningspunkter, der kan læses af en styregruppe uden forklaring.")
    bullet(doc,
           "Kontraktstyring som samarbejde og ikke som konflikt, for entreprenøren leverer bedst, når "
           "vedkommende ved, hvad der bliver målt på.")
    bullet(doc,
           "Risici identificeret tidligt, med en plan for hvad der sker, hvis en leverance eller en "
           "tilladelse kommer senere end aftalt, og med risiko og økonomi lagt frem i samme møde.")

    h1(doc, "Afleveringen")

    para(doc,
         "Et projekt er ikke færdigt, når det sidste kabel er trukket. Det er færdigt, når det er testet, "
         "dokumenteret og afleveret, og når driften kan overtage uden at skulle rekonstruere historikken. "
         "Jeg har stået på den anden side som driftsleder på kritisk infrastruktur, og jeg ved præcis, "
         "hvad der irriterer en driftsorganisation, når den overtager et anlæg.")

    bullet(doc,
           "Test og commissioning planlagt fra starten, med acceptkriterier skrevet ned, før nogen "
           "bestiller udstyr.")
    bullet(doc,
           "Aflevering med dokumentation der er opdateret undervejs, så som bygget betyder som bygget og "
           "ikke som tegnet i foråret.")
    bullet(doc,
           "Kvalitetssikring af egne og andres leverancer, med egenkontrol, tilsyn og en "
           "gennemgang, der finder fejlen før driften gør.")
    bullet(doc,
           "Myndighedsgodkendelser og sikkerhedsgodkendelse af personer og anlæg håndteret som en del af "
           "tidsplanen og ikke som noget, der kommer efter.")
    bullet(doc,
           "Idriftsættelse og overlevering gennemført med driftens folk til stede, så viden bliver "
           "overdraget og ikke bare arkiveret.")

    h1(doc, "Kulturen")

    para(doc,
         "AFRY skriver, at sparring, feedback og teamwork er nøgleord i hverdagen, og at I efterstræber "
         "en venlig og rummelig kultur med respekt for hinanden, og at stillingen kræver en "
         "sikkerhedsorienteret tilgang samt gode kommunikations- og samarbejdsevner. På en byggeplads er "
         "det ikke en blød værdi. Det er forudsætningen for, at en elektriker tør sige, at fundamentet ikke passer, før "
         "der bliver støbt. At I arbejder bevidst med inklusion og diversitet, og at hos os kan du være "
         "dig selv, betyder i praksis, at uenighed bliver faglig og ikke personlig, og det er den form "
         "for kommunikation, jeg selv praktiserer.")

    para(doc,
         "Jeg tror på, at trivsel skaber resultater, fordi et projekt med pres bliver båret af mennesker, "
         "der har det godt nok til at sige fra i tide, og fordi en byggeplads med højt tempo er det "
         "sidste sted, hvor nogen skal holde mund med en bekymring. At sociale arrangementer er en del af "
         "huset, og at digitalisering og bæredygtighed er strategiske pejlemærker, passer til den måde, "
         "jeg arbejder på: projekter fra A-Z, og på tværs af fag og landegrænser, giver et globalt udsyn "
         "med lokal indsigt, og det er den kombination, der gør, at man kan skabe værdi for kommende "
         "generationer og være med til at drive omstillingen til et bæredygtigt og resilient samfund, "
         "samtidig med at anlægget bliver bygget ordentligt.")

    h1(doc, "Det vil jeg lære først")

    para(doc,
         "Jeg kommer ikke med en færdig mening om, hvordan AFRY leder en byggeplads. Jeg kommer med en "
         "rækkefølge, hvor jeg lærer, før jeg foreslår.")

    bullet(doc,
           "Hvordan I driver byggeledelse i dag: hvilke møder, hvilke skabeloner og hvilke grænseflader "
           "til projektledelsen der allerede virker.")
    bullet(doc,
           "Hvordan sikkerhed og arbejdsmiljø er organiseret på jeres pladser, så min praksis passer ind "
           "i jeres og ikke bliver et særtiltag.")
    bullet(doc,
           "Hvilke kunder og netejere I arbejder med, og hvad de kræver ved spændingssættelse, "
           "klarmelding og dokumentation.")
    bullet(doc,
           "Hvor jeg skal dybere ned i konstruktionsarbejder som jordarbejder, beton og bygninger, så "
           "jeg kan føre tilsyn med hele pladsen og ikke kun med el-delen.")

    h1(doc, "De første 90 dage")

    para(doc,
         "Dag 1 til 30: på pladsen med den byggeleder, jeg skal afløse eller arbejde sammen med, læse "
         "projektmaterialet og møde entreprenørerne, så jeg kender navnene, før jeg kender sagerne. Dag "
         "31 til 60: have haft ansvar for den daglige koordinering på en afgrænset del af pladsen, have "
         "været igennem jeres sikkerheds- og kvalitetssystem og have ført tilsyn med en selvstændig "
         "entreprise. Dag 61 til 90: stå med den daglige byggeledelse på et afgrænset område, have "
         "lukket de første ændringssager korrekt og have en plan for, hvordan jeg tager større "
         "højspændingsprojekter som byggeleder.")

    para(doc,
         "Jeg bor i Måløv, har kørekort og bil og rejser gerne mellem byggepladserne, også når de ligger "
         "uden for Sjælland, for byggeledelse foregår der, hvor arbejdet er. Jeg kan gennemgå "
         "baggrundstjek og opnå den nødvendige sikkerhedsgodkendelse, og jeg har boet og arbejdet i "
         "Danmark siden 2010 på en permanent opholdstilladelse. Jeg fortæller gerne om en sag, hvor "
         "tilsynet stoppede et arbejde, før det blev dyrt, og om hvordan jeg holder et morgenmøde, når "
         "tidsplanen gør ondt.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Maskinmester og elektromekanisk ingeniør, elautoriseret på MV og HV, med erfaring fra "
         "byggepladser, entrepriser og tekniske installationsprojekter. Har arbejdet som fagtilsyn og "
         "koordineret entreprenører, leverandører, rådgivere og kundens repræsentanter, og har ført "
         "tilsyn med el-tekniske installationer og el-infrastruktur.")

    para(doc,
         "Har arbejdet med højspændingsanlæg og transformerstationer i anlægsprojekter, med "
         "myndighedskrav, standarder og projektmateriale som ramme, og med opfølgning på tidsplaner, "
         "kvalitet, risici, test, commissioning og aflevering. Har været driftsleder på kritisk "
         "infrastruktur i døgn drift og ved, hvad en driftsorganisation har brug for ved overtagelse.")

    para(doc,
         "Søger rollen som byggeleder i AFRY Transmission & Distribution for at stå på pladsen i "
         "samfundskritiske højspændingsprojekter, hvor sikkerhed, kvalitet og fremdrift skal holdes i "
         "samme samtale, og hvor muligheden for ansvar og indflydelse på hele projektforløbet er det, "
         "der gør arbejdet værd at tage på.")

    h1(doc, "Prioriteringer og tilgang")

    bullet(doc, "Sikkerhed før fremdrift, fordi en plads, der er utryg, aldrig bliver hurtig.")
    bullet(doc, "Morgenmødet som styringsværktøj, med aftaler, ansvar og dato, der bliver skrevet ned.")
    bullet(doc, "Runder på pladsen hver dag, fordi papir og virkelighed ikke altid følges ad.")
    bullet(doc, "Aftaler dokumenteret med det samme, så en ændring ikke bliver en diskussion tre uger "
                "senere.")
    bullet(doc, "Fremdrift fulgt på aktiviteter og leverancer, ikke på fornemmelser og på overskrifter i "
                "en rapport.")
    bullet(doc, "Risici på bordet tidligt, med en plan for det, der ikke kan nås, og en eskaleringsvej "
                "der er aftalt på forhånd.")
    bullet(doc, "Entreprenører og leverandører behandlet som samarbejdspartnere, der skal levere igen i "
                "næste fase.")
    bullet(doc, "Kontraktuelle forhold og ekstraarbejder afklaret, mens arbejdet er i gang.")
    bullet(doc, "Kvalitetssikring og egenkontrol som fast rutine, også når tidsplanen presser.")
    bullet(doc, "Arbejdsmiljø taget alvorligt i detaljen, med instrukser, sikkerhedsrundering og "
                "opfølgning.")
    bullet(doc, "Kommunikation skrevet, så den kan læses af en, der ikke var med i mødet.")
    bullet(doc, "Tværfaglige grænseflader ejet af nogen, så el, byggeri og drift ikke venter på "
                "hinanden.")
    bullet(doc, "Test og commissioning planlagt fra starten, med acceptkriterier og ansvar.")
    bullet(doc, "Aflevering planlagt som en aktivitet med dato, ikke som noget, der sker til sidst.")
    bullet(doc, "Beslutninger nedskrevet med begrundelse, så eftertiden kan se, hvad der blev fravalgt.")
    bullet(doc, "Erfaring delt med kolleger, så viden ikke bliver personafhængig.")
    bullet(doc, "Dansk og engelsk brugt om hinanden, så leverancer kan læses af alle i projektet.")
    bullet(doc, "Rejser mellem byggepladser taget som en del af jobbet, fordi pladsen er kontoret.")

    h1(doc, "Udvalgte leverancer")

    bullet(doc, "Fagtilsyn og koordinering af entreprenører på tekniske installationsprojekter, med "
                "sikkerhed, kvalitet og fremdrift fulgt i samme rytme.")
    bullet(doc, "Højspændingsanlæg og transformerstationer koordineret i anlægsprojekter med leverandør, "
                "netejer og myndighed.")
    bullet(doc, "El-infrastruktur og eltekniske installationer leveret i projekter, hvor "
                "byggetekniske arbejder som fundamenter og stålkonstruktioner gik forud.")
    bullet(doc, "Udbud, tilbud og aftalegrundlag håndteret, med ændringer og ekstraarbejder dokumenteret "
                "undervejs.")
    bullet(doc, "37 samtidige CAPEX-projekter i GMP-regulerede miljøer planlagt og fulgt til aflevering "
                "med nul kritiske fund ved inspektion.")
    bullet(doc, "Anlæg testet og idriftsat med FAT/SAT og IQ/OQ/PQ, med dokumentation opdateret "
                "undervejs og overleveret som bygget.")
    bullet(doc, "Entrepriser ledet med op til 14 mand og tværfaglige projektteams med op til 25 "
                "specialister.")
    bullet(doc, "Ventilations- og klimaanlæg projekteret og leveret til industri- og erhvervskunder, med "
                "indregulering og aflevering som dokumenteret proces.")
    bullet(doc, "Drift og vedligehold på kritisk infrastruktur i døgn drift, med skiftehold, "
                "beredskab og dokumenteret opfølgning.")
    bullet(doc, "Kvalitetssikring af egne og andres leverancer, med tilsyn, kontrol og afvigelser lukket "
                "før aflevering.")
    bullet(doc, "Rapportering til projektorganisation og ledelse, med fremdrift, risici og "
                "beslutningspunkter på skrift.")
    bullet(doc, "Digitale værktøjer bygget til opfølgning og rapportering, så fremdrift kunne læses på "
                "data frem for på fornemmelser.")

    h1(doc, "Erfaring")

    para(doc, "Data Power Consultant ApS · København · CTO, AI-afdeling, og ansvarlig for el-teknik og "
              "ventilation (LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 til nu · fuldt P&L-ansvar, 4-10 specialister", space_after=3, keep_with_next=True)
    bullet(doc, "El- og ventilationsteknik på industri- og erhvervsprojekter, med myndighedsforhold og "
                "dokumentation som eget ansvar.")
    bullet(doc, "Koordinering af leverandører og samarbejdspartnere på pladsen, fra tilbud til "
                "aflevering.")
    bullet(doc, "AI- og dataløsninger leveret, med acceptkriterier aftalt før opstart.")

    para(doc, "ELOHVAC · Storkøbenhavn · Indehaver og teknisk direktør", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "maj 2023 til november 2026 · fuldt P&L-ansvar, 5 elektrikere og 3 lærlinge",
         space_after=3, keep_with_next=True)
    bullet(doc, "Entrepriser ledet fra tilbud til aflevering, med udbud, aftalegrundlag og opfølgning "
                "som egen opgave.")
    bullet(doc, "Eltekniske installationer udført og koordineret med kundens øvrige fag og "
                "leverandører.")
    bullet(doc, "Arbejdsmiljø og kvalitet styret via instrukser, sikkerhedsrundering og dokumentation.")

    para(doc, "Novo Nordisk A/S · Kalundborg og Bagsværd · Senior idriftsættelsesingeniør og projektleder, "
              "elsystem", bold=True, space_after=2, keep_with_next=True)
    para(doc, "november 2022 til juli 2024 · 37 CAPEX-projekter, DKK 2-10 mio.", space_after=3,
         keep_with_next=True)
    bullet(doc, "Idriftsættelse og test ledet som projektleder, med protokoller, accept og aflevering "
                "under GMP, FDA og EMA.")
    bullet(doc, "Højspænding og lavspænding i anlægsprojekter, med myndighedskrav og dokumentation som "
                "fast ramme.")
    bullet(doc, "Tværfaglig koordinering af op til 25 specialister gennem projekterne.")

    para(doc, "Ventek-Air A/S · Storkøbenhavn · Projektleder, ventilation og klima", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "januar 2022 til november 2022 · 14 personer, 11 projekter", space_after=3,
         keep_with_next=True)
    bullet(doc, "Entreprise med 14 personer ledet på pladsen, med fremdrift, økonomi og kvalitet som "
                "eget ansvar.")
    bullet(doc, "Ventilations- og klimaanlæg projekteret og leveret til industri- og erhvervskunder.")

    para(doc, "Biofos og Lynetten · København · Vedligeholdelses- og driftsleder", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "2017 til 2022 · døgnbemandet kritisk infrastruktur", space_after=3, keep_with_next=True)
    bullet(doc, "24/7 drift og vedligehold på procesanlæg, pumper, ventiler, kedler og "
                "højspændingsanlæg.")
    bullet(doc, "Skiftehold ledet med klare forventninger, beredskab og dokumenteret opfølgning.")

    para(doc, "ARJ · Teheran · Projektleder og mekanikansvarlig", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "2003 til 2010 · 12 mekanikere og teknikere", space_after=3, keep_with_next=True)
    bullet(doc, "Anlægsprojekter med mekaniske og eltekniske installationer designet, bygget og "
                "idriftsat i entreprise.")
    bullet(doc, "Tilsyn og frigivelse af anlæg som eget ansvar.")

    h1(doc, "Uddannelse")

    bullet(doc, "Maskinmester, B.Tech (EQF6), Technology Management and Mechanical Engineering, "
                "Copenhagen School of Marine Engineering & Technology Management, 2017-2022.")
    bullet(doc, "Elektromekanisk ingeniør (EQF6), el- og maskinteknisk anlægsdesign, Tehran Technical "
                "University, 1999-2003.")
    bullet(doc, "Elautoriseret maskinmester (LV/MV/HV), Sikkerhedsstyrelsen, maj 2023.")
    bullet(doc, "PRINCE2 Foundation, projektledelse.")
    bullet(doc, "STCW A-III/1, maskinpasser, maritim basisuddannelse.")
    bullet(doc, "Køleteknik og klimaanlæg (AMU), Mercantec, 2021.")
    bullet(doc, "HF, matematik og fysik, VUC, 2012-2017.")

    h1(doc, "Kompetencer")

    para(doc, "Byggeledelse og plads: daglig koordinering, byggeledelse, tilsyn, fagtilsyn, supervision, "
              "site management, mødeledelse, fremdrift, møde- og safetyrunder samt rapportering.")
    para(doc, "El og infrastruktur: el-tekniske installationer, eltekniske installationer, "
              "højspændingsanlæg, transformerstationer, højspænding og lavspænding, MV/HV, "
              "el-infrastruktur, energiinfrastruktur, energiforsyning og kritisk infrastruktur.")
    para(doc, "Byggeri og anlæg: konstruktionsarbejder, fundamenter, stålkonstruktioner, jordarbejder, "
              "beton og bygninger i begrænset omfang samt tekniske installationer og entreprise.")
    para(doc, "Kontrakt og styring: kontrakter, kontraktstyring, udbud, tilbud, ændringer, "
              "ekstraarbejder, kontraktuelle forhold, tidsplaner, risici, økonomi og projektledelse.")
    para(doc, "Sikkerhed og kvalitet: arbejdsmiljø, sikkerhed, kvalitetssikring, kvalitet, test, "
              "commissioning, idriftsættelse, aflevering og dokumentation.")
    para(doc, "Certificering og myndighed: elautoriseret maskinmester, myndighedskrav, standarder, "
              "projektmateriale, sikkerhedsgodkendelse og baggrundstjek.")
    para(doc, "Sprog: dansk (modersmål), engelsk (professionelt niveau, skrift og tale), persisk "
              "(modersmål).")
    para(doc, "Forhold: bosat i Måløv, kørekort og bil, rejser mellem byggepladser og har Herlev som "
              "udgangspunkt. Dansk permanent opholdstilladelse, bosat og arbejdende i Danmark siden "
              "2010.")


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
