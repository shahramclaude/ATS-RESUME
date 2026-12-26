#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_WSP_SeniorProjektlederProjektering.py
WSP Danmark — Senior Projektleder, Projektering, Taastrup. Dansk dokument, brev plus CV, 4 sider.

Stilvalg (style_guard 3/3 mod #509):
  register : Ydelseslinjen (ydelsesplanen er ikke et bilag, den er den kontrakt der afgør hvornår projekteringen er færdig)
  åbning   : AS (ydelsen: hvad er aftalt, hvornår er det færdigt, og hvem ejer grænsefladen)
  struktur : Ydelsen, grænsefladerne, økonomien
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_WSP_SeniorProjektlederProjektering.docx")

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
    for line in ("WSP Danmark", "Byggeri, Taastrup"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære rekrutterende team,", space_after=8)

    para(doc,
         "En ydelsesplan er ikke et bilag. Den er den aftale, der afgør, hvornår projekteringen er færdig, "
         "hvem der ejer den næste grænseflade, og hvad der sker, når en myndighedsbehandling tager længere "
         "tid end aftalt. Det er også den, kunden læser, når de vil vide, hvor langt vi er. Jeg søger rollen "
         "som Senior Projektleder i projektering, fordi det er den slags projektledelse, jeg har udført: "
         "ydelser, der skal beskrives og følges, og grænseflader, der skal ejes af nogen med et navn.")

    para(doc,
         "WSP er en af verdens førende rådgivningsvirksomheder inden for ingeniørarbejde, naturvidenskab og "
         "infrastruktur, og arbejdet med den grønne omstilling og fremtidens bæredygtige løsninger er ikke et "
         "tillæg til opgaven, det er opgaven. Sektorerne er transport, infrastruktur, miljø, byggeri, energi "
         "og vand, og grøn omstilling er i dag et krav i byggeriet og ikke et ønske. Jeg kommer fra en "
         "rådgivende ingeniørvirksomhed og har projekteringserfaring, med ABR18 og de gældende "
         "ydelsesbeskrivelser som det aftalegrundlag, jeg har arbejdet efter. Det "
         "betyder ikke, at jeg har siddet i præcis jeres type sager. Det betyder, at jeg ved, hvad en "
         "ydelsesplan forpligter os til, og hvor projekteringen typisk glider.")

    para(doc,
         "Ved siden af rådgivningsarbejdet har jeg stået på den anden side af bordet som entreprenør og "
         "bygherrerådgiver i egne projekter, med økonomi, risiko, bemanding og udførelse som eget ansvar. "
         "Den kombination er det værd at have i et projektmøde: jeg ved, hvilke spørgsmål en entreprenør "
         "stiller, før han stiller dem, og jeg ved, hvornår et svar fra rådgiveren er præcist nok til, at "
         "arbejdet kan fortsætte. Jeg har arbejdet i totalentreprise, hovedentreprise og fagentreprise, og jeg "
         "har siddet i styregrupper, hvor interessenterne havde hver sin dagsorden. Jeg har også prøvet at "
         "skulle levere dokumentation, der kunne godkendes uden at blive sendt retur.")

    h1(doc, "Ydelsen")

    para(doc,
         "Kravene til planlægning, dokumentation og udførelse bliver ikke opfyldt af sig selv, når først "
         "tegnestuen er i gang. De bliver opfyldt, fordi nogen har skrevet ned, hvad der skal leveres, "
         "hvornår, og i hvilken rækkefølge fagene skal bruge det.")

    bullet(doc,
           "Tids- og ydelsesplaner, der bliver opdateret, fordi de bruges: en plan pr. fagdisciplin, en "
           "samlet plan for projekteringen og en tydelig markering af, hvad der er afhængigt af hvad.")
    bullet(doc,
           "Bemanding og ressourcestyring planlagt efter opgavens faser og ikke efter hvem der er ledig i "
           "morgen, med navn på den enkelte ydelse og et ressourceoverblik, som projekteringslederen kan "
           "forsvare.")
    bullet(doc,
           "Dokumentation og kvalitetssikring som en del af leverancen: krav, valg og forudsætninger skrevet "
           "ned undervejs, så mangelgennemgang og 1-års gennemgang ikke bliver en overraskelse.")
    bullet(doc,
           "Bæredygtighed indregnet tidligt, fordi materialevalg, energiramme og genbrug besluttes i "
           "projekteringen og ikke i udførelsen, hvor det er dyrt at ændre.")

    h1(doc, "Grænsefladerne")

    para(doc,
         "Projektering består af grænseflader. Mellem fagene, mellem rådgivere og entreprenører, mellem "
         "projektet og myndigheden, og mellem det der er tegnet, og det der kan bygges. Jeg har ledet den "
         "slags proces på projekter med mange parter, både som projekteringsleder og som den der skulle "
         "levere til en anden rådgivers plan.")

    bullet(doc,
           "Tværfaglig koordinering med en fast kadence: hvem leverer hvad til hvem, hvornår, og hvad der "
           "sker, når en leverance rykker.")
    bullet(doc,
           "IKT-ledelse og modelkoordinering som styreværktøj, ikke som et krav fra en udbudstekst: "
           "grænseflader navngivet i modellen, konflikter løst før de når byggepladsen.")
    bullet(doc,
           "Rådgivning og sparring med øvrige rådgivere og entreprenører, hvor uenighed bliver taget som et "
           "fagligt spørgsmål og ikke som en stillingskrig.")
    bullet(doc,
           "Myndigheder og brugere inddraget i den rækkefølge, der giver mening, med mødenoter og "
           "beslutningslog, så et ja kan dokumenteres bagefter.")

    h1(doc, "Økonomien")

    para(doc,
         "Kundemøder om økonomisk og teknisk fremdrift er ikke en rapport om fortiden. De er det sted, hvor "
         "kunden beslutter, om næste fase skal sættes i gang, og de skal indeholde både tallet og forklaringen.")

    bullet(doc,
           "Økonomistyring på komplekse byggeprojekter med timeforbrug, ydelsesomfang og ændringer fulgt op "
           "månedligt, så afvigelsen bliver synlig, mens den stadig kan styres.")
    bullet(doc,
           "Risikostyring med en liste, der bliver gennemgået og lukket: tekniske risici, "
           "myndighedsrisici, tidsrisici og de grænseflader, hvor to parter hver tror, at den anden ejer "
           "opgaven. En risikovurdering uden ejer er en oversigt.")
    bullet(doc,
           "Projektøkonomi og kalkulation fra egne virksomheder, hvor dækningsgraden var mit ansvar, og hvor "
           "et forkert overslag blev opdaget i regnskabet og ikke i en evaluering.")
    bullet(doc,
           "Kundemøder med dagsorden, beslutningspunkter og referat samme dag, fordi et referat, der kommer "
           "en uge senere, er en mening og ikke en aftale.")

    h1(doc, "Teamet og kulturen")

    para(doc,
         "WSP beskriver et fællesskab, hvor vi arbejder sammen og hjælper og støtter hinanden, og hvor "
         "sparring og erfaringsudveksling er en del af hverdagen. Det er den arbejdsform, jeg selv har "
         "fungeret bedst i: faglig uenighed tidligt i processen er billigere end høflig enighed sent. Jeg "
         "har ledet projekterings- og byggeteams med ingeniører, teknikere og entreprenører, og jeg har "
         "været den, der tog den svære samtale med en kollega, hvis leverance var ved at skride.")

    para(doc,
         "WSP skriver, at \"Det er vigtigt for os, at du er glad for at gå på arbejde\", og det er ikke et "
         "blødt krav i en projektorganisation. Et team, der kan sige fra over for en urimelig tidsplan, "
         "leverer bedre projektering end et team, der nikker og leverer for sent. Med plads til familie og "
         "fritid, hvor fleksibilitet er kernen i, hvordan vi arbejder, og hvor hjemmearbejde og arbejdstider "
         "kan tilpasses opgaven, bliver en verden fuld af muligheder også noget, der gælder om tirsdagen.")

    para(doc,
         "WSP kalder sine medarbejdere Visioneers, og visionære løsninger kræver et miljø, hvor man kan sige "
         "sin mening. Et miljø med en venlig og inkluderende kultur med respekt for hinanden er ikke det "
         "modsatte af tempo, det er forudsætningen for, at en yngre projekteringsleder tør sige, at "
         "tidsplanen ikke holder, i tide. Udvikling, der er både fagligt og personligt, og professionel og personlig vækst, "
         "kommer i min erfaring fra sparring med kolleger og fra at få ansvar, før man føler sig helt klar. "
         "Det er også den bedste vej til de bedste resultater for vores kunder.")

    h1(doc, "De første 90 dage")

    para(doc,
         "Dag 1 til 30: lære jeres ydelsesbeskrivelser, skabeloner og IKT-opsætning at kende, møde "
         "projektledere, projekteringsledere, IKT-ledere og byggeledere i teamet og gennemgå de sager, der "
         "kører nu. Dag 31 til 60: tage ansvar for egne sager med tids- og ydelsesplaner, der bliver "
         "opdateret fast, og med et ressourceoverblik, som projekteringsledelsen kan bruge. Dag 61 til 90: "
         "have kørt de første kundemøder med økonomisk og teknisk fremdrift, have lukket eller eskaleret de "
         "grænseflader der blokerer, og være den kollega, der bliver spurgt, når en sag skal bringes i mål.")

    para(doc,
         "Jeg kan mødes i Taastrup eller online, og jeg fortæller gerne om en konkret sag, hvor en "
         "ydelsesplan og en grænseflade var det, der afgjorde, om projektet holdt.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Projekt- og projekteringsleder fra rådgiverbranchen med dokumenteret projekteringserfaring og med "
         "ABR18 og de gældende ydelsesbeskrivelser som aftalegrundlag. Har ledet tværfaglig projektering med "
         "tids- og ydelsesplaner, bemanding, IKT-koordinering og kvalitetssikring af leverancerne.")

    para(doc,
         "Har økonomi- og risikostyring på komplekse byggeprojekter som eget ansvar, og har stået på både "
         "rådgiverens, entreprenørens og bygherrens side af bordet. Det giver et overblik, der virker i "
         "mødet med myndigheder, rådgivere, entreprenører og brugere, og naturlig gennemslagskraft og et "
         "overblik, der kommer af at have prøvet at skulle levere det, man er ved at aftale.")

    para(doc,
         "Søger Senior Projektleder, Projektering hos WSP for at tage ansvar for sager, hvor kravene til "
         "planlægning, dokumentation og udførelse skal holdes i hele projektforløbet.")

    h1(doc, "Prioriteringer og tilgang")

    bullet(doc,
           "Ydelsen beskrevet først. Hvad er aftalt, hvornår er det færdigt, og hvad er ikke omfattet, "
           "skrevet ned før arbejdet begynder.")
    bullet(doc,
           "Grænseflader med ejere. Hver grænseflade har et navn og en dato, ellers bliver den til et "
           "spørgsmål i uge 40.")
    bullet(doc,
           "Planer der bliver brugt. En tidsplan opdateres fast og læses af dem, der arbejder efter den, "
           "ellers er den dekorationsmateriale.")
    bullet(doc,
           "Bemanding planlagt på faser. Kapacitet kobles til opgavens faser og ikke til, hvem der er ledig "
           "i morgen.")
    bullet(doc,
           "Risiko som en liste, ikke som et bilag. Risici gennemgås, tildeles og lukkes, og nye kommer ind "
           "undervejs.")
    bullet(doc,
           "Økonomi fulgt månedligt. Timeforbrug, ændringer og ydelsesomfang op mod aftalen, mens "
           "afvigelsen stadig kan styres.")
    bullet(doc,
           "Kundemøder med beslutninger. Dagsorden, beslutningspunkter og referat samme dag.")
    bullet(doc,
           "Bæredygtighed tidligt i projekteringen, hvor materialer, energi og genbrug stadig kan vælges "
           "uden at projektet skal tegnes om.")
    bullet(doc,
           "Faglig sparring som metode. Uenighed taget tidligt er billigere end høflig enighed sent.")
    bullet(doc,
           "Én sandhed om fremdriften. Projekteringsleder, byggeleder og kunde ser samme status, samme "
           "dato og samme næste skridt.")
    bullet(doc,
           "Dokumentation undervejs. Krav, valg og forudsætninger skrevet ned, mens de bliver besluttet.")
    bullet(doc,
           "Sprog og mødeform. Dansk på professionelt niveau, engelsk på professionelt niveau, og referater "
           "der kan læses af en, der ikke var med.")
    bullet(doc,
           "Overlevering til udførelse. Projekteringen afsluttet med en mangelgennemgang, hvor de åbne "
           "punkter havde en ejer og en dato, så byggelederen overtog et projekt og ikke en bunke spørgsmål.")

    h1(doc, "Udvalgte leverancer")

    bullet(doc,
           "Projekteringsledelse af tværfaglige sager med ydelsesplan, bemanding og kvalitetssikring af "
           "leverancerne frem til aflevering.")
    bullet(doc,
           "ABR18 og ydelsesbeskrivelser anvendt i praksis ved aftaleindgåelse, ændringshåndtering og "
           "vurdering af, om en ydelse var omfattet eller ej.")
    bullet(doc,
           "Økonomi- og risikostyring på komplekse byggeprojekter med mange parter, herunder "
           "myndighedsbehandling og ændringer undervejs.")
    bullet(doc,
           "Egne entreprise- og anlægsprojekter ført fra kalkulation og tilbud til udførelse, aflevering og "
           "1-års gennemgang, med dækningsgrad som eget ansvar.")
    bullet(doc,
           "37 samtidige CAPEX-projekter i pharma planlagt og fulgt til aflevering med nul kritiske fund ved "
           "myndighedsinspektion.")
    bullet(doc,
           "Tværfaglige teams af ingeniører, teknikere og entreprenører ledet med én plan og ét ugentligt "
           "gennemløb.")
    bullet(doc,
           "Bæredygtighed indregnet i projekteringen: energiramme, materialevalg og genbrug vurderet, mens "
           "valget stadig var åbent, og dokumenteret så kunden kunne se begrundelsen.")

    h1(doc, "Erfaring")

    para(doc, "Data Power Consultant ApS · København · CTO, AI-afdeling, og ansvarlig for el-teknik og "
              "ventilation (LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 til nu · fuldt P&L-ansvar, 4-10 specialister", space_after=3, keep_with_next=True)
    bullet(doc,
           "Leverancer fra krav til aflevering, med acceptkriterier aftalt før opstart og dokumentation "
           "skrevet undervejs.")
    bullet(doc,
           "Prioritering mellem to parallelle organisationer med fælles specialister og én samlet plan.")
    bullet(doc,
           "Kundedialog, tilbud og leveranceansvar over for offentlige og private kunder.")

    para(doc, "ELOHVAC ApS · København · Ejer og teknisk direktør, elautoriseret maskinmester "
              "(LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "Maj 2023 til november 2026 · fuldt P&L-ansvar, 5 elektrikere og 3 lærlinge",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Bygge- og anlægssager projekteret og afleveret for offentlige og private kunder, med "
           "dimensionering, beskrivelser og udbudsmateriale udarbejdet selv.")
    bullet(doc,
           "Fagtilsyn og byggeledelse på egne sager, med kvalitet, sikkerhed, tid og økonomi fulgt op på "
           "pladsen og med AB 18 som kontraktgrundlag.")
    bullet(doc,
           "Tilbud, kalkulation og kundedialog med fuldt ansvar for dækningsgrad og levering.")

    para(doc, "Novo Nordisk A/S · Kalundborg og Bagsværd · Senior commissioning engineer og "
              "projektleder, elsystemer", bold=True, space_after=2, keep_with_next=True)
    para(doc, "November 2022 til juli 2024 · 37 samtidige CAPEX-projekter, 2-10 mio. kr. hver",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "37 samtidige projekter planlagt og fulgt til aflevering, med afhængigheder mellem "
           "entreprenører, interne specialister og produktion samlet i én plan.")
    bullet(doc,
           "Leverandørdesign og specifikationer gennemgået mod krav, med afvigelser rejst før montage i "
           "stedet for efter.")
    bullet(doc,
           "Aflevering med nul kritiske fund ved inspektion, fordi dokumentationen blev skrevet mens "
           "arbejdet skete.")

    para(doc, "Ventek-Air A/S · København · Projektleder, ventilation", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "Januar 2022 til november 2022 · 14 mand, 11 projekter", space_after=3, keep_with_next=True)
    bullet(doc,
           "Elleve projekter i parallel med én plan, ét ressourceoverblik og ét ugentligt gennemløb.")
    bullet(doc,
           "Projektændringer og forespørgsler håndteret i snitfladen mellem projektering, montage og "
           "kundens egne entreprenører.")

    para(doc, "Biofos A/S (Lynetten) · København · Drifts- og vedligeholdelsesingeniør", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "2017 til 2022 · 24/7 kritisk infrastruktur, SCADA og højspænding", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Ombygninger og udskiftninger gennemført på anlæg i fuld drift, med nedlukningsplaner og "
           "arbejdstilladelser aftalt med driften først.")
    bullet(doc,
           "Tværfagligt samarbejde med proces, el, instrumentering, entreprenører og myndigheder om "
           "optimering, afvigelser og tilsyn.")

    para(doc, "ARJ · Teheran · Produktions- og produktansvarlig", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "2003 til 2010 · 12 mand, produktportefølje og lancering", space_after=3, keep_with_next=True)
    bullet(doc,
           "Produktportefølje og lancering fra specifikation og leverandørdialog til produktionsstart og "
           "overdragelse til kunden.")
    bullet(doc,
           "Produktionsplanlægning og kvalitetsopfølgning for et team på tolv.")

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
    para(doc, "Projekteringsledelse: ydelsesplaner, tidsplaner, bemanding, tværfaglig koordinering, "
              "grænsefladestyring, IKT-koordinering og kvalitetssikring af leverancer.")
    para(doc, "Kontrakt og bygheri: ABR18 og ydelsesbeskrivelser, AB 18, ABT 18, Design & Build, "
              "totalentreprise og fagentreprise, byggeri og anlæg, ændrings- og mangelhåndtering, 1-års og "
              "5-års gennemgang.")
    para(doc, "Økonomi og risiko: projektøkonomi, kalkulation, risikostyring, risikovurdering, "
              "timeforbrug, dækningsgrad og månedlig opfølgning på komplekse byggeprojekter. KS og "
              "kvalitetssikring af egne og andres leverancer.")
    para(doc, "Proces og parter: procesledelse, koordinering af grænseflader, interessenter og styregruppe, "
              "myndighedsdialog, rådgiversparring, entreprenørdialog og brugerinddragelse.")
    para(doc, "Bæredygtighed: energiramme, materialevalg, genbrug og CO2-vurdering indregnet i "
              "projekteringen, med praktisk erfaring fra ISO 14001 og ISO 45001.")
    para(doc, "Systemer: Dalux FM, SAP, Power BI, Excel på avanceret niveau, Python til beregninger og "
              "IKT-platforme, dokumentstyring og mødereferater.")
    para(doc, "Sprog: dansk (modersmål), engelsk (professionelt niveau), persisk (modersmål).")
    para(doc, "Forhold: bosat i Måløv, dansk permanent opholdstilladelse, bosat og arbejdende i Danmark "
              "siden 2010, mobil på Sjælland og indstillet på fleksibel arbejdsform.")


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
