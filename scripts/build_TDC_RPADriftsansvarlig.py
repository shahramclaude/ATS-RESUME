#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_TDC_RPADriftsansvarlig.py
TDC Brands — RPA Driftsansvarlig, Teglholmsgade 1, København SV (req10833). Dansk CV med kort introduktion.

Opslaget: "Det er ikke nødvendigt at vedhæfte en motiveret ansøgning, men du bedes venligst inkludere
en kort introduktion i dit CV om, hvorfor du søger denne stilling" + "undlade at tilføje et foto".
Derfor ét CV-dokument med introduktion øverst, intet brev, intet foto, ingen alder.

Stilvalg (style_guard 3/3 mod #519):
  register : Driftsbordet klokken 06 (driften måles på, hvad der skete, mens ingen kiggede)
  åbning   : D
  struktur : Driften, hændelsen, forbedringen
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_TDC_RPADriftsansvarlig.docx")

NAME = "Shahram Ajloo"
CONTACT = ("+45 93 99 95 14 | ajlooshahram@gmail.com | Måløv, Danmark | linkedin.com/in/shahramajloo")


def configure(doc):
    st = doc.styles

    normal = st["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.line_spacing = 1.05

    rpr = normal.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for a in ("w:ascii", "w:hAnsi", "w:cs"):
        rfonts.set(qn(a), "Calibri")

    for hname, before, after in (("Heading 1", 10, 3), ("Heading 2", 8, 3)):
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
    lb.paragraph_format.space_after = Pt(2)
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


def page_break(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.add_run().add_break(WD_BREAK.PAGE)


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
    p3.paragraph_format.space_after = Pt(10)
    r3 = p3.add_run("RPA Driftsansvarlig · TDC Brands · req10833")
    r3.font.size = Pt(9.5)
    r3.italic = True


def cv(doc):
    name_block(doc)

    h1(doc, "Hvorfor jeg søger")

    para(doc,
         "Et team med 250 processer i drift, en platform der skal køre hver nat, og en rolle hvor "
         "arbejdet består i at holde noget kørende frem for at bygge noget nyt. Den slags ansvar har "
         "været mit i femten år, i produktionsmiljøer hvor nedetid betød en stoppet produktion eller et "
         "anlæg, der ikke leverede. Stabil drift er det, jeg måles på, og det er derfor jeg søger "
         "stillingen som RPA Driftsansvarlig i Finance Automation & AI hos TDC Brands.")

    para(doc,
         "Jeg har ikke arbejdet med Blue Prism, og jeg har ikke haft RPA-drift som selvstændigt område. "
         "Det siger jeg først, så det ikke skal afklares senere. Det jeg har, er driftsansvaret for "
         "forretningskritisk produktion: overvågning, hændelser, akut fejlfinding under tidspres og "
         "dokumentation, der gør, at den næste på vagt kan overtage uden at ringe til mig. Jeg har "
         "prioriteret mellem akutte fejl og mindre kritiske sager ud fra, hvad der ramte forretningen, og "
         "jeg har koordineret løsninger på tværs af teams, der ikke hørte under samme leder. "
         "Driftsmæssig dømmekraft er ikke noget, man læser sig til; den kommer af at have stået med "
         "ansvaret, når det gjaldt.")

    para(doc,
         "Programmering er en daglig disciplin for mig, ikke en hobby. Jeg arbejder i Python, PowerShell "
         "og SQL, bruger SQL og datamodeller i det daglige arbejde med data og rapporter, og bygger "
         "driftsrapporter i Power BI, så et tal kan læses af en procesejer uden en mellemmand. I min "
         "nuværende stilling bygger jeg løsninger med AI, både LLM-API'er og agenter, der er sat i drift "
         "og brugt af andre. Netop det gør, at jeg kan fejlfinde i en automatiseringskæde som en kæde af "
         "led og ikke som en black box: hvor stoppede den, hvad stod der i logs, og hvad var ændret "
         "siden sidst. En RPA-platform og de robotter, der kører på den, er nyt for mig, men logikken i "
         "at finde årsagen er den samme, som jeg har brugt i årevis.")

    para(doc,
         "TDC Brands beskriver en hands-on rolle med vægt på drift og vedvarende forbedringer frem for "
         "nye features og AI-udvikling, og det er den beskrivelse, jeg genkender fra mit eget arbejde. "
         "Jeg vil gerne have et "
         "område, hvor kvaliteten måles på, hvor lidt der sker, når ingen kigger, og hvor "
         "dokumentationen er det, der gør den næste vagt rolig. Ejerskab er for mig et spørgsmål om at "
         "blive, til sagen er lukket, også når svaret ligger hos et andet team.")

    h1(doc, "Profil")

    para(doc,
         "Drifts- og projektleder med femten års ansvar for forretningskritisk produktion og "
         "applikationssupport: 24/7 drift, "
         "overvågning, hændelseshåndtering, akut fejlfinding og vedligeholdelse i miljøer, hvor "
         "tilgængelighed var selve leverancen. Vant til at arbejde både reaktivt og forebyggende, og til "
         "at omsætte tilbagevendende driftsproblemer til varige forbedringer og opdateret dokumentation.")

    para(doc,
         "Teknisk bredde fra el, automation og SCADA til applikationer, databaser og integrationer, "
         "suppleret med egen programmering i Python, PowerShell og SQL samt rapportering i Power BI og "
         "Microsoft 365. Har bygget og idriftsat løsninger med API'er, JSON og XML mod kunders "
         "eksisterende systemer, og har prøvet at skulle stå ved dem bagefter.")

    para(doc,
         "Kommunikerer klart med både forretningsmæssige og tekniske interessenter, dansk og engelsk på "
         "professionelt niveau, og har prøvet at forklare det samme til en direktør, en tekniker og en "
         "leverandør uden at ændre indholdet, kun længden.")

    h1(doc, "Sådan læser jeg rollen")

    para(doc,
         "Opslaget beskriver en rolle, hvor man skal sikre stabil drift af forretningskritiske "
         "automatiseringer, vedligeholde eksisterende løsninger og omsætte tilbagevendende "
         "driftsproblemer til varige forbedringer. Det er præcis den del af driftsarbejdet, jeg har "
         "haft ansvaret for i femten år, blot med anlæg, styringer og applikationer i stedet for "
         "robotter.")

    para(doc,
         "Jeg er teknisk nysgerrig og komfortabel med fejlsøgning på tværs af robotter, applikationer, "
         "data og virtuelle miljøer, og jeg arbejder både reaktivt og forebyggende for at sikre stabile "
         "løsninger. Kan en sag ikke lukkes alene, tager ejerskab og driver problemer frem til "
         "en løsning, også når flere teams er involveret. Jeg kommunikerer klart med både "
         "forretningsmæssige og tekniske interessenter, fordi den ene part ofte hører en anden "
         "forklaring end den, der blev givet.")

    para(doc,
         "Teknisk forståelse, struktur og ansvarsfølelse vægtes højere end erfaring som "
         "seniorudvikler, og det er en af grundene til, at jeg søger. Praktisk erfaring, teknisk "
         "nysgerrighed og god driftsmæssig dømmekraft vægter højt i opslaget, og det er den slags "
         "vægtning, hvor et driftsansvar fra et kritisk anlæg tæller med. Jeg har ikke tænkt mig at "
         "sælge mig ind som udvikler; jeg vil gerne ansættes på det, jeg faktisk er god til, nemlig at "
         "holde noget kørende og vide, hvorfor det holdt.")

    para(doc,
         "Et stærkt fagligt og socialt miljø med plads til ansvar og udvikling er det, jeg selv prøver "
         "at skabe for dem, jeg leder. Varierede opgaver med synlig effekt på tværs af organisationen "
         "er, hvad 250 processer i drift lyder som fra den anden side af bordet. Tæt samarbejde med "
         "erfarne automatiseringsspecialister i Finans er den slags kolleger, jeg lærer hurtigst af. En "
         "fair og inkluderende rekrutteringsproces er ikke til at se uden på et CV, men jeg søger uden "
         "foto, og jeg kan fremlægge ren straffeattest.")

    h1(doc, "Drift og hændelser")

    bullet(doc,
           "24/7 drift af kritisk infrastruktur med SCADA og SRO: overvågning af pumper, ventiler, "
           "højspænding og ventilation, hvor en afvigelse skulle ses, før den blev en stopklods.")
    bullet(doc,
           "Hændelser håndteret på tværs af processer, applikationer og infrastruktur, med adskillelse "
           "mellem den akutte løsning og den varige rettelse, så samme fejl ikke kom igen under et nyt "
           "sagsnummer.")
    bullet(doc,
           "Akut fejlfinding under tidspres, også når flere teams var involveret og årsagen sad mellem "
           "dem: el, automation, ventilation, leverandør eller applikation.")
    bullet(doc,
           "Prioritering efter forretningspåvirkning, risiko og deadline, med den vurdering skrevet ned, "
           "så prioriteringen kunne forsvares bagefter.")
    bullet(doc,
           "Vedligeholdelse, patching og opgraderinger planlagt og udført forebyggende: intervaller, "
           "udskiftninger og eftersyn fulgt i et system, ikke i en hukommelse.")
    bullet(doc,
           "Ændringer og adgang styret med godkendelse og log, servicekonti og rettigheder gennemgået, "
           "og opgraderinger koordineret med dem, der blev ramt af dem.")
    bullet(doc,
           "Infrastrukturændringer koordineret på tværs af leverandører og interne teams, med "
           "vedligeholdelsesvindue, tilbagerulning og en navngivet ansvarlig.")
    bullet(doc,
           "Ændringer, hændelser og sager holdt i en backlog med ejer og status, så en procesejer "
           "kunne se, hvor en sag stod, uden at spørge.")
    bullet(doc,
           "Datacenter og serverrum med UPS, køling, nødstrøm og overvågning, hvor drift handlede om at "
           "holde temperaturen og strømmen inden for rammerne.")
    bullet(doc,
           "Driften dokumenteret, så den kunne overtages: procedurer, escalation og historik skrevet af "
           "dem, der brugte dem.")

    h1(doc, "Fejlsøgning, data og værktøjer")

    bullet(doc,
           "Loganalyse og årsagsfindings som fast metode: hvad ændrede sig, hvornår, og hvem var den "
           "første, der mærkede det.")
    bullet(doc,
           "SQL og relationsdatabaser brugt dagligt til at trække, sammenligne og kontrollere data, "
           "herunder datamodeller bag rapporter og løsninger.")
    bullet(doc,
           "Python og PowerShell som arbejdsredskaber til dataudtræk, kontroltjek, mails og opgaver, der "
           "ellers blev kørt i hånden.")
    bullet(doc,
           "Power BI og Excel med Power Query til driftsrapportering, KPI og ledelsesoversigter, hvor "
           "tallene kunne spores tilbage til kilden.")
    bullet(doc,
           "API'er, JSON og XML brugt i integrationer mod kunders og leverandørers systemer, med "
           "fejlhåndtering og logning som en del af leverancen.")
    bullet(doc,
           "Microsoft 365 brugt som arbejdsflade: dokumentation, deling og opfølgning, med versions- og "
           "rettighedsdisciplin.")
    bullet(doc,
           "VBA og scripting hvor en regnearksopgave skulle automatiseres, fordi den kørte hver uge og "
           "ikke behøvede at gøre det i hånden.")
    bullet(doc,
           "Virtuelle miljøer og applikationsdrift kender jeg fra drifts- og projektarbejde, ikke som "
           "platformsadministrator, og det er et område jeg vil lære hurtigt og grundigt.")

    h1(doc, "Automatisering og AI")

    bullet(doc,
           "Automatiseringsløsninger bygget og sat i drift med AI: LLM-API'er og agenter, der i dag "
           "bruges af kolleger og kunder til opgaver, der før tog timer.")
    bullet(doc,
           "Fra proceskortlægning til produktionssat løsning, med måling på om løsningen blev brugt i "
           "hverdagen og ikke bare på, at den virkede ved overlevering.")
    bullet(doc,
           "Repetitive opgaver flyttet fra manuel håndtering til planlagte kørsler: rapportering, "
           "dataindsamling og rutinekontroller, med dokumenteret produktivitetsløft.")
    bullet(doc,
           "AI som programmeringsværktøj i det daglige, med kritisk gennemgang af det genererede, fordi "
           "en løsning, ingen forstår, er en driftsrisiko.")
    bullet(doc,
           "Interesse for automatisering og robotter som fagområde, og lyst til at lære Blue Prism fra "
           "driftssiden frem for at læse mig til det.")
    bullet(doc,
           "Teknisk nysgerrighed som arbejdsform: når noget fejler, vil jeg gerne helt ned til årsagen, "
           "også når det er hurtigere at genstarte.")

    h1(doc, "Dokumentation, rapportering og koordinering")

    bullet(doc,
           "Gennemsigtighed i driften gennem skriftlig opfølgning: hvad der skete, hvad der blev gjort, "
           "og hvad der er tilbage, i et format en procesejer kan læse.")
    bullet(doc,
           "Procesejere og SME'er holdt informeret og involveret, med beslutninger skrevet ned og "
           "opgaver fulgt helt til dørs, også når Group Finance og IT skulle trække i samme retning.")
    bullet(doc,
           "Bindeled mellem forretning og teknik: krav oversat til noget, en udvikler kan bygge, og "
           "begrænsninger forklaret i noget, en forretning kan beslutte ud fra.")
    bullet(doc,
           "Leverandører og serviceaftaler fulgt op på SLA, med eskalation når en aftale ikke blev holdt, og "
           "med teknisk serviceleverance som det, kunden faktisk vurderede os på.")
    bullet(doc,
           "Dokumentation skrevet, mens arbejdet skete, så overlevering og revision ikke blev et projekt "
           "i sig selv.")
    bullet(doc,
           "Erfaring fra regulerede miljøer, hvor dokumentation og sporbarhed var en betingelse for at "
           "levere, og hvor en afvigelse skulle rejses med det samme.")
    bullet(doc,
           "Forbedringskandidater samlet på en liste med værdi, indsats og ejer, og listen omprioriteret "
           "frem for forlænget.")

    h1(doc, "Udvalgte resultater")

    bullet(doc,
           "Drift af kritisk infrastruktur døgnet rundt med procedurer og escalation, der holdt anlægget "
           "kørende, mens det blev ombygget.")
    bullet(doc,
           "37 samtidige anlægsprojekter i reguleret pharma med nul kritiske fund ved "
           "myndighedsinspektion, fordi afvigelser blev rejst undervejs.")
    bullet(doc,
           "Driftsrapporter og KPI-oversigter bygget i Power BI og Python, så ledelsen kunne læse "
           "status uden at vente på en rapport.")
    bullet(doc,
           "Egen servicevirksomhed drevet med fuldt P&L-ansvar, hvor responstider og kvalitet blev målt "
           "månedligt med samme vægt som indtjeningen.")
    bullet(doc,
           "Digitale løsninger taget i brug uden for afdelingen, med adoption målt i stedet for antaget.")
    bullet(doc,
           "Elektrikere og lærlinge uddannet og givet ansvar, hvor dem, der blev, endte med at bære "
           "vagtordningen.")

    page_break(doc)

    h1(doc, "Erfaring")

    para(doc, "Data Power Consultant ApS · København · CTO for AI-afdelingen og ansvarlig for "
              "el- og ventilationsteknik (LV/MV/HV)",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 til nu · fuldt P&L-ansvar, 4-10 specialister", space_after=3, keep_with_next=True)
    bullet(doc,
           "Løsninger bygget og idriftsat med AI, LLM-API'er og agenter, med datamodel, integrationer og "
           "drift som en del af leverancen.")
    bullet(doc,
           "Dataudtræk, kontroller og rapporter bygget i SQL, Python og PowerShell, og delt med dem, der "
           "skulle bruge dem.")
    bullet(doc,
           "Specialister prioriteret på tværs af to parallelle organisationer, med én plan og ét sæt mål.")
    bullet(doc,
           "Kundedialog, tilbud og leveranceansvar over for offentlige og private kunder.")

    para(doc, "ELOHVAC ApS · København · Ejer og teknisk direktør, elautoriseret maskinmester "
              "(LV/MV/HV)",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "Maj 2023 til november 2026 · fuldt P&L-ansvar, 5 elektrikere og 3 lærlinge",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Teknikere, lærlinge, underleverandører og leverandører koordineret mod samme tidsplan, med "
           "kvalitet og sikkerhed i samme gennemgang.")
    bullet(doc,
           "Responstider, tilgængelighed og kvalitetsforpligtelser fulgt op over for kunder, med "
           "eskalationsvejen defineret på forhånd.")
    bullet(doc,
           "Rekruttering, oplæring og udvikling af elektrikere og lærlinge, inklusive dem der blev i år "
           "frem for måneder.")

    para(doc, "Novo Nordisk A/S · Kalundborg og Bagsværd · Senior idriftsættelsesingeniør og "
              "projektleder, elsystem",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "November 2022 til juli 2024 · 37 samtidige CAPEX-projekter, 2-10 mio. kr. hver",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Projekter med produktion, kvalitet, leverandører og myndigheder omkring sig, i et miljø hvor "
           "dokumentation og sporbarhed var betingelsen for at levere.")
    bullet(doc,
           "Interessenter med modstridende prioriteter håndteret, med prioriteringen dokumenteret og "
           "accepteret inden udførelse.")
    bullet(doc,
           "Aflevering uden kritiske fund ved inspektion, fordi afvigelser blev rejst undervejs.")

    para(doc, "Ventek-Air A/S · København · Projektleder, ventilation", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "Januar 2022 til november 2022 · 14 personer, 11 projekter", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Fjorten teknikere og montører ledet på tværs af elleve projekter, med én ressourceoversigt "
           "og én ugentlig gennemgang.")
    bullet(doc,
           "Ændringssager og kundemøder håndteret i grænsefladen mellem salg, teknik og montage.")

    para(doc, "Biofos A/S (Lynetten) · København · Drifts- og vedligeholdelsesleder, "
              "værkstedstekniker",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "2017 til 2022 · 24/7 kritisk infrastruktur, SCADA og højspænding", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Kritisk el- og mekanisk drift døgnet rundt: pumper, HVAC, højspændingstavler og SCADA, med "
           "oppetid, forebyggende vedligehold og akut fejlfinding.")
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

    h1(doc, "Sprog og øvrigt")

    para(doc, "Dansk og engelsk på professionelt niveau, persisk som modersmål. Kørekort og bil til "
              "rådighed. Fast bopæl i Danmark siden 2010 med permanent opholdstilladelse. Kan fremlægge "
              "ren straffeattest.", space_after=3)


def main():
    doc = Document()
    configure(doc)
    cv(doc)
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
