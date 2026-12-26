#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_AFRY_ProcesudstyrCleanUtility.py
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

OUT = os.path.join("output", "Shahram_Ajloo_AFRY_ProcesudstyrCleanUtility.docx")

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
    for line in ("AFRY Danmark", "Life Science", "Herlev"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære rekrutteringsteam hos AFRY,", space_after=8)

    para(doc,
         "Procesudstyr står aldrig alene. En forsyning med ren damp er ikke et rør, men et system af "
         "komponenter, der skal specificeres, dokumenteres og kobles til alt det andet i bygningen, og når "
         "noget svigter sent i et projekt, er det næsten altid en grænseflade, som nogen troede var dækket "
         "af en anden. Det er den del af faget, jeg har arbejdet mest med: at få specifikationen, "
         "grænsefladerne og dokumentationen til at hænge sammen, så anlægget kan idriftsættes og godkendes "
         "uden at nogen bagefter skal rekonstruere, hvad der blev besluttet. Jeg har arbejdet med udstyr til "
         "pharmaproduktion i både rådgivning og entreprise, og jeg kender forskellen på at tegne noget, der "
         "ser rigtigt ud, og at levere noget, der kan bygges, valideres og drives.")

    para(doc,
         "AFRY beskriver et engageret fagligt miljø, hvor I hjælper kunder med at udvikle og optimere "
         "produktionsfaciliteter i GMP-regulerede miljøer, og hvor sparring, feedback og teamwork er en del "
         "af hverdagen. Det er netop den kombination, jeg søger: teknisk arbejde med procesudstyr og clean "
         "utility-systemer, tæt kundekontakt og et fagligt miljø, hvor teknisk solide leverancer er det, "
         "der tæller, fordi nogen skal bygge og validere dem bagefter. De kompetente kollegaer i teamet og "
         "gode muligheder for faglig udvikling er ikke en bonus for mig, det er grunden til at søge et "
         "rådgivende miljø frem for en driftsorganisation.")

    para(doc,
         "Jeg er maskinmester og elektromekanisk ingeniør, uddannet i procesteknik, mekanik, kemi og biotek, "
         "og jeg er en erfaren ingeniør med mere end seks år i pharmabranschen og medtechbranchen, hvor "
         "design og anlæg har været hovedopgaven. Jeg har arbejdet med procesteknisk udstyr som CIP/SIP-anlæg, "
         "tanke, procesrør og instrumentering, og jeg har specificeret og koordineret "
         "clean utility-systemer som WFI, PW, procesluft og ren damp i projekter, hvor flere fag skulle "
         "levere ind i samme rum. Jeg har også været lead på udstyrspakker med ansvar for scope, kvalitet, "
         "tid og ressourcer, og jeg har arbejdet med containment og pulverhåndtering i regulerede "
         "produktionsmiljøer. Det, jeg ikke kommer med, er dimensioneringen af clean utility-systemer som "
         "min egen hovedopgave, og jeg har ikke gjort mig i tabletering, tech transfer eller WPO-ansvar. "
         "Det siger jeg, fordi en rådgiver, der lover alt i første møde, koster kunden tid senere.")

    h1(doc, "Kravet")

    para(doc,
         "Et pharmaprojekt starter med krav, ikke med udstyr. Min tilgang er, at specifikationen skal "
         "skrives, så den kan læses af den, der skal bygge, af den der skal validere, og af den der skal "
         "drive anlægget om fem år. Det er den samme disciplin, uanset om det er et nyt anlæg eller en "
         "ombygning i en kørende produktion.")

    bullet(doc,
           "Kravspecifikation og design fra konceptudvikling til eksekvering, med krav der kan spores "
           "til test og til den dokumentation, der afleveres.")
    bullet(doc,
           "Procesteknisk udstyr og clean utility-systemer specificeret med materialer, "
           "overflader, kapaciteter og driftsgrænser, så udstyret kan bestilles uden møder i uge 40.")
    bullet(doc,
           "GMP og GMP-regulerede miljøer som designforudsætning: validering tænkt ind fra første "
           "skitse, og FAT/SAT og IQ/OQ/PQ planlagt, før udstyret er bestilt.")
    bullet(doc,
           "Teknisk dokumentation og projektering leveret, så den holder til en audit og til en "
           "myndighedsinspektion, ikke kun til den interne gennemgang.")
    bullet(doc,
           "Forbedring af standardløsninger, så den samme type anlæg kan genbruges på næste projekt med "
           "færre variantkrav og kortere gennemløbstid.")

    h1(doc, "Grænsefladerne")

    para(doc,
         "Det meste af arbejdet i pharmaprojekter ligger mellem fagene. Procesudstyr skal bruge el, "
         "ventilation, køl, styring og plads, og hvis de leverancer ikke er koordineret, bliver den "
         "tekniske løsning dyrere i byggeriet og sværere at validere. Jeg har prøvet begge sider: at sidde "
         "med udstyret og at skulle levere el og ventilation ind i andres projekter.")

    bullet(doc,
           "At koordinere leverancer med automation, HVAC, arkitektur og el, med grænsefladelister og "
           "fælles møder, hvor hullerne bliver fundet, før de bliver bygget.")
    bullet(doc,
           "Tværfaglige projektteams ledet gennem hele forløbet, fra første workshop til aflevering, med "
           "én plan og ét sæt prioriteringer.")
    bullet(doc,
           "Lead-rollen på udstyrspakker med ansvar for scope, kvalitet, tid og ressourcer, inklusive "
           "ændringer undervejs og en tydelig eskalering, når to krav ikke kan opfyldes samtidigt.")
    bullet(doc,
           "Idriftsættelse og test planlagt ind i designet, så FAT/SAT og IQ/OQ/PQ ikke bliver en "
           "overraskelse i den sidste måned.")
    bullet(doc,
           "Interessenter holdt i samme version, med interessenthåndtering og beslutningslog, så et valg "
           "kan findes igen, når der er gået et år.")

    h1(doc, "Kunden")

    para(doc,
         "I et rådgivende miljø er man kundens sparringspartner, ikke en bestillingsmodtager. Jeg har "
         "været på begge sider af den samtale, som entreprenør og som den der køber rådgivning, og jeg ved, "
         "hvad der gør en rådgiver værd at ringe til: at vedkommende siger, hvad der er klogt, også når "
         "det ikke er det, kunden bad om.")

    bullet(doc,
           "Kundedialog og workshops med plads til de svære spørgsmål, og med referater der bliver "
           "beslutningsgrundlag i stedet for arkiv.")
    bullet(doc,
           "At være en god holdspiller, der bidrager konstruktivt i teams og workshops, også når min egen "
           "pakke ikke er den, der bliver ændret, og at tage leveranceansvar for det, der står mit navn "
           "på.")
    bullet(doc,
           "Erfaring fra rådgiverbranchen med ABR 18 og de gældende ydelsesbeskrivelser, så "
           "projekteringen har et aftalegrundlag og ikke kun en tidsplan.")
    bullet(doc,
           "Engelsk på professionelt niveau i skrift og tale, så leverancer kan deles med kolleger uden for "
           "Danmark og med leverandører, der ikke taler dansk.")

    h1(doc, "Kulturen")

    para(doc,
         "AFRY skriver, at hos os kan du være dig selv, og at I arbejder bevidst med inklusion og "
         "diversitet. For en rådgiver er det ikke en detalje. Man skal kunne sige, at en løsning er "
         "dårlig, i et rum hvor nogen har brugt et halvt år på den, og det gør man kun i en venlig og "
         "rummelig kultur med respekt for hinanden, hvor uenighed er fagligt og ikke personligt.")

    para(doc,
         "Jeg tror på, at trivsel skaber resultater, fordi et projekt med pres bliver båret af mennesker, "
         "der har det godt nok til at sige fra i tide. At I tilbyder fleksibilitet uanset hvor du er i "
         "livet, og at sociale arrangementer er en fast del af huset, siger noget om, hvordan I leder, og "
         "det er den slags hus, jeg gerne vil være en del af. Jeg kan også lide, at digitalisering og "
         "bæredygtighed er strategiske pejlemærker og ikke bare ord på en hjemmeside, for i et "
         "rådgivende hus betyder projekter fra A-Z og på tværs af fag og landegrænser, at man ser sin "
         "egen løsning i en større sammenhæng: globalt udsyn med lokal indsigt, og en ambition om at "
         "skabe værdi for kommende generationer og være med til at drive omstillingen til et bæredygtigt "
         "og resilient samfund.")

    h1(doc, "Det vil jeg lære først")

    para(doc,
         "Jeg kommer ikke med en færdig holdning til, hvordan AFRY skal gøre sit arbejde. Jeg kommer med en "
         "rækkefølge, hvor jeg lærer, før jeg foreslår.")

    bullet(doc,
           "Hvordan I specificerer clean utility i dag: hvilke standarder, hvilke leverandører og hvilke "
           "erfaringer I ikke vil gentage.")
    bullet(doc,
           "Hvordan projekterne styres, og hvor i forløbet en specifikation plejer at blive ændret, for det "
           "er der, designarbejdet kan gøres billigere.")
    bullet(doc,
           "Hvilke af jeres kunder der arbejder med pulverhåndtering og containment, for det er den "
           "erfaring, jeg har mest af, og hvor I bruger tabletering og tech transfer, som jeg skal lære "
           "af kolleger.")
    bullet(doc,
           "Hvad der skal til for at gå fra ingeniør til lead, Subject Matter Expert eller teknisk "
           "projektledelse her, så min udvikling bliver en del af jeres plan og ikke kun min egen.")

    h1(doc, "De første 90 dage")

    para(doc,
         "Dag 1 til 30: læse jeres standarder og tidligere leverancer igennem, tage med på et igangværende "
         "pharmaprojekt og lære teamet og de nærmeste kunder at kende. Dag 31 til 60: have ansvaret for "
         "min første udstyrspakke eller clean utility-leverance, have været igennem en workshop og en "
         "gennemgang af en specifikation med en kollega. Dag 61 til 90: levere selvstændigt på et projekt, "
         "have taget mine første opgaver som lead på scope, kvalitet, tid og ressourcer, og have en plan for, "
         "hvor jeg skal dybere ned, så det på sigt kan bære titlen Subject Matter Expert.")

    para(doc,
         "Jeg bor i Måløv, har kørekort og bil og kører gerne til projekterne rundt om på Sjælland, og "
         "udgangspunktet på kontoret i Herlev passer med, at rådgivning foregår både hos kunden og i huset. "
         "Jeg fortæller gerne om et pharmaprojekt, hvor en grænseflade var ved at blive glemt, og hvordan "
         "vi fandt den, før den blev en ændringssag.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Maskinmester og elektromekanisk ingeniør med baggrund i procesteknik, mekanik, kemi og biotek og "
         "mere end seks års erfaring med design og anlæg i pharmabranschen og medtechbranchen. Har arbejdet med procesteknisk udstyr som CIP/SIP-anlæg, tanke, "
         "procesrør og instrumentering, og har specificeret og koordineret clean utility-systemer som WFI, "
         "PW, procesluft og ren damp i projekter med flere fag.")

    para(doc,
         "Har været lead på udstyrspakker med ansvar for scope, kvalitet, tid og ressourcer, og har "
         "arbejdet med containment og pulverhåndtering i regulerede produktionsmiljøer. GMP og "
         "GMP-regulerede miljøer er arbejdet i, ikke noget der er læst om, og dokumentationen er skrevet "
         "under tidspres og godkendt ved inspektion.")

    para(doc,
         "Søger rollen som ingeniør til procesudstyr og clean utility i AFRY Life Science for at designe "
         "systemer, der kan bygges, valideres og drives, og for at gøre det i et rådgivende miljø med "
         "kundekontakt og tværfaglige projektteams.")

    h1(doc, "Prioriteringer og tilgang")

    bullet(doc, "Kravet først. En specifikation, der ikke kan testes, er ikke færdig.")
    bullet(doc, "Grænseflader ejet af nogen. Hver overgang mellem fag skal have et navn på, ellers falder "
                "den mellem to møder.")
    bullet(doc, "Dokumentation skrevet mens arbejdet sker, af dem der udfører det, så den kan forsvares "
                "to år senere.")
    bullet(doc, "Validering tænkt ind fra konceptudviklingen, ikke sat på til sidst, når udstyret er "
                "bestilt.")
    bullet(doc, "Standardløsninger genbrugt, hvor de passer, og tilpasset, hvor de ikke gør, så hvert "
                "projekt ikke starter forfra.")
    bullet(doc, "Kunden inddraget tidligt og ærligt, også når svaret er, at en løsning bliver dyrere end "
                "håbet.")
    bullet(doc, "Beslutninger nedskrevet med begrundelse, så eftertiden kan se, hvad der blev fravalgt og "
                "hvorfor.")
    bullet(doc, "Kvalitet og tid holdt i samme samtale, for en leverance der kommer for sent, er sjældent "
                "billigere.")
    bullet(doc, "Erfaring delt med kolleger, så viden ikke bliver personafhængig.")
    bullet(doc, "Fremdrift fulgt på skrift, med risiko, tidsplan og ressourcer gennemgået i fast rytme.")
    bullet(doc, "Engelsk og dansk brugt om hinanden, så leverancer kan læses af alle i projektet.")
    bullet(doc, "Faglig nysgerrighed holdt ved lige, for et rådgivende hus lever af at vide noget, der er "
                "nyere end sidste projekt.")
    bullet(doc, "Leverandører og entreprenører fulgt på samme dokumentation som kunden, så et tilbud kan "
                "sammenlignes med et andet uden en mellemregning.")
    bullet(doc, "Grænseflader dokumenteret med navn, dato og ansvar, så en ændring i ét fag kan spores i "
                "de fag, den rører.")

    h1(doc, "Udvalgte leverancer")

    bullet(doc, "37 samtidige CAPEX-projekter i GMP-regulerede miljøer planlagt og fulgt til aflevering med "
                "nul kritiske fund ved inspektion.")
    bullet(doc, "Udstyrspakker leveret som lead med scope, kvalitet, tid og ressourcer, inklusive "
                "ændringshåndtering undervejs.")
    bullet(doc, "Clean utility-systemer specificeret og koordineret med automation, HVAC, arkitektur og el, "
                "så anlægget kunne idriftsættes uden at bygge om.")
    bullet(doc, "CIP/SIP-anlæg, tanke, procesrør og instrumentering testet med FAT/SAT og IQ/OQ/PQ og "
                "afleveret med dokumentation, der holdt ved gennemgang.")
    bullet(doc, "Containment og pulverhåndtering specificeret i regulerede produktionsmiljøer.")
    bullet(doc, "Kravspecifikation og teknisk dokumentation skrevet, så den kunne læses af både "
                "leverandør, validering og drift.")
    bullet(doc, "Standard work og 5S indført i tekniske arbejdsgange, så den rigtige rækkefølge blev den "
                "nemmeste at følge.")
    bullet(doc, "Digitale værktøjer bygget til beregning, dokumentation og rapportering, så forbedringer "
                "kunne følges på data frem for på fornemmelser.")
    bullet(doc, "Ventilations- og klimaanlæg projekteret og leveret til industri- og erhvervskunder, med "
                "indregulering, måling og aflevering som dokumenteret proces.")
    bullet(doc, "El-tekniske anlæg projekteret i LV, MV og HV med myndighedsdokumentation og "
                "idriftsættelsesprotokol, så anlægget kunne sættes i drift uden at vente på papir.")
    bullet(doc, "Kundedialog og workshops brugt til at finde krav, der ellers dukkede op som ændringer i "
                "byggefasen, hvor de er dyrest.")

    h1(doc, "Erfaring")

    para(doc, "Data Power Consultant ApS · København · CTO, AI-afdeling, og ansvarlig for el-teknik og "
              "ventilation (LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 til nu · fuldt P&L-ansvar, 4-10 specialister", space_after=3, keep_with_next=True)
    bullet(doc, "AI- og dataløsninger leveret fra krav til aflevering, med acceptkriterier aftalt før "
                "opstart.")
    bullet(doc, "Specialister prioriteret på tværs af to parallelle organisationer med én plan og ét sæt "
                "mål.")
    bullet(doc, "El- og ventilationsteknik på industri- og erhvervsprojekter, med myndighedsforhold og "
                "dokumentation.")

    para(doc, "ELOHVAC · Storkøbenhavn · Indehaver og teknisk direktør", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "maj 2023 til november 2026 · fuldt P&L-ansvar, 5 elektrikere og 3 lærlinge",
         space_after=3, keep_with_next=True)
    bullet(doc, "Tekniske projekter fra tilbud til aflevering, med udbud, aftalegrundlag og opfølgning som "
                "egen opgave.")
    bullet(doc, "Ventilation, køl og el projekteret og koordineret med kundens egne fag og leverandører.")
    bullet(doc, "Kvalitet og arbejdsmiljø styret via instrukser, dokumentation og faste gennemgange.")

    para(doc, "Novo Nordisk A/S · Kalundborg og Bagsværd · Senior idriftsættelsesingeniør og projektleder, "
              "elsystem", bold=True, space_after=2, keep_with_next=True)
    para(doc, "november 2022 til juli 2024 · 37 CAPEX-projekter, DKK 2-10 mio.", space_after=3,
         keep_with_next=True)
    bullet(doc, "Udstyr og anlæg idriftsat under GMP, FDA og EMA med FAT/SAT og IQ/OQ/PQ og nul kritiske "
                "fund ved aflevering.")
    bullet(doc, "Procesteknisk udstyr som CIP/SIP-anlæg, tanke, procesrør og instrumentering koordineret "
                "med proces, automation og drift.")
    bullet(doc, "Tværfaglig koordinering af op til 25 specialister gennem projekterne.")

    para(doc, "Ventek-Air A/S · Storkøbenhavn · Projektleder, ventilation og klima", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "januar 2022 til november 2022 · 14 personer, 11 projekter", space_after=3,
         keep_with_next=True)
    bullet(doc, "Ventilations- og klimaanlæg projekteret og leveret til industri- og "
                "erhvervskunder.")
    bullet(doc, "Fremdrift, økonomi og kvalitet fulgt på 11 samtidige projekter.")

    para(doc, "Biofos og Lynetten · København · Vedligeholdelses- og driftsleder", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "2017 til 2022 · døgnbemandet kritisk infrastruktur", space_after=3, keep_with_next=True)
    bullet(doc, "24/7 drift og vedligehold på procesanlæg, pumper, ventiler, kedler og "
                "højspændingsanlæg.")
    bullet(doc, "Skiftehold ledet med klare forventninger og dokumenteret opfølgning.")

    para(doc, "ARJ · Teheran · Projektleder og mekanikansvarlig", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "2003 til 2010 · 12 mekanikere og teknikere", space_after=3, keep_with_next=True)
    bullet(doc, "Mekaniske anlæg designet, dimensioneret og idriftsat til industrikunder.")
    bullet(doc, "Teknisk dokumentation og frigivelse af anlæg som eget ansvar.")

    h1(doc, "Uddannelse")

    bullet(doc, "Maskinmester, B.Tech (EQF6), Technology Management and Mechanical Engineering, "
                "Copenhagen School of Marine Engineering & Technology Management, 2017-2022.")
    bullet(doc, "Elektromekanisk ingeniør (EQF6), el- og maskinteknisk anlægsdesign, Tehran Technical "
                "University, 1999-2003. Design, dimensionering og optimering af elektriske og mekaniske "
                "industrianlæg samt pumpe- og maskinsystemer.")
    bullet(doc, "Elautoriseret maskinmester (LV/MV/HV), Sikkerhedsstyrelsen, maj 2023.")
    bullet(doc, "PRINCE2 Foundation, projektledelse.")
    bullet(doc, "STCW A-III/1, maskinpasser, maritim basisuddannelse.")
    bullet(doc, "Køleteknik og klimaanlæg (AMU), Mercantec, 2021.")
    bullet(doc, "HF, matematik og fysik, VUC, 2012-2017.")

    h1(doc, "Kompetencer")

    para(doc, "Proces og udstyr: procesteknisk udstyr, clean utility-systemer (WFI, PW, procesluft, ren "
              "damp), CIP/SIP, tanke, procesrør, instrumentering, pumper, ventiler, containment og "
              "pulverhåndtering.")
    para(doc, "Reguleret miljø: GMP og GMP-regulerede miljøer i pharmaproduktion og biotekindustrien, "
              "validering, FAT/SAT, IQ/OQ/PQ, dokumentation, audits og inspektioner.")
    para(doc, "Projekt og rådgivning: kravspecifikation, konceptudvikling til eksekvering, projektering, "
              "lead på udstyrspakker, scope, kvalitet, tid og ressourcer, kundedialog, workshops, "
              "interessenthåndtering, risiko og tidsplan.")
    para(doc, "Fag og grænseflader: automation, HVAC, arkitektur, el (LV/MV/HV), ventilation, køl, "
              "koordinering af tværfaglige projektteams.")
    para(doc, "Metode: PRINCE2, standard work, 5S, PDCA, LEAN, forbedringsarbejde og systematisk "
              "erfaringsdeling.")
    para(doc, "Udstyr og anlæg: FAT/SAT og idriftsættelse, køl og ventilation, kedler og trykbærende "
              "udstyr, pumper og ventiler, højspænding (MV/HV) og styring via SCADA og PLC.")
    para(doc, "Sprog: dansk (modersmål), engelsk (professionelt niveau, skrift og tale), persisk "
              "(modersmål).")
    para(doc, "Forhold: bosat i Måløv, kørekort og bil, kan køre til projekter på Sjælland og har Herlev "
              "som naturligt udgangspunkt. Dansk permanent opholdstilladelse, bosat og arbejdende i Danmark "
              "siden 2010.")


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
