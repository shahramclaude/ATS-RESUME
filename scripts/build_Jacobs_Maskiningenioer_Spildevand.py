#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Jacobs_Maskiningenioer_Spildevand.py
Jacobs — Maskiningeniør med spildevandserfaring (Danmark). Dansk dokument.

Stilvalg (style_guard 3/3 mod #504):
  register : Driftsvinduet (anlægget kan ikke lukkes, fordi det skal bygges om)
  åbning   : AN (begrænsningen: driften bestemmer designet, ikke omvendt)
  struktur : Anlægget, projekteringen, udførelsen
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Jacobs_Maskiningenioer_Spildevand.docx")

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
    for line in ("Jacobs", "Water & Wastewater, Danmark"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære rekrutterende team,", space_after=8)

    para(doc,
         "Et renseanlæg kan ikke lukkes, fordi det skal bygges om. Det skal behandle vand hele vejen "
         "gennem ombygningen, og det gør driftsvinduet til den første tekniske betingelse i projektet, "
         "ikke til noget, der bliver aftalt i uge 40. Jeg har stået på den anden side af den betingelse i "
         "4,5 år på Lynetten, hvor anlægget kørte 24/7, mens der blev skiftet komponenter, lavet "
         "omlægninger og bygget nyt. Den erfaring er grunden til, at jeg søger rollen som maskiningeniør "
         "i jeres spildevandsteam: jeg ved, hvad en projekteringsbeslutning koster, når den møder et anlæg, "
         "der ikke må tabe trykket.")

    para(doc,
         "Jacobs beskriver sin tilgang som challenging today to reinvent tomorrow, og ambitionen om "
         "thriving cities, resilient environments, mission-critical outcomes rammer præcis det, "
         "spildevand handler om. I Danmark bygges der om på forsyningernes anlæg i en takt, hvor hver "
         "kapacitetsudvidelse skal passes ind i eksisterende drift, myndighedskrav og en økonomi, der "
         "skal kunne forsvares politisk. Det er samfundskritiske projekter i ordets bogstavelige "
         "forstand, og det er den type arbejde, der kan forandre verden til det bedre, som I selv "
         "formulerer det, sammen med verdens førende eksperter og Jacobs' globale netværk og tekniske "
         "ekspertise.")

    para(doc,
         "Min baggrund dækker begge sider af bordet. Jeg har selv dimensioneret og projekteret "
         "mekaniske installationer på spildevandsanlæg og procesanlæg i flere projekter, herunder "
         "procesinstallationer som pumper, røranlæg, ventiler og blæsere, og "
         "jeg har selv skrevet de tekniske beskrivelser, specifikationer og det udbudsmateriale, som "
         "entreprenørerne bød ind på. Jeg har haft byggeledelse og fagtilsyn som eget ansvar på "
         "anlægsprojekter, med kvalitet, sikkerhed, tid og økonomi på mit bord, og jeg har gennemført "
         "Design & Build-projekter. Slambehandling og biogasanlæg kender jeg fra både drift og projekter. "
         "Jeg er uddannet maskinmester og elektromekanisk ingeniør og ikke civilingeniør, hvilket aldrig "
         "har været den afgørende forskel i praksis. Det, jeg ikke har, er FIDIC-kontrakter og en "
         "årrække i en stor rådgivervirksomhed. Det siger jeg hellere nu end i en samtale om løn.")

    h2(doc, "Anlægget")
    para(doc,
         "En projekteringsfejl på et renseanlæg viser sig først, når nogen skal lukke en kanal, der "
         "betjener et bassin, som ikke må tømmes. Derfor tænker jeg i driftsvinduer, når jeg læser et "
         "anlægsdesign: hvad skal der være i drift, mens vi bygger, hvilke ventiler skal kunne lukkes "
         "uden at stoppe processen, hvor sidder bypass, og hvem skal kunne betjene det om natten uden at "
         "ringe til projektlederen. Det er billige spørgsmål i projekteringen og dyre i udførelsen, og de "
         "er grunden til, at jeg holder af at arbejde med ombygninger frem for nybyg.")

    para(doc,
         "Pumper, røranlæg og slamudstyr er også en vedligeholdelsesopgave, der bliver besluttet på "
         "tegningsbordet. En pumpestation, der kan tømmes og renses uden at en mand skal ned i en "
         "beholder med åbent låg, er et designvalg og ikke en serviceeftersyn. Den slags detaljer kommer "
         "fra drift, og de er den del af min erfaring, jeg tager med ind i rådgivningen.")

    h2(doc, "Projekteringen")
    para(doc,
         "Dimensionering er håndværk, og dokumentationen er beviset. Et sæt tekniske beskrivelser skal "
         "være skrevet så præcist, at en entreprenør kan byde på dem uden at gætte, og så entydigt, at "
         "en tvist om leverancen kan afgøres ud fra dokumentet og ikke ud fra hukommelse. Jeg har "
         "skrevet beskrivelser, specifikationer og udbudsmateriale selv, og jeg har prøvet at modtage dem "
         "som entreprenør, hvilket er den mest effektive måde at lære, hvor de svigter. Projektledelse af "
         "egne projekteringsopgaver og af tekniske fagpakker har været en fast del af det, sammen med "
         "tidsplanlægning og opfølgning på, hvem der leverer hvornår.")

    para(doc,
         "Tværfaglig koordinering er hvor projekteringen vinder eller taber. Mekanik, proces, el, "
         "instrumentering og byggeri deler de samme fysiske kubikmeter, og en pumpekurve, der ikke passer "
         "med den trykføler, el-siden har valgt, bliver en ændringssag. Jeg arbejder med HAZOP og design "
         "reviews som aftalte milepæle og med en snitfladeliste, hvor hver grænseflade har et navn og en "
         "dato, og tekniske afklaringer bliver skrevet ned, mens de er friske. Kvalitetssikring af egne "
         "leverancer gør jeg, før nogen beder om det.")

    h2(doc, "Udførelsen")
    para(doc,
         "På et anlægsprojekt er byggeledelse mest logistik og konfliktløsning. Entreprenøren vil have "
         "adgang, bygherren vil have drift, leverandøren vil have en teknisk afklaring, og alle tre har "
         "ret i hver deres pointe. Projektændringer og forespørgsler håndteres, mens arbejdet kører, og "
         "jeg har prøvet at stå i midten med ansvar for kvalitet, sikkerhed, tid "
         "og økonomi, med LOTO og arbejdstilladelser som daglig rutine og med AB 18 som ramme om, hvem "
         "der betaler, når noget ændrer sig. FAT og SAT er for mig aftalte begivenheder med skriftlig "
         "dagsorden, og idriftsættelse er noget, driften er inviteret med til, længe før dagen hvor "
         "knappen trykkes.")

    para(doc,
         "Design & Build har lært mig at læse kontrakten som et teknisk dokument. Når samme part både "
         "projekterer og bygger, flytter risiciene sig ind i designet, og de beslutninger, der bliver "
         "dyre, er dem, der bliver udskudt. Min vane er at beskrive konsekvensen, før den bliver et "
         "krav fra en advokat.")

    h2(doc, "Kunderne og teamet")
    para(doc,
         "Dialog med forsyninger, kommuner og industrielle kunder er ikke en salgsopgave oven på "
         "teknikken, det er en del af den. Jeg har siddet i møder med myndigheder og politikere om "
         "miljøtilladelser og klimatilpasning, og jeg ved, at et fagligt svar, der ikke kan forklares på "
         "fem minutter, bliver et nej. Tilbud og udbud har jeg skrevet og regnet på, og jeg er vant til "
         "at have kunderelationen, efter at projektet er afleveret, og at forretningsudvikling begynder "
         "med, at den samme kunde ringer igen, og kundetilfredshed og stærke kunderelationer er derfor et "
         "teknisk resultat for mig, ikke en salgsstatistik.")

    para(doc,
         "Tværfaglige teams og internationale projektorganisationer har været en del af hverdagen, også "
         "når tidssoner og sprog gjorde et møde dyrere end en tegning. Med yngre ingeniører bruger jeg "
         "den samme metode, som jeg selv er blevet udviklet med, herunder mentoring: konkrete "
         "opgaver med en ejer, gennemgang af leverancen før den går ud, og faglig sparring frem for "
         "kontrol. For mig er videndeling og faglig udvikling af teamet ikke et personalearrangement, det "
         "er den måde en rådgivervirksomhed bliver ved med at kunne levere på.")

    h2(doc, "Det vil jeg lære først")
    para(doc,
         "Jeg vil lære jeres projekteringssystemer og kvalitetsstyring at kende, jeres standarder for "
         "tekniske beskrivelser og jeres måde at føre tilsyn på. FIDIC-kontrakter vil være nyt for mig, "
         "og det vil den danske rådgiverrolle i spildevandssektoren i nogle henseender også være, fordi "
         "min erfaring er fra drift, entreprenør og bygherreside frem for fra et rådgivende hus. Det er "
         "overkommeligt, fordi fagligheden er den samme, men jeg regner med at bruge de første måneder på "
         "at lære formen og ikke på at lære faget.")

    h2(doc, "De første 90 dage")
    para(doc,
         "Første 30 dage: læse de kørende projekter igennem, møde projektlederne og de tekniske "
         "specialister, tage ud på et af anlæggene og se, hvordan leverancerne lander i driften. By day "
         "60: et overblik over, hvor mine faglige styrker kan lette det mest, en aftalt form for "
         "design review og en snitfladeliste på de projekter, jeg er med i. Efter 90 dage: en fagpakke "
         "eller et mindre projekt med eget ansvar, og en række beskrivelser, som en kollega har kunnet "
         "genbruge.")

    para(doc,
         "I lægger vægt på samarbejde og på, at fysisk tilstedeværelse betyder noget for både kultur og "
         "kundleverance, og det passer med den måde, jeg bedst arbejder på, også med jeres hybrid working "
         "policy. Jeg søger ikke en stilling, "
         "hvor jeg sidder alene med en beregning. Jeg søger ind i et team, hvor innovative og "
         "bæredygtige løsninger bliver til noget, fordi nogen har tænkt over, hvordan de kan drives om "
         "fem år.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, NAME, bold=True)


def cv(doc):
    doc.add_page_break()

    name_block(doc, CONTACT_CV)

    h1(doc, "Profil")
    para(doc,
         "Maskinmester og elektromekanisk ingeniør med mere end 20 års erfaring fra anlæg, proces og "
         "teknik, heraf 4,5 år med 24/7 spildevandsdrift på Lynetten. Jeg har selv dimensioneret og "
         "projekteret mekaniske installationer i flere projekter, skrevet tekniske beskrivelser og "
         "udbudsmateriale, og haft byggeledelse og fagtilsyn som eget ansvar på anlægsprojekter med "
         "kvalitet, sikkerhed, tid og økonomi i fokus. Erfaringen spænder over renseanlæg, "
         "pumpestationer, slam og biogasanlæg, pumpesystemer, røranlæg, ventiler og blæsere, og den er "
         "bygget op omkring anlæg, der skulle køre, mens de blev ændret. Jeg arbejder med HAZOP, FMEA og "
         "design reviews som faste milepæle og med AB 18 og Design & Build som kontraktgrundlag.")

    h1(doc, "Prioriteringer og tilgang")

    bullet(doc,
           "Maskinprojektering. Dimensionering og projektering af pumper, røranlæg, ventiler, blæsere og "
           "slamudstyr, med hydraulik, tryktab og driftsscenarier regnet igennem før valget af udstyr.")

    bullet(doc,
           "Tekniske beskrivelser og udbud. Beskrivelser og specifikationer skrevet så entydigt, at en "
           "entreprenør kan byde uden at gætte, og så en tvist kan afgøres ud fra dokumentet.")

    bullet(doc,
           "Driftsvinduer. Projektering af ombygninger med anlæg i drift: bypass, sektionering, "
           "arbejdstilladelser, LOTO og en plan for, hvad der må lukkes hvornår.")

    bullet(doc,
           "Tværfaglig koordinering. Snitflader til proces, el, instrumentering og byggeri med et navn og "
           "en dato på hver grænseflade, så ændringssager bliver undtagelsen.")

    bullet(doc,
           "Design reviews og HAZOP. Faste milepæle med skriftlig dagsorden, opfølgning på handlinger og "
           "kvalitetssikring af egne leverancer, før de går videre.")

    bullet(doc,
           "Byggeledelse og fagtilsyn. Kvalitet, sikkerhed, tid og økonomi fulgt op på pladsen, med "
           "koordinering mellem entreprenører, leverandører og bygherre og med AB 18 som ramme.")

    bullet(doc,
           "FAT, SAT og idriftsættelse. Testaftaler med skriftlig dagsorden, gennemført test på fabrik og "
           "on site, og overdragelse til drift med dokumentation, instrukser og oplæring.")

    bullet(doc,
           "Design & Build. Kontrakten læst som et teknisk dokument, hvor risiciene flytter sig ind i "
           "designet, og hvor udskudte beslutninger er dem, der bliver dyre.")

    bullet(doc,
           "Projektøkonomi og planlægning. Fuldt P&L-ansvar i to virksomheder, kalkulation og tilbud, "
           "ressourcestyring og tidsplaner, der kan forsvares over for både bygherre og egen ledelse.")

    bullet(doc,
           "Kunder og myndigheder. Dialog med forsyninger, kommuner, industri og myndigheder, møder om "
           "miljøtilladelser og klimatilpasning, og en kunderelation der holder efter aflevering.")

    bullet(doc,
           "Sikkerhed og arbejdsmiljø. Arbejdstilladelser, LOTO, sikkerhedsrunderinger og "
           "risikovurderinger som daglig praksis på anlæg i drift, ikke som kampagne.")

    bullet(doc,
           "Mentoring og videndeling. Yngre ingeniører udviklet gennem konkrete opgaver med en ejer, "
           "gennemgang før leverancen går ud, og faglig sparring frem for kontrol.")
    bullet(doc,
           "Sprog og mobilitet. Dansk og engelsk på professionelt niveau, bosat i Måløv og indstillet på "
           "den hybridmodel, I beskriver, med fast tilstedeværelse på kontor og projekt.")

    h1(doc, "Udvalgte leverancer")
    bullet(doc,
           "Renseanlæg i døgndrift: ombygninger og udskiftninger gennemført på anlæg, der ikke måtte "
           "stoppe, med sektionering, arbejdstilladelser og LOTO aftalt med driften først.")
    bullet(doc,
           "Pumpestationer og pumpesystemer: udstyr valgt og dimensioneret efter driftsmønster og "
           "vedligehold, med tømmelige og rensbare installationer som krav i stedet for som ønske.")
    bullet(doc,
           "Slam og biogas: procesudstyr og røranlæg fulgt fra krav og leverandørdialog til montage, test "
           "og overdragelse, med dokumentation der kunne bruges af driften efterfølgende.")
    bullet(doc,
           "Udbudsmateriale: tekniske beskrivelser og specifikationer skrevet selv og brugt i udbud, hvor "
           "entreprenørernes spørgsmål blev færre og svarene kortere.")
    bullet(doc,
           "Egne anlægsprojekter ført gennem udførelsen med byggeledelse og fagtilsyn, kvalitet, "
           "sikkerhed, tid og økonomi fulgt op på pladsen samt mængde- og ændringshåndtering dokumenteret "
           "undervejs.")
    bullet(doc,
           "FAT, SAT og idriftsættelse af tekniske anlæg under GMP og i kritisk infrastruktur, med "
           "testaftaler, afvigelser og overdragelse til drift som en del af leverancen.")

    h1(doc, "Erfaring")

    para(doc, "Biofos A/S (Lynetten) · København · Drifts- og vedligeholdelsesingeniør, 24/7 kritisk "
              "infrastruktur", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2017 til 2022 · SCADA, højspænding, spildevandsbehandling", space_after=3, keep_with_next=True)
    bullet(doc,
           "Drift af renseanlæg i døgndrift med SCADA, højspænding og procesudstyr, hvor oppetid var "
           "målet og dokumentation var midlet.")
    bullet(doc,
           "Ombygninger og udskiftninger gennemført på anlæg i fuld drift, med nedlukningsplaner, "
           "sektionering, arbejdstilladelser og LOTO aftalt med driften først.")
    bullet(doc,
           "Tværfagligt samarbejde med proces, el, instrumentering, entreprenører og myndigheder om "
           "optimering, afvigelser og tilsyn.")

    para(doc, "ELOHVAC ApS · København · Ejer og teknisk direktør, elautoriseret maskinmester "
              "(LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "Maj 2023 til november 2026 · fuldt P&L-ansvar, 5 elektrikere og 3 lærlinge",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Mekaniske og elektriske installationer projekteret og afleveret for offentlige og private "
           "kunder, med dimensionering, beskrivelser og udbudsmateriale udarbejdet selv.")
    bullet(doc,
           "Fagtilsyn og byggeledelse på egne anlægsprojekter, med kvalitet, sikkerhed, tid og økonomi "
           "fulgt op på pladsen og med AB 18 som kontraktgrundlag.")
    bullet(doc,
           "Tilbud, kalkulation og kundedialog, med fuldt ansvar for dækningsgrad og levering.")

    para(doc, "Data Power Consultant ApS · København · CTO, AI-afdeling, og ansvarlig for el-teknik og "
              "ventilation (LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 til nu · fuldt P&L-ansvar, 4-10 specialister", space_after=3, keep_with_next=True)
    bullet(doc,
           "Leverancer fra krav til aflevering, med projektering, dokumentation og acceptkriterier aftalt "
           "før opstart.")
    bullet(doc,
           "AI-løsninger til beregning, dokumentation og rapportering, bygget og sat i drift i en "
           "teknologiafdeling.")
    bullet(doc,
           "Matrixledelse af to parallelle organisationer med fælles specialister og én samlet plan.")

    para(doc, "Novo Nordisk A/S · Kalundborg og Bagsværd · Senior commissioning engineer og "
              "projektleder, elsystemer", bold=True, space_after=2, keep_with_next=True)
    para(doc, "November 2022 til juli 2024 · 37 samtidige CAPEX-projekter, 2-10 mio. kr. hver",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "37 samtidige CAPEX-projekter planlagt og fulgt til aflevering, med afhængigheder mellem "
           "entreprenører, interne specialister og produktion samlet i én plan.")
    bullet(doc,
           "Commissioning, FAT, SAT og kvalificering under GMP, FDA og EMA-krav, med dokumentation "
           "skrevet mens arbejdet skete og nul kritiske fund ved aflevering.")
    bullet(doc,
           "Leverandørdesign og specifikationer gennemgået og godkendt mod krav, med afvigelser rejst før "
           "montage i stedet for efter.")

    para(doc, "Ventek-Air A/S · København · Projektleder, ventilation", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "Januar 2022 til november 2022 · 14 mand, 11 projekter", space_after=3, keep_with_next=True)
    bullet(doc,
           "Elleve ventilationsprojekter i parallel med én plan, ét ressourceoverblik og ét ugentligt "
           "gennemløb.")
    bullet(doc,
           "Projektændringer og forespørgsler håndteret i snitfladen mellem projektering, montage og "
           "kundens egne entreprenører.")

    para(doc, "ARJ · Teheran · Produktions- og produktansvarlig", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "2003 til 2010 · 12 mand, produktportefølje og lancering", space_after=3, keep_with_next=True)
    bullet(doc,
           "Produktportefølje og lancering fra specifikation og leverandørdialog til produktionsstart og "
           "overdragelse til kunden.")
    bullet(doc,
           "Produktionsplanlægning og kvalitetsopfølgning for et team på tolv med lanceringstidspunktet "
           "som eget ansvar.")

    h1(doc, "Uddannelse")
    para(doc, "Maskinmester, B.Tech (EQF6), Technology Management and Mechanical Engineering · "
              "Maskinmesterskolen København · 2017-2022 · GPA 7,6/12", space_after=3)
    para(doc, "Elektromekanisk ingeniør (EQF6), el- og maskinteknisk anlægsdesign · Tehran Technical "
              "University · 1999-2003", space_after=3)
    para(doc, "Elautoriseret maskinmester (LV/MV/HV) · Sikkerhedsstyrelsen · maj 2023", space_after=3)
    para(doc, "PRINCE2, certificeret projektleder · AXELOS/PeopleCert", space_after=3)
    para(doc, "Køleteknik og klimaanlæg (AMU) · Mercantec · 2021", space_after=3)
    para(doc, "STCW, maskinrumskontrollant (A-III/1) og sikringspålagte opgaver · Søfartsstyrelsen · "
              "2021-2023", space_after=3)
    para(doc, "HF, matematik og fysik · VUC · 2012-2017", space_after=3)

    h1(doc, "Kompetencer")
    para(doc, "Proces og mekanik: renseanlæg, pumpestationer, slam- og biogasanlæg, pumpesystemer, "
              "røranlæg, ventiler, blæsere, mekanisk procesudstyr, kompressorer og trykbærende udstyr.")
    para(doc, "Projektering: dimensionering, hydraulik og tryktab, udstyrsvalg, tekniske beskrivelser, "
              "specifikationer, udbudsmateriale, detailprojektering og KS af egne leverancer.")
    para(doc, "Udførelse: byggeledelse, fagtilsyn, arbejdstilladelser, LOTO, koordinering af entreprenører "
              "og leverandører, mængde- og ændringshåndtering, fremdrift og økonomi.")
    para(doc, "Test og idriftsættelse: FAT, SAT, idriftsættelse, performance test, overdragelse til drift "
              "med dokumentation og oplæring.")
    para(doc, "Kontrakt og jura: AB18, ABT 18, Design & Build, tilbud og kalkulation, samt "
              "kunderelationer og forretningsudvikling gennem kundedialog og udbud. FIDIC er ikke prøvet "
              "og nævnes ikke som erfaring.")
    para(doc, "Metoder: HAZOP, HAZID, FMEA, FTA, HACCP, risikovurdering, APV, LEAN og systematisk "
              "problemløsning med 5xHvorfor og Ishikawa.")
    para(doc, "Systemer: SCADA og SRO, CTS og BMS, SAP, Power BI, Excel på avanceret niveau, Python til "
              "beregninger og Dalux FM.")
    para(doc, "Sprog: dansk (modersmål), engelsk (professionelt niveau), persisk (modersmål).")
    para(doc, "Forhold: bosat i Måløv, dansk permanent opholdstilladelse, bosat og arbejdende i Danmark "
              "siden 2010, og mobil på Sjælland og i Jylland.")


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
