#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_FUJIFILM_SparePartsAssistant.py
FUJIFILM Biotechnologies — Senior Spare Parts Warehouse Assistant, Hillerød. Dansk dokument, 4 sider.

Stilvalg (style_guard 3/3 mod #517):
  register : Reservedelen der ikke findes (en maskine står stille af en pakning, ikke af en strategi)
  åbning   : B (reservedelen der ikke findes, da den skulle bruges, og hvad det koster i nedetid)
  struktur : Lageret, leverandøren, vedligeholdelsen
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_FUJIFILM_SparePartsAssistant.docx")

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
    for line in ("FUJIFILM Biotechnologies", "Technical Planning and Spare Parts", "Hillerød"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære rekrutteringsteam,", space_after=8)

    para(doc,
         "En maskine står næsten aldrig stille, fordi nogen manglede en strategi. Den står stille, fordi "
         "der manglede en pakning, en føler eller et filter, som alle troede var på lager, indtil "
         "teknikeren stod med hånden i skabet og en produktion, der ventede. Nedetid bliver sjældent "
         "skabt af de store beslutninger. Den bliver skabt af en vare, der ikke var der, en genbestilling "
         "der blev sendt en uge for sent, eller en reservedel der hed noget andet i systemet end på "
         "hylden. Det er den slags arbejde, jeg gerne vil stå med: at sørge for, at de rigtige reservedele "
         "og forbrugsvarer er tilgængelige, når de skal bruges.")

    para(doc,
         "FUJIFILM Biotechnologies beskriver et sted, hvor samarbejde, kvalitet og kontinuerlig "
         "forbedring er centralt for, hvordan vi arbejder, og hvor medarbejderne deler viden, tager "
         "ejerskab og arbejder sammen for at understøtte fremstillingen af vigtige biofarmaceutiske "
         "produkter. Det er netop den ramme, jeg søger: et teknisk miljø, hvor præcise data, rettidig "
         "indkøb og effektivt leverandørsamarbejde har direkte betydning for vedligeholdelsens "
         "gennemførelse og den operationelle kontinuitet, og hvor vedligeholdelsessupport er en faglig "
         "rolle og ikke en biopgave.")

    para(doc,
         "Min erfaring dækker reservedelsstyring, teknisk lagerdrift, indkøb og leverandørkontakt, "
         "herunder min/max-styring, genbestilling, varemodtagelse og indgående kontrol med certifikater "
         "og dokumentation, og jeg har holdt stamdata og reservedelskataloger i orden i systemer som SAP "
         "og CMMS. Arbejdet er foregået i GMP-regulerede produktionsmiljøer, hvor dokumentation ikke er noget, "
         "man skriver bagefter, og jeg taler og skriver dansk og engelsk på professionelt niveau. Jeg "
         "kommer fra tekniske lederroller, og det er et bevidst valg at søge et praktisk og struktureret "
         "ansvar tættere på driften: jeg vil gerne have fingeren på den del af maskinrummet, hvor en "
         "korrekt lagerpost betyder, at produktionen kan køre videre. Jeg skal ikke gøre mig klogere på "
         "jeres reservedelsbehov end jer, men jeg kan holde styr på data, leverandører og tid, så de "
         "behov bliver dækket, før de bliver et stop.")

    h1(doc, "Lageret")

    para(doc,
         "Et reservedelslager er kun godt, hvis det kan findes, tælles og stoles på. Det betyder, at "
         "varer bliver lagt på den hylde, systemet siger, at mærkningen passer, og at en bevægelse bliver "
         "registreret, mens den sker. Den slags disciplin har jeg prøvet i miljøer, hvor en forkert "
         "lagerpost kunne betyde en afvigelse og en forklaring til en inspektion.")

    bullet(doc,
           "Reservedele, forbrugsvarer og komponenter styret med min/max, genbestillingspunkter og "
           "sikkerhedslager, så et stop ikke opstår på grund af en tom hylde.")
    bullet(doc,
           "Lagerbeholdning og lagerposter holdt ajour, med løbende optælling og afstemning, så tallet i "
           "systemet også er tallet i skabet.")
    bullet(doc,
           "Varemodtagelse, etikettering og placering gennemført efter fast procedure, så en vare er "
           "sporbar fra modtagelse til udlevering.")
    bullet(doc,
           "Indgående kontrol med certifikater og teknisk dokumentation på tekniske dele, så en "
           "reservedel ikke bliver monteret uden papir på, hvad den er.")
    bullet(doc,
           "Stamdata og reservedelskataloger vedligeholdt, så en teknisk betegnelse, en leverandørs "
           "varenummer og en placeringsangivelse peger på den samme fysiske del.")

    h1(doc, "Leverandøren")

    para(doc,
         "En reservedel findes i praksis ofte kun, fordi en leverandør kan skaffe den, og derfor er "
         "leverandørsamarbejdet en del af lagerets funktion og ikke en separat indkøbsopgave. Jeg har "
         "forhandlet priser, vilkår og leveringstider, og jeg har prøvet, hvad der sker med en tidsplan, "
         "når en leverandør først opdager en specifikation i det øjeblik, varen skal leveres.")

    bullet(doc,
           "Leverandørkontakt med klare specifikationer, priser, vilkår og leveringstider, så en "
           "efterspørgsel kan besvares uden at gætte.")
    bullet(doc,
           "Indkøbsrekvisitioner og indkøbsordrer godkendt og fulgt op inden for det aftalte mandat, med "
           "leveringsdato og alternativ, hvor den findes.")
    bullet(doc,
           "Leverandører brugt som videnskilde om udskiftelighed og alternativer, når den oprindelige "
           "komponent ikke kan skaffes inden for rimelig tid.")
    bullet(doc,
           "Ledetider indarbejdet i planlægningen, så en vare med tolv ugers leveringstid ikke bliver "
           "bestilt i den uge, den skal bruges.")
    bullet(doc,
           "Priser og vilkår fulgt over tid, så en stigning bliver opdaget ved forhandling og ikke ved "
           "årsafslutningen.")

    h1(doc, "Vedligeholdelsen")

    para(doc,
         "Reservedele findes for vedligeholdelsens skyld, og den forbindelse er det, jeg synes er "
         "interessant. Jeg har arbejdet på den anden side som drifts- og vedligeholdelsesleder i døgn "
         "drift, hvor jeg selv har stået med en planlagt opgave og manglet en del, og jeg har prøvet, "
         "hvordan det påvirker tilliden mellem lager og teknikere.")

    bullet(doc,
           "Dele klargjort og samlet til planlagte vedligeholdelsesaktiviteter, så teknikeren får en "
           "pakke og ikke en indkøbsopgave.")
    bullet(doc,
           "Teknikere rådgivet om valg af dele, udskiftelighed og alternativer, med respekt for at den "
           "tekniske vurdering er deres.")
    bullet(doc,
           "Forbrugsmønstre fulgt, så genbestilling bliver baseret på faktisk forbrug og ikke på et "
           "gæt fra sidste år.")
    bullet(doc,
           "Nedetid forebygget ved at kende de kritiske dele, hvor en hylde uden vare stopper en linje, "
           "og prioritere dem først.")
    bullet(doc,
           "Kontinuerlig forbedring brugt i det daglige, med små ændringer i placering, mærkning og "
           "genbestilling frem for et stort projekt hvert andet år.")

    h1(doc, "Kulturen")

    para(doc,
         "FUJIFILM Biotechnologies beskriver en mangfoldig og inkluderende arbejdsplads, der værdsætter "
         "samarbejde, og et sted, hvor vores succes starter med vores medarbejdere. I en funktion som "
         "denne, hvor man samarbejder med vedligehold, produktion, metrologi og label og packaging, "
         "betyder det, at man bliver nødt til at lytte til dem, der bruger delene, og ikke kun til "
         "systemet. At virksomheden samtidig beskriver, at den beriger lokalsamfund, beskytter miljøet "
         "og gentænker sundhedsvæsenets muligheder, passer med, at man gerne vil arbejde et sted, hvor "
         "det, man holder styr på, ender med at gøre en forskel for nogen. At virksomheden samtidig "
         "fremmer vækst og styrker kommende generationer gennem det arbejde, der bliver gjort i "
         "dagligdagen, gør, at man gerne vil være med til at understøtte pålidelig drift et sted, hvor "
         "nogen faktisk har brug for, at det virker.")

    para(doc,
         "Jeg søger rollen, fordi arbejdet med at styre, hvordan reservedele bliver indkøbt, kontrolleret og "
         "klargjort, er præcis den slags ansvar, jeg gerne vil have: tæt på driften, med faglighed i "
         "detaljen og med et resultat, der kan måles på nedetid og på tillid fra teknikerne. Jeg kommer "
         "med en struktureret og servicemindet tilgang, og jeg har lært, at service over for en tekniker "
         "ikke er at sige ja til alt, men at sige præcist, hvornår varen er der.")

    h1(doc, "Det vil jeg lære først")

    para(doc,
         "Jeg kommer ikke med en færdig holdning til, hvordan jeres lager skal styres. Jeg kommer med en "
         "rækkefølge, hvor jeg lærer jeres, før jeg foreslår noget.")

    bullet(doc,
           "Hvilke reservedele der er kritiske for jer, og hvordan den vurdering bliver lavet i dag "
           "sammen med vedligehold.")
    bullet(doc,
           "Hvordan stamdata og reservedelskataloger er bygget op, og hvor der er huller, som giver "
           "unødige stop eller dobbeltlagre.")
    bullet(doc,
           "Hvilke leverandører og aftaler der styrer indkøbene, og hvor leveringstiderne gør mest ondt.")
    bullet(doc,
           "Hvordan et regulatorisk krav påvirker en indgående kontrol her, så jeg gør det på jeres "
           "måde og ikke på min egen.")

    h1(doc, "De første 90 dage")

    para(doc,
         "Dag 1 til 30: lære lageret at kende fysisk, gennemgå de mest brugte reservedele og møde "
         "teknikerne i vedligehold, produktion og metrologi. Dag 31 til 60: have overtaget den daglige "
         "genbestilling på en afgrænset varegruppe, have ryddet op i stamdata på de dele, hvor "
         "betegnelsen ikke stemte, og have været igennem en indgående kontrol efter jeres procedure. Dag "
         "61 til 90: have foreslået min/max-ændringer på de varegrupper, hvor forbruget viser noget "
         "andet end indstillingen, og have en aftale med vedligehold om, hvordan kritiske dele bliver "
         "prioriteret fremover.")

    para(doc,
         "Jeg bor i Måløv og har kort vej til Hillerød, og jeg har kørekort og bil, hvis der skal hentes "
         "noget akut. Jeg arbejder på dansk og engelsk, både skriftligt og mundtligt. Jeg fortæller "
         "gerne om en situation, hvor en genbestilling blev sendt i tide, fordi forbruget blev fulgt, og "
         "om hvordan jeg ville gribe en hylde an, hvor der ligger tre varianter af den samme del.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Teknisk profil med erfaring inden for reservedelsstyring, teknisk lagerdrift, indkøb og "
         "leverandørkontakt fra industri-, forsynings- og GMP-regulerede produktionsmiljøer. Har arbejdet "
         "med min/max, genbestillingspunkter, sikkerhedslager, varemodtagelse, indgående kontrol og "
         "vedligeholdelse af stamdata i SAP og CMMS.")

    para(doc,
         "Har været drifts- og vedligeholdelsesleder i døgn drift og kender vedligeholdelsens behov "
         "indefra, hvilket gør samarbejdet med teknikere, produktion og metrologi konkret. Arbejder "
         "nøjagtigt med lagertransaktioner og teknisk dokumentation og har dansk og engelsk på "
         "professionelt niveau.")

    para(doc,
         "Søger rollen som Senior Spare Parts Warehouse Assistant i Technical Planning and Spare Parts "
         "for at holde reservedele, data og leverandører i orden, så kritiske vedligeholdelsesaktiviteter "
         "kan gennemføres effektivt og med minimal nedetid.")

    h1(doc, "Prioriteringer og tilgang")

    bullet(doc, "Rettidig frem for rigelig. En vare der kommer i tide er bedre end tre der kommer for "
                "sent.")
    bullet(doc, "Data før fornemmelse. Hvis systemet og hylden er uenige, er det en fejl, der skal "
                "rettes samme dag.")
    bullet(doc, "Kritiske dele først, med en aftale med vedligehold om, hvad der aldrig må mangle.")
    bullet(doc, "Forbrugsmønstre fulgt, så min/max bliver justeret efter virkeligheden og ikke efter et "
                "gæt.")
    bullet(doc, "Ledetider ind i planlægningen, så indkøb sker før behovet og ikke efter.")
    bullet(doc, "Indgående kontrol efter procedure, med certifikater og dokumentation lagt på plads med "
                "det samme.")
    bullet(doc, "Leverandører behandlet som samarbejdspartnere, der kan svare hurtigere, når "
                "specifikationen er klar.")
    bullet(doc, "Én vare, ét nummer, én placering, så en tekniker ikke skal gætte på tre hylder.")
    bullet(doc, "Etikettering og placering gjort færdig ved modtagelse, fordi det aldrig bliver nemmere "
                "senere.")
    bullet(doc, "Optælling og afstemning i fast rytme, så en afvigelse bliver fundet, før den bliver et "
                "mønster.")
    bullet(doc, "Rekvisitioner og ordrer godkendt inden for mandat, med opfølgning på dato og alternativ.")
    bullet(doc, "Teknikere rådgivet om alternativer, når den oprindelige del har lang leveringstid.")
    bullet(doc, "Kontinuerlig forbedring i små trin, med ændringer der kan gennemføres i næste uge.")
    bullet(doc, "Dokumentation holdt ajour, fordi den skal kunne tåle en gennemgang uden forklaring.")
    bullet(doc, "Samarbejde på tværs med vedligehold, produktion, metrologi og label og packaging.")
    bullet(doc, "Dansk og engelsk brugt om hinanden, så både leverandører og kolleger er med.")

    h1(doc, "Udvalgte leverancer")

    bullet(doc, "Reservedelslager og reservedelskataloger struktureret, med min/max og "
                "genbestillingspunkter tilpasset forbruget.")
    bullet(doc, "Leverandørkontakt og indkøb håndteret med specifikationer, priser, vilkår og "
                "leveringstider.")
    bullet(doc, "Varemodtagelse og indgående kontrol gennemført med certifikater og teknisk "
                "dokumentation.")
    bullet(doc, "Stamdata og lagerposter holdt ajour i SAP og CMMS, med afstemning mellem system og "
                "fysisk lager.")
    bullet(doc, "Klargøring af dele til planlagte vedligeholdelsesaktiviteter, så teknikerne fik dele og "
                "ikke opgaver.")
    bullet(doc, "Tekniske indkøb og udbud gennemført med pris, kvalitet og leveringstid som samlede "
                "beslutninger.")
    bullet(doc, "Drift og vedligehold ledet på kritisk infrastruktur i døgn drift, med beredskab og "
                "kritiske reservedele som fast opmærksomhedspunkt.")
    bullet(doc, "37 samtidige CAPEX-projekter i GMP-regulerede miljøer planlagt og fulgt til aflevering "
                "med nul kritiske fund ved inspektion.")
    bullet(doc, "Dokumentation og sporbarhed holdt på et niveau, der kunne tåle en myndighedsinspektion.")
    bullet(doc, "Digitale værktøjer bygget til lager- og forbrugsopfølgning, så genbestilling kunne "
                "læses på data.")
    bullet(doc, "Forbedringer gennemført med standard work og 5S på lager- og værkstedsområder.")
    bullet(doc, "Samarbejde med interne interessenter og eksterne leverandører på tværs af "
                "driftsfunktioner.")
    bullet(doc, "Kritiske dele identificeret sammen med vedligehold, så sikkerhedslageret dækkede de "
                "komponenter, hvor et stop koster mest.")
    bullet(doc, "Udbud og indkøb af tekniske komponenter gennemført med flere tilbud, så pris og "
                "leveringstid blev vurderet sammen.")
    bullet(doc, "Ordreopfølgning med dato og alternativ, så en forsinket leverance blev opdaget, før "
                "den blev et stop.")
    bullet(doc, "Optælling og afstemning gennemført i fast rytme, med afvigelser rettet og årsag "
                "skrevet ned.")

    h1(doc, "Erfaring")

    para(doc, "Data Power Consultant ApS · København · CTO, AI-afdeling, og ansvarlig for el-teknik og "
              "ventilation (LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 til nu · fuldt P&L-ansvar, 4-10 specialister", space_after=3, keep_with_next=True)
    bullet(doc, "Leverandørkontakt og indkøb på tekniske komponenter og serviceydelser.")
    bullet(doc, "Data- og rapporteringsløsninger bygget til opfølgning på forbrug og leverancer.")
    bullet(doc, "AI- og dataløsninger leveret, med acceptkriterier aftalt før opstart.")

    para(doc, "ELOHVAC · Storkøbenhavn · Indehaver og teknisk direktør", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "maj 2023 til november 2026 · fuldt P&L-ansvar, 5 elektrikere og 3 lærlinge",
         space_after=3, keep_with_next=True)
    bullet(doc, "Lager og leverandørstyring af komponenter til tekniske installationsprojekter.")
    bullet(doc, "Varemodtagelse, kontrol og dokumentation håndteret efter fast procedure.")
    bullet(doc, "Kvalitet og arbejdsmiljø styret via instrukser og dokumentation.")

    para(doc, "Novo Nordisk A/S · Kalundborg og Bagsværd · Senior idriftsættelsesingeniør og projektleder, "
              "elsystem", bold=True, space_after=2, keep_with_next=True)
    para(doc, "november 2022 til juli 2024 · 37 CAPEX-projekter, DKK 2-10 mio.", space_after=3,
         keep_with_next=True)
    bullet(doc, "Udstyr og reservedele bestilt og fulgt i SAP i et GMP-reguleret miljø.")
    bullet(doc, "Idriftsættelse og test dokumenteret med FAT/SAT og IQ/OQ, med nul kritiske fund.")
    bullet(doc, "Tværfaglig koordinering af op til 25 specialister gennem projekterne.")

    para(doc, "Ventek-Air A/S · Storkøbenhavn · Projektleder, ventilation og klima", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "januar 2022 til november 2022 · 14 personer, 11 projekter", space_after=3,
         keep_with_next=True)
    bullet(doc, "Komponenter bestilt og leveret til 11 samtidige projekter.")
    bullet(doc, "Fremdrift, økonomi og kvalitet fulgt med leveringstider som fast parameter.")

    para(doc, "Biofos og Lynetten · København · Vedligeholdelses- og driftsleder", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "2017 til 2022 · døgnbemandet kritisk infrastruktur", space_after=3, keep_with_next=True)
    bullet(doc, "Vedligeholdelse planlagt og gennemført med reservedele, komponenter og kritiske dele "
                "som eget ansvar.")
    bullet(doc, "Skiftehold ledet med klare forventninger og dokumenteret opfølgning.")

    para(doc, "ARJ · Teheran · Projektleder og mekanikansvarlig", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "2003 til 2010 · 12 mekanikere og teknikere", space_after=3, keep_with_next=True)
    bullet(doc, "Lager, indkøb og dokumentation af komponenter til industrielle anlæg som eget "
                "ansvar.")
    bullet(doc, "Teknisk dokumentation og frigivelse af anlæg.")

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

    para(doc, "Reservedele og lager: reservedelsstyring, reservedele, reservedelslager, "
              "reservedelskataloger, teknisk lagerdrift, lagerstyring, lagerkontrol, lagerbeholdning, "
              "lagerposter, min/max, genbestilling, sikkerhedslager, optælling og afstemning.")
    para(doc, "Indkøb og leverandører: indkøb, indkøbsordrer, indkøbsrekvisitioner, rekvisitioner, "
              "leverandørkontakt, leverandørstyring, leverandørsamarbejde, priser, vilkår, "
              "leveringstider og ledetider.")
    para(doc, "Vareflow: varemodtagelse, indgående kontrol, certifikater, etikettering, placering, "
              "klargøring, komponenter, alternativer og teknisk dokumentation.")
    para(doc, "Systemer og data: SAP, ERP, CMMS, stamdata, data, rapportering og forbrugsmønstre samt "
              "nøjagtig registrering af lagertransaktioner.")
    para(doc, "Miljø og kvalitet: GMP, reguleret produktionsmiljø, farmaceutisk, biotek, bioteknologi, "
              "biofarmaceutiske produkter, kvalitet, kontinuerlig forbedring og procesforbedring.")
    para(doc, "Arbejdsform: struktureret, servicemindet, planlægning, samarbejde, samarbejde på tværs, "
              "ejerskab, interessenter, driftsfunktioner og teknikere samt nedetid og pålidelig drift.")
    para(doc, "Sprog: dansk (modersmål) og engelsk (professionelt niveau, skrift og tale), persisk "
              "(modersmål).")
    para(doc, "Forhold: bosat i Måløv, kort vej til Hillerød, kørekort og bil samt dansk permanent "
              "opholdstilladelse.")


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
