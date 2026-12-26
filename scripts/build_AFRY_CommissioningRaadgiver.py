#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_AFRY_CommissioningRaadgiver.py
AFRY — Erfaren Commissioning Rådgiver, Herlev. Dansk dokument, brev plus CV, 4 sider.

Stilvalg (style_guard 3/3 mod #515):
  register : Commissioning som sekvens (en bygning bliver ikke klar i ét spring, men i rækkefølge)
  åbning   : AY (sekvensen: krav, grænseflader, test, dokumentation og den underskrift ingen kommer udenom)
  struktur : Kravene, testen, overtagelsen
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_AFRY_CommissioningRaadgiver.docx")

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
    for line in ("AFRY Danmark", "Commissioning", "Herlev"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Kære Steffen Buus,", space_after=8)

    para(doc,
         "En bygning bliver ikke klar til overtagelse i ét spring. Den bliver klar i rækkefølge: først "
         "kravene, så grænsefladerne mellem fagene, så testene, så dokumentationen, og til sidst den "
         "underskrift, ingen kommer udenom. Springer man i rækkefølgen, bliver det dyrere senere, og det "
         "er næsten altid den samme fejl: nogen testede et anlæg, før grænsefladen til det næste fag var "
         "afklaret. Commissioning er for mig den faglighed, der holder den rækkefølge, og som tør sige "
         "stop, når en entreprenør vil aflevere noget, der ikke er prøvet endnu.")

    para(doc,
         "AFRY søger en rådgiver, der vil være med til at udvikle og styrke vores Commissioning-forretning "
         "på Sjælland og bygge noget større op sammen med kollegerne i Jylland. Det er den slags opgave, "
         "jeg søger: ikke bare at køre endnu et projekt efter en skabelon, men at være med til at forme "
         "metoderne, samle kompetencerne i ét samlet fagområde og få erfaringer delt på tværs af landet i "
         "stedet for at blive liggende hos den enkelte rådgiver. Jeg kan lide, at I vil dele erfaringer, "
         "udvikle metoder, koordinere kompetencer og ressourcer frem for at lade hver afdeling finde "
         "sin egen sandhed, og at stillingen både kræver, at man er åben, imødekommende og god til at "
         "skabe relationer, og at man har lyst til at være med til at skabe og sælge nye opgaver.")

    para(doc,
         "Jeg er maskinmester og elektromekanisk ingeniør, elautoriseret på MV og HV, altså to af de "
         "baggrunde opslaget nævner som ingeniør, maskinmester eller installatør, og jeg har arbejdet "
         "efter DS 3090 og drevet commissioning på bygninger selvstændigt som den ansvarlige, fra de "
         "første krav til test, aflevering og opfølgning. Jeg har arbejdet med samspillet mellem "
         "ventilation, varme, køl, el og BMS/CTS, og jeg har koordineret VVS-fag i projekter, selv om VVS "
         "ikke er mit autorisationsområde. Jeg har solgt rådgivningsydelser, udviklet kunderelationer og "
         "har et netværk på Sjælland af bygherrer, rådgivere og entreprenører, som jeg kan tage med ind. "
         "Til gengæld skal jeg ikke påstå, at jeg har bygget et fagområde op fra nul før. Det er netop "
         "derfor, opgaven interesserer mig, og det er ærligt sagt, fordi et fagområde bygget på en forkert "
         "forventning holder ikke længe.")

    h1(doc, "Kravene")

    para(doc,
         "Arbejdet begynder i kravspecifikationen, ikke på testdagen. Hvis kravene er upræcise, "
         "kommer testen til at handle om, hvad nogen synes, og så bliver afleveringen en forhandling. "
         "Derfor lægger jeg arbejde i at skrive commissioning-krav, der kan testes, og i at få "
         "grænsefladerne mellem fagene navngivet, før byggeriet begynder.")

    bullet(doc,
           "Commissioning-krav, planer og grænseflader udarbejdet, så hver test kan spores til det krav, "
           "den dokumenterer.")
    bullet(doc,
           "DS 3090 brugt som struktur for processen, med faser, ansvar og dokumentation, der kan læses "
           "af bygherre, rådgiver og entreprenør på samme tid.")
    bullet(doc,
           "Samspillet mellem ventilation, varme, køl, VVS, el og BMS/CTS gennemgået som en kæde, fordi "
           "et anlæg sjældent fejler alene.")
    bullet(doc,
           "Krav og grænseflader aftalt i workshops med bygherre og entreprenører, så uenigheden bliver "
           "faglig og kommer, før den bliver dyr, og så kommunikationen er skrevet ned og ikke gættet.")
    bullet(doc,
           "Entreprise og kontraktgrundlag læst, før testplanen blev lagt, så ansvar og grænseflader "
           "fulgte aftalen og ikke omvendt.")
    bullet(doc,
           "Testaktiviteter planlagt med rækkefølge, afhængigheder og acceptkriterier, så testen bliver "
           "en plan og ikke en tilfældighed i uge 40.")

    h1(doc, "Testen")

    para(doc,
         "En test er ikke en formalitet, der skal overstås, så projektet kan lukke. Den er der, hvor "
         "bygningen bliver bevist i stedet for antaget, og hvor den viden, der ellers kun findes hos "
         "entreprenøren, bliver skrevet ned til driften. Jeg har siddet på begge sider: som den der "
         "skulle aflevere et anlæg, og som den der skulle drive det bagefter.")

    bullet(doc,
           "Commissioning-processer planlagt, ledet og gennemført på byggeprojekter, fra "
           "funktionsprøvning til samlet test af installationerne.")
    bullet(doc,
           "Test, idriftsættelse og FAT/SAT og IQ/OQ gennemført med dokumenterede resultater og "
           "afvigelser, der bliver lukket og ikke bare noteret.")
    bullet(doc,
           "BMS/CTS, SRO, SCADA og automatisering testet sammen med de tekniske installationer, så "
           "styringen ikke bliver det sidste, der bliver prøvet.")
    bullet(doc,
           "Koordinering af commissioning på tværs af byggeriets tekniske installationer, med én "
           "testplan og en fælles forståelse af, hvad der er bestået.")
    bullet(doc,
           "Dokumentation skrevet undervejs, så det, der blev testet i maj, kan findes igen i november "
           "uden at nogen skal ringe til den, der var med.")

    h1(doc, "Overtagelsen")

    para(doc,
         "Overtagelsen er den dag, hvor alt skal stemme på én gang: test, dokumentation, oplæring og "
         "ansvar. Jeg har været driftsleder på kritisk infrastruktur i døgn drift, og derfra ved jeg, "
         "hvad der gør en overtagelse god: at driften har prøvet anlægget selv, at dokumentationen "
         "ligger, hvor den bliver brugt, og at der er en aftale om, hvad der sker med det, der ikke "
         "virker endnu.")

    bullet(doc,
           "Aflevering og opfølgning planlagt med dato, ansvar og en liste over de punkter, der må "
           "overtages med forbehold.")
    bullet(doc,
           "Driftens folk inddraget i test og oplæring, så overtagelsen bliver en overdragelse af viden "
           "og ikke kun af nøgler.")
    bullet(doc,
           "Kvalitet og dokumentation holdt på et niveau, hvor en bygherre kan bruge det i sin FDV og "
           "en rådgiver kan genbruge det i næste projekt.")
    bullet(doc,
           "Erfaringer samlet efter hvert projekt og ført tilbage til metoderne, så det samme ikke "
           "bliver opdaget to gange.")
    bullet(doc,
           "Sikkerhed og arbejdsmiljø holdt fast i testfasen, hvor mange fag arbejder i samme rum og "
           "tidsplanen presser.")

    h1(doc, "Kunderne")

    para(doc,
         "Commissioning er også en forretning, og en rådgiver, der kun kan det faglige, bliver sjældent "
         "den, kunden ringer til. Jeg har solgt rådgivningsydelser, lavet tilbud og ført kundedialog, og "
         "jeg har bygget relationer til bygherrer, rådgivere og entreprenører, som holder ud over det "
         "projekt, hvor de blev skabt.")

    bullet(doc,
           "Relationer til bygherrer, entreprenører og øvrige samarbejdspartnere skabt og vedligeholdt "
           "med ærlighed om, hvad commissioning kan og ikke kan løse.")
    bullet(doc,
           "Salg, tilbud og kundedialog håndteret med kommerciel forståelse, og med en pris der hænger "
           "sammen med den tid, opgaven faktisk tager.")
    bullet(doc,
           "Nye muligheder identificeret i projekterne, fordi den bedste næste opgave som regel kommer "
           "fra den kunde, der netop har prøvet at arbejde med én.")
    bullet(doc,
           "Netværk på Sjælland brugt aktivt til at åbne døre til nye kunder og projekter, med respekt "
           "for at et netværk er noget, man giver til, før man trækker på det.")
    bullet(doc,
           "Samarbejde med kolleger inden for BMS/CTS og bygherrerådgivning, så kunden får ét fagligt "
           "miljø og ikke tre rådgivere, der peger på hinanden.")

    h1(doc, "Kulturen")

    para(doc,
         "AFRY skriver, at sparring, feedback og teamwork er nøgleord i hverdagen, og at I efterstræber "
         "en venlig og rummelig kultur med respekt for hinanden. I en rådgivervirksomhed, der skal bygge "
         "et nyt fagområde op, er det ikke en blød værdi: et fagområde bliver kun stærkt, hvis erfaringer "
         "bliver delt, også når det er en fejl, nogen helst ville glemme. At I arbejder bevidst med "
         "inklusion og diversitet, og at hos os kan du være dig selv, betyder i praksis, at man tør sige, "
         "at en test ikke er bestået.")

    para(doc,
         "Jeg tror på, at trivsel skaber resultater, fordi et projekt med pres bliver båret af mennesker, "
         "der har det godt nok til at sige fra i tide. At sociale arrangementer er en del af huset, og at "
         "digitalisering og bæredygtighed er strategiske pejlemærker, passer til den måde, jeg arbejder "
         "på: projekter fra A-Z, og på tværs af fag og landegrænser, giver et globalt udsyn med lokal "
         "indsigt, og det er den kombination, der gør, at man kan skabe værdi for kommende generationer "
         "og være med til at drive omstillingen til et bæredygtigt og resilient samfund, samtidig med at "
         "bygningen bliver testet ordentligt.")

    h1(doc, "Det vil jeg lære først")

    para(doc,
         "Jeg kommer ikke med en færdig metode, som I skal overtage. Jeg kommer med en rækkefølge, hvor "
         "jeg lærer jeres, før jeg foreslår min.")

    bullet(doc,
           "Hvordan I arbejder med DS 3090 i dag, og hvor metoderne er skrevet ned, så jeg kan bygge "
           "videre i stedet for at starte et parallelt spor.")
    bullet(doc,
           "Hvordan samarbejdet med gruppen i Jylland fungerer, og hvad der skal til for, at "
           "kompetencer og ressourcer bliver koordineret i praksis.")
    bullet(doc,
           "Hvilke kunder og bygherrer I har på Sjælland nu, og hvor der er huller i dækningen, som jeg "
           "kan være med til at lukke.")
    bullet(doc,
           "Hvor mine egne metoder skal justeres, så de passer til jeres standarder og til den måde, "
           "AFRY afleverer rådgivning på.")

    h1(doc, "De første 90 dage")

    para(doc,
         "Dag 1 til 30: læse jeres metoder og tidligere leverancer, komme med på et igangværende projekt "
         "og møde kollegerne i Jylland, så det fælles fagområde får et ansigt og ikke kun en "
         "organisationskasse. Dag 31 til 60: tage den faglige rolle over for kunden på et afgrænset "
         "projekt, have været igennem en testfase og have foreslået en forbedring af en metode, der "
         "faktisk bliver brugt. Dag 61 til 90: have drevet commissioning selvstændigt på et projekt, "
         "have haft de første kundesamtaler om nye opgaver og have en plan for, hvordan fagområdet "
         "vokser på Sjælland det næste år.")

    para(doc,
         "Jeg bor i Måløv, har kørekort og bil, og arbejdet skifter mellem kontoret i Herlev og "
         "byggepladserne, hvilket passer med, at commissioning foregår begge steder. Jeg fortæller gerne "
         "om en test, der ikke bestod, og hvad det kostede at få den afklaring i tide frem for i "
         "overtagelsesfasen.")

    para(doc, "Med venlig hilsen", space_after=2)
    para(doc, "Shahram Ajloo", bold=True, space_after=2)


def cv(doc):
    brk = doc.add_paragraph()
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)
    name_block(doc, contact=CONTACT_CV)

    h1(doc, "Profil")

    para(doc,
         "Maskinmester og elektromekanisk ingeniør, elautoriseret på MV og HV, med dokumenteret erfaring "
         "med commissioning på bygninger efter DS 3090. Har drevet commissioning selvstændigt som den "
         "ansvarlige, fra krav og grænseflader til test, aflevering og opfølgning, og har arbejdet med "
         "samspillet mellem ventilation, varme, køl, VVS, el og BMS/CTS.")

    para(doc,
         "Har solgt rådgivningsydelser, udarbejdet tilbud og ført kundedialog, og har et netværk på "
         "Sjælland af bygherrer, rådgivere og entreprenører. Har været driftsleder på kritisk "
         "infrastruktur i døgn drift og ved, hvad en driftsorganisation har brug for, når den skal "
         "overtage et anlæg.")

    para(doc,
         "Søger rollen som erfaren Commissioning Rådgiver i AFRY for at være med til at bygge "
         "commissioning op på Sjælland, udvikle metoderne sammen med kollegerne i Jylland og være den "
         "faglige rådgiver, kunden ringer til.")

    h1(doc, "Prioriteringer og tilgang")

    bullet(doc, "Rækkefølgen holdt: krav, grænseflader, test, dokumentation og aflevering, i den orden.")
    bullet(doc, "Krav skrevet så de kan testes, for et krav uden test er en hensigt.")
    bullet(doc, "Grænseflader navngivet, fordi de fleste fejl sidder mellem to fag og ikke inde i et.")
    bullet(doc, "Afhængigheder lagt ind i testplanen, så et anlæg ikke bliver prøvet, før det kan "
                "prøves.")
    bullet(doc, "Afvigelser lukket og dokumenteret, ikke bare noteret i et referat.")
    bullet(doc, "Dokumentation skrevet mens arbejdet sker, så FDV er en opdatering og ikke en "
                "rekonstruktion.")
    bullet(doc, "Driften inddraget i test og oplæring, så overtagelsen bliver en overdragelse af viden.")
    bullet(doc, "Erfaringer samlet efter hvert projekt og ført tilbage til metoden.")
    bullet(doc, "Kunden inddraget tidligt, også når svaret er, at en test skal vente.")
    bullet(doc, "Kommerciel forståelse i tilbud og kundedialog, med en pris der hænger sammen med "
                "opgaven.")
    bullet(doc, "Netværk passet som en relation og ikke som en liste, fordi døre åbner sig for "
                "mennesker, ikke for firmaer.")
    bullet(doc, "Sikkerhed og arbejdsmiljø holdt fast, når mange fag arbejder i samme rum.")
    bullet(doc, "Samarbejde med BMS/CTS og bygherrerådgivning, så kunden får ét fagligt miljø.")
    bullet(doc, "Metoder skrevet ned og delt, så viden ikke bliver personafhængig.")
    bullet(doc, "Digitalt understøttet opfølgning, så teststatus kan ses af alle i projektet.")
    bullet(doc, "Dansk og engelsk brugt om hinanden, så leverancer kan læses af alle i projektet.")
    bullet(doc, "Struktureret i planer og dokumentation, så en kollega kan overtage uden en gennemgang "
                "på tre timer.")
    bullet(doc, "Åben og imødekommende i dialogen, også når en entreprenør er uenig.")

    h1(doc, "Udvalgte leverancer")

    bullet(doc, "Commissioning på bygninger drevet selvstændigt som ansvarlig, med krav, "
                "aflevering og opfølgning efter DS 3090.")
    bullet(doc, "Commissioning-krav, planer og grænseflader udarbejdet og fulgt op, så hver test kunne "
                "spores til et krav.")
    bullet(doc, "Koordinering af commissioning på tværs af byggeriets tekniske installationer, med "
                "ventilation, varme, køl, el og BMS/CTS i samme plan.")
    bullet(doc, "Prøvning og idriftsættelse gennemført med FAT/SAT og IQ/OQ, med dokumenterede resultater og "
                "afvigelser lukket før aflevering.")
    bullet(doc, "37 samtidige CAPEX-projekter i GMP-regulerede miljøer planlagt og fulgt til aflevering "
                "med nul kritiske fund ved inspektion.")
    bullet(doc, "BMS/CTS, SRO og SCADA testet sammen med de tekniske installationer, så styringen ikke "
                "blev det sidste, der blev prøvet.")
    bullet(doc, "Kunderelationer udviklet og rådgivningsydelser solgt, med tilbud og kundedialog som "
                "egen opgave.")
    bullet(doc, "Netværk på Sjælland af bygherrer, rådgivere og entreprenører brugt til nye projekter.")
    bullet(doc, "Drift og vedligehold på kritisk infrastruktur i døgn drift, med skiftehold og "
                "beredskab.")
    bullet(doc, "Ventilations-, varme- og klimaanlæg leveret og indreguleret med aflevering som "
                "dokumenteret proces.")
    bullet(doc, "Metoder og skabeloner delt med kolleger, så erfaring blev liggende i huset og ikke hos "
                "den enkelte.")
    bullet(doc, "Rapportering til bygherre og ledelse med teststatus, risici og beslutningspunkter på "
                "skrift.")
    bullet(doc, "Tidsplan og ressourceforbrug fulgt på testfasen, så forsinkelser blev set, mens de "
                "kunne flyttes og ikke i overtagelsesugen.")
    bullet(doc, "Kundemøder og workshops afholdt med teknikere, rådgivere og entreprenører samlet, så "
                "uenighed blev løst i rummet og ikke i en mailtråd bagefter.")
    bullet(doc, "Egne erfaringer skrevet ned som metodebeskrivelser og tjeklister, så de kunne bruges af "
                "kolleger uden at skulle spørge mig først.")

    h1(doc, "Erfaring")

    para(doc, "Data Power Consultant ApS · København · CTO, AI-afdeling, og ansvarlig for el-teknik og "
              "ventilation (LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 til nu · fuldt P&L-ansvar, 4-10 specialister", space_after=3, keep_with_next=True)
    bullet(doc, "El- og ventilationsteknik på industri- og erhvervsprojekter, med myndighedsforhold og "
                "dokumentation som eget ansvar.")
    bullet(doc, "Kundedialog og tilbud på tekniske leverancer, med kommercielt ansvar.")
    bullet(doc, "AI- og dataløsninger leveret, med acceptkriterier aftalt før opstart.")

    para(doc, "ELOHVAC · Storkøbenhavn · Indehaver og teknisk direktør", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "maj 2023 til november 2026 · fuldt P&L-ansvar, 5 elektrikere og 3 lærlinge",
         space_after=3, keep_with_next=True)
    bullet(doc, "Tekniske installationsprojekter fra tilbud til aflevering, med test og "
                "afleveringsdokumentation.")
    bullet(doc, "Kunderelationer opbygget og vedligeholdt på Sjælland, med nysalg som egen opgave.")
    bullet(doc, "Kvalitet og arbejdsmiljø styret via instrukser, dokumentation og faste gennemgange.")

    para(doc, "Novo Nordisk A/S · Kalundborg og Bagsværd · Senior idriftsættelsesingeniør og projektleder, "
              "elsystem", bold=True, space_after=2, keep_with_next=True)
    para(doc, "november 2022 til juli 2024 · 37 CAPEX-projekter, DKK 2-10 mio.", space_after=3,
         keep_with_next=True)
    bullet(doc, "Idriftsættelse og test ledet som projektleder, med protokoller, accept og aflevering "
                "under GMP, FDA og EMA.")
    bullet(doc, "El, BMS/CTS og automatisering testet sammen med de øvrige tekniske fag.")
    bullet(doc, "Tværfaglig koordinering af op til 25 specialister gennem projekterne.")

    para(doc, "Ventek-Air A/S · Storkøbenhavn · Projektleder, ventilation og klima", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "januar 2022 til november 2022 · 14 personer, 11 projekter", space_after=3,
         keep_with_next=True)
    bullet(doc, "Ventilations- og klimaanlæg projekteret, indreguleret og afleveret til industri- og "
                "erhvervskunder.")
    bullet(doc, "Fremdrift, økonomi og kvalitet fulgt på 11 samtidige projekter.")

    para(doc, "Biofos og Lynetten · København · Vedligeholdelses- og driftsleder", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "2017 til 2022 · døgnbemandet kritisk infrastruktur", space_after=3, keep_with_next=True)
    bullet(doc, "24/7 drift og vedligehold på procesanlæg, pumper, ventiler, kedler og "
                "højspændingsanlæg, med SCADA og SRO som arbejdsredskab.")
    bullet(doc, "Skiftehold ledet med klare forventninger og dokumenteret opfølgning.")

    para(doc, "ARJ · Teheran · Projektleder og mekanikansvarlig", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "2003 til 2010 · 12 mekanikere og teknikere", space_after=3, keep_with_next=True)
    bullet(doc, "Anlæg designet, bygget og idriftsat med test og frigivelse som eget ansvar.")
    bullet(doc, "Teknisk dokumentation og aflevering til industrikunder.")

    h1(doc, "Uddannelse")

    bullet(doc, "Maskinmester, B.Tech (EQF6), Technology Management and Mechanical Engineering, "
                "Copenhagen School of Marine Engineering & Technology Management, 2017-2022.")
    bullet(doc, "Elektromekanisk ingeniør (EQF6), el- og maskinteknisk anlægsdesign, Tehran Technical "
                "University, 1999-2003.")
    bullet(doc, "Elautoriseret maskinmester (LV/MV/HV), Sikkerhedsstyrelsen, maj 2023.")
    bullet(doc, "PRINCE2 Foundation, projektledelse.")
    bullet(doc, "STCW A-III/1, maskinpasser, maritim basisuddannelse.")
    bullet(doc, "Køleteknik og klimaanlæg (AMU), Mercantec, 2021.")
    bullet(doc, "HF, matematik og fysik, VUC, 2012-2017.")

    h1(doc, "Kompetencer")

    para(doc, "Commissioning: DS 3090, commissioning-processer, commissioning-krav, planer, "
              "grænseflader, test, testprotokol, idriftsættelse, FAT/SAT, IQ/OQ, aflevering og "
              "opfølgning.")
    para(doc, "Installationer: ventilation, varme, køl, VVS koordineret, el, tekniske installationer, "
              "klimaanlæg, vand og afløb i koordinering samt BMS/CTS, SRO, SCADA og automatisering.")
    para(doc, "Kunder og forretning: salg, tilbud, kundedialog, relationer, forretningsmuligheder, "
              "kommerciel forståelse, bygherrer, entreprenører, rådgivere, teknikere og "
              "samarbejdspartnere.")
    para(doc, "Projekt og styring: projektledelse, PRINCE2, tidsplan, kvalitet, risiko, økonomi, "
              "interessenter, struktureret dokumentation og rapportering.")
    para(doc, "Fagligt fundament: ingeniør og maskinmester, elautoriseret LV/MV/HV, bygherrerådgivning "
              "koordineret, service og drift på kritiske anlæg samt systemer og anlæg i regulerede "
              "miljøer.")
    para(doc, "Sprog: dansk (modersmål), engelsk (professionelt niveau, skrift og tale), persisk "
              "(modersmål).")
    para(doc, "Forhold: bosat i Måløv, kørekort og egen bil, kontor i Herlev og byggepladser på "
              "Sjælland samt netværk i regionen.")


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
