#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Vestforbraending_TeamlederRoegrens2027.py
Vestforbraending, teamleder til roegrens og behandlingsanlaeg, Team
Roegrens, Ejby Mosevej 219, 2600 Glostrup. Dansk brev plus CV, one DOCX.
Layout follows master/PROTOKOL.md section 12.

Style choice (style_guard 3/3 mod #549, distinct from #425 same role):
  register : Fejl der ikke faar lov at brede sig
  aabning  : H (dagsforloebet: dagen begynder ved morgentavlen)
  struktur : Roeggrensen, vandet, vedligeholdet

User confirmations 28.12.2026 (ask_user): spildevands- og
procesvandbehandling inkl. kemikaliedoseringsanlaeg direkte generelt
(explicit individual process tasks not claimed); the specific flue-gas
cleaning plant learned through the team; RCM/FMECA/reliability direct
general, havari/revision coordination direct general; no existing
Fortrolig clearance claimed, condition accepted openly; fresh Danish
letter + CV, base Maaloev, Glostrup daily workplace as a condition
with no distance claim. Educations in CV only, no level claim.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Vestforbraending_TeamlederRoegrens.docx")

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
    for line in ("Teamleder til røgrens og behandlingsanlæg",
                 "Vestforbrænding, Ejby Mosevej 219, 2600 Glostrup",
                 "Ansøgning til stillingen som teamleder til røgrens og behandlingsanlæg"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære Torben Graae,", space_after=8)

    para(doc,
         "Dagen begynder ved morgentavlen. Nattens værdier fra "
         "røgrensningen ligger på bordet sammen med de afvigelser, "
         "der skal sagsbehandles, før de bliver til tab af "
         "hastighed og rådighed på anlægget. Den rytme kender jeg "
         "fra døgndrift med pumper, tavler og SCADA, hvor "
         "overblikket tidligt afgør, om dagen kan planlægges. Hos "
         "jer gælder det røgrensningsanlægget og vandet i "
         "behandlingsanlæggene. At sikre høj driftsstabilitet, "
         "sikkerhed og teknisk kvalitet på området er det, "
         "morgentavlen altid ender ved.")

    h1(doc, "Røgrensen: renseværdier før skorstenen")

    para(doc,
         "Røgen skal renses, før den forlader skorstenen, og "
         "værdierne skal følges tæt i DCS og SRO gennem hele "
         "døgnet. DCS har jeg direkte erfaring med fra "
         "procesanlæg, generelt og uden systemnavn. SRO og SCADA "
         "har jeg arbejdet med fra drift og fejlfinding til "
         "opbygning og idriftsættelse. Det specifikke "
         "røgrensningsanlæg hos jer kender jeg ikke i detaljer "
         "endnu. Den viden ligger hos teamet. Min opgave er at "
         "lede arbejdet, stille de rigtige spørgsmål og give "
         "afvigelser ejer og frist.")
    para(doc,
         "Termisk produktion er en del af baggrunden: kedler, "
         "damp og fjernvarme som direkte praktisk erfaring "
         "generelt, med damp og kondensat fra driften ved Biofos. "
         "Et affaldsenergianlæg lever af kedlen, og røgrens og "
         "varmeproduktion hænger sammen i samme drift. "
         "Sammenhænge på tværs af anlæg og systemer er der, jeg "
         "kan bidrage fra dag ét, mens kendskabet til jeres "
         "konkrete røgrensning opbygges gennem arbejdet med "
         "teamet.")

    h1(doc, "Vandet: balance, procesvand og spildevand")

    para(doc,
         "Vandbalancen over anlægget med buffer- og "
         "opsamlingstanke kræver et roligt overblik. Ved Biofos "
         "var spildevand den daglige drift med pumper, tanke og "
         "døgnrytme. Procesmiljøerne fra Novo og ELOHVAC har "
         "givet erfaring med vandbehandling og tilhørende "
         "doseringsanlæg på generelt niveau. Drift af "
         "spildevandsbehandlingsanlæg og af anlæg til produktion "
         "af procesvand med kemikaliedoseringsanlæg ledes på "
         "samme måde: niveauer og forbrug følges på data, og "
         "procedurerne skrives, så næste skift kan overtage uden "
         "tab af overblik.")
    para(doc,
         "Indkøbsspecifikationer, budgetter, dokumentation og "
         "procedurebeskrivelser hører til lederopgaven. Tekniske "
         "specifikationer og udbudsmateriale har jeg selv "
         "skrevet, budgetter er fulgt under fuldt ansvar for "
         "økonomien, og dokumentation er skrevet undervejs i "
         "arbejdet i stedet for bagefter. Det giver overdragelser "
         "uden kritiske afvigelser og procedurer, der kan bruges "
         "om natten, ikke kun ved gennemgang.")

    h1(doc, "Vedligeholdet: afvigelser, revisioner og havari")

    para(doc,
         "Tekniske afvigelser sagsbehandles med blik for, hvad "
         "de koster i hastighed og rådighed. RCM, FMECA og "
         "reliability er anvendt tilgang til forebyggende "
         "vedligeholdelse, og tilstandsvurderinger med "
         "levetidsanalyser har prioriteret, hvor indsatsen skulle "
         "sættes ind. Vitale komponenter får en struktureret "
         "prioritering på den måde: kend tilstanden, kend "
         "konsekvensen, og læg arbejdet, før fejlen vælger "
         "tidspunktet.")
    para(doc,
         "Teamlederen fungerer som bindeled mellem "
         "projektafdelingen og drift- og produktionsafdelingen. "
         "Det arbejde kender jeg fra idriftsættelser, hvor "
         "anlæg blev testet ved FAT og SAT og overdraget til "
         "drift med dokumentation og åbne punkter lukket i "
         "fællesskab. Nye tekniske løsninger implementeres på "
         "samme måde, så driften er med fra specifikationen og "
         "ikke først ved overtagelsen.")
    para(doc,
         "Anlægsarbejder, revisionsarbejder og arbejde ved "
         "havari koordineres med teamet på seks og med de øvrige "
         "hold i Drift & Produktion. Planlagt arbejde i levende "
         "produktion med nedlukningsvinduer har været en del af "
         "hverdagen, ligesom akut fejlfinding døgnet rundt. Det "
         "faglige og personalemæssige ansvar for teamet tages i "
         "en fast ugerytme med opfølgning på opgaver, faglig "
         "udvikling og trivsel. Sikkerhed handler om at omsætte "
         "det til praksis i både eget og andres arbejde, med "
         "LOTO og risikovurdering i rutinen i stedet for på "
         "papiret.")
    para(doc,
         "Rollen kræver sikkerhedsgodkendelse til Fortrolig. Det "
         "vilkår accepteres, og jeg er klar til at gennemgå "
         "processen og opretholde godkendelsen gennem hele "
         "ansættelsen. En eksisterende godkendelse har jeg ikke "
         "at vise, og det siger jeg åbent. Arbejdsstedet er "
         "Glostrup, og jeg bor i Måløv med daglig tilstedeværelse "
         "på pladsen som en del af rollen. Virksomheden giver god "
         "energi videre, og et affaldsenergianlæg, der leverer "
         "fjernvarme til hovedstadsområdet, fortjener en stabil "
         "og effektiv drift af anlægget. Jeg kommer gerne forbi "
         "til en samtale, når det passer jer.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)

def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Teamleder til røgrens og behandlingsanlægget med "
         "maskinmesterbaggrund, elautorisation og mere end 20 års "
         "ledelse af teknikere, specialister og ingeniører. DCS "
         "direkte generelt fra procesanlæg, SRO og SCADA i drift "
         "og ved idriftsættelse, termisk baggrund med kedler, "
         "damp og fjernvarme generelt. Vedligeholdelsesstyring "
         "med forebyggende vedligehold prioriteret gennem tilstand "
         "og levetid, tekniske afvigelser sagsbehandlet med tab af "
         "hastighed og rådighed for øje. Fagligt og "
         "personalemæssigt ansvar for teams på op til 25, "
         "budgetter og indkøbsspecifikationer som del af ledelsen. "
         "Base i Måløv, Glostrup som daglig arbejdsplads på "
         "fuldtid.")
    h1(doc, "Fokusområder")

    bullet(doc,
           "Røgrensen: følge værdier og afvigelser tæt i DCS og "
           "SRO, så røgrensningsanlægget holder sine grænser, mens "
           "det specifikke anlægskendskab opbygges gennem teamet.")
    bullet(doc,
           "Vandet: holde vandbalancen med buffer- og "
           "opsamlingstanke under kontrol på niveauer, forbrug og "
           "procedurer i spildevandsbehandlingsanlæg og "
           "procesvandproduktionen.")
    bullet(doc,
           "Vedligeholdet: koordinere anlægsarbejder, "
           "revisionsarbejder og arbejde ved havari i levende "
           "produktion og sagsbehandle afvigelser, så tab af "
           "hastighed og rådighed gøres synligt.")
    bullet(doc,
           "RCM og asset management: prioritere forebyggende "
           "vedligehold på vitale komponenter med tilstand, "
           "levetid og konsekvens som grundlag i stedet for "
           "akutte nedbrud.")
    bullet(doc,
           "Holdet og grænsefladerne: lede seks medarbejdere "
           "fagligt og personalemæssigt, fungere som bindeled "
           "mellem projektafdelingen og Drift & Produktion og "
           "følge budgetter, dokumentation og "
           "indkøbsspecifikationer.")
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
         "specialister samt elektrikere og lærlinge, "
         "personaleansvar og faglig ledelse i fast ugerytme med "
         "1:1 samtaler, "
         "coaching og medarbejderudvikling. Arbejdsmiljø og "
         "sikkerhed omsættes til praksis med APV, "
         "LOTO og risikovurdering i driften. Formidling af "
         "komplekse tekniske problemstillinger på dansk og engelsk "
         "til forskellige målgrupper, internt og eksternt, er en "
         "del af projekt- og driftsarbejdet.")
    para(doc,
         "Anlæg og vand: DCS direkte generelt fra procesanlæg "
         "uden systemnavn eller arbejdsgivertilknytning, SRO og "
         "SCADA i drift, ved fejlfinding og ved opbygning og "
         "idriftsættelse. PLC i alt undtagen kodeskrivning, med "
         "valg, projektering, drift og fejlfinding. Baggrund i "
         "termisk produktion: kedler og damp i driften, fjernvarme "
         "som leverance til forbrugerne. Spildevand og procesvand "
         "fra driften ved Biofos og procesmiljøer generelt, "
         "vandbalance med buffer- og opsamlingstanke fulgt på "
         "data. Det "
         "specifikke røgrensningsanlæg læres gennem teamet.")
    para(doc,
         "Vedligehold og økonomi: vedligeholdelsesstyring med "
         "CMMS, forebyggende vedligehold, tilstandsvurderinger og "
         "levetidsanalyser til prioritering af indsatsen. RCM, "
         "FMECA og reliability som anvendt tilgang og struktureret "
         "asset management på vitale komponenter, afvigelser "
         "fulgt op på rådighed, responstid og kvalitet. Større "
         "anlægsarbejder og revisionsarbejder planlagt i levende "
         "produktion med nedlukningsvinduer, akut fejlfinding ved "
         "havari døgnet rundt. Indkøbsspecifikationer, "
         "udbudsmateriale og tekniske specifikationer selv "
         "skrevet, budgetter fulgt under fuldt P&L-ansvar, "
         "dokumentation og procedurebeskrivelser som en del af "
         "hver overdragelse. Dansk og engelsk professionelt, base "
         "i Måløv og daglig tilstedeværelse i Glostrup, "
         "sikkerhedsgodkendelse til Fortrolig accepteret som "
         "vilkår.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    core = doc.core_properties
    core.title = "Teamleder til roegrens og behandlingsanlaeg, Vestforbraending: Shahram Ajloo"
    core.author = "Shahram Ajloo"
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
