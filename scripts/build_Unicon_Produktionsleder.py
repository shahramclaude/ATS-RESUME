#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Unicon_Produktionsleder.py
Unicon A/S, Produktionsleder Sjaelland: Holbaek, Slagelse,
Naestved og Nykoebing Falster. Dansk brev plus CV, one DOCX.
Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #555):
  register : Hoej puls, faste rammer
  aabning  : J (citatet fra opslaget: beton kan ikke laegges paa lager)
  struktur : Menneskerne, dagen, leverancen

User confirmations 28.12.2026 (ask_user): no concrete production
claim; workshop production leadership (ARJ), construction/civil
and installation operations and regulated process environments
written direct general as adjacent ground; concrete technology
built with the specialists and fellow Produktionsledere in the
role (boundary profil:286 stands). Rotating presence at the four
factories direct as work form, Maloev base, driving between
factories (licence B documented), fixed rhythm per factory agreed
with the Produktionschef. The posting states the role does not
dispatch trucks or plan daily production: written as frameworks,
not dispatching. Daily dialogue, trivsel, early absence follow-up,
development and recruitment interviews direct general as
documented; formal absence/personnel cases with HR specialists.
Fresh Danish letter + CV addressed to Jacob Christensen.
Educations in CV only.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Unicon_Produktionsleder.docx")

