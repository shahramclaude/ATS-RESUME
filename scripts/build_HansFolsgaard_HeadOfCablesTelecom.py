# -*- coding: utf-8 -*-
"""Hans Følsgaard A/S — Head of Cables & Telecom (dansk opslag -> dansk dokument).

Leverance efter brugerens session-spec: ÉN .docx med brev først, hårdt
sideskift, derefter CV. Én kolonne, ingen tabeller, ingen sidehoved/-fod.
Rigtige overskriftsstile (Heading 1/2) og rigtige punkttegnslister (List Bullet).
Fakta trækkes ordret fra master/MASTER_RESUME_SHAHRAM_AJLOO.md og profil.md.
Forslag holdes adskilt fra dokumenterede resultater. Ingen tal opfindes.
"""
import os

from docx import Document
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output",
                   "Shahram_Ajloo_HansFolsgaard_HeadOfCablesTelecom.docx")

NAME = "Shahram Ajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Måløv"
CONTACT_CV = "+45 93 99 95 14 · ajlooshahram@gmail.com · Måløv · linkedin.com/in/shahramajloo"
DATE = "21. december 2026"

INK = RGBColor(0x1A, 0x1A, 0x1A)
GREY = RGBColor(0x44, 0x44, 0x44)


def _widow(p):
    pPr = p._p.get_or_add_pPr()
    el = OxmlElement("w:widowControl")
    pPr.append(el)


def _keep_next(p):
    pPr = p._p.get_or_add_pPr()
    el = OxmlElement("w:keepNext")
    pPr.append(el)


def setup(doc):
    for sec in doc.sections:
        sec.top_margin = Cm(2)
        sec.bottom_margin = Cm(2)
        sec.left_margin = Cm(2)
        sec.right_margin = Cm(2)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = INK
    rpr = normal.element.get_or_add_rPr()
    rf = rpr.get_or_add_rFonts()
    rf.set(qn("w:eastAsia"), "Calibri")
    pf = normal.paragraph_format
    pf.line_spacing = 1.15
    pf.space_after = Pt(6)
    pf.space_before = Pt(0)

    for hname in ("Heading 1", "Heading 2"):
        h = doc.styles[hname]
        h.font.name = "Calibri"
        h.font.size = Pt(12)
        h.font.bold = True
        h.font.color.rgb = INK
        h.paragraph_format.space_before = Pt(12 if hname == "Heading 1" else 9)
        h.paragraph_format.space_after = Pt(4)
        h.paragraph_format.line_spacing = 1.15

    lb = doc.styles["List Bullet"]
    lb.font.name = "Calibri"
    lb.font.size = Pt(10.5)
    lb.font.color.rgb = INK
    lb.paragraph_format.line_spacing = 1.15
    lb.paragraph_format.space_after = Pt(3)


def para(doc, text, after=6, before=0, size=None, bold=False, color=None,
         align=None):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    if size:
        run.font.size = Pt(size)
    if color is not None:
        run.font.color.rgb = color
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.space_before = Pt(before)
    _widow(p)
    if align is not None:
        p.alignment = align
    return p


def h1(doc, text):
    p = doc.add_heading(text, level=1)
    _keep_next(p)
    _widow(p)
    return p


def h2(doc, text):
    p = doc.add_heading(text, level=2)
    _keep_next(p)
    _widow(p)
    return p


def bullet(doc, text):
    p = doc.add_paragraph(text, style="List Bullet")
    _widow(p)
    return p


def name_block(doc, contact=CONTACT):
    p = doc.add_paragraph()
    r = p.add_run(NAME)
    r.bold = True
    r.font.size = Pt(17)
    r.font.color.rgb = INK
    p.paragraph_format.space_after = Pt(2)
    _widow(p)
    para(doc, contact, after=10, size=10, color=GREY)


def job(doc, company, meta):
    p = doc.add_paragraph()
    r1 = p.add_run(company)
    r1.bold = True
    r1.font.size = Pt(10.5)
    r2 = p.add_run(" · " + meta)
    r2.font.size = Pt(10.5)
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    _keep_next(p)
    _widow(p)
    return p


