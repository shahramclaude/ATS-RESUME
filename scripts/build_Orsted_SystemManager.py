#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Orsted_SystemManager.py
Ørsted Bioenergy & Thermal Power — System Manager til optimering af kraftværksvedligehold, Avedøreværket.
Dansk brev + CV, 4 sider. Frist 17.01.2027.

Stilvalg (style_guard 3/3 mod #521):
  register : Systemet bag havariet (havariet starter et andet sted, end hvor det viser sig)
  åbning   : F (et havari starter som en vibration nogen noterede, og et interval nogen kopierede)
  struktur : Anlæggene, data, beslutningen
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Orsted_SystemManager.docx")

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

def letter(doc):
    name_block(doc)

    para(doc, "27. december 2026", space_after=8)
    for line in ("Ørsted Bioenergy & Thermal Power A/S",
                 "Maintenance, Risk and Planning",
                 "Avedøreværket"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære rekrutteringsteam,", space_after=8)

    para(doc,
         "Et havari starter sjældent det sted, hvor det viser sig. Det starter som en vibration, nogen "
         "noterede og lagde tilbage, som en temperatur der var lidt højere end sidste måned, eller som et "
         "vedligeholdelsesinterval der blev kopieret fra et andet anlæg, uden at nogen spurgte, om det "
         "passede her. Forebyggelse er derfor en beslutning om data, og den beslutning bliver "
         "kun rigtig, når den bliver taget af nogen, der har stået ved anlægget og ved, hvordan det lyder, "
         "når det er ved at ændre sig.")

    para(doc,
         "Jeg søger stillingen som System Manager på Avedøreværket, og jeg vil hellere begynde med det, jeg "
         "ikke har, end med det, jeg har. Jeg har ikke været ansat på et kraftværk, og jeg har ikke arbejdet "
         "med dampturbiner. Min praktiske kedelerfaring kommer fra Biofos og Lynetten, hvor jeg gik med "
         "kedler, pumper, ventiler og højspænding i den daglige drift og vedligeholdelse, og mine anlæg har "
         "været forsyningsanlæg frem for produktionsanlæg med turbine. Det står fast, og det betyder "
         "samtidig, at jeres tekniske områder er noget, jeg skal lære af jeres specialister og ikke noget, "
         "jeg skal gætte mig til.")

    para(doc,
         "Det, jeg bringer, er femten år med drift og vedligehold af større procesanlæg i miljøer, hvor "
         "rådighed var selve leverancen, og hvor et stop betød tabte timer for nogen uden for min egen "
         "afdeling. Værktøjerne bag forebyggelse har jeg brugt i praksis: FMEA, HAZOP, HAZID og FTA, og jeg har "
         "arbejdet med RCM, FMECA og reliability som tilgange til at flytte vedligehold fra at reparere "
         "efter havari til at forebygge det, med de data der nu engang findes. Jeg har ejet "
         "vedligeholdelsesplaner og servicekontrakter, fulgt kritiske reservedele og leverandører, og "
         "gennemført anlægsgennemgange med opfølgning, så en bemærkning blev lukket og ikke bare noteret. "
         "System Management som fagligt fællesskab er ny ramme for mig, men arbejdet indeni er ikke nyt: "
         "at samle viden fra dem, der driver anlægget, og gøre den til en plan nogen kan følge.")

    h1(doc, "Anlæggene")

    para(doc,
         "Jeg har arbejdet med de anlægstyper, der omgiver et kraftværk, uden at have ejet kraftværket: "
         "kedler i drift og vedligehold, pumper af flere typer, ventiler, varme- og "
         "fjernvarmeforsyning, trykluft, vandbehandling og ikke mindst højspændingsanlæg.")

    bullet(doc,
           "Kedel, pumper, ventiler og varmevekslere håndteret i daglig drift og vedligehold på et "
           "kritisk anlæg, der kørte døgnet rundt, med de afvigelser og den dokumentation der følger.")
    bullet(doc,
           "Højspændingsanlæg og el-infrastruktur, herunder kobling mellem drift, vedligehold og "
           "anlægsprojekter, så et indgreb blev planlagt efter anlæggets tilstand og ikke efter kalenderen.")
    bullet(doc,
           "Trykluft, vandbehandling og ventilation projekteret og vedligeholdt, med kendskab til hvad "
           "nedetid på et hjælpesystem betyder for hovedprocessen.")
    bullet(doc,
           "Maskinmesteruddannelsen dækker kraftværksområdet teoretisk, og det er det fundament, jeg "
           "bygger den lokale anlægsviden oven på.")

    para(doc,
         "Det, jeg ikke ved om jeres anlæg, er specifikt og kan læres: hvilken kedeltype der står hvor, "
         "hvilket brændsel den kører på, hvordan turbineanlægget styres, og hvad historikken siger om de "
         "komponenter, der har drillet. Den slags viden sidder hos jeres specialister og i jeres "
         "vedligeholdelseshistorik, og den skal jeg ind og hente, før jeg rører et interval. Det er også "
         "derfor, den lokale tilstedeværelse giver mening for mig: en System Manager, der kun læser "
         "rapporter, får ret i data og ikke i anlægget.")

    h1(doc, "Data")

    para(doc,
         "Forebyggende vedligehold bliver kun bedre, hvis det hviler på data, nogen stoler på. Det betyder "
         "ensartede planer, opdaterede anlægsdata og en historik, der er skrevet, mens arbejdet skete. Jeg "
         "har arbejdet i SAP og IBM Maximo og har kendskab til CMMS som kategori, og jeg ved, hvor hurtigt "
         "et system bliver ubrugeligt, når stamdataene er forkerte.")

    bullet(doc,
           "Vedligeholdelsesplaner opbygget og vedligeholdt med intervaller, opgaver og acceptkriterier, "
           "og med begrundelsen skrevet ned, så planen kunne forsvares over for en specialist.")
    bullet(doc,
           "Servicekontrakter fulgt op med omfang, responstider og leverandørens forpligtelser, og med "
           "eskalation når en aftale ikke blev holdt.")
    bullet(doc,
           "Kritiske reservedele identificeret sammen med dem, der driver anlægget, med min/max, "
           "leverandørdialog og den vurdering af, hvad et stop koster i forhold til en hyldeplads.")
    bullet(doc,
           "Anlægsgennemgang gennemført og fulgt op, med bemærkninger nummereret, prioriteret og lukket "
           "inden næste gennemgang.")

    para(doc,
         "Datakvalitet er ikke et IT-anliggende i den her rolle. Hvis en komponent står med forkert "
         "interval, forkert placering eller en historik, der kun findes i en mail, så er planen forkert, "
         "uanset hvor pæn den ser ud i systemet. Jeg har brugt tid på at rette stamdata, fordi det var "
         "billigere end at bruge tid på at forklare, hvorfor en plan ikke passede.")

    h1(doc, "Beslutningen")

    para(doc,
         "Vedligehold koster penge i dag og sparer penge senere, og den handel skal nogen "
         "kunne forklare. Det er derfor, investeringsforslag skal være gennemarbejdede og risikovurderede, "
         "før de bliver til et projekt, og det er der, jeg har min erfaring: jeg har skrevet "
         "investeringsoplæg, prioriteret mellem dem og overdraget dem til projektledere med et præcist "
         "mandat. Jeg har også været på den anden side af overdragelsen, når et projekt skulle overgå til "
         "drift, og ved, hvad der mangler, hvis vedligeholdelsesplan, servicekontrakt og kritiske "
         "reservedele ikke er på plads i tide.")

    para(doc,
         "Jeg har selv siddet med budget og prioritering i en virksomhed med fuldt P&L-ansvar, og jeg "
         "ved, hvordan et investeringsforslag bliver læst af nogen, der skal vælge mellem to anlæg og et "
         "tredje projekt. Derfor skriver jeg dem med alternativer, konsekvens ved at vente og en "
         "anbefaling, der kan tages stilling til på et møde uden at mødet skal udsættes.")

    h1(doc, "Det lokale ansvar")

    para(doc,
         "Rollen er lokal, og det er den del, jeg ser mest frem til. At være indgangsvinkel til System "
         "Management betyder at være den, drift og vedligehold kan gå til med en observation, der endnu "
         "ikke er et ærinde, og at kunne svare inden for en tid, hvor observationen stadig er vigtig. Jeg "
         "har prøvet at være den person på et kritisk anlæg, og jeg ved, at tilliden bliver bygget på "
         "gulvet og ikke i et mødelokale.")

    para(doc,
         "Rejseaktiviteten til de øvrige værker ser jeg som en del af arbejdet og ikke som en "
         "belastning: det er på den måde, en løsning fra Avedøre bliver til noget, de andre værker også "
         "kan bruge, og det er den slags udveksling, jeg selv har haft glæde af i miljøer med flere "
         "anlæg. Praktisk er jeg bosat i Måløv, har bil til rådighed, og kan være på Avedøre med kort "
         "varsel.")

    para(doc,
         "I beskriver rollen som en, der proaktivt bidrager til forebyggende vedligehold af vores "
         "kraftværker, og som er med til at opnå høj sikkerhed og rådighed på vores kraftværker ved hjælp "
         "af forebyggende vedligehold. Det er en præcis beskrivelse af det arbejde, jeg har lavet i "
         "femten år, blot på forsyningsanlæg frem for produktionsanlæg med turbine.")

    para(doc,
         "I vores team holder vi en åben og uformel tone, skriver I, og at Åbenhed, tryghed og tillid er "
         "vigtigt for os. Det er den slags kultur, hvor en faglig uenighed kan tages tidligt og blive en "
         "bedre plan frem for et senere havari, og hvor ni System Managers bringer viden i spil mellem "
         "vores kraftværker i stedet for at løse det samme problem ni gange. Vi værdsætter dialog og "
         "vidensdeling står der også, og det er dér, jeg synes, rollen bliver interessant: arbejdet er "
         "lokalt forankret og delt på tværs.")

    para(doc,
         "Dokumenteret høj medarbejdertilfredshed og motivation og Løbende muligheder for læring og "
         "udvikling læser jeg som et løfte om, at faget bliver taget alvorligt, og Fokus på sundhed er "
         "ikke et lille punkt på et værk, hvor nattearbejde og store anlæg hører sammen. Selvom din "
         "profil ikke matcher alle punkterne, har du måske andre kompetencer, der vil være relevante står "
         "der i opslaget, og det er den åbning, jeg søger ind gennem: jeg matcher ikke på turbine og "
         "kraftværksansættelse, men på vedligehold, data og samarbejde.")

    para(doc,
         "De første 90 dage vil jeg bruge på at gå med dem, der driver anlægget, og på at læse "
         "vedligeholdelseshistorikken på mit område, før jeg ændrer et interval. System Manager er også en "
         "lokal rolle med tilstedeværelse, og jeg vil gerne være den, specialisterne ringer til, fordi jeg "
         "er der og lytter, ikke fordi der står System Manager i en mailadresse.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Maskinmester med femten års drift, vedligehold og projektering af større proces- og "
         "forsyningsanlæg: kedler, pumper, ventiler, varme- og fjernvarmeanlæg, trykluft, vandbehandling "
         "og højspænding. Har arbejdet i miljøer, hvor rådighed var selve leverancen, og hvor et stop "
         "skulle forklares uden for egen afdeling.")

    para(doc,
         "Vedligeholdelsesarbejdet på tværs af tekniske anlæg har været struktureret omkring data og "
         "sikkerhed: vedligeholdelsesplaner "
         "med begrundede intervaller, servicekontrakter med responstider, kritiske reservedele med min/max "
         "og anlægsgennemgange med opfølgning. Har anvendt FMEA, HAZOP, HAZID og FTA i praksis og arbejder "
         "med RCM, FMECA og reliability som tilgang til at forhindre havarier frem for at reparere efter dem.")

    para(doc,
         "Selvstændig og selvdrevet i opgaveløsningen, med erfaring i at prioritere mellem akutte "
         "hændelser og planlagte opgaver i en hverdag med flere anlæg og flere interessenter. Dansk og "
         "engelsk på professionelt niveau, bosat i Måløv og indstillet på den rejseaktivitet, der følger "
         "med et ansvar på tværs af værkerne.")

    h1(doc, "Prioriteringer")

    bullet(doc,
           "Vedligeholdet defineret ensartet på tværs af tekniske anlæg, så samme komponent blev "
           "behandlet efter samme logik uanset hvilket værk, den stod på.")
    bullet(doc,
           "Intervaller begrundet i tilstand, historik og risiko frem for i vane, med ændringer skrevet "
           "ned og diskuteret med drift og specialister før de blev indført.")
    bullet(doc,
           "Anlægssikkerhed prioriteret sammen med rådighed, fordi et anlæg, der kører ud over sine "
           "grænser, er et havari der venter på en dato.")
    bullet(doc,
           "Investeringsforslag risikovurderet og gennemarbejdet, med alternativer, konsekvenser og en "
           "anbefaling, så en projektleder kunne overtage dem uden at starte forfra.")
    bullet(doc,
           "Vedligeholdelsesplaner, servicekontrakter og kritiske reservedele på plads ved overdragelse af "
           "projekter til drift, fordi den slags altid mangler i uge et efter åbningen.")
    bullet(doc,
           "Anlægsgennemgang gennemført med fast kadence og opfølgning, så bemærkninger blev lukket i "
           "samme kvartal, som de blev rejst.")
    bullet(doc,
           "Kritiske reservedele vurderet ud fra, hvad et stop koster, og ikke ud fra, hvad delen koster.")
    bullet(doc,
           "Leverandører og servicekontrakter fulgt op på responstid og kvalitet, med eskalation når "
           "aftalen ikke blev overholdt.")
    bullet(doc,
           "Data og stamdata holdt ajour i SAP og IBM Maximo, med kendskab til CMMS som kategori og til "
           "hvad forkerte data gør ved en vedligeholdelsesplan.")
    bullet(doc,
           "Sikkerhedsdisciplin i praksis: LOTO, risikovurdering, APV og nærved-hændelser registreret og "
           "fulgt op, også når hændelsen gik godt.")
    bullet(doc,
           "Tværfagligt samarbejde med drift, vedligehold, specialister, indkøb og projektledere, med "
           "beslutninger skrevet ned og en ejer pr. opgave.")
    bullet(doc,
           "Vidensdeling på tværs af anlæg og lokaliteter, så en løsning fra et sted blev til en procedure "
           "på de andre.")
    bullet(doc,
           "Prioritering mellem akutte hændelser og planlagte opgaver, med den vurdering skrevet ned, så "
           "prioriteringen kunne forsvares bagefter.")
    bullet(doc,
           "Selvstændigt arbejde med egne deadlines og egen planlægning, i perioder med flere parallelle "
           "anlæg og skiftende behov.")
    bullet(doc,
           "Dokumentation skrevet, mens arbejdet skete, så en kollega kunne overtage midt i et forløb.")
    bullet(doc,
           "Rapportering og ledelsesoversigter bygget i Excel, Power BI og Python, hvor tal kunne spores "
           "tilbage til kilden.")

    h1(doc, "Udvalgte leverancer")

    bullet(doc,
           "Kritisk infrastruktur driftet døgnet rundt med forebyggende vedligehold, procedurer og "
           "eskalation, der holdt anlægget kørende gennem ombygninger.")
    bullet(doc,
           "Vedligeholdelsesplaner og servicekontrakter ejet og opdateret, så intervaller fulgte "
           "anlæggets tilstand og ikke en kopi fra et andet anlæg.")
    bullet(doc,
           "Anlægsgennemgange gennemført og bemærkninger lukket med navn, dato og dokumentation.")
    bullet(doc,
           "37 samtidige CAPEX-projekter i reguleret pharma med nul kritiske fund ved "
           "myndighedsinspektion, fordi afvigelser blev rejst undervejs.")
    bullet(doc,
           "Projekter overdraget til drift med vedligeholdelsesplan, reservedelsliste og dokumentation på "
           "plads ved aflevering.")
    bullet(doc,
           "Egen servicevirksomhed drevet med fuldt P&L-ansvar, hvor responstider og kvalitet blev målt "
           "månedligt med samme vægt som indtjeningen.")
    bullet(doc,
           "Kritiske reservedele og leverandørkontakt styret, så en kritisk del var tilgængelig uden at "
           "binde kapital i dele, ingen havde bestilt.")
    bullet(doc,
           "Sikkerhedskultur holdt ved lige gennem nærved-hændelser, APV og tavlemøder, med lærlinge og "
           "teknikere som dem, der rejste de fleste observationer.")
    bullet(doc,
           "Højspændingsanlæg og el-infrastruktur projekteret og koordineret i anlægsprojekter, med "
           "myndighedskrav og egenkontrol dokumenteret.")
    bullet(doc,
           "Dataunderstøttet vedligehold ført videre fra drift til projektering, så udskiftninger blev "
           "planlagt efter historik frem for efter budgetår.")
    bullet(doc,
           "Tværfaglige forløb ledet uden at eje alle ressourcerne, med én plan og ét sæt prioriteter.")
    bullet(doc,
           "Teams og lærlinge uddannet og givet ansvar, med de fleste af observationerne kom fra dem, der "
           "gik med anlægget dagligt.")

    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)

    h1(doc, "Erfaring")

    para(doc, "Data Power Consultant ApS · København · CTO for AI-afdelingen og ansvarlig for "
              "el- og ventilationsteknik (LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 til nu · fuldt P&L-ansvar, 4-10 specialister", space_after=3, keep_with_next=True)
    bullet(doc,
           "Teknisk ansvar for el- og ventilationsteknik, med projektering, leverandører og "
           "idriftsættelse i samme leverance.")
    bullet(doc,
           "Rapporter og ledelsesoversigter bygget i Python, SQL og Power BI, med data sporet tilbage til "
           "kilden.")
    bullet(doc,
           "Kunderådgivning om anlæg og drift, herunder vurdering af, hvad en udskiftning ville betyde for "
           "rådigheden.")

    para(doc, "ELOHVAC ApS · København · Ejer og teknisk direktør, elautoriseret maskinmester (LV/MV/HV)",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "Maj 2023 til november 2026 · fuldt P&L-ansvar, 5 elektrikere og 3 lærlinge", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Drift, service og vedligehold af el- og forsyningsanlæg for kunder, med responstider, "
           "tilgængelighed og kvalitet målt månedligt.")
    bullet(doc,
           "Servicekontrakter og leverandører fulgt op, med eskalation når en aftale ikke blev holdt.")
    bullet(doc,
           "Elektrikere og lærlinge uddannet og givet ansvar, med sikkerhedsdisciplin som fast punkt på "
           "tavlemøderne.")

    para(doc, "Novo Nordisk A/S · Kalundborg og Bagsværd · Senior idriftsættelsesingeniør og "
              "projektleder, elsystem", bold=True, space_after=2, keep_with_next=True)
    para(doc, "November 2022 til juli 2024 · 37 samtidige CAPEX-projekter, 2-10 mio. kr. hver",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Projekter overdraget til drift med dokumentation, kvalificering og reservedelsbehov på plads "
           "ved aflevering.")
    bullet(doc,
           "Afvigelser, CAPA og change control med rodårsag og lukning dokumenteret.")
    bullet(doc,
           "Aflevering gennem FAT, SAT og IQ/OQ/PQ med nul kritiske fund ved inspektion, fordi problemer "
           "blev rejst, mens de var små.")

    para(doc, "Ventek-Air A/S · København · Projektleder, ventilation", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "Januar 2022 til november 2022 · 14 personer, 11 projekter", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Fjorten teknikere og montører ledet på tværs af elleve projekter, med én ressourceoversigt og "
           "én ugentlig gennemgang.")
    bullet(doc,
           "Ændringssager og kundemøder håndteret i grænsefladen mellem salg, teknik og montage.")

    para(doc, "Biofos A/S (Lynetten) · København · Drifts- og vedligeholdelsesleder, værkstedstekniker",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "2017 til 2022 · 24/7 kritisk infrastruktur, kedler, SCADA og højspænding", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Kritisk el- og mekanisk drift døgnet rundt: pumper, ventiler, kedler, HVAC, "
           "højspændingstavler og SCADA, med oppetid, forebyggende vedligehold og akut fejlfinding.")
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

    h1(doc, "Kompetencer")

    para(doc, "Vedligehold: forebyggende vedligehold · vedligeholdelsesplaner · servicekontrakter · "
              "anlægsgennemgang · kritiske reservedele · RCM · FMECA · reliability · FMEA · HAZOP · "
              "HAZID · FTA · LOTO · APV", space_after=3)
    para(doc, "Anlæg: kedler · pumper · ventiler · varme og fjernvarme · trykluft · vandbehandling · "
              "højspænding · el-infrastruktur · ventilation · SCADA og SRO", space_after=3)
    para(doc, "Systemer: SAP · IBM Maximo · CMMS-kendskab · Excel · Power BI · Python · SQL",
         space_after=3)
    para(doc, "Sprog: dansk og engelsk på professionelt niveau, persisk som modersmål", space_after=3)
    para(doc, "Øvrigt: kørekort og bil til rådighed · rejseaktivitet accepteret · fast bopæl i Danmark "
              "siden 2010 med permanent opholdstilladelse · baggrundstjek accepteret", space_after=3)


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
