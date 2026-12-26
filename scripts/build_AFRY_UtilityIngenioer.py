#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_AFRY_UtilityIngenioer.py
AFRY — Erfaren utility-ingeniør, Industry Buildings, Herlev. Dansk dokument, brev plus CV, 4 sider.

Stilvalg (style_guard 3/3 mod #516):
  register : Forsyningen som et system (køl, varme, luft og vand hænger sammen i samme regnestykke)
  åbning   : AZ (regnestykket over hele anlægget: den ene besparelse bliver den anden post)
  struktur : Behovet, anlægget, driften
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_AFRY_UtilityIngenioer.docx")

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
    for line in ("AFRY Danmark", "Industry Buildings, Utility", "Herlev"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære Jens Kjeldgaard Larsen,", space_after=8)

    para(doc,
         "Et forsyningsanlæg er et regnestykke, hvor den ene besparelse næsten altid bliver den anden "
         "posts udgift. Varmen man genbruger i et køleanlæg, er varme man ikke skal købe, og luften man "
         "trykker op til syv bar, er strøm man betaler for hver gang, en utæthed får kompressoren til at "
         "køre lidt længere. Man kan ikke optimere køl, varme, trykluft og vand hver for sig og tro, at "
         "det samlet bliver godt. Det er den slags regnestykker, jeg gerne vil sidde med som rådgiver, "
         "fordi de bliver først rigtige, når nogen ser hele anlægget på én gang.")

    para(doc,
         "AFRY beskriver en Utility-afdeling med dygtige og engagerede medarbejdere, der samarbejder for "
         "at finde de bedste løsninger til vores kunder, og en rolle hvor man selv får stor indflydelse på "
         "løsningerne. Det er den kombination, jeg søger: faglig dybde i forsyningsanlæg og et miljø, hvor "
         "man arbejder som rådgiver og sparringspartner og tør udfordre og omsætte kundens ønsker til "
         "løsninger, der også holder om ti år.")

    para(doc,
         "Opslaget nævner maskiningeniør eller VVS-ingeniør som baggrund, og jeg kommer med "
         "maskinmesteruddannelsen og den elektromekaniske ingeniøruddannelse, som i praksis dækker det "
         "samme felt: termodynamik, energisystemer og anlægsdesign. Jeg har mere end ti års erfaring med "
         "projektering af forsyningsanlæg, og jeg har arbejdet med køleanlæg, varmepumper, varmeforsyning, trykluft og "
         "vandbehandling. Jeg har udviklet og gennemført forsyningsstrategier og CO2-reduktionsplaner, og "
         "jeg har arbejdet med energioptimering i både industri, forsyning og regulerede produktionsmiljøer. "
         "Kedelanlæg har jeg ikke projekteret. Jeg har arbejdet praktisk med kedler i drift og "
         "vedligehold, og det er ikke det samme, så det siger jeg hellere, fordi I selv skriver, at I ikke "
         "forventer, at nogen mestrer alle anlægstyper fra første dag.")

    h1(doc, "Behovet")

    para(doc,
         "En kunde kommer sjældent med et teknisk ønske. Kunden kommer med et problem: en regning, der er "
         "steget, en kapacitet der ikke slår til, eller et krav om at reducere CO2, som nogen har skrevet "
         "ind i en strategi uden at vide, hvad det koster at indfri. Min rolle er at få behovet gjort "
         "præcist, før der bliver regnet på anlæg.")

    bullet(doc,
           "Rådgivning om forsynings- og energioptimeringsprojekter med udgangspunkt i kundens drift, "
           "energiforbrug og de krav, der faktisk gælder.")
    bullet(doc,
           "Analyse af problemstillinger, hvor behovet bliver skilt fra ønsket, og hvor løsningen bliver "
           "beskrevet, så kunden kan tage stilling til den.")
    bullet(doc,
           "Forsyningsstrategier udviklet med et tidsperspektiv, for et anlæg, der bliver valgt for at "
           "spare i år, kan blive dyrt i 2035.")
    bullet(doc,
           "CO2-reduktionsplaner med tiltag, der kan måles og følges op på, i stedet for en målsætning "
           "uden en vej til den.")
    bullet(doc,
           "Kundens ønsker udfordret konstruktivt, når en billigere løsning giver samme effekt, eller når "
           "en dyr løsning ikke giver den effekt, kunden tror.")

    h1(doc, "Anlægget")

    para(doc,
         "Projektering af forsyningsanlæg handler om at vælge udstyr, der passer til driften, og om at "
         "dimensionere efter det behov, der er dokumenteret, ikke efter det, nogen husker fra sidste "
         "anlæg. Jeg har projekteret og fulgt anlæg gennem udbud, tilsyn og idriftsættelse, og jeg har "
         "været med til at bygge dem, hvilket er en fordel, når tegningen skal kunne føres ud i livet.")

    bullet(doc,
           "Køleanlæg og varmepumper projekteret med henblik på både kapacitet og driftsøkonomi, med "
           "kølemiddel, temperaturløft og virkningsgrad som en del af beslutningen.")
    bullet(doc,
           "Varmeforsyning, trykluft og vandbehandling projekteret som systemer, hvor lækager, tab og "
           "behandlingskvalitet bliver regnet med frem for opdaget senere.")
    bullet(doc,
           "Udbud og tilsyn gennemført, så leverancerne kunne sammenlignes og kvaliteten blev holdt, "
           "også når entreprenøren havde travlt.")
    bullet(doc,
           "Termodynamik og energisystemer brugt som grundlag, så beregninger kan forklares og ikke bare "
           "henvises til.")
    bullet(doc,
           "Robuste og bæredygtige løsninger prioriteret, hvor levetid, serviceadgang og reservedele er "
           "en del af designet og ikke en eftertanke.")

    h1(doc, "Driften")

    para(doc,
         "Et anlæg bliver bedømt af dem, der driver det, og de har sjældent tid til at læse en "
         "indreguleringsrapport. Jeg har været driftsleder på kritisk infrastruktur i døgn drift, og "
         "derfra ved jeg, at de bedste anlæg er dem, hvor det rigtige valg også er det nemmeste klokken "
         "tre om natten.")

    bullet(doc,
           "Anlæg projekteret med drift og vedligehold for øje, med mærkning, adgang og dokumentation, "
           "der kan bruges af teknikeren på stedet.")
    bullet(doc,
           "Energiforbrug fulgt op efter idriftsættelse, så en besparelse blev bevist i driften og ikke "
           "kun i beregningen.")
    bullet(doc,
           "Automatisering, SCADA og styring tænkt ind fra starten, så et forsyningsanlæg kan overvåges "
           "og justeres uden en fast mand på stedet.")
    bullet(doc,
           "Sikkerhed og myndighedskrav overholdt på anlæg, der arbejder med tryk, varme og kølemidler, "
           "hvor fejl kan gøre skade og ikke kun koste penge.")
    bullet(doc,
           "Energiforsyning og energisystemer set som en helhed, hvor el, varme og køl deler den samme "
           "belastning og de samme spidslaster.")
    bullet(doc,
           "At formidle resultatet, så driften kan bruge det: en kort beskrivelse af, hvad der blev "
           "ændret, hvorfor, og hvad der skal holdes øje med.")
    bullet(doc,
           "Standarder og dokumentation holdt på et niveau, hvor et tilsyn kan gennemføres uden at nogen "
           "skal lede efter papirerne.")

    h1(doc, "Kulturen")

    para(doc,
         "Stillingen kræver både høj selvstændighed og samarbejde i tværfaglige teams, og det passer "
         "godt på den måde, jeg har arbejdet på: selv at regne opgaven igennem og så lægge den frem, så "
         "andre kan komme efter den.")

    para(doc,
         "AFRY skriver, at sparring, feedback og teamwork er nøgleord i hverdagen, og at I efterstræber "
         "en venlig og rummelig kultur med respekt for hinanden. I en rådgivende afdeling er det ikke en "
         "blød værdi: en dygtig formidler af faglig viden bliver kun dygtig, hvis nogen har lært "
         "vedkommende at tage imod kritik af sin egen beregning. At I arbejder bevidst med inklusion og "
         "diversitet, og at hos os kan du være dig selv, betyder i praksis, at uenighed bliver faglig.")

    para(doc,
         "Jeg tror på, at trivsel skaber resultater, fordi et projekt med pres bliver båret af mennesker, "
         "der har det godt nok til at sige fra i tide. At sociale arrangementer er en del af huset, og at "
         "digitalisering og bæredygtighed er strategiske pejlemærker, passer til den måde, jeg arbejder "
         "på: projekter fra A-Z, og på tværs af fag og landegrænser, giver et globalt udsyn med lokal "
         "indsigt, og det er den kombination, der gør, at man kan skabe værdi for kommende generationer "
         "og være med til at drive omstillingen til et bæredygtigt og resilient samfund, samtidig med at "
         "anlægget bliver dimensioneret rigtigt.")

    h1(doc, "Det vil jeg lære først")

    para(doc,
         "Jeg kommer ikke med en færdig holdning til, hvordan AFRY skal projektere forsyning. Jeg kommer "
         "med en rækkefølge, hvor jeg lærer jeres, før jeg foreslår min.")

    bullet(doc,
           "Hvordan I regner og dokumenterer forsyningsanlæg i dag, og hvilke værktøjer og standarder der "
           "er husets fælles grundlag.")
    bullet(doc,
           "Hvilke kunder og sektorer I arbejder mest med, og hvor I mangler kapacitet, så jeg kan være "
           "med til at løfte fra første måned.")
    bullet(doc,
           "Hvordan kedelanlæg bliver håndteret i huset, så jeg kan lære af dem, der kan det, i stedet "
           "for at gætte.")
    bullet(doc,
           "Hvordan formidling af faglig viden bliver brugt i salg og kundedialog her, så min erfaring "
           "kommer ind i jeres form og ikke i min egen.")

    h1(doc, "De første 90 dage")

    para(doc,
         "Dag 1 til 30: læse jeres metoder og tidligere leverancer, komme med på et igangværende "
         "forsyningsprojekt og møde kollegerne i afdelingen. Dag 31 til 60: have regnet på en afgrænset "
         "opgave selv, have fået den læst af en kollega og have haft de første kundesamtaler om behov og "
         "løsninger. Dag 61 til 90: have ansvar for en forsyningsopgave fra behov til løsningsforslag, "
         "have bidraget til en forsyningsstrategi eller en CO2-reduktionsplan og have en plan for, hvor "
         "jeg skal dybere ned, så jeg kan dække flere anlægstyper på sigt.")

    para(doc,
         "Jeg bor i Måløv og har Herlev som naturligt udgangspunkt, med kørekort og bil til kunderne rundt "
         "om på Sjælland. Jeg arbejder på dansk og engelsk, og jeg formidler gerne faglig viden både til "
         "kolleger og til kunder, også når budskabet er, at en løsning skal skiftes ud. Jeg fortæller "
         "gerne om et anlæg, hvor varmegenvindingen betalte sig hurtigere end forventet, og om hvordan "
         "jeg ville gribe et anlæg an, hvor køl, trykluft og varme hænger sammen i samme regnestykke.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Maskinmester og elektromekanisk ingeniør med mere end ti års erfaring med projektering af "
         "forsyningsanlæg. Har arbejdet med køleanlæg, varmepumper, varmeforsyning, trykluft og "
         "vandbehandling, og har projekteret og fulgt anlæg gennem udbud, tilsyn, idriftsættelse og "
         "drift.")

    para(doc,
         "Har udviklet og gennemført forsyningsstrategier og CO2-reduktionsplaner og arbejdet med "
         "energioptimering i industri, forsyning og regulerede produktionsmiljøer. Kedelanlæg er ikke "
         "projekteret, men praktisk arbejde med kedler i drift og vedligehold er en del af baggrunden.")

    para(doc,
         "Søger rollen som erfaren utility-ingeniør i AFRY Industry Buildings for at rådgive kunder om "
         "forsyning og energioptimering, hvor robuste og bæredygtige løsninger bliver valgt på et "
         "regnestykke og ikke på en fornemmelse.")

    h1(doc, "Prioriteringer og tilgang")

    bullet(doc, "Behovet før anlægget, fordi et anlæg, der løser det forkerte problem, er dyrt uanset "
                "prisen.")
    bullet(doc, "Hele regnestykket med, så køl, varme, trykluft og vand ikke bliver optimeret hver for "
                "sig.")
    bullet(doc, "Beregninger der kan forklares, med antagelser skrevet ned, så kunden kan se, hvad der "
                "ligger bag tallet.")
    bullet(doc, "Levetid og driftsøkonomi frem for indkøbspris, for anlægget skal holdes i tyve år.")
    bullet(doc, "Robuste og bæredygtige løsninger, hvor service, reservedele og adgang er designet ind.")
    bullet(doc, "Myndighedskrav og standarder læst før designet, ikke efter.")
    bullet(doc, "Energiforbrug målt efter idriftsættelse, så en besparelse bliver bevist og ikke "
                "antaget.")
    bullet(doc, "CO2-planer med tiltag, ejer og dato, så planen kan følges op i stedet for at blive "
                "arkiveret.")
    bullet(doc, "Kunden udfordret konstruktivt, også når svaret er, at den ønskede løsning ikke giver "
                "den effekt, der blev lovet.")
    bullet(doc, "Kritiske områder i komplekse projekter udpeget tidligt, så fremdrift og kvalitet ikke "
                "afhænger af held.")
    bullet(doc, "Udbud og tilsyn brugt til at holde leverandøren til specifikationen og ikke til "
                "tilfældigheden.")
    bullet(doc, "Formidling af faglig viden som en del af arbejdet, både internt og over for kunden.")
    bullet(doc, "Dokumentation skrevet mens arbejdet sker, så drift og tilsyn kan bruge den bagefter.")
    bullet(doc, "Selvstændighed i opgaven og samarbejde i tværfaglige teams, som rollen kræver.")
    bullet(doc, "Digitalt understøttet opfølgning, så energidata kan læses af både tekniker og ledelse.")
    bullet(doc, "Dansk og engelsk brugt om hinanden, så leverancer kan læses af alle i projektet.")
    bullet(doc, "Kundens egne tal gennemgået, før der blev regnet videre, for et forkert forbrugstal "
                "giver en forkert løsning uanset hvor pæn beregningen er.")
    bullet(doc, "Løsninger beskrevet med alternativer, så kunden kan vælge mellem investering og "
                "driftsomkostning i stedet for at få én anbefaling uden begrundelse.")
    bullet(doc, "Ad hoc opgaver taget, når en kunde ringer med et anlæg, der driller, uden at det gik ud "
                "over de lange projekter.")

    h1(doc, "Udvalgte leverancer")

    bullet(doc, "Køleanlæg og varmepumper projekteret med kapacitet, kølemiddel og driftsøkonomi som "
                "samlede beslutninger.")
    bullet(doc, "Varmeforsyning, trykluft og vandbehandling projekteret og fulgt gennem udbud og "
                "tilsyn.")
    bullet(doc, "Forsyningsstrategier udviklet og gennemført, med et tidsperspektiv der rækker ud over "
                "det enkelte anlægs levetid.")
    bullet(doc, "CO2-reduktionsplaner udarbejdet og fulgt op, med tiltag der kan måles i driften.")
    bullet(doc, "Energioptimering gennemført på anlæg i drift, hvor forbrug og besparelse blev fulgt på "
                "data efter idriftsættelse.")
    bullet(doc, "Ventilations-, varme- og klimaanlæg projekteret, indreguleret og afleveret til "
                "industri- og erhvervskunder.")
    bullet(doc, "Anlæg idriftsat med FAT/SAT og IQ/OQ, med dokumentation opdateret undervejs og "
                "overleveret som bygget.")
    bullet(doc, "37 samtidige CAPEX-projekter i GMP-regulerede miljøer planlagt og fulgt til aflevering "
                "med nul kritiske fund ved inspektion.")
    bullet(doc, "Drift og vedligehold på kritisk infrastruktur i døgn drift, med kedler, pumper, "
                "ventiler og højspændingsanlæg.")
    bullet(doc, "Kundedialog og rådgivning med tilbud, udbud og opfølgning som egen opgave.")
    bullet(doc, "El- og varmetekniske anlæg koordineret med myndighedskrav og dokumentation i "
                "industriprojekter.")
    bullet(doc, "Metoder og beregninger delt med kolleger, så erfaring blev liggende i huset.")
    bullet(doc, "Trykluftanlæg gennemgået for lækager og kompressordrift, med elforbrug som den post, "
                "der blev målt på.")
    bullet(doc, "Vandbehandling dimensioneret efter det faktiske forbrug og den kvalitet, processen "
                "krævede, så både drift og dokumentation holdt.")
    bullet(doc, "Tilsyn ført på leverancer, hvor specifikation og virkelighed skulle bringes på plads "
                "før aflevering og ikke efter.")

    h1(doc, "Erfaring")

    para(doc, "Data Power Consultant ApS · København · CTO, AI-afdeling, og ansvarlig for el-teknik og "
              "ventilation (LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 til nu · fuldt P&L-ansvar, 4-10 specialister", space_after=3, keep_with_next=True)
    bullet(doc, "El- og ventilationsteknik på industri- og erhvervsprojekter, med myndighedsforhold og "
                "dokumentation som eget ansvar.")
    bullet(doc, "Rådgivning og projektering med kundekrav og standarder som ramme, fra behov til "
                "aflevering.")
    bullet(doc, "AI- og dataløsninger leveret, med acceptkriterier aftalt før opstart.")

    para(doc, "ELOHVAC · Storkøbenhavn · Indehaver og teknisk direktør", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "maj 2023 til november 2026 · fuldt P&L-ansvar, 5 elektrikere og 3 lærlinge",
         space_after=3, keep_with_next=True)
    bullet(doc, "Køle-, ventilations- og varmeanlæg projekteret og leveret med udbud, aftalegrundlag og "
                "opfølgning.")
    bullet(doc, "Energioptimering hos kunder med forbedret driftsøkonomi som dokumenteret resultat.")
    bullet(doc, "Kvalitet og arbejdsmiljø styret via instrukser, dokumentation og faste gennemgange.")

    para(doc, "Novo Nordisk A/S · Kalundborg og Bagsværd · Senior idriftsættelsesingeniør og projektleder, "
              "elsystem", bold=True, space_after=2, keep_with_next=True)
    para(doc, "november 2022 til juli 2024 · 37 CAPEX-projekter, DKK 2-10 mio.", space_after=3,
         keep_with_next=True)
    bullet(doc, "Forsynings- og eltekniske anlæg idriftsat under GMP, FDA og EMA med FAT/SAT og IQ/OQ.")
    bullet(doc, "Tværfaglige projekter koordineret med proces, automation og drift.")
    bullet(doc, "Tværfaglig koordinering af op til 25 specialister gennem projekterne.")

    para(doc, "Ventek-Air A/S · Storkøbenhavn · Projektleder, ventilation og klima", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "januar 2022 til november 2022 · 14 personer, 11 projekter", space_after=3,
         keep_with_next=True)
    bullet(doc, "Ventilations-, varme- og klimaanlæg projekteret og leveret til industri- og "
                "erhvervskunder.")
    bullet(doc, "Fremdrift, økonomi og kvalitet fulgt på 11 samtidige projekter.")

    para(doc, "Biofos og Lynetten · København · Vedligeholdelses- og driftsleder", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "2017 til 2022 · døgnbemandet kritisk infrastruktur", space_after=3, keep_with_next=True)
    bullet(doc, "Drift og vedligehold på kedler, pumper, ventiler og højspændingsanlæg i døgn drift, "
                "med SCADA som arbejdsredskab.")
    bullet(doc, "Skiftehold ledet med klare forventninger og dokumenteret opfølgning.")

    para(doc, "ARJ · Teheran · Projektleder og mekanikansvarlig", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "2003 til 2010 · 12 mekanikere og teknikere", space_after=3, keep_with_next=True)
    bullet(doc, "Mekaniske og eltekniske anlæg designet, dimensioneret og idriftsat til industrikunder.")
    bullet(doc, "Teknisk dokumentation og frigivelse af anlæg som eget ansvar.")

    h1(doc, "Uddannelse")

    bullet(doc, "Maskinmester, B.Tech (EQF6), Technology Management and Mechanical Engineering, "
                "Copenhagen School of Marine Engineering & Technology Management, 2017-2022.")
    bullet(doc, "Elektromekanisk ingeniør (EQF6), el- og maskinteknisk anlægsdesign, Tehran Technical "
                "University, 1999-2003.")
    bullet(doc, "Elautoriseret maskinmester (LV/MV/HV), Sikkerhedsstyrelsen, maj 2023.")
    bullet(doc, "Køleteknik og klimaanlæg (AMU), Mercantec, 2021.")
    bullet(doc, "PRINCE2 Foundation, projektledelse.")
    bullet(doc, "STCW A-III/1, maskinpasser, maritim basisuddannelse.")
    bullet(doc, "HF, matematik og fysik, VUC, 2012-2017.")

    h1(doc, "Kompetencer")

    para(doc, "Forsyning og energi: forsyningsanlæg, forsyningsprojekter, forsyningsstrategier, "
              "energioptimering, energioptimeringsprojekter, termodynamik, energisystemer, energianalyse, "
              "energiforbrug, CO2 og CO2-reduktionsplaner.")
    para(doc, "Anlæg: køleanlæg, køleteknik, varmepumper, varmepumpe, varmeforsyning, trykluft, "
              "vandbehandling, ventilationsanlæg, klimaanlæg, varme og el samt kedler i drift og "
              "vedligehold.")
    para(doc, "Projektering og leverance: projektering, projektering af forsyningsanlæg, udbud, tilsyn, "
              "leverancer, myndighedskrav, standarder, dokumentation og idriftsættelse.")
    para(doc, "Projekt og rådgivning: rådgivning, rådgiver og sparringspartner, tværfaglige projekter, "
              "tværfaglige teams, komplekse projekter, fremdrift, kvalitet, risiko, tidsplan, økonomi, "
              "projektledelse og interessenter.")
    para(doc, "Drift og styring: drift, vedligehold, service, automatisering, SCADA, MV/HV, analyser og "
              "robuste og bæredygtige løsninger samt formidling af faglig viden.")
    para(doc, "Sektorer: industri, proces, pharma, Life Science, fødevare og forsvarssektoren.")
    para(doc, "Sprog: dansk (modersmål) og engelsk (professionelt niveau, skrift og tale), persisk "
              "(modersmål).")
    para(doc, "Forhold: bosat i Måløv, Herlev som udgangspunkt, kørekort og bil samt dansk permanent "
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