NAME = "Shahram Ajloo"
CONTACT = "+45 93 99 95 14 | ajlooshahram@gmail.com | M\u00e5l\u00f8v, Denmark | linkedin.com/in/shahramajloo"
CONTACT_CV = "M\u00e5l\u00f8v, Denmark \u00b7 ajlooshahram@gmail.com \u00b7 +45 93 99 95 14 \u00b7 linkedin.com/in/shahramajloo"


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
                h.element.get_or_add_rPr().remove(el)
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

    para(doc, "28. december 2026", space_after=8)
    for line in ("Produktionsleder Sjælland",
                 "Unicon A/S, Holbæk, Slagelse, Næstved og Nykøbing Falster",
                 "Ansøgning til stillingen som Produktionsleder"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære Jacob Christensen,", space_after=8)

    para(doc,
         "Beton kan ikke lægges på lager og leveres i morgen. "
         "Den sætning afgør, hvordan en dag på fabrikkerne i "
         "Holbæk, Slagelse, Næstved og Nykøbing Falster skal "
         "ledes. Planen holder sjældent hele formiddagen, når "
         "vejret vender, trafikken binder, og en byggeplads "
         "ændrer rækkefølge. Jeg skal ikke disponere bilerne "
         "eller planlægge dagens produktion. Mit ansvar er "
         "rammerne omkring arbejdet, så medarbejderne i "
         "produktion og distribution kan træffe de hurtige "
         "beslutninger rigtigt, også når dagen flytter sig.")

    h1(doc, "Menneskerne: synlig ledelse på fire fabrikker")

    para(doc,
         "Fire fabrikker kan ikke ledes fra ét kontor. Jeg "
         "kører mellem Holbæk, Slagelse, Næstved og Nykøbing "
         "Falster med en fast rytme pr. fabrik, aftalt med "
         "Produktionschefen for Sjælland, og base i Måløv. På "
         "hver fabrik begynder dagen hos holdet: hvad kører, "
         "hvor trykker det, og hvilken aftale venter på en "
         "beslutning. Faste 1:1 samtaler, kompetencematrixer og "
         "udviklingsplaner gør medarbejderudvikling til noget "
         "konkret i hverdagen. Situationsbestemt ledelse giver "
         "retning dér, opgaven kræver det, og frihed dér, den "
         "enkelte kan bære den.")
    para(doc,
         "Trivsel ses i den daglige ledelsesdialog, før den ses "
         "i en statistik. Sygefravær følges tidligt og ordentligt "
         "i dialogen med medarbejderen, og formelle sager køres "
         "med HR-specialisterne, som Unicon stiller til "
         "rådighed. Trivselsinitiativer har jeg designet og "
         "drevet selv, og rekrutteringssamtaler har jeg "
         "gennemført som leder. Rekruttering lykkes bedst, når "
         "den kommende kollega møder holdet og hverdagen, ikke "
         "kun ledelsen.")

    h1(doc, "Dagen: høj puls, faste rammer")

    para(doc,
         "Morgenen samler produktion, distribution, planlægning "
         "og kundeservice om ét billede: dagens ordrer, "
         "kapacitet på fabrikkerne og de leverancer, der er "
         "udsatte. Beslutningerne undervejs træffes hurtigt, men "
         "inden for aftalte tærskler, så chauffører og kunder "
         "får samme besked fra alle fire fabrikker. Jeg har "
         "ledet drift med akutte udkald og daglige tavlemøder, "
         "hvor flaskehalsen blev flyttet samme dag i stedet for "
         "forklaret ugen efter. Det giver en stabil drift på fabrikken.")
    para(doc,
         "Sikkerhed er førsteprioritet, og den bliver til "
         "hverdag i sikkerhedsrunderinger på fabrikkerne, APV og "
         "LOTO i rutinen og nærved-rapportering, der bliver fulgt. "
         "Økonomi i den daglige drift følges månedligt på "
         "budget, vedligeholdelse prioriteres på tilstand og "
         "levetid, og mindre investeringer samles i korte "
         "beslutningsgrundlag med Produktionschefen og "
         "økonomispecialisterne. Fuldt P&L-ansvar har jeg haft i "
         "drift, og tallene blev holdt i samme rytme som driften.")

    h1(doc, "Leverancen: den rette beton på det rette tidspunkt")

    para(doc,
         "Leveringssikkerhed måles på kundenes byggepladser, "
         "ikke på fabrikkens kaj. Derfor følges leveringstid, "
         "kvalitet og kundeoplevelser på en fælles tavle, og "
         "afvigelser lukkes med kundeservice og planlægning, før "
         "de bliver til en ny fejl i morgen. Betonteknologien "
         "ligger hos specialisterne. Min baggrund er produktion "
         "på maskinværksted, bygge- og anlægsdrift og regulerede "
         "procesmiljøer, og den faglige kerne på fabrikkerne "
         "bygges med holdene og de øvrige Produktionsledere i "
         "rollen.")
    para(doc,
         "Samarbejdet mellem de fire Produktionsledere i "
         "Sjælland gør kapacitet og kunder til et fælles "
         "billede, ikke fire lokale. Forbedringer og nye "
         "initiativer implementeres med Standard Work, PDCA og "
         "træning på selve fabrikken, så de overlever den travle "
         "uge. Første måned går med holdene på de fire "
         "fabrikker, anden måned med driftsøkonomi, "
         "vedligeholdelse og afvigelseslisten, og ved dag 90 "
         "ligger gennemgangen af leveringssikkerhed, trivsel og "
         "arbejdsmiljø på bordet sammen med Produktionschefen. "
         "En samtale hos jer passer mig, når det passer jer.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)

def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Produktionsleder med personaleledelse af teams på 12 "
         "til 25 medarbejdere og mere end tyve års erfaring med "
         "drift, vedligeholdelse og projekter i produktions-, "
         "bygge- og procesmiljøer. Daglig ledelsesdialog, trivsel "
         "og medarbejderudvikling som fast rytme med "
         "HR-samarbejde. Driftsøkonomi fulgt månedligt med fuldt "
         "P&L-ansvar, vedligeholdelse prioriteret på tilstand og "
         "levetid. Leveringssikkerhed og kvalitet fulgt på KPI "
         "og tavler. Betonproduktion åben: den faglige kerne "
         "bygges med betonteknologer og Produktionsledere i "
         "rollen. Base i Måløv med rotation på fabrikkerne i "
         "Holbæk, Slagelse, Næstved og Nykøbing Falster.")
    h1(doc, "Fokusområder")

    bullet(doc,
           "Leder medarbejderne i produktion og distribution med "
           "fast 1:1, daglig ledelsesdialog og kompetencematrixer, "
           "med synlig tilstedeværelse på fabrikkerne i Holbæk, "
           "Slagelse, Næstved og Nykøbing Falster efter aftalt "
           "rotation fra base i Måløv.")
    bullet(doc,
           "Følger trivsel og sygefravær tidligt i dialogen med "
           "medarbejderne, rekruttering med samtaler og holdmøde, "
           "udviklingsplaner som ramme og formelle sager kørt "
           "med HR-specialisterne.")
    bullet(doc,
           "Skaber rammerne for dagen med fælles morgenbillede "
           "mellem produktion, distribution, planlægning og "
           "kundeservice, aftalte beslutningstærskler og hurtige "
           "beslutninger på fabrikkerne, uden selv at disponere "
           "bilerne.")
    bullet(doc,
           "Holder styr på økonomi i den daglige drift med "
           "månedlig opfølgning, vedligeholdelse prioriteret på "
           "tilstand og levetid og mindre investeringer som korte "
           "beslutningsgrundlag med Produktionschefen.")
    bullet(doc,
           "Følger leveringssikkerhed, kvalitet og "
           "kundeoplevelser på tavler og KPIer, lukker afvigelser "
           "med kundeservice, og implementerer forbedringer og "
           "nye initiativer med Standard Work, PDCA og træning.")
    h1(doc, "Erfaring")

    para(doc, "Data Power Consultant ApS \u00b7 K\u00f8benhavn \u00b7 CTO for AI-afdelingen og autoriseret maskinmester, ansvarlig for elteknik og ventilation",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 til nu \u00b7 fuldt P&L-ansvar \u00b7 f\u00f8rte elaktiviteterne videre fra ELOHVAC fra november 2026",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Ledte en AI-afdeling p\u00e5 4 til 10 personer i matrix over to parallelle organisationer med \u00e9n f\u00e6lles plan og skriftlige prioriteringer.")
    bullet(doc,
           "Kundeimplementeringer k\u00f8rte fra krav og arkitektur til idrifts\u00e6ttelse, dokumentation og overdragelse til kundedrift med modtagersiden involveret fra start.")
    bullet(doc,
           "LLM-API'er og AI-agenter gik fra proceskortl\u00e6gning til produktionsbrug med opf\u00f8lgning p\u00e5 nyttev\u00e6rdien i hverdagen.")
    bullet(doc,
           "Elteknik og ventilation forts\u00e6tter i Data Power med fem elektrikere, tre l\u00e6rlinge, tilbud, opm\u00e5ling og kvalitetsdokumentation.")

    para(doc, "ELOHVAC ApS \u00b7 K\u00f8benhavn \u00b7 Indehaver, teknisk direkt\u00f8r og autoriseret maskinmester (LV/MV/HV)",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "maj 2023 til november 2026 (virksomhed lukket) \u00b7 fuldt P&L-ansvar",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "El-, ventilations- og klimainstallationer til erhvervskunder, fra akutte udkald til overdragede anl\u00e6g.")
    bullet(doc,
           "Tilbud, beregning, planl\u00e6gning, materialer og underentrepren\u00f8rer l\u00e5 under \u00e9n plan med kvalitetskontrol og overdragelsesdokumentation til sidst.")
    bullet(doc,
           "Fem elektrikere og tre l\u00e6rlinge blev ledet gennem daglig planl\u00e6gning, 1:1-samtaler, performancereviews, struktureret opl\u00e6ring og sikkerhedsopf\u00f8lgning p\u00e5 skiftende pladser.")
    bullet(doc,
           "Tilbudsberegning, tidsplaner, kvalitetstjeklister og KPI-dashboards k\u00f8rte med AI-underst\u00f8ttelse og l\u00f8ftede produktiviteten med over 40 %.")

    para(doc, "Novo Nordisk A/S \u00b7 Kalundborg og Bagsv\u00e6rd \u00b7 Senior Commissioning Engineer og Project Manager, Electrical Systems",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "november 2022 til juli 2024 \u00b7 37 samtidige CAPEX-projekter, DKK 2-10 mio. hver",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "CIP/SIP-anl\u00e6g, tanke, procesr\u00f8r og instrumentering blev idriftsat og testet i GMP-milj\u00f8 med FAT/SAT inde i IQ/OQ/PQ-kvalificering.")
    bullet(doc,
           "37 projekter blev fulgt p\u00e5 fremdrift, \u00f8konomi, risici og ressourcer p\u00e5 tv\u00e6rs af engineering, indk\u00f8b og anl\u00e6g.")
    bullet(doc,
           "Nul kritiske afvigelser ved overdragelse, fordi dokumentation blev skrevet, mens arbejdet foregik.")
    bullet(doc,
           "Tv\u00e6rfaglig ledelse af 25 specialister holdt afh\u00e6ngigheder mellem projekter i \u00e9n plan.")
    bullet(doc,
           "Tavler og styresystemer l\u00e5 i omfanget sammen med UPS, n\u00f8dbelysning, ABA/ABV og PDS. Gentagne fejl blev arbejdet med A3, 5 Whys og Ishikawa.")
    bullet(doc,
           "Energiomkostninger faldt 40 % gennem et PDCA-program, m\u00e5lt mod den tidligere baseline.")
    bullet(doc,
           "SAP d\u00e6kkede \u00f8konomi, aktiver og omkostninger med m\u00e5nedlig rapportering til ledelse og klientorganisation.")

    para(doc, "Ventek-Air \u00b7 K\u00f8benhavn \u00b7 Projekt- og v\u00e6rkstedsmanager",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "januar 2022 til november 2022 \u00b7 ventilationsanl\u00e6g \u00b7 team p\u00e5 14",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "11 samtidige anl\u00e6gsprojekter fra specifikation til formel overdragelse, ledet i dagligt arbejde med et team p\u00e5 14.")
    bullet(doc,
           "Tilbud, underentrepren\u00f8rer, aftalegrundlag og sikkerhedsdokumentation delte \u00e9n ugerytme med daglige tavlem\u00f8der.")
    bullet(doc,
           "Standardiserede rutiner og daglige tavlem\u00f8der gav et markant l\u00f8ft i leveringskapaciteten, hvor flaskehalsene havde ligget.")

    para(doc, "Biofos (Lynetten) \u00b7 K\u00f8benhavn \u00b7 Drifts- og vedligeholdelsesleder / v\u00e6rkstedstekniker",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "august 2017 til januar 2022 \u00b7 24/7-drift",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Kritisk elektrisk og mekanisk drift hele d\u00f8gnet: pumper, HVAC, h\u00f8jsp\u00e6ndingstavler og SCADA, herunder praktisk kedel- og damparbejde.")
    bullet(doc,
           "Forebyggende vedligehold p\u00e5 vedligeholdelsesplaner, akut fejlfinding og reservedelsflow holdt anl\u00e6gget klar til n\u00e6ste skift.")
    bullet(doc,
           "5S, Standard Work og PDCA p\u00e5 v\u00e6rksted og lager. Skiftdisciplin d\u00e6kkede LOTO, risikovurdering, arbejdspladsvurderinger og n\u00e6rved-h\u00e6ndelsesrapportering.")

    para(doc, "ARJ Engineering \u00b7 Teheran \u00b7 Elektromekanisk ingeni\u00f8r og produktionsteamsleder",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "december 2003 til marts 2010 \u00b7 maskinv\u00e6rkstedsteam p\u00e5 12",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Produktionsledelse af teknikere, mont\u00f8rer og ingeni\u00f8rer med skifteplanl\u00e6gning, materialer og m\u00e5lopf\u00f8lgning.")
    bullet(doc,
           "Fejldiagnosticering og reparation p\u00e5 industrielle elektriske og mekaniske anl\u00e6g. Produktportef\u00f8ljearbejde d\u00e6kkede motorer, pumper og nedd\u00e6nkbare pumper over produktets livscyklus.")

    h1(doc, "Uddannelse og certificeringer")

    para(doc, "B.Tech (EQF6), Technology Management og Mechanical Engineering, Copenhagen School of Marine Engineering og Technology Management, 2017-2022, GPA 7,6/12",
         space_after=3)
    para(doc, "Elektromekanisk ingeni\u00f8r (EQF6), Electrical og Mechanical Plant Design, Tehran Technical University, 1999-2003",
         space_after=3)
    para(doc, "Dansk el-autorisation (LV/MV/HV) som autoriseret maskinmester, Sikkerhedsstyrelsen, maj 2023",
         space_after=3)
    para(doc, "PRINCE2 Certified Project Leader, AXELOS/PeopleCert",
         space_after=3)
    para(doc, "K\u00f8leteknik og klimaanl\u00e6g (AMU), Mercantec, 2021",
         space_after=3)
    para(doc, "HF, matematik og fysik, VUC, 2012-2017",
         space_after=3)
    para(doc, "STCW-certifikater (A-III/1, VI/5, VI/6, VI/6-1, V/1-1, V/1-2), Danish Maritime Authority, 2021-2023",
         space_after=3)



    h1(doc, "Kompetencer og systemer")

    para(doc,
         "Ledelse: personaleledelse af teams på 12 til 25 "
         "medarbejdere, elektrikere og lærlinge, faglig ledelse "
         "af 25 specialister i matrix. Daglig ledelsesdialog, "
         "1:1 samtaler, MUS/GRUS, kompetencematrixer, coaching og "
         "situationsbestemt ledelse (SLII) som fast rytme. "
         "Trivsels- og kulturinitiativer designet og drevet "
         "selv, tæt samarbejde med HR/People inklusive "
         "rekruttering, APV, sager og udvikling. Resultater "
         "gennem mennesker som arbejdsform, med tillid skabt "
         "gennem handling i hverdagen.")
    para(doc,
         "Drift og økonomi: daglig drift i produktion, "
         "distribution og lager med planlægning, "
         "kapacitetsmodeller i Excel/Python og KPI-dashboards. "
         "Fuldt P&L-ansvar i drift med økonomiske aftaler "
         "indgået inden for aftalt budget. Vedligeholdelsesplaner "
         "og servicekontrakter opbygget og ejet, vedligeholdelse "
         "og investeringer prioriteret på tilstand og levetid med "
         "MTBF/MTTR/OEE i CMMS. Systemer: SAP, IBM Maximo, "
         "CMMS, Dalux FM, MS Project, Excel/Power Query, Power BI.")
    para(doc,
         "Kvalitet, sikkerhed og forbedring: afvigelser og CAPA "
         "som daglig praksis i reguleret miljø med nul kritiske "
         "afvigelser ved overdragelse, reklamationer ført til "
         "lukning. Arbejdsmiljø med APV, LOTO, "
         "sikkerhedsrunderinger og nærved-rapportering. Lean "
         "anvendt i praksis med 5S, Standard Work, PDCA, A3, "
         "5 Whys og Ishikawa. Arbejdet under både GMP og GDP "
         "inklusive distribution. Dansk og engelsk professionelt. "
         "Base i Måløv med rotation på fabrikkerne.")




def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Produktionsleder Sjaelland, Unicon: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
