#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Coloplast_HeyloProjectLead.py
Coloplast Danmark — Heylo Project Lead (Humlebæk). Dansk dokument.

Stilvalg (style_guard 3/3 mod #504):
  register : Adgangsvejen (løsningen bliver først en succes, når brugeren kan få den)
  åbning   : AO (adgangen: vejen fra afprøvning til adgang er projektet)
  struktur : Adgangen, løsningen, udrulningen
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Coloplast_HeyloProjectLead.docx")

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


def h2(doc, text):
    pg = doc.add_paragraph(text, style="Heading 2")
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

    para(doc, "26. december 2026", space_after=8)
    for line in ("Coloplast Danmark", "Humlebæk"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære Philip Munch,", space_after=8)

    para(doc,
         "En digital løsning bliver ikke en succes, når den er udviklet. Den bliver en succes, når en "
         "stomisygeplejerske i et travlt ambulatorium kan afprøve den på en halv time, og når den enkelte "
         "bruger kan få den med hjem bagefter uden at skulle ringe tre steder hen. Mellem de to punkter "
         "ligger en adgangsvej, og den er sjældent teknisk. Den består af mennesker, der skal sige ja, "
         "arbejdsgange der skal ændres, og en dokumentation der skal være på plads, før nogen tør tage "
         "løsningen i brug. At få den vej til at hænge sammen er den opgave, jeg søger.")

    para(doc,
         "Heylo rammer noget, jeg kender fra begge sider af bordet: teknologi, der virker, men som først "
         "gør en reel forskel, når den bliver taget i brug af de rigtige mennesker i den rigtige rækkefølge. "
         "Coloplasts ambition om at gøre livet lidt lettere for mennesker med intime sundhedsbehov og "
         "skabe større tryghed og frihed i hverdagen er ikke et markedsføringsudsagn for mig, det er den "
         "slags mål, jeg selv har arbejdet efter i sundhedssektoren. Ambitionen om et mere digitalt "
         "sundhedsvæsen, hvor borgerne bliver mere selvhjulpne og aktive, er et projektledelsesarbejde, "
         "før det er et teknologiprojekt.")

    para(doc,
         "Min baggrund er mere end fem år i pharma- og medtechmiljøer, hvor jeg har drevet "
         "tværfunktionelle projekter med produktion, kvalitet, leverandører og myndigheder omkring mig. "
         "Jeg har ført CAPEX-projekter under GMP, FDA og EMA til aflevering med nul kritiske fund, og "
         "jeg har arbejdet i de dokumentationsregimer, der gælder, når et produkt skal bruges af "
         "sundhedsprofessionelle. Ved siden af har jeg ejet og drevet en virksomhed med fuldt P&L-ansvar, "
         "hvor produktlancering, tilbud, kundedialog og marked var mit eget ansvar, og hvor jeg har "
         "lanceret og udrullet digitale løsninger til eksterne brugere. Kommuner, hospitaler og "
         "offentlige betalere har været på kundelisten, ikke som bilag i et projekt, men som modparter i "
         "udbud og i den daglige leverance. Jeg er ikke uddannet marketingsperson og kommer ikke med en "
         "stomi-faglig baggrund. Det, jeg kommer med, er erfaringen med at få en løsning ud til rigtige "
         "brugere i et system, der ikke har tid til at vente på den, og med at gøre det på en måde, der "
         "giver konkret værdi for patienter, sundhedsprofessionelle og Coloplast på samme tid.")

    h1(doc, "Adgangen")

    para(doc,
         "Jeg starter altid med at tegne vejen, før jeg tegner planen. I Heylos tilfælde er spørgsmålet, "
         "hvem der skal sige ja, før en stomisygeplejerske kan begynde at afprøve løsningen, og hvem der "
         "skal sige ja, før den samme bruger kan fortsætte med den derhjemme. Det giver et interessentkort "
         "med stomisygeplejersker, ambulatorier, indkøb, kommuner og regioner, og det giver en liste over "
         "de beslutninger, der reelt blokerer, hvis de ikke bliver taget først.")

    bullet(doc,
           "Interessenter og beslutningsveje. Hvem ejer afprøvningen, hvem ejer driften efter afprøvning, "
           "og hvem betaler. De tre spørgsmål besvares skriftligt, før lanceringen planlægges i detaljer.")
    bullet(doc,
           "Offentlige aktører og betalere. Møder i kommuner og på hospitaler, udbud og rammeaftaler, og "
           "forankring hos den enkelte leder, så en aftale ikke forsvinder med en person.")
    bullet(doc,
           "Eksterne partnerskaber. Offentlig-private samarbejder og leverandører styret med samme "
           "milepæle som de interne, fordi en ekstern part sjældent deler ens tidsplan frivilligt.")
    bullet(doc,
           "Dokumentation og adgang. Brugervejledning, samtykke og databehandling beskrevet, så den "
           "enkelte kliniker kan tage stilling uden at skulle have et møde med os først.")

    h1(doc, "Løsningen")

    para(doc,
         "At versionere en digital løsning til dansk er mere end at oversætte teksten. Det er at tage "
         "stilling til, hvordan danske stomisygeplejersker arbejder, hvilke data der allerede findes i "
         "systemerne, og hvad der er acceptabelt i en dansk hverdag. Jeg har siddet med den slags valg "
         "før, som product owner og som den, der skulle stå med supporten bagefter.")

    bullet(doc,
           "Produktløsning og ejerskab. En prioriteret liste over krav, en tydelig ejer pr. beslutning, "
           "og en versioneringsplan hvor det danske behov er beskrevet konkret nok til, at de globale "
           "teams kan svare på det.")
    bullet(doc,
           "Produktevalueringer. Afprøvninger planlagt med kriterier på forhånd, data indsamlet ens hver "
           "gang, og erfaringer fra brugere og sundhedsprofessionelle omsat til konkrete ændringer i "
           "løsningen i stedet for til en rapport.")
    bullet(doc,
           "Onboarding og support. En opsætning, der kan gennemføres på under en halv time, og en "
           "supportvej, der er beskrevet, før den første bruger ringer, med svar fra kundeservice og "
           "viden fra produktteamet i samme kanal.")
    bullet(doc,
           "Måling. Et lille sæt måltal for aktivering, fastholdelse og brugeroplevelse, der kan læses "
           "af marketing, salg og ledelse uden forklaring, og som bruges til at vælge næste skridt.")

    h1(doc, "Udrulningen")

    para(doc,
         "En lancering holder kun, hvis fremdrift og prioritering er synlig for alle. Jeg arbejder med en "
         "samlet plan, hvor marketing, salg, kundeservice og globale funktioner kan se, hvad der sker nu, "
         "hvad der venter, og hvad der er skåret væk. Det er den samme arbejdsform, jeg har brugt på 37 "
         "samtidige CAPEX-projekter, hvor afhængighederne var det sværeste, ikke enkeltopgaverne.")

    bullet(doc,
           "Fælles retning. En kort plan på én side med milepæle, ejere og beslutningspunkter, opdateret "
           "fast, så prioritering bliver et valg og ikke en tilfældighed.")
    bullet(doc,
           "Adoption og bæredygtig vækst. Adgang, der bliver brugt, er mere værd end adgang, der er "
           "godkendt. Derfor følges aktivering og genbrug lige så tæt som antallet af aftaler.")
    bullet(doc,
           "Læring til næste fase. Afprøvningerne efterlader hver et notat med, hvad der virkede, hvad "
           "der skal ændres, og hvad der skal besluttes i den globale lancering, så erfaringerne ikke "
           "bliver liggende i Danmark.")
    bullet(doc,
           "Korte veje fra idé til handling. Beslutninger taget i det forum, hvor de hører hjemme, med "
           "referat samme dag, fordi et team på ti og en travl salgsorganisation ikke kan vente på "
           "møderækker.")

    para(doc,
         "Strategi bliver først til noget, når den kan læses som planer, der kan følges. Jeg oversætter "
         "ambitionen for Heylo til tre eller fire spor med en ejer, en tidslinje og et måltal pr. spor, "
         "og jeg holder sporene op mod hinanden hver uge. Så bliver diskussionen om, hvad der skal ske "
         "først, en diskussion om resultater og ikke om smag, og de synlige resultater kommer tidligt "
         "nok til, at de kan bruges i næste beslutning.")

    h1(doc, "Teamet og kunderne")

    para(doc,
         "Jeg trives, når forskellige fagligheder skal lykkes sammen, og jeg har prøvet det i praksis: "
         "elektrikere, ingeniører, specialister og sælgere i samme projekt, og en kunde der kun er "
         "interesseret i, om det virker på mandag. De tre værdier, I beskriver, samarbejde, "
         "ansvarlighed og kundefokus, er ikke overskrifter for mig, men de ting, jeg bliver målt på, når "
         "et projekt er svært. Hos jer ser jeg et fagligt stærkt og engageret team i marketing med kort "
         "afstand til salg, og det er præcis den slags miljø, hvor jeg kan bidrage med struktur uden at "
         "tage ejerskabet fra fagfolkene.")

    para(doc,
         "Arbejdet handler om at skabe præference for Coloplast ved at gøre livet lidt lettere for "
         "kunderne, og det kræver en person, der kan samle de rette mennesker om den samme plan. Jeg kommer med "
         "forretningssans og nysgerrighed på sundhedsvæsenet, og med en vane for at tage ejerskab, når "
         "en beslutning skal træffes i stedet for at vente på den.")

    h1(doc, "Risici jeg vil tage hånd om først")

    bullet(doc,
           "Adgang uden betaling. En løsning, der er godkendt men ikke finansieret, bliver en "
           "demonstration. Betalerne skal derfor ind i planen fra første måned.")
    bullet(doc,
           "Afprøvning uden data. Hvis kriterier og måltal ikke er aftalt på forhånd, kan erfaringerne "
           "fra brugerne ikke bruges til at beslutte næste fase.")
    bullet(doc,
           "Global versionering uden dansk praksis. En dansk version, der ikke følger den måde "
           "stomisygeplejerskerne arbejder på, bliver ikke taget i brug, uanset hvor god teknologien er.")
    bullet(doc,
           "Support uden bemanding. Kundeservice og produktteam skal have en fælles indgang og et "
           "aftalt svarniveau, før brugerne kommer, ikke efter.")
    bullet(doc,
           "Konkurrerende prioriteter i hverdagen. En afdeling, der skal passe patienter, har ikke tid "
           "til et implementeringsprojekt. Løsningen skal kunne rummes i de arbejdsgange, der allerede "
           "findes.")

    h1(doc, "Det vil jeg lære først")

    bullet(doc,
           "Stomifagligheden hos jer. Hvad stomisygeplejerskerne ser som den største barriere i hverdagen, "
           "og hvornår i forløbet en løsning som Heylo giver mening.")
    bullet(doc,
           "Betaler- og adgangslandskabet. Hvordan adgang i dag går fra afprøvning til bevilling i "
           "kommuner og regioner, og hvor de aftaler allerede findes, som lanceringen kan læne sig op ad.")
    bullet(doc,
           "Heylos historie globalt. Hvad der er prøvet i andre lande, hvad der virkede, og hvad der "
           "ikke gjorde, så den danske lancering ikke betaler for den samme læring to gange.")

    h1(doc, "De første 90 dage")

    para(doc,
         "Dag 1 til 30: interessentkort og adgangsvej tegnet færdig sammen med marketing, salg og "
         "kundeservice, og de første samtaler med stomisygeplejersker gennemført. Dag 31 til 60: "
         "versioneringsbehovet til dansk lagt frem for de globale teams, kriterier for produktevaluering "
         "fastlagt, og onboarding og support beskrevet endeligt. Dag 61 til 90: første afprøvning kørt "
         "med data indsamlet efter den aftalte model, resultaterne lagt frem for teamet, og næste fase "
         "af den danske udrulning besluttet med en plan, der kan følges ugentligt.")

    para(doc,
         "Jeg søger, fordi jeg gerne vil skabe retning og fremdrift i et projekt, hvor resultatet kan "
         "mærkes af et menneske, der lige har fået en Pose og en hverdag tilbage, og fordi jeg trives "
         "med at omsætte ambitioner til handling. Jeg kan kontaktes på telefon eller mail, og jeg kommer "
         "gerne til Humlebæk for at fortælle, hvordan jeg vil gribe adgangsvejen an.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Projektleder med mere end fem år i pharma- og medtechmiljøer og med teknisk projektledelse "
         "fra infrastruktur, industri og installation i øvrigt. Har drevet tværfunktionelle projekter fra krav til aflevering, ejet "
         "produktlancering og kundedialog med fuldt P&L-ansvar, og har udrullet digitale løsninger til "
         "brugere uden for egen organisation.")

    para(doc,
         "Arbejder databaseret, med måltal fastlagt før opstart og med læring samlet ind undervejs i "
         "stedet for til sidst. Er vant til at møde kommuner, hospitaler og offentlige betalere som "
         "modparter og til at forhandle, hvad der skal stå i en aftale, før nogen underskriver.")

    para(doc,
         "Søger Heylo Project Lead hos Coloplast Danmark for at stå i spidsen for en dansk lancering, "
         "hvor adgangen i sundhedsvæsenet er den afgørende udfordring, ikke teknologien.")

    h1(doc, "Prioriteringer og tilgang")

    bullet(doc,
           "Adgang før aktivitet. Lanceringen måles på brugere, der faktisk får løsningen, ikke på "
           "aktiviteter, der er gennemført.")
    bullet(doc,
           "Én plan, synlig for alle. Marketing, salg, kundeservice og globale funktioner ser samme "
           "milepæle og samme beslutningspunkter.")
    bullet(doc,
           "Prioritering er et valg. Når ressourcerne er få, skæres der eksplicit, og det besluttes "
           "skriftligt, så ingen arbejder på noget, der er droppet.")
    bullet(doc,
           "Ejerskab pr. beslutning. En åben beslutning uden navn og dato bliver liggende, til den "
           "blokerer en afprøvning, så ejerskabet skrives ind fra starten.")
    bullet(doc,
           "Data indsamlet ens. Kriterier og måltal aftales før en produktevaluering, så resultaterne "
           "kan sammenlignes på tværs af afdelinger og kommuner.")
    bullet(doc,
           "Brugeren i rummet. Erfaringer fra mennesker med stomi og fra sundhedsprofessionelle indgår "
           "i beslutningerne, ikke kun i evalueringen.")
    bullet(doc,
           "Sundhedsprofessionelles tid respekteret. Materiale, onboarding og møder tilpasset en "
           "ambulatoriehverdag, hvor der ikke er plads til en times oplæring.")
    bullet(doc,
           "Eksterne partnere styret som interne. Leverandører og offentlige samarbejdspartnere følges "
           "på samme milepæle som eget team.")
    bullet(doc,
           "Dokumentation som en del af leverancen. Det, der ikke er beskrevet, bliver ikke taget i "
           "brug af en travl klinik.")
    bullet(doc,
           "Fremdrift frem for perfektion. En version ud til afprøvning slår tre versioner i et "
           "mødelokale, når kriterierne for tilbagerulning er aftalt.")
    bullet(doc,
           "Læring delt. Notatet fra hver fase går videre til den globale lancering, så den danske "
           "erfaring bliver en del af den fælles plan.")
    bullet(doc,
           "Brugerinddragelse med vægt. Brugere og sundhedsprofessionelle inddrages tidligt nok til at "
           "kunne ændre planen, ikke kun til at bekræfte den.")
    bullet(doc,
           "Resultater, der kan ses. Afslutningen på hver fase er et resultat, der kan lægges frem for "
           "ledelsen med tal og med en beslutning om næste skridt.")
    bullet(doc,
           "Sprog og kommunikation. Dansk og engelsk på professionelt niveau, skriftligt og mundtligt, "
           "med samme budskab til ledelse, klinik og kunde.")
    bullet(doc,
           "Mobilitet. Kørekort og bil til rådighed, så møder i kommuner og på hospitaler kan holdes "
           "uden at gå ud over resten af programmet.")

    h1(doc, "Udvalgte leverancer")

    bullet(doc,
           "Digital løsning rullet ud til eksterne brugere gennem egen virksomhed, med krav, "
           "onboarding, support og opfølgning på aktivering samlet hos én ejer.")
    bullet(doc,
           "Produktlancering med fuldt P&L-ansvar, fra kalkulation og tilbud til marked, pris og "
           "kundedialog, med resultatet målt på dækning og genkøb.")
    bullet(doc,
           "37 samtidige CAPEX-projekter i pharma, planlagt og fulgt til aflevering med nul kritiske "
           "fund ved myndighedsinspektion.")
    bullet(doc,
           "Offentlige kunder og udbud gennemført inden for el, ventilation og tekniske anlæg, med "
           "kommuner og regioner som modparter i både tilbud og leverance.")
    bullet(doc,
           "AI-løsninger til beregning, dokumentation og rapportering bygget og sat i drift, med "
           "brugere uden for teknologiafdelingen som de første til at tage dem i brug.")
    bullet(doc,
           "Tværfagligt projektteam ledet på tværs af el, mekanik, ventilation og leverandører, med én "
           "plan og et fælles gennemløb hver uge.")

    h1(doc, "Måltal og opfølgning")

    para(doc,
         "Jeg måler en lancering på fire ting: hvor mange sundhedsprofessionelle der har taget løsningen "
         "i brug, hvor mange brugere der er aktive efter fire uger, hvor mange der fortsætter, og hvor "
         "lang tid supporten bruger pr. bruger. Tallene skal kunne hentes uden et analyseteam, ellers "
         "bliver de ikke brugt i den ugentlige beslutning.")

    h1(doc, "Erfaring")

    para(doc, "Data Power Consultant ApS · København · CTO, AI-afdeling, og ansvarlig for el-teknik og "
              "ventilation (LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 til nu · fuldt P&L-ansvar, 4-10 specialister", space_after=3, keep_with_next=True)
    bullet(doc,
           "Digitale løsninger for krav til aflevering, med acceptkriterier aftalt før opstart og med "
           "brugere uden for afdelingen som første modtagere.")
    bullet(doc,
           "Prioritering mellem to parallelle organisationer med fælles specialister og én samlet plan, "
           "hvor halve løsninger blev skåret væk i stedet for udskudt.")
    bullet(doc,
           "Kundedialog og tilbud med fuldt resultatansvar, herunder offentlige kunder og udbud.")

    para(doc, "ELOHVAC ApS · København · Ejer og teknisk direktør, elautoriseret maskinmester "
              "(LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "Maj 2023 til november 2026 · fuldt P&L-ansvar, 5 elektrikere og 3 lærlinge",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Produktlancering og markedsføring af egne ydelser, med portefølje, pris, kampagner og "
           "opkøb af kunder som eget ansvar.")
    bullet(doc,
           "Forretningssans i praksis: dækningsgrad, kapacitet og vækst styret fra samme regneark, og "
           "en kundebase der blev genkøbt frem for genanskaffet.")
    bullet(doc,
           "Marketing, salg og kundeservice i samme lille organisation, hvor beslutninger blev taget "
           "med korte veje fra idé til handling.")

    para(doc, "Novo Nordisk A/S · Kalundborg og Bagsværd · Senior commissioning engineer og "
              "projektleder, elsystemer", bold=True, space_after=2, keep_with_next=True)
    para(doc, "November 2022 til juli 2024 · 37 samtidige CAPEX-projekter, 2-10 mio. kr. hver",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Tværfunktionelle projekter med produktion, kvalitet, leverandører og myndigheder omkring "
           "sig, i et miljø hvor dokumentation og sporbarhed var en forudsætning for at få lov at "
           "levere.")
    bullet(doc,
           "Aflevering med nul kritiske fund ved inspektion, fordi afvigelser blev rejst undervejs i "
           "stedet for ved overdragelsen.")
    bullet(doc,
           "Interessenthåndtering på tværs af interne ejere med modstridende ønsker, hvor "
           "prioriteringen blev dokumenteret og accepteret før udførelse.")

    para(doc, "Ventek-Air A/S · København · Projektleder, ventilation", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "Januar 2022 til november 2022 · 14 mand, 11 projekter", space_after=3, keep_with_next=True)
    bullet(doc,
           "Elleve projekter i parallel med én plan, ét ressourceoverblik og et ugentligt gennemløb.")
    bullet(doc,
           "Kundemøder og ændringssager håndteret i snitfladen mellem salg, projektering og montage.")

    para(doc, "Biofos A/S (Lynetten) · København · Drifts- og vedligeholdelsesingeniør",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "2017 til 2022 · 24/7 kritisk infrastruktur, SCADA og højspænding", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Drift af kritisk infrastruktur i døgndrift, hvor driftsikkerhed og dokumentation var "
           "daglige krav.")
    bullet(doc,
           "Tværfagligt samarbejde med teknikere, entreprenører og myndigheder om optimering, "
           "afvigelser og tilsyn.")

    para(doc, "ARJ · Teheran · Produktions- og produktansvarlig", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "2003 til 2010 · 12 mand, produktportefølje og lancering", space_after=3, keep_with_next=True)
    bullet(doc,
           "Produktportefølje og lancering fra specifikation og leverandørdialog til produktionsstart "
           "og overdragelse til kunden.")
    bullet(doc,
           "Lanceringstidspunkt og kvalitetsopfølgning som eget ansvar for et team på tolv.")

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
    para(doc, "Projektledelse: PRINCE2, interessentstyring, milepælsplanlægning, risikostyring, "
              "ressourceplanlægning, projektøkonomi og rapportering til ledelse.")
    para(doc, "Lancering og marked: produktlancering, markedsføring, pris og positionering, tilbud og "
              "udbud, kundedialog, salgsstøtte og forretningsudvikling.")
    para(doc, "Sundhed og offentlig sektor: pharma og medtech, GMP, FDA og EMA, dokumentation og "
              "sporbarhed, medicinsk udstyr, kommuner, hospitaler, regioner og offentlige betalere, "
              "offentlig-private samarbejder og eksterne partnerskaber.")
    para(doc, "Digitale løsninger: behovsafdækning, product owner-opgaver, versionering til dansk, "
              "onboarding, support, adoption og måling af aktivering og fastholdelse.")
    para(doc, "Data og analyse: Power BI, Excel på avanceret niveau, Python til beregninger og "
              "rapportering, databaseret prioritering og måltal fastlagt før opstart.")
    para(doc, "Samarbejde: tværfunktionelle projekter, matrixledelse, mentoring, faglig sparring og "
              "kommunikation på dansk og engelsk.")
    para(doc, "Forretning: fuldt P&L-ansvar i to virksomheder, kalkulation, dækningsgrad, vækst og "
              "kundefastholdelse.")
    para(doc, "Sprog: dansk (modersmål), engelsk (professionelt niveau), persisk (modersmål).")
    para(doc, "Praktisk: kørekort og bil til rådighed, bosat i Måløv, dansk permanent opholdstilladelse, "
              "bosat og arbejdende i Danmark siden 2010.")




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
