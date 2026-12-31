#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_AlmBrand_Afdelingschef2027.py
Alm. Brand Group, afdelingschef til Fagteam Hus og Bygning,
Operations, Roskilde (+ Soeften a couple of days a month).
Dansk brev plus CV, one DOCX.
Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #552):
  register : Ordentlig drift, faglig stolthed
  aabning  : C (stedet: foerste morgen paa kontoret i Roskilde)
  struktur : Folkene, sagerne, forbedringerne

User confirmations 28.12.2026 (ask_user): claims handling as a
discipline is learned with the specialists in the role; leadership,
daily operations, quality, processes, data and AI direct general.
Complaint handling only adjacent quality experience (boundary in
profil.md:404 stands); no insurance claim. Roskilde daily base and
Soeften trips a couple of times a month direct as work form.
Digitalisation/AI direct general with the documented ELOHVAC +40%
effect as proof of method, no transfer guarantee. Fresh Danish
letter + CV, the letter carrying the personal motivation.
Educations in CV only.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_AlmBrand_Afdelingschef.docx")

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
    for line in ("Afdelingschef til Fagteam Hus og Bygning",
                 "Alm. Brand Group, Skade Bygning og Løsøre, Roskilde",
                 "Ansøgning til stillingen som afdelingschef for Fagteam Hus og Bygning"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære Michelle Neumann Olsson,", space_after=8)

    para(doc,
         "De første uger i rollen begynder på kontoret i "
         "Roskilde, tæt på medarbejderne og den daglige drift. "
         "Det er dér, jeg hører, hvor sagerne står, hvor klagerne "
         "venter, og hvor specialisterne har brug for en leder, "
         "der skaber retning uden at stå i vejen for deres "
         "faglighed. Skadebehandling som fag læres med jer. "
         "Ledelse af mennesker, drift med kvalitet og udvikling "
         "af måden, vi arbejder på, er det, jeg tager med ind i "
         "Fagteam Hus og Bygning.")

    h1(doc, "Folkene: 22 specialister, én retning")

    para(doc,
         "22 medarbejdere med forskellige faglige kompetencer og "
         "høj selvstændighed. Det kræver en synlig og nærværende "
         "leder, der giver plads til faglig selvstændighed og "
         "fungerer som sparringspartner, der hjælper med at finde "
         "løsninger frem for selv at have alle svarene. Jeg har "
         "ledet specialister og teams på op til 25 personer med "
         "faste 1:1 samtaler og løbende dialog, hvor forventninger "
         "bliver sagt højt, og udvikling af den enkelte sker i "
         "hverdagen. Tillid opstår ikke af en overskrift. Den "
         "opstår, når aftaler bliver holdt, også i travle uger.")
    para(doc,
         "I ledergruppen i Skade Bygning og Løsøre deles "
         "erfaringer på tværs af afdelingerne, og det samarbejde "
         "tager jeg ind fra dag ét. Nærværende ledelse på tværs "
         "af lokationerne betyder i praksis, at dagene i Søften "
         "har samme dagsorden som dagene i Roskilde: 1:1 samtaler, "
         "driftsopfølgning og faglig sparring. Medarbejderne skal "
         "møde den samme leder begge steder.")

    h1(doc, "Sagerne: kvalitet, tempo og klager")

    para(doc,
         "Daglig sagsbehandling af skader skal være effektiv og "
         "kundeorienteret på samme tid: kvalitet, produktivitet "
         "og kundeoplevelser i samme billede. Det billede følges "
         "på data. Jeg har ledet drift med SLA og KPI, hvor sager, "
         "frister og kvalitet blev gjort synlige på dashboards, "
         "og hvor afvigelser blev meldt videre samme dag i stedet "
         "for at vente på månedsrapporten. Samme opfølgning tager "
         "jeg med til skadesagerne, med respekt for, at den "
         "forsikringsfaglige vurdering ligger hos specialisterne.")
    para(doc,
         "Komplekse skadesager og klager kræver overblik og "
         "beslutninger på et solidt grundlag. Jeg stiller de "
         "spørgsmål, der adskiller symptomet fra årsagen, og "
         "samler perspektiverne, før retningen sættes. "
         "Klagehåndtering som proces er et nyt område for mig; "
         "den tilstødende erfaring er afvigelser og reklamationer "
         "ført til lukning med læring tilbage til processen. Den "
         "læring er det, der på sigt gør færre klager nødvendige.")

    h1(doc, "Forbedringerne: processer, vidensdeling og AI")

    para(doc,
         "Faglig kvalitet styrkes i processerne. Jeg har "
         "udarbejdet træningsmateriale og gennemført træning med "
         "dokumentation af gennemførelsen, og standardiserede "
         "processer har båret implementeringer på tværs af sites. "
         "Vidensdeling virker, når den er en fast rutine og ikke "
         "en mappe: fælles gennemgang af svære sager, korte "
         "beslutningsnoter og procedurer, som også kan bruges af "
         "en ny kollega om fredagen.")
    para(doc,
         "Muligheder inden for digitalisering og AI omsættes "
         "bedst til konkrete forbedringer i hverdagen, når de "
         "starter i de gentagne trin. Det har jeg gjort med "
         "automatisering af arbejdsprocesser og dashboards i "
         "drift, hvor produktiviteten steg over 40 % i ELOHVAC. "
         "Tallet overføres ikke som løfte. Metoden gør: find det "
         "gentagne trin, automatisér det sikkert, og følg "
         "resultatet på tal. Prioriteringen mellem daglig drift "
         "og udvikling tages på samme grundlag, ugentlig og "
         "synligt for teamet.")
    para(doc,
         "Jeg skaber resultater gennem andre. Det er den "
         "korteste beskrivelse af min ledelse og grunden til, at "
         "22 selvstændige specialister er den rigtige opgave. "
         "Jeg bor i Måløv, har Roskilde som daglig base og er i "
         "Søften et par gange om måneden, som rollen beskriver. "
         "Værdierne om ordentlighed og tillid passer til måden, "
         "jeg leder på. Jeg kommer gerne til samtale i Roskilde, "
         "når det passer jer.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)

def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Afdelingschef til Fagteam Hus og Bygning med "
         "personaledelse af teams på op til 25 medarbejdere og "
         "faglig ledelse af 25 specialister. Daglig drift med "
         "kvalitet, produktivitet og kundeoplevelser fulgt på SLA, "
         "KPI og dashboards. Processer og vidensdeling styrket med "
         "standardiserede arbejdsgange, træning og dokumentation "
         "af gennemførelsen. Digitalisering og AI omsat til "
         "konkrete forbedringer med dokumenteret produktivitetsløft "
         "som bevis på metoden. Skadebehandling som fagområde "
         "læres med specialisterne; ledelsen af mennesker og drift "
         "er kernekompetencen. Base i Måløv, Roskilde som daglig "
         "arbejdsplads og Søften et par gange om måneden.")
    h1(doc, "Fokusområder")

    bullet(doc,
           "Folkene: lede 22 medarbejdere synligt og nærværende "
           "med 1:1 samtaler, løbende dialog og plads til faglig "
           "selvstændighed, så specialisterne kan arbejde med "
           "komplekse problemstillinger.")
    bullet(doc,
           "Sagerne: sikre effektiv sagsbehandling med "
           "driftstavle over skadesager og klager, kvalitet og "
           "fremdrift fulgt på data og afvigelser meldt videre "
           "samme dag.")
    bullet(doc,
           "Retningen: prioritere mellem daglig drift og "
           "udviklingsopgaver ugentlig og synligt, med "
           "beslutninger truffet på et solidt datagrundlag frem "
           "for på stemning.")
    bullet(doc,
           "Forbedringerne: styrke faglig kvalitet gennem "
           "processer, vidensdeling og træning, omsætte "
           "digitalisering og AI til konkrete forbedringer og "
           "følge effekten på KPI.")
    bullet(doc,
           "Samarbejdet: bidrage i ledergruppen i Skade Bygning "
           "og Løsøre og på tværs af afdelinger og lokationer, "
           "med Roskilde som base og Søften et par gange om "
           "måneden.")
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
           "Standardiserede rutiner gav et markant l\u00f8ft i leveringskapaciteten, hvor flaskehalsene havde ligget.")

    para(doc, "Biofos (Lynetten) \u00b7 K\u00f8benhavn \u00b7 Drifts- og vedligeholdelsesleder / v\u00e6rkstedstekniker",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "august 2017 til januar 2022 \u00b7 24/7-drift",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Kritisk elektrisk og mekanisk drift hele d\u00f8gnet: pumper, HVAC, h\u00f8jsp\u00e6ndingstavler og SCADA, herunder praktisk kedel- og damparbejde.")
    bullet(doc,
           "Forebyggende vedligehold, akut fejlfinding og reservedelsflow holdt anl\u00e6gget klar til n\u00e6ste skift.")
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
         "af 25 specialister og ledelse af en teamleder generelt. "
         "Faste 1:1 samtaler, coaching og medarbejderudvikling som "
         "rytme, med tydelig kommunikation og plads til faglig "
         "selvstændighed. Resultater gennem andre som arbejdsform, "
         "med retning, prioritering og opfølgning gjort synlig "
         "for teamet.")
    para(doc,
         "Drift og data: daglig drift med struktur, bemanding og "
         "opfølgning på sager, frister og kvalitet i SLA- og "
         "KPI-tal. Selvbyggede modeller og dashboards til "
         "prioritering, kapacitet og fremdrift, med "
         "ledelsesrapportering på resultatet. Afvigelser og "
         "reklamationer ført til lukning med læring tilbage til "
         "processen; klagehåndtering som proces læres med "
         "specialisterne.")
    para(doc,
         "Processer, vidensdeling og AI: standardiserede "
         "processer på tværs af sites, træningsmateriale og "
         "gennemført træning med dokumentation, vidensdeling som "
         "fast rutine i ugen. Automatisering af arbejdsprocesser "
         "med AI-værktøjer dokumenteret fra drift og tilbud, over "
         "40 % produktivitetsløft i ELOHVAC som bevis på metoden "
         "uden overførselstal. Dansk og engelsk professionelt, "
         "base i Måløv, Roskilde som daglig arbejdsplads og Søften "
         "et par gange om måneden, ordentlighed og tillid som "
         "værdigrundlag i ledelsen.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Afdelingschef Fagteam Hus og Bygning, Alm. Brand Group: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