def build(path):
    doc = Document()
    setup(doc)

    # ---------------------------------------------------------- BREV
    name_block(doc)
    para(doc, DATE, after=10, color=GREY)
    para(doc, "Hans Følsgaard A/S", after=0)
    para(doc, "Att. HR Manager Louise Buur", after=0)
    para(doc, "Theilgaards Torv 1A", after=0)
    para(doc, "4600 Køge", after=10)
    para(doc, "Kære Louise Buur,", after=8)

    para(doc,
         "En dækningsgrad bliver låst længe før ordren skrives. Prisen gives i "
         "tilbuddet, varen bestilles bagefter, og forskellen mellem de to "
         "beslutninger er det, der står tilbage i regnskabet. I en division med "
         "stærke specialister og lange producentrelationer er det den slags "
         "beslutninger, der afgør, om væksten også bliver til overskud.")
    para(doc,
         "Følsgaard kalder sig selv en global tech-virksomhed, og I skriver det "
         "selv i overskriften på stillingen: lønsom vækst gennem stærke kunder, "
         "leverandører og medarbejdere. I de tre seneste regnskabsår er "
         "omsætningen gået fra 684 til 801 mio. kr. Næste del af opgaven handler "
         "om dækningsgraden, de nye produktområder og den pipeline, der skal bære "
         "de kommende år. Jeg tager det fulde kommercielle ansvar for stillingen "
         "som Head of Cables & Telecom, med reference til jeres CEO.")
    para(doc,
         "Jeg passer til den måde at arbejde på, I beskriver: flade strukturer, "
         "korte kommandoveje og korte beslutningsveje, med sammenhold, respekt og "
         "ordentlighed som den lim, I selv kalder den. Der er højt til loft, og "
         "der er ikke langt fra tanke til handling. Samarbejde, ansvarlighed og "
         "integritet skal kunne ses i den måde, jeg følger op på aftaler, priser "
         "og kunder på.")

    h2(doc, "Budgettet følges måned for måned")
    para(doc,
         "Budgettering, forecasting og systematisk opfølgning får én fast rytme: "
         "budget mod virkelighed hver måned, et rullende forecast for de "
         "kommende tolv måneder, og en kort forklaring på forskellen, hver gang "
         "tallene flytter sig. Jeg har siddet med det samme ansvar med fuldt "
         "P&L i egne selskaber, og jeg har lavet månedsrapporter til ledelse og "
         "bygherre i Novo Nordisk, mens 37 projekter kørte samtidig. Første "
         "leverance bliver et dashboard i Power BI, hvor segment, produktfamilie "
         "og kunde viser forecast, faktisk og afvigelse på én skærm. Jeg skriver "
         "modellen selv i Python med Claude Code som sparringspartner, så den "
         "står færdig på dage frem for uger.")
    para(doc,
         "Et dashboard er først værd at have, når en sælger kan forklare sit "
         "eget nummer på to minutter. Det er målet med den skærm.")

    h2(doc, "Nye produktområder købes på et regnestykke")
    para(doc,
         "Nye produktområder, teknologier og leverandørpartnerskaber skal igennem "
         "en investeringscase, før der bruges penge. Jeg bruger NPV, IRR, "
         "scenarier og følsomhedsanalyse, som jeg har bygget modeller med til "
         "investeringsvalg i 37 CAPEX-projekter af 2 til 10 mio. kr. og til "
         "egne forretningsidéer. Casen viser, hvad der skal være sandt: volumen, "
         "margin, alternativ anvendelse, og hvad der sker, hvis leverandøren "
         "leverer for sent. I er ejet 90 procent af Addtech og tænker "
         "langsigtet, og koncernens mål om overskudsvækst over 15 procent er det "
         "mål, min portefølje-review skal levere imod. Kvartalsvis gennemgår jeg "
         "porteføljen med produktcheferne, og hvert område får en status, jeg kan "
         "forsvare over for CEO'en. I Innovation Lab tester I idéer billigt "
         "først. Den tankegang tager jeg med ind i salget: små forsøg, målbare "
         "svar, penge først når regnestykket holder.")

    h2(doc, "Pipen er teamets arbejde")
    para(doc,
         "En pipeline skal kunne ses af hele teamet mandag morgen. Jeg lægger den "
         "i ét fælles system med CRM, én fælles definition på en kvalificeret "
         "mulighed og en ugentlig gennemgang på en halv time, hvor hver "
         "mulighed har ejer, næste skridt og dato. Salgsledelse, "
         "performanceledelse og pipeline-disciplin har jeg brugt på hold fra "
         "otte til femogtyve mand, og SAP samt rapportering har jeg haft i "
         "daglig brug siden 2017. De muligheder, der ligger i jeres øvrige "
         "forretningsområder, får samme behandling med ansvar og forventet "
         "omsætning på hver linje.")

    h2(doc, "Producenterne forhandles i årshjul")
    para(doc,
         "Internationale producenter og langvarige relationer er hjertet i en "
         "teknisk handelsvirksomhed. Jeg plejer dem systematisk: en "
         "forhandlingskalender pr. ti største producent med pris, volumen, "
         "sortiment, responstid og kontraktudløb, og hvert møde har et mål "
         "skrevet ned, inden det begynder. International leverandørdialog, "
         "indkøb og forhandling af ydelser har jeg i praksis, "
         "ligesom jeg har stået for styring af eksterne rådgivere efter ABR 18. "
         "I skaber uformelle, ligeværdige og langvarige relationer med kunder og "
         "leverandører, og det er samme måde, jeg plejer en portefølje på. "
         "Partnerskabsaftalerne måles begge veje: fælles pipeline, antal "
         "kampagner og aftalt leveringstid. Når I skriver, at bæredygtighed er "
         "en forretningskritisk forudsætning, hører leverandør-adfærdskodekset "
         "og CO2-kravene med ind i samme forhandling.")

    h2(doc, "Specialisterne får mål i første uge")
    para(doc,
         "Klare mål, tydelige forventninger og konsekvent opfølgning er den del "
         "af ledelsen, jeg lægger først. I uge ét tager jeg 1:1 med hver person "
         "i teamet: hvad de sidder med nu, hvad de skal kunne om et år, og hvor "
         "de selv oplever, at det går langsomt. Målene skrives ned samme dag, "
         "halvårlig MUS følger, og opfølgningen kører hver fjortende dag i det "
         "samme format, så ingen skal gætte på, hvor de står.")
    para(doc,
         "I beskriver jeres folk som teknisk stærke, nysgerrige og selvmotiverende "
         "medarbejdere. Den type får mest ud af en leder, der er klar på målet "
         "og lader fagligheden styre vejen. Jeg har ledet 5 elektrikere og 3 "
         "lærlinge, et 14-mands entrepriseteam, 25 specialister i tværfaglig "
         "ledelse og 12 mand i et værksted, og situationsbestemt ledelse er mit "
         "faste redskab til at vælge formen: en ny KAM får mere retning, en "
         "erfaren produktchef får mere råderum. Når en medarbejder ikke "
         "leverer, tages samtalen tidligt, med adfærd knyttet til opgaven og en "
         "plan, begge parter kan stå inde for. Sammen med HR lægges en "
         "udviklingsplan pr. specialist, så kompetencerne rammer de segmenter, I "
         "vil vokse i. Og når to fag er uenige om en løsning, kommer begge "
         "parters tal ind i rummet, og vi beslutter på det fælles grundlag.")

    h2(doc, "Snitfladen mellem salg, produkt og teknik får en ejer")
    para(doc,
         "Salg, produktledelse og tekniske funktioner er ofte tre stærke hold "
         "med hver sin kalender. Jeg samler dem i ét månedligt møde med fast "
         "dagsorden: tre kunder, to produkter, én flaskehals, og alle beslutninger "
         "skrives ned med RACI, så det er tydeligt, hvem der bestemmer hvad. "
         "Erfaringen kommer fra matrixledelsen mellem ELOHVAC og Data Power, hvor "
         "to organisationer delte tid og prioritering gennem én samlet plan, og "
         "fra Novo Nordisk, hvor 25 specialister i engineering, indkøb "
         "og anlæg holdt 37 projekter i fremdrift. Divisionens aktiviteter skal "
         "understøtte Følsgaards overordnede strategi, så koncernmålene ligger i "
         "samme dashboard: overskudsvækst, bæredygtighed og de fem områder, I "
         "selv arbejder med.")

    h2(doc, "Nøglekunderne får hver sin plan")
    para(doc,
         "Strategisk Key Account Management betyder konkret, at de tyve største "
         "kunder hver får én side: mål for samarbejdet, pipeline, næste skridt "
         "og hvem der ejer relationen. Jeg segmenterer på vækst, margin og "
         "relationsstyrke inden for de første tredive dage, og salget føres som "
         "rådgivning med TCO for øje, for det er jeres eget argument over for "
         "kunderne. Teknisk løsningssalg har jeg levet af gennem tilbud og "
         "beregning, nysalg og udvikling af kunderelationer, og salg gennem "
         "forhandlere og kæder, hvor man sjældent selv ser slutbrugerne. De "
         "største kunder tager jeg med på møderne de første to måneder, side om "
         "side med specialisten, indtil relationen er delt.")

    h2(doc, "Kabelviden lukkes på tre uger")
    para(doc,
         "Opslaget nævner erfaring fra kabelindustrien, elektriske komponenter, "
         "industriel distribution, connectivity, telecom eller datacenter som "
         "en fordel. I skriver også, at jeg kan komme fra en international "
         "producent, en teknisk distributør eller en specialiseret teknisk "
         "handelsvirksomhed. Jeg kommer med teknisk salg, internt salg og "
         "fuldt P&L i bagagen, og den type miljø kender jeg fra begge sider af "
         "bordet. Naboområderne kender jeg i forvejen: "
         "datacenter-infrastruktur med "
         "UPS, batterier, EPMS og DCIM, MV/HV-stationer, fiber, tavler og "
         "styring samt el- og ventilationsanlæg i drift. Den viden skal omsættes "
         "til jeres sortiment hurtigt. Uge 1 til 3 går med gennemgang af kabler, "
         "Cable Management, connectivity og fibernet sammen med produktcheferne "
         "og den tekniske manager, derefter kundemøder parvis med specialisterne. "
         "Efter 90 dage har jeg ti kundemøder pr. segment bag mig og kan "
         "forklare sortimentet over for en indkøber uden noter foran mig.")

    h2(doc, "CO2-tallet skal stå i tilbuddet")
    para(doc,
         "I har sat en tydelig retning mod 2030, og den retning skal kunne ses i "
         "tilbuddene. Jeg vil lægge TCO og CO2 ind som faste felter i "
         "tilbudsskabelonen, så drift og udledning kan sammenlignes med prisen i "
         "samme regnestykke. Metoden er prøvet før: et PDCA-program i Novo "
         "Nordisk gav 40 procent lavere energiomkostninger, og erfaringen med "
         "ISO 14001 fortæller mig, hvilke tal der skal til for at holde. "
         "Opfølgningen på leverandør-adfærdskodekset følger med ind i "
         "forhandlingerne, på samme måde som jeg har fulgt op på serviceaftaler "
         "med responstid og kvalitet som KPI.")

    h2(doc, "De første 90 dage")
    para(doc,
         "Første uge står der 1:1 med alle i teamet, fælles pipeline-definition "
         "og sortimentgennemgang, og budget, pipeline og top-50 kunder samles i "
         "ét dashboard. Ved dag 30 er målene skriftlige for hver person, top-20 "
         "kunder segmenteret, tilbudsskabelonen med TCO og CO2 i brug, og de "
         "nuværende produktområder scoret på vækst, margin og strategisk "
         "pasning. På dag 60 kører forhandlingskalenderen for de ti største "
         "producenter, det første snitflademøde med salg, produkt og teknik er "
         "afholdt, og første forecast-rulning er gennemgået med forklaring på "
         "hver afvigelse. Efter 90 dage ligger portefølje-review nummer ét med "
         "produktcheferne, ti kundemøder pr. segment og koncernmålene i "
         "dashboardet, så divisionens fremdrift kan ses sammen med resten af "
         "Følsgaard.")
    para(doc,
         "Ingenting af det her er en hensigt. Det er en plan, jeg kan følge fra "
         "mandag.", after=8)

    para(doc,
         "I skriver, at det giver mere ansvar, mere frihed og højere "
         "forventninger. »Mere ansvar. Mere frihed. Højere forventninger.« står "
         "der i opslaget, og det er den type mandat, jeg leder bedst i. I vægter "
         "nysgerrighed, professionalisme og initiativ, og jeg tager gerne det "
         "første skridt: jeg kan komme forbi i Køge, når det passer jer.",
         after=10)

    hilsen = para(doc, "Med venlig hilsen", after=0, before=6)
    _keep_next(hilsen)
    para(doc, NAME, after=10, bold=True)

    # --------------------------------------------------- SIDESKIFT + CV
    brk = doc.add_paragraph()
    brk.add_run().add_break(WD_BREAK.PAGE)

    name_block(doc, contact=CONTACT_CV)
    h1(doc, "Profil")
    para(doc,
         "Jeg tager det fulde kommercielle ansvar for en division som Cables & "
         "Telecom: omsætning, dækningsbidrag, budget og forecast med opfølgning "
         "hver måned og ét dashboard, der viser det hele. Jeg har ledet hold fra "
         "8 til 25 mand gennem mål, 1:1 og konsekvent opfølgning og bygger selv "
         "de modeller, priser og investeringer skal besluttes ud fra. "
         "Baggrunden er teknisk B2B med fuldt P&L, akkord, forhandling med "
         "leverandører og international leverandørdialog.")

    h1(doc, "Opgaver og løsninger")
    bullet(doc,
           "Skabe lønsom vækst med ansvar for omsætning, dækningsbidrag og "
           "lønsomhed samt budgettering, forecasting og systematisk opfølgning. "
           "Løsningen er et månedligt vækst- og DB-board: budget mod virkelighed "
           "pr. segment og produktfamilie, rullende tolv-månedersforecast og en "
           "forklaring på hver afvigelse. Første leverance er et "
           "Power BI-dashboard i Python med Claude Code som sparringspartner. "
           "Grundlaget er fuldt P&L-ansvar i egne selskaber, månedsrapportering "
           "i Novo Nordisk og forecast i daglig brug.")
    bullet(doc,
           "Udvikle strategi og forretning: identificere nye vækstmuligheder, "
           "udvikle eksisterende markeder og kundesegmenter og vurdere nye "
           "produktområder, teknologier og leverandørpartnerskaber. Hvert nyt "
           "område får en investeringscase med NPV, IRR, scenarier og "
           "følsomhedsanalyse, før penge bruges: hvad der skal være sandt i "
           "volumen, margin og leveringstid. Kvartalsvis portefølje-review med "
           "produktcheferne giver hver status: byg, vent eller stop. Erfaringen "
           "er produktporteføljen i ARJ med roadmap, forretningscases og "
           "investeringsbeslutninger samt 37 CAPEX-projekter af 2 til 10 mio. kr.")
    bullet(doc,
           "Styrke organisationen med strategier og taktiske planer i tæt "
           "samspil med teamet, styrke den samlede pipeline og skabe nye "
           "muligheder eksternt og på tværs af virksomhedens øvrige "
           "forretningsområder. Fælles pipeline i ét system med CRM, én "
           "definition på en kvalificeret mulighed og ugentlig halvtimes "
           "gennemgang med ejer, næste skridt og dato pr. mulighed. Hver KAM "
           "får en kvartalsplan med mål og forventninger skriftligt, og "
           "mulighederne i de øvrige forretningsområder ligger på én liste med "
           "ansvar og forventet omsætning. Bygger på salgsledelse med teamledere "
           "og performanceledelse samt CRM, pipeline og forecast.")
    bullet(doc,
           "Pleje strategiske relationer til internationale producenter, "
           "gennemføre kommercielle forhandlinger og partnerskabsaftaler og "
           "styrke samarbejdet med større kunder. Forhandlingskalender pr. ti "
           "største producent med pris, volumen, sortiment, responstid og "
           "kontraktudløb, og hvert møde har et mål skrevet ned på forhånd. "
           "Partnerskabsaftaler får gensidige måltal: fælles pipeline, antal "
           "kampagner og aftalt leveringstid. Dokumenteret international "
           "leverandørdialog, indkøb og forhandling af ydelser, styring af "
           "rådgivere efter ABR 18 og erfaring med større kunder.")
    bullet(doc,
           "Lede og udvikle medarbejdere med klare mål, tydelige forventninger, "
           "konsekvent opfølgning og kompetenceudvikling i tæt samarbejde med "
           "HR. 1:1 hver fjortende dag med skriftlige mål, halvårlig MUS, "
           "udviklingsplan pr. specialist, og situationsbestemt ledelse til at "
           "vælge formen pr. opgave. Når en medarbejder ikke leverer, tages "
           "samtalen tidligt med adfærd knyttet til opgaven og en fælles plan. "
           "Erfaring fra 5 elektrikere og 3 lærlinge, 14-mands team, 25 "
           "specialister og 12 mand i værksted.")
    bullet(doc,
           "Skabe sammenhæng mellem salg, produktledelse og tekniske funktioner "
           "og understøtte Følsgaards overordnede strategi. Månedligt "
           "snitflademøde med fast dagsorden: tre kunder, to produkter, én "
           "flaskehals, og beslutninger skrives ned i RACI. Koncernmålene om "
           "overskudsvækst og bæredygtighed ligger i samme dashboard, så "
           "divisionens fremdrift kan ses med resten af Følsgaard. Bygger på "
           "matrixledelse mellem to sideløbende organisationer og tværfaglig "
           "ledelse af 25 specialister.")
    bullet(doc,
           "Solid ledererfaring fra en teknisk eller kommerciel "
           "forretningsenhed med dokumenteret ansvar for salgsresultater, "
           "budgetter, indtjening og kommercielle resultater. Fuldt "
           "P&L-ansvar i ELOHVAC og Data Power "
           "med tilbud, beregning, materialestyring og opgørelse, og akkordbreve, "
           "opmåling og regulering i hverdagen. Månedsrapporter til ledelse og "
           "bygherre i Novo Nordisk, SAP til økonomi, aktiv og omkostning i "
           "daglig brug. Dækningsgrad følges pr. tilbud, så salg og udførelse "
           "hænger sammen i samme tal.")
    bullet(doc,
           "Stærk baggrund i teknisk B2B med teknisk løsningssalg og strategisk "
           "Key Account Management. Top-20 kunder segmenteres på vækst, margin og "
           "relationsstyrke inden for tredive dage, og hver får én side med "
           "mål, pipeline, næste skridt og relationsejer. Salget føres som "
           "rådgivning med TCO for øje, som I selv argumenterer med. Grundlaget "
           "er tilbud og beregning, nysalg og udvikling af kunderelationer samt "
           "salg gennem forhandlere og kæder.")
    bullet(doc,
           "Få resultater gennem andre, udvikle specialister og håndtere "
           "performanceudfordringer professionelt som en reel leder frem for en "
           "dygtig sælger med en ledertitel. Målene ejes af medarbejderen, "
           "opfølgningen af mig, og feedbacken følger et fast format, hvor "
           "adfærd knyttes til opgaven. Tekniske uenigheder løses med begge "
           "parters tal ind i rummet og én beslutning. Prøvet på hold fra otte "
           "til femogtyve mand siden ARJ i 2003.")
    bullet(doc,
           "Kommercielt ambitiøs, strategisk tænkende og beslutningsdygtig med "
           "evnen til at skelne mellem interessante muligheder og kommercielt "
           "attraktive investeringer. Opslaget beder om en beslutningsdygtig "
           "leder; i praksis er beslutningen klar, når casen ligger der: "
           "scenarierne er regnet, risikoen er navngivet, og et nej står lige "
           "så skriftligt som et ja. Muligheder uden dækningsgrad eller "
           "strategisk pasning falder for de kriterier, jeg lægger frem, inden "
           "teamet bruger tid på dem.")
    bullet(doc,
           "Struktureret og analytisk, relationsskabende og tillidsvækkende, og "
           "trives med både strategiske beslutninger og operationel ledelse. "
           "Strukturen ses i årshjul, pipeline-tavler og faste møderytmer, og "
           "den analytiske del i de dashboards og modeller, jeg selv bygger. "
           "Relationerne bygges hos kunder og producenter side om side med "
           "specialisten, og aftaler, der overholdes, er den slags tillid, jeg "
           "arbejder med. Det strategiske tager jeg i portefølje og "
           "investeringscasers; det operationelle i ugens tavler, 1:1 og tilbud.")
    bullet(doc,
           "Taler og skriver dansk og engelsk på professionelt niveau. Dansk er "
           "mit modersmål, engelsk har været arbejdssprog i internationale "
           "projekter siden 2017 i skrift og til forhandlinger, og persisk er "
           "tredje modersmål. Erfaring fra kabelindustrien, elektriske "
           "komponenter, industriel distribution, connectivity, telecom eller "
           "datacenter er en fordel; jeg kommer med datacenter-infrastruktur, "
           "MV/HV, fiber og el-teknik, og med erfaring med internt salg og "
           "teknisk rådgivning fra tekniske handels- og projektmiljøer med "
           "fuldt P&L.")

    h1(doc, "Erfaring")
    job(doc, "Data Power Consultant ApS",
        "København · CTO for AI-afdelingen og elautoriseret maskinmester, "
        "ansvarlig for el-teknik og ventilation · 2024 – nu (sideløbende med "
        "ELOHVAC)")
    bullet(doc,
           "Ansvarlig for AI- og AI coding-afdelingen med 4-10 personer og for "
           "hele den el-tekniske pakke fra ELOHVAC: entreprise med fuldt "
           "P&L-ansvar, personaleledelse af 5 elektrikere og 3 lærlinge samt "
           "akkord og opmåling.")
    bullet(doc,
           "Implementering af tekniske og industrielle applikationer for kunder: "
           "kravafdækning, arkitektur, datamodel, integration mod kundens "
           "systemer og idriftsættelse, afsluttet med dokumentation og "
           "overdragelse, så kundens egen drift kunne overtage.")
    bullet(doc,
           "Kundeløsninger med LLM-API'er og AI-agenter fra proceskortlægning "
           "til produktionssat løsning, med måling på, om løsningen blev brugt "
           "i kundens hverdag.")
    bullet(doc,
           "AI-assisteret softwareudvikling som fast del af afdelingens "
           "udviklingsproces: kodegenerering, review og test med fælles "
           "standarder for, hvornår AI-output accepteres.")
    bullet(doc,
           "AI som værktøj i ledelsesarbejdet: rapportering, beslutningsoplæg "
           "og KPI-analyse med samme struktur hver gang, så beslutningsgrundlaget "
           "lå klar, når mødet startede.")
    bullet(doc,
           "Matrixledelse med én samlet plan og skriftlige aftaler for to "
           "sideløbende organisationer; ELOHVAC kørte uafbrudt gennem hele "
           "perioden.")

    job(doc, "ELOHVAC ApS",
        "København · Ejer, teknisk direktør og elautoriseret maskinmester · "
        "maj 2023 – nov. 2026 (virksomheden lukket)")
    bullet(doc,
           "Entreprise- og projektstyring med tilbud og beregning, planlægning, "
           "materialestyring, underentreprenører, KS og afleveringsdokumentation "
           "med fuldt P&L-ansvar.")
    bullet(doc,
           "Akkord og opmåling: akkordbreve, opmåling af udført arbejde, "
           "tildeling af akkord til sjak, regulering af mer- og mindrearbejde "
           "og opgørelse sammen med den, der udførte arbejdet.")
    bullet(doc,
           "Personaleledelse af 5 elektrikere og 3 lærlinge med daglig "
           "planlægning, 1:1 og MUS, arbejdsmiljøopfølgning og situationsbestemt "
           "ledelse på skiftende byggepladser.")
    bullet(doc,
           "AI-værktøjer i Python og Claude API til tilbudsberegning, "
           "tidsplaner, KS-tjeklister og KPI-dashboards: dokumenteret "
           "produktivitetsløft over 40 procent.")
    bullet(doc,
           "Sikkerhed og kvalitet med LOTO, APV og risikovurdering ved "
           "pladsopstart; nul kritiske afvigelser i serviceaftalerne.")

    job(doc, "Novo Nordisk A/S",
        "Kalundborg og Bagsværd · Senior idriftsættelsesingeniør og "
        "projektleder, elsystem · nov. 2022 – jul. 2024")
    bullet(doc,
           "37 samtidige anlægs- og CAPEX-projekter af 2 til 10 mio. kr. pr. "
           "styk: fremdrift, økonomi, risici og ressourcer sammen med "
           "engineering, indkøb og anlæg.")
    bullet(doc,
           "Tværfaglig ledelse af 25 specialister; FAT/SAT og IQ/OQ/PQ under "
           "GMP/FDA/EMA uden kritiske afvigelser ved aflevering.")
    bullet(doc,
           "40 procent lavere energiomkostninger via PDCA-program, SAP ERP til "
           "økonomi, aktiv og omkostning og månedsrapportering til ledelse og "
           "bygherre.")
    bullet(doc,
           "El-tekniske anlæg med tavler og styring, UPS, ABA/ABV og PDS; "
           "fejlfinding med A3, 5xHvorfor og Ishikawa.")

    job(doc, "Ventek-Air",
        "København · Projekt- og værkstedsleder · jan. 2022 – nov. 2022")
    bullet(doc,
           "11 samtidige anlægsprojekter af 2 til 10 mio. kr. fra specifikation "
           "til formel aflevering med daglig ledelse af et 14-mands team og "
           "styring af kapacitet og fremdrift.")
    bullet(doc,
           "Ledelse af 14 mand i ventilationsprojekter med IT-systemer til "
           "opgavestyring og fakturering i hverdagen.")
    bullet(doc,
           "Udbud og tilbud, underentreprenører, aftalegrundlag, "
           "sikkerhedsdokumentation og afleveringspakker; daglige tavlemøder og "
           "flaskehalsanalyser.")

    job(doc, "Biofos (Lynetten)",
        "København · Vedligeholdelses- og driftsleder · aug. 2017 – jan. 2022")
    bullet(doc,
           "Kritisk el- og mekanisk drift 24/7 med pumper, HVAC, "
           "højspændingstavler og SCADA: oppetid, forebyggende vedligehold og "
           "akut fejlfinding.")
    bullet(doc,
           "5S, Standard Work og PDCA på værksted og lager med reservedelsflow "
           "og lagerstyring.")
    bullet(doc,
           "Skifteholdsdrift med sikkerhedsdisciplin: LOTO, risikovurdering, "
           "APV og nærved-hændelser.")

    job(doc, "ARJ Engineering",
        "Teheran · Elektromekaniker og produktionsteamleder · dec. 2003 – "
        "mar. 2010")
    bullet(doc,
           "Ledelse af 12 teknikere, montører og ingeniører i maskinværksted "
           "med vagtplanlægning, materialestyring og målstyring.")
    bullet(doc,
           "Produktportefølje for en produktionslinje med elektromotorer, "
           "pumper og dykpumper: roadmap, forretningscases, pris og margin samt "
           "investeringsbeslutninger gennem hele livscyklussen.")
    bullet(doc,
           "Fejldiagnose og reparation af industrielle el- og mekaniske anlæg "
           "med rodårsagsanalyse og korrigerende handlinger.")

    h1(doc, "Uddannelse")
    bullet(doc,
           "Elautoriseret maskinmester (LV/MV/HV) · Sikkerhedsstyrelsen · maj "
           "2023")
    bullet(doc,
           "B.Tech (EQF6), teknologiledelse og maskinteknik · Copenhagen School "
           "of Marine Engineering & Technology Management · 2017–2022 · "
           "karakter 7,6/12")
    bullet(doc,
           "El- og maskinteknisk design, elteknik (EQF6) · Tehran Technical "
           "University · januar 1999 – december 2003")
    bullet(doc,
           "Køleteknik og klimaanlæg (AMU) · Mercantec · 2021")
    bullet(doc,
           "HF med matematik og fysik · VUC · 2012–2017")
    bullet(doc,
           "STCW: vagt i maskinrummet, udpegede sikkerhedsopgaver, "
           "skibssikkerhedsofficer, sikkerhedsbevidsthed og tankskib · "
           "Søfartsstyrelsen · 2021–2023")
    bullet(doc,
           "PRINCE2: certificeret projektleder · AXELOS/PeopleCert")

    h1(doc, "Kompetencer")
    h2(doc, "Ledelse og metoder")
    para(doc,
         "Situationsbestemt ledelse (SLII) · MUS og 1:1 · GROW · SBI · OKR · "
         "RACI · matrixledelse · kompetencematricer · tavlemøder · Gemba · "
         "30-60-90-dages plan · Lean · Six Sigma · DMAIC · 5S · PDCA · VSM · "
         "A3 · Kaizen · Standard Work · SMED · TPM · PRINCE2", after=4)
    h2(doc, "Teknisk")
    para(doc,
         "El-tekniske anlæg · tavler og styring · ABA og ABV · UPS · PDS · "
         "MV/HV-stationer · datacenter-infrastruktur (UPS, batterier, EPMS og "
         "DCIM) · fiber · ventilation og klima · akkord og opmåling · AB 18 · "
         "KS · SAP ERP · ISO 14001 og ISO 45001 · LOTO og APV · HAZID, HAZOP "
         "og FMEA", after=4)
    h2(doc, "Digital og AI")
    para(doc,
         "CTO for AI-afdelingen · Claude Code og Claude API · Python · "
         "LLM-API'er og AI-agenter · prompt- og agentdesign · Power BI · Excel "
         "og Power Query · SQL · investeringsmodeller (NPV, IRR, scenarier og "
         "følsomhed) · DCF · Monte Carlo-simulering · automatiseret rapportering "
         "og KPI-dashboards", after=4)
    h2(doc, "Sprog")
    para(doc,
         "Dansk (modersmål) · Engelsk (professionelt) · Persisk (modersmål)",
         after=4)

    # Dokumentegenskaber
    cp = doc.core_properties
    cp.title = "Ansøgning: Head of Cables & Telecom · Hans Følsgaard A/S"
    cp.author = "Shahram Ajloo"
    cp.subject = "Ansøgning og CV"
    cp.keywords = ("Head of Cables & Telecom; Hans Følsgaard; lønsom vækst; "
                   "pipeline; teknisk B2B; Key Account Management")

    doc.save(path)
    print("skrevet:", path)


if __name__ == "__main__":
    build(OUT)
