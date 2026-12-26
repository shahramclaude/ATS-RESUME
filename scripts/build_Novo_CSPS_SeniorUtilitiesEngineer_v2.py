#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Novo_CSPS_SeniorUtilitiesEngineer_v2.py
Novo Nordisk — Senior Utilities Engineer, Clinical Supplies Packaging & Shipping, Måløv. Dansk.

Opslaget beder om CV med en KORT motivation i CV'et, ikke en særskilt motiveret ansøgning.
Derfor: ét dokument på 3 sider, motiveret afsnit øverst, derefter CV.

Stilvalg (style_guard 3/3 mod #502):
  register : Detailprojekteringen (beslutningen bliver dyr, når den er tegnet, ikke når den er bestilt)
  åbning   : AL (omkostningen ved en beslutning)
  struktur : Faciliteten, dokumentationen, driften
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Novo_CSPS_SeniorUtilitiesEngineer_v2.docx")

NAME = "Shahram Ajloo"
CONTACT = "+45 93 99 95 14 | ajlooshahram@gmail.com | Måløv, Danmark | linkedin.com/in/shahramajloo"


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


def name_block(doc):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(NAME)
    r.bold = True
    r.font.size = Pt(17)
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(2)
    r2 = p2.add_run(CONTACT)
    r2.font.size = Pt(9.5)
    p3 = doc.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p3.paragraph_format.space_after = Pt(8)
    r3 = p3.add_run("Senior Utilities Engineer · Clinical Supplies Packaging & Shipping (CSPS) · "
                    "Måløv · 25. december 2026")
    r3.font.size = Pt(9.5)
    r3.italic = True


def build(doc):
    name_block(doc)

    h1(doc, "Motivation og bidrag")
    para(doc,
         "En teknisk løsning bliver ikke dyr, da den bliver bestilt. Den bliver dyr i "
         "detailprojekteringen, hvor en kanal får den plads, der var tilbage, og hvor et krav om "
         "temperaturstabilitet bliver til et alarmsetpunkt, som driften skal leve med i mange år. "
         "Derfor læser jeg en kravspecifikation med driftsøjet på: hvilke krav kan verificeres ved "
         "afleveringen, og hvilke bliver først opdaget, når den første varme sommer rammer lageret. "
         "Den rolle vil jeg gerne have i jeres nye lager- og forsendelsesfacilitet.")

    para(doc,
         "Jeg søger stillingen som Senior Utilities Engineer, fordi den ligger præcis der, hvor min "
         "erfaring er mest brugbar: et byggeprojekt i detailprojektering, hvor køl, ventilation og "
         "temperaturstyring bliver fastlagt, og en eksisterende GxP-reguleret drift, der bagefter skal "
         "leve med beslutningerne. Jeg har kvalificeret og valideret anlæg i et reguleret miljø, selv "
         "skrevet kravspecifikation, DQ, testplaner og protokoller og ført dem til godkendelse, og jeg "
         "har arbejdet med el, HVAC og køle- og ventilationsanlæg, temperaturstyring og CTS/BMS i "
         "praksis, og elautorisationen er på plads. Det, jeg kan bidrage med, er at "
         "gøre kravene testbare, før de bliver bygget, og at sikre, at afleveringen kan dokumenteres "
         "uden at driften må opfinde svarene senere. Til gengæld er køle- og fryserum med "
         "temperaturmapping af selve rummene noget, jeg ikke har kvalificeret før. Metoden er den "
         "samme, kravene er nye for mig, og det siger jeg hellere nu end i uge tre.")

    para(doc,
         "Jeg bor i Måløv, kender CSPS som ansvarlig for sekundær pakning og distribution af lægemidler "
         "til kliniske forsøg, og vil gerne være en del af Facility Support, hvor fem kolleger dækker "
         "utilities, udstyr, validering og teknisk support, og hvor man kan sparre med erfarne kolleger i "
         "et fagligt stærkt miljø. Jeg har noteret Senior Manager Casper Christensen som kontaktperson "
         "og står til rådighed til en samtale om projektet og om, hvad der skal være på plads ved "
         "afleveringen.")

    h1(doc, "Profil")
    para(doc,
         "Maskinmester og elektromekanisk ingeniør med mere end 20 års erfaring fra tekniske anlæg, hvor "
         "kvalificering og validering har været en fast del af leverancen og ikke et bilag til den. Jeg "
         "har stået i spidsen for 37 samtidige CAPEX-projekter hos Novo Nordisk, en global "
         "medicinalvirksomhed, med GMP-, FDA- og EMA-krav, dokumentation skrevet mens arbejdet skete og "
         "nul kritiske fund ved aflevering. Som ejer og teknisk direktør har jeg haft både teknik, "
         "dokumentation og aflevering i el-, ventilations- og klimaanlæg på mit bord. Jeg arbejder "
         "struktureret med krav, test og afvigelser, "
         "tager initiativ uden at vente på en mødeindkaldelse, og samler teknikere, rådgivere, QA og "
         "leverandører om den samme løsning. Erfaringen kommer fra medicinalindustrien, kritisk "
         "infrastruktur og installationsbranchen, og den er bygget op omkring anlæg, der skulle køre, "
         "mens de blev ændret.")

    h1(doc, "Sådan griber jeg opgaven an")
    para(doc,
         "I detailprojekteringen ville jeg først samle de krav, som driften og QA skal kunne sige ja "
         "til: temperaturgrænser, alarmgrænser, adgang, rengøring og den dokumentation, der skal "
         "afleveres. Derefter ville jeg gå kravspecifikationer, tilbud og tegninger igennem med "
         "rådgiver og leverandør, linje for linje, "
         "og skrive de spørgsmål ned, som ellers dukker op som ændringssag i uge 40. Det er ikke "
         "bureaukrati. Det er den billigste form for projektering, der findes.")
    para(doc,
         "I afleveringsfasen ville jeg bygge test- og valideringspakken, mens installationerne bliver "
         "sat op, så protokoller, målinger og godkendelser følger arbejdet i stedet for at indhente det. "
         "Som holdspiller i et team på fem betyder det også, at opgaverne bliver fordelt efter, hvem der "
         "har tid og indsigt, og at prioriteter bliver sagt højt, når de flytter sig. Jeg er fleksibel "
         "med formen og ret fast på indholdet, og samarbejde på tværs af fagligheder er den del af "
         "arbejdet, jeg holder mest af. Det er også, hvad selvstændigt ejerskab betyder i min praksis: "
         "at opgaven er min, til den er afleveret, også når den del, der kræver hjælp, skal findes hos en "
         "kollega.")
    para(doc,
         "Med rådgivere og leverandører arbejder jeg med skriftlige snitflader: hvem leverer hvilken "
         "dokumentation, hvornår, og hvad der sker, hvis den kommer for sent. Det gør FAT og SAT til "
         "aftalte begivenheder i stedet for overraskelser, og det gør det muligt at sige nej til en "
         "løsning, der ikke kan dokumenteres, tidligt nok til at det stadig er billigt.")

    h1(doc, "Nøglekompetencer")
    bullet(doc,
           "Kvalificering og validering: kravspecifikation og URS, DQ, IQ, OQ og PQ, FAT og SAT, "
           "testplaner, protokoller og kvalificerings- og valideringsdokumentation, ført til "
           "godkendelse og afsluttet ved aflevering.")
    bullet(doc,
           "GxP og dokumentation: GMP-krav til sporbarhed og godkendelser, compliance i et reguleret "
           "produktionsmiljø, audit readiness og dokumentation, der gør anlægget compliant uden at "
           "driften må rekonstruere historikken.")
    bullet(doc,
           "Køl, ventilation og temperaturstyring: køleanlæg, køletårne, ventilationsanlæg og "
           "klimastyring fra el-, ventilations- og klimaanlægsprojekter, temperaturstyringssystemer, "
           "installationer og AMU-køleteknik.")
    bullet(doc,
           "CTS og BMS: bygningsautomatik fra Siemens og Schneider, SRO og SCADA i 24/7-drift, alarmer, "
           "overvågning og historik.")
    bullet(doc,
           "El og elautorisation: elautoriseret maskinmester (LV/MV/HV), elteknisk design, tavler, "
           "idriftsættelse og fejlsøgning på anlæg i drift.")
    bullet(doc,
           "Byggeprojekt og leverandører: tekniske projekter fra kravspecifikation til implementering, "
           "tekniske løsninger, tilbud, rådgivere og leverandører, fremdrift, økonomi og risici i et "
           "projekt under opførelse.")
    bullet(doc,
           "Drift og forbedring: afvigelseshåndtering, ændringsstyring, optimering af eksisterende "
           "faciliteter, vedligehold, kritiske reservedele og nedlukningsplanlægning.")
    bullet(doc,
           "Økonomi og kontrakt: tilbud, kalkulation, budgetopfølgning, akkord og leverandøraftaler, "
           "med fuldt P&L-ansvar i to virksomheder.")
    bullet(doc,
           "Projektledelse: PRINCE2, fremdrift og milepæle, risikolog med ansvar og dato, "
           "beslutningslog og ugentlig opfølgning med både teknikere og ledelse.")
    bullet(doc,
           "Kommunikation: dansk og engelsk i skrift og tale med teknikere, rådgivere, QA og ledelse, "
           "korte beslutningsoplæg og status, der kan læses på et minut.")
    bullet(doc,
           "Myndighed og tilsyn: sager og tilsynsforløb håndteret med dokumentation, frister og "
           "opmærksomhed på, hvad der bliver stående i myndighedens sagsakter.")
    bullet(doc,
           "Systemer og sprog: SAP, Power BI, Dalux FM, Office på avanceret niveau, dansk og engelsk "
           "skriftligt og mundtligt.")

    h1(doc, "Udvalgte leverancer")
    bullet(doc,
           "37 samtidige CAPEX-projekter hos Novo Nordisk, alle fulgt til aflevering med dokumentation "
           "skrevet undervejs og nul kritiske fund.")
    bullet(doc,
           "Anlægsarbejde udført på anlæg i fuld produktion, hvor nedlukning, LOTO og dokumentation "
           "skulle passe sammen i samme vindue.")
    bullet(doc,
           "Køletårne, RO-vandbehandling og kedel- og dampsystemer i drift og i projekter, med "
           "fejlsøgning, vedligehold og optimering som opfølgning.")
    bullet(doc,
           "CTS og BMS fra Siemens og Schneider sat i drift, fejlsøgt og brugt som grundlag for "
           "beslutninger om indeklima og energiforbrug.")
    bullet(doc,
           "Elleve ventilationsprojekter i parallel med 14 mand og ét ugentligt gennemløb, hvor "
           "prioriteter blev flyttet uden at tidsplanen faldt fra hinanden.")
    bullet(doc,
           "25 højt specialiserede kolleger koordineret i matrix på tværs af engineering, indkøb og "
           "anlæg, uden personaleansvar og med skriftlige regler for, hvad der vejer tungest.")
    bullet(doc,
           "Serviceaftaler målt på nul kritiske fund og på kunder, der kom igen med næste projekt, "
           "gennem flere år og med samme lille team på sagen.")

    h1(doc, "Erfaring")

    para(doc, "Data Power Consultant ApS · København · CTO, AI-afdeling, og ansvarlig for el-teknik og "
              "ventilation (LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 til nu · fuldt P&L-ansvar, 4-10 specialister", space_after=3)
    bullet(doc,
           "Tekniske leverancer fra krav til aflevering, med dokumentation og acceptkriterier aftalt "
           "før opstart.")
    bullet(doc,
           "AI-løsninger bygget og sat i drift i en teknologiafdeling, fra use case og data til den "
           "rutine, teamet faktisk følger.")
    bullet(doc,
           "Matrixledelse af to parallelle organisationer med fælles specialister og én samlet plan.")
    bullet(doc,
           "Leverancer til kunder i både offentlig og privat sektor, hvor tilbud, kontraktgrundlag og "
           "dokumentation var en del af leverancen og ikke noget, der blev skrevet bagefter.")

    para(doc, "ELOHVAC ApS · København · Ejer og teknisk direktør, elautoriseret maskinmester "
              "(LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "Maj 2023 til november 2026 · fuldt P&L-ansvar, 5 elektrikere og 3 lærlinge",
         space_after=3)
    bullet(doc,
           "El-, ventilations- og klimaanlæg projekteret og afleveret for private og offentlige kunder, "
           "med krav, dokumentation og afleveringstest ejet af samme lille team.")
    bullet(doc,
           "Kvalificering, kommissionering og validering koordineret med leverandører, myndigheder og "
           "kundens tekniske organisation, dokumenteret før overdragelse.")
    bullet(doc,
           "Serviceaftaler og kunderelationer båret over år, målt på nul kritiske fund og på kunder, der "
           "kom igen med næste projekt.")

    para(doc, "Novo Nordisk A/S · Kalundborg og Bagsværd · Senior commissioning engineer og "
              "projektleder, elsystemer", bold=True, space_after=2, keep_with_next=True)
    para(doc, "November 2022 til juli 2024 · 37 samtidige CAPEX-projekter, 2-10 mio. kr. hver",
         space_after=3)
    bullet(doc,
           "37 samtidige CAPEX-projekter planlagt og fulgt til aflevering, med afhængigheder mellem "
           "entreprenører, interne specialister og produktion samlet i én plan og én rapportering.")
    bullet(doc,
           "Commissioning og kvalificering under GMP, FDA og EMA-krav, med dokumentation skrevet mens "
           "arbejdet skete og nul kritiske fund ved aflevering.")
    bullet(doc,
           "Matrixledelse af 25 højt specialiserede kolleger inden for engineering, indkøb og anlæg, "
           "uden at eje deres personaleledelse.")

    para(doc, "Ventek-Air A/S · København · Projektleder, ventilation", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "Januar 2022 til november 2022 · 14 mand, 11 projekter", space_after=3)
    bullet(doc,
           "Elleve ventilationsprojekter i parallel med én plan, ét ressourceoverblik og ét ugentligt "
           "gennemløb.")
    bullet(doc,
           "Tekniske problemer løst i snitfladen mellem projektering, montage og kundens egne "
           "entreprenører, med beslutningen taget på pladsen og dokumenteret bagefter.")
    bullet(doc,
           "Tilbudsberegning og materialevalg i samarbejde med leverandører, så pris og teknisk løsning "
           "passede sammen, før ordren blev sendt.")

    para(doc, "Biofos A/S (Lynetten) · København · Drifts- og vedligeholdelsesingeniør, 24/7 kritisk "
              "infrastruktur", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2017 til 2022 · SCADA, højspænding, spildevandsbehandling", space_after=3)
    bullet(doc,
           "Driftssikkerhed i et anlæg, der ikke måtte stoppe, med nedlukningsplanlægning, kritiske "
           "reservedele og dokumentationsdisciplin som daglig praksis.")
    bullet(doc,
           "Udbedring og optimering på anlæg i fuld drift, med afvigelser, ændringsstyring og kontakt "
           "til tilsyn og myndighed.")
    bullet(doc,
           "SRO og SCADA brugt dagligt til at se anlæggets tilstand, stille diagnoser og prioritere "
           "indsatsen, før en driftstabsfejl blev til en miljøsag.")

    para(doc, "ARJ · Teheran · Produktions- og produktansvarlig", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "2003 til 2010 · 12 mand, produktportefølje og lancering", space_after=3)
    bullet(doc,
           "Produktportefølje og lancering fra specifikation og leverandørdialog til produktionsstart "
           "og overdragelse til kunden.")
    bullet(doc,
           "Produktionsplanlægning og kvalitetsopfølgning for et team på tolv med lanceringstidspunktet "
           "som eget ansvar.")
    bullet(doc,
           "Leverandørvalg og prøvning af nye komponenter inden produktionsstart, med afvigelser "
           "håndteret inden lancering.")

    h1(doc, "Anlæg jeg har arbejdet med")
    bullet(doc,
           "Køl og ventilation: køletårne, ventilationsanlæg, klimaanlæg og køletekniske installationer, "
           "inklusive fejlsøgning på anlæg, der ikke måtte stå stille.")
    bullet(doc,
           "Proces og forsyning: kedler og damp, RO-vandbehandling, pumpesystemer, sprinkleranlæg og "
           "trykforøgeranlæg i kritisk infrastruktur.")
    bullet(doc,
           "El og forsyning: MV/HV-stationer, tavler, UPS og batterianlæg, EPMS og DCIM i "
           "datacenterinfrastruktur samt udendørs belysning og stålkonstruktioner.")
    bullet(doc,
           "Overvågning og automatik: CTS og BMS fra Siemens og Schneider, SRO og SCADA, alarmer, "
           "trends og historik som grundlag for beslutninger i stedet for fornemmelser.")
    bullet(doc,
           "Kvalitet og risiko: HAZID, FMEA, HAZOP, FTA og IEC 61508 som metoder, ISO 9001, ISO 14001 "
           "og ISO 45001 i praksis samt kalibreringsprogram med intervaller og sporbarhed.")
    bullet(doc,
           "Byggeri og infrastruktur: udendørs belysning, fundamenter og stålkonstruktioner i el- og "
           "anlægsprojekter, hvor entreprenører og rådgivere skulle levere i samme rækkefølge som "
           "projektplanen.")

    h1(doc, "De første 90 dage")
    para(doc,
         "Første 30 dage: læse URS, tilbud og tegninger igennem, gå kravene igennem med drift og QA og "
         "skrive listen over de krav, der endnu ikke kan testes. Den liste er den ærlige status på "
         "projektet.")
    para(doc,
         "Dag 60: test- og valideringsplanen på plads med protokoller, ansvar og rækkefølge, så "
         "leverandører og rådgivere ved, hvornår de skal levere hvad, og FAT kan ligge før montagen "
         "slutter. Dag 90: første protokol gennemført, afvigelsesvejen prøvet i praksis, og "
         "afleveringspakken skitseret, så driften kan se, hvad de får. Efter de første 90 dage skulle "
         "projektet kunne svare på ét spørgsmål uden at lede: hvad er den næste milepæl, hvem ejer den, "
         "og hvilke krav mangler stadig at blive testet.")


    h1(doc, "Om at arbejde hos Novo")
    para(doc,
         "Jeres beskrivelse af samarbejde, videndeling og frihed under ansvar er den form for "
         "arbejdsplads, jeg selv prøver at skabe: tydeligt ejerskab, og kolleger der kan sparre, når "
         "noget er svært. I en global medicinalvirksomhed med en unik kultur og stærke resultater "
         "betyder det også kontinuerlig læring og karriereudvikling, og det bruger jeg bevidst, fordi "
         "tekniske anlæg og krav flytter sig hele tiden.")
    para(doc,
         "Vi skaber de bedste resultater sammen, og et team hvor fagligheder gør hinanden bedre, er der, "
         "jeg arbejder bedst. Derfor vil jeg også gerne være tæt på rådgiverne og leverandørerne i "
         "byggeprojektet, så viden bliver i huset, når byggeriet er afleveret, og ikke forsvinder med "
         "dem, der tegnede det.")

    h1(doc, "Metoder og værktøjer")
    bullet(doc,
           "Risiko og kvalitet: HAZID, FMEA, HAZOP, FTA og IEC 61508, 8D, SPC og MSA/GR&R samt "
           "kalibreringsprogram med intervaller, sporbarhed og godkendelser.")
    bullet(doc,
           "Systemer: SAP til ordrer, indkøb og økonomiopfølgning, Power BI til status og afvigelser, "
           "Excel på avanceret niveau og Python til beregninger og dataanalyse.")
    bullet(doc,
           "Dokumentation: kravspecifikation, DQ, protokol, afvigelse, ændringssag og "
           "afleveringspakke, skrevet så en kollega kan overtage sagen uden at ringe.")

    h1(doc, "Uddannelse")
    para(doc, "Maskinmester, B.Tech (EQF6), Technology Management and Mechanical Engineering · "
              "Maskinmesterskolen København · 2017-2022 · GPA 7,6/12", space_after=3)
    para(doc, "Elektromekanisk ingeniør (EQF6), el- og maskinteknisk anlægsdesign · Tehran Technical "
              "University · 1999-2003", space_after=3)
    para(doc, "Elautoriseret maskinmester (LV/MV/HV) · Sikkerhedsstyrelsen · maj 2023", space_after=3)
    para(doc, "Køleteknik og klimaanlæg (AMU) · Mercantec · 2021", space_after=3)
    para(doc, "PRINCE2, certificeret projektleder · AXELOS/PeopleCert", space_after=3)
    para(doc, "STCW, maskinrumskontrollant (A-III/1) og sikringspålagte opgaver · Søfartsstyrelsen · "
              "2021-2023", space_after=3)
    para(doc, "HF, matematik og fysik · VUC · 2012-2017", space_after=3)

    h1(doc, "Sprog og formalia")
    para(doc, "Sprog: dansk (modersmål), engelsk (professionelt niveau), persisk (modersmål), skriftligt "
              "såvel som mundtligt.")
    para(doc, "Autorisation: elautoriseret maskinmester (LV/MV/HV), Sikkerhedsstyrelsen, maj 2023. "
              "Kørekort B.")
    para(doc, "Arbejdssted og ophold: bosat i Måløv, få kilometer fra CSPS. Dansk permanent "
              "opholdstilladelse, bosat og arbejdende i Danmark siden 2010.")
    para(doc, "Referencer og dokumentation: CV, diplomer, autorisation og referencer fremsendes på "
              "anmodning.")


def main():
    doc = Document()
    configure(doc)
    build(doc)
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
