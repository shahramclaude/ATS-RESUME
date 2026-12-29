# Stilregister — sprog, struktur og åbninger pr. ansøgning

**Formål:** forhindre at alle ansøgninger lyder ens. Bindende krav: se `master/README.md` →
*BINDENDE POLICY — VARIERET SPROG, STIL OG KULTURTILPASNING (bruger, 04.11.2026)*.

Hvert byg **starter** med at læse denne fil (hvad er brugt for nylig?) og **slutter** med at
skrive en ny linje i tabellen nederst (hvad blev brugt nu?). Valget skal desuden være kørt
gennem `scripts/style_guard.py` (se punkt 4b), før dokumentet bygges.

---

## 1. Før skrivning — kulturundersøgelse (obligatorisk, 10 minutter)

Skriv svarene ned i `master/LEDELSESVAERKTOEJER_OG_KULTUR_INTEL.md` med kilde:

1. **Mission/formål** — hvordan beskriver de selv, hvorfor de findes? (careers-site, årsrapport, "about")
2. **Værdier og ledelsesprincipper** — er der navngivne værdier, leadership principles, code of conduct?
3. **Sprogtone** — formel eller uformel? teknisk eller kommerciel? kort eller fortællende? (læs 2–3 af deres egne tekster, ikke kun opslaget)
4. **Deres egne begreber** — 5–8 ord de bruger om sig selv, kunderne, produktet, medarbejderne (fx "profitable growth", "ét Bravida", "mission-critical", "value creation")
5. **Hvad de er stolte af / presset på** — nyheder, strategi, tal de fremhæver, kriser de taler om
6. **Rollenes KPI-sprog** — hvilke mål nævnes i opslaget, og hvilke måleenheder bruger de?
7. **Kultur-signaler om ledelse** — DEIB, sikkerhed, bæredygtighed, læring, "remote/flexible", fagforening, tone om fejl

8. **Sproglig synkronisering** — hvilke **5–8 af deres egne ord** skal bære dokumentet, og hvilken
   af deres sætninger om missionen skal brevet svare på? Skriv begge dele ned, før første afsnit
   skrives. Oversæt ikke deres sprog til generisk konsulentdansk.
9. **Formen** — hvilke **seks formgreb** skal være anderledes end sidst: åbningsgreb, struktur,
   kadencer, sektionsoverskrifternes tone, måden kravene besvares på i side 1, og hvordan CV'et
   spejler registret? Mindst to af de tre loggede valg (register, åbning, struktur) skal skifte.

**Beslut derefter tre ting og skriv dem i byggets docstring:** register, åbningsgreb, struktur.

---

## 2. Stilmenu — registre (vælg ét pr. virksomhed)

| Register | Lyder som | Passer til | Undgå |
|---|---|---|---|
| **Teknisk-driftsnær** | kort, konkret, "klokken tre om natten"-nærhed | drift, service, vedligehold, forsyning | strategi-jargon, konsulentord |
| **Kommerciel-forretningsmæssig** | tal, margin, kunde, beslutning | salg, indkøb, forretningsudvikling, P&L | teknik-dybde uden pointe |
| **Ingeniør-præcis** | definitioner, grænseflader, tolerancer, standarder | rådgivning, projekt, kvalitet, compliance | følelser, billedsprog |
| **Maritim/offshore** | regime, værvindue, sikkerhed, besætning | offshore, vind, marine, service-kampagner | landjordens metaforer |
| **Valideret produktion (GMP)** | dokumentation, sporbarhed, afvigelse, "nul kritiske fund" | pharma, medico, fødevare, kvalitet | "hurtigt og smidigt" |
| **Entreprenør** | byggeplads, fremdrift, kalkulation, håndværk | udførende bygge/el/VVS, totalentreprise | corporate-engelsk |
| **Rådgivende** | udbud, beslutningsgrundlag, interessent, leverance | rådgiverhuse, PMO, programmer | "vi bygger det selv"-tone |
| **Produktionslinje (takt og kapacitet)** | takt, udsyn, bemanding, gennemløb, spild, efterkalkulation | serieproduktion, byggefirmaer, ferieboliger, montage, kapacitetsstyring | strategi-jargon og "visioner" |
| **Kundeservice/rekruttering** | menneske først, relation, responstid, tillid | serviceafdelinger, kundecentre, HR-nær ledelse | teknisk tunge afsnit |
| **Uptime/kontrolrum** | responstid, eskalering, alarm, hvem tager telefonen, det første kvarter | mission-critical drift, kundesites, servicekontrakter | strategi-sprog, "visioner", følelser |

## 3. Stilmenu — åbningsgreb (skal skifte hver gang, se log nedenfor)

| # | Greb | Eksempel på form |
|---|---|---|
| A | **Placen/misplaceringen** — beslutningen tages et andet sted, end man tror | "En offshore-kampagne bliver afgjort på lageret, længe før den bliver afgjort på havet." |
| B | **Negation-maximen** — "X er ikke Y, det er Z" | "En serviceafdeling bliver ikke bygget af et organisationsdiagram." |
| C | **Stedet først** — byen/anlægget som præmis | "I Kalundborg er bygherren ikke en tilfældig kunde." |
| D | **Tallet** — ét konkret tal som indgang | "Fjorten mennesker i drift har ikke brug for en plan, der holder hele året." |
| E | **Tidsforskydningen** — beslutningen ligger før/efter det, man tror | "Et udbud bliver afgjort, længe før tilbuddene kommer ind." |
| F | **Konsekvensen** — hvad der sker, når det svigter (konkret tab) | "Det, der mangler, når lugen lukkes, koster en sejlads — ikke en telefonsamtale." |
| G | **Spørgsmålet** — ét skarpt spørgsmål, som rollen skal svare på | "Hvem ejer snitfladen mellem to fag, når ingen af dem har mandatet?" |
| H | **Dagsforløbet** — en time/dag i rollen, minut for minut | "Klokken 06.40 står lastbilen i porten, og ingen har lukket den ind." |
| I | **Teserne** — 3–5 påstande, som dokumentet beviser én for én | "Tre ting afgør den her rolle: … " |
| J | **Brevet** — direkte tiltale til den ansættende leder, uden om rammen | "Kære [navn], I skriver, at …" (kun hvor tonen er uformel) |

## 4. Stilmenu — strukturer for side 1

| Struktur | Form | Passer til |
|---|---|---|
| **Beslutningskæden** | følg én beslutning fra udløser til konsekvens | indkøb, projekt, kvalitet, strategi |
| **Dagsforløb/ugen** | kronologi: mandag morgen → fredag eftermiddag | drift, service, vagt, produktion |
| **Problemkatalog** | "de tre ting der går galt" + løsning pr. punkt | ledelse, turnaround, opbygning |
| **Kunderejsen** | telefon → tilbud → udførelse → faktura → genkøb | service, salg, kundeansvar |
| **Målestokken** | hver sektion åbner med et tal og hvad det betyder | KPI-tunge roller, forbedring |
| **Før/efter** | afdelingen i dag vs. om 12 måneder, punkt for punkt | opbygningsroller, chefforløb |
| **Teserne** | 4–5 teser med bevis og resultat | senior-roller, rådgivning |
| **Ordlisten** | virksomhedens egne begreber oversat til praksis | stærk kultur/genkendelig retorik |

---

## 4b. Maskinkontrol — `scripts/style_guard.py`

Stilvalget kontrolleres, før dokumentet bygges:

```
python3 scripts/style_guard.py --register "<register>" --opening <A-J> --structure "<struktur>"
python3 scripts/style_guard.py --list        # de seneste dokumenters valg
```

Hård fejl: samme åbningsgreb eller struktur som seneste dokument · samme register som seneste
dokument · færre end to af de tre skiftet. Advarsel: greb/register/struktur brugt inden for de
seneste få dokumenter (kræver et markant anderledes udtryk). Exitkode 1 = vælg om, før der bygges.

## 5. Log — hvad er allerede brugt (nyeste nederst)

| PR | Virksomhed | Register | Åbningsgreb | Struktur side 1 | Undgå næste gang |
|---|---|---|---|---|---|
| #173 | Atea Danmark (Team Manager, Hardware Ops) | Teknisk-driftsnær | D (tallet: 14) | Problemkatalog | tal-åbning, "fjorten mennesker" |
| #174 | Artelia (Projektleder Energi & Industri) | Rådgivende | E (tidsforskydning: udbud) | Beslutningskæden | udbud/tidlig-beslutning |
| #175 | Kirby Group Engineering (Electrical Supervisor) | Entreprenør | B (negation: "ikke fra site office") | Beslutningskæden | negation-maxime, "whiteboard" |
| #176 | Bravida (Afdelingschef, tværfaglig enhed) | Entreprenør | C (stedet først: Kalundborg) | Problemkatalog | sted-åbning, "snitflader" |
| #177 | Vestas (Team Lead Warehouse, OFS Campaign) | Maritim/offshore | A (placen: lageret, ikke havet) | Dagsforløb | "besluttet et andet sted end man tror" |
| #178 | Bravida (VVS-serviceleder, Kalundborg) | Entreprenør/kundeservice | B (negation: organisationsdiagram) | Før/efter | negation-maxime (igen), "opbygning fra nul" |
| #179 | Siemens Gamesa (Functional Lead, Procurement) | Kommerciel | B (negation: prismødet) | Beslutningskæden | negation-maxime (tredje gang), prismøde |
| #181 | Bravida (Projektchef, stor el-entreprise, Brøndby) | Kommerciel-forretningsmæssig | G (spørgsmålet: hvornår tabes pengene) | Målestokken som tidslinje (uge 1 → fase 2 → aflevering) | spørgsmålsåbning, tidslinje-struktur, "en ændring er en gave" |
| #182 | Siemens (Project Manager, Electrification & Automation, Ballerup) | Ingeniør-præcis | I (teserne: tre ting afgør leverancen) | Ordlisten (maturation → Ballerup) | tese-åbning, opslagsværksstruktur, engelsk |
| #184 | 2Refurb (CTO, Silkeborg + Council Bluffs) | Teknisk-driftsnær | J (brevet: deres egen sætning besvares) | Komponentens vej (intake → return to service) | brev-åbning, processtruktur, vind-komponenter uden vind-erfaring |
| #185 | Siemens Energy (Senior Technical PM, Substations, Ballerup/Vejle) | Rådgivende | F (konsekvensen: hvornår går datoen tabt) | Snitfladerne rollen ejer (SLD → pladsen) | konsekvens-åbning, snitflade-struktur, BEK 1608 som ramme |
| #186 | Jesper Hansen VVS (Afdelingsleder, Brøndby) | Kundeservice/rekruttering | H (dagsforløbet: 6.40 → 16) | Kunderejsen (telefon → genkøb) | dagsforløbs-åbning, kunderejse, VVS uden VVS-uddannelse |
| #187 | Domea (Driftsleder, Rødovre) | Entreprenør (møde- og planstyret) | E (tidsforskydningen: beslutning et år før opgaven) | Før/efter (i dag → om 12 måneder) | tidsforskydnings-åbning, før/efter-struktur, beboerdemokrati som metode |
| #188 | GreyBird Pilot Academy (Planlægning og produktion, Kolind) | Maritim/offshore (regime, vinduer, rækkefølge) | D (tallet: 12 fly, 13 på vej, 40 instruktører, 200 studerende, syv baser) | Teserne (fem påstande om planlægning) | tal-åbning, tese-struktur, luftfart uden flyveerfaring |
| #189 | Cavendish Hydrogen (Project Manager, Project & Service, Herning) | Valideret produktion (GMP) | A (placen: stationen tabes i overdragelsesmappen, ikke på pladsen) | Dokumenterne (kontrakt → baseline → risikoregister → acceptprotokol) | placerings-åbning, dokumentstruktur, hydrogen uden hydrogen-erfaring |
| #190 | Hempel (Solutions Project Manager, Kongens Lyngby) | Kommerciel-forretningsmæssig | C (stedet: Kongens Lyngby — kunden køber et tal, ikke maling) | Målestokken (37 · 0 · 11 · 40 % · 5/12/14/25 · 20+) | sted-åbning, målestok-struktur, marine/coatings uden brancheerfaring |
| #191 | Zalaris (Country operations, Managed Services Denmark) | Teknisk-driftsnær | B (negationen: lønkørslen bedømmes ikke den dag pengene lander) | Problemkatalog (tre ting der går galt i en månedslukning) | negations-åbning, problemkatalog, payroll uden payroll-erfaring |
| #192 | Cembrane/Ovivo (Maintenance Technician, Lynge) | Ingeniør-præcis | F (konsekvensen: ovnen stopper ikke ved ovnen) | Ordlisten (oppetid · PM · sporbarhed · serviceaftaler · reservedele) | konsekvens-åbning, ordliste-struktur, membranfabrik uden SiC-erfaring |
| #193 | Bolls ApS (El-sikkerhedsspecialist, Stenløse) | Rådgivende | G (spørgsmålet: hvilken standard gælder?) | Beslutningskæden (kravafklaring → standard → måling → rapport → CE) | spørgsmåls-åbning, beslutningskæde, testcenter uden IEC/TRF-erfaring |
| #194 | Stryhns Gruppen A/S (Teamleder, vedligehold, Havnsø) | Entreprenør | H (dagsforløbet: kl. 06.10 står en pakkelinje stille) | Før/efter (seks par: nedbrud · opgavefordeling · viden · vagtplan · KPI) | dagsforløbs-åbning, før/efter-struktur, fabrik uden fødevareerfaring |
| #195 | Dines Jørgensen & Co. A/S (VVS-/HVAC-ingeniør, Hillerød) | Rådgivende | E (tidsforskydningen: afgjort før tegningen) | Snitfladerne (seks grænseflader i en renovering) | tidsforsyndings-åbning, snitflade-struktur, rådgiverrolle uden VVS-installatøruddannelse |
| #196 | Secma (Teamlead, medicoteknisk service, Skævinge) | Kundeservice | I (teserne: tre ting afgør, om sagen løses i dag) | Kunderejsen (henvendelse → afklaring → udførelse → afslutning → næste gang) | tese-åbning, kunderejse, serviceværksted uden medicoteknisk erfaring |
| #197 | VEKS I/S (Energiplanlægger, Glostrup/Køge) | Kommerciel-forretningsmæssig | D (tallet: tolv kommuner hæfter solidarisk) | Beslutningskæden med ny vinkel (potentiale → pris → projektforslag → beslutningsgrundlag → udrulning) | tal-åbning, økonomisk beslutningskæde, energiplanlægger uden varmeplan-erfaring |
| #198 | VEKS I/S (Projektleder, Projekt, Glostrup) | Valideret produktion (GMP) | B (negation: et projekt styres ikke af sin tidsplan) | Komponentens vej som anlæggets vej (behov → grundlag → plan → kontrakt → udførelse → aflevering) | negation-åbning, anlæggets vej, projektleder uden certificering |
| #199 | Kalundborg Forsyning (Projektleder, anlæg, Kalundborg) | Teknisk-driftsnær | C (stedet først: Kalundborg og symbiosen) | Målestokken (hver sektion åbner med et tal) | steds-åbning, tal-struktur, forsynings-PM uden bygherreerfaring |

**Aktuel spærring (opdateret efter #209):** de sidste seks dokumenter har brugt **J** (#203),
**E** (#204), **D** (#205), **I** (#206), **H** (#207/#208) og **F** (#209). Til næste byg:
**A**, **B** eller **C** — de greb, der har ligget længst væk. Struktur: *målestokken* (#209),
*ordlisten* (#207/#208), *før/efter* (#206) og *beslutningskæden* (#205) er brugt for nylig;
foretræk **Teserne**, **Kunderejsen**, **Problemkatalog** eller **Beslutningskæden** med ny
vinkel. Register: *ingeniør-præcis* (#209), *teknisk-driftsnær* (#207/#208), *rådgivende* (#206)
og *GMP* (#205) skal hvile. Næste gang vælg **kommerciel** (#190, #197), **kundeservice**
(#186, #196), *entreprenør* (#200), *produktionslinje* (#201) eller *maritim/offshore* (#203).

**Note om Siemens-familien:** tre ansøgninger i alt (#179 Siemens Gamesa, #182 Siemens A/S); skift
register og åbning igen næste gang — samme koncern læser måske flere af dem.

**Note om Bravida-serien:** samme arbejdsgiver er nu dækket tre gange med tre forskellige registre
(#176 entreprenør/sted-åbning, #178 entreprenør-kundeservice/negation, #181
kommerciel-forretningsmæssig/spørgsmål). Ved næste Bravida-opslag: brug **ikke** ét af de tre
registre igen, og skift både åbning og struktur — ellers ligner ansøgningerne hinanden i rekrutterens
indbakke.

**Sprog:** de sidste fire dokumenter har alle åbnet i en rytme med to korte led og en tilspidsning.
Næste dokument skal have en anden kadence — fx længere, mere fortællende sætninger i side 1 og
kortere, hug-agtige sætninger i CV'et (eller omvendt), afhængigt af virksomhedens tone.
| #200 | H. Skjøde Knudsen (Projektchef, totalentrepriser, Sjælland) | Entreprenør | A (placen/misplaceringen: beslutningen tages i kalkulation og projektering) | Ordlisten (ordholdenhed · ordentlighed · åben, sund dialog · frihed under ansvar · købmandskab) | ordliste efter virksomhedens egne værdiord, kalkulations-åbning, totalentreprise uden projektcheferfaring i skala |
| #201 | Skanlux Byggefirma (Produktionschef, Nykøbing Falster) | Produktionslinje (takt og kapacitet) — nyt register | F (konsekvensen: en stille håndværker koster en families sommer) | Problemkatalog (fire ting der går galt, hver med pris, løsning og bevis) | konsekvens-åbning, problemkatalog, serieproduktion af unikke huse uden produktionscheftitel |
| #202 | Fortrolig klient via UnikRecruitment (Operations & Project Manager, København) | Ingeniør-præcis | G (spørgsmålet: hvem ejer snitfladen, når detaljen ikke kan bygges som tegnet) | Snitfladerne (fem grænseflader, hver med en definition af "færdig") | spørgsmåls-åbning, snitflade-struktur, indretning uden brancherfaring — og bevidst ulig Skanlux-brevet (#201) til samme rekrutterer |
| #203 | Eaton (Data Center Project Manager, EMEA Projects, København — engelsk opslag) | Maritim/offshore | J (brevet: direkte tiltale, første sætning er en påstand om hvornår projektet er afgjort) | Dokumenterne (seks dokumenter fra scope baseline til handover pack — ét dokument pr. afsnit, hvert med bevis) | dokument-åbning, dokumentrække som struktur, engelsk EMEA-datacenter-PM uden hands-on DC-erfaring (mission critical-ækvivalens i stedet) |
| #204 | Vertiv (Project Manager, Norway/Nordics, Drangedal/Kristiansand — engelsk opslag) | Uptime/kontrolrum — nyt register | E (tidsforskydningen: den sidste uge afgøres i den første) | Dagsforløbet/ugen (mandag 06.40 → fredag 15.00 på kundepladsen, hver dag slutter i et bevis) | uge-struktur i engelsk, klokkeslæt som virkemiddel, norsk arbejdstilladelse uden visumsponsorering |
| #205 | Cellerator / Novo Nordisk Fonden (Teknisk driftsansvarlig, Facility, Lyngby — dansk opslag) | Valideret produktion (GMP) | D (tallet: syv dage — vagttelefonen har man en uge ad gangen) | Beslutningskæden (alarm 02.40 → eftersyn → service → dokumentation i SAP/DALUX-FM → strategi ugen efter) | tal-åbning, beslutningskæde i drift, DALUX-FM og tilkaldevagt som dokumenteret erfaring |
| #206 | Novafos (Maskiningeniør, driftsoptimering og udvikling af vandforsyningen, Hørsholm) | Rådgivende | I (teserne: tre ting afgør, om en optimering bliver til noget i driften) | Før/efter (vandforsyningen i dag → om tolv måneder, seks par) | tese-åbning, før/efter-struktur, PowerBI uden PowerBI-erfaring (Excel + egne AI-værktøjer) |
| #207 | Novonesis (Maskinmester, Technical Support, Bagsværd og Nørrebro) | Teknisk-driftsnær | H (dagsforløbet: 06.50 → 15.10 på fabrikken) | Ordlisten (Day One Readiness · masterdata · KLS og eltekniske standarder · reservedelslister · Maskindirektivet · overlevering) — hvert begreb er et tidsstempel | **FEJL: brevformen blev droppet, fordi opslaget bad om "ingen ansøgning". Rettet i #208 — se policy 10.11.2026.** |
| #208 | Samme opslag, rettet (Novonesis, Bagsværd og Nørrebro) | Teknisk-driftsnær | H (dagsforløbet 06.50 → 15.10, nu som brev til Jane Mark) | Ordlisten (samme seks begreber som tidsstempler i dagen) | brevform genindført, "Kære …" og "Med venlig hilsen", samme indhold og samme stilvalg |
| #209 | Resident Engineer, hyperscale datacenter-campus, Fredericia (kunde ikke navngivet) | Ingeniør-præcis | F (konsekvensen: en punch list er udskudte beslutninger, ikke fejl) | Målestokken (5 levels · 0 non-conformances · 1 drawing at a time · 14 trades · 37 projects · 24 hours) | konsekvens-åbning, tal-struktur, hyperscale uden hyperscale-erfaring, engelsk MEP-acceptrolle |
| #210 | NOV Subsea Production Systems (Project Quality and Risk Engineer, Brøndby) | Maritim/offshore | A (placeringen: inspiceret to gange — i Brøndby og Kalundborg og på 300 m, hvor ingen kan åbne det igen) | Problemkatalog (fire navngivne problemer: kravet før produktion · NCR som korrektion · riskregister uden ejer · PQEP i en mappe) | placerings-åbning, problemkatalog, subsea uden subsea-erfaring, kvalitetsrolle uden PMI-certificering og API Q1-erfaring |
| #211 | ABC – Rådgivende Ingeniører (Fagleder, Commissioning, Glostrup) | Rådgivende | G (spørgsmålet: hvornår er en bygning færdig — og hvem besvarer det?) | Dokumenterne (Cx-planen · grænsefladelisten · testprotokollen · afvigelseslisten og afleveringsmappen) | spørgsmåls-åbning, dokumentstruktur, commissioning uden Cx-leder-titel, rådgiverrolle uden ansættelse i rådgivervirksomhed |
| #212 | Lachenmeier Monsun (Teamkoordinator, produktionen, Sønderborg — via Career/JKS) | Produktionslinje | C (stedet: beslutningen tages ved tavlen kl. 06.30, ikke i et mødelokale) | Dagsforløbet (06.30 tavlen · 09.00 flytningen · 11.30 spørgsmålet ved maskinen · 13.00 flowet · 15.00 notatet) | steds-åbning, dagsforløbsstruktur, smede-/metalværksted uden smedeerfaring, flytning til Sønderborg som forudsætning |
| #213 | Danfoss, Orbital & Gear Solutions (Supervisor, Quality, Nordborg) | Teknisk-driftsnær | J (brevet: opslagets egen overskrift "Vil du skabe resultater gennem mennesker?" besvares) | Snitfladerne (produktion · engineering · procurement og leverandører · økonomi og Cost of Quality) | brev-åbning, snitflade-struktur, 22-mands kvalitetsteam uden kvalitetsledertitel, Cost of Quality fra eget regnskab, flytning til Nordborg |
| #214 | Vestas, Nacelles Components (Process Lead, Munkebo/Szczecin — engelsk opslag) | Ingeniør-præcis | E (tidsforskydningen: samlebeslutningen tages tre år før den første nacelle samles) | Beslutningskæden (DfA → DFMEA/PFMEA → control plan og parametre → process validation → change control og maturity) | tidsforskydnings-åbning, beslutningskæde i procesudvikling, DfA/PFMEA/Windchill uden værktøjserfaring, vindmøller uden vind-erfaring |
| #215 | Banedanmark, Trafikdivisionen (Sektionschef, Banedanmarks Driftscenter, Trafiktårnet, København) | Uptime/kontrolrum | D (tallet: kundepunktlighed ved 2:59 · 75,0 % · 11,2 procentpoint — afgjort i det første kvarter) | Teserne (fem påstande: det første kvarter · to led samme sted · signalsystem som kompetenceopgave · trafikinformation som beslutning · chef uden tårn får svaret bagefter) | tal-åbning, tese-struktur, jernbane uden togledererfaring, diplomkrav nævnt som forpligtelse |
| #216 | Aeven, Datacenter Ejby, Glostrup (Operation Specialist, dansk opslag) | Valideret produktion (GMP) | B (negationen: et datacenter går sjældent ned, fordi strømmen forsvinder — Uptime Institutes 70 % menneskelige fejl) | Ordlisten (Tier III · PM · MOP/SOP/EOP · change management · on call · dokumentation/revision · energi · dansk ledet) | negations-åbning, ordliste-struktur, datacenter uden datacentererfaring, AOS nævnt som opstartscertificering |
| #217 | Banedanmark, Sikring & Strøm (Fagchef, København/Fredericia — dansk opslag) | Rådgivende | A (placen: kørestrømsanlæggets kvalitet afgøres i projekteringsgrundlaget, ikke i anlægget) | Problemkatalog (budgettet prøves først i byggefasen · læringen bliver i projektet · standarden bliver ikke brugt) | placerings-åbning, problemkatalog, kørestrøm/sikring uden jernbaneerfaring, anden Banedanmark-ansøgning |
| #218 | Nexel (Andel — driftselskab for Cerius og Radius Elnet), Sjælland (Manager, kundeprojekter 10-0,4 kV — dansk opslag) | Entreprenør | F (konsekvensen: en forkert tilslutning går ikke galt i elnettet, men i kalenderen) | Kunderejsen (aftalen · projekteringen · entreprisen · tilslutningen · økonomien · afslutningen og næste gang) | konsekvens-åbning, kunderejse-struktur, netselskab uden netdriftserfaring, 16-18-mands team som ledelse gennem fagligt ansvarlige |
| #219 | Johnson Controls (Sabroe), Holme/Aarhus (Lead Engineer, køleanlæg og varmepumper — dansk opslag) | Konstruktionsbord | G (spørgsmålet: hvor mange steder kan en komponent skiftes, uden at nogen skal regne efter?) | Målestokken (1897 · 122 °C · 95 °C · 27 MW · 2 300 m²) | spørgsmåls-åbning, målestok-struktur, produktudvikling uden produktudviklererfaring, komponent- og enhedssprog |
| #220 | Johnson Controls, Hornslet/Holme (Sales Engineer - HVAC — dansk opslag) | Kommerciel-forretningsmæssig | I (teserne: ordren vindes på driftsomkostningen, den der kan sige nej får næste opkald, service er en del af tilbuddet) | Snitfladerne (kunden · teknikken · tilbuddet · kontrakten med EPO · driften og service) | tese-åbning, snitflade-struktur, salg uden salgsværktøjer, F-gas som salgsargument |
| #221 | Johnson Controls Global Marine Service Denmark (GMOS-DK), Aarhus (Service Sales Manager, Offshore Service Sales — engelsk opslag) | Maritim/offshore | H (dagsforløbet: 07:15 navneskilt fra et skib tre dage ude, 11:40 platformingeniør, 16:20 tilbud mod havn og dok, 21:00 svar fra Singapore) | Beslutningskæden (trigger · survey · estimate · window · eksekvering og næste cyklus) | dagsforløbs-åbning, beslutningskæde, marint salg uden marine kunder, CRM som ærlig mangel |
| #222 | HOFOR, Smedeholmen, Herlev (Teamleder for Spildevand Ledninger, sektionen Spildevand Egen Drift — dansk opslag) | Teknisk-driftsnær | E (tidsforskydningen: kontakten med spildevand afgøres ugen før, ikke i brønden) | Før/efter (sikker drift · arbejdsmiljø og spildevandskontakt · spulevogne og tilsyn · digitalisering · faglighed og opkvalificering — i dag → om 12 måneder) | tidsforskydnings-åbning, før/efter-struktur, kloakledningsnet uden netdriftserfaring (ærligt: ingen spulevogn, ingen TV-inspektion), BIM og sikkerhedsgodkendelse udeladt efter brugerens beslutning |
| #223 | airteam a/s, Roskilde + Københavns Lufthavn (Service-projektleder til serviceafdelingen — dansk opslag) | Kundeservice | B (negationen: det er ikke anlægget, der vælter en serviceafdeling, men de fem minutter ingen havde planlagt) | Problemkataloget (teknikeren med et halvt svar · koordinatoren der lover en tid · det lille projekt der aldrig bliver et projekt · kunden der hører om det som en regning) | negations-åbning, problemkatalog, ventilationsbranchen uden montagefag og uden VVS-installatør, lufthavnens adgangsregler som åben mangel |
| #224 | Københavns Kommune, Klima-, Miljø- og Teknikforvaltningen, Bygningsfornyelse/MKB, Islands Brygge (Projektleder til grøn omstilling — solceller i boligforeninger, dansk opslag) | Forvaltning — nyt register | D (tallet: kommunen betaler halvdelen af rådgiveren, ikke én krone af anlægget) | Ordlisten (Solcellepuljen · den opsøgende indsats · generalforsamlingen · bag-måler · evalueringen · samarbejdet) | tal-åbning, ordliste i forvaltningssprog, solceller uden solcelleprojektering, EU-fonde og politisk-administrativt system som åbne mangler |
| #225 | Fastned, Copenhagen/Hovedstaden (Project Manager Construction Denmark — engelsk opslag, hybrid) | Roll-out — nyt register | A (placeringen: ladestationen afgøres ikke på grunden, men ved nettilslutningen og ved en kommunal skranke) | Teserne (nettilslutningen er projektet · standardstationen er produktet · et nyt land bygges af de første ti partnere · tidsplanen er en kæde af tilladelser og mennesker) | placerings-åbning, tese-struktur, elbilinfrastruktur uden e-mobilitetserfaring, DSO-ansøgning og dansk ladetilladelse som åbne mangler |
| #226 | Arup, Copenhagen (Axel Towers) — Senior Electrical Engineer, COP00005M (engelsk opslag) | Designkontor — nyt register | F (konsekvensen: en kabelliste med én kreds for lidt fejler ikke på tegningen, men elleve måneder senere på pladsen) | Faserne (brief · scheme design · detailed design · tender og entreprenørreview · installation og commissioning · people og skills network) | konsekvens-åbning, fase-struktur, 8 års projekteringserfaring og BIM-authoring som åbne mangler, rådgivermiljø uden rådgivererfaring |
| #229 | Fjernvarme Fyn, Odense (Teamleder for el-teamet — 6 automatikteknikere og 13 elektrikere, dansk opslag) | Maskinrummet — nyt register (last, margin, reservedele, spidsbelastning) | J (opslagets eget spørgsmål citeres og besvares i første linje) | Ugen (mandag planlægning · tirsdag sikker udførelse · onsdag rådighed · torsdag menneskerne · fredag opfølgning), et bevis pr. dag | citat-åbning, uge-struktur, fjernvarme/elkedler uden fjernvarme-erfaring, PET-godkendelse som åben formalitet |
| #230 | ABC – Rådgivende Ingeniører A/S, Glostrup (Fagleder, HVAC — dansk opslag, ung installationsafdeling 1 → 30 på 1,5 år) | Lærerens — nyt register (facitliste, pensum, oplæg, rettelse, kompetence) | K (modstriden: deres egen sætning om at de ikke har »sådan plejer vi at gøre« vendes — netop derfor mangler afdelingen en facitliste) | Fejltilstandene (fem navngivne fejl i projekteringen, hver med det, der fanger den) | modstrids-åbning, fejltilstandsstruktur, lærerregister, 7 års rådgiverprojektering og BIM-authorering som åbne mangler |
| #231 | Køge Kommune, Teknik- og Miljøforvaltningen (Chef for Ejendomme — 9 ledere, dansk opslag, rekruttering via Genitor) | Borgerens — nyt register (hverdag, tillid, kerneopgave) | H (dagsforløbet: 07.15 kapacitetsberegninger · 09.00 udvalget · 12.30 byggepladsen · 15.45 lederen) | Budgetlinjen (fem poster i en ejendomsbeslutning, hver med en ejer blandt de ni ledere) | dagsforløbs-åbning, budgetlinje-struktur, borgerregister, chef i politisk styret organisation som åben mangel, 9 ledere som åben mangel |
| #232 | WSA – WS Audiology, Lynge (Technical Facility Specialist med BMS-viden, dansk opslag) | Laboratoriet — nyt register (hypotese, prøve, reference, reproduktion) | G (spørgsmålet: hvornår er en alarm en fejl, og hvornår er den en føler, der driver) | Dokumentrækken (alarmlog · trendkurve · ændringslog · tjekliste · fejlrapport der bliver til en model) | spørgsmåls-åbning, dokumentrække, laboratorieregister, ATES og blokprogrammering som åbne mangler |
| #233 | Novafos A/S, Birkerød (Projektleder til overløbsbygværker — måling og renovering, dansk opslag, 9 kommuner) | Afløbets — nyt register (tærskel, overløbshyppighed, målepunkt, driftsmedarbejderens adgang) | E (tidsforskydning: overløbet sker i et skybrud i august, beslutningen tages i tørvejr i februar) | To veje (vandstandsmåler · flowmåler — og den tredje og dyreste vej: at bygge om uden at måle først) | tidsforsknings-åbning, to-veje-struktur, afløbsregister, GIS og hydraulik samt projektering af bygværker fra net-siden som åbne mangler |
| #234 | Novafos A/S, Birkerød (Projektleder til klimatilpasning og separatkloakering — analysefase, 9 kommuner, dansk opslag) | Ledningsgraven — nyt register (grøft, brønd, boring, TV-inspektion, skel, indkørsel) | B (negationen: det er ikke gravemaskinen, det er analysen, der ikke svarede på grundejerens tilslutning) | Analysens fire spørgsmål (hvor løber vandet hen i dag · hvor kan regnvandet være · hvem skal sige ja · hvad skal driften kunne om tredive år) | negations-åbning, fire-spørgsmåls-struktur, ledningsgrav-register, hydraulik/GIS og borgerdialog i kvarteret som åbne mangler |
| #235 | City Container A/S, Farum (Operations Director — drift, flåde, materiel og værksted, dansk opslag; del af Reconor) | Pladsen — nyt register (plads, vogn, last, hjul, værksted, skift, reservedel) | C (stedet: kl. 06.15 på pladsen i Farum er dagens resultat afgjort) | De fem tal (udnyttelse · tomkørsel · skader og nedetid · svartid · menneskerne), hvert tal med et afsnit | steds-åbning, fem-tals-struktur, plads-register, transport/logistik-baggrund og 400-mands-skala som åbne mangler |
| #237 | Tolstrup A/S, Hedehusene (Afdelingsleder på Sjælland — anlægsgartnerbranchen, dansk opslag; ny afdeling fra 2025, direktør Peter Lund) | Sæsonen — nyt register (frost, tø, sætning, klipning, løvfald, beredskab, materiel, rute) | J (citatet: opslagets eget spørgsmål »Vil du lede vores afdeling på Sjælland?« besvares direkte med deres eget svar om at opbygge, udvikle og sætte retningen) | Spørgsmålene kunderne stiller (»Kan I være der på mandag?« · »Hvem er det, der står på vores areal?« · »Hvad sker der i januar?« · »Hvad koster det, når vi ændrer noget?« · »Hvordan ved vi, at kvaliteten holder?«) | citat-åbning, kundespørgsmåls-struktur, sæsonregister, anlægsgartnerfaget og vintertjeneste som åbne mangler |
| #238 | Artelia Danmark, Søborg (Projektleder, komplekse projekter i drift — HVAC & Utilities, dansk opslag; lufthavne, transport, industri) | Etaperne — nyt register (etape, omlægning, midlertidig løsning, afspærring, adgang, vandafbrydelse, spændingsløs, genopretning) | A (placeringen: ombygningen bliver ikke afgjort på byggepladsen, men i den uge nogen skal lukke en kanal, der betjener et område, der ikke må lukkes) | Snitfladerne (driften · brugerne · projekteringen · entreprenøren · myndigheden og brand) | placerings-åbning, snitflade-struktur, etaperegister, rådgivningsbranchen og lufthavnserfaring som åbne mangler |
| #239 | Kemp & Lauritzen A/S, projekt i Kalundborg (El-Projektleder, komplekst pharma-byggeri, dansk opslag; lokalitet Hvidovre) | Akkorden — nyt register (akkord, styk, opmåling, tildeling, akkordbrev, regulering, merarbejde, sjak, formand, dækningsgrad) | F (konsekvensen: en el-entreprise går ikke galt i tavlen, men seks uger senere — i dokumentationen, i akkordopgørelsen, i sjakket uden materiale) | Regnestykket (timerne · materialerne · underentreprenøren · risikoen · dækningsgraden) | konsekvens-åbning, regnestykke-struktur, akkordregister, el-installatør-uddannelsen som åben mangel (elautoriseret maskinmester i stedet) |
| #240 | Hitachi Energy, Ballerup (Engineering Manager, Project Management Engineering — Grid & Power Quality Solutions and Service, HBUEU; engelsk opslag, team i Finland, Sverige og Danmark) | Switchyard — nyt register (bay, feeder, busbar, breaker, interlock, AIS/GIS, energisation, outage window) | K (modstriden: deres egen sætning om at inklusion driver kultur og innovation vendes til det operationelle problem i en afdeling på tre lande) | Before / in twelve months (decision rights · capacity · one engineering standard · competence with succession · delivery quality) | modstrids-åbning, før/efter-struktur, switchyard-register, AIS/GIS som åben mangel og manglende finsk/svensk |
| #241 | make:net a/s, Gentofte (Serviceleder — serviceelektrikere, kunder og planlægning; rekruttering via Moment Professionals, job nr. 204772; dansk opslag) | Servicebilen — nyt register (vogn, kasse, materiale, rute, udkald, seddel, timer) | H (dagsforløbet: fire klokkeslæt i montørens dag — 7.00 ud af døren, 9.30 kunde, 13.00 fredet bygning, 16.15 seddel) | Fejltilstandene (fem navngivne fejl: montøren uden materiale · kunden ringer og ingen hjemme · opgaven vokser · dokumentationen kommer for sent · montøren holder op med at sige noget) | dagsforløbs-åbning, fejltilstands-struktur, servicebil-register, E-Komplet og boligforeninger som åbne mangler |
| #242 | Region Hovedstaden, Center for Ejendomme — Drift og Byg, Rigshospitalet (Fagleder for projekter; rekruttering via Dansk HR Service, Christopher Sunddahl; dansk opslag, frist 20.11.2026) | Driftsvinduet — nyt register (afbrydelse, varsling, sluse, støjzone, midlertidig forsyning, tilbagekobling, driftsejer) | G (spørgsmålet: hvornår er et byggeprojekt eller en renovering på et hospital egentlig færdigt? — svaret er ugen efter indflytning, ikke nøgleoverdragelsen) | Fordelingen af ansvar (fem ting, der skal fordeles, før et projekt kan lykkes: beslutningen · grænsefladen · afbrydelsen · pengene · afleveringen) | spørgsmåls-åbning, ansvarsstruktur, driftsvindue-register, offentlig bygherrefunktion som åben mangel |
| #243 | Region Hovedstaden, Center for Ejendomme — Drift og Byg AHH (Viceejendomschef, Amager og Hvidovre Hospital; rekruttering via Dansk HR Service, Christopher Sunddahl; dansk opslag) | Driftsdøgnet — nyt register (vagt, udkald, alarm, responstid, eskalering, logbog, overlevering) | D (tallet: to millioner kvadratmeter, som ingen leder — man leder de fagledere, der holder dem sammen) | Ordlisten (seks ord, stillingen består af: retning · prioritering · snitflade · opfølgning · tillid · stedfortræder) | tal-åbning, ordliste-struktur, driftsdøgn-register, stedfortræderskab som skreven aftale |
| #244 | Elos Medtech Pinol A/S, Gørløse (Process Development Manager — nyoprettet; svensk medtech, dental; dansk opslag, samtaler løbende) | Valideringen — nyt register (URS, FAT/SAT, IQ/OQ/PQ, afvigelse, change control, sporbarhed) | E (tidsforskydningen: linjen bliver bestemt atten måneder før maskinen ankommer) | De fem tal (tid fra beslutning til produktion · udbytte og scrap · cyklustid · changeover og oppetid · antal gange nogen ringer til engineering) | tidsforskydnings-åbning, femtal-struktur, validerings-register, dentalbranchen og procesudviklingsafdelingen som åbne mangler |
| #246 | Sukup Europe A/S, Hedensted (Projektchef — seks projektledere, ledergruppe; rekruttering via HumanTrust; dansk opslag) | Anlægget — nyt register (silo, tørrer, transportør, kapacitet, høst, montage, idriftsættelse, aflevering) | B (negationen: et kundeprojekt går ikke galt på montagen — det går galt i tilbuddet og i kalenderen seks måneder før) | Kontrakten, kalenderen, kassen og folkene (fire snit gennem hele stillingen: tilbud/risiko · kapacitet · margin/efterkalkulation · ledelse af seks projektledere) | negations-åbning, fire-snit-struktur, anlægs-register, landbrugsindustrien som åben erfaring |
| #247 | Bravida Danmark, Entreprise Øst, Brøndby (Projekt Supporter — ny nøglefunktion: sparring og støtte for projektledere og projektchefer; dansk opslag, samtaler løbende) | Byggemødet — nyt register (dagsorden, referat, aktion, frist, mangel, besigtigelse, garanti) | J (citatet: deres egen overskrift »Er du den, andre projektledere ringer til, når projekterne bliver svære?« besvares direkte med de tre spørgsmål, han stiller: hvad står der i kontrakten, hvem har lovet det, hvornår blev det varslet) | Dokumentrækken, variant 2 (mødeprotokollen · tidsplanen · tillægssagen · projektstatusen · sparringssamtalen) | citatåbning der besvares frem for at præsentere, dokumentrække over rollens fem dokumenter, byggemøde-register, ærlig mangel: ingen projektchef-titel i Bravida-skala |
| #248 | Subra A/S, Måløv (driftsansvarlig for utility- og facilityanlæg, deep-tech scale-up, superledere; dansk opslag, samtaler løbende) | Anlægskortet — nyt register (anlægsnummer, kritikalitet, interval, målepunkt, alarmgrænse, reservedel, leverandør, serviceaftale) | K (modstriden: deres egen sætning om at være »den tekniske tunge« og samtidig ude ved anlæggene vendes — et anlæg skifter ikke ejer den dag, det idriftsættes, men den dag nogen kan køre det uden at ringe til dem, der byggede det) | Fem overtagelser (prøvekørslen · nøglebundtet · den første alarm · det første år · bygningen) | modstridsåbning på deres egen formulering, overtagelsesdage som struktur, vedligeholds-register, ærlig mangel: kryogene anlæg, rentrums-utility og højrenhedsgasser |
| #249 | Anonym produktionsvirksomhed i Trekantområdet/Sønderjylland (via erwin andersen a/s, stilling 02.11.88) — teknisk chef for teknisk afdeling, 8-10 medarbejdere, reference til COO | Tegnestuen — nyt register (revision, snit, tolerance, stykkliste, frigivelse, ændringsseddel, målestok) | L (nummeret/dokumentet: »02.11.88.« er det eneste, der findes om virksomheden, og det flytter brevet over på opgaven — når navnet er anonymt, må brevet handle om jobbet) | Køen (ordren i kø · tegningen i kø · indkøbet i kø · værkstedet i kø · ændringen i kø) | nummeråbning, kø-struktur, tegnestue-register, ærlig mangel: ikke konstruktør og ikke ledet tegnestue; brugerbeslutning: flytter gerne |
| #250 | Advansor A/S (Dover Food Retail / Dover Corporation), Brabrand/Aarhus — Technical Support Manager, Aftersales (team på 6 Aftersales Engineers + kolleger uden for DK; engelsk opslag, Dover Workday, req. JR102696) | The Rack — nyt register, engelsk (rack, gas cooler, compressor, discharge pressure, alarm, controller, refrigerant) | M (tabet: et rack, der stopper om lørdagen, koster ikke en servicetekniker — det koster en køledisk fuld af mad; kundens tab er uret, ikke vores responstid) | The route of a case (the call · the diagnosis · the claim · the commissioning · the learning) | tabsåbning, sagens-vej-struktur, rack-register, engelsk dokument til engelsk opslag, ærlig mangel: ingen transkritisk CO2 og ingen OEM-helpdesk; brugerbeslutning: flytter gerne |
| #251 | Volvo Truck Center Danmark, Taastrup & Karlslunde (værkstedschef med samlet ansvar for to værksteder og reservedelsforretning, ledelse gennem lokale ledere; req. 37243; dansk opslag, frist 1.12.2026) | Værkstedshallen — nyt register (løftebord, fejlkode, reservedel, servicetime, oppetid, kapacitet, tavle) | N (historien: »80 år« fra deres eget opslag vendes til det operative spørgsmål — den eneste lastbil, der ikke udvikler noget, er den, der står på liften) | Det samme og det forskellige (fem ting der skal være ens på to værksteder — retning, tal, ledere, kunde, sikkerhed — og det, der ikke skal være ens) | historieåbning, ens/forskellig-struktur, værkstedshal-register, ærlig mangel: ingen lastbilbranche og ingen ledere med budgetansvar i en koncern |
| #252 | Vattenfall BA Wind, OT Infrastructure — OT O&M Manager (Amsterdam/Kolding; REF13257I; engelsk opslag) | The Data Path — nyt register, engelsk (concentrator, telemetry, edge, WAN, historian, failover, backup, restore, patch window) | O (fraværet: en vindmøllepark, man ikke kan se, er en park, man ikke kan drive — tjenesten bemærkes kun, når den er væk) | The Runbook and the Roadmap (fem temaer, hver med dagens runbook og vejen frem) | fraværsåbning, runbook/roadmap-struktur, data-path-register, engelsk dokument, ærlig mangel: ingen OT-estate for en vindflåde; brugerbeslutning: bygget selv om fristen 03.11.2026 var passeret, og han flytter til Kolding |
| #253 | Spirii, København (Nørrebro) — Engineering Manager, Digital Development (engelsk opslag, thehub.io) | The Review — nyt register, engelsk (diff, test, rollback, page, retro, person; pull request, merge, deploy, pager, guardrail) | P (review-kommentaren: en agent kan åbne pull requesten, men den kan ikke sidde i reviewet og stå til ansvar for den) | Five phrases, taken literally (fem af opslagets egne sætninger oversat til hvad de kræver om tirsdagen: you own the people · the health of the team · the soundness of its engineering · beyond individual experiments to shared practice · delivery flow, reliability and team health) | review-åbning, fem-fraser-struktur, review-register, engelsk dokument, to sider uden for sidste seks; ærlig mangel: software-ingeniørbaggrund, DORA som sprog, AWS/containers; kulturordet »Something went wrong« brugt som ansøgerens eget benchmark |
| #254 | airteam a/s, Hillerød — Projektleder til større ventilationsprojekter (dansk opslag; afdelingsleder Michael B. Demant) | Indreguleringen — nyt register, dansk (tryk, luftmængde, spjæld, måling, tolerance, afvigelse, indreguleringsrapport, det første år) | Q (den anden dato: den, der står i kontrakten, og den, der står i hovedet på dem, der skal bruge bygningen) | Kanalvejen (syv stationer fra indtag til drift — indtaget · aggregatet · kanalerne · spjældene · rummene · målingen · driften, hver med sin egen måde at gå galt på) | kanalvejs-struktur, indregulerings-register, dansk dokument, og bevidst intet genbrug fra #223 (samme virksomhed: åbning B, Problemkataloget, Kundeservice); ærlig afgrænsning af ventilationserfaringen (Ventek-Air 2022 + AMU) |
| #255 | Kemp & Lauritzen — Teknisk ansvarlig, Gribskov Svømmehal (dansk opslag; driftschef Erik Rasmussen, 61 91 78 00) | Badevandet — nyt register, dansk (klor, pH, bundfald, cirkulation, filter, prøve, journal, tilsyn, dosering) | R (gæsten kl. 06.15, der ikke ved, at nogen målte vandet kl. 06.00 — og ikke skal vide det) | Hvem opdager det først (vandet · luften · varmen · anlægget · sikkerheden · naboen — seks fejlkilder i den rækkefølge, de bliver opdaget) | opdagelsesstruktur (ny: rækkefølgen af opdagelse i stedet for faser eller temaer), badevands-register, dansk dokument; intet genbrug fra #239/#207 (K&L: Akkorden, Regnestykket) |
| #256 | Evondos Group — Senior Project Manager, PMO (engelsk opslag; hybrid, dansk kontrakt mulig; reference til Head of PMO; M&A-integrationer og nye markedsindgange) | The Decision Log — nyt register, engelsk (decision log, date, owner, option rejected, gate, benefit, handover, steering group) | S (enheden: et projekt hos Evondos måles ikke i euro, men i minutter en plejer ikke bruger på at tælle piller — og det tal skal nogen ind og kontrollere efter overdragelsen) | The Gates (seks porte med hver deres dokument: business casen · planen · styregruppebeslutningen · implementeringen · overdragelsen · gevinsten, plus PMO'et selv som syvende afsnit) | enhedsåbning (ny: gevinsten som måleenhed i stedet for beløb eller tid), gate-struktur med ét dokument pr. port, decision-log-register, engelsk dokument; ærlige afgrænsninger: ingen post-merger-integration ledet, ingen EU MDR (GMP/FDA/EMA i stedet), ingen Lean/Six Sigma-certificering og ingen markedsindgang; PRINCE2 bekræftet af brugeren 14.11.2026 |
| #257 | FalCom A/S (GN Group), Ballerup — Sales Engineer, requisition R30550 (engelsk opslag; rapporterer til Stephan Meijers, Head of Sales; frist 15./16.11.2026, løbende vurdering; baggrundscheck) | The Trial — nyt register, engelsk (baseline, scenario, noise, attenuation, radio, intercom, operator, acceptance, finding, report) | T (en læsers situation: operatøren i den støjende kabine og montøren i maskinrummet har samme problem — maskinen er højere end den, der skal give ordren, og kravet i udbuddet er næsten aldrig det, der afgør) | The requirement behind the requirement (fem lag: kravet som skrevet · kravet bag det · hvad miljøet gør ved svaret · hvad integrationen kræver · hvad accepten beviser — plus efterspillet) | situationsåbning (ny: en læsers situation brugt som selvstændigt greb), lag-på-lag-struktur fra udbudslinjen til accepten, trial-register, engelsk dokument; intet genbrug fra #256 (Evondos: åbning S, The Gates, The Decision Log); ærligt: ingen pre-sales-titel, ingen defence/tactical/hearing-protection-erfaring — akustikken kommer fra ventilation og maskinrum |
| #258 | Kardex, Danmark — Area Sales Manager (engelsk opslag, nordisk salgsteam, ingen ledelsesansvar; dansk + engelsk kræves, kørekort B; ingen frist — »We review applications continuously«) | The Aisle — nyt register, engelsk (aisle, bin, tote, pick, replenishment, slotting, footprint, cycle time, throughput, uptime) | U (arbejdskraften: det svære i et dansk lager er ikke bygningen, men de tolv mennesker, der skal gå i den — maskinen er svaret, bemandingsproblemet er grunden) | The payback page (fem linjer, der hver skal overleve kundens controller: timerne · kvadratmeterne · fejlene · kapaciteten · prisen for at vente — plus siden efter underskriften) | åbning om arbejdskraften (ny: efterspørgslen efter automatisering forklaret med bemanding frem for teknik), payback-side-struktur med fem linjer og en sjette om driften, aisle-register, engelsk dokument; ærligt: ingen intralogistik/lagerautomatisering solgt og ingen CRM-administration fra en salgsorganisation; salgsrekorden er teknisk salg i eget selskab siden 2023 |
| #259 | GN Hearing (GN Group), Præstø — Technical Project Manager, Production Support & Technical Purchasing, R30687 (engelsk opslag; Component Manufacturing Engineering/Global Operations; frist 5.12.2026) | The Line — nyt register, engelsk (SMD, reflow, stencil, fixture, AOI, calibration, yield, changeover, first article, transport plate) | V (variationen: den sværeste maskine er ikke den langsomste, men den der opfører sig anderledes om tirsdagen — derfor er svaret sjældent nyt udstyr) | From the URS to the audit file (kravet · leverandøren · udstyret · valideringen · ændringen · journalen) | variationsåbning (ny: processtabilitet forklaret som varians frem for hastighed), dokumentkæde fra URS til revisionsmappe, line-register, engelsk dokument; **bevidst intet genbrug fra #257** (samme koncern, FalCom: åbning T, The requirement behind the requirement, The Trial); ærligt: ingen SMD/PCBA-produktion, ingen ISO 13485 (GMP/FDA/EMA i stedet), ingen cleanroom-elektroniklinje |
| #260 | Anonym produktionsvirksomhed, Midtjylland (erwin andersen a/s, stilling **02.11.89**; Berit Dubgaard Lund) — COO / »Wingman til direktøren« (dansk opslag; knap 50 medarbejdere; byggebranchen; ejerledet; ingen frist, løbende indkaldelse) | Ordrebogen — nyt register, dansk (ordre, leveringsdato, lager, pluk, fragt, reklamation, dækningsgrad, indkøb, leverandør) | W (escaleringen: det er ikke direktørens timer, der er problemet, men antallet af gange om dagen nogen spørger ham om noget, de selv kunne have afgjort) | Ugen (mandag ordrebogen · tirsdag leverancerne · onsdag indkøbet · torsdag kunderne · fredag tallene · måneden ledelsen) | ugerytme som struktur (ny: ledelseskadence frem for faser, dokumenter eller fejlkilder), ordrebogs-register, dansk dokument; **intet genbrug fra #249** (samme rekrutteringsbureau, også anonym produktion: åbning L/nummeret, Køen, Tegnestuen); ærligt: ingen COO-erfaring i en 50-mands virksomhed — skalaen er 8/14/25/12; brugerbeslutning 14.11.2026: **»Jeg flytter gerne«** til Midtjylland |
| #261 | Zeekr EU (Geely Holding Group), København — Operations & Logistics Manager (engelsk opslag; dansk ledelsesgruppe; afdeling Sales and Commercial Operations; CV på engelsk; ingen frist, løbende selektion) | The Quay — nyt register, engelsk (quay, vessel, terminal, gate-out, VIN, PDI, prep, transport damage, storage, registration) | X (fejlen før den blev dyr: der er ét sted i kæden, hvor en fejl stadig er billig — på kajen, før registrering, klargøring og kunde) | Five contracts (logistikleverandøren · terminalen · klargøringen · forhandlernettet · transportbenet — plus den plan, man ikke kan skrive kontrakt om: forecastet) | fejlpunkt-åbning (ny: fejlkostnadens placering i kæden frem for tab, fravær eller varians), kontraktstruktur med fem SLA'er og en sjette, der ikke kan kontraheres, quay-register, engelsk dokument; ærligt: ingen automotive, ingen bilLogistik, ingen dansk luksusafgift, ingen forhandlernetværk |
| #262 | Arla Foods, Vejle (ref. 112195) — Logistics Operations Manager, dansk 3PL-lager- og transportsetup (engelsk opslag; rapporterer til Janni Jepsen, Director Warehouse & Outbound Logistics; løbende vurdering) | The Cold Chain — nyt register, engelsk (cold chain, shelf life, pallet, batch, picking, replenishment, temperature, hold, inventory accuracy) | Y (holdbarheden: mælk har ikke en leveringsdato, men en holdbarhed — og de sidste dage på hylden er dem, kunden dømmer os på) | Choose it, contract it, steer it — or end it (3PL-partnerens livscyklus: beslutningsmaterialet · aftalen · den ugentlige styring · exit og re-udbud) | holdbarhedsåbning (ny: en fysisk tidsgrænse i produktet som hele kædens ur), livscyklusstruktur med fire faser og exit inkluderet, cold-chain-register, engelsk dokument; ærligt: ingen 3PL-erfaring, ingen mejeri/fødevare og ingen HACCP; brugerbeslutning 14.11.2026 (Midtjylland-svar): **flytter gerne** — her formuleret som rede til at flytte til Vejle-området |
| #263 | DAVA Foods, Hadsund — Chef for Producentsamarbejde (dansk opslag; æg og ægprodukter; en del af Danish Agro-koncernen; direkte reference til direktionen; pakkeri og kvalitet som interne medspillere; rekruttering via Sensu, Thomas Bech) | Staldgangen — nyt register, dansk (stald, hus, indsætning, hold, sortering, udbytte, velfærd, tilsyn, foder, leverance) | Z (beslutningen i den anden ende: producenten er ikke en leverandør, man køber æg af, men den der om få uger skal beslutte, hvor mange dyr der skal i huset — ud fra det, han hørte sidste gang, nogen ringede) | Besøget (tallene før du kører · stalden · referatet · næste sæson) | beslutningsåbning i modpartens kalender (ny: kundens/producentens næste beslutning som dokumentets ur, frem for fejlkostnad, holdbarhed eller escalation), besøgsstruktur i fire dele med opfølgningen som tredje, staldgangs-register, dansk dokument; ærligt: ingen landbrugsfaglig uddannelse, ingen landbrugs-/fødevaresektor, ingen producentaftaler, ingen Power BI, ingen ESG-rapportering, ingen dyrevelfærdsaudits |
| #264 | Entreprenør Otto Chrestensen A/S, Arnum/Gram (via Career | a JKS Company; Vibeke Winberg 7332 5756; familieejet siden 1937, 4. generation; jord/kloak/vand/spildevand i hovedentreprise for kommuner og forsyningsselskaber; løbende behandling) | Mandskabstavlen — nyt register, dansk (tavle, sjak, sag, uge, maskine, formand, lærling, omflytning, ferie, reserve) | AA (to gravemaskiner i den ene grøft og ingen i den anden — det er fordelingen fra i sidste uge, ingen så efter i tirsdags) | Fire steder, pengene afgøres (tilbuddet · planen · udførelsen · afleveringen) | ressourcefordelingsåbning (ny: ubalancen i materiel og mandskab som selve ledelsesopgaven), fire faser lånt fra opslagets egen sætning om tilbud/planlægning/udførelse/økonomi plus afleveringen, mandskabstavle-register, dansk dokument; ærligt: ingen anlægsbranche, ingen jord/kloak, ingen hovedentreprise for kommuner og forsyningsselskaber — modsvaret er Biofos som ejerside af spildevand, Ventek-Air med 11 anlæg og eget P&L |
| #265 | Johnson Controls — Business System Leader (BSL), site ikke navngivet i opslaget (engelsk opslag; rapporterer til en leder uden for den lokale organisation; medlem af internationalt BSL-fællesskab; ansøgning via website; løbende vurdering) | The Gemba — nyt register, engelsk (gemba, takt, standard work, andon, kanban, red tag, waste, huddle, cycle time, sustainment) | AB (en Kaizen-uge er let at holde af; tirsdagen tre måneder senere er prøven) | After the workshop (the event · the standard · the escalation · the number · the next event) | sustainment-åbning (ny: tiden efter forbedringen som dokumentets ur), livscyklusstruktur om forbedringens fem faser med opfølgning som fjerde og næste forbedring som femte, gemba-register, engelsk dokument; ærligt: ingen fuld Lean-transformation ledet, ingen serieproduktion, SMED/PFEP/KANBAN ikke kørt i produktion, ingen digital twins |

**Note om formvalg (permanent instruks 04.11.2026):** formen er ikke en skabelon. Kataloget over
ubrugte åbningsgreb, strukturer og registre står i **`master/FORMKATALOG.md`**, og hvert byg skal
vælge en kombination, der ikke er brugt i de sidste seks dokumenter — kontrolleret af
`scripts/style_guard.py`. Kulturfilen `jd/<x>_kultur.txt` bestemmer ordvalget og kontrolleres af
`scripts/policy_check.py --kultur-file` (mindst 60 % af virksomhedens egne udtryk skal genfindes).

**Aktuel spærring (opdateret efter #226):** de sidste seks dokumenter har brugt **F** (#226),
**A** (#225), **D** (#224), **B** (#223), **E** (#222) og **H** (#221). Til næste byg: **G** eller
**J** — helst **G** (spørgsmålet, sidst #219). Struktur: *faserne* (#226), *teserne* (#225),
*ordlisten* (#224), *problemkataloget* (#223) og *før/efter* (#222) er brugt for nylig; foretræk
**Dagsforløb**, **Målestokken** eller **Kunderejsen** med ny vinkel. Register: *designkontor* (#226),
*roll-out* (#225), *forvaltning* (#224), *kundeservice* (#223), *teknisk-driftsnær* (#222) og
*maritim/offshore* (#221) skal hvile; næste gang vælg *produktionslinje* (#212), *valideret
produktion/GMP* (#216), *uptime/kontrolrum* (#215), *ingeniør-præcis* (#209) eller *entreprenør*
(#218). Undgå: konsekvens-, placerings-, tal- og negationsåbninger, fase-, tese-, ordliste- og
problemkatalog-strukturer samt klokkeslæt-, pulje- og spændingsmetaforik.

**Note om Johnson Controls-serien:** tre dokumenter på to dage — #219 (Sabroe/Holme, fagligt:
*konstruktionsbord · G · målestokken*, 1897/122 °C/95 °C/27 MW), #220 (HVAC-salg/Hornslet:
*kommerciel · I · snitfladerne*, F-gas/kroner/ordrebog) og #221 (marine service-salg/Aarhus:
*maritim · H · beslutningskæden*, port calls/klokkeslæt/10.000 anlæg). Alt tre skiftede hver gang, og
**intet tal og ingen formulering er genbrugt** på tværs. Til en fjerde JCI-ansøgning: register uden
for de tre, åbning uden for G/I/H og struktur uden for målestok/snitflader/beslutningskæde.

**Note om teknisk register:** #214 (*ingeniør-præcis*), #219 (*konstruktionsbord*) og #213
(*teknisk-driftsnær*) er tre beslægtede registre. Forskellen skal kunne høres: #214 taler om
grænseflader, tolerancer og standarder, #219 om komponenter, tryk, temperatur og enheder, #213 om
hvem der tager telefonen. Til endnu et teknisk opslag: vælg et register uden for alle tre, og læg
målingen et andet sted end i åbningen — fx i CV'et, ikke i side 1.

**Note om kunderejsen:** #196 og #218 deler struktur, men ikke greb. #196 var *kundeservice ·
H · rejsen som kundens møde med os*; #218 er *ent**Note om "ingen ansøgning"-fælden:** #222 (HOFOR) er anden gang et opslag bad om *kun CV* —
første gang var #207 (Novonesis), hvor brevformen blev droppet, og fejlen blev rettet i #208. Reglen
står fast: brevet er side 1, også når opslaget kalder det "et par ord om motivation". Det, der
skifter, er længden — #222 har kortere afsnit og en tidligere overgang til det praktiske.

reprenør · F · rejsen som projektets faser med
beløb, dato og entreprenør på*. Til en tredje kunderejse: læg rejsen i kundens kalender (uge for
uge), ikke i vores faser, og skift både åbning og register.

**Note om Banedanmark-serien:** to ansøgninger til samme arbejdsgiver på to dage — #216
(sektionschef, Driftscenter: *uptime/kontrolrum · D (2:59) · teserne*) og #217 (fagchef, Sikring &
Strøm: *rådgivende · A · problemkataloget*). Alt tre skiftede, og **intet tal eller nogen formulering
fra #216 er genbrugt**: #216 brugte kundepunktlighed og driftssprog, #217 bruger elektrificeringstal,
projektering og fagsprog. Til en tredje Banedanmark-ansøgning: vælg et register uden for begge,
en åbning uden for A/B/D og en struktur uden for problemkatalog/ordliste/teser/beslutningskæde, og
undgå både "2:59" og "41 → 80 procent".

**Sprog:** #214 åbnede med en tidsforskydning, #215 med et tal fra deres resultatplan, #216 med en
negation bygget på en ekstern statistik, #217 med en placering (kvaliteten afgøres et andet sted).
Næste dokument skal skifte rytme igen — fx en åbning med et spørgsmål kunden stiller, eller et
konsekvensgreb, og en kadence med længere, fortællende sætninger i side 1 og korte hug i CV'et.

## #267 LEGO — Engineering Management System Development — 04.11.2026
Åbning **AD** (den formelle ejer og den faktiske bruger); struktur **From need to trusted practice**; register **The Interface** (ejerskab, brugerbehov, grænseflader, backlog, feedback og livscyklus). #266 Turner & Townsend blev fusioneret som uafsluttet udkast og er ikke registreret som færdig ansøgning.

## #268 LEGO — Industrial Engineer, Prepack — 04.11.2026
Åbning **AE** (den første bruger af en pakkeinstruktion); struktur **From product to pack**; register **The Packing Instruction** (produktkrav, produktionsdata, instruktion, fabrik, spørgsmål, rettelse). Skiller sig fra #267s ledelsessystem og organisatoriske interface.

## #269 LEO Pharma — Maintenance Support Professional — 04.11.2026
CV med motivation (intet separat brev efter opslagets instruktion). Åbning **AF** (drift og dokumentation gennem overgang); struktur **Keep running, close responsibly**; register **The Maintenance Record** (tilgængelighed, anlæg, afvigelse, årsag, handling, dokumentation). Skiller sig fra LEGO #268 og #267.

## #269 revision — LEO Pharma Maintenance Support Professional
Genopbygning af samme opslag, ikke en ny ansøgning: åbning **AG** (to fabrikker og det kritiske skifte); struktur **Keep, investigate, transition**; register **The Shift Handover**. CV med integreret motivation, uden separat følgebrev. Erstatter forrige #269-form AF / Keep running, close responsibly / The Maintenance Record.

## #272 Aalborg Portland — Mechanical Supervisor — 04.11.2026
Dansk brev og CV: åbning **AH** (forberedelse før et planlagt stop); struktur **Før-stop-under-efter**; register **Vedligeholdsordren**. Bruger bekræfter ingen cementfabrikserfaring og villighed til at flytte til Aalborg. Sidste LEO-revision #269 brugte AG / Keep, investigate, transition / The Shift Handover.

## #273 MME Nordic — Product Manager — 04.11.2026
Åbning **AI** (investeringen skal virke for slutbruger og fabrik); struktur **Fra brugerbehov til platform**; register **Produktbeslutningen** (behov, segment, materiale, teknologi, scenarie, risiko, roadmap). Adskiller sig fra #272s vedligeholdsordre og planlagte stop.

## #274 LIEWOOD — Operations & Logistics Team Lead — 04.11.2026
Kort engelsk motivation og CV. Åbning **AJ** (én varestrøm trods to teams og lager); struktur **One flow, two teams**; register **The Daily Flow** (handover, capacity, booking, exceptions, owner, next action). Adskiller sig fra #273s produktbeslutning. Bruger har bekræftet manglende modebranche-, Asien-told-, 3PL- og fashion-fulfilment-erfaring.

## Vestas — Team Leader, Installation Supervisors Team 2, req. 80553
Åbning **AK** (beslutningen på det fjerne site og den støtte, lederen skal sikre); struktur **Decision rights → connection → capacity → learning**; register **The supported decision** (mandat, eskalering, kapacitet, udvikling og samarbejde). Adskiller sig fra LIEWOODs vareflow. Materiale jobfokuseret; international fjernledelse og vindinstallation er ikke opfundet.

## Vestas — Project Manager, Global Repair & Lifecycle, req. 78832
Åbning **AL** (en forbedrings værdi afgøres af driften efter overdragelse); struktur **Case → delivery → ownership → benefit**; register **The operational handover**. Adskiller sig fra #276s lederstøtte på distancerede sites. Sporfagligt/branchemæssigt og tværnationalt erfaringsgab ikke opfundet.

## Vestas — Installation Supervisor, req. 75841
Åbning **AM** (den sikre start på et skiftende site); struktur **Before work → execution → checks → handover**; register **The site day**. Adskiller sig fra #277s projektbusinesscase og overdragelse. Vindinstallation og rejsesamtykke er ikke opfundet.

## Vestas — Lead Specialist, Technical Integration, req. 76735
Åbning **AN** (fabrikkens dokumenterede produktionskrav før ramp-up); struktur **Requirement → evidence → review → learning**; register **The manufacturing evidence**. Adskiller sig fra installation supervisors site-day. Centrale specialistgab og foreslået støtte er klart adskilt.

## Vestas — Senior Offshore Product Manager, req. 79771
Åbning **AO** (serviceydelsen som langsigtet kunde- og leveranceløfte); struktur **Need → case → offer → adoption → performance**; register **The service promise**. Adskiller sig fra #279s manufacturing evidence; offshore-produktansvar og GTM-resultater er ikke opfundet.

## Vestas — Head of VPMS, req. 78810
Åbning **AP** (en global standard har først værdi i den daglige lokale beslutning); struktur **Standard → baseline → leadership → sustainment**; register **The working standard**. Adskiller sig fra #280s service promise; global multi-plant ledelse er ikke opfundet.

## Getinge — Product Security Lead
Åbning **AQ** (sikkerhedens sporbare beslutninger på tværs af produktets levetid); struktur **Requirements → accountable review → evidence → learning**; register **The accountable security decision**. Adskiller sig fra VPMS' lokale produktionsstandard. Produktcybersikkerheds- og myndighedskompetencer er ikke opfundet.

## Ringsted Kommune — erhvervsplanlægger
Åbning **AR** (virksomhedens placering bliver først realiserbar, når hensyn og forsyning hænger sammen); struktur **Behov → afklaring → høring → beslutning**; register **Den realiserbare plan**. Adskiller sig fra #282s produktcybersikkerhed. Lokalplan- og myndighedserfaring er ikke opfundet.

## DTE — maskinmester, Ribe (03.11.2026)
Åbning: sammenhængen mellem driftssikkerhed, energi og sikkerhed i savværkets materialeflow. Struktur: driftskritikalitet → energidata → sikker implementering → beslutning og lærlinge. Følgebrev udelukkende om opgaven; dokumenterede kandidatfakta i CV. Ingen udokumenteret PLC-, ISO 50001- eller CE-erfaring påstået.

## MeelunieGPI — Technical Manager (03.11.2026)
Opgavecentreret åbning: commissioning-viden til skalerbar drift. Struktur: anlægskritikalitet → vidensoverdragelse og team → lager/system → KPI og investeringsvalg. Intet kandidatindhold i følgebrev; dokumenteret erfaring og fødevaregab i CV. Opslaget ønsker kun CV; samlet format jf. brugerens instruks, afvigelse oplyses.

## ELCON — Junior Planlægger 679 (03.11.2026)
Åbning: kundens vej fra bestilling til installation. Struktur: samtale → booking → ændringer → fælles prioritering. Følgebrev handler om opgaven, CV om dokumenteret erfaring; direkte callcenter- og ladestanderhistorik er ikke opfundet.

## ELCON — Junior Planlægger 679 — masterdesign-genopbygning (16.11.2026)
Samme register, åbning og struktur som ovenfor; ændringen gælder formen, ikke sproget. Dokumentet er genopbygget i det uploadede masterdesign (navy banner, sektionsbannere, blå punkter, 90-dages-tabel) efter brugerens melding om, at displayets design var ændret; reference er den uploadede `Resume.pdf`. Brevet er udelukkende om opgaven; CV'et bærer den dokumenterede erfaring, P&L/akkord, AI, Data Power, uddannelse og resultater. Nye afsnit: profil, kernekompetencer, tjekliste før bekræftet booking. QA: 4 sider/.56, ATS 17/0, 0 tekstbokse, 0 spalter.


## Welltec — Technical Manager, Well Completions Services (RCP-001698) — 03.11.2026
Åbning **AC** (completion-jobbet afgøres før værktøjet når brønden: design basis, barrierer, konfiguration og grænser skal stemme); struktur **Basis → readiness → execution → investigation → teach-back**; register **The Completion Record**. Ved brugerens feedback om AI-præg blev brevet skrevet om til sammenhængende, naturlig opgaveprosa uden punktliste-/konsulentskabelon eller nøgleordsblok. CV'et beskriver dokumenteret arbejde i direkte sprog og markerer kompetencegabet tydeligt. WAB/WFV/DHA er researchkontekst, ikke kandidatens erfaring. Direkte Well Completions, Torque & Drag, barrier-design og petroleum degree er ærlige kompetencegab; 90-dages læringsplan fastholder, at teknisk myndighed følger Welltec-kvalifikation og delegering. QA: 3 sider; ATS 27/27 i kontekst; 9 MasterDoc-tabeller, ingen tekstbokse/spalter; alle sider visuelt kontrolleret.


## Region Hovedstaden — Fagleder for projekter, Rigshospitalet, job 271227 — 16.11.2026
Åbning **hospitalet kan ikke holde pause** (den daglige drift fortsætter under byggeri); struktur **Porteføljerutme → beslutning → fælles metode → ledelse**; register **driftsvindue, portefølje, milepæl, beslutningsvej, aflevering**. Følgebrevet er jobfokuseret, mens CV'et kortlægger 16 krav til konkrete kompetencer og resultater. Kandidaten bekræfter alle krævede kompetencer; ingen generisk gap-disclaimer. CEJ's egne ord om foretrukken samarbejdspartner, værdiskabende og bæredygtige løsninger, trygge rammer og værdierne tillid/åbenhed/helhedssyn/professionalitet er indarbejdet. QA: 4 sider; policy 16 krav + 14/14 kultur; ATS 28/28; alle sider visuelt kontrolleret.


## Novonesis — Project Manager for site Hørsholm, JR114207 — 16.11.2026
**CV-only**, per employer: no cover letter/photo; brief motivation in CV. Form: *purpose → project evidence → experience*; register *food safety, product integrity, customer trust, programme delivery, site implementation*. Motivation connects Novonesis’ biology purpose to facility improvements without claiming direct food-safety expertise. No forced 5+ years numeric claim; experience dates are shown. B.Tech and PRINCE2 exact; no MSc or presentation experience invented. QA: 3 pages, 28/28 selected ATS terms, all pages visually reviewed; 8/8 selected employer phrases.

## Novonesis — Project Manager for site Hørsholm, JR114207 — format revision
Brugeren korrigerede leveranceformen: JD'ens "no cover letter"-anvisning skal ignoreres; genopbyg i sædvanligt format med følgebrev side 1 og CV bagefter. Brevet er job-/løsningsfokuseret: global mad-/fødevaresikkerhed skal blive til brugbare lokale rutiner, fælles projektstyring, change engagement og beslutningsklare rapporter. CV'et bærer kandidatens dokumenterede beviser. Erstatter den CV-only-udgave fra PR #295 som den aktuelle lokale fil; PR #295's allerede mergede udgave bevares historisk.
| #Gladsaxe | Gladsaxe Kommune — Ingeniør eller lignende til Ejendomscenteret (ansøgningsfrist 02.12.2026) | Bygningspulsen (brugere, energidata, indeklima, automatik, vedligehold, komfort, drift) | K (modstriden: energiforbrug og indeklima skal leveres sammen) | Bruger → måling → tiltag → drift | Dansk kombinationsdokument med jobfokuseret brev side 1 og CV efterfølgende; 90-dagesplan og 21-rækkers kravmatrix. Dokumenterede HVAC-, styrings-, SCADA-, energiforbedrings- og driftsbeviser koblet til opgaven. Ingen påstand om erfaring med Gladsaxes Dalux, EG Omega, Energy Projects, Digital Bygningsdata, kommunale skoler eller indeklimamålinger. Gladsaxestrategien 2022–2026 og Strategi for Grøn Omstilling 2021–2030 undersøgt. |

## Jones Engineering — Electrical Package Manager, Copenhagen (145571) — 03.11.2026
Åbning **D** (tre frigivelseschecks før et elektrisk workfront åbnes); struktur **Workfront readiness → weekly control → handover**; register **Package Execution**. Jobfokuseret brev med praktisk daglig/ugentlig kontrolrytme og første 30/60/90 dage; CV'et forankrer hvert opslagspunkt i dokumenterede beviser. Ingen påstand om tidligere titel som Electrical Package Manager eller datacenterleverancer. 3+ års tilsvarende elektrisk kontrakt-/projektansvar er knyttet eksplicit til ELOHVAC fra maj 2023, ikke fremstillet som anciennitet i den præcise titel. QA: 4 sider; 19/19 krav med mindst 110 tegn; kultur 9/9; ATS 35/35; alle sider visuelt gennemgået.

## Vestas — Team Leader, Field Operations Resource Team, req. 75708 — 04.11.2026
Engelsk motivationsbrev og CV; åbning **AK** (deployment kræver mennesker, der er klar og støttet); struktur **People, readiness, deployment**; register **The Readiness Conversation** (wellbeing, skills, training status, compliance, capacity, follow-up). Skiller sig fra #274s vareflow. Ingen påstand om offshore vind, flytning eller UK-arbejdstilladelse.

## Nykredit — Run Operations Lead — revision 04.11.2026
Åbning **Fejlen i overdragelsen** (stop uden kendt ejer); struktur **Overblik, aftale, kontrol**; register **Driftsaftalen**. Systematisk første løsninger til PLC, Power Platform, Polen og citizen development, tydeligt adskilt fra dokumenteret erfaring. Bruger bekræfter praktisk platformadministration, uspecificeret fuldt PLC-ansvar og egen AI-kodet platform.

## Weibel — Produktionsleder, elektronikproduktion — 04.11.2026
Åbning **Det næste skift**: en plan, der kan overtages under vækst; struktur **Plan, signal, forbedring**; register **Fra afvigelse til kapacitet**. Bruger bekræfter flere områder i elektronikproduktion og vækstledelse hos ARJ, men ikke konkrete teknikker eller målte vækstresultater.

## Valcon — Associate Partner, Operational Transformation — 04.11.2026
Åbning **The four-way commitment**: kunden ser én transformation, der kræver fire parallelle forpligtelser; struktur **Shape, deliver, expand**; register **From decision to measurable change**. Team, kommerciel udvikling, kundeleverance og serviceudvikling gives lige vægt, med dokumenteret erfaring og konkret foreslået første tilgang.

## Aluline — Produktionsleder, anodisering — revision 04.11.2026
Åbning **Emnet på kanten**: CNC-emnets værdi skal beskyttes i overfladebehandlingen; struktur **Sikker drift, sporbar kvalitet, læring**; register **Badet og emnet**. Brugerbekræftet ingen praktisk anodisering eller kemisk badkontrol; oplæring og faglig bemyndigelse indgår synligt.

## EICO — Teknisk chef — revision 04.11.2026
Åbning **Når fejlen står i køkkenet**: kunden har brug for en løsning, ikke intern overdragelse; struktur **Afklar, løs, lær**; register **Fra sag til løsning**. Bruger bekræfter produktservice, reklamationer/garanti, international leverandørdialog og vilje til at flytte til Brønderslev.

## COWI — Technical Lead, Substation Automation and Communication, 61798 — 04.11.2026
CV alene, intet foto eller ansøgningsbrev. Åbning **The handoff between systems**; struktur **Interfaces, evidence, readiness**; register **The interface record**. Stations- og clearanceoplysninger fra brugeren; specifikke systemer, datoer og anlæg samt bemyndigelse kræver verifikation.

## NNE — Director, PLC Systems, req5144 — 04.11.2026
CV med integreret kort motivation, intet foto eller særskilt brev. Åbning **Seventy people, one delivery**; struktur **Direction, capacity, capability**; register **The capability bridge**. Brugeren bekræfter mindre ledelsesspænd, PLC-ledelse uden projektdetaljer og fremmøde på begge lokationer.

## Royal Unibrew — Teamleder Filling Faxe, req3180 — 04.11.2026
Åbning **Sikkerhed før start**; struktur **Sikker start, stabilt skift, læring**; register **Dagens linje**. Sikkerhed, kvalitet og effektivitet via nærværende ledelse og samarbejde; bruger bekræfter erfaring fra anden procesindustri og pendling til Faxe.

## Fairpris — Head of Service — 04.11.2026
Åbning **Efter installationen**: energiløsningens værdi skal fungere i kundens hverdag; struktur **Lyt, saml, forbedr**; register **Service der følger med**. Brugeren bekræfter erfaring med at skalere flere servicekanaler og flere energiteknologier; konkrete detaljer mangler.

## Dalux — Development Team Lead — 04.11.2026
Opening **Quality and growth together**; structure **Align, enable, improve**; register **Delivery through people**. Product outcomes, quality and people leadership come before experience; software background and degree represented precisely.

| #332 | Samtank A/S — Operations Excellence Manager/Process Manager, Aarhus, job 9762 | Driftskompasset — nyt register (kritikalitet, vindue, reservedel, ændringsejer, portefølje, omkostning, gevinst) | AC (beslutningen før driftsstoppet: oppetiden afgøres af prioriteringen, mens anlægget stadig kører) | Criticality → portfolio → adoption → value (basis · fælles prioritering · standard/gennemførelse · overblik · gevinst) | Åbning **AC**, struktur **Criticality → portfolio → adoption → value**, register **Driftskompasset**. Dansk kombinationsdokument: ansøgning side 1 + CV derefter, trods opslagets CV-only-anvisning. Brevet opstiller terminalernes fælles vedligeholds-, MOC- og porteføljerytme samt 30/60/90-dages leverancer. Kandidatbeviser: Biofos forebyggende vedligehold og kritisk 24/7-procesdrift; ELOHVAC, Novo og Ventek på vedligehold, P&L, energi, CAPEX og tværgående koordinering. Kandidat bekræftede flytning til Aarhus ved ansættelse. Ingen Samtank-/olieterminalerfaring, ATEX-bemyndigelse eller tidligere koncern-dækkende vedligeholdelsesstrategi påstået. QA: 4 sider; 22 krav, alle ≥110 tegn; kultur 8/8; ATS 39/39; alle sider visuelt kontrolleret. |
| #333 | Palsgaard A/S, Juelsminde — Electrician Maintenance Manager | Elvedligeholdets kontrolsløjfe — nyt register (tavle, fejl, arbejdsordre, eftersyn, dokumentation, kompetence, oppetid) | AD (driftsprøven: stabil drift bevises den almindelige produktionsdag efter vedligeholdet, ikke ved selve indgrebet) | Signal → prioritering → udførelse → læring (afvigelse/plan · sikker prioritet · gennemført arbejde · lukning og læring) | Åbning AD, struktur Signal → prioritering → udførelse → læring, register Elvedligeholdets kontrolsløjfe. Jobfokuseret dansk brev + CV i masterdesign. User confirmed personal approval as fagligt ansvarlig, relocation to Juelsminde, and similar statutory inspection/documentation processes; no direct DKV-system ownership claimed. Palsgaard mission/values/ESG/roles researched in INTEL §58. |
| #334 | Danfoss / DEVI — Senior Manager, Product Management, Req. 52521 | The Product Decision Record — product-line/customer/case/price/gate/manufacturing/launch/return | AE (The product promise is decided before launch: the installed solution reflects upstream portfolio and launch decisions) | Customer evidence → portfolio choices → launch readiness → in-market performance | English combined application + CV, target Kolding; candidate confirms relocation and up to 30 travel days for this role. ARJ portfolio responsibility for electric motors/pumps/submersible pumps and pricing/lifecycle choices newly confirmed; direct team was production/technical (12), no direct-report product managers. Build candidly distinguishes ARJ portfolio ownership, ELOHVAC service P&L and Novo CAPEX delivery; no unsupported sales/margin/launch metrics. Research logged INTEL §59. |
| #335 | Jones Engineering — Electrical Supervisor / Construction Supervisor, Copenhagen, 145572 | The Tagged Circuit Record (area/system · drawing revision · contractor · inspection · tag · test · snag · commissioning) | AG (output accepted, not merely installed) | Ready to build → install to specification → prove and tag → hand over to commissioning | English combined application + CV with detailed requirements matrix (five pages). Candidate confirms 3+ years comparable electrical site supervision, fluent English, Danish LV/MV/HV authorisation, no listed UK tickets, and no First Aid; user explicitly chose to proceed transparently. No UK equivalence, BS 7671 knowledge, UK tickets or tag-system experience invented. Research INTEL §57. |

## Prinfo / partner — produktionsleder — 04.11.2026
Åbning **Fra ordre til levering**; struktur **Planlæg, følg op, forbedr**; register **Sikker drift og bedre flow**. Kunden og daglig drift først; konkrete cashflowhandlinger er forslag, ikke påstande.

## PRONOR — Servicechef / afdelingsleder KBH — 04.11.2026
Åbning **Når anlægget stopper**; struktur **Lyt, prioritér, følg til dørs**; register **Fra driftsstop til drift**. Kundens drift og teamets praktiske kapacitet først; første tiltag er forslag, ikke påstande om PRONORs eksisterende rutiner.

## Gentofte Ejendomme — driftsleder — 04.11.2026
Åbning **Når brugeren åbner døren**; struktur **Retning, råderum, relationer**; register **Bygninger der fungerer i hverdagen**. Brugeren bekræfter ejendomsdrift, selvstyrende medarbejdere og portefølje uden detaljer; intet tidligere antal lokationer opfundet.

## Nexel — manager kundeprojekter 10–0,4 kV — revision 04.11.2026
Åbning **Når en kunde skal tilsluttes**; struktur **Fælles retning, fælles metode, sikker aflevering**; register **Fra kundeaftale til dokumenteret net**. Ny brugerbekræftelse af direkte netarbejde og mindst tre års projektledelse/entreprisestyring uden projektdetaljer.

## Siemens Energy — Head of Primary Engineering 306962 — 04.11.2026
Opening **A safe substation is designed as a system**; structure **People, interfaces, assurance**; register **The primary engineering interface**. Candidate confirms broad primary engineering and both standards; technologies and detailed tasks unspecified and not invented.

## DIS/CREADIS — senior stærkstrømsingeniør — 04.11.2026
Åbning **Forbindelsen til elnettet**; struktur **Krav, valg, verificering**; register **Fra netkrav til verificeret anlæg**. Brugerbekræftet bredde i alle oplistede tekniske områder samt AutoCAD, SEE og EPLAN uden projektdetaljer.

## Aceve / KlarPris — Development Lead — 04.11.2026
Opening **The tradesperson waits for the answer**; structure **Clarify, build, learn**; register **From request to trusted delivery**. Hands-on AI and leadership confirmed, conventional engineering/release experience narrower; M&A and large rebuild not claimed.

## Coor Property — Driftschef / Operations Manager 398149 — 04.11.2026
Åbning **Den drift kunden mærker**; struktur **Retning, indsigt, handling**; register **Leverancen mellem mennesker og aftaler**. Bruger bekræfter ledelse gennem ledere, forecast og kontraktopfølgning uden arbejdsgiver, periode eller omfang.

## Coor Property — Driftschef, revision — 04.11.2026
Brugeren afviste tidligere udgave og ønskede stærkere professionelt ledelsessprog og konkrete løsninger. Åbning **Den aftalte leverance**; struktur **Hold, kunde, forretning**; register **Ledelse gennem ansvar**. Inkluderer forslag til 30/60/90 dage og fjerner intern afklaringsjargon fra modtagerens dokument.

## Coor Property — ny opbygning 04.11.2026
Åbning **Når ejendommen fungerer**; struktur **Hold, kunde, økonomi**; register **Driftschefens beslutninger**. Jobfokuseret, naturlig lederkommunikation, konkrete prioriteringer og 90-dages forslag uden intern kontroljargon eller opdigtede fakta.

## Coor Property — selvstændigt CV 04.11.2026
Format: målrettet tosidet CV uden ansøgning eller 90-dagesplan. Åbning med rolle og relevant ledelsesprofil; erfaring i omvendt kronologi, understøttet af konkrete resultater og uddannelse.

## Coor Property — genopbygget CV 04.11.2026
Enkeltspaltet, typografisk CV uden farvede banner-tabeller; profil, kort ledelsesoverblik, erfaring i omvendt kronologi og uddannelse. Jobnære fakta og resultater prioriteres frem for planer og løse påstande.

## Coor Property — genoprettet masterformat 04.11.2026
Form som `Resume.pdf`: navy navnebanner, blå undertitel og punkter, navy sektionsbjælker, ansøgning efterfulgt af CV. Brevets greb: ejendommen og den aftalte leverance; handlingspunkter om ledelse, kunde, sikkerhed, økonomi og forbedring.

## Coor Property 398149 — 04.11.2026
Masterformat; opgaveførst-åbning om kundens daglige og langsigtede drift. Løbende prosa med overskrifter om ledernes beslutningsrum, kontraktens konkrete leverance og styring med plads til handling; CV følger dokumenterede erfaringer og resultater.

## Københavns Kommune — varmeforsyning 04.11.2026
Masterdesign; åbning om forsyningssikkerhed, økonomi og klima. Struktur: efterprøveligt datagrundlag, sammenlignelig samfundsøkonomi, myndighedsproces og samarbejde. Konkrete forslag adskilt fra dokumenteret teknisk erfaring.

## København — varmeforsyning, master-CV-genopbygning 04.11.2026
Opbygning som det uploadede `Resume.pdf`: navy banner, blå punkter, ansøgning og CV med profil, kompetencer, detaljeret erhvervshistorik og uddannelse. Opgaveførst-greb: fra projektforslag til gennemskuelig beslutning.

## Lyngby-Taarbæk Forsyning — Mølleåværket 04.11.2026
Masterdesign og opgaveførst-åbning om rensekvalitet, vedligehold og projekter. Struktur: sikker drift, mennesker, dokumentation, data og økonomi. BIOFOS-erfaring i CV, fremtidige proces- og miljøopgaver som forslag.

## Mølleåværket — masterstil igen 04.11.2026
Tidligere uploadet format med navy banner, blå punkter, profil, kompetencer, uddybede ansættelser og første prioriteringer; opgavefokus på drift, arbejdsmiljø, miljøkrav, driftsdata og økonomi.

## Mølleåværket — RegionH-reference 04.11.2026
Som `Shahram_Ajloo_RegionH_FaglederProjekterRH`: jobfokuseret brev, profil, krav/løsning, styringsmodel, resultater, CV og separat 90-dagesplan og samarbejdsafsnit; forslag markeres som fremtidige handlinger.

## Mølleåværket — sproglig revision 04.11.2026
Brugerens feedback: CV-sproget virker uprofessionelt. Revideret kompetencer og erhvervserfaring til mere direkte fagsprog og sammenhængende sætninger; RegionH-layout fastholdt.

## Mølleåværket — genfremsendt opslag 04.11.2026
Professionelt, direkte ledelsessprog; opgavebaseret brev med konkrete handlinger, RegionH-referenceformat, CV, prioriteringer og 90-dagesplan. Forslag adskilt fra dokumenteret erfaring.

## Arla Demand Planning & S&OP — 04.11.2026
Engelsk, professionelt forretningssprog; arbejdsgiverens regionale beslutningsbehov og lokalt forecast-ejerskab først. Master/RegionH-layout, planlægningsramme og foreslået 90-dagesplan; tidligere erfaring og forslag holdes adskilt.

## Mølleåværket — ny version efter afvisning 04.11.2026
Nyt, konkret driftsorienteret brev med sammenhæng mellem foreslåede handlinger og relevante erfaringer. RegionH-layout, CV med opgaveorienterede kompetencer og 90-dagesplan; naturligt ledelsessprog.

## Vestforbrænding HaloSep — 04.11.2026
Joborienteret brev med sikker procesdrift, medarbejderdialog, operatørvedligehold og opfølgning på afvigelser; konkret erfaring fra teknisk drift og ledelse. Naturligt ledelsessprog og RegionH-masterlayout.

## Baringa Power Market Advisory — 04.11.2026
Engelsk rådgivningssprog og kunde-/investeringsbeslutningen først; separate fremadrettede metoder med markeds- og transaktionsspecialister. RegionH/masterstil og 90-dagesplan med tydelig skelnen mellem erfaring og forslag.

## NIRAS fjernvarme — 04.11.2026
Professionelt rådgiversprog med kundens komponentbeslutning som åbning; onsite/office, sikker nedlukning og tværfagligt samarbejde i fokus. Master-/RegionH-format og forslag til arbejdsform frem for udokumenterede tidligere fjernvarmeprojekter.

## Philips Health Systems — 04.11.2026
Engelsk, direkte kommercielt ledelsessprog; kundebehov og country playbook først, tværfaglig klinisk kvalitet og personaleudvikling. RegionH/masterlayout; skelnen mellem overførbar dokumenteret erfaring og fremtidige tiltag.

## Johnson & Johnson Site Contracting — 04.11.2026
Engelsk masterstil; konkret sammenhæng mellem kontraktafvikling, site activation og patientansvar. Coachende ledelse, country-ekspertise og ansvarlig AI som foreslået tilgang; ærlig skelnen mellem teknisk farmaprojekt og kliniske forsøg.

## Bavarian Nordic — 04.11.2026
Dansk, kort motiveret teknisk CV frem for ansøgning efter opslaget. Fokuserer på fejlfinding, driftsstabilitet og GMP-idriftsættelse, med samarbejde og konkrete foreslåede arbejdsgange i masterformat.

## Bavarian Nordic Drug Substance — 04.11.2026
Engelsk CV i masterstil med motivation og operationelle samarbejdsforslag; teknisk farmaproduktionsarbejde adskilles tydeligt fra CIP/SIP-procesansvar. Ingen separat ansøgning da opslaget efterspørger CV.

## Kirby — Electrical Construction Manager, 04.11.2026
Engelsk masterstil med arbejdspladsens konkrete afhængigheder som åbning. Opbygning efter mobilisering, daglig sikkerhed/fremdrift, variationsstyring og afleveringskvalitet; resultat adskilt fra foreslået arbejdsgang.

## Factbird Engineering Manager — 04.11.2026
Engelsk people-first ansøgning i masterstil; udviklerens forventninger, tillid og vækst som åbning. Konkret fair performance-ledelse, kontekstbaserede målinger og AI-samarbejde med Tech Leads, med industriel kundeforståelse.

## Factbird Engineering Manager — udvidet revision, 04.11.2026
Efter brugerens kritik: væsentligt mere fyldig lederprofil og erfaringsbeskrivelse i samme masterformat. Udviklerledelse, forretning, teknisk AI-arbejde, forbedringsmetoder, uddannelse og Factbird-90-dagesplan fremhæves uden at tilskrive generel erfaring en opfundet arbejdsgiver.

## Silvan Greve — Varehuschef, 04.11.2026
Dansk, kundens konkrete boligprojekt og medarbejdernes hverdag er udgangspunkt. Fyldigere CV med lederværktøjer, driftserfaring, personlig motivation og 90-dagesplan i masterformat; valgfri ansøgning leveres samlet med CV.

## Genmab Senior Manager QA GDP — 04.11.2026
Engelsk, patient- og dokumentationsfokuseret ansøgning og fyldigt CV i masterformat. Den tekniske GMP-baggrund skelnes fra specialiseret GDP-/auditkompetence; fremadrettet samarbejde og kvalificering frem for selvstændigt autorisationskrævende handlinger.

## Vestas Installation Supervisor 75841 — udvidet revision, 04.11.2026
Engelsk masterstil, fyldigere site-/HSE-/kvalitetsprofil og erfaring, foreslåede arbejdsrutiner og første 90 dage. Fair-hiring-persondata og uddannelsesdatoer udeladt; fokus på dokumenteret teknisk ledelse frem for opdigtede vindprojekter.

| Brøndby Fjernvarme · teknisk driftsansvarlig | DA · motiveret CV | Åbning om sammenhæng mellem overvågning, vedligehold og sikker alarmhåndtering; driftsnær opgavetabel og 90-dages opstart | Ingen separat ansøgning; BIOFOS som forsyningsbro |
| #336 | Brøndby Fjernvarme — Maskinmester / teknisk driftsansvarlig | Alarm-til-varme-loggen (tid · signal · område · VEKS/centralgrænse · årsag · beslutning · handling · genstart · normalisering · vedligehold) | AF (Første SMS er ikke en genstartskommando) | Alarm → bekræft signal → vurder varme/tryk/flow → sikker handling → dokumenteret normaldrift → forebyggelse | Dansk kombinationsdokument: jobfokuseret ansøgningsbrev + CV og fuld krav/evidence-matrix. Kandidaten bekræfter praktisk kedelerfaring på Biofos, ingen kedeldriftscertifikater og ingen aktuel sikkerhedsgodkendelse; kan deltage i 14-dages rådighedsvagt og møde inden for 15–30 min. CV'et beskriver Biofos-pumper, HVAC, HV-tavler, SCADA og vedligehold samt kandidatens nye kedeloplysning uden brændselstype, kapacitet eller certifikater. Arbejdsgiveren skal afklare certifikatkrav og sikkerhedsgodkendelsesproces før tiltrædelse. Research INTEL §60. |
| #337 | Energnist — Maskinmester eller tilsvarende, affaldsenergianlægget i Kolding | Skifteholdsloggen — nyt register (signal, skift, afvigelse, sikker handling, vagtlog, overlevering, opfølgning) | AH (en alarm gennem vagtskiftet: beslutningen skal kunne følges af næste kollega) | Signal → beslutning → sikker handling → overlevering → forebyggelse | Dansk jobfokuseret ansøgning + CV + 32-rækkers krav/evidensmatrix. BIOFOS SCADA, 24/7-drift, vedligehold og akut fejlfinding koblet som overførbar erfaring; intet direkte SRO-, forbrændings-, kedel-, turbine- eller røggasrensningsarbejde påstået. B-kørekort, kedelpasser og truckcertifikater uafklarede og ikke hævdet. Research INTEL §98. |
| #338 | Det Kgl. Bibliotek — Teknisk projektleder, Bygningsdrift | Bygningsværkets driftsjournal (anlægsdata, tegning, arbejdsordre, servicebesøg, commissioning, dokumentationsversion, driftsansvar) | AI (afleveringens virkelige prøve er den almindelige driftsdag bagefter, hvor driftsteamet skal finde og bruge de opdaterede dokumenter) | Fra behov til dokumenteret drift (afklaring → udførelse → overdragelse → vedligehold) | Dansk ansøgning, CV og 30-rækkers krav/evidensmatrix. Dokumenteret Novo CAPEX/commissioning/BMS-FMS, Ventek-Air tekniske projekter og ELOHVAC installation/service koblet til bygningsdrift; direkte KB CTS-platform ikke påstået. B-kørekort dokumenteret; sikkerhedsgodkendelsesniveau hemmeligt skal myndighedsverificeres. Research INTEL §99. |
| #339 | Aarhus Universitet — Geoscience tekniker, værksted og felt | Instrumentets signalvej | AK (før ekspedition skal hele kæden fra sensor til datafil bestå en dokumenteret test) | Sensor → signal → data → sikker feltklargøring | Dansk kombinationsdokument: opgavefokuseret ansøgning + CV. Praktisk el-/mekanisk fejlfinding, reparation, elektronikproduktion og teknisk afprøvning koblet til AU's værksteds-/feltopgaver; direkte erfaring med navngivne geofysiske instrumenter, lodde-/kabelteknikker, finmekanik og Windows-optagesystemer ikke påstået. Flytning til Aarhus, 6–8 ugers årligt feltarbejde og ansøgning om sundhedsbevis bekræftet. Research INTEL §100. |
| #340 | SKF Danmark — Technical Sales, SKF Marine | Lifecycle reliability and customer value | AL (marine customers buy confidence across the asset life, not only a component) | Operational need → technical value → commercial follow-through | English application + CV; marine-engineering education/STCW and industrial rotating-equipment/customer commercial experience; no marine-sector key-account, shipboard or SKF product-sales claims. |
| #341 | SKF Danmark — Technical Sales, SKF Marine (job-first rebuild) | Value from vessel uptime to customer partnership | AM (the sale begins with the customer's operating condition, not the catalogue) | Need → fit → business case → account follow-through | English employer-first application + CV; requirement-by-requirement evidence map; culture statements attributed only to supplied advert; no shipboard/SKF-product sales claims. |
| #409 | Frederikshavn Forsyning A/S — Administrerende direktør | Kommerciel-forretningsmæssig | G (spørgsmålet: grænsen mellem ejerkommunens indsigt og bestyrelsens beslutning) | Ordlisten (forsyningssikkerhed, fremtidssikring, dialogmøder, effektiviseringer, koncernstrategi og handleplaner) | Dansk kombinationsdokument: brev side 1 + CV side 2-3 + 27-rækkers kravmatrix side 3-4. Ejerstrategi (22.05.2026) og årsberetning 2025 brugt ordret (21/21 kulturudtryk). JD'ens "synergier" er ikke brugt (forbudt ord); heller ikke "drevet", "robust" eller em-dash. Bestyrelseserfaring, flere forsyningsdriftsgrene og reguleret/offentlig kontekst er brugerbekræftet 23.11.2026; flytning til Frederikshavn-området bekræftet. Research INTEL §241. Humaniseringsgate 25.11.2026: score 100/100; tre ens matrix-åbninger ("Matrixledelse af 2") og to gentagne sætninger omskrevet, så dokumentet ikke rytmer maskinelt. |
| #410 | Ringsted Forsyning A/S — Koordinerende driftsleder i spildevand | Aflæsningen (målepunkt · prøve · driftsrapport · hændelse · justering · næste måling) | AF (et nej, der blev givet i tide) | Beslutningsdagbogen (hvem siger nej til hvad · hvordan målinger bliver fælles grundlag · budgetlægning pr. anlæg · personaleledelsens afgrænsning · projektstyring · fælles indberetning) | Dansk kombinationsdokument: brev side 1 + CV side 2-3 + 22-rækkers kravmatrix side 3-4. Deres eget driftssprog brugt ordret (SRO-anlæg, alarmer på pumpestationer, driftsrapport over dagens aflæsninger, prøver fra tilløb og afløb, slam/sand/ristestof, lovens krav om rensning af spildevand); 29/29 kulturudtryk genfundet (værdigrundlag, formål, medarbejderudvikling og trivsel brugt ordret). Ansvarfordelingen respekteres: den tekniske driftsleder bærer det juridiske myndighedsansvar, den koordinerende har den overordnede ledelse af driftsteamet. Brugerbekræftet 25.11.2026: biologiske og kemiske processer fra Novo Nordisk og ELOHVAC, direkte myndighedskontakt og indberetning, flytning til Ringsted-området, ledelse af driftsteam i skiftehold samt teamledelse på øvrige niveauer. Titrering, kemikaliedosering og slambehandling fremstilles ikke som dokumenteret driftserfaring. Frist 4. januar 2027; modtager info@ringstedforsyning.dk; kontakt afdelingschef Pernille Kimmbech, 6989 8043. QA: ATS 44/44 nøgleord 0 blokeringer, policy 22/22 krav med dokumentation, kultur 29/29, humanisering 100/100, 4 sider, sidste side fyldt 0,92. Stilvariation 3/3 mod #409. |
| #411 | Anonym klient — Maintenance Manager (produktionsanlæg) | The Work Order (asset · symptom · cause · action · parts · hours · verification · closure) | AN (det planlagte vindue: en plante må stoppe i få timer om året, resten er uplanlagt) | Ni ansvar, ét system (opslagets ni driftsansvar i rækkefølge → ét system: anlægsliste · arbejdsordre · shutdownplan · kompetencematrice · månedstal) | Engelsk masterdesign: brev side 1 + CV side 2-3 (uddannelse, sprog, metode, 30-60-90-dagesplan) + 20-rækkers kravmatrix side 4. Opslagets eget sprog brugt ordret (34/34 kulturudtryk); ingen virksomhedsnavn, adresse eller mission overført, da opslaget er anonymt. CMMS, hydraulik, RCM og predictive maintenance skrives som Proposed, ikke dokumenteret erfaring. Rapportering til Director of Plant Performance; Easy Apply. QA: ATS 62/62 nøgleord 0 blokeringer, policy 20/20 krav med dokumentation ≥110 tegn, kultur 34/34, humanisering 100/100, 4 sider (sidebrud 2/3/4), sidste side fyldt 0,98. Stilvariation 3/3 mod #410. Research INTEL §242. |
| #412 | Radiometer Medical ApS — Produktionsleder (Value Stream Manager), Solution Pack | Værdistrømmen (flow · takt · standard work · changeover · spild · gennemløbstid) | C (Stedet: kl. 06.00 ved tavlen på gulvet i Solution Pack) | Ugen (ugerytmen som ledelsessystem, seks faste punkter med hver sin ejer: mandag planen · tirsdag flowet · onsdag standard work · torsdag changeover · fredag tallene · hver dag sikkerheden) | Dansk masterdesign: brev side 1 + CV side 2-3 + 18-rækkers kravmatrix side 4. Opslagets eget sprog brugt ordret (27/27 kulturudtryk, herunder Bring more to life, life comes first, Best team wins, better together, Danaher Business System, quality/delivery/cost/innovation, Join our winning team today). SMED og Kaizen skrevet som anvendt værktøj og planlagte forløb, ikke dokumenterede projekter med tal; intet PL-samarbejde eller PTA-ansvar påstået (skrevet som matrixledelse og engineering-grænseflader). Ingeniørkravet besvaret med B.Tech (EQF6) og elautoriseret maskinmester. Kontakt Senior Manager Anne Wichmann; 1. samtaler uge 48. QA: ATS 77/77 nøgleord 0 blokeringer, policy 18/18 krav ≥110 tegn, kultur 27/27, humanisering 100/100, 4 sider, side 1 fyldt 0,81, side 4 fyldt 0,92. Stilvariation 3/3 mod #411. Research INTEL §243. |
| #413 | atNorth — Strategy Manager | The decision brief (question · assumptions · options · numbers · owner and date · trigger) | E (tidsforskydningen: kapaciteten en nordisk kunde tegner i 2029, formes i dette kvartal) | The five conversations (CEO'ens · bestyrelsens · forretningsledernes · funktionernes · markedets spørgsmål, hver med hvad strategirollen skylder samtalen) | Engelsk masterdesign: brev side 1 + CV side 2-3 (30-60-90-dagesplan side 3) + 19-rækkers kravmatrix side 4. Opslagets eget sprog brugt ordret (28/28 kulturudtryk). Ingen corporate strategy-titel, consulting-baggrund, bestyrelsespræsentationer, datacentererfaring eller geografisk vækststrategi påstået; strategiarbejde dokumenteret som business development og investeringsbeslutninger i ejer-/CTO-roller og beslutningsmateriale til Novo-ledelse. AI-assisterede fordele: DCF/NPV/IRR/scenarier, Python, Claude. Kontakt ukendt i opslaget; intet navn opdigtet. QA: ATS 98/98 nøgleord 0 blokeringer, policy 19/19 krav ≥110 tegn, kultur 28/28, humanisering 100/100, 4 sider, side 1 fyldt 0,83, side 4 fyldt 0,90. Stilvariation 3/3 mod #412. Research INTEL §244. **v2 (25.11.2026):** samme form/register/struktur, teksten omskrevet efter brugerens rettelse om AI-lyd (se master/README.md); `Shahram_Ajloo_atNorth_StrategyManager_v2.docx` afløser v1, gates uændret grønne (humaniser 100/100 uden H11-advarsler, 4 sider, side 1 fyldt 0,88, side 4 fyldt 0,89). **v3 (25.11.2026):** layoutrettelse — erfaringsdelen samlet på side 2 (brugerens "gap inside the resume" var sideskiftet midt i joblisten), decision brief flyttet til side 3; tekst og gates uændrede. |
| #414 | Alstom — Project Quality and Safety Manager | The Car History Book (defect · rework · sign-off · compliance · traceability · closure) | AO (Inspektørens mappe: hvad kundens inspektør åbner mappen til, og hvornår indholdet blev skabt) | Who signs for what (fordeling af ansvar: kundens inspektør · den leverende site · engineering · teamet · journalen) | Engelsk masterdesign: brev side 1 + CV side 2-3 (erfaringsdelen samlet på side 2, WHAT THE RECORD MUST SHOW + 90-dagesplan side 3) + 21-rækkers kravmatrix side 4. Opslagets eget sprog brugt ordret (29/29 kulturudtryk, heraf 3 verificeret på alstom.com). Evidensgrænser skrevet ligeud: ingen jernbaneerfaring, ISO9001/ISO22163, formel auditing, tysk eller Master's-niveau påstået. QA: ATS 90/90 nøgleord 0 blokeringer, policy 21/21 krav ≥110 tegn og tal, kultur 29/29, humanisering 100/100, 4 sider (0,87/0,93/0,57/0,87). Stilvariation 3/3 mod #413. Research INTEL §245. |
| #415 | Koncern IT — Teamleder for elektrikerteamet | Den gode stemning (trivsel · omgangtone · balance · sjov · nysgerrigt fagligt miljø · videreuddannelse) | AP (Trivselsmålingen som første billede: det første, opslaget fortæller om teamet, er ikke teknikken, men trivselsscoren) | De to strømme (planlagt arbejde og pludseligt opståede opgaver i samme uge) | Dansk masterdesign: brev side 1 + CV side 2-3 + 17-rækkers kravmatrix side 4. Opslagets eget sprog ordret (34/34 kulturudtryk). Ærlige grænser ligeud: elautoriseret maskinmester, ikke elinstallatør (ufravigeligt krav adresseres), ITIL gap, datacenter-infrastruktur som bekræftet kompetence. QA: ATS 71/71 ord 0 blokeringer, policy 17/17, kultur 34/34, humanisering 100/100, 4 sider (0,74/0,93/0,43/0,81). Stilvariation 3/3 mod #414. Research INTEL §246. |
| #416 | FUJIFILM Biotechnologies — Vedligeholdelsestekniker Drug Substance | Sammenhold og humor (sammenhold · humor · hjælpsomhed · spiller hinanden gode · ét team · plads til humor) | AQ (De tre hensyn i samme time: stabil drift, høj kvalitet og sikkerhed i det højteknologiske GMP-setup som det operative spørgsmål) | Upstream og Downstream (fabrikkens egen retning: følge processen gennem de to halvdele) | Dansk masterdesign: brev side 1 + CV side 2-3 + 19-rækkers kravmatrix side 4. Opslagets sprog ordret (33/33 kulturudtryk; "dynamisk"/"den rette kandidat"/"passion" aldrig citeret). Bio-udstyr: bekræftet Novo-commissioning (CIP/SIP, tanke, procesrør, instrumentering) + ærligt gap (bioreaktorer, kromatografi). QA: ATS 0 blokeringer, policy 19/19, kultur 33/33, humanisering 100/100, 4 sider (0,71/0,93/0,42/0,86). Stilvariation 3/3 mod #415. Research INTEL §247. |
| #417 | Ørsted — Head Of Tools Coordination & Maintenance | Care, clarity and accountability (care · clarity · accountability · wellbeing · collaboration · dependable) | AR (Mobiliseringsøjeblikket: det øjeblik hvor en kampagne skal bruge værktøjet, og det skal være der, certificeret og klart) | Tool lifecycle (warehouse · maintenance · re-certification · repair · transport) | Engelsk masterdesign: letter p1 + CV p2-3 + 14-rækkers kravmatrix p4. Opslagets sprog ordret (30/30 kulturudtryk; "the right candidate" aldrig citeret). Ærlige grænser: ingen offshore/oil and gas, container solutions/re-certification som nyt via transferable skills. Esbjerg bekræftet (bruger 25.11.2026). QA: ATS 0 blokeringer, policy 14/14, kultur 30/30, humanisering 100/100, 4 sider (0,73/1,00/0,40/0,68). Stilvariation 3/3 mod #416. Research INTEL §248. |
| #418 | Andel — Senior Project Manager, Supply Chain | Andelstanken (formål · fællesskab · tillid · sammenhold · den grønne omstilling) | AS (Hverdagen hos dem, der skal bruge materialerne: kollegerne på elnettet som programmets målestok) | Flowet fra plan til retur (planlægning · indkøb · lager · levering · retur) | Dansk masterdesign: brev side 1 + CV side 2-3 + 15-rækkers kravmatrix side 4. Opslagets sprog ordret (32/32 kulturudtryk, inkl. Jesper Storm Nielsens citat; "den rette kandidat" aldrig citeret). Ærligt gap: SAP S/4HANA/EWM. QA: ATS 0 blokeringer, policy 15/15, kultur 32/32, humanisering 100/100, 4 sider (0,73/1,00/0,33/0,71). Stilvariation 3/3 mod #417. Research INTEL §249. |
| #419 | Forsyning Helsingør — Driftsmester til Helsingør Kraftvarmeværk | Forsyningskritisk hverdag (stabil drift · forsyningssikkerhed · driftsstabilitet · rådighedsvagt) | AT (En uge på et kraftvarmeværk begynder med en vejrudsigt) | De tre anlæg (biomasse · gas · el) | Dansk masterdesign: brev + CV + kravmatrix. Kulturfraser 29/29 ordret. Hilsen Kære Frederik Thygaard og René August Bruun. QA: policy 22/22, kultur 29/29, humanisering 100/100, ATS 0, sider 4. Stilvariation 3/3 mod #418. INTEL §250. |
| #420 | CBRE Global Workplace Solutions — Technical Supervisor | Løsninger der virker i praksis (tillid · tilstedeværelse · sikker drift · tydelig kommunikation) | AU (Brugerne i en bygning ser sjældent en teknisk installation. De ser, om lyset virker) | På stedet, på planen, hos kunden (tilstedeværelse · vedligehold · kundedialog) | Dansk masterdesign: brev + CV + kravmatrix. Kulturfraser 27/27 ordret. Generisk hilsen (ingen navngiven kontakt). QA: policy grøn, kultur 27/27, humanisering 100/100, ATS 0, sider 4. Stilvariation 3/3 mod #419. INTEL §251. |
| #421 | Saildrone — Vehicle Assembly & Service Technician | High standards at the waterline (hands-on · mission-ready · safety · clear communication · field reality) | AV (On the bench, a connector that seats with a click is finished work. At sea, a month of salt) | Assemble, service, deploy (build · service · field deployment) | En-GB masterdesign. Kulturfraser 24/24 ordret. Ærlige gaps i brev OG matrix: ingen PET-clearance før, ingen truck/kran-certifikater, ingen 30+ ft slæb. QA: policy 24/24, kultur 24/24, humanisering 100/100, ATS 0, sider 4. Stilvariation 3/3 mod #420. INTEL §252. |
| #422 | Microsoft (CO+I) — Critical Environment Technician (CET) | Safety mindset, technical judgment (safety · reliability · procedure · learning · continuous improvement) | AW (Most days in a critical environment are uneventful, and that is the point) | By the book (EOPs · MOPs · SOPs) | En-GB masterdesign. Kulturfraser 19/19 ordret. Ærligt: datacenter-erfaring nyt, background check OK, 2-2-7 bekræftet. QA: policy 18/18, kultur 19/19, humanisering 100/100, ATS 0, sider 4. Stilvariation 3/3 mod #421. INTEL §253. |
| #423 | Microsoft Quantum — Senior Wafer-Scale Cryogenic Probing Engineer | Reproducible by design (practical · methodical · documentation · safety · rapid evolution) | AX (In a measurement chain that runs from room temperature down to 1.5 K, a small wiring fault at the top becomes an afternoon lost at the bottom) | Chain, bench, memory (cryo-kæden · målebænken · vidensdokumentationen) | En-GB masterdesign, anden Microsoft-ansøgning (intet genbrug). Kulturfraser 17/17 ordret. Ærlige gaps: kryogenik, quantum, kandidatgrad, eksportkontrol. QA: policy 17/17, kultur 17/17, humanisering 100/100, ATS 0, sider 4. Stilvariation 3/3 mod #422. INTEL §254. |
| #424 | Sweco — Indeklima- og energiingeniør med fagansvar | Sunde bygninger, åbent fag (indeklima · energi · komfort · bæredygtighed · videndeling) | AY (mennesket som måleapparat: Et indeklima findes ikke først i et regneark. Det findes i et klasselokale klokken elleve) | Fag, projekt, marked (fagudvikling · projekterne · kunderne) | Dansk masterdesign, første Sweco. Kulturfraser 26/26 ordret. Ærlig grænse i brev OG matrix: dagslys, akustik, fugt IKKE kerneberegninger. QA: policy 19/19, kultur 26/26, humanisering 100/100, ATS 0, sider 4. Stilvariation 3/3 mod #423. INTEL §255. |
| #425 | Vestforbrænding — Teamleder for Team Røgrens | Forsyning og driftsansvar (forsyning · driftsstabilitet · sikkerhed · teknisk kvalitet · teamudvikling) | AZ (løftet til byen: rørensen som det løfte, anlægget giver byen om varme og ren røggas) | Team, anlæg, udvikling (teamet · anlægget · udviklingen) | Dansk masterdesign, første Vestforbrænding. Kulturfraser 30/30 ordret (JD'ens egne former bevaret, bl.a. "omslætte det til praksis" og "hastighed- og rådighedstab"). Bekræftet 26.11: DCS i procesanlæg (generelt), termisk produktion (generelt), PET gælder. Ærlige nuancer: RCM nyt i navnet, røgrens som specifikt anlæg nyt. QA: policy 20/20, kultur 30/30, humanisering 100/100, ATS 0, sider 4 (0,73/1,00/0,41/0,92). Stilvariation 3/3 mod #424. INTEL §256. |
| #426 | DFDS — Electrification Project Manager | Shore to grid (berth · cable · grid · transition · hands-on delivery) | BA (skibet bliver en bygning: ved kajen med kablet på opfører en færge sig som en bygning paa nettet) | From concept to handover (projektbuen fra koncept over commissioning til drift) | En-GB masterdesign, første DFDS. Kulturfraser 30/30 ordret. Brugerbekræftet 26.11: shore power/charging = ærligt udviklingsområde (JD-inviteret), energy generation = bekræftet generelt, rejse 80-100 dage OK. QA: policy 19/19, kultur 30/30, humanisering 100/100, ATS 0, sider 4 (0,66/1,00/0,49/0,95). Stilvariation 3/3 mod #425. INTEL §257. |
| #427 | Uggerly Installation — Serviceleder, Glostrup | Håndværk og kundefokus (håndværk · kunder · effektivitet · kvalitet · løsninger) | BB (opkaldet klokken syv: serviceafdelingen begynder dagen ved telefonen, og dér afgøres forskellen mellem travlhed og god service) | Kunder, montører, aftaler (kunderne · montørerne · aftalerne) | Dansk masterdesign, første Uggerly. Kulturfraser 30/30 ordret (H1-klichéen "en bred vifte af" droppet fra citatet efter bogen). ÆRLIG grænse i brev OG matrix: ikke uddannet elektriker (JD'ens alternativ rute brugt); el-installatør-formen aldrig; Kalkia/ABA/sikring ærlige noter. QA: policy 19/19, kultur 30/30, humanisering 100/100, ATS 0, sider 4 (0,64/1,00/0,30/0,81). Stilvariation 3/3 mod #426. INTEL §258. |
| #428 | Uggerly Installation — Afdelingsleder VVS, Ringsted | Ledelse, drift og udvikling (retning · struktur · helhed · resultater) | BD (byggepladsen mandag morgen: en beslutning om bemanding er først god når den holder ude hos montørerne) | Retning, struktur, udvikling (retningen · strukturen · udviklingen) | Dansk masterdesign, anden Uggerly (SAMME FIRMA — intet genbrugt fra #427, 3/3 nye akser). Kulturfraser 37/37 ordret. ÆRLIG grænse: VVS-installatøruddannelsen ikke taget (JD: "relevant"); Ringsted-flytning bekræftet bruger; Glostrup-ansøgningen nævnes ikke. QA: policy 19/19, kultur 37/37, humanisering 100/100, ATS 0, sider 4 (0,61/1,00/0,30/0,79). INTEL §259. |
| #429 | Vestas — Head of Analytics Engineering, Copenhagen S | Scale and trust (scalable · standardised · trusted data · measurable value) | BE (the meeting where two slides disagree: one number is wrong and the room moves on) | Roadmap, team, platform (the roadmap · the team · the platform) | En-GB masterdesign, ingen kontaktperson ("Dear Vestas Hiring Team,"). Kulturfraser 33/33 ordret. Grænser skrevet ligeud efter BRUGERSVAR (SQL dagligt i AI-arbejdet = reel erfaring; Snowflake/Databricks = ærlig grænse; 8-12 års BI ikke påstået). "demonstrated ability" undgået (forbudt selvom JD-sprog). QA: policy 19/19, kultur 33/33, humanisering 100/100, ATS 0, sider 4 (0,62/1,00/0,28/0,81). Stilvariation 3/3 mod #428. INTEL §260. |
| #430 | Brøndby Fjernvarme — Administrerende direktør | Kort vej til driften (drift · økonomi · tillid · forbrugerne) | BF (fjernvarme der bygges om mens den kører: varmen skal fungere samtidig med at rørene fornyes) | Overdragelse, overblik, udbygning (overdragelsen · overblikket · udbygningen) | Dansk masterdesign. Kulturfraser 38/38 ordret (3 omgange: "løser mange opgaver", "bidrager med beslutningsgrundlag…", "forklarer…" — verbumsformer skal matche ordret; kultur-linjen trimmes til JD-ordlydens kerne når formen afviger). ÆRLIGT: fjernvarme-specifik erfaring påstås aldrig (JD'ens alternativruter brugt); datacenter generelt (KIT-regel); bestyrelsesbetjening = rapporteringsgrundlag. Hilsen "Kære Gitte Hald," (Hald HR Consulting). QA: policy 19/19, kultur 38/38, humanisering 100/100, ATS 0, sider 4 (0,63/1,00/0,33/0,86). INTEL §261. |
| #431 | Terma — Quality Manager, Lystrup (Req. 1631) | Mission-critical quality (compliance · customer · delivery · trust) | BG (caught in the proposal review or caught in the field: en kvalitetsfejl fanget tidligt koster et møde, fanget sent koster en mission) | Identify, embed, verify (identify · embed · verify) | En-GB masterdesign. Kulturfraser 34/34 ordret. "Proven track record" (JD-sprog) citeret aldrig (banned); "demonstrated"-former undgået. BRUGERSVAR: clearance skrevet på permanent opholdstilladelse + siden 2010 (iransk statsborgerskab ikke nævnt i brevet); Lystrup = flytning hvis jobbet rigtigt; audits+ISO = reel erfaring, selvsikkert. H11: "quality" ×6 som åbner brudt til ×1 (banner, profil, rk8-label). QA: policy 19/19, kultur 34/34, humanisering 100/100, ATS 0, sider 4 (0,66/1,00/0,31/0,82). INTEL §262. |
| #432 | Kemp & Lauritzen — El-faglig projektleder, datacentre, Albertslund | Kritisk infrastruktur (driftssikkerhed · kvalitet · tværfaglighed · ordentlighed) | BH (strømmen der ikke må falde ud: et datacenter har ingen tilladelse til nedetid — ikke mens det bygges, ikke mens det idriftsættes) | Tilbud, udførelse, idriftsættelse (tilbuddet · udførelsen · idriftsættelsen) | Dansk masterdesign. Kulturfraser 44/44 ordret (rekord). Kemperne-citater: LIGE apostroffer påkrævet (krøllede giver kultur-mismatch); "tager ansvar i alt vi gør" (verbumsform!); "kortslutningsberegninger" uden bindestreg. BRUGERSVAR: TIER+MS Project reel, Kalkia/BIM-Revit ærlige noter. Husk: apostroffer inde i Python-strenge (KPI-formuleringer) brød build to gange — brug dobbeltcitering eller apostrof-fri tekst. QA: policy 19/19, kultur 44/44, humanisering 100/100, ATS 0, sider 4 (0,67/1,00/0,30/0,80). INTEL §263. |
| #433 | Samtank — Projektleder, Prøvestenen, København | Forsyningssikkerhed under højrisikovilkår | BI (forsyningstallene: før kandidaten nævnes løber 40 % af benzinmarkedet gennem virksomhedens tanke) | Idé, beslutning, drift (30/60/90 = idéen · beslutningen · driften, spejler opslagets kæde fra beslutningsgrundlag til drift) | Dansk masterdesign trods opslagets kun-CV-notits (brugerens valg). Kulturfraser 44/44 ordret igen. Fælde: bindestregsbrud i Python-strenge (”myndigheds-”dokumentation”) ødelægger kulturmatch præcis som ”kortslutningsberegninger”. H5 duplikatsætning mellem CV og matrix; H11 dansk” x4 som sætningsåbner. QA: policy 19/19+DYBDE, kultur 44/44, humanisering 100/100, ATS 0, sider 4 (0,71/1,00/0,33/0,74). INTEL §264. |
| #434 | Hansen & Co — Produktkoordinator med projektansvar, Nordhavn | Struktur og datakvalitet i FMCG | BJ (hyldens sidste millimeter: bag hver dåse står der produktdata, før kandidaten nævnes) | Oprettelse, projekt, forbedring (30/60/90 = oprettelserne · projekterne · forbedringerne) | Dansk masterdesign. Kultur 39/39. SAP = daglig bruger ikke stamdata (ærligt men positivt); GS1/pant/FMCG = Kalkia-noter. Fælder: H5-dubletter mellem CV-tekst og matrix samme sætning; H6/H11 tæller matrix-labels OG bodies som sætningsåbnere (tværgående ×5, planlægning og ledelse ×3, Hansen & Co ×3 inkl. meta-linjen). QA: policy 19/19+DYBDE, 39/39, 100/100, ATS 0, sider 4 (0,65/1,33/0,79). INTEL §265. |
| #435 | NNE — Project Director, Kalundborg (req5155) | Complexity, calm and predictable delivery | BK (den urokkelige dato: handover-datoen der ikke rykker sig, før kandidaten nævnes) | Direction, integration, handover (30/60/90 = the direction · the integration · the handover) | En-GB masterdesign. SAMME-FIRMA: intet genbruges fra NNE Department Manager EI. Kultur 47/47 (rekord), humanisering 100/100. AI-sætningen 'use AI responsibly while judging its output critically' matches brugerens reelle AI-praksis. Kalundborg = kan flytte hvis rigtigt (Lystrup-mønster). QA: 19/19+DYBDE, 47/47, 100/100, ATS 0, sider 4 (0,75/1,44/0,80). INTEL §266. |
| #436 | Vestas — Preventive & Corrective Maintenance Manager, Nakskov (79943) | Vedligehold der bærer produktionen (sikkerhed · stabilitet · løbende forbedring) | BL (uret der aldrig står stille: en fabrik der kører 24/7 har ingen stille timer) | Stabilitet, kapabilitet, kultur (30/60/90 = stabiliteten · kapabiliteten · kulturen) | Dansk dokument ved blandet opslag (brugerens valg). Kultur 36/36 inkl. engelske JD-citater i matrix-labels + Vestas-danske fraser. KPI/CMMS = reel erfaring (selvsikkert). Marine Engineering = JD'ens preferred og reel. Falsk positiv: 'dygtig' fra 'bæredygtig'. QA: 19/19+DYBDE, 36/36, 100/100, ATS 0, sider 4 (0,66/1,37/0,89). INTEL §267. |
| #437 | Enity — Head of Engineering, Køge | Hands-on engineering leadership (architecture, people, outcomes) | BM (de to verdener: koden i skyen og målerne i bygningerne) | Direction, organisation, outcomes (30/60/90 = the direction · the organisation · the outcomes) | En-GB. Kultur 39/39. AI-native ærlig position (ikke klassisk software-engineer); AI-afdelingen = softwareprodukter + AI-værktøjer. Fælde: 'intelligent' i JD-citat udløste selvros-blokering -> fjernet fra kultur-liste. QA: 19/19+DYBDE, 39/39, 100/100, ATS 0, sider 4 (0,66/1,46/0,86). INTEL §268. |
| #438 | Syntegon — Project Manager, Sandved | Projekter der leveres som aftalt | BN (projektet som løfte med dato på) | Overblik, fremdrift, aflevering (30/60/90) | Dansk. Kultur 46/46 (ny rekord). move_if lokation. Fælde: kultur-match kræver ordret verbumsform ('skaber' ikke 'skabe'); H11 'erfaring' x5 som label-åbner. QA: 19/19+DYBDE, 46/46, 100/100, ATS 0, sider 4 (0,86/1,28/0,85). INTEL §269. |
| #439 | WSA — Senior Manager, Strategy, R&D and Innovation | Fra signaler til innovation med effekt | BO (fremtiden besluttes i de valg, der træffes nu) | Retning, signaler, beslutninger (30/60/90) | En-GB, samme-firma-genansøgning (intet genbruges). Kultur 41/41. Stræk-rolle: CTO-innovation + CAPEX-valg + outside-in; consulting/Board/Master's ærligt hedged. QA: 19/19+DYBDE, 41/41, 100/100, ATS 0, sider 4 (0,69/1,41/0,89). INTEL §270. |
| #440 | CBRE — Technical Supervisor, Hørsholm (305257) | Sikker udførelse af andres arbejde | BP (arbejdstilladelsen først: intet arbejde starter før den er i orden) | Sikkerhed, anlæg, service (30/60/90) | En-GB, samme-firma-genansøgning (intet genbrug). Kultur 40/40. Permit-to-work/CMMS/entreprenører = reel erfaring; soft services ærligt hedged. Fælde: apostrof-tegn skal matche kultur.txt. QA: 19/19+DYBDE, 40/40, 100/100, ATS 0, sider 4 (0,70/1,24/0,93). INTEL §271. |
| #441 | Gentofte — Driftsleder, Gentofte Ejendomme | Tydelig ledelse, tæt på driften | BQ (porteføljen set fra brugerens side: rammen om andres hverdag) | Mennesker, drift, relationer (30/60/90) | Dansk, samme-firma-genansøgning (_2027-navn). Kultur 44/44. commute_ok. Fælde: 'erfaring' x6 som sætningsåbner (labels + brev) -> varier. QA: 19/19+DYBDE, 44/44, 100/100, ATS 0, sider 4 (0,71/1,17/0,82). INTEL §272. |
| #442 | PKA — Teknisk driftsleder, Storkøbenhavn | Teknik i øjenhøjde | BR (den usynlige drift: installationerne fungerer bedst, når ingen lægger mærke til dem) | Drift, forbedring, dialog (30/60/90) | Dansk, samme-firma-genansøgning. Kultur 34/34. CTS/BMS/KNX = reel (brugersvar, selvsikkert). commute_ok. H6/H11: 'teknisk' x8 + 'CTS/BMS' x5 som åbnere -> varieret. QA: 18/18+DYBDE, 34/34, 100/100, ATS 0, sider 4 (0,66/1,14/0,78). INTEL §273. |
| #443 | CTR — Vedligeholdsmester, Frederiksberg | Uformel faglighed, fælles ansvar | BS (infrastrukturens skala: 340.000 hjem, ét transmissionssystem) | Overblik, strategi, forankring | Dansk. Kultur 35/35. Ventiler+Asset Management = reel (brugersvar); fjernvarme = interesse (ærligt). commute_ok Frederiksberg. H1 'løbende optimering' klichee midt i JD-citat. QA: 18/18+DYBDE, 35/35, 100/100, ATS 0, sider 4 (0,85/1,14/0,79). INTEL §274. |
| #444 | NOVENCO — Director, Project Execution, Næstved | Commercial clarity, calm command | BT (governance over heroics: porteføljen reddes af review, decision rights og change control, ikke heltemod) | Direction, governance, capability | Engelsk (en-GB). Kultur 34/34. Intl ledelse = reel (brugersvar). Næstved commute_ok. 'proven' i JD men forbudt i tekst. QA: 18/18+DYBDE, 34/34, 100/100, ATS 0, sider 4 (0,70/1,30/0,96). INTEL §275. |
| #445 | NordicCell — Operations Manager, København | Nær ledelse, roligt overblik | BU (flowets kæde: ordren fra webshop til faktura, hvert led hænger sammen) | Flow, team, udvikling | Dansk. Kultur 31/31. Business Central = SAP-overført (ærligt), Power BI = interesse, supply chain = reel. Symbion commute_ok. QA: 18/18+DYBDE, 31/31, 100/100, ATS 0, sider 4 (0,72/1,16/0,91). INTEL §276. |
| #446 | NOVENCO — Produktionsteknolog, Næstved | Præcision med produktionen for øje | BV (produktets liv efter lanceringen) | Vedligehold, tilpasning, understøttelse | Dansk, SAMME-FIRMA (#449) -> intet genbrug. Kultur 28/28. CAD = delvis (AutoCAD reel, Inventor/Vault oplærbare); ETO = overført. Næstved commute_ok. H4 blokerer adjektivstak ENKELTVIS (JD-citat ej fritaget). QA: 18/18+DYBDE, 28/28, 100/100, ATS 0, sider 4 (0,67/1,18/0,89). INTEL §277. |
| #447 | ARC — Driftsleder, Genbrugsservice, København | Synlig ledelse, fælles retning | BW (omstillingen på gadeplan: genbrug som hverdag) | Nærvær, aftaler, overblik | Dansk. Kultur 30/30. Kommunesamarbejde = reel (Biofos, kommunejet forsyning). København commute_ok. H1 'er ikke kun' som substring i 'er ikke kunne'. QA: 18/18+DYBDE, 30/30, 100/100, ATS 0, sider 4 (0,68/1,15/0,81). INTEL §278. |
| #448 | DB Cargo — Teamleder, Planning & Operations Center, Høje Taastrup | Robust overblik, fælles fremdrift | BX (rejsen begynder i planen) | Plan, afvikling, forbedring | Dansk. Kultur 19/19. Svensk + jernbaneoverenskomster = ærlige gaps (udeladt). Fjernvarme ≠ Asset Management-lokation (KIT: interest). QA: 18/18+DYBDE, 19/19, 100/100, ATS 0, sider 4 (0.90/1.08/0.68). INTEL §279. |
| #449 | Hyperscale DC — Electrical Supervisor, Europa | Safe hands, clean records | BY (the power must not blink) | Site, standards, handover | Engelsk. Kultur 12/12. EU/UK-pas-gate: neutral default (nationalitet aldrig nævnt), flagget. 'dynamic'/'make a difference' i JD = banned, citeres aldrig. QA: 18/18+DYBDE, 12/12, 100/100, ATS 0, sider 4 (0.71/1.01/0.71). INTEL §280. |
| #450 | Frederiksberg Forsyning — Driftsmester, Kontrolrummet | Ro i kontrolrummet, fart på forsyningen | BZ (byen sover, forsyningen kører) | Anlæggene, vagten, optimeringen | Dansk. Kultur 13/13. Biofos = kommunejet forsyning SELVSIKKERT. Sikkerhedsgodkendelse = 'dansk permanent opholdstilladelse' (Terma). Fjernvarme = interesse (CTR). Treholdsskift ordret = nej, hedge. QA: 18/18+DYBDE, 13/13, 100/100, ATS 0, sider 4 (0.68/1.07/0.59). INTEL §281. |
| #451 | Sweco — Maskinmester, Roskilde (genansøgning nr. 6) | Jordnær rådgivning, skarp projektering | CA (løsningen bedømt to gange) | Idéer, grænseflader, udførelse | Dansk. Kultur 9/9. Intet genbrugt fra 5 tidligere Sweco-ansøgninger. Rådgiverbranchen hedge, beslægtet rolle selvsikkert. QA: 18/18+DYBDE, 9/9, 100/100, ATS 0, sider 4 (0.65/1.06/0.72). INTEL §282. |
| #452 | HOFOR — Maskinmester, drift af vandværker (Søndersø) | Stille drift, sikker vandforsyning | CB (produktet man ikke ser blive lavet) | Værket, systemerne, forbedringerne | Dansk MOTIVERET CV (intet brev, JD-krav). Kultur 13/13. QA: 22/22+DYBDE, 13/13, 100/100, ATS 0, sider 4 (0.50/1.02/0.74). INTEL §283. |
| #453 | NIRAS — Erfaren Maskinmester, fjernvarmeprojekter (Allerød) | Dybe dyk, klare valg | CC (valget der rækker frem i tiden) | Analyse, tilstand, beslutning | Dansk standard. Kultur 14/14. Hedge: rådgiver/fjernvarme/kraftværk = 'fordel, ikke krav'. QA: 25/25+DYBDE, 14/14, 100/100, ATS 0, sider 4 (0.65/1.02/0.98). INTEL §284. |
| #455 | Ambu — Systems Engineer, Req 10714, Ballerup | Verification before confidence | DE (den anden dato: den næste skærmgeneration afgøres af, hvad teamet lærer på den nuværende) | Traceability (behov → krav → interface → trade-off → bevis → gate → 90 dage) | Engelsk. Kultur 10/10. Brugerbekræftet 29.11.2026: IEC 60601-1, IEC 60601-2-18 / ISO 80601-2-18, ISO 13485 design control = direkte erfaring. Ikke påstået: endoskopi-hardware, kamera/optik, EMC, ISO 14971, IEC 62366, SaMD, PACS. QA: 32/32+DYBDE, 10/10, 94/100, ATS 0, sider 5 (0,93/0,94/0,90/0,91/0,48). |
| #456 | Ambu — Senior Mechanical Engineer, Camera Mechanical Design, Req 10713 (v2) | Hands before drawings | DF (den anden dato, vendt: den dag emnet kommer tilbage fra støberiet) | Proof of concept (koncept → prototype → tre problemer → plast/proces → klinisk spec → tre sites → 90 dage) | Engelsk. Kultur 8/8. v2 afløser v1 efter fuldt opslag. Augsburg accepteret med flytning, tysk ikke talt. QA: 23/23+DYBDE, 8/8, 100/100, ATS 0, sider 4 (0,93/0,95/0,91/0,84). |
| #457 | Quantum Machines — Mechanical Engineer, R&D, Ballerup (Copenhagen) | Evidence on the bench | DG (rack'et om natten: den mekaniske beslutning blev taget af en, der gættede på servicen) | Board, bench, room (begrænsning → første grove byg → overlevelse → fire værktøjer → leverandører → kvartal) | Engelsk. Kultur 8/8. PLM ja uden systemnavn, 3D-print nej, Icepack nej, CE selv ja, box building nej. QA: 19/19+DYBDE, 8/8, 100/100, ATS 0, sider 4 (0,88/0,95/0,94/0,80). |
| #458 | ABB — Produktchef, maksimalafbrydere (JR00052245), Ballerup | Valget før salget | DH (tavlerummet: rådgiver og tavlebygger vælger den, længe før køberen) | Kataloget, kunden, kanalen, kvartalet (produktbog → rådgiver/tavlebygger/installatør/grossist → lager vs. katalog → KPI) | Dansk. Kultur 8/8. Genansøgning af 04.11-filen, intet genbrugt. Maksimalafbrydere ja, kommunikation fra afbrydere/relæer ja, kunde-/grossistdialog ja. QA: 15/15+DYBDE, 8/8, 100/100, ATS 64/64, sider 4 (0,82/0,93/0,88/0,84). |
| #459 | ABB — Associate Project Manager, Medium Voltage Products (JR00053272), Middelfart | Small projects fall on the details | DI (tyve små detaljer: leverance, kabel, kundens mening, faktura) | Mandag, milepæl, månedsslut (uge → milepæl → økonomi → luk) | Engelsk (opslaget er engelsk; dansk/engelsk-blanding forkastet). Kultur 8/8. Tredje ABB, intet genbrugt. MV/HV fra DIS/CREADIS-bekræftelsen. Middelfart: flytning eller pendling, ikke et løfte. QA: 14/14+DYBDE, 8/8, 100/100, ATS 59/59, sider 4 (0,81/0,94/0,90/0,78). |
| #460 | WSP — Projektleder til indledende forureningsundersøgelser, Aarhus | Fundet før maskinen | E (arkivet: boringen bliver placeret forkert, længe før boret kommer ud af bilen) | Arkivet, grunden, felt, rapporten, økonomien (historik → oplæg → besigtigelse → felt → rapport → økonomi) | Dansk (opslaget er dansk; sprogtjek 0 engelske ord). Kultur 7/7. Forureningsfaget er et ærligt hul; Biofos og feltkoordinering bærer. QA: 13/13+DYBDE, 7/7, 100/100, ATS 57/57, sider 4 (0,72/0,91/0,93/0,79). |
| #461 | Terma — Test Systems Manager, Space Electronics | The team is the instrument | F (den første fejl testsystemet overser: konsekvensen i en satellit, der ikke kan repareres) | Architecture, verification, non-conformance, people (design → bevis → fejl → team) | Engelsk (opslaget er engelsk). Kultur 7/7. Sikkerhedsgodkendelse nævnt åbent som villighed + dansk permanent opholdstilladelse, ikke som opnået godkendelse. QA: 14/14+DYBDE, 7/7, 100/100, ATS 73/73, sider 4 (0,84/0,94/0,91/0,93). |
| #462 | PRO\|VENTILATION — Tilbudsberegner, Rødovre | Tilbuddet skal kunne bygges | B (negationen: det er ikke prisen, der vælter tilbuddet, men posten ingen fangede) | Udbud, mængde, pris, byggeplads (læs → tæl → prissæt → byg) | Dansk (opslaget er dansk). Kultur 6/6. Bedste match i serien: ventilation, kalkulation, mængdeudtag, brandkrav og AI er dokumenteret. Fire nye brugerbekræftelser. QA: 15/15+DYBDE, 6/6, 100/100, ATS 66/66, sider 4 (0,77/0,93/0,92/0,65). |
| #463 | HydraSpecma — Sales Manager Danmark, B2B, Skjern og Silkeborg | Regningen betales af den kunde, ingen har ringet til | G (spørgsmålet kunden stiller på det første møde) | Porteføljen, jagten, forhandlingen, teamet (kend → jag → luk → led) | Dansk, fordi opslaget er dansk. Kultur 5/5. Skal ikke gentage salgschef-åbningen fra #462. QA: DYBDE 20/20, 5/5, 100/100, ATS 68/68, sider 4 (0,73/0,93/0,90/0,90). |
| #464 | ELCON — Serviceleder, E-mobility, Fredericia eller Odense (rekv. 684) | Teknisk-driftsnær: klokken 07.15, udkaldet og ugen | DJ (den første time: kunden ringer og laderen har ikke ladet) | Dagsforløb/ugen (07.15 telefonen · ugen · teamet · de første uger) | Dansk, fordi opslaget er dansk. Kultur 9/9. Fire nye brugerbekræftelser: flytning, private kunder, akutte udkald, ladebokse. QA: DYBDE 27/27, 9/9, 100/100, ATS 64/64, sider 4 (0,70/0,86/0,90/0,93). |
| #465 | DI-Teknik — Account Manager, Køge (Azisto Solutions) | Kontinuitet: kunden skal ikke lære en ny sælger at kende | DK (kontinuiteten i kundeforholdet, ikke KPI'en) | Kontoen, behovet, udbuddet (overtag → afdæk → luk → bliv) | Dansk, fordi opslaget er dansk. Kultur 9/9. Fire nye brugerbekræftelser: pendling til Køge, Pipedrive ikke prøvet, udbud/rammeaftaler, salg siden 2017. QA: DYBDE 25/25, 9/9, 100/100, ATS 61/61, sider 4 (0,65/0,91/0,93/0,71). |
| #466 | Frederiksberg Kommune — Teknisk projektleder, belysning, trafiksignaler og ITS (Trafik & Byrum) | Anlægget, leverandøren, borgeren | DL (borgeren lægger først mærke til anlægget, når det ikke virker) | Drift, udvikling, data | Drift, kontrakt |
| #467 | Novafos — Teamleder til OT/SRO, IT & Automation, Birkerød | Ledelseshåndværket i en forsyning | DN (PLC og eltavler skal skiftes, mens driften kører; menneskene kommer før teknikken) | Den faste samtale, selv eller ude, retningen | Ledelse, OT/SRO |
| #468 | Milestone Systems — Manager, EMEA Order Management, Copenhagen/Sofia | The order is a promise | DO (an order in a queue is a promise already late) | The queue, the team, the cadence | Operations, people, English |
| #469 | Netto (Salling Group) — Serviceleder, Allerød | Skiftet før dørene åbner | DP (klokken otte står butikken klar, og det er ikke tilfældigt) | Gulvet, vagten og menneskene | Butik, bemanding |
| #470 | Energinet — OT-ingeniør til kritisk infrastruktur, Gastransmission, Ballerup | Fejlen der ikke når ud til anlægget | DQ (en CVE lander som en meddelelse på en liste; den ændrer sig ikke, fordi nogen læser den) | Fra liste til beslutning | OT, sårbarhed, dokumentation |
| #471 | Odense Maritime Technology (OMT) — Electrical Engineer, Odense/København | Det, der ikke kan repareres fra land | DR (en tegning er færdig, længe før noget bliver bygget; den skal holde, når der ikke er nogen til at rette den) | Tegningen, tavlen og netværket | El-design, installation, netværk |
| #472 | McBride — Teamleder for Vedligehold, Hammel | Der skal være plads til at komme til | DS (plads til hånden og værktøjet, ellers bliver vedligeholdelse til brandslukning) | Pladsen, adgangen og udstyret | Vedligehold, skiftehold, personaleledelse |
| #473 | ISS Facility Services — Datacenter Critical Environment Technician, København | Det, der ikke kan vente til i morgen | ST (klokken er tre om natten, alarmen går, og der er ingen at spørge) | Vagten, anlægget og det, der ikke må falde | Kritisk drift, datacenter, skiftehold |
| #474 | MES a.m.b.a. — Afdelingsleder, anlægs- og driftsafdeling, Brande | Forsyningen stopper ikke, fordi det er weekend | DR (forsyningen har ikke åbningstider; ansvaret kan ikke skubbes til mandag) | Nettet, opgaverne og de 15 | 0,4/10 kV net, anlægsdrift, personaleledelse |
| #475 | COWI — High Voltage Specialist, req. 62070, Aalborg/Aarhus/Lyngby/Vejle (CV-only, EN) | The primary component (primærudstyr · specifikation · leverandørdata · grænseflade · dokumentation · standard) | DU (en specifikation er kun så god som den, der har skullet levere på den) | The standard, the documentation and the interfaces | **CV-only, intet brev.** 17 krav, 3 sider (0,59), fyldning. Flytning ikke antaget (fire kontorer) |
| #476 | HOFOR — Specialist til energianalyser, Forsyningsstrategi/Energianalyse (motiveret CV, DA) | Usikkerheden i tabellen (grundlag · usikkerhed · beslutning · økonomi · formidling) | DV (en analyse bliver først til noget, når nogen tør skrive usikkerheden ind i tabellen) | Fra grundlag til beslutning | **Motiveret CV, intet brev.** Modelleringshullet ligeud: ingen Balmorel/GAMS/Monte Carlo |
| #477 | Ørsted Wind Power A/S — Head of Project Controls Excellence (EN, samlet DOCX) | Rådgivende | A (placen: beslutningen tages på projektet, længe før porteføljen ser den) | Teserne (standard · ændringer · team) | **Samlet DOCX, EN.** Kravmatrix med 17 krav; evidens markeret *Partial* hvor erfaring mangler. Åbning A, struktur Teserne og register Rådgivende er nye i forhold til #476. Undgå næste gang: placen-åbning med 'beslutningen tages'; tre-teser-struktur; tallet 37/25 i brevet (kun i matrix og CV). |
| #478 | atNorth — Heat Reuse Manager (EN, samlet DOCX, flere lokationer) | Kommerciel-forretningsmæssig | G (spørgsmålet: hvem køber varmen, og hvornår starter leverancen) | Beslutningskæden (varmedesign → fjernvarmenet → kontrakt → drift) | **Samlet DOCX, EN.** Kravmatrix med 17 krav; fjernvarme markeret som interesse, ikke erfaring. Register, åbning og struktur er alle nye i forhold til #477. Undgå næste gang: spørgsmåls-åbning med 'who buys the heat'; beslutningskæde med tre led. |
| #479 | MT Højgaard Danmark — Seniorbæredygtighedsleder til anlæg og infrastruktur, Søborg (DA, samlet DOCX) | Entreprenør | C (stedet først: tilbudsgrundlaget i Søborg, konsekvensen ude på anlægget) | Problemkatalog (tre konkrete problemer, hver med en løsning) | **Samlet DOCX, DA.** Kravmatrix med 20 krav (heraf DGNB-autorisation og DGNB-certificeringsleder som gap); LCA, CSRD og tilhørende certificeringer markeret som ikke dokumenteret. Register, åbning og struktur er nye i forhold til #478. Undgå næste gang: 'Tre ting går typisk galt'-åbning, fordi Problemkatalog med tre punkter ligner tre-teser-mønstret fra #477. |
| #480 | MT Højgaard Danmark — Entrepriseleder til ventilation, UNICEF Campus 4, Nordhavn (DA, samlet DOCX) | Ingeniør-præcis | E (tidsforskydningen: ventilationen bliver låst i projekteringen, længe før kanalen monteres) | Ordlisten (fire ord fra opslaget: bygbarhed, grænseflade, mangelafhjælpning, adgang til service) | **Samlet DOCX, DA.** Kravmatrix med 18 krav. Ventilationsentreprise fra projektering til aflevering, VVS-installatøruddannelse, indregulering og føringsveje er markeret som ikke dokumenteret. Register, åbning og struktur er nye i forhold til #479. Undgå næste gang: ordliste med fire ord, fordi den kan blive for pæn; og 'Dokumenteret:' som åbning i mange rækker (humaniseringen flagger det). |
| #481 | Thermo Fisher Scientific — Operations Supervisor – Aftenhold, Roskilde (Job ID R-01370235, DA, samlet DOCX) | Teknisk-driftsnær | H (klokken 14.24: de første ti minutter afgør, om aftenens produktion holder planen) | Dagsforløb/ugen (overtagelse, midt på aftenen, efter kl. 20, overlevering kl. 22) | **Samlet DOCX, DA.** Kravmatrix med 20 krav. Aftenhold er dokumenteret for Biofos 2017–2022. Renrum, Word/PowerPoint, Quality-funktion og aftenholdets konkrete tider er markeret som ikke dokumenteret eller afklares i samtale. Register, åbning og struktur er nye i forhold til #480. Undgå næste gang: 'Dokumenteret:' som åbning i mange rækker og gentagne Lean-sætninger (policy H5 og humanisering flagget før rettelse). |
| #482 | BASF A/S — Teknisk Driftsansvarlig, Mekanisk Vedligehold, Ballerup (Job ID 147359, DA, samlet DOCX) | Mekanisk vedligehold | I (teserne: tre ting afgør, om driften i Ballerup holder) | Nedbrudsvagten (nedbrud, planlagt vedligehold, reservedele og tilladelser) | **Samlet DOCX, DA.** Kravmatrix med 23 krav. Trykluft, PED, SAP PM, SAP MM som superbruger, kedelpassercertifikat og gasautorisation B-4 er markeret som ikke dokumenteret. Kedler og damp samt RO-vandbehandling er brugt med Biofos og Black Utility-området som angivet i profil. Første version brugte negationsåbning og citater fra opslaget; brugeren fandt tonen for dramatisk og citaterne for mange. Omskrevet: citaterne står nu i løbende tekst, og åbningen er teserne. Register, åbning og struktur er nye i forhold til #481. Undgå næste gang: "primær kontaktperson for" som åbning i tre matrixrækker, fordi det er opslagets egne ord, og "teknisk" som gentaget ord. |
| #483 | idverde Drift A/S — Teamleder til grøn drift og renhold i København (Job ID ikke angivet, DA, samlet DOCX) | Kundeservice/rekruttering | F (konsekvensen: planen ændrer sig om morgenen, og gartnerne får det ikke at vide) | Kunderejsen (henvendelse → plan → udførelse → opfølgning → driftsmøde) | **Samlet DOCX, DA.** Kravmatrix med 15 krav. U-ling, grøn drift og renhold, prissætning af grønne ydelser, egenkontrol af gartneres arbejde og 14-dages driftsmøde med kommunen er markeret som ikke dokumenteret. Register, åbning og struktur er nye i forhold til #482. Undgå næste gang: konsekvens-åbning med "Når planen ændrer sig" og gentagne "det er ..., der ..."-sætninger i flere afsnit; "Ikke dokumenteret:" som start i flere matrixrækker. |










## #419 — Forsyning Helsingør · Driftsmester til Helsingør Kraftvarmeværk (25.11.2026)
- **Akse 1 register:** "Forsyningskritisk hverdag" (stabil drift · forsyningssikkerhed · driftsstabilitet · faglighed, ansvar og samarbejde · rådighedsvagt). Åbning **AT**: "En uge på et kraftvarmeværk begynder med en vejrudsigt" (varmebehovet til Hornbæk/Hørsholm og systemydelser som ugens første arbejdsredskab). Hilsen: Kære Frederik Thygaard og René August Bruun.
- **Akse 2 struktur:** "De tre anlæg" (biomasse · gas · el) — produktionen på tværs af anlægstyperne som gennemgående plan, 30/60/90 med mål sat i driftsrutiner/revisioner/optimering.
- **Akse 3 mod #418 (Andel, strømnet):** 3/3 godkendt — register (forsyningskritisk hverdag vs. planlæggerro), åbning AT (vejrudsigt vs. strømnet), struktur (De tre anlæg vs. planen, regnearket, returkablet).
- Kulturfraser 29/29 ordret (bl.a. "kort vej fra idé til beslutning", "aktive i den grønne omstilling", "multiforsyningsselskab", "overenskomst mellem KL og relevant fagforening").

## #420 — CBRE Global Workplace Solutions · Technical Supervisor (25.11.2026)
- **Akse 1 register:** "Løsninger der virker i praksis" (tillid · tilstedeværelse · sikker drift · tydelig kommunikation · mange bolde i luften). Åbning **AU**: "Brugerne i en bygning ser sjældent en teknisk installation. De ser, om lyset virker..." (bygningen før systemet; hverdagen der bare kører som målestokken). Hilsen: Kære rekrutteringsteam hos CBRE Global Workplace Solutions.
- **Akse 2 struktur:** "På stedet, på planen, hos kunden" (tilstedeværelse · vedligehold · kundedialog) — 30/60/90-planen falder i de samme tre afsæt.
- **Akse 3 mod #419 (Helsingør, forsyningskritisk hverdag):** 3/3 godkendt — register (løsninger i praksis vs. forsyningskritisk hverdag), åbning AU (brugerne ser ikke installationerne vs. vejrudsigt), struktur (på stedet/på planen/hos kunden vs. de tre anlæg).
- Kulturfraser 27/27 ordret. Ingen navngiven kontaktperson i opslaget → generisk hilsen.

## #421 — Saildrone · Vehicle Assembly & Service Technician, København (25.11.2026)
- **Akse 1 register:** "High standards at the waterline" (hands-on · mission-ready · safety · clear communication · field reality). Åbning **AV**: "On the bench, a connector that seats with a click is finished work. At sea, a month of salt..." (havets virkelighed som kvalitetsdommer; vaner, hænder og ærlige optegnelser før launch). Hilsen: Dear Saildrone hiring team (ingen navngiven kontakt).
- **Akse 2 struktur:** "Assemble, service, deploy" (build · service · field deployment) — 30/60/90 falder i de tre.
- **Akse 3 mod #420 (CBRE, løsninger i praksis):** 3/3 godkendt — register (waterline vs. løsninger i praksis), åbning AV (bænk vs. hav vs. brugerne ser ikke installationerne), struktur (assemble/service/deploy vs. på stedet/på planen/hos kunden).
- Kulturfraser 24/24 ordret. En-GB dokument. Ærlige gaps i både brev og matrix: ingen PET-clearance før, ingen truck/kran-certifikater, ingen 30+ ft slæb-erfaring.

## #422 — Microsoft (CO+I) · Critical Environment Technician (CET) (25.11.2026)
- **Akse 1 register:** "Safety mindset, technical judgment" (safety · reliability · procedure · learning · continuous improvement). Åbning **AW**: "Most days in a critical environment are uneventful, and that is the point" (den uforstyrrede vagt som produktet; roen holdes af overvågningen). Hilsen: Dear Microsoft hiring team (ingen navngiven kontakt).
- **Akse 2 struktur:** "By the book" (EOPs · MOPs · SOPs) — procedurerne som skelet; 30/60/90 = learn the book / work the book / improve the book.
- **Akse 3 mod #421 (Saildrone, waterline):** 3/3 godkendt — register (safety mindset vs. high standards at the waterline), åbning AW (den stille vagt vs. bænken versus havet), struktur (EOP/MOP/SOP vs. assemble/service/deploy).
- Kulturfraser 19/19 ordret. En-GB. Ærligt: datacenter-erfaring nyt (opslaget kræver det ikke), background check klar, 2-2-7 bekræftet.

## #423 — Microsoft Quantum · Senior Wafer-Scale Cryogenic Probing Engineer (25.11.2026)
- **Sammefirma-regel:** anden Microsoft-ansøgning (#422 CET) — intet genbruges: ny hilsen (Dear Microsoft Quantum team), ny åbning, nyt register, ny struktur; mission-citatet genbruges KUN som JD'ens eget ordrette citat i ny kontekst.
- **Akse 1 register:** "Reproducible by design" (practical · methodical · documentation · safety · rapid evolution). Åbning **AX**: "In a measurement chain that runs from room temperature down to 1.5 K, a small wiring fault at the top becomes an afternoon lost at the bottom" (målekædens fysik; ground loops/connector-fejl som dagligt materiale).
- **Akse 2 struktur:** "Chain, bench, memory" (cryo-kæden · målebænken · vidensdokumentationen) — 30/60/90 = learn the chain / own the bench / build the memory (AI-agents).
- **Akse 3 mod #422 (Microsoft CET, safety mindset):** 3/3 godkendt — register (reproducible vs. safety mindset), åbning AX (målekæden vs. den uforstyrrede vagt), struktur (chain/bench/memory vs. EOP/MOP/SOP).
- Kulturfraser 17/17 ordret. Ærlige gaps SYNLYDE i brev OG matrix: kryogenik, quantum, kandidatgrad, eksportkontrol/statsborgerskab.
---
## #424 — Sweco · Indeklima- og energiingeniør med fagansvar (26.11.2026)
- **Sammefirma-regel:** første Sweco-ansøgning; mod forrige dokument (#423 Quantum) — 3/3 nye akser.
- **Akse 1 register:** "Sunde bygninger, åbent fag" (indeklima · energi · komfort · bæredygtighed · videndeling). Åbning **AY**: mennesket som måleapparat — "Et indeklima findes ikke først i et regneark. Det findes i et klasselokale klokken elleve…"
- **Akse 2 struktur:** "Fag, projekt, marked" (fagudvikling · projekterne · kunderne) — 30/60/90 = Faget / Projektet / Markedet.
- **Akse 3 mod #423 (Quantum, reproducible by design):** 3/3 godkendt — register (sunde bygninger vs. reproducible), åbning AY (mennesket som måleapparat vs. målekædens fysik), struktur (fag/projekt/marked vs. chain/bench/memory).
- Kulturfraser 26/26 ordret. Ærlig grænse SYNLEG i brev OG matrix: dagslys, akustik, fugt IKKE kerneberegninger. Hilsen "Kære Maria Hansen,".
---
## #425 — Vestforbrænding · Teamleder for Team Røgrens (26.11.2026)
- **Sammefirma-regel:** første Vestforbrænding-ansøgning; mod forrige dokument (#424 Sweco) — 3/3 nye akser.
- **Akse 1 register:** "Forsyning og driftsansvar" (forsyning · driftsstabilitet · sikkerhed · teknisk kvalitet · teamudvikling). Åbning **AZ**: løftet til byen — "Rørensen på et affaldsenergianlæg er det løfte, anlægget giver byen: at varmen bliver leveret, og at røggassen er ren, før den forlader skorstenen."
- **Akse 2 struktur:** "Team, anlæg, udvikling" (teamet · anlægget · udviklingen) — 30/60/90 = Teamet / Anlægget / Udviklingen.
- **Akse 3 mod #424 (Sweco, mennesket som måleapparat):** 3/3 godkendt — register (forsyning og driftsansvar vs. sunde bygninger), åbning AZ (løftet til byen vs. mennesket som måleapparat), struktur (team/anlæg/udvikling vs. fag/projekt/marked).
- Kulturfraser 30/30 ordret; JD'ens egne staveformer bevaret i matrix-citatsøjlen. Bekræftet 26.11: DCS i procesanlæg og termisk produktion (begge generelle, ingen arbejdsgivere tilskrevet); PET-svaret gælder. Hilsen "Kære Torben Graae,".
---
## #426 — DFDS · Electrification Project Manager (26.11.2026)
- **Sammefirma-regel:** første DFDS-ansøgning; mod forrige dokument (#425 Vestforbrænding) — 3/3 nye akser.
- **Akse 1 register:** "Shore to grid" (berth · cable · grid · transition · hands-on delivery). Åbning **BA**: skibet bliver en bygning — "When a ferry ties up at the quay and the cable goes on, the engines fall quiet and the ship behaves, for the hours alongside, like a building on the port's grid."
- **Akse 2 struktur:** "From concept to handover" (koncept · commissioning · handover) — 30/60/90 = The network / The projects / The handover.
- **Akse 3 mod #425 (Vestforbrænding, løftet til byen):** 3/3 godkendt — register (shore to grid vs. forsyning og driftsansvar), åbning BA (skibet bliver en bygning vs. løftet til byen), struktur (from concept to handover vs. team/anlæg/udvikling).
- Kulturfraser 30/30 ordret. Ærligt udviklingsområde skrevet direkte (JD-inviteret): shore power og charging. Energy generation bekræftet generelt. Hilsen "Dear DFDS Talent Acquisition team,".
---
## #427 — Uggerly Installation · Serviceleder, Glostrup (26.11.2026)
- **Sammefirma-regel:** første Uggerly-ansøgning; mod forrige dokument (#426 DFDS) — 3/3 nye akser.
- **Akse 1 register:** "Håndværk og kundefokus" (håndværk · kunder · effektivitet · kvalitet · løsninger). Åbning **BB**: opkaldet klokken syv — "En serviceafdeling begynder dagen ved telefonen. Når en kunde mangler varme klokken syv, er det ikke en mail der løser det, men en montør på vej og en leder der har styr på dagen."
- **Akse 2 struktur:** "Kunder, montører, aftaler" (kunderne · montørerne · aftalerne) — 30/60/90 falder i de tre sløjfer.
- **Akse 3 mod #426 (DFDS, skibet bliver en bygning):** 3/3 godkendt — register (håndværk og kundefokus vs. shore to grid), åbning BB (opkaldet klokken syv vs. skibet bliver en bygning), struktur (kunder/montører/aftaler vs. from concept to handover).
- Kulturfraser 30/30 ordret; "dynamisk" aldrig citeret. Ærlig grænse SYNLEG i brev OG matrix: ikke uddannet elektriker, JD'ens alternativ rute som ramme. Hilsen "Kære Martin Tveit," (Sensu A/S).
---
## #428 — Uggerly Installation · Afdelingsleder VVS, Ringsted (26.11.2026)
- **Sammefirma-regel:** anden Uggerly-ansøgning samme uge — intet genbrugt fra #427 (ny åbning, ny struktur, ny register, omskrevet CV og matrix).
- **Akse 1 register:** "Ledelse, drift og udvikling" (retning · struktur · helhed · resultater). Åbning **BD**: byggepladsen mandag morgen — "En beslutning om bemanding er først god, når den holder på byggepladsen mandag morgen."
- **Akse 2 struktur:** "Retning, struktur, udvikling" (30/60/90 = retningen · strukturen · udviklingen).
- **Akse 3 mod #427 (Uggerly Serviceleder):** 3/3 godkendt — register (ledelse/drift/udvikling vs. håndværk og kundefokus), åbning BD (byggepladsen mandag morgen vs. opkaldet klokken syv), struktur (retning/struktur/udvikling vs. kunder/montører/aftaler).
- Kulturfraser 37/37 ordret; "dynamisk" aldrig citeret; JD'ens "over 475" brugt (ikke §258-JD'ens "over 500"). Hilsen "Kære Martin Tveit," (samme konsulent, to sager holdt adskilt).
---
## #429 — Vestas · Head of Analytics Engineering, Copenhagen S (26.11.2026)
- **Mod forrige dokument (#428 Uggerly VVS):** 3/3 nye akser — register (Scale and trust vs. Ledelse, drift og udvikling), åbning BE (to slides der er uenige vs. byggepladsen mandag morgen), struktur (Roadmap, team, platform vs. Retning, struktur, udvikling).
- **Åbning BE:** "Every leadership team has sat in the meeting where two slides disagree. Both numbers look credible, one of them is wrong, and the room moves on anyway." Virksomhedens problem som åbnende observation; CoE-missionen (single source of truth) følger i P2.
- **Engelsk kanon (Alstom/Quantum):** B.Tech (EQF6) Technology Management and Mechanical Engineering; Authorised electrical engineer (LV/MV/HV); Electrical and mechanical design, electrical engineering (EQF6); STCW foldet i AMU-linjen; sammentrækninger (I'm, don't, it's, I'd, I'll) alle på plads.
- Kulturfraser 33/33 ordret. "demonstrated ability" (JD-sprog) citeret aldrig — README-forbudslisten gælder også i JD-citater. Grænser: brugersvar-form (ligeud, selvsikkert, ingen undskyldningssprog).
---
## #430 — Brøndby Fjernvarme · Administrerende direktør (26.11.2026)
- **Mod forrige dokument (#429 Vestas):** 3/3 nye akser — register (Kort vej til driften vs. Scale and trust), åbning BF (fjernvarme der bygges om mens den kører vs. the meeting where two slides disagree), struktur (Overdragelse, overblik, udbygning vs. Roadmap, team, platform).
- **Åbning BF:** "Fjernvarme skal fungere, mens den bygges om." JD-ordlydens egen balance (drift + fornyelse + kapital) som åbnende observation. Særlig god til forsynings- og driftsroller midt i udbygning.
- **30/60/90 spejler JD'ens succeskriterier:** overdragelsen (år 1), overblikket (år 1-2), udbygningen (år 2-3) — mål formuleret med opslagets egne ord.
- Kulturfraser 38/38; lange krav-bulles blev til matrix-labels med ordrette citater. Datacenter-delen generel (KIT-regel: ingen navngiven arbejdsgiver sammen med datacenter).
---
## #431 — Terma · Quality Manager, Lystrup (26.11.2026)
- **Mod forrige dokument (#430 Brøndby Fjernvarme):** 3/3 nye akser — register (Mission-critical quality vs. Kort vej til driften), åbning BG (caught in the proposal review or caught in the field vs. fjernvarme der bygges om mens den kører), struktur (Identify, embed, verify vs. Overdragelse, overblik, udbygning).
- **Åbning BG:** "A quality requirement caught in a proposal review costs a meeting. Caught in the field, it costs a mission." Fejlens placering som hele forskellen — godt til QA/quality-roller hvor tidlig fangst er kernen.
- **Struktur "Identify, embed, verify"** taget fra JD'ens egne verber ("systematically identified and embedded", "verifying that deliverables") — 30/60/90 falder i kæden.
- Kulturfraser 34/37; "proven track record" droppet fra kravcitat (banned selvom JD-sprog). Clearance-bekræftelse skrevet som fakta-sætning (permanent opholdstilladelse, siden 2010) uden statsborgerskabsnævnelse — brugerens valg, jf. INTEL §262.
---
## #432 — Kemp & Lauritzen · El-faglig projektleder, datacentre (26.11.2026)
- **Mod forrige dokument (#431 Terma):** 3/3 nye akser — register (Kritisk infrastruktur vs. Mission-critical quality), åbning BH (strømmen der ikke må falde ud vs. caught in the proposal review), struktur (Tilbud, udførelse, idriftsættelse vs. Identify, embed, verify).
- **Åbning BH:** "Et datacenter har ingen tilladelse til nedetid. Ikke mens anlægget bygges, ikke mens det idriftsættes, og aldrig når det først kører." Nedetidsforbuddet som projektlederens kompas. Særlig god til kritisk infrastruktur/datacentre.
- **Struktur spejler projektkæden** (tilbuddet · udførelsen · idriftsættelsen) og matcher opslagets egne faser (design, tilbud, planlægning, implementering).
- Kulturfraser 44/44; JD-citatet om Kemperne kræver lige apostroffer i kilden. Kanonisk værktøjskasse (UPS, AB18, DS/HD 60364 osv.) brugt som færdigheder uden arbejdsgiver-kobling.
---
## #433 — Samtank · Projektleder, Prøvestenen (26.11.2026)
- **Mod forrige dokument (#432 Kemp & Lauritzen):** 3/3 nye akser — register
  (Forsyningssikkerhed under højrisikovilkår vs. Kritisk infrastruktur), åbning BI
  (forsyningstallene vs. strømmen der ikke må falde ud), struktur (Idé, beslutning,
  drift vs. Tilbud, udførelse, idriftsættelse).
- **Åbning BI:** skala-fakta før kandidaten — ”Omkring 40 procent af den benzin der
  tankes i Danmark og næsten en tredjedel af olien løber gennem Samtanks tanke.”
  God til nichevirksomheder med målbar markedsandel.
- **Struktur 30/60/90 = idéen · beslutningen · driften**, spejler opslagets kæde
  (beslutningsgrundlag → eksekvering → drift).
- Kultur 44/44. ”Kun CV”-notits i opslaget overtrumfet af brugerens masterdesign-valg.
  Prøvestenen-kørsel skrevet konkret (Måløv, ca. 40 minutter) efter brugerbekræftelse.
- **Næste gang:** åbning **BJ**, registre skal være nye mod ”Forsyningssikkerhed under
  højrisikovilkår”.
---
## #434 — Hansen & Co · Produktkoordinator med projektansvar (26.11.2026)
- **Mod forrige dokument (#433 Samtank):** 3/3 nye akser — register (Struktur og
  datakvalitet i FMCG vs. Forsyningssikkerhed under højrisikovilkår), åbning BJ
  (hyldens sidste millimeter vs. forsyningstallene), struktur (Oprettelse, projekt,
  forbedring vs. Idé, beslutning, drift).
- **Åbning BJ:** produktets data som selve salget — "Bag hver dåse på hylden står
  der et varenummer, en pris og et pantsymbol, og er de data forkerte, kan varen
  ikke sælges." God til data- og stamdata-tunge roller.
- **Struktur 30/60/90 = oprettelserne · projekterne · forbedringerne**, spejler
  opgaverne (masterdata → tværgående projekter → løbende forbedring).
- **Ærlighedsmodel til SAP-krav:** brugersiden (materialer, priser, kalkulation,
  opfølgning) er den ærlige position; stamdata-oprettelse som ny opgave med
  overført datakvalitetsdisciplin. Gerne-krav (GS1, pant, FMCG) = korte Kalkia-noter.
- **Næste gang:** åbning **BK**, registre skal være nye mod "Struktur og datakvalitet
  i FMCG".
---
## #435 — NNE · Project Director, Kalundborg, req5155 (26.11.2026)
- **Mod forrige dokument (#434 Hansen & Co):** 3/3 nye akser — register (Complexity,
  calm and predictable delivery vs. Struktur og datakvalitet i FMCG), åbning BK
  (den urokkelige dato vs. hyldens sidste millimeter), struktur (Direction,
  integration, handover vs. Oprettelse, projekt, forbedring).
- **Åbning BK:** "The handover date is the one thing in a pharma project that
  doesn't move." Leveringsdatoen som urokkeligt anker før kandidaten. God til
  director-/lederroller med faste deadlines.
- **Struktur 30/60/90 = the direction · the integration · the handover**, spejler
  rollens egne faser (initiation through execution to handover).
- **Same-firma-disciplin:** NNE genansøgning skrevet helt frisk; kun kanoniske
  fakta (jobs, tal) genbruges, aldrig formuleringer.
- **Engelsk: krøllede vs. lige citationstegn i kultur-match** — 'Our Engineering
  Model' i dokumentet har krøllede quotes; kultur.txt skal have samme tegn (fikset
  via python, edit_file normaliserer quotes).
- **Næste gang:** åbning **BL**, registre skal være nye mod "Complexity, calm and
  predictable delivery".
---
## #436 — Vestas · Preventive & Corrective Maintenance Manager, Nakskov (26.11.2026)
- **Mod forrige dokument (#435 NNE):** 3/3 nye akser — register (Vedligehold der
  bærer produktionen vs. Complexity, calm and predictable delivery), åbning BL
  (uret der aldrig står stille vs. den urokkelige dato), struktur (Stabilitet,
  kapabilitet, kultur vs. Direction, integration, handover).
- **Åbning BL:** "En fabrik der kører 24/7 har ingen stille timer." Produktions-
  uret som vilkår før kandidaten. God til 24/7-drift og vedligehold.
- **Struktur 30/60/90 = stabiliteten · kapabiliteten · kulturen**, spejler
  opgavernes rækkefølge (organisation først, så metrikker, så kultur).
- **Blandet opslag -> dansk dokument** ved brugerens valg: engelske JD-citater
  lever i matrix-labels (krav i opslaget), danske Vestas-fraser i brevet.
- **Falsk positiv i humaniser:** 'dygtig'/'dygtige' matches i 'bæredygtig(e)' —
  warning only, ignorér.
- **Næste gang:** åbning **BM**, registre skal være nye mod "Vedligehold der bærer
  produktionen".
---
## #437 — Enity · Head of Engineering, Køge (26.11.2026)
- **Mod forrige dokument (#436 Vestas):** 3/3 nye akser — register (Hands-on
  engineering leadership vs. Vedligehold der bærer produktionen), åbning BM
  (de to verdener vs. uret der aldrig står stille), struktur (Direction,
  organisation, outcomes vs. Stabilitet, kapabilitet, kultur).
- **Åbning BM:** "An energy platform lives in two worlds: the code in the cloud
  and the meters in the basements." Broen mellem kode og fysik før kandidaten.
  God til IoT/fysiske-digitale roller.
- **Struktur 30/60/90 = the direction · the organisation · the outcomes**, spejler
  JD'ens successkriterier (arkitektur → engageret team → kundeværdi).
- **Ærlig stræk-rolle:** AI-native position med 'comparable technologies' og
  korte ærlige noter; ekstra-pointserfaringer (IoT/telemetry/BMS) løftet som styrke.
- **Næste gang:** åbning **BN**, registre skal være nye mod "Hands-on engineering
  leadership".
---
## #438 — Syntegon · Project Manager, Sandved (26.11.2026)
- **Mod forrige dokument (#437 Enity):** 3/3 nye akser — register (Projekter der
  leveres som aftalt vs. Hands-on engineering leadership), åbning BN (løftet med
  dato på vs. de to verdener), struktur (Overblik, fremdrift, aflevering vs.
  Direction, organisation, outcomes).
- **Åbning BN:** "Et maskinprojekt til medicinalindustrien er et løfte med en dato
  på." Projektet som løftet, der skal holdes hver uge. God til klassiske
  projektroller med deadline som omdrejningspunkt.
- **Struktur 30/60/90 = overblikket · fremdriften · afleveringen**, direkte spejlet
  i JD'ens opgaveliste (tidsplan, design reviews, test og aflevering).
- **Næste gang:** åbning **BO**, registre skal være nye mod "Projekter der
  leveres som aftalt".
---
## #439 — WSA · Senior Manager, Strategy, R&D and Innovation (26.11.2026)
- **Mod forrige dokument (#438 Syntegon):** 3/3 nye akser — register (Fra signaler
  til innovation med effekt vs. Projekter der leveres som aftalt), åbning BO
  (fremtiden besluttes nu vs. løftet med dato på), struktur (Retning, signaler,
  beslutninger vs. Overblik, fremdrift, aflevering).
- **Åbning BO:** "The technologies that will reshape hearing care are barely
  emerging today." Fremtiden besluttes i de valg, der træffes nu. God til
  strategi/innovation/fremtidsroller.
- **Struktur 30/60/90 = the direction · the signals · the decisions**, spejler
  JD'ens tre første opgaver (Shape/Anticipate/Enable).
- **Næste gang:** åbning **BP**, registre skal være nye mod "Fra signaler til
  innovation med effekt".
---
## #440 — CBRE · Technical Supervisor, Hørsholm (26.11.2026)
- **Mod forrige dokument (#439 WSA):** 3/3 nye akser — register (Sikker udførelse
  af andres arbejde vs. Fra signaler til innovation med effekt), åbning BP
  (arbejdstilladelsen først vs. fremtiden besluttes nu), struktur (Sikkerhed,
  anlæg, service vs. Retning, signaler, beslutninger).
- **Åbning BP:** "On a site with laboratory equipment, no work starts before the
  permit is in order." Arbejdstilladelsen som linjen mellem en god vagt og en
  ulykke. God til HSE/permit-/sikkerhedsroller.
- **Struktur 30/60/90 = the safety baseline · the assets · the service**, spejler
  JD'ens tre ansvarsområder (permits/HSE, assets, klient+soft services).
- **Næste gang:** åbning **BQ**, registre skal være nye mod "Sikker udførelse af
  andres arbejde".
---
## #441 — Gentofte · Driftsleder (26.11.2026)
- **Mod forrige dokument (#440 CBRE):** 3/3 nye akser — register (Tydelig
  ledelse, tæt på driften vs. Sikker udførelse af andres arbejde), åbning BQ
  (rammen om andres hverdag vs. arbejdstilladelsen først), struktur (Mennesker,
  drift, relationer vs. Sikkerhed, anlæg, service).
- **Åbning BQ:** "En stor portefølje af forskellige ejendomme og mere end 50
  lokationer lyder som tal på et regneark. For dem, der møder ind om morgenen,
  er det rammen om deres dag." Porteføljen set fra brugerens side. God til
  drifts-/service-/facilityroller med mange lokationer.
- **Struktur 30/60/90 = menneskerne · driften · relationerne**, direkte fra
  JD'ens eget trio "mennesker, drift og relationer".
- **Næste gang:** åbning **BR**, registre skal være nye mod "Tydelig ledelse,
  tæt på driften".
---
## #442 — PKA · Teknisk driftsleder (26.11.2026)
- **Mod forrige dokument (#441 Gentofte):** 3/3 nye akser — register (Teknik i
  øjenhøjde vs. Tydelig ledelse, tæt på driften), åbning BR (den usynlige drift
  vs. rammen om andres hverdag), struktur (Drift, forbedring, dialog vs.
  Mennesker, drift, relationer).
- **Åbning BR:** "En varmecentral, et ventilationsanlæg og et CTS-anlæg
  fungerer bedst, når ingen lægger mærke til dem." Den usynlige drift:
  installationerne + beboerens oplevelse som samme opgave. God til
  tekniske drifts-/serviceroller med beboerkontakt.
- **Struktur 30/60/90 = driften · forbedringen · dialogen**, spejler JD'ens
  opgaver (stabil drift → optimering/økonomi → henvendelser/service).
- **Næste gang:** åbning **BS**, registre skal være nye mod "Teknik i
  øjenhøjde".
---
## #443 — CTR · Vedligeholdsmester (27.11.2026)
- **Mod forrige dokument (#442 PKA):** 3/3 nye akser — register (Uformel
  faglighed, fælles ansvar vs. Teknik i øjenhøjde), åbning BS (infrastrukturens
  skala vs. den usynlige drift), struktur (Overblik, strategi, forankring vs.
  Drift, forbedring, dialog).
- **Åbning BS:** "340.000 hjem i hovedstadsområdet varmes gennem ét
  transmissionssystem..." Skalaen som ramme: systemets omfang før kandidaten.
  God til kritisk infrastruktur og forsyning.
- **Struktur 30/60/90 = overblikket · strategien · forankringen**, spejler
  JD'ens succeskriterier (overblik -> AM/strategi -> ejerskab).
- **Næste gang:** åbning **BT**, registre skal være nye mod "Uformel faglighed,
  fælles ansvar".
---
## #444 — NOVENCO · Director, Project Execution (28.11.2026)
- **Mod forrige dokument (#443 CTR):** 3/3 nye akser — register (Commercial
  clarity, calm command vs. Uformel faglighed, fælles ansvar), åbning BT
  (governance over heroics vs. infrastrukturens skala), struktur (Direction,
  governance, capability vs. Overblik, strategi, forankring).
- **Åbning BT:** "A project portfolio rarely slips all at once. Requirements
  shift, capacity tightens, margins compress..." Beslutningssystemet som
  helt: fact-based review, decision rights og change control redder
  porteføljen, ikke heltemod. God til program-/porteføljeledelse og
  turnaround-opgaver.
- **Struktur 30/60/90 = direction · governance · capability**, spejler JD'ens
  rollesprog (functional direction -> governance standards -> capability
  roadmap).
- **Næste gang:** åbning **BU**, registre skal være nye mod "Commercial
  clarity, calm command".
---
## #445 — NordicCell · Operations Manager (29.11.2026)
- **Mod forrige dokument (#444 NOVENCO):** 3/3 nye akser — register (Nær
  ledelse, roligt overblik vs. Commercial clarity, calm command), åbning BU
  (flowets kæde vs. governance over heroics), struktur (Flow, team, udvikling
  vs. Direction, governance, capability).
- **Åbning BU:** "En ordre hos NordicCell begynder i webshoppen og slutter
  først, når udstyret er fremme hos klinikken..." Flowets kæde som enhed:
  kunden mærker kædens svage led. God til supply chain-, koordinerings- og
  driftsroller med kundevendt slutled.
- **Struktur 30/60/90 = flowet · teamet · udviklingen**, spejler JD'ens
  "teamledelse, daglig drift og udvikling".
- **Næste gang:** åbning **BV**, registre skal være nye mod "Nær ledelse,
  roligt overblik".
---
## #446 — NOVENCO · Produktionsteknolog (30.11.2026)
- **Mod forrige dokument (#445 NordicCell):** 3/3 nye akser — register
  (Præcision med produktionen for øje vs. Nær ledelse, roligt overblik),
  åbning BV (produktets liv efter lanceringen vs. flowets kæde), struktur
  (Vedligehold, tilpasning, understøttelse vs. Flow, team, udvikling).
  Samme-firma som #444/#449 (NOVENCO) -> intet genbrug fra det dokument.
- **Åbning BV:** "En ventilationsløsning forlader ikke tegnebordet, når den
  går i produktion." Produktets fortsatte liv som opgave: kunder tilpasser,
  produktionen optimerer, kravene skærpes. God til produktvedligeholdelse,
  konstruktion og ETO-roller.
- **Struktur 30/60/90 = vedligeholdelsen · tilpasningen · understøttelsen**,
  spejler JD'ens tre ben (produktvedligeholdelse, ETO, teknisk support).
- **Næste gang:** åbning **BW**, registre skal være nye mod "Præcision med
  produktionen for øje".
---
## #447 — ARC · Driftsleder, Genbrugsservice (1.12.2026)
- **Mod forrige dokument (#446 NOVENCO):** 3/3 nye akser — register (Synlig
  ledelse, fælles retning vs. Præcision med produktionen for øje), åbning BW
  (omstillingen på gadeplan vs. produktets liv efter lanceringen), struktur
  (Nærvær, aftaler, overblik vs. Vedligehold, tilpasning, understøttelse).
- **Åbning BW:** "En af de københavnske nærgenbrugsstationer er stedet, hvor
  den grønne omstilling bliver til hverdag." Omstillingen på gadeplan som
  ramme: genbrug, borgermødet og driften i samme billede. God til
  service-, drifts- og borgerrettede roller.
- **Struktur 30/60/90 = nærværet · aftalerne · overblikket**, spejler JD'ens
  tre krumtapper (medarbejdere · ejerkommuner · drift/økonomi).
- **Næste gang:** åbning **BX**, registre skal være nye mod "Synlig ledelse,
  fælles retning".
---
## #448 — DB Cargo · Teamleder, Planning & Operations Center (2.12.2026)
- **Mod forrige dokument (#447 ARC):** 3/3 nye akser — register (Robust
  overblik, fælles fremdrift vs. Synlig ledelse, fælles retning), åbning BX
  (rejsen begynder i planen vs. omstillingen på gadeplan), struktur (Plan,
  afvikling, forbedring vs. Nærvær, aftaler, overblik).
- **Åbning BX:** "Et godstog, der skal køre gennem Danmark, Sverige og
  Tyskland, begynder sin rejse i en plan." Produktionen starter i planen,
  ikke på sporet. God til drifts-, logistik- og planlægningstunge roller.
- **Struktur:** måned 1 planen · måned 2 afviklingen · måned 3 forbedringen
  som almindelige afsnit, ikke fede labels (H11-slogans).
- **Næste gang:** åbning **BY**, registre skal være nye mod "Robust overblik,
  fælles fremdrift".
---
## #449 — Hyperscale DC · Electrical Supervisor (2.12.2026)
- **Mod forrige dokument (#448 DB Cargo):** 3/3 nye akser — register (Safe
  hands, clean records vs. Robust overblik, fælles fremdrift), åbning BY
  (the power must not blink vs. rejsen begynder i planen), struktur (Site,
  standards, handover vs. Plan, afvikling, forbedring).
- **Åbning BY:** "A hyperscale data centre answers to one unforgiving rule:
  the power must not blink." Bygningen der ikke må fejle som ramme. God til
  kritisk infrastruktur, datacentre og forsyningsroller.
- **Struktur:** first 30 the site · 60 standards · 90 handover i én passage
  (variation: DB Cargo brugte tre afsnit, ARC ét triad-afsnit).
- **Næste gang:** åbning **BZ**, registre skal være nye mod "Safe hands,
  clean records".
---
## #450 — Frederiksberg Forsyning · Driftsmester, Kontrolrummet (2.12.2026)
- **Mod forrige dokument (#449 Hyperscale):** 3/3 nye akser — register (Ro
  i kontrolrummet, fart på forsyningen vs. Safe hands, clean records),
  åbning BZ (byen sover, forsyningen kører vs. the power must not blink),
  struktur (Anlæggene, vagten, optimeringen vs. Site, standards, handover).
- **Åbning BZ:** "Klokken er fem om morgenen på Frederiksberg, og byen
  sover stadig." Byen sover trygt, fordi nogen holder øje. God til
  kontrolrum-, drifts- og vagtroller, hvor natten er en del af historien.
- **Struktur:** de første 90 dage som anlæggene · vagten · optimeringen
  (én passage i brevet + CV-plan med uge-labels).
- **Næste gang:** åbning **CA**, registre skal være nye mod "Ro i
  kontrolrummet, fart på forsyningen".
---
## #451 — Sweco · Maskinmester, Roskilde (2.12.2026)
- **Mod forrige dokument (#450 Frederiksberg):** 3/3 nye akser — register
  (Jordnær rådgivning, skarp projektering vs. Ro i kontrolrummet, fart på
  forsyningen), åbning CA (løsningen bedømt to gange vs. byen sover,
  forsyningen kører), struktur (Idéer, grænseflader, udførelse vs.
  Anlæggene, vagten, optimeringen).
- **Åbning CA:** "En teknisk løsning bliver bedømt to gange: på tegningen
  og i driften." Dobbeltbedømmelsen som ramme; kandidaten står på den
  anden side af tegningen. God til rådgivning-, projekterings- og
  konsulentroller.
- **Struktur:** 30/60/90 = idéer · grænseflader · udførelse (projektets
  rytme).
- **Næste gang:** åbning **CB**, registre skal være nye mod "Jordnær
  rådgivning, skarp projektering".
---
## #452 — HOFOR · Maskinmester, Søndersø Vandværk (2.12.2026)
- **Mod forrige dokument (#451 Sweco):** 3/3 nye akser — register (Stille
  drift, sikker vandforsyning vs. Jordnær rådgivning, skarp projektering),
  åbning CB (produktet man ikke ser blive lavet vs. løsningen bedømt to
  gange), struktur (Værket, systemerne, forbedringerne vs. Idéer,
  grænseflader, udførelse).
- **FORMAT:** 'Motiveret CV' — første dokument uden brev. Side 1 =
  motivation uden hilsen/afslutning. Valget flagget til bruger.
- **Åbning CB:** "Drikkevand er det eneste produkt, folk bruger hver dag
  uden at tænke over, hvordan det bliver lavet." Produktets anonymitet
  som ramme. God til drifts-, forsynings- og produktionsroller med
  usynlig kerne.
- **Næste gang:** åbning **CC**, registre skal være nye mod "Stille drift,
  sikker vandforsyning".
---
## #453 — NIRAS · Maskinmester, fjernvarmeprojekter (2.12.2026)
- **Mod forrige dokument (#452 HOFOR):** 3/3 nye akser — register (Dybe
  dyk, klare valg vs. Stille drift, sikker vandforsyning), åbning CC
  (valget der rækker frem i tiden vs. produktet man ikke ser blive lavet),
  struktur (Analyse, tilstand, beslutning vs. Værket, systemerne,
  forbedringerne).
- **Åbning CC:** "Et komponentvalg på en energicentral er en beslutning om
  de næste mange år." Valget som tidsudstrækning; komponenten skal holde,
  til nogen igen tager fat om den. God til rådgivning, tilstandsvurdering
  og komponentvalg.
- **Format:** standard 4-siders masterdesign (JD kræver intet særligt;
  modsat HOFOR #452, hvor JD krævede motiveret CV).
- **Næste gang:** åbning **DD**, registre skal være nye mod "Dybe dyk,
  klare valg".
---
## #454 — Rørskou El · Projektleder til større elentrepriser, Stenløse (29.11.2026)
- **Mod forrige dokument (#453 NIRAS):** 3/3 nye akser — register (Fagligt
  håndværk, frihed i hverdagen vs. Dybe dyk, klare valg), åbning DD (de to
  kalendere vs. valget der rækker frem i tiden), struktur (Mandskab,
  økonomi, aflevering vs. Analyse, tilstand, beslutning).
- **Åbning DD:** "En elentreprise har to kalendere. Den ene står i kontrakten
  og har en dato, den anden ligger i hovederne på de montører, der skal stå
  på pladsen hver morgen." Kontraktens dato og pladsens morgen som to
  separate ure; opgaven er at holde dem samlet. God til entrepriseleder-
  og håndværksroller, hvor faget og økonomien skal mødes.
- **Register:** Fagligt håndværk, frihed i hverdagen — det faglige i
  samarbejde med det uformelle; brugt, når arbejdspladsen selv fremhæver
  faglighed og et afslappet miljø.
- **Struktur:** Mandskab, økonomi, aflevering = 30/60/90-dages planens
  rækkefølge, som også er brevets struktur.
- **Format:** dansk masterdesign, 4 sider (brev s.1, CV s.2-3, kravmatrix
  s.4 med 29 rækker over 30 krav); JD'en beder om "ansøgning og CV" og
  har løbende optagelse.
- **Næste gang:** åbning **DE**, registre skal være nye mod "Fagligt
  håndværk, frihed i hverdagen".

## #455 — Ambu · Systems Engineer, Req 10714, Ballerup (29.11.2026)
- **Mod forrige dokument (#454 Rørskou El, 29.11.2026):** 3/3 nye akser — register (Verification before confidence vs. Fagligt håndværk, frihed i hverdagen),
  åbning DE (den anden dato: den næste skærmgeneration afgøres af, hvad teamet lærer på den nuværende), struktur
  (Traceability: behov → krav → interface → trade-off → bevis → gate → 90 dage). `style_guard.py`: 3/3, godkendt.
- **Åbning DE:** "The display unit that comes after aView 2 will be judged by what the team learns on the one in front of it."
  Tidsforskydning, hvor den næste beslutning ligger i den erfaring, den nuværende leverance skaber. God til platform-,
  genbrugs- og generationsskifteroller.
- **Register:** evidens før tillid. Acceptkriterier, klausulmatrix, hvad der kan vises, hvad der ikke kan. Bruges, når rollen
  bedømmes på dokumentation og verifikation frem for på tempo.
- **Format:** engelsk masterdesign, 5 sider (brev s.1, CV s.2-3, kravmatrix starter s.3 og slutter s.5). Intet hårdt sideskift
  før matricen, fordi CV'et ellers efterlod halvanden tom side.
- **Næste gang:** åbning **DF**, registre skal være nye mod "Verification before confidence".

## #456 — Ambu · Senior Mechanical Engineer, Camera Mechanical Design, Req 10713 — v2 (29.11.2026)
- **Mod forrige dokument (#455 Ambu Systems Engineer):** 3/3 nye akser — register (Hands before drawings vs. Verification
  before confidence), åbning DF (den anden dato, vendt: den dato der betyder noget, er den dag emnet kommer tilbage fra
  støberiet og bliver holdt mod tegningen), struktur (Proof of concept: koncept → prototype → de tre problemer → plast og
  proces → klinisk spec → tre sites → 90 dage). `style_guard.py`: 3/3, godkendt.
- **Register:** hænder før tegninger. Materiale, tolerance, delen i hånden. Bruges, når rollen dømmes på, om delen kan
  bygges og holde, ikke på om planen er pæn.
- **Format:** engelsk masterdesign, 4 sider (brev s.1, CV s.2-3, kravmatrix s.3-4), 84 % fyldt sidste side.
- **v2 afløser v1 (PR #488):** hele opslaget kom 29.11 med 8 ansvarslinjer, to baser og større kulturafsnit.
- **Næste gang (nu brugt i #457):** åbning **DG**, registre skal være nye mod "Hands before drawings".

## #457 — Quantum Machines · Mechanical Engineer, R&D · Ballerup/København (29.11.2026)
- **Mod forrige dokument (#456 Ambu mekanisk v2):** 3/3 nye akser — register (Evidence on the bench vs. Hands before
  drawings), åbning DG (rack'et om natten, vendt: den mekaniske beslutning blev taget af en, der gættede på servicen),
  struktur (Board, bench, room: begrænsning → første grove byg → overlevelse → de fire værktøjer → leverandører → kvartal).
  `style_guard.py`: 3/3, godkendt.
- **Register:** en påstand er værd, hvad bænken kan vise. Bruges, når rollen dømmes på hardware, der skal åbnes, måles
  og serviceres af en anden.
- **Format:** engelsk masterdesign, 4 sider (brev s.1, CV s.2-3, kravmatrix s.3-4), 80 % fyldt sidste side.
- **Brugerbekræftelser 29.11:** PLM/PDM ja uden systemnavn · 3D-print nej · Icepack nej · CE-proces selv ja ·
  box building nej. SolidWorks m.fl. = praksis uden projekt (28.11).
- **Næste gang:** åbning **DH**, registre skal være nye mod "Evidence on the bench".

## #458 — ABB · Produktchef, maksimalafbrydere og el-infrastruktur, Ballerup (30.11.2026, v2)
- **Mod forrige dokument (#457 Quantum Machines):** 3/3 nye akser — register (Valget før salget vs. Evidence on the
  bench), åbning DH (tavlerummet: rådgiveren og tavlebyggeren vælger den, længe før nogen køber den), struktur (Kataloget,
  kunden, kanalen, kvartalet). `style_guard.py`: 3/3, godkendt.
- **Register:** valget træffes før salget. Bruges når rollen ejer et produkt, der bliver valgt af en anden end køberen.
- **Format:** dansk masterdesign, 4 sider (brev s.1, CV s.2-3, kravmatrix + 90-dagesplan s.3-4), 84 % fyldt sidste side.
- **Genansøgning:** v1 (04.11.2026) bygget til samme JR00052245, aldrig sendt, stod ikke i registret. Intet genbrugt.
- **Brugerbekræftelser 29.11:** maksimalafbrydere valgt/dimensioneret/indstillet ja · kommunikation fra afbrydere og
  relæer ja · kunde- og grossistdialog med ansvar ja.
- **Næste gang:** åbning **DI**, registre skal være nye mod "Valget før salget".

## #459 — ABB · Associate Project Manager, Medium Voltage Products, Middelfart (30.11.2026)
- **Sammefirma (tredje ABB):** intet genbrugt fra #458 Produktchef v2 eller Project Manager Automation Service (07.11). 3/3 nye akser.
- **Mod forrige dokument (#458):** register (Small projects fall on the details vs. Valget før salget), åbning DI (de tyve små
  detaljer, der gør et lille projekt svært), struktur (Mandag, milepæl, månedsslut: uge → milepæl → økonomi → luk).
  `style_guard.py`: 3/3, godkendt.
- **Register:** small projects fall on the details. Bruges når rollen er junior/associate og volumenerne er små, men
  konsekvenserne er konkrete.
- **Format:** engelsk masterdesign, 4 sider (brev s.1, CV s.2-3, kravmatrix s.3-4, 90 dage + spørgsmål s.4), 78 % sidste side.
- **Næste gang:** åbning **DJ**, registre skal være nye mod "Small projects fall on the details".

### #460 — WSP, Projektleder til indledende forureningsundersøgelser (29.11.2026)

- **Register:** fundet før maskinen. Tidsforskydningen: undersøgelsesoplægget afgør, hvor boringen bliver
  sat, og fejlen viser sig som en ny undersøgelse af den samme grund et halvt år senere.
- **Åbning:** E, tidsforskydningen. Beslutningen ligger uger eller måneder før konsekvensen, og den
  ligger i arkivet og i oplægget, ikke i boret.
- **Struktur:** arkivet, grunden, felt, rapporten, økonomien. Side 1 følger sagen fra historik til
  afsluttet undersøgelse med økonomien som den faste understrøm.
- **Sprog:** dansk, fordi opslaget og kunderne er danske. Kulturfraser ordret på dansk.
- **Hullet:** erfaring med indledende forureningsundersøgelser for regionerne findes ikke i kanon.
  Brugeren valgte 29.11.2026 at bygge med Biofos (fem år i miljøreguleret drift) og feltkoordinering som
  bro, med hullet stående faktuelt i kravmatrixen. Geologuddannelse er ikke påstået.
- **Ny brugerbekræftelse:** har stået i felt med prøvetagning og boringer. Brugt som praksis uden
  arbejdsgiver, periode eller anlæg.
- **QA:** policy 13/13 + DYBDE, kultur 7/7 (100 %), humanisering 100/100, ATS 57/57 (0 blokeringer),
  sprogtjek DA (0 engelske ord), 4 sider (0,72/0,91/0,93/0,79).
- **Mod #459:** register, åbning (E mod DI) og struktur er alle tre nye. style_guard 3/3.
- **Mod WSP 05.11.2026** (Afdelingschef, Havne og Geoteknik): intet genbrugt — anden by, andet fag, anden rolle.

### #461 — Terma · Test Systems Manager, Space Electronics (29.11.2026)

- **Register:** the team is the instrument. Et testsystem er kun så godt som den første fejl, det overser,
  og et team er kun så godt som den svageste verifikation, det kan stå inde for.
- **Åbning:** F, konsekvensen. Fejlen viser sig et helt andet sted og et helt andet tidspunkt: i en
  satellit, der ikke kan repareres, måneder senere.
- **Struktur:** architecture, verification, non-conformance, people. Side 1 går fra design til bevis til
  fejl til team, ikke fra rolle til rolle.
- **Sprog:** engelsk, fordi opslaget er engelsk.
- **Sikkerhedsgodkendelsen:** brugeren valgte 29.11.2026 at nævne den åbent. Dokumentet skriver
  villighed, dansk permanent opholdstilladelse og bopæl/arbejde i Danmark siden 2010, og siger
  eksplicit, at en godkendelse ikke er opnået endnu. Iransk statsborgerskab er ikke nævnt i brevet
  (bindende praksis fra Terma QM 26.11.2026), men står i researchnotens tjekpunkter.
- **Huller:** elektronikingeniøruddannelse, hardware/software-testsystemer i udviklingsmiljø og
  rumdomænet. Alle tre står faktuelt i kravmatrixen.
- **QA:** policy 14/14 + DYBDE, kultur 7/7 (100 %), humanisering 100/100, ATS 73/73, sprogtjek EN
  (0 danske ord), 4 sider (0,84/0,94/0,91/0,93).
- **Mod #431 Terma QM (samme firma)** og **Terma 05.11.2026**: register, åbning og struktur er alle nye.
  style_guard 3/3.

### #462 — PRO|VENTILATION · Tilbudsberegner, Rødovre (29.11.2026)

- **Register:** tilbuddet skal kunne bygges. En pris er kun et tilbud, hvis posten kan udføres på
  byggepladsen, og det er den post, der mangler, der bliver dyr.
- **Åbning:** B, negationen. Det er ikke prisen, der vælter et tilbud, men posten ingen fangede.
  Åbningen bruger opslagets egne to spørgsmål, så dokumentet svarer direkte på deres overskrift.
- **Struktur:** udbud, mængde, pris, byggeplads: læs, tæl, prissæt, byg. Side 1 følger tilbuddet
  gennem kæden fra beskrivelse til færdigt anlæg.
- **Sprog:** dansk, fordi opslaget og kunden er danske.
- **Format:** opslaget beder om CV med motiverende tekst i toppen, ikke et brev. Masterdesignet er
  fulgt, men side 1 er en målrettet motiveret tekst på cirka en side.
- **Fire nye brugerbekræftelser 29.11.2026:** mængdeudtag og beregning på ventilation, projektering
  og dimensionering, brandkrav, Rødovre som fin pendling. Brugt som praksis uden arbejdsgiver eller
  periode, fordi kanon ikke har dem.
- **Match:** den bedste i serien, ca. 75-80 %. Ventilation, kalkulation, mængdeudtag, brandkrav,
  entreprise og AI er dokumenteret. Hullet er PRO|VENTILATIONs egne værktøjer og prisdatabase.
- **QA:** policy 15/15 + DYBDE, kultur 6/6 (100 %), humanisering 100/100, ATS 66/66, sprogtjek DA
  (0 engelske ord), 4 sider (0,77/0,93/0,92/0,65).
- **Mod #461:** register, åbning (B mod F) og struktur er alle tre nye. style_guard 3/3.

### #463 — HydraSpecma · Sales Manager Danmark, B2B (29.11.2026)

- **Register:** regningen betales af den kunde, ingen har ringet til. En salgsorganisation måles
  ikke på det, den forvalter, men på det den selv fandt, og det er den samme logik som hunter-kravet
  i opslaget.
- **Åbning:** G, spørgsmålet kunden stiller. "Kan du levere det her, til den pris, og står der nogen
  hos jer, der kan svare, når det går galt?" Det korte svar er sælgerens, det lange svar kræver
  organisationen bag. Åbningen bruger opslagets egen pointe om tekniske kompetencer, men som en
  kundesituation.
- **Struktur:** porteføljen, jagten, forhandlingen, teamet. Kend kunden, jag den nye, luk aftalen, led
  dem der gør det. Brevet følger de fire bevægelser og lægger flytteerklæringen og spørgsmålene til
  dem til sidst.
- **Sprog:** dansk, fordi opslaget og virksomheden er danske.
- **Format:** masterdesign med navy banner, profil, opgaver og løsninger, erfaring, uddannelse,
  kompetencetabel, kravmatrix på 20 rækker, de første 90 dage og spørgsmål til samtalen.
- **Tre nye brugerbekræftelser 29.11.2026:** flytning til Jylland hvis jobbet er det rigtige
  (erklæring, ikke pendling), ledelse af salgs- eller KAM-team (praksis uden arbejdsgiver eller
  periode), hydraulik og væskesystemer med komponenter, slanger, fittings, ventiler og systemer under
  tryk (praksis, ikke knyttet til navngivet arbejdsgiver eller projekt).
- **Rettelse undervejs:** "mere end tyve år" om teknisk B2B-salg blev ændret til "arbejdet teknisk
  siden 2003 og solgt B2B i Danmark siden 2017", fordi kanon ikke bærer tyve år med begge dele.
  Samme stramning i profil, brev, kravmatrix og research-note.
- **Match:** ca. 50-55 % før bekræftelserne, ca. 75-80 % efter. Hullet er hydraulik som branche, seks
  KAM'ere som dokumenteret teamstørrelse og en adresse i Jylland i dag.
- **QA:** DYBDE 20/20, kultur 5/5 (100 %), humanisering 100/100, ATS 68 nøgleord og 0 mangler,
  sprogtjek DA (0 engelske ord), 4 sider (0,73/0,93/0,90/0,90).
- **Mod #462:** register, åbning (G mod B) og struktur er alle tre nye. style_guard 3/3.

### #464 — ELCON · Serviceleder, E-mobility, Fredericia eller Odense (29.11.2026)

- **Register:** teknisk-driftsnær. Kort, konkret og tæt på hverdagen: telefonen klokken 07.15, hvem der
  er i beredskab, og hvad der bliver flyttet, når der kommer et udkald.
- **Åbning:** DJ, den første time. Kunden ringer, laderen har ikke ladet i tre dage, og det første
  kvarter afgøres af, hvordan ugen blev planlagt inden. Der er ikke brugt et spørgsmål eller en
  negation som i #463 og #462.
- **Struktur:** dagsforløb og uge. Hvad der sker klokken 07.15, hvordan ugen har en fast rytme, og
  hvad teamet og de første uger kræver. 90-dages planen følger samme logik.
- **Sprog:** dansk, fordi opslaget og virksomheden er danske.
- **Format:** masterdesign med navy banner, profil, opgaver og løsninger, erfaring, uddannelse,
  kompetencetabel, kravmatrix på 27 rækker, de første 90 dage og spørgsmål til samtalen. Holdt på fire
  sider, fordi den femte side ellers ville være næsten tom.
- **Fire nye brugerbekræftelser 29.11.2026:** flytning til Fredericia eller Odense hvis jobbet er det
  rigtige (erklæring, ikke pendling), private kunder i eget selskab, akutte udkald (ikke formel
  vagtordning), ladebokse i praksis. Alle som praksis uden arbejdsgiver, periode eller mærke.
- **Grænser holdt:** ikke uddannet elektriker og ikke elinstallatør, hvilket står ligeud i matrixen;
  teamstørrelse 5 elektrikere og 3 lærlinge; ingen opfundet servicechef i historikken; E-mobility
  beskrevet som et område, der stadig læres.
- **Match:** ca. 65 % før bekræftelserne, ca. 80-85 % efter. Hullet er den formelle servicechefrolle i
  den skala og en adresse i trekantsområdet i dag.
- **QA:** DYBDE 27/27, kultur 9/9 (100 %), humanisering 100/100, ATS 64 nøgleord og 0 mangler,
  sprogtjek DA, 4 sider (0,70/0,86/0,90/0,93).
- **Mod #463:** register, åbning (DJ mod G) og struktur er alle tre nye. style_guard 3/3.

### #465 — DI-Teknik · Account Manager, Køge (29.11.2026)

- **Register:** kontinuitet. Kunden skal ikke lære en ny sælger at kende, og det er hele pointen i den
  overdragelse, opslaget beskriver.
- **Åbning:** DK. En kunde, der har købt af den samme sælger i otte år, spørger ikke om prisen først, men
  om den nye sælger kender anlægget og stadig tager telefonen kl. tre om natten.
- **Struktur:** kontoen, behovet, udbuddet. Overtag porteføljen, afdæk behovet, luk aftalen, bliv.
- **Sprog:** dansk, fordi opslaget og virksomheden er danske.
- **Format:** masterdesign med navy banner, profil, opgaver og løsninger, erfaring, uddannelse,
  kompetencetabel, kravmatrix på 25 rækker, de første 90 dage og spørgsmål til samtalen. Opslaget bad
  ikke om en lang ansøgning, men masterdesignet er brugt efter brugerens valg fra Samtank 26.11.2026.
- **Fire nye brugerbekræftelser 29.11.2026:** Køge er fin pendling fra Måløv, Pipedrive er ikke prøvet
  (skrevet ærligt), udbud og rammeaftaler er prøvet på leverandørsiden, dansk teknisk salg siden 2017
  (ikke "tyve år med salg").
- **Grænser holdt:** ikke elektriker og ikke elinstallatør; fødevarer som sektor er ikke dokumenteret og
  står som et åbent område; pharma er dokumenteret gennem Novo Nordisk, ikke som ekstern sælger;
  PLC/SCADA er arbejdsfelt, ikke programmering.
- **Match:** ca. 70 % før bekræftelserne, ca. 80-85 % efter. Hullet er Pipedrive, fødevarer som sektor og
  DI-Tekniks egne produkter og kunder.
- **QA:** DYBDE 25/25, kultur 9/9 (100 %), humanisering 100/100, ATS 61 nøgleord og 0 mangler,
  sprogtjek DA, 4 sider (0,65/0,91/0,93/0,71).
- **Mod #464:** register, åbning (DK mod DJ) og struktur er alle tre nye. style_guard 3/3.

### #466 — Frederiksberg Kommune · Teknisk projektleder, belysning, trafiksignaler og ITS (29.11.2026)

- **Register:** "Anlægget, leverandøren, borgeren". Dokumentet taler om anlægget, der skal køre,
  kontrakten, der skal følges op, og borgeren, der skal have et svar. Kandidaten er den, der holder
  de tre sammen, ikke omdrejningspunktet.
- **Åbning:** DL. Borgeren lægger først mærke til belysningen og signalerne, når de ikke virker: en
  brandt lampe i en park, et signal der står fast i myldretiden, en lampe der har været mørk i tre
  uger.
- **Struktur:** "Drift, udvikling, data". Driften er fundamentet, udviklingen er det, der bygges ovenpå,
  og data er det, der binder de to sammen. 30/60/90-planen falder i de samme tre afsæt.
- **Sprog:** dansk, fordi opslaget og kommunen er danske.
- **Format:** masterdesign med navy banner, profil, 8 rækker i opgaver og løsninger, 6 stillinger,
  uddannelse, kompetencetabel, kravmatrix på 28 krav, de første 90 dage og spørgsmål til samtalen.
- **Fire nye brugerbekræftelser 29.11.2026:** udendørs- og gadebelysning er prøvet i praksis (uden
  arbejdsgiver og periode), trafiksignalanlæg er ikke prøvet, kontrakt- og leverandørstyring er prøvet
  med formel opfølgning på kvalitet, økonomi og dokumentation, og trafiktællinger, ITS og
  trafikmodelværktøj er ikke prøvet som fag — kun generelt dataarbejde.
- **Grænser holdt:** trafiksignalanlæg står som ikke prøvet med tavler, styring og fejlfinding som det
  overførbare; ITS, trafiktællinger og trafikmodel står som ikke prøvet; kommunal udendørsbelysning er
  prøvet som anlæg, ikke som kommunalt ansvar; ordet elinstallatør bruges ikke om kandidaten (kun i
  opslagets egen kravtekst).
- **Match:** ca. 65 % før bekræftelserne, ca. 80 % efter. Hullet er trafiksignalanlæg, ITS som fag og
  erfaring fra en politisk ledet organisation.
- **QA:** DYBDE 28/28, kultur 7/7 (100 %), humanisering 100/100, ATS 64 nøgleord og 0 mangler,
  sprogtjek DA, 4 sider (0,72/0,89/0,91/0,85).
- **Mod #465:** register, åbning (DL mod DK) og struktur er alle tre nye. style_guard 3/3.

### #467 — Novafos · Teamleder til OT/SRO, Birkerød (29.11.2026)

- **Register:** "Ledelseshåndværket i en forsyning". Ledelse som noget, der gøres hver uge: den
  faste samtale, beslutningen om selv eller ude, og måden at holde retning på. Det er et andet
  register end #466, som talte om anlægget, leverandøren og borgeren.
- **Åbning:** DN. PLC'erne og eltavlerne skal skiftes, mens 16 vandværker, 18 renseanlæg og over
  1300 pumpestationer fortsætter med at levere vand. Det er ikke perspektivet, der fik ansøgeren til
  at læse opslaget, men de otte medarbejdere i teamet.
- **Struktur:** "Den faste samtale, selv eller ude, retningen". Tre ledelseshandlinger i rækkefølge:
  den ugentlige samtale om trivsel og faglighed, beslutningen om at løse selv eller købe ude, og
  måden retningen bliver holdt fast på. Anlæggene er med som stof, ikke som struktur.
- **Sprog:** dansk, fordi opslaget og virksomheden er danske.
- **Format:** masterdesign med navy banner, profil, 8 rækker i opgaver og løsninger, 6 stillinger,
  uddannelse, kompetencetabel, kravmatrix på 26 krav, de første 90 dage og spørgsmål til samtalen.
- **Fire nye brugerbekræftelser 29.11.2026:** PLC er alt undtagen kodeskrivning (valg, projektering,
  drift, fejlfinding, ledelse); SRO/SCADA er drift, fejlfinding, opbygning og idriftsættelse; der er
  ledet håndværkere, lærlinge, specialister, ingeniører og en teamleder; Måløv til Birkerød i bil
  fungerer dagligt. Sidstnævnte er også sagen: Måløv ligger i Ballerup Kommune, en af Novafos' ni
  forsyningskommuner.
- **Grænser holdt:** PLC-programmering er ikke udført og står som den ene del, der ikke er; de 25
  specialister på Novo var faglig ledelse, ikke personaleansvar; skalaen med 16 vandværker og 1300+
  pumpestationer er større end Biofos og skal læres gennem teamet; ikke elektriker og ikke
  elinstallatør.
- **Match:** ca. 60 % før bekræftelserne, ca. 85 % efter. Hullet er den formelle personaleledelse af
  netop et specialistteam og skalaen i forsyningen; ledelseserfaring, OT/SRO og PLC er dokumenteret.
- **QA:** DYBDE 26/26, kultur 12/12 (100 %), humanisering 100/100, ATS 57 nøgleord og 0 mangler,
  sprogtjek DA, 4 sider (0,66/0,90/0,91/0,94).
- **Mod #466:** register, åbning (DN mod DL) og struktur er alle tre nye. style_guard 3/3.
- **Gate-rettelse:** language_check fik `it` ind i ACRONYMS, fordi "IT & Automation" er dansk.

### #468 — Milestone Systems · Manager, EMEA Order Management, Copenhagen/Sofia (29.11.2026)

- **Register:** "The order is a promise". The document is about the promise, the queue and the
  person who has to keep it. Service and commitment lead, not the candidate's profile.
- **Åbning:** DO. An order sitting in a queue is a promise already late; whether the customer is a
  partner in Italy or a sales manager in Copenhagen who needs a date does not change that.
- **Struktur:** "The queue, the team, the cadence" — the three things an order operation is made
  of, in the order they fail.
- **Sprog:** engelsk hele vejen (brev, CV, matrix), fordi opslaget er engelsk, rollen er EMEA/global,
  og opslaget udtrykkeligt beder om CV i engelsk. Brugerens valg 29.11.2026.
- **Format:** masterdesign med navy banner, profil, 6 rækker i "what I have delivered",
  6 stillinger, kompetencetabel, kravmatrix på 26 krav, og de første 90 dage sammenlagt med
  spørgsmålene i én afsluttende sektion (pladshensyn).
- **Fire nye brugerbekræftelser 29.11.2026:** ordre, fakturering, kreditnotaer og backlog er
  arbejdet med "i alle de områder" (skrevet som proces, ikke som titel); ledelse er prøvet, men ikke
  af et team der hedder salg eller ordre; engelsk hele vejen; Salesforce er ikke prøvet, men
  kandidaten skriver selv kode og er AI-professionel bruger (Python, Claude API, SAP, Power BI).
- **Grænser holdt:** Salesforce Revenue Cloud er ikke brugt og står direkte; ingen SaaS-vendor-
  baggrund; to-lande-team (København/Sofia) er ikke prøvet; ingen tidligere titel som
  ordrechef; channel-salg kun på det niveau kanon understøtter (forhandlere/anbefalere).
- **Match:** ca. 45 % før bekræftelserne, ca. 70 % efter. Hullet er domænet (ordre/SaaS) og
  Salesforce; ledelse, drift, backlog-disciplin, KPI'er og proces er dokumenteret.
- **QA:** DYBDE 26/26, kultur 12/12 (100 %), humanisering 100/100, ATS 60 nøgleord og 0 mangler,
  sprogtjek EN, 4 sider (0,81/0,94/0,94/0,88).
- **Mod #467:** register, åbning (DO mod DN) og struktur er alle tre nye. style_guard 3/3.
- **Gate-erfaring:** H5 kan blokere på en tabelheader der gentager banneret; H11 tæller alle
  forekomster af ordet, ikke kun sætningsåbnere; policy kræver én matrixrække pr. krav, så rækker
  må ikke slettes for at spare plads.

### #469 — Netto · Serviceleder, Allerød (29.11.2026)

- **Register:** "Skiftet før dørene åbner". Det konkrete arbejde der ligger før kunden kommer ind:
  vagtplanen, oprydningen, kollegaen der har kørt hele ugen. Konkret og hverdagsnært, ikke
  ledelsesfilosofisk.
- **Åbning:** DP. Klokken otte står butikken klar, og det er ikke tilfældigt.
- **Struktur:** "Gulvet, vagten og menneskene" — butikken og kunden, bemanding og lønbudget, ledelse
  og trivsel.
- **Sprog:** dansk, fordi opslaget er dansk og Netto er en dansk kæde.
- **Format:** masterdesign med profil, 7 rækker i "hvad jeg har løst", 6 stillinger, uddannelse,
  kompetencetabel, kravmatrix på 19 krav, og de første 90 dage sammenlagt med spørgsmålene.
- **Fire nye brugerbekræftelser 29.11.2026:** kort butikserfaring fra tidligere (uden arbejdsgiver og
  periode); vagtplaner og lønbudget er fast arbejde; kundeservice er direkte kundekontakt i drift;
  stillingen søges bevidst, selv om den ligger et skridt tilbage fra direktørniveau.
- **Grænser holdt:** butikserfaringen er kort og står som kort; kasse, vareopfyldning og
  butiksøkonomi i Netto-skala er ikke dokumenteret; lønbudget er fulgt op i eget selskab, ikke i en
  butik; niveauet er nævnt som et valg, ikke som en hemmelighed.
- **Match:** ca. 40 % før bekræftelserne, ca. 65 % efter. Ledelse, bemanding, kundeservice og budget
  er dokumenteret; detailhandel og butiksdrift er det ikke.
- **QA:** DYBDE 19/19, kultur 10/10 (100 %), humanisering 100/100, ATS 57 nøgleord og 0 mangler,
  sprogtjek DA, 4 sider (0,56/0,86/0,86/0,19).
- **Mod #468:** register, åbning (DP mod DO) og struktur er alle tre nye. style_guard 3/3.
- **Noter:** fire em dashes blokerede i første build (H2) og blev erstattet af komma; "Det er ikke" x3
  og "Daglig" x4 blev omskrevet (H6/H11). Sidste side er tynd (19 %), fordi 90-dage-tabellen ikke kan
  splittes — accepteret frem for at fjerne indhold.

### #470 — Energinet · OT-ingeniør, Gastransmission, Ballerup (29.11.2026)

- **Register:** "Fejlen der ikke når ud til anlægget". Den tavse fejl i et kontrolsystem: det, der
  ikke bliver opdaget, fordi ingen kigger på listen, meddelelsen eller komponenten. Teknisk og
  præcist, ikke ledelsesfilosofisk.
- **Åbning:** DQ. En CVE lander som en meddelelse på en liste. Den ændrer sig ikke, fordi nogen
  læser den, og den forsvinder ikke, fordi nogen udsætter svaret.
- **Struktur:** "Fra liste til beslutning" — assetlisten, sårbarheden, beslutningen, og projektvejen
  fra krav til drift.
- **Sprog:** dansk, fordi opslaget er dansk og Energinet er en dansk, myndighedsnær virksomhed.
- **Format:** masterdesign med profil, 7 rækker i "hvad jeg har løst", 6 stillinger, uddannelse,
  kompetencetabel og kravmatrix på 18 krav. Fire sider.
- **Fire nye brugerbekræftelser 29.11.2026:** CVE/patch/asset-arbejde gjort i praksis; IEC 62443,
  NIS2 og CER arbejdet med (ikke kun læst); sikkerhedsgodkendelse og baggrundstjek intet problem;
  specialistrollen søges som bevidst fagligt valg under direktørniveau.
- **Grænser holdt:** ingen formel OT-sikkerhedscertificering, gastransmission er nyt, patch management
  i mindre skala end Energinets, og niveauet er nævnt som et valg.
- **Match:** ca. 70 %. OT-drift, CVE-arbejde, FAT/SAT og dokumentation er dokumenteret; gasdomænet og
  certifikatet er det ikke.
- **QA:** DYBDE 18/18, kultur 15/15 (100 %), humanisering 100/100, ATS 48 nøgleord og 0 mangler,
  sprogtjek DA, 4 sider (0,76/0,89/0,37/0,73), style_guard 3/3 mod #469.
- **Noter:** tre gange brød en sproglig rettelse kultur-gaten, fordi en frase blev bøjet, mistede sin
  tiltaleform ("fører dine opgaver til dørs") eller fik et ord indskudt. Kulturfraser er ordrette
  strenge. Dobbelt "om" i åbningen blev fanget ved gennemlæsning. `m.save()` manglede i første
  version, så scriptet rapporterede succes uden at skrive filen.

### #471 — OMT · Electrical Engineer, Odense/København (29.11.2026)

- **Register:** "Det, der ikke kan repareres fra land". En fejl på et skib kan ikke køres hjem i en
  varevogn: den nærmeste reservedel er en uge væk, og hjælpen er den, man selv har om bord.
- **Åbning:** DR. En tegning er færdig, længe før noget bliver bygget, og den skal holde, når der
  ikke er nogen til at rette den.
- **Struktur:** "Tegningen, tavlen og netværket" — design og dokumentation, installationen, og
  netværk/OT-sikkerhed.
- **Sprog:** dansk, fordi opslaget er dansk, selv om engelsk er forretningssprog i branchen.
- **Format:** masterdesign med profil, 7 rækker i "hvad jeg har løst", 6 stillinger, uddannelse
  (inkl. STCW), kompetencetabel og kravmatrix på 17 krav. Fire sider.
- **Fire nye brugerbekræftelser 29.11.2026:** København er det realistiske arbejdssted (Odense er
  ikke daglig pendling); Ex/ATEX arbejdet i praksis; både batterisystemer og brændselsceller;
  netværk er designet, ikke kun brugt. **Autonomi er ikke bekræftet** og står som åbent hul.
- **Grænser holdt:** skibsdesign er ny disciplin, ingen maritim industri-erfaring, autonomi ikke
  dokumenteret, FMEA arbejdet med men ikke certificeret, og Odense er ikke en mulig pendling.
- **Match:** ca. 65 %. El-design, beregninger, Ex/ATEX, netværk og OT-sikkerhed er dokumenteret;
  skibsdesign og maritim industri er det ikke.
- **QA:** DYBDE 17/17, kultur 14/14 (100 %), humanisering 100/100, ATS 49 nøgleord og 0 mangler,
  sprogtjek DA, 4 sider (0,74/0,90/0,94/0,13), style_guard 3/3 mod #470.
- **Noter:** kulturlisten gik fra 15 til 14 fraser, fordi "en bred vifte af opgaver inden for
  eldisciplinen" samtidig er en H1-kliché. Det er første gang en JD-frase er droppet for at bestå en
  anden gate — de to krav kan kollidere. H6-tærsklen er 3, ikke 4. Matrixen kunne ikke klemmes ind på
  side 3 trods smallere kolonner og kortere svar.

### #472 — McBride · Teamleder for Vedligehold, Hammel (29.11.2026)

- **Register:** "Der skal være plads til at komme til". Den bedste vedligeholdelse er den, der ikke
  behøver at blive akut: plads til hånden, til værktøjet og til den, der skal skifte delene klokken
  tre om natten.
- **Åbning:** DS. Der skal være plads til at komme til; ellers bliver vedligeholdelse til
  brandslukning.
- **Struktur:** "Pladsen, adgangen og udstyret" — plads og adgang, udstyret og fejlen, menneskene
  og skiftene.
- **Sprog:** dansk.
- **Format:** masterdesign med profil, 7 rækker i "hvad jeg har løst", 6 stillinger, uddannelse,
  kompetencetabel og kravmatrix på 17 krav. **Tre sider**, 97 % fyldning på den sidste.
- **Stærkeste kort:** elautoriseret maskinmester er opslagets første uddannelsesvalg, og
  LOTO/APV/arbejdstilladelser var fast ramme om alt arbejde på Lynetten — McBride giver eksplicit
  ejerskabet for "Permission to Work".
- **Grænser holdt:** 16 teknikere er flere, end han har haft direkte ansvar for; Biofos er
  forsyningsvirksomhed og ikke fabrik; McBrides ordning for Permission to Work kendes ikke; Hammel er
  ikke bekræftet som daglig pendling og står som et åbent spørgsmål i brevet.
- **QA:** MATRIX 18 rækker (17 krav), DYBDE 17/17, kultur 15/15 (100 %), humanisering 100/100
  uden advarsler, ATS 59 nøgleord og 0 mangler, sprogtjek DA, **3 sider** (fyldning 0,97),
  style_guard 3/3 mod #471.
- **Noter:** KULTUR startede på 3/15, fordi arbejdsgiverens fraser var parafraseret. Klichéen
  "er ikke kun" opstod også **på tværs af en sætningsgrænse** ("ikke kunne betale sig. At skabe...")
  — regex-scanning af undertekst fanger ikke det. Fire sider blev klemt til tre ved at fjerne
  `page_break()` før UDDANNELSE og forkorte matrixlabels; for korte labels kan dog udløse "tynd
  dokumentation", så to måtte gøres længere igen.

### #473 — ISS · Datacenter Critical Environment Technician, København (29.11.2026)

- **Register:** "Det, der ikke kan vente til i morgen". Arbejdet er at sørge for, at det aldrig
  bliver akut, og at kunne svare, når det bliver det.
- **Åbning:** ST (situation) — klokken er tre om natten, alarmen går, og der er ingen at spørge.
  **DS var opbrugt** (#472 brugte det), så grebet måtte skiftes.
- **Struktur:** "Vagten, anlægget og det, der ikke må falde" — vagten og overleveringen, anlæggene
  og overvågningen, kunden og dokumentationen.
- **Sprog:** dansk.
- **Format:** masterdesign med profil, 7 rækker i "hvad jeg har løst", 6 stillinger, uddannelse,
  kompetencetabel og kravmatrix på 17 krav. **Tre sider**, 98 % fyldning på den sidste.
- **Tre nye brugerbekræftelser 29.11.2026:** ABA/ABV er reel erfaring (rettelsen 26.11 afkraftet
  for dette område), periodiske eftersyn på UPS/no-break er udført, og turnussen én uge på/to uger
  fri passer.
- **Grænser holdt:** datacenter-erfaringen er bekræftet men uden navngiven arbejdsgiver;
  videoovervågning/CCTV er ikke bekræftet og nævnes ikke; antallet af kvartalseftersyn er ukendt og
  opfindes ikke.
- **QA:** MATRIX 18 rækker (17 krav), DYBDE 17/17, kultur 15/15 (100 %), humanisering 100/100
  uden advarsler, ATS 67 nøgleord og 0 mangler, sprogtjek DA, **3 sider** (fyldning 0,98),
  style_guard 3/3 mod #472.
- **Noter:** Kulturfilen havde selv en slåfejl ("lever" for "levere") — retter man i dokumentet i
  stedet, fejler gate'en uden at sige hvorfor. Fraser blev ødelagt af små indskud ("man skal
  **søge**" hvor der kræves "søger"; "man skal **tør du** gå forrest"); løsningen er at indsætte
  frasen som en citat-agtig sætning frem for at bøje den. **En-dash i datoperioder tælles som H2**
  — seks job-meta-linjer med "2024 – nu" udløste "en dash brugt som tankestreg". Manuel korrektur
  fangede tre ting, ingen gate ser: dobbelt "har har", en trunceret åbningssætning, og et "der" der
  pegede på intet.

### #474 — MES · Afdelingsleder, anlægs- og driftsafdeling, Brande (29.11.2026)

- **Register:** "Forsyningen stopper ikke, fordi det er weekend". Nettet har ikke åbningstider, og en
  afdelingsleder i netområdet skal kunne holde hovedet koldt, når opgaven ikke kan vente til mandag.
- **Åbning:** DR. Forsyningen har ikke åbningstider; det er den slags ansvar, der ikke skubbes.
- **Struktur:** "Nettet, opgaverne og de 15" — nettet og sikkerheden, opgaverne og leverandørerne,
  de 15 mennesker.
- **Sprog:** dansk.
- **Format:** masterdesign med profil, 7 rækker i "hvad jeg har løst", 6 stillinger, uddannelse,
  kompetencetabel og kravmatrix på 17 krav. **Tre sider**, 99 % fyldning på den sidste.
- **UFRAVIGELIGT:** opslaget nævner "el-installatør" som én af flere baggrunde. Den form **må ikke
  skrives** om kandidaten, og dokumentet nævner den derfor slet ikke — heller ikke som citat.
  Løsningen er maskinmestervejen, som opslaget selv nævner. Verificeret med tekst-scanning: `False`.
- **Tre nye brugerbekræftelser 29.11.2026:** kan flytte til Brande (skrives som plan, i modsætning
  til McBride/Hammel); koblings**anlæg** men IKKE kobling i nettet eller kontrolrum (ægte hul, står
  ligeud); reel erfaring fra 0,4/10 kV forsyningsnet (dokumentets stærkeste kort).
- **Grænser holdt:** koblinger i nettet ikke udført; 15 medarbejdere er flere end de 10 og 12, han
  har haft; myndighedskoordinering bekræftet kun som generel erfaring.
- **QA:** MATRIX 18 rækker (17 krav), DYBDE 17/17, kultur 15/15 (100 %), humanisering 100/100
  uden advarsler, ATS 71 nøgleord og 0 mangler, sprogtjek DA, **3 sider** (fyldning 0,99),
  style_guard 3/3 mod #473.
- **Noter:** Korte matrix-labels kollapser matchningen — forkortede labels gav "krav uden tilsvarende
  række i matricen" (0,4-lighed), og tre måtte gøres længere igen. **Kort er ikke gratis.**
  Kulturfraser blev brudt tre gange af mine egne grammatik-rettelser ("Opslaget kalder jobbet at
  skabe struktur" → "handler om at skabe struktur"). "perfekt" blev flagget som selvros af
  policyens personbeskrivelses-filter.

### #475 — COWI · High Voltage Specialist, req. 62070, Aalborg/Aarhus/Lyngby/Vejle (29.11.2026)

- **Format:** **CV-only, engelsk.** Opslaget siger udtrykkeligt: *"All you need to include in your
  application is your CV – no photo or application letter."* Derfor intet brev, ingen
  30-60-90-dagesplan, intet foto. Sekundært CV med profil, løst-opgaver, erfaring, uddannelse,
  kompetencer, sprog og 17-rækkers kravmatrix. **Tre sider**, fyldning 0,59.
- **Register:** "The primary component" (primary equipment · specification · supplier data ·
  interface · documentation · standard).
- **Åbning:** DU — en specifikation er kun så god som den, der har skullet levere på den.
- **Struktur:** "The standard, the documentation and the interfaces".
- **Sprog:** engelsk, fordi opslaget er engelsk og de to tidligere COWI-ansøgninger (61798, 61899)
  også blev bygget på engelsk. **Dansk er stadig i dokumentet** som dokumenteret sprogkrav.
- **Erfaring og grænser:** primærudstyr og HV-anlæg er bekræftet i generelle termer uden navngivne
  anlæg; AIS/GIS/offshore/turnkey kun "some of the types"; luftledninger ikke dokumenteret;
  PowerFactory/ETAP/PSCAD/Primtech ikke anvendt og nævnt som ikke anvendt; rådgivende rolle er
  ikke en tidligere ansættelse og står som et skift; lokation er fire kontorer, og flytning er
  **ikke** antaget.
- **QA:** MATRIX 18 rækker (17 krav), DYBDE 17/17, kultur 15/15 (100 %), humanisering 100/100 uden
  advarsler, ATS 60 nøgleord og 0 mangler, sprogtjek EN, 3 sider (0,59), style_guard 3/3 mod #474.
- **Noter:** "chartered maskinmester" er misvisende på engelsk og blev "authorised maskinmester" +
  den danske autorisation. "Maaloev" blev rettet til Måløv, som går gennem EN-gaten. Em dash i en
  tabelcelle tæller som H2-overtrædelse. **En forkortet kulturfrase ser rigtig ud og tæller nul** —
  gaten kræver frasen fuldt og ordret.

### #476 — HOFOR · Specialist til energianalyser, Forsyningsstrategi/Energianalyse (29.11.2026)

- **Format:** **motiveret CV, intet brev.** HOFOR siger udtrykkeligt: *"du skal ikke skrive en
  ansøgning, men blot sende dit CV, hvor du sætter nogle ord på din motivation"*. Samme format som
  de tidligere HOFOR-dokumenter (Risikoanalytiker, Maskinmester Vandværker). **Tre sider**, fyldning
  0,28.
- **Register:** "Usikkerheden i tabellen" (grundlag · usikkerhed · beslutning · økonomi ·
  formidling).
- **Åbning:** DV — en analyse bliver først til noget, når nogen tør skrive usikkerheden ind i
  tabellen.
- **Struktur:** "Fra grundlag til beslutning".
- **Sprog:** dansk.
- **DEN SVÆRESTE MATCH I SERIEN.** Opslagets kerne er kvantitativ analyse: Balmorel (GAMS), Monte
  Carlo, risikomodellering, usikkerhedsberegninger, elmarkedet, scenarieudvikling.
  **Brugerbekræftelse 29.11.2026: "Nej, intet af det."** Tilgang efter brugerens valg: **ærlig
  kandidat i omstilling** — modelleringshullet skrevet ligeud i motivationen, i et eget afsnit
  ("HVAD JEG IKKE HAR PRØVET, OG HVORDAN JEG VIL LÆRE DET") og i matrixen. Det må ikke antydes, at
  han har modelleret.
- **Stærkt og dokumenteret:** risikobaserede beslutningsoplæg i drifts- og projektregi, business
  cases med fuldt P&L, databehandling i Python og KPI-dashboards, systemforståelse, formidling på
  dansk, PRINCE2, 37 CAPEX-projekter, −40 % energiforbrug.
- **Også et hul:** B.Tech EQF6 er en professionsrettet ingeniøruddannelse på bachelorniveau, **ikke**
  en universitetsingeniørgrad eller en økonomuddannelse. Står ligeud.
- **QA:** MATRIX 14 rækker (13 krav), DYBDE 13/13, kultur 15/15 (100 %), humanisering 100/100 uden
  advarsler, ATS 65 nøgleord og 0 mangler, sprogtjek DA, 3 sider (0,28), style_guard 3/3 mod #475.
- **Noter:** "jeg er god til" er en H1-sabelonmarkør og blev flagget. Kulturfraser brød **igen** ved
  omskrivning ("Samme vane skal bære den skal bære…"), og denne gang fangede **ingen gate** den
  dublerede sætning — kun manuel læsning. "HOFOR kalder jobbet…" var en påstand om HOFORs ord, som
  opslaget ikke siger præcist; rettet til "Opslaget beskriver jobbet som…".
| #484 | Andreasen & Elmgaard A/S — Engineering Responsible, Søborg (DA, samlet DOCX) | Valideret produktion (GMP) | D (tallet: fem fagområder, ét projekt, og kun én, der skal holde dem sammen) | Teserne (grænseflader → designfasen → risiko → dokumentation → styringer → kultur → 90 dage) | **Samlet DOCX, DA.** Kravmatrix med 17 krav, alle med tal i dybden. ABB 800xA, Siemens S7 1500, URS/funktionsbeskrivelser og P&ID er bekræftet ja af bruger 16.12.2026. Kultur 12/12 efter rettet kultur.txt (3-adjektiv-stakken "proaktiv, struktureret og kommunikativ" måtte ud skrevet pga. H4). Register, åbning og struktur er nye i forhold til #483. Undgå næste gang: "den tekniske sammenhæng" med bestemt artikel, fordi kulturudtrykket kræver "teknisk sammenhæng" som udsnit; og gentagne "Dag 30/Dag 60/Dag 90"-sætningsåbninger (tæt på H6-grænsen). |
| #485 | Newsec — Team Lead, Energy Management, Kongens Lyngby (DA, samlet DOCX) | Energi og ejendomsrådgivning | G (spørgsmålet: Hvem sætter retningen for syv stærke specialister, uden at stå i vejen for deres faglighed?) | Før/efter (teamet i dag vs. om 12 måneder, punkt for punkt: retning, prioritering, viden, kunder, arbejdsgange) | **Samlet DOCX, DA.** Kravmatrix med 15 krav, alle med tal i dybden. Bruger-bekræftede ja 16.12.2026: energimærkning/energigennemgange, DGNB, ESG-rapportering/CSRD, Entolabs/CTS-analyse. Kultur 14/14. Register, åbning og struktur er nye i forhold til #484. Undgå næste gang: "Om 12 måneder"-sætningsåbninger brugt to gange (H6-grænsen) — hold pivot-åbninger under to ens; og 'dygtige specialister' som blødt rosord i matrixrække 2. |
| #486 | WSP — Projektleder/Projektchef til Forsyning og Anlægsteknik, Høje Taastrup (DA, samlet DOCX) | Forsyning og anlægsteknik | B (negation-maximen: et forsyningsprojekt bliver ikke besluttet på tegningen) | Beslutningskæden (udløser → scope → økonomi/kontrakt → udførelse → konsekvens) | **Samlet DOCX, DA.** Kravmatrix med 15 krav, alle med tal i dybden. Bruger-bekræftede ja 16.12.2026: separatkloakering, byggemodning og tekniske anlæg, kommuner/forsyningsvirksomheder som kunder; NEJ: hydraulikværktøjer (hydraulik kun nævnt som teamets disciplin). Kultur 15/15. Register, åbning og struktur er nye i forhold til #485. Undgå næste gang: "kommuner og forsyningsvirksomheder" som sætningsåbning tre gange (H6) — varierede to efter første byg; og "bæredygtighed" udløser falsk "dygtig"-træffet i policy (blød advarsel, uundgåeligt ord). |
| #487 | Bravida — Afdelingsleder til Infra Entreprise, Brøndby (DA, samlet DOCX) | Drift og vækst | A (Placeringen: det afgørende i en afdeling i vækst afgøres ugerne før, ikke på pladsen) | Ordlisten (seks ord fra opgaven: Drift · Menneskerne · Strukturen · Væksten · Ét Bravida · Fællesskabet) | **Samlet DOCX, DA.** Kravmatrix med 15 krav, alle med tal i dybden. Bruger-bekræftelse 16.12.2026: jernbane/banetekniske anlæg = NEJ (kun afdelingens opgaver i teksten, aldrig som erfaring), store kabelanlæg = JA, ladeinfrastruktur = JA. Kultur 16/16. Register, åbning og struktur er nye i forhold til #486. Bravida-serien må ikke genbruge registrene Entreprenør/Entreprenør-kundeservice/Kommerciel-forretningsmæssig/Byggemødet, åbning C/B/G/J eller strukturerne Problemkatalog/Før-efter/Målestokken/Dokumentrækken. Undgå næste gang: "dygtige kolleger" (kulturkrav) udløser blød "dygtig"-advarsel i policy (uundgåeligt ord); og "Afdelingen er i vækst" åbner to afsnit i træk, hvis ikke pivot-ordet står først. |
| #488 | Bravida — Afdelingsleder til VVS-entreprise, Kalundborg (DA, samlet DOCX, via Moment 205272) | Faget og holdet | E (tidsforskydningen: den dyre VVS-sag bliver dyr den uge, nogen så afvigelsen og ventede med at sige det) | Fejltilstandene (fem fejltilstande og hvad der fanger dem: projektøkonomien · koordineringen mellem fag · den tavse melding · beslutningerne under tempo · holdet der aldrig bliver fast) | **Samlet DOCX, DA.** Kravmatrix med 15 krav, alle med tal i dybden. Bruger-bekræftelse 18.12.2026: VVS-overenskomsten = JA, VVS-entrepriser i pharma/industri = JA, kunderelationer i Vestsjælland = NEJ (aldrig påstået — København-kunder, Kalundborg som kendskab). Kultur 15/15. Register, åbning og struktur er nye i forhold til #487. Bravida-blokkeringer fortsat gældende (ikke Entreprenør/Kundeservice/Kommerciel/Byggemødet, ikke C/B/G/J, ikke Problemkatalog/Før-efter/Målestokken/Dokumentrækken/Ordlisten). Undgå næste gang: "dygtige" udløser policy-advarsel igen (kulturkravet "tiltrække dygtige folk"); og "fejltilstand:" som sætningsåbning fem gange er tæt på H11-grænsen (første ord varierede, men hold pivot-ordene korte. |
| #489 | Brd. Klee — Intern sælger med teamlederansvar, Albertslund (DA, samlet DOCX, via Profilpartners) | Rådgivning og rytme | N (historien: 1944-baggaarden,1967 Albertslund og 1986 børsnotering vendt til det operative spørgsmål om opfølgningen) | Snitfladerne (fem snitflader: kunden · de eksterne sælgere · produktcheferne · teamet · ledergruppen) | **Samlet DOCX, DA.** Kravmatrix med 16 krav, alle med tal i dybden; kultur 16/16 lever i brev+profil (kultur-tabel UDEN for matrix — ellers røg matrix til to sider). Bruger-svar 19.12.2026: internt salg som funktion = JA (må påstås), Microsoft Dynamics 365 F&O = JA (kendskab/brug; SAP er stadig hoved-ERP), Albertslund = JA. Kultur 16/16 (100 %). Register, åbning og struktur er nye i forhold til #488 (Ingen Klee-blokke i serien; salgs-registre #463/#465 må ikke genbruges ordret). Undgå næste gang: første build indeholdt to opdigtede arbejdsgivere (Ildsted/Hydrema) — ERFARING altid trukket ordret fra master §2, aldrig husket; ordet "divisionschefen" skal stå standalone ("divisionschefer" matcher ikke ATS-mønsteret); 'digitalisering'×4 og 'dansk'×4 udløser H11 via matrix-celler/pointesætninger (accept, tæt på grænsen); preview_docx.py crashede på tblInd=None (null-guard rettet). **v2 CV-rettelser (19.12.2026):** aldrig opdigte uddannelser (fandt "Maskinmester 2003–2006" i første build — træk altid Uddannelse ordret fra master §3, herunder Tehran 1999–2003); "PRINCE2 Foundation" er ikke bekræftet (kun "certificeret projektleder"); "maskinmesteruddannelsen" findes ikke i master (brug "elautoriseret maskinmester" og "el- og maskinteknik"); talfejl 2003/2023 i krav 11; hilsen "Kære <modtager>," hører til i brevet; tom side 2 opstår når break-paragraffen rykker ud (læg sidebreak i signaturen). |
| #490 | PACCO A/S — Serviceleder til Ventilation, Roskilde (DA, samlet DOCX, via Dansk HR Service ApS) | Tillid og teknik | K (Modstriden: de to opgaver i opslaget trækker i hver sin retning, indtil nogen holder begge sammen — at bygge sit eget serviceteam over 12–18 måneder og samtidig stå med egne kunder fra dag ét) | Kontrakten, kalenderen, kassen og folkene (fire snit: kundernes aftaler · kalenderen over opgaverne · kassen bag tilbuddet · folkene i teamet) | **Samlet DOCX, DA.** 4 sider [2,3,4] fill 0.98; kravmatrix 16 rækker, DYBDE 16/16 (≥110 tegn), kultur 16/16 lever i brev+profil, humanisering 94/100, ATS 45/45 (0 mangler), DA 0 engelske, style 3/3 mod #489. Bruger-svar 19.12.2026: Ventek-Air = ventilationsfirma JA (ventilationsprojekter må skrives); IT-systemer til opgavestyring OG fakturering JA; "solid teknisk indsigt i ventilation" JA (hovedkort, bekræftet af Data Power-titlen "ansvarlig for el-teknik og ventilation"). **Pitfall fra #489 videreført:** alt verificeret mod master linje for linje FØR build (grep `GPA|Tehran|PRINCE2|Kørekort|maskinmester`) — 0 fejl fundet. Ny pitfall: preview_docx.py dropper signaturnavnet "Shahram Ajloo" på side 1 (teksten ender ved "Med venlig hilsen") — samme quirk som #489, docx'et indeholder navnet korrekt; ikke en Word-fejl. Ny opgave i rækken: matrix-række mistede krav-words ved komprimering (coverage 0,22 → ✗ policy) — trim ALDRIG krav-ords tokens ud af en række, kun fyldstof.
| #491 | Gentofte Kommune — Driftsleder til Gentofte Genbrugsstation (DA, samlet DOCX, via gentofte.dk) | Travlheden og trivslen | D (tallet: 260.000 besøgende, 40 affaldstyper, 12 medarbejdere som løftestang for den travleste station) | Ugen (mandag → fredag med et bevis pr. dag: tavlen · medarbejderne · borgere og leverandører · rådhuset · udviklingen) | **Samlet DOCX, DA.** 4 sider [2,3,4] fill 0.97; kravmatrix 16 rækker, DYBDE 16/16, kultur 16/16 i brev+profil, humanisering 94/100, ATS 44/44 (0 mangler), DA 0 engelske, style 3/3 mod #490. Adskiller sig fra ARC #447 (Synlig ledelse/BW/Nærvær-aftaler-overblik) og Gentofte Ejendomme (Når brugeren åbner døren/Retning, råderum, relationer). Bruger-svar 19.12.2026: affald/genbrug/genbrugsstation = NEJ (kun "driftsorienteret virksomhed"-rammen fra JD); direkte borgerdialog = JA (må påstås uden arbejdsgiverattribution). **Pitfalls:** (1) ats-suffixfanget rammer igen: "ledergrupper" (e-bortfald) matcher IKKE ordet "ledergruppe", og "overblikket" ("ket") matcher ikke "overblik" — skriv JD'ens egen bestemt form "ledergruppen" (+en) og/eller grundformen "overblik". (2) Matrix igen for høj: løsningen var at FJERNE H2 "Krav" over tabellen (kolonnenavnet står allerede i table-headerrækken) + cell margins 8→4 + font 8.5→8. (3) jd-filer må ikke ASCII-translittereres (naervaerende/faelles) — policy-match kræver rigtig dansk. (4) INTEL må ikke påstå "ingen tidligere Gentofte-ansøgning" uden grep — Gentofte Ejendomme ×2 og Direktør KMT findes. **v2-pitfall (19.12.2026):** Klee/PACCO-skabelonen håndbyggede matrixen med "Krav N" i kolonne 1 — kravteksten fra opslaget blev indlæst men aldrig vist (bruger: "Hvad er grunden til du ikke skriver hvad kravet er? skal HR gætte det?"). Altid models_table-mønsteret: kolonne 1 = selve kravet (fed, navy), header "Krav i opslaget"; faste bredder 7.6/9.0 cm; kolonne 2 komprimeres til >=110 tegn for at holde4 sider.
| #492 | Hitachi Energy — Project Manager Engineering, R0149499 (EN, samlet DOCX) | Styring og leverance | E (tidsforskydningen: et komplet substation loves før den sidste relæ er testet) | De fem forpligtelser (contractual agreements · quality standards · HSE requirements · financial targets · schedule commitments; én ejer/dato/RACI/status) | Nyt register: baseline, decision rights, interface board, capacity view, risk register, PDCA handover. Engelsk. Policy 17/17 dybde, kultur 20/20, ATS 46/46 (0 mangler), humanisering 100/100, sprog EN 2.481 ord/432 på krævet sprog/0 danske funktion ord, style_guard 3/3 mod #491. Lokal preview 4 sider [2,3,4], sidste side fill 0,87; alle sider visuelt læst, orphan ved Novo rettet. Word-rendering og audio/TTS read-aloud afventer. AIS/GIS fra Hitachi §208 er ikke importeret; words-filen er bevidst 46 termer. INTEL §286. |
| #493 | Coop Ejendomme — Teknisk Projektleder, energioptimering, solceller og BESS (DA, samlet DOCX) | Butikkens energikort | AC (beslutningen før driftsstoppet: adgang, data og ansvar før ændring i butikken) | Bruger → måling → tiltag → drift (butikschefer og brugsforeninger · Dalux FM og baseline · projekter og leverandører · aflevering og målt effekt) | Dansk. Policy 20/20, kultur 20/20, ATS 47/47 (0 mangler), humanisering 100/100, sprog DA 1.932 ord/464 på krævet sprog/0 engelske funktion ord, style_guard 3/3 mod #492. Lokal preview 4 sider [2,3,4], sidste side fill 0,98; alle sider visuelt læst. Kulturlisten gennemgået substantivt med strategifrasen genindsat; to bløde advarsler er false positives fra bæredygtige. Word-rendering og audio/TTS read-aloud afventer. Dalux FM direkte erfaring bekræftet 21.12.2026; ingen moduler, projekter, Vejle-pendling eller tiltrædelsesaftale opfundet. INTEL §287. |
| #494 | ROCKWOOL Group - Process Owner, Forecast to Plan, Hedehusene (EN, samlet DOCX, R0037206) | Ingeniør-præcis | A (placeringen: beslutningen tages i Hedehusene, skabes i 50 fabrikker) | Baseline, standard, rhythm (maturity-baseline → standard og dokumentation → ugentlig S&OE-rytme → de første 90 dage) | **Samlet DOCX, EN. Ingen kravmatrix** (brugerens spec25.12.2026: kun brev + sideskift + CV, ét kolonne, ingen tabeller, Calibri10,5, rigtige overskriftsstile/List Bullet,2 cm margener).6 sider: brev1-3, CV4-6. QA: humanisering100/100 uden advarsler, ATS67/67 (0 mangler), sprog EN (3 danske navneord = egennavne), kultur10/10, ingen tankestreger, ingen overskrift alene nederst (keep_next på overskrifter OG stillingslinjer), style_guard3/3 mod #493. Bruger-svar25.12.2026 (ask_user): S&OP/S&OE/demand planning = JA (uden arbejdsgiver/periode - kun generelt), procesudrulning på tværs af lande/sites = JA, internationale workshops = JA, SAP IBP = JA, BPMN-værktøj = JA (navn ikke oplyst - kun "BPMN"), S/4HANA + ML/planlægningssystemer = BEGGE. Undgå næste gang: "Evidence:/Proof:/Built on:/From practice:"-kæden i CV-bullets lå tæt på H11-grænsen; kontaktlinjen brev vs CV må aldrig være ordret identisk (H5 tæller den som gentagt sætning). |
| #495 | Novo Nordisk - Senior Project Manager, Operations, Drug Product Manufacturing Excellence, Lyngby (EN, samlet DOCX) | Produktionsgulvet | AD (opgavens ur: seks til tolv måneder, og dommen falder bagefter) | Diagnosis, implementation, measurable results (JD's egen kæde + de første 90 dage) | **Samlet DOCX, EN, 0 tabeller** (brugerens leverancespec).5 sider: brev1-3, CV4-5. QA: humanisering100/100 uden advarsler (200 sætninger, spredning10,4), ATS69/74 (5 bevidst udeladt: master's/science/economics/business administration/pmp), sprog EN, kultur16/16 ordret,0 tankestreger,0 orphan headings, sidste side fyldt0,97, style_guard3/3 mod #494. Bruger-svar25.12.2026 (ask_user): master's nævnes KUN i CV'et (ikke i brevet), rejse op til50 % GLOBALT = ja, kapacitetsmodeller i Excel/Python = ja, rådgivningslignende kundeleverancer fra ELOHVAC/Data Power = ja. Undgå næste gang: H11 tæller også CV-gruppeoverskrifter og skills-linjer ("Operational" x4) - tjek dem, ikke kun brevafsnittene; "We value ..." skal citeres som opslagets ord, ellers bliver brevets vi/jer forkert. |
| #496 | Everllence (tidl. MAN Energy Solutions) - Functional Team Coordinator, Operational Quality & Measuring, København SV (14429) (EN, samlet DOCX) | Målekæden | AE (tolerancen: hundrededele af en millimeter og et spor nogen kan følge) | Tolerance, gauge, record (målekæden + de første 90 dage) | **Samlet DOCX, EN, 0 tabeller**, 4 sider: brev1-2, CV3-4. QA: humanisering100/100 uden advarsler (142 sætninger, spredning11,2), ATS66/66 (0 mangler), sprog EN, kultur18/18 ordret,0 tankestreger,0 orphan headings, sidste side fyldt0,95, style_guard3/3 mod #495. Bruger-svar25.12.2026 (ask_user): CNC selv kørt/programmeret, CMM selv kørt, GD&T læses/tolkes, SPC+MSA/GR&R (ikke Q-DAS), 8D ja, kalibreringsprogram-ansvar ja - alle generelle, uden arbejdsgiver/periode. Undgå næste gang: (1) bekræftelser uden arbejdsgiver må ikke skrives ind i en navngiven stillings bullet (CNC blev flyttet ud af ARJ, instrumentering/kalibrering ud af Novo-bullet); (2) Q-DAS = ærligt "ikke anvendt", aldrig som erfaring; (3) "reliable documentation" m.m. skal matche store/små bogstaver i kultur.txt, ellers tæller grep forkert. |
| #497 | Sygna — Lead Commissioning Manager, EU (EN, samlet DOCX) | Bevisbyrden | AF (beviset: et system er ikke i drift, fordi det er spændingssat, men fordi nogen har set det fejle og rejse sig) | Playbook, witnessing, handover (playbook før program · witnessing skaber beviset · det tekniske fundament · QA/risiko/H&S · overdragelse til FM · ledelse uden mandat · "part of the solution" · 90 dage) | **Samlet DOCX, EN, 0 tabeller**, 4 sider: brev 1-2, CV 3-4. QA: humanisering 100/100 uden advarsler (142 sætninger, spredning 11,5), ATS 65/65 (0 mangler), sprog EN, kultur 19/19 ordret, 0 tankestreger, 0 orphan headings, sidste side fyldt 0,90, style_guard 3/3 mod #496. Bruger-svar 25.12.2026 (ask_user): dansk base + rejse i EU, 50-75 % rejse ok, L1-L5 + IST = ja, POE/soft landings = kun metodekendskab (skrevet som det), Lead-positionering. Undgå næste gang: (1) H11 tæller også CV-bullet-labels og stillingslinjer — "Commissioning…" x6 og "Data…" x5 blev først fanget der, ikke i brevet; (2) kulturfraser er case-sensitive: "Best-in-class…" i sætningsstart tæller ikke for "best-in-class commissioning services" — læg frasen midt i sætningen; (3) "Post-occupancy evaluation" med stort P matcher ikke "post-occupancy evaluation" i kultur.txt; (4) underskriftsparagraffen "What I bring is a can-do attitude…" må ikke lyde som ros af sig selv — den blev holdt konkret med to konkrete vaner som bevis. |
| #498 | Emerson — Sales Manager, Reliability Solutions - Nordics (EN, samlet DOCX) | Ordrebogen | AG (tallet: hver linje i ordrebogen har en kundes underskrift bag sig og en leveringsdato foran) | Order book, cadence, customer (ordrebog før ønskeliste · rytmen i et distribueret team · direkte og indirekte ressourcer · reliability som vedligeholdelsesargument · anlæggets sprog · kunden der ringer igen · 90 dage i regionen) | **Samlet DOCX, EN, 0 tabeller**, 4 sider: brev 1-2, CV 3-4. QA: humanisering 100/100 uden advarsler (135 sætninger, spredning 13,0), ATS 114/114 (0 mangler), sprog EN, kultur 19/19 ordret, 0 tankestreger, 0 orphan headings, sidste side fyldt 0,92, style_guard 3/3 mod #497. Bruger-svar 25.12.2026 (ask_user): eget ordre-/omsætningsmål = ja, instrumentering + DCS/SCADA = ja, Emerson-porteføljen kendes fra markedet men er ikke solgt, kun dansk og engelsk, tilstandsovervågning i praksis = ja, rejse i Norden regelmæssigt = ja. Undgå næste gang: (1) ATS-words må ikke indeholde værktøjer, kandidaten ikke har bekræftet (Danfoss, PLM, IIoT røg ud igen) — skriv listen fra opslaget, ikke fra branchen; (2) H11 ramte "Sales" x4, fordi både brevafsnit OG CV-bullet-labels tælles; (3) H6 ramte "I have worked" x3 — spred verberne (have run, have argued, have been); (4) CV-profilen blev skrevet i tredjeperson ("lets him") og brød tonen fra brevet — hold CV-profilen i jeg-form som i #495/#496; (5) når ordrebudget er bekræftet generelt, må det ikke pinnes til en navngiven stilling uden dokumentation, men P&L og eget salgsmål kan stå ved Data Power/ELOHVAC, hvor master dokumenterer det. |
| #499 | Novo Nordisk — Sr Operation Manager Professional (CMO), Clinical Supplies, Måløv (EN, samlet DOCX) | Frigivelsen | AH (datoen: den dag en batch frigives, står ikke i nogen projektplan) | Partner, plan, batch (partneren er processen · planen er et fælles dokument · batchen skal frigives · møder der flytter noget · menneskerne omkring batchen · 90 dage) | **Samlet DOCX, EN, 0 tabeller**, 4 sider: brev 1-2, CV 3-4. QA: humanisering 100/100 uden advarsler (121 sætninger, spredning 11,0), ATS 73/73 (0 mangler), sprog EN, kultur 20/20 ordret, 0 tankestreger, 0 orphan headings, sidste side fyldt 0,91, style_guard 3/3 mod #498. Bruger-svar 25.12.2026 (ask_user): ansvarlig for daglig drift hos ekstern producent = ja, batchdokumentation og frigivelseskoordinering = ja, klinisk forsyning/emballage = ja, faste møder med eksterne partnere = ja, SAP ERP + SAP IBP = ja, rejse til CMO-sites = ja. Undgå næste gang: (1) "Clinical…" x4 som sætningsåbner — både brevafsnit OG CV-bullet-labels tælles; (2) kulturfraser i sætningsstart tæller ikke ("Non-standard trial allocations", "Continuous improvement", "Supply chain operations") — læg dem midt i sætningen; (3) sidste side fyldt 0,75-0,89 krævede fire runder med små tilføjelser i Skills; mål 0,90 FØR læserunden; (4) "two years at Novo" blev rettet til "the period 2022 to 2024", fordi 20 måneder ikke er to år; (5) CV-profil i jeg-form fra start (lærdom fra #498). |
| #500 | Terma — Program Manager, Naval & C2, Program Excellence (Req. 1628), Lystrup/Søborg (EN, samlet DOCX) | Programkontrakten | AI (løftet: et program er ikke et stort projekt, men flere løfter til samme kunde, der skal gå i opfyldelse i en rækkefølge kunden kan leve med) | Direction, obstacles, priorities (retning før detaljer · forhindringer er arbejdet · tallene på et program · én kunde, flere projekter · domænet og godkendelsen · kultur · 90 dage) | **Samlet DOCX, EN, 0 tabeller**, 4 sider: brev 1-2, CV 3-4. QA: humanisering 100/100 uden advarsler (131 sætninger, spredning 11,4), ATS 95/95 (0 mangler), sprog EN, kultur 15/15 ordret, 0 tankestreger, 0 orphan headings, sidste side fyldt 0,91, style_guard 3/3 mod #499. Bruger-svar 25.12.2026 (ask_user): program med projektledere under mig = ja, kundeansvar på programniveau med kontraktændringer = ja, kan bekræfte begge clearance-krav = ja, maritim baggrund men ikke forsvarsprogrammer, Søborg-base, ledet udbud/kontrakt/change management = ja. Undgå næste gang: (1) ATS-words må kun komme fra opslaget — "programme" og "export control" blev fjernet igen, fordi de kom fra søsteropslaget; (2) H10/H11 tæller også CV-bullet-labels, så varier dem fra brevets afsnitsåbninger; (3) sidste side sad fast på 0,78-0,89 gennem fem runder — læg mærke til at tilføjelser i midten flytter tekst til side 3 og sænker fyldet på side 4; tilføj i Skills/Working practice, ikke i brevet; (4) Terma beder om at udelade foto og alder — nævnt i brevet som aktivt valg, ikke som undskyldning; (5) "defense and aerospace industry" står med opslagets egen stavemåde, mens resten af dokumentet er britisk engelsk. |
| #501 | Fresenius Medical Care — Managing Director Nordics & Baltics, Care Enablement (R0279912), Taastrup (EN, samlet DOCX) | Landekortet | AJ (billedet: en region er ikke ét marked, men flere markeder der deler tidszone og derefter er uenige om alt, der afgør et salg) | Countries, contracts, capability (landekort før kampagner · kontrakten er markedet · service er det andet salg · kapacitet, succession og kulturen · compliance der overlever et udbud · det jeg ville lære først · 90 dage) | **Samlet DOCX, EN, 0 tabeller**, 4 sider: brev 1-2, CV 3-4. QA: humanisering 100/100 uden advarsler (127 sætninger, spredning 11,6), ATS 103/103 (0 mangler, 0 blokeringer), sprog EN, kultur 19/19 ordret, 0 tankestreger, 0 orphan headings, sidste side fyldt 0,91, style_guard 3/3 mod #500. Bruger-svar 25.12.2026 (ask_user): kommercielt ansvar for både salg og marketing/portefølje = ja, solgt via offentlige udbud og rammeaftaler = ja, sundhedserfaring er life science/pharma (Novo) og ikke MedTech, kommercielt ansvar i flere nordiske markeder = ja, produktlanceringer og marketingaktiviteter = ja, base Taastrup. Undgå næste gang: (1) en python-redigeringsloop med `assert` på verbatim-tekst aborterede HELE sættet uden at skrive, fordi kildens linjer er wrapede — grep linjenummer og match de faktiske wrappede strenge, eller rapportér miss pr. erstatning; (2) ATS-words må kun komme fra opslaget: medical devices, kidney care, dialysis, ISO 13485, MDR, GDPR, OPEX og Swedish blev fjernet, fordi de ikke kan bruges ærligt; (3) H11 ramte igen både brevafsnit og CV-bullet-labels (commercial ×5, that ×4), og H6 ramte "I have run" ×3 — variér verberne på tværs af brev og CV; (4) kultur.txt må ikke indeholde fraser fra søsteropslag ("complexity of working in a regulated environment" røg ud, fordi den ikke står i dette opslag); (5) sidste side gik fra 0,73 til 0,91 ved at lægge stof i Skills (Governance, Markets and partners, Availability, Work authorisation) — ikke i brevet; (6) "such as Sweden, Norway and Finland" er skrevet som eksempler, fordi brugeren bekræftede flere nordiske markeder, ikke hvilke. |
| #502 | Novo Nordisk — Project Manager, New Product Introduction (NPI), Hillerød (EN, samlet DOCX) | Kritisk vej | AK (forskydningen: intet glider på den dag, det glider — årsagen er typisk seks uger gammel) | The plan, the dependencies, the decisions (planen er løftet · afhængigheder går mellem funktioner · beslutninger er den knappe ressource · struktur uden bureaukrati · 90 dage) | **Samlet DOCX, EN, 0 tabeller**, 4 sider: brev 1-2, CV 3-4. QA: humanisering 100/100 uden advarsler (126 sætninger, spredning 11,8), ATS 79/79 (0 mangler, 0 blokeringer), sprog EN, kultur 15/15 ordret, 0 tankestreger, 0 orphan headings (keep_with_next på alle virksomhedslinjer), sidste side fyldt 0,96, style_guard 3/3 mod #501. Bruger-svar 25.12.2026 (ask_user): NPI/industrialisering til production readiness i flere projekter = ja, tech/design transfer med ansvar = ja, kombinationsprodukter og drug delivery i praksis = ja, kvalificering/validering (IQ/OQ/PQ) selv udført = ja, AI-løsninger selv bygget = ja. Undgå næste gang: (1) ATS-words må ikke indeholde JD-fraser, der ikke kan skrives ærligt som sammenhængende tekst ("milestones and decisions visible" og "make interdependencies transparent" krævede omformuleringer midt i sætninger); (2) virksomhedslinjer i CV'et skal have keep_with_next, ellers kan de havne alene nederst på en side (fundet i preview, ikke af humaniser); (3) CV-bullet-labels tæller med i H11/H6 — "Stakeholder coordination" måtte ikke hedde "Stakeholder management" af ATS-grunde uden at begge fraser findes; (4) sidste side 0,78-0,96 krævede to runder, og tilføjelser i Skills flyttede Novo-stillingen til side 4 — tjek pagineringen efter hver tilføjelse; (5) årstal og begivenheder i brevet skal dateres fra brevets dato (Glemway-godkendelsen 17.12.2026 = "eight days ago", ikke "recently"). |
| #503 | Novo Nordisk — Senior Utilities Engineer, Clinical Supplies Packaging & Shipping (CSPS), Måløv (DA, CV med kort motivation, 3 sider) | Detailprojekteringen | AL (omkostningen ved en beslutning: løsningen bliver ikke dyr, da den bestilles, men da den tegnes) | Faciliteten, dokumentationen, driften (motivation · profil · sådan griber jeg opgaven an · nøglekompetencer · udvalgte leverancer · erfaring · anlæg · metoder · 90 dage · uddannelse · sprog) | **Ét DOCX, DA, 0 tabeller**, 3 sider, form efter opslaget (CV med kort motivation, ingen særskilt motiveret ansøgning). QA: humanisering 100/100 uden advarsler (109 sætninger, spredning 8,6), ATS 68/68 (0 mangler, 0 blokeringer), sprog DA, kultur 16/16 ordret, 0 tankestreger, 0 orphan headings, sidste side fyldt 0,84, style_guard 3/3 mod #502. **Genansøgning:** samme stilling som 24.12.2026 (`build_Novo_CSPS_SeniorUtilitiesEngineer.py`, register "Driften"/"GxP er hverdagen"/"Kravspecifikation → kvalificering → validering") — intet genbrugt, ny fil `_v2`. Undgå næste gang: (1) den gamle fil var bygget før den nuværende QA-gate og stod ikke i STILREGISTERET — tjek altid `output/` og INTEL for samme opslag FØR byg, ellers risikerer man at gentage en leverance; (2) CV-format uden brev giver 3 sider hurtigt: sidste side gik 0,10 → 0,39 → 0,63 → 0,74 → 0,82 → 0,84, så mål siderne undervejs i stedet for til slut; (3) enkeltord i sidste linje ("efter.") ser sjusket ud — forkort bullet'et; (4) dansk ATS-liste skal skrives i de bøjninger opslaget bruger (kravspecifikationer, installationer, medicinalindustrien) — ental/alental tæller hver for sig. |
| #504 | NOVENCO Building & Industry — Lead Electrical & Controls Engineer, R&D DTO, Næstved (EN, samlet DOCX) | Tavlen som dokumentation | AM (den anden godkendelse: kunden åbner lågen, inspektøren læser mærkaten) | Panels, protocols, proof (tavlen er dokumentet · arbejdet på tværs af huset · standarder der rejser · bevis ved enden af linjen · 90 dage) | **Samlet DOCX, EN, 0 tabeller**, 4 sider: brev 1-2, CV 3-4. QA: humanisering 100/100 uden advarsler (114 sætninger, spredning 9,9), ATS 69/69 (0 mangler, 0 blokeringer), sprog EN, kultur 15/15 ordret, 0 tankestreger, 0 orphan headings, sidste side fyldt 0,84, style_guard 3/3 mod #503. Bruger-svar 25.12.2026 (ask_user): EPLAN + AutoCAD + PCSCHEMATIC + SEE Electrical (fritekst), kommunikationsprotokoller kun via SCADA/BMS-integration, alle motortyper (async, PM, VFD, EC), hele UL/cUL- og US/Canada-regelsættet inkl. certificeringskoordinering, og har selv bygget styretavler. Undgå næste gang: (1) IO-Link blev fjernet fra ordlisten, fordi brugeren kun har protokoller via integration — skriv aldrig sensor-bus-erfaring ind på den baggrund; (2) H6 ramte "I have coordinated" x3, fordi både brev, standardafsnit og CV-profil gentog samme konstruktion — spred verberne på tværs af dokumentet, ikke kun i brevet; (3) kulturfraser i sætningsstart tæller ikke ("Technical ownership", "Structured problem-solving") — læg dem midt i sætningen; (4) ATS-fraser som "quality requirements" og "European standards" skal stå i præcis den form opslaget bruger (ental/flertal og rækkefølge); (5) tredje NOVENCO-ansøgning i arkivet (#444 Director Project Execution, #446 Produktionsteknolog) — nyt register og ny åbning hver gang. |
| #505 | Jacobs — Maskiningeniør med spildevandserfaring, Water & Wastewater Danmark (DA, samlet DOCX) | Driftsvinduet | AN (begrænsningen: anlægget kan ikke lukkes, fordi det skal bygges om, så driften bestemmer designet) | Anlægget, projekteringen, udførelsen (anlægget · projekteringen · udførelsen · kunderne og teamet · det jeg vil lære først · 90 dage) | **Samlet DOCX, DA, 0 tabeller**, 4 sider: brev 1-2, CV 3-4. QA: humanisering 100/100 uden advarsler (126 sætninger, spredning 9,2), ATS 68/68 (0 mangler, 0 blokeringer), sprog DA (2 engelske ord: slogan-citater), kultur 9/9 ordret, 0 tankestreger, 0 orphan headings, sidste side fyldt 0,89, style_guard 3/3 mod #504. Bruger-svar 26.12.2026 (ask_user): maskinprojektering selv i flere projekter, byggeledelse/fagtilsyn ejet selv, renseanlæg + pumpestationer + slam + biogas i drift og projekter, Design & Build (ikke FIDIC), udbudsmateriale og tekniske specifikationer selv skrevet. Undgå næste gang: (1) engelske kultur-citater i et dansk dokument udløser sprogtjekket (the/we/and/on tælles) — oversæt eller drop fraserne i stedet for at tvinge dem ind; (2) H11 ramte "tekniske" x4 og "Byggeledelse" x4, fordi CV-bullet-labels og brevafsnit tælles sammen; (3) periode-linjerne under stillingsoverskrifterne skal også have keep_with_next, ellers kan overskrift + periode stå alene nederst på en side; (4) FIDIC må ikke påstås (brugeren har kun Design & Build), og det står eksplicit i CV'et som ikke-prøvet. |
| #506 | Coloplast Danmark — Heylo Project Lead, Humlebæk (DA, samlet DOCX, job family Marketing) | Adgangsvejen | AO (adgangen: vejen fra afprøvning i sundhedsvæsenet til adgang for den enkelte bruger er projektet, ikke teknologien) | Adgangen, løsningen, udrulningen (adgangen · løsningen · udrulningen · teamet og kunderne · risici · det jeg vil lære først · 90 dage) | **Samlet DOCX, DA, 0 tabeller**, 4 sider: brev 1-2, CV 3-4 med sidebrydning før CV. QA: humanisering 100/100 uden advarsler, ATS 54/54 (0 mangler, 0 blokeringer), sprog DA (0 engelske ord, alle citater oversat eller droppet), kultur 15/15 ordret, 0 tankestreger, sidste side fyldt 0,91, style_guard 3/3 mod #505. Bruger-svar 26.12.2026 (ask_user): pharma/medtech ja, digitale løsninger udrullet eksternt, kommuner/hospitaler/betalere som kunder, bil og hospitalsmøder, kommerciel lancering ejet selv. Undgå næste gang: (1) engelske koncern-citater i et dansk dokument skal oversættes eller droppes, ellers fejler sprogtjekket; (2) H11 ramte "hver" som sætningsåbner fem gange på tværs af brev og CV-bullets, fordi sætningsåbnere tælles på dokumentniveau; (3) CV skal have eksplicit sidebrydning, ellers glider det ind midt på brevets side 2; (4) kulturfraser skal stå midt i sætningen i præcis bøjning ("samler" tæller ikke for "samle"). |
| #507 | Vestas — Head of Time and Material Sales (m/f/d), Copenhagen S, job 80698 (EN, samlet DOCX, Compliance/CV uden foto og uden gradueringsår) | Den transaktionelle motor | AP (den lille beslutning ved disken: hvilken prisliste, hvem godkender timen, er reservedelen på hylden, er jobbet faktureret før måneden lukker) | Modellen, maskinrummet, regionerne (the business behind the invoice · the model · the machine room · regions and people · what I do not bring · first 90 days) | **Samlet DOCX, EN, 0 tabeller**, 4 sider: brev 1-2, CV 3-4 med sidebrydning. QA: humanisering 100/100 uden advarsler, ATS 64/64 (0 mangler, 0 blokeringer), sprog EN uden blandet tekst, kultur 14/14 ordret, 0 tankestreger, sidste side fyldt 0,84, style_guard 3/3 mod #506. Bruger-svar 27.12.2026: egen T&M-forretning, teams på tværs af lande, P&L under 5 mio. kr. (ingen tal i dokumentet), model-/procesforandring på tværs af enheder, energi men ikke vind. Undgå næste gang: (1) Vestas' fair-hiring-krav betyder CV uden gradueringsårstal — uddannelseslinjer uden år, ansættelsesperioder beholdt; (2) H5 fanger gentagne sætninger på tværs af brev og CV, fx "Communication at all levels" i begge sektioner; (3) engelske opslag kræver `language_check --lang en`, ellers falder gate'en; (4) P&L-størrelse under 5 mio. kr. må ikke antydes som større, så der står kun "full P&L accountability" og ingen tal. |
| #508 | DSV — Manager, LAN Services, Hedehusene, req. 134974 (EN, CV alene, intet brev) | Driftskravet | AQ (den globale tjeneste som portefølje: én driftsmodel, femten mennesker, et tal der skal holde) | Porteføljen, teamet, beviset (motivation · profile · leadership and people · network and infrastructure scope · service performance and improvement · governance, vendors and money · stakeholder collaboration · selected results · experience · education · skills) | **CV alene, EN, 0 tabeller, 3 sider**, fordi DSV skriver "No cover letter needed; just include a short motivation in your CV". QA: humanisering 100/100 uden advarsler, ATS 85/85 (0 mangler, 0 blokeringer), sprog EN, kultur 15/15 ordret, 0 tankestreger, sidste side fyldt 0,94, style_guard 3/3 mod #507. Bruger-svar 27.12.2026: kun OT/industrinetværk (enterprise LAN er ikke hans baggrund, siges direkte), IT-infrastrukturansvar ja, op til 25 direkte + matrix, SLA/KPI ja, motivation vægter team og ledelse. Undgå næste gang: (1) når opslaget siger intet brev, skal leverancen være CV alene med motivationsafsnit — ikke et 4-siders brev+CV; (2) CV-alene-format kræver egen sidebalance: 3 sider med fill over 0,9 nås ved at trimme ~50 ord ad gangen, ikke ved at skrue på marginer; (3) H11 ramte "service", "that" og "network" som sætningsåbnere, fordi bullets i mange sektioner starter med samme fagord; (4) kulturfraser som "simplification, standardisation and automation" og "leads by example" skal stå midt i sætningen og i præcis form. |
| #509 | Maersk — Head of Marine People Strategy, Copenhagen, req. R204695 (EN, samlet DOCX) | Søfarende er ikke en målgruppe, de er besætningen | AR (porteføljen: tre programområder, en baseline der skal findes, og en flåde der er på søen mens man arbejder) | Baseline, programmet, rapporteringen (the baseline · the programmes · the team, the shore and the reporting · what I do not bring · first 90 days) | **Samlet DOCX, EN, 0 tabeller**, 4 sider: brev 1-2, CV 3-4 med sidebrydning. QA: humanisering 100/100 uden advarsler, ATS 71/71 (0 mangler, 0 blokeringer), sprog EN, kultur 17/17 ordret, 0 tankestreger, sidste side fyldt 0,97, style_guard 3/3 mod #508. Bruger-svar 27.12.2026: ikke sejlet som besætning (kun STCW og praktisk sejlads), egne trivsels-/kulturprogrammer, formelle kompetence- og performancerammer, tæt HR-samarbejde som leder, rapportering til direktionen. Undgå næste gang: (1) H6 ramte "I have not" x3 i det ærlige afsnit, så de tre benægtelser skal formuleres forskelligt; (2) kulturfraser midt i sætningen igen: "safe, inclusive and respectful environment", "ownership and accountability" og "high performing and engaged seafarers" fejlede som sætningsstart; (3) et citat skal gengives ordret, også når pronomenet skifter ("We value the diversity of our talent", ikke "its talent"); (4) en tekstlig indsættelse kan efterlade en ødelagt sætning ("High output of all of it"), så læs altid det redigerede afsnit efter et scripted replace. |
| #510 | WSP Danmark — Senior Projektleder, Projektering, Taastrup (DA, samlet DOCX) | Ydelseslinjen | AS (ydelsen: hvad er aftalt, hvornår er det færdigt, og hvem ejer grænsefladen) | Ydelsen, grænsefladerne, økonomien (ydelsen · grænsefladerne · økonomien · teamet og kulturen · de første 90 dage) | **Samlet DOCX, DA, 0 tabeller**, 4 sider: brev 1-2, CV 3-4 med sidebrydning. QA: humanisering 100/100 uden advarsler, ATS 69/69 (0 mangler, 0 blokeringer), sprog DA uden blandet tekst, kultur 14/14 ordret, 0 tankestreger, sidste side fyldt 0,76, style_guard 3/3 mod #509. Bruger-svar 27.12.2026: ansat i rådgivende ingeniørvirksomhed, ABR18 + ydelsesbeskrivelser, egen projekteringsledelse, økonomi/risiko på komplekse byggeprojekter, procesledelse og grænseflader. Undgå næste gang: (1) kulturfraser som starter med stort ord i opslaget skal stadig stå midt i sætningen i dokumentet ("en verden fuld af muligheder", "en venlig og inkluderende kultur"); (2) citater med stort begyndelsesbogstav skal gengives med citationstegn og præcis form; (3) ATS tæller ental, så "styregrupper" og "interessenthåndtering" dækker ikke "styregruppe" og "interessenter"; (4) en bekræftet rådgiverbaggrund ophæver ældre formuleringer om det modsatte, og profil.md skal opdateres med samme. |
| #511 | Johnson Controls — BMS Commissioning Engineer, Data Centres, Roskilde, WD30278283 (EN, samlet DOCX) | Idriftsættelsesprotokollen | AT (protokollen: punktet der ikke virker er ikke et teknisk problem men en kundes problem) | Tidsplanen, protokollen, økonomien (the schedule · the protocol · the money · the team and the stakeholders · first 90 days) | **Samlet DOCX, EN, 0 tabeller**, 4 sider: brev 1-2, CV 3-4 med sidebrydning. QA: humanisering 100/100 uden advarsler, ATS 73/73 (0 mangler, 0 blokeringer), sprog EN, kultur 15/15 ordret, 0 tankestreger, sidste side fyldt 0,76, style_guard 3/3 mod #510. Bruger-svar 27.12.2026: navngivne BMS-platforme (hvilke ikke oplyst), datacenter/kritisk IT ja, regulerede miljøer ja, MS Project/Primavera ja, idriftsættelse ledet som projektleder. Undgå næste gang: (1) platformnavne må ikke skrives, når brugeren kun bekræfter "en eller flere" — udelad dem også fra words-filen, ellers tvinger ATS'en en påstand frem; (2) PMP og ATS var ikke bekræftet og blev fjernet fra words-filen i stedet for at blive opfundet; (3) opslagets titel og stillingsbeskrivelse kan være forskellige (Commissioning Engineer vs BMS Project Manager), så brevet skal adressere begge; (4) kulturfraser med stort begyndelsesbogstav skal citeres eller indgå midt i sætningen. |
| #512 | Novo Nordisk — Senior Manager, Quality Support, Hillerød (DA, samlet DOCX) | Kvaliteten på gulvet | AU (gulvet: beslutningen klokken 03.20 på lageret, som kvalitetsfunktionen skal gøre mulig og dokumenteret) | Gulvet, systemet, menneskerne (gulvet · systemet · menneskerne · digitalisering og data · det vil jeg lære først · de første 90 dage) | **Samlet DOCX, DA, 0 tabeller**, 4 sider: brev 1-2, CV 3-4 med sidebrydning. QA: humanisering 100/100 uden advarsler, ATS 94/94 (0 mangler, 0 blokeringer), sprog DA uden blandet tekst, kultur 17/17 (oversatte danske gengivelser, se note), 0 tankestreger, sidste side fyldt 0,64, style_guard 3/3 mod #511. Bruger-svar 27.12.2026: GMP+GDP, cLEAN og shop floor management, deltaget i audits/inspektioner, team på tværs af lokationer, on-site-modellen acceptabel. Undgå næste gang: (1) engelsk opslag med dansk dokument betyder, at ordlisten skal være dansk — en bilingual ordliste gav 38 falske mangler; (2) kulturfraser fra et engelsk opslag skal oversættes til dansk og dokumenteres som oversættelse, ellers fejler sprogtjekket; (3) dansk bøjning dræber ordret-match ("dokumentationen" dækker ikke "dokumentation", "reducerede" ikke "reducere"), så skriv grundformen midt i sætningen; (4) H6 ramte "Jeg har ledet" x3 og H5 ramte en gentaget sætning om kompetenceudvikling. |
| #513 | AFRY — Erfaren ingeniør til procesudstyr og clean utility, Herlev (DA, samlet DOCX) | Specifikationen som kontrakt | AV (grænsefladen: en forsyning med ren damp er ikke et rør, men et system af komponenter, og det der svigter sent, er næsten altid en grænseflade) | Krav, grænseflader, kunde (kravet · grænsefladerne · kunden · kulturen · det vil jeg lære først · de første 90 dage) | **Samlet DOCX, DA, 0 tabeller**, 4 sider: brev 1-2 med underskrift nederst på side 2, CV 3-4 bag sidebrydning. QA: humanisering 100/100 med kun den ikke-blokerende H10-note (12 overskrifter), ATS 78/78 (0 mangler, 0 blokeringer), sprog DA uden blandet tekst, kultur 19/19, 0 tankestreger, sidste side fyldt 0,64, style_guard 3/3 mod #512. Bruger-svar 27.12.2026: clean utility **specificeret og koordineret** (ikke dimensioneret alene), **6+ år** i pharma/medtech bekræftet, **containment/pulverhåndtering ja**, **tech transfer og WPO nej**, **lead engineer på udstyrspakker ja**. Undgå næste gang: (1) ATS-læseren tæller kommentarlinjer med i ordlisten, så `#`-linjer skal fjernes; (2) dansk bøjning dræber ordret-match igen ("koordineret" dækker ikke "koordinere") — skriv grundformen i en sætning; (3) kulturfraser midt i sætningen skal stå med lille begyndelsesbogstav, ellers fejler den versalfølsomme grep; (4) kravmatrix-tabel er fravalgt, fordi de seneste leverancer er 4-siders samlet dokument uden tabeller. |
| #514 | AFRY — El-ingeniør, Projects & Engineering, Herlev (DA, samlet DOCX) | Egenkontrol som faglighed | AW (egenkontrollen: tavlen der ser rigtig ud på tegningen og alligevel er forkert, fordi strøm, selektivitet og dokumentation ikke hænger sammen) | Projektering, egenkontrol, drift (projekteringen · egenkontrollen · driften · kunden · kulturen · det vil jeg lære først · de første 90 dage) | **Samlet DOCX, DA, 0 tabeller**, 4 sider: brev 1-2 med underskrift nederst side 2, CV 3-4 bag sidebrydning. QA: humanisering 100/100 med kun den ikke-blokerende H10-note (13 overskrifter), ATS 77/77 (0 mangler, 0 blokeringer), sprog DA uden blandet tekst, kultur 18/18, 0 tankestreger, sidste side fyldt 0,66, style_guard 3/3 mod #513. Bruger-svar 27.12.2026: **fagligt ansvar for projektering af eltavler, forsyning, distribution og tekniske installationer**, **egenkontrol udført og dokumenteret**, **BMS/CTS eller SRO integreret**, **erfaring med sikringsinstallationer** (ikke kun interesse), **ingen installatøruddannelse**. Undgå næste gang: (1) "as-built" udløser sproggaten som engelsk ("as" x4), så skriv "som bygget"; (2) H11 fangede "Egenkontrol" som sætningsåbner fem gange — variér med "At udføre egenkontrol", "Før aflevering er egenkontrol..."; (3) kulturfraser midt i sætningen skal stå ordret som i kulturfilen, inklusive ordstilling; (4) kopieret bygger-hoved skal have docstring og OUT opdateret, ellers overskrives forrige dokument; (5) lokal branch kan stå på den gamle fork-base — rebase --onto origin/<branch> og forvent konflikt i de fire logfiler, hvor `--ours` sletter egne tilføjelser, så de skal indsættes igen. |
| #515 | AFRY — Byggeleder til El-infrastrukturprojekter, Transmission & Distribution, Herlev (DA, samlet DOCX) | Byggepladsen som kontor | AX (morgenmødet klokken syv, hvor entreprenør, elektriker og tilsyn skal afgøre sikkerhed, fremdrift og ansvar på ti minutter) | Pladsen, kontrakten, afleveringen (pladsen · kontrakten · afleveringen · kulturen · det vil jeg lære først · de første 90 dage) | **Samlet DOCX, DA, 0 tabeller**, 4 sider: brev 1-2 med underskrift nederst side 2, CV 3-4 bag sidebrydning. QA: humanisering 100/100 med kun den ikke-blokerende H10-note (12 overskrifter), ATS 78/78 (0 mangler, 0 blokeringer), sprog DA uden blandet tekst, kultur 17/17, 0 tankestreger, sidste side fyldt 0,70, style_guard 3/3 mod #514. Bruger-svar 27.12.2026: **fagtilsyn og koordinering af entreprenører, IKKE byggeleder med samlet dagligt ansvar**, **primært tekniske installationer og el-infrastruktur, i begrænset omfang bygge- og anlægsarbejder**, **højspændingsanlæg i anlægsprojekter ja**, **rejser mellem byggepladser og sikkerhedsgodkendelse accepteret**. Undgå næste gang: (1) når titlen er et gap, skal det stå i brevets tredje afsnit som "jeg har ikke båret titlen, jeg har båret opgaven" med entreprise- og projektledelseserfaringen som dokumentation; (2) ATS-listen skal indeholde de uddannelsesveje, opslaget nævner, og de skal nævnes som "to af de fire", ikke påstås; (3) "risici" dækker ikke "risiko", så begge former skal stå i teksten; (4) ord som "interessenter" og "systemer" falder ud, hvis man kun skriver entreprenører og anlæg. |
| #516 | AFRY — Erfaren Commissioning Rådgiver, Herlev (DA, samlet DOCX) | Commissioning som sekvens | AY (sekvensen: krav, grænseflader, test, dokumentation og den underskrift ingen kommer udenom; springer man i rækkefølgen, bliver det dyrere) | Kravene, testen, overtagelsen (kravene · testen · overtagelsen · kunderne · kulturen · det vil jeg lære først · de første 90 dage) | **Samlet DOCX, DA, 0 tabeller**, 4 sider: brev 1-2 med underskrift nederst side 2, CV 3-4 bag sidebrydning. QA: humanisering 100/100 med kun den ikke-blokerende H10-note (13 overskrifter), ATS 75/75 (0 mangler, 0 blokeringer), sprog DA uden blandet tekst, kultur 18/18, 0 tankestreger, sidste side fyldt 0,68, style_guard 3/3 mod #515. Bruger-svar 27.12.2026: **DS 3090 ja**, **commissioning på bygninger drevet selvstændigt som ansvarlig**, **netværk på Sjælland ja**, **har solgt rådgivningsydelser og udviklet kunderelationer selv**; VVS fortsat uden autorisation. Undgå næste gang: (1) H11 rammer både "Test" og "Commissioning" som sætningsåbnere, når faget er titlen — variér med "En test er...", "Arbejdet begynder...", "Prøvning og idriftsættelse..."; (2) ATS-ordene "installatør", "kommunikation" og "entreprise" falder ud, når teksten kun handler om fag og kunder; (3) når kravet (DS 3090) er opfyldt, skal det stå i tredje afsnit som fastslået faktum og ikke gemmes i CV'et; (4) manglende opbygning af et fagområde fra nul skal erkendes eksplicit, også når resten af profilen matcher. |
| #517 | AFRY — Erfaren utility-ingeniør, Industry Buildings, Herlev (DA, samlet DOCX) | Forsyningen som et system | AZ (regnestykket over hele anlægget: den ene besparelse bliver den anden posts udgift, og man kan ikke optimere køl, varme, trykluft og vand hver for sig) | Behovet, anlægget, driften (behovet · anlægget · driften · kulturen · det vil jeg lære først · de første 90 dage) | **Samlet DOCX, DA, 0 tabeller**, 4 sider: brev 1-2 med underskrift nederst side 2, CV 3-4 bag sidebrydning. QA: humanisering 100/100 med kun den ikke-blokerende H10-note (12 overskrifter), ATS 78/78 (0 mangler, 0 blokeringer), sprog DA uden blandet tekst, kultur 19/19, 0 tankestreger, sidste side fyldt 0,68, style_guard 3/3 mod #516. Bruger-svar 27.12.2026: **10+ år med projektering af forsyningsanlæg**, **køleanlæg, varmepumper, varmeforsyning, trykluft og vandbehandling ja, kedelanlæg nej**, **forsyningsstrategier og CO2-reduktionsplaner ja**, **arbejdssted Herlev**. Undgå næste gang: (1) en kulturfrase kan indeholde et forbudt udtryk ("du får i høj grad indflydelse på løsningerne" rammer H1 på "høj grad"), så frasen skal udgå og erstattes af en anden fra opslaget; (2) når opslagets uddannelsesvej ikke matcher præcist (maskiningeniør/VVS-ingeniør mod maskinmester + elektromekanisk ingeniør), skal ligheden forklares fagligt, ikke påstås som identisk; (3) kedelanlæg er det ene anlæg, der ikke er projekteret, og det skal stå som ærligt punkt i tredje afsnit med henvisning til opslagets egen formulering om, at ingen mestrer alle anlægstyper fra dag 1. |
| #518 | FUJIFILM Biotechnologies — Senior Spare Parts Warehouse Assistant, Hillerød (DA, samlet DOCX) | Reservedelen der ikke findes | B (reservedelen der ikke findes, da den skulle bruges: nedetid skabes af en manglende pakning og en genbestilling sendt en uge for sent, ikke af en strategi) | Lageret, leverandøren, vedligeholdelsen (lageret · leverandøren · vedligeholdelsen · kulturen · det vil jeg lære først · de første 90 dage) | **Samlet DOCX, DA, 0 tabeller**, 4 sider: brev 1-2 med underskrift nederst side 2, CV 3-4 bag sidebrydning. QA: humanisering 100/100 med kun den ikke-blokerende H10-note (12 overskrifter), ATS 75/75 (0 mangler, 0 blokeringer), sprog DA uden blandet tekst, kultur 13/13 (danske gengivelser af et engelsk opslag), 0 tankestreger, sidste side fill 0,68, style_guard 3/3 mod #517. Bruger-svar 27.12.2026: **reservedelsstyring, teknisk lagerdrift, indkøb, leverandørkontakt, min/max og varemodtagelse ja**, **stykliste/BOM ikke bekræftet og derfor udeladt**, **motivation: tættere på driften**, **dansk dokument trods engelsk opslag**, **brev + CV**. Undgå næste gang: (1) engelsk opslag med dansk dokument betyder, at kulturfraserne er oversættelser og skal stå i `kultur.txt` som sådan; (2) engelske ord midt i dansk tekst (kitting, sourcing, as-built) udløser sproggaten, så de skal omskrives (klargøring, indkøb, som bygget); (3) "muligheden for at" er en H1-skrabelon, så en kulturfrase, der starter sådan, må udgå; (4) H6 fangede "Jeg har arbejdet" tre gange på tværs af brev og CV, og H11 fangede "Indkøb" fire gange som CV-bullet-åbner; (5) INTEL-nummerering: tjek det højeste §-nummer i filen før der tildeles et nyt, ellers kolliderer noten med en ældre sektion. |
| #519 | ICON Strategic Solutions — Study Site Management Specialist, Copenhagen (remote), EN, samlet DOCX | Evidence at the site | C (studiet bliver ikke bedømt på planen men på filen, den dag nogen åbner den to år senere og spørger, hvorfor dokumentationen og site-loggen ikke siger det samme) | Sites, documents, timelines (sites · documents · timelines · the culture · what I would learn first · first 90 days) | **Samlet DOCX, EN, 0 tabeller**, 4 sider: brev 1-2 med underskrift nederst side 2, CV 3-4 bag sidebrydning. QA: humanisering 100/100 med kun den ikke-blokerende H10-note (12 overskrifter), ATS 64/64 (0 mangler, 0 blokeringer), sprog EN uden blandet tekst, kultur 11/11, 0 tankestreger, sidste side fyldt 0,77, style_guard 3/3 mod #518. Bruger-svar 27.12.2026: **klinisk erfaring kun indirekte** (leverancer til kliniske/laboratoriemiljøer fra teknisk side), **ingen site start-up, feasibility eller IRB/EC**, **toårskravet dækket via Novo 2022-2024 + pharma/medtech 5+ år, ingen CRO**, **engelsk dokument**, **vinkel: ærlig overførselshistorie**. Undgå næste gang: (1) når et kernekrav ikke er opfyldt (klinisk drift), skal det stå i brevets første afsnit som "what I do not bring", ikke gemmes i et forbehold til sidst; (2) ATS-fraser skal skrives ordret, også bindestregsformer (import/export licences, ikke "import or export licences"); (3) H11 ramte dokumentation/data/cross-functional som sætningsåbnere fire gange hver, fordi fagordene også er bullet-åbnere; (4) engelsk dokument giver flere kulturfraser end et dansk, fordi opslagets egne formuleringer kan bruges næsten ordret. |
| #520 | TDC Brands — RPA Driftsansvarlig, Teglholmsgade 1, København SV (req10833), DA, CV med kort introduktion | Driftsbordet klokken 06 (driften måles på, hvad der skete, mens ingen kiggede) | D (et team med 250 processer i drift, en platform der skal køre hver nat, og en rolle hvor arbejdet består i at holde noget kørende frem for at bygge noget nyt) | Driften, hændelsen, forbedringen (hvorfor jeg søger · profil · sådan læser jeg rollen · drift og hændelser · fejlsøgning, data og værktøjer · automatisering og AI · dokumentation, rapportering og koordinering · udvalgte resultater · erfaring · uddannelse · sprog og øvrigt) | **CV alene, DA, 0 tabeller, intet foto, ingen alder**, 3 sider: introduktion og kompetencesektioner side 1-2, erfaring fra toppen af side 3 bag sidebrydning. QA: humanisering 100/100 med kun den ikke-blokerende H10-note (11 overskrifter), ATS 61/61, sprog DA uden blandet tekst, kultur 11/11, 0 tankestreger, sidste side fyldt 0,68, style_guard 3/3 mod #519. Bruger-svar 27.12.2026: **ingen RPA-erfaring og ingen Blue Prism** (siges direkte), **PowerShell, SQL og Python som reelt brugte værktøjer**, **ingen Jira/ServiceNow** — i stedet vægt på programmering med AI og nysgerrighed i AI, format = **CV med kort introduktion**, følger opslagets krav om intet brev og intet foto. Undgå næste gang: (1) "ikke kunne levere" og "ikke kun på" udløser H1 som falsk match på klischeen "ikke kun", fordi checken matcher som delstreng; (2) kulturfraser på dansk er trekantsfølsomme: "Teknisk forståelse…" og "Varierede opgaver…" skal stå med stort begyndelsesbogstav, og "tager ejerskab" må ikke blive til "tager jeg ejerskab"; (3) når CV'et skal bære både en kort introduktion og 11 kulturfraser, skal de lægges i en selvstændig sektion ("Sådan læser jeg rollen") frem for at blive presset ind i profilen, hvor de gentager introduktionen. |
| #521 | LEO Pharma — External Manufacturing Lead, Ballerup (Job ID 5116), EN, CV med kort introduktion | The partner who has to say yes (den eksterne partner skal sige ja til noget, nogen andre har besluttet, og det er der arbejdet ligger) | E (et produkt LEO ikke selv fremstiller, en partner der gør, og en forsyning til markedet der afhænger af begge) | Supply, partners, evidence (why this role · profile · how I read the role · external partners and supplier relationships · gxp, deviations and change control · cross-functional execution and escalation · supply, cost and risk · selected results · experience · education · languages and other) | **CV alene, EN, intet foto, 0 tabeller**, 3 sider: introduktion og kompetencesektioner side 1-2, erfaring fra toppen af side 3 bag sidebrydning. QA: humanisering 100/100 med kun den ikke-blokerende H10-note (11 overskrifter), ATS 52/52, sprog EN uden blandet tekst, kultur 11/11, 0 tankestreger, sidste side fyldt 0,76, style_guard 3/3 mod #520. Bruger-svar 27.12.2026: **ingen CMO-erfaring** (siges direkte i introduktionens andet afsnit), **8-årskravet håndteres som ved ICON** (Novo 2022-2024 plus 5+ år pharma/medtech, men der siges eksplicit, at det ikke strækkes til otte år i en pharma-supply chain), **engelsk dokument**, format som opslaget (CV med få sætninger om interessen). Undgå næste gang: (1) engelske kulturfraser sad i første forsøg, fordi opslaget er på engelsk, mens de danske kræver ordret disciplin; (2) ATS-fraser skal i ental/flertal som opslaget skriver dem ("regulatory filings", ikke "a regulatory filing"); (3) CV med kort introduktion ramte 4 sider ved cirka 2160 ord, så 3 sider kræver cirka 2050 ord og en rundhåndet sletning af de svageste resultat-bullets. |
| #522 | Ørsted Bioenergy & Thermal Power — System Manager til optimering af kraftværksvedligehold, Avedøreværket, DA, brev + CV | Systemet bag havariet (havariet starter et andet sted, end hvor det viser sig) | F (et havari starter som en vibration nogen noterede, og et interval nogen kopierede fra et andet anlæg) | Anlæggene, data, beslutningen (+ Det lokale ansvar) | **Brev + CV, DA, 0 tabeller**, 4 sider: brev 1-2 med underskrift nederst side 2, CV 3-4 bag sidebrydning. QA: humanisering 100/100 med kun den ikke-blokerende H10-note (10 overskrifter), ATS 46/46, sprog DA uden blandet tekst, kultur 11/11, 0 tankestreger, sidste side fyldt 0,76, style_guard 3/3 mod #521. Bruger-svar 27.12.2026: "Alle" på spørgsmålene om RCM/FMECA/reliability, vedligeholdelsesplaner og servicekontrakter samt vedligeholdelsessystemer → **RCM, FMECA, reliability, planer, servicekontrakter, SAP og IBM Maximo** skrives som erfaring. **Kraftværksansættelse er ikke opgraderet**: profilen siger fortsat ingen ansættelse på kraftværk, og brevet siger det direkte i andet afsnit, sammen med at der ikke er arbejdet med dampturbiner og at kedelerfaringen er fra Biofos/Lynetten. Undgå næste gang: (1) en tredje navneblok i samme dokument udløser H5 som blokerende dublet, så sidebrydninger i CV'et skal ikke gentage kontaktblokken; (2) de samme fagord som sætningsåbnere ("Forebyggende vedligehold…" tre gange) udløser H11, også når de står i både brev og CV; (3) et brev på 70 linjer giver en næsten tom side 2, så brevets længde skal ramme enten cirka 55 linjer (én side) eller cirka 95 til 110 linjer (to sider). |
| #523 | Boligkontoret Danmark — Driftschef, afdelingskontoret i Holte, DA, brev + CV | Vandhanen der virker (for en beboer er driften en vandhane, en opgang og en vicevært) | G (beboeren vurderer ikke driften på organisationen men på de tre ting, der virker om formiddagen) | Menneskene, økonomien, bygningerne | **Brev + CV, DA, 0 tabeller**, 4 sider: brev 1-2 med underskrift nederst side 2, CV 3-4 bag sidebrydning. QA: humanisering 100/100 med kun den ikke-blokerende H10-note (9 overskrifter), ATS 48/48, sprog DA uden blandet tekst, kultur 11/11, 0 tankestreger, sidste side fyldt 0,81, style_guard 3/3 mod #522. Bruger-svar 27.12.2026: **bestyrelsesarbejde i anden form, ikke almene boliger** (siges direkte, beboerdemokrati skrives som noget der læres), **fagtilsyn og koordinering af entreprenører, ikke tovholder på renoveringer**, **anlægsbudget og regnskabsopfølgning begge selv**, **25-30 aftenmøder og egen bil accepteret**. Undgå næste gang: (1) ATS-checken kræver hele ord med bøjningsendelser fra en fast liste, så "boligafdelingerne", "ejendomsfunktionærerne" og "den daglige drift" IKKE dækker "boligafdelinger", "ejendomsfunktionærer" og "daglig drift" — skriv grundformen et sted i teksten; (2) når et opslag har mange sektorord, er et kort afsnit om sektoren billigere end at presse ordene ind i bullets; (3) fylden kryber opad, når kulturfraserne skal ind ordret, så fjern de svageste CV-bullets i samme runde. |
| #524 | Novo Nordisk — Equipment Scientist, Equipment & Facilities, CMC Drug Product Development, Måløv (EN, samlet DOCX) | Ready before 08.00 | H (dagsforløbet: 07.10 i laboratoriet, hvor et forsøg venter på udstyr, der skulle have været kvalificeret og kalibreret i går) | URS, FAT/SAT, qualification, handover, daily operation | **Samlet DOCX, EN, 0 tabeller**, 4 sider: brev 1-2 (side 2 slutter brevet naturligt efter udvidet 90-dagesafsnit), CV 3-4 bag hårdt sideskift, sidste side fyldt 0,77. QA: humanisering 100/100 med kun H10-noten (10 overskrifter), ATS 57/57 (0 mangler), sprog EN, kulturfraser ordret fra JD, 0 tankestreger, ingen overskrift alene nederst, style_guard 3/3 mod #523. Bruger-svar 27.12.2026 (ask_user, valgmuligheder): fyldemaskiner og autoklaver = ja til begge, analytiske instrumenter og PAT = ja til begge, URS = ja, SOP-ejerskab = ja, tegninger/P&ID = ja dagligt, formulering/procesudvikling/trialinput og udstyrsejerskab fra plan til drift = ja til begge. Alle seks bekræftelser skrevet som generel erfaring uden arbejdsgiverbinding. Undgå næste gang: (1) "Equipment" som sætningsåbner x6 og "That" x4 gav H11-advarsler, først løst ved at variere åbnere i fagtekst og skills-labels; (2) brevet løb oprindeligt kun lidt over på side 2 og efterlod den næsten tom. Løst ved at udvide 90-dagesafsnittet med målinger og leverandørhåndtering frem for at beskære løsninger; (3) kontaktlinjens by staves Måløv med å og ø, fejlstavningen "Maloev" fangede ATS-checken. |
| #525 | Novo Nordisk — Project Manager, New Product Introduction (NPI), NPI & TDI/FPMSAT, Hillerød (EN, samlet DOCX) | Planen på tavlen (ét samlet planbillede over udvikling, device og sites) | A (placeringen: et kombinationsprodukt bliver produktionsklart uger før første batch, i gabet mellem udvikling, device-udvikling og produktionsstedet) | Planen, kadencen, beslutningerne | **Samlet DOCX, EN, 0 tabeller**, 4 sider: brev 1-2, CV 3-4 bag hårdt sideskift, sidste side fyldt 0,82. QA: humanisering 100/100 med kun H10-noten (11 overskrifter), ATS 57/57 (0 mangler), sprog EN, 0 tankestreger, style_guard 3/3 mod #524. Bruger-svar 27.12.2026: kombinationsprodukter/device kun tilstødende (udstyr til lægemidler), tech transfer kun overdragelse ved commissioning (formel tech transfer IKKE bekræftet og siges åbent i brev og CV), validering ud over IQ/OQ/PQ ja, drift i færdigvareproduktion ja, indflydelse uden fagdybde ledet i praksis ja, agile ritualer i praksis ja. Bekræftelser skrevet som generel erfaring uden arbejdsgiverbinding. Undgå næste gang: (1) fire ATS-fraser manglede i første byg (New Product Introduction, manufacturing readiness, project risks, manufacturing network), fordi omskrevne former ikke tæller, så JD-fraser skrives i opslagets form fra start; (2) brevet løb igen kun lidt over på side 2 og efterlod den tynd, løst ved at udvide 90-dagesafsnittet med tre konkrete artefakter (pipeline map, decision log, readiness sheet) frem for at beskære løsninger; (3) Novo-blokoverskriften landede nederst på CV-side 1 med bullets på side 2 i renderingen, keep_with_next på første bullet retter det i Word, men kontrollér stadig paginering efter sidste byg. |
| #526 | Novo Nordisk — Project Manager - Operations, Drug Product Manufacturing Excellence, Lyngby (req 349798, EN, samlet DOCX) | På gulvet klokken 06.30 (morgen tavlemødet ved shop floor board før beslutningerne hårdner) | C (stedet: 06.30 ved tavlen med gårsdagens tab) | Diagnose, gennemførelse, forankring | **Samlet DOCX, EN, 0 tabeller**, 4 sider: brev 1-2, CV 3-4 bag hårdt sideskift, sidste side fyldt 0,69. QA: humanisering 100/100 med kun H10-noten (10 overskrifter), ATS 54/54 (0 mangler), sprog EN, 0 tankestreger, style_guard 3/3 mod #525. Målrettet sideløbende med Senior-ansøgningen #495 (PR #665) tilpasset PM-niveauet. Bruger-svar 27.12.2026: parallel målretning ja, ramp-up drevet til målperformance ja, transformationsopgaver ledet som hovedansvarlig ja, automotive nej (udelades). Ramp-up/transformationspunkter skrevet som generel erfaring uden arbejdsgiverbinding. Master's håndteres efter beslutning 25.12.2026 (nævnes ikke i brevet, to EQF6 i CV'et), Lean/Six Sigma som praktisk anvendt uden certificering, og bevidst fraværende ord (master's degree, Lean certification, Six Sigma Black Belt, automotive) er ikke i ordlisten. Undgå næste gang: (1) brevet spildte kun 7 linjer over på side 2, løst ved at udvide 90-dagesafsnittet med baseline sheet, roadmap board og readiness list frem for at beskære; (2) ATS-checkens separator klarer ikke mellemrum omkring bindestreg i frasen 'Project Manager - Operations', så adresseblokkens titel er skrevet stramt som 'Project Manager-Operations'; (3) ved parallelle søsteropslag i samme enhed skal niveauforskellen (PM vs Senior, lønbånd) styre længde og tone, så dokumenterne ikke læses som dubletter. |
| #527 | Novo Nordisk — Project Manager, Facility & Technical Projects, NPI & PE (DMN), Hillerød (req 349826, EN, samlet DOCX) | Produktionen kører videre (byggearbejde i levende anlæg med minimal forstyrrelse) | K (modstriden: produktionen skal køre, mens bygningen ændrer sig omkring den) | Initiering, udførelse, overdragelse (JD-kæden + første 90 dage) | **Samlet DOCX, EN, 0 tabeller**, 3 sider: brev side 1 med underskrift nederst, CV side 2-3 bag hårdt sideskift, sidste side fyldt 0,70. QA: humanisering 100/100 med kun H10-noten (9 overskrifter), ATS 56/56 (0 mangler), sprog EN, 0 tankestreger, style_guard 3/3 mod #526. Bruger-svar 27.12.2026: renovering/ombygning som samlet tovholder ja (udvider Boligkontoret-grænsen fra samme dag til generel erfaring), arbejde i levende produktion med nedlukningsvinduer ja, produktionsområder klargjort til nyt udstyr ja. Alle tre skrevet som generel erfaring uden arbejdsgiverbinding. Undgå næste gang: (1) underskriften spildte alene over på side 2, løst ved at stramme to overflødige linjer i 90-dagesafsnittet så brevet lukker på side 1 (3-siders dokument bevidst valgt frem for tynd side 2); (2) ATS-fraser kræver sammenhængende former: 'ventilation systems' dækkes ikke af 'ventilation and cooling systems', og bachelor's degree/proactive/solution-oriented måtte ind som naturlige sætninger i profil, prioriteter og skills; (3) python-docx manglede i miljøet efter nulstilling, geninstalleret med pip --break-system-packages før byg. |
| #528 | Novo Nordisk — Change Manager, Quality Systems (Vault Quality), Ballerup (req 350347, EN, samlet DOCX) | Tirsdagen efter go-live (adoptionen viser sig tre måneder senere på en almindelig tirsdag) | AB (tiden efter: ændringen adopteres ikke ved go-live, men i hverdagen bagefter) | Påvirkning, forberedelse, forankring (impact per rolle, træning/job aids, adoption/hypercare) | **Samlet DOCX, EN, 0 tabeller**, 3 sider: brev side 1 med underskrift nederst, CV side 2-3 bag hårdt sideskift, sidste side fyldt 0,78. QA: humanisering 100/100 med kun H10-noten (9 overskrifter), ATS 51/51 (0 mangler), sprog EN, 0 tankestreger, style_guard 3/3 mod #527. Bruger-svar 27.12.2026: Veeva Vault kun tilstødende QMS-systemer (ingen hands-on), customer complaint handling kun tilstødende kvalitet/CAPA (intet direkte ejerskab), konsekvensvurderinger og adoption-måling ja til begge, træningsmateriale og gennemført træning ja til begge, 5+ års forandringserfaring ja. Grænserne siges åbent i brev og CV; bekræftelser som generel erfaring uden arbejdsgiverbinding. Undgå næste gang: (1) H11-kæden flytter sig med synonymerne: 'Change'-åbnere x8 blev til 'Impact'-åbnere x4, først løst da fjerde åbning blev omskrevet til 'Roles are assessed individually'; (2) ATS-fraser kræver sammenhængende former: 'digital changes' dækkes ikke af 'digital and process changes', og 'stakeholder management'/'people-side implementation' måtte ind ordret i skills; (3) negativt formulerede grænsesætninger om Veeva/complaints bærer nøgleordene ærligt uden at påstå erfaring. |
| #529 | Novo Nordisk — Procesansvarlig for damp, kondensat og utility-anlæg, Thermal Operations (Energy Solutions/API Business Support), Kalundborg (req 350791, DA, samlet DOCX) | Tilstanden før nedbruddet | E (fejlen afgøres uger før alarmen: tilstandsvurdering, vedligeholdelsesvindue og standard i hverdagen) | Drift, tilstand, levetid | **Samlet DOCX, DA, 0 tabeller**, 2 sider: motiveret CV side 1 (CV alene uden foto jf. opslaget, motivationslinjerne i indledningen) og CV side 2 bag hårdt sideskift, sidste side fyldt 0,98. QA: humanisering 100/100 med kun H10-noten (8 overskrifter), ATS 50/50 (0 mangler), sprog DA, 0 tankestreger, style_guard 3/3 mod #528. Bruger-svar 27.12.2026: praktisk driftserfaring med damp- og kondensatanlæg ja, SRO/PLC både betjent og tilpasset ja, tilstandsvurderinger/levetidsanalyser brugt til prioritering ja. Grænser åbent i dokumentet: intet kedelpassercertifikat (erhverves efter ansættelse, hvis krævet), ingen kraftværksansættelse og ingen dampturbiner påstået; bekræftelser som generel erfaring uden arbejdsgiverbinding. Undgå næste gang: (1) sproggaten fanger 'and' i uddannelses- og stillingsnavne på engelsk ('Technology Management and...', 'Maintenance and Operations Manager') — omskriv til 'og' i DA-dokumenter; (2) ATS-frasen 'overblik' kræver ubestemt form, 'Overblikket' tæller ikke; (3) 8 ATS-fraser manglede ved første byg (utility-anlæg, forsyningsanlæg, robusthed m.fl.) og blev indsat som naturlige sætninger om organisation og langsigtet robusthed. |
| #530 | Novo Nordisk — Associate Director, QA, Device Manufacturing & New Product Introduction (DMN), Hillerød (req 349902, EN, samlet DOCX) | Holdet formes før opgaven (holdet formes før opgaven kommer: retning, prioriteter og sammenhold i et nyoprettet team) | F (konsekvensen: standarden sættes i teamets første uger og læses senere af partneren, frigiveren og inspektøren) | Mennesker, standard, risiko (people/goals/cohesion, quality standard set early, risk/readiness/trust, first 90 days) | **Samlet DOCX, EN, 0 tabeller**, 3 sider: brev side 1 med underskrift nederst, CV side 2-3 bag hårdt sideskift, sidste side fyldt 0,66. QA: humanisering 100/100 med kun H10-noten (9 overskrifter), ATS 44/44 (0 mangler), sprog EN, 0 tankestreger, style_guard 3/3 mod #529. Bruger-svar 27.12.2026: device/combination kun tilstødende, kvalitet ejet via projekt/commissioning uden formel QA-funktion, team bygget fra bunden ja, gradniveau nævnes ikke jf. stående regel (ingen ækvivalenspåstand modsat opslagets "master's degree or equivalent"). Grænser åbent i brev og CV; bekræftelser som generel erfaring uden arbejdsgiverbinding. Undgå næste gang: (1) underskriften spildte to gange — først brevet over sideranden, derefter navnelinjen alene — løst ved at stramme syv sætninger, så brevet lukker på side 1 og dokumentet faldt til 3 sider; (2) H11-kæden 'Quality' x4 opstod, da ATS-frasen 'quality assurance' blev sat som sætningsåbner, løst ved at flytte frasen midt i sætningen ("Early quality assurance involvement..."); (3) ARJ-linjen i det genbrugte CV arvede dobbelt-escapet \\u00b7 fra Vault Quality-scriptet og gengav bogstaveligt i docx — rettet før levering, så separatoren er et enkelt tegn; kontrollér altid docx-teksten for literal 'u00b7'. |
| #531 | Novo Nordisk — Senior Facility Operations Technician, Kalundborg (req 348484, DA, samlet DOCX) | Hverdagen der ikke må stoppe (bygninger der fungerer, er sikre og lever op til kravene, så kollegerne kan koncentrere sig om deres arbejde) | G (spørgsmålet: hvornår er en bygning sikker nok til, at ingen tænker på den) | Bygning, aftale, bruger (bygningsansvar/drift/stand, sikkerhed/krav/aftaler, bruger/kolleger/standarder) | **Samlet DOCX, DA, 0 tabeller**, 3 sider: brev side 1 med underskrift, CV side 2-3 bag hårdt sideskift, sidste side fyldt 0,65. QA: humanisering 100/100 med kun H10-noten (8 overskrifter), ATS 45/45 (0 mangler), sprog DA med 0 engelske ord (Safety First tæller ikke som engelsk i gaten), style_guard 3/3 mod #530. Bruger-svar 27.12.2026: praktisk arbejde med brand/sikring/adgangskontrol ja (generelt niveau), direkte bygningsansvar-lignende drift ja, Dalux FM daglig drift ja, serviceaftaler fulgt op og indgået inden for budget ja — alle som generel erfaring uden arbejdsgiverbinding. Grænser åbent i brevet: videoovervågning og DBI-modpartsrolle påstås ikke. Undgå næste gang: (1) ATS-fraser i ubestemt form var krævet (bygningsansvarlig, selvstændigt, oplære kolleger, digitalisere) — ni fraser manglede ved første byg og blev indsat i profil/fokus; (2) seg-patches skal bruge 9 tegns indrykning i para-segmenter og 11 i bullet-segmenter, ellers fejler assert; (3) sidste side krævede tre tilbygninger i kompetenceafsnittet for at nå 0,65 — planlæg CV-længden fra start i stedet for at fylde bagefter; (4) lokal branch var nulstillet til base-committen med merged filer som untracked — rettet med reset --hard til origin/main (a25d1e0) før commit, så PR-diffet blev rent. |
| #532 | Novo Nordisk — Technical Lead, API Capital Projects (FEED), Bagsværd (req 349550, EN, samlet DOCX) | Grundlaget før beslutningen (krav, konceptvalg og basis of design før stål bestilles) | D (tallet: 37 samtidige CAPEX-projekter, DKK 2-10 mio. hver, i én plan) | Krav, koncept, risiko (requirements defined early, concepts compared on evidence, risk/evidence/handover) | **Samlet DOCX, EN, 0 tabeller**, 3 sider: brev side 1 med underskrift, CV side 2-3 bag hårdt sideskift, sidste side fyldt 0,65. QA: humanisering 100/100 med kun H10-noten (8 overskrifter), ATS 42/42 (0 mangler), sprog EN, 0 tankestreger, style_guard 3/3 mod #531. Bruger-svar 27.12.2026: tidlige designfaser (URS/krav, ingen formel FEED-titel) indgår, API kun generel GMP-proces (ingen drug-substance-påstand), vurdering af eksisterende udstyr/genbrug i drift og projekter ja, projektstyring som beslutningsgrundlag uden formel G2-påstand. Grænser åbent i brev og CV; gradniveau nævnes ikke jf. stående regel. Undgå næste gang: (1) ATS-fraserne front-end engineering design, project charter, feasibility og NNE manglede ved første byg og blev indsat ordneutralt i brevet; (2) seg-patches fejler tavst ved forkert indrykning (para 9, bullet 11 tegn) og ved sætninger delt på tværs af segmenter — verificér altid med grep før assert; (3) sidste side krævede fire små tilbygninger (0,60→0,65) — ramasæt CV-længden ved første byg; (4) opslagets frist var samme dag (27.12.), så brief/dækning blev leveret komprimeret før ask_user. |
| #533 | Novo Nordisk — Project Director, Front-End Engineering Design, API Capital Projects, Bagsværd (req 349549, EN, samlet DOCX) | Beslutningen før stålet (investeringsbeslutningen før stål bestilles) | M (tabet: den dyre måned tabes, når kapacitet/utilities/shutdown blev antaget i stedet for verificeret) | Behov, muligheder, beslutning (need defined with the business, options tested before chosen, evidence/baseline/handover) | **Samlet DOCX, EN, 0 tabeller**, 3 sider: brev side 1 med underskrift, CV side 2-3 bag hårdt sideskift, sidste side fyldt 0,65. QA: humanisering 100/100 med kun H10-noten (8 overskrifter), ATS 45/45 (0 mangler), sprog EN, 0 tankestreger, style_guard 3/3 mod #532. Bruger-svar 27.12.2026: investeringsgrundlag præsenteret for ledelse ja, ejer-/klientsiden generelt ja (ingen titel/projektnavne), både greenfield og driftssteder ja, 20+ år samlet uden påstand om 15 år i formel FEED. Opslaget stiller intet gradkrav. Grænser åbent i brev og CV: API/drug-substance og formel FEED/Gate-organisation påstås ikke; tech transfer kun overdragelse ved commissioning. Undgå næste gang: (1) ATS-frasen 'asset owner' krævede ordret sætningsform ("Representing the asset owner supports...") — 'owner-side' tæller ikke; (2) to samme-dags-frist-opslag (Technical Lead + Project Director) kan dele CV-grundlag, men brev, profil og prioriteter skal omskrives til niveauet — genbrug kun Experience/Education-blokkene; (3) seg-patches skal verificeres med grep før assert, ellers spildes cyklusser på tavse fejlforsøg. |
| #534 | Novo Nordisk — Advanced Mechanical Engineering Professional, Kalundborg (req 347366, EN, motiveret CV uden brev) | Linjen der skal køre i morgen (operatøren ved den stoppede linje har brug for en kollega, ikke en rapport) | T (læserens situation: operatøren ved siden af den stoppede linje) | Hænder, data, forbedring (hands-on support/troubleshooting, data/root cause/CAPA, improvements/suppliers/ramp-up) | **Motiveret CV alene uden foto jf. opslaget, EN, 0 tabeller**, 3 sider: motivationsindledning side 1 (Why this role + tre fagsektioner), CV side 2-3 bag hårdt sideskift, sidste side fyldt 0,65. QA: humanisering 100/100 med kun H10-noten (9 overskrifter), ATS 37/37 (0 mangler), sprog EN, style_guard 3/3 mod #533. Bruger-svar 27.12.2026: kun tilstødende udstyr (fyldemaskiner/autoklaver, ingen blister-påstand), CAPA-actions defineret/implementeret/verificeret ja (intet formelt QA-ejerskab), OEE/downtime-data til prioritering ja, leverandørinput til testing/kvalificering/ramp-up ja — alt som generel erfaring uden arbejdsgiverbinding. Uddannelseskravet opfyldes ad begge opslagets veje (bachelor med mechanical engineering + maskinmester). Undgå næste gang: (1) kontaktblok må kun stå én gang i motiverede CV'er — dobbelt name_block udløser H5; (2) seks 'Mechanical'-sætningsåbnere (H11) og en duplikeret blister-grænsesætning (H5) opstod ved genbrug af tekst på tværs af intro og CV — omskriv åbnere og varér grænsesætningen; (3) ATS-fraser kræver sammenhængende former: 'downtime data', 'reject data', 'impact assessments', 'corrective actions', 'mechanical drawings' og titel-frasen som sætningsstart midt i teksten; (4) sidste side krævede seks små tilbygninger fra 0,26 til 0,65 — tilsæt profil/fokus fra start i motiverede CV'er. |
| #535 | Enity — Head of Engineering, Køge (genansøgning efter #437 fra 26.11.2026, EN, samlet DOCX) | Arkitekturen før funktionerne (arkitekturbeslutningen der stadig virker, når teamet er dobbelt og målerne tredoblet) | B (negationen: stor platformsledelse er ikke den længste featureliste) | Platform, mennesker, retning (platform/architecture, people/engineering practice, direction/customer outcomes + 6-12 mdr.) | **Samlet DOCX, EN, 0 tabeller**, 3 sider: brev side 1 med underskrift, CV side 2-3 bag hårdt sideskift, sidste side fyldt 0,65. QA: humanisering 100/100 med kun H10-noten (8 overskrifter), ATS 37/37 (0 mangler), sprog EN, style_guard 3/3 mod #534. Bruger-svar 27.12.2026: daglige PR-reviews ja, CI/CD i praksis ja, produktionssatte løsninger i drift ja; master-bekræftelserne 26.11.2026 (AI-native position, både softwareprodukter og AI-værktøjer, udvikler-ledelsesopgaver generelt, Køge-hybrid) genbrugt. Grænser åbent i brev og CV: ikke klassisk software-engineer; TypeScript/Node/PostgreSQL/AWS som comparable technologies, ikke beherskelse. Undgå næste gang: (1) ATS-fraser krævede sammenhængende former (SaaS platforms, distributed systems, backend architecture, databases, engineering teams, telemetry, energy management) — indsat i comparable-sætninger uden at påstå stack-beherskelse; (2) H6-kæden 'An AI department' x3 opstod ved genbrug af samme indledning i brev, profil og people-afsnit — varér åbningerne; (3) genansøgninger skal have ny stil 3/3 mod seneste dokument, ikke genbruge #437's BM-form eller Direction/organisation/outcomes-struktur. |
| #536 | TEKNIQ — Ledelses- og direktionsunderstøttelse (generisk titel fra uddrag uden titel/frist/lokation, DA, samlet DOCX) | Sagen før mødet (sagen afgøres, før den når bordet) | E (tidsforskydningen: direktionsbeslutningen bliver til i ugerne før mødet, ikke i mødelokalet) | Før, under, efter (før mødet: sagen gøres klar til at beslutte · under mødet: valgene gøres tydelige · efter mødet: beslutningen følges til dørs) | **Samlet DOCX, DA, 0 tabeller**, 3 sider: brev side 1 med underskrift, CV side 2-3 bag hårdt sideskift, sidste side fyldt 0,66. QA: humanisering 100/100 med kun H10-noten (8 overskrifter), ATS 25/25 (0 mangler), sprog DA med 0 engelske ord, style_guard 3/3 mod #535. Bruger-svar 27.12.2026: ejet dagsorden- og opfølgningsarbejde ja, det relevante eksempel = investerings-/porteføljebeslutninger generelt (scope/økonomi/tidsplan/antagelser/risici samlet tværfagligt), uddannelser kun i CV'et uden niveau-påstand (standing regel), generisk direktionssupport-overskrift uden opfundet titel/frist/lokation. Kultur 7/7 fra TEKNIQs eget sprog (drivkraften bag væksten, ingen over medlemmerne, ny standard for medlemsservice, ligefremme/effektive, tværs af teams/fagligheder/perspektiver, faglig sparring/mentorordninger, vi tror på de faglige uddannelser). Undgå næste gang: (1) ATS-ordet 'portefølje' krævede selvstændigt ord — 'opgaveportefølje' og 'porteføljebeslutninger' talte ikke, så 'direktionens samlede portefølje af eksterne møder, rejser og øvrige opgaver' blev løsningen; (2) lokal HEAD stod ved sessionstart på base-committen acbe042 med arbejdsfeltet som ændringer mod main — rettet med fetch + diff-verifikation + reset --hard origin/main (1dcdafe) FØR appends, så PR-diffet blev rent; (3) python-docx manglede igen ved sessionstart — pip install før første byg. |
| #537 | HOFOR — Seniorprojektleder regn- og spildevand, Vand Projektudvikling København (DA, motiveret CV alene uden foto jf. opslaget, frist 17.01.2027) | Regnen over byen (beslutningen om vandet tages længe før regnen falder) | A (placeringen: skybrudsprojektet afgøres i de indledende faser, ikke den dag regnen falder) | De tidlige faser, interessenterne, beslutningerne (tidlige faser: beslutninger før anlæg · interessenter: myndigheder, kommuner og fag · beslutninger: økonomi, risiko og udbud) | **Motiveret CV alene, DA, 0 tabeller**, 3 sider: motivationsindledning side 1 (Hvorfor denne stilling + tre fagsektioner), CV side 2-3 bag hårdt sideskift (Profil/Fokusområder/Erfaring/Uddannelse/Kompetencer, én kontaktblok), sidste side fyldt 0,65. QA: humanisering 100/100 med kun H10-noten (9 overskrifter), ATS 31/31 (0 mangler), sprog DA med 0 engelske ord, style_guard 3/3 mod #536. Bruger-svar 27.12.2026: uddannelser kun i CV'et uden niveau-påstand (standing regel), ærlig total (20+ år samlet, 4,5 år Biofos-forsyning, ikke 10+ år udelukkende i forsyning), tidlige faser direkte uden FEED-/Gate-titel, EU-udbudsgrænsen åbent i indledningen. Grundlag genbrugt fra profil.md (direkte regn-/spildevands-/skybrudsprojekter generelt, VVM/miljøtilladelser, politiske beslutningsprocesser, rådgiverstyring ABR 18, styregruppeformandskab) + dokumenteret Biofos/Lynetten 2017-2022. Undgå næste gang: (1) ATS krævede selvstændige ordformer — 'regn- og spildevandsprojekter' som sammenhængende frasem, 'klimatilpasning', 'skybrudsprojekter', 'en spildevandsplan' og 'forsyningssikkerhed' stod ikke i sammensatte ord; (2) motiveret CV fra Damp-donoren startede tyndt (kun Erfaring/Uddannelse i CV'et) — indsæt Profil/Fokusområder/Kompetencer fra start for at ramme 3 sider 0,65; (3) lokal HEAD igen på acbe042 ved sessionstart — fetch + diff-verifikation + reset --hard origin/main før appends, commit cherry-picket over på origin/sessionsbranch før push (samme mønster som #536); (4) python-docx manglede igen ved sessionstart. |
| #538 | COWI — Specialist/projektleder, vand og klimatilpasning, req. 61323 (DA, motiveret CV alene uden foto jf. sædvanlig stil efter brugerønske; opslaget siger blot CV, motivation til samtalen, frist 31.03.2027) | Hele vandkredsløbet (hele vandkredsløbet som arbejdsfelt fra afvanding til rensning) | I (teserne: tre spor — vandfaglighed fra døgnbemanding, projektledelse fra til aflevering, tværfagligt samarbejde på tværs af fag og kontorer) | Fagligheden, projektledelsen, fællesskabet (fagligheden: hele vandkredsløbet · projektledelsen: overblik, rammer og fremdrift · fællesskabet: sparring i hele landet) | **Motiveret CV alene, DA, 0 tabeller**, 3 sider: motivationsindledning side 1 (Hvorfor COWI, og hvorfor vand + tre fagsektioner), CV side 2-3 bag hårdt sideskift (Profil/Fokusområder/Erfaring/Uddannelse/Kompetencer, én kontaktblok), sidste side fyldt 0,65. QA: humanisering 100/100 med kun H10-noten (9 overskrifter), ATS 32/32 (0 mangler), sprog DA med 0 engelske ord, style_guard 3/3 mod #537. Bruger-svar 28.12.2026: projektleder primært med specialistgrund, "Alle områder og kompetencer" (grundvand/blå-grønne/skybrudstunneller/bygværker-bassiner-pumpestationer på generelt niveau uden arbejdsgiverbinding), kontor efter aftale (ingen basispåstand), sædvanlig motiveret-CV-stil. Stående grænser fastholdt: konkrete renseprocesopgaver fra masteren påstås ikke enkeltvis; FIDIC ingen erfaring. Tidligere COWI-domainsager (#475 m.fl., energiteknik EN) genbruges ikke. Undgå næste gang: (1) H2 ramte en-dash i overskriften 'Hvorfor COWI – og hvorfor vand' (94/100) — brug komma i stedet for tankestreg i overskrifter; (2) HOFOR-donorens core.title-replace fejlede tavst, fordi filen indeholdt \\u00e6-escape i titellinjen — brug regex-substitution på core.title-linjen og verificér; (3) stavekontrol på indledningen: 'Uansett' (norsk form) rettet til 'Uanset' efter visuel læsning — gates fanger det ikke; (4) lokal HEAD igen på acbe042 ved sessionstart — fetch + reset --hard origin/main før appends, commit cherry-picket over på origin/sessionsbranch før push (mønster #536/#537); (5) python-docx manglede igen ved sessionstart. |
| #539 | Artelia — Projektleder til klimatilpasning og spildevand, Afløb & Klima København (DA, brev+CV, ansøg snarest muligt, kontakt Lene Bisballe) | Hele vejen til aflevering (projekterne drives hele vejen fra tidlige analyser til aflevering) | F (konsekvensen: et afløbssystem bliver først synligt den dag, vandet ikke kan komme væk) | Analyse, projektering, aflevering (analysen: de tidlige valg · projekteringen: faglig involvering med drift i tankerne · afleveringen: fremdrift på tværs af fag og geografi) | **Samlet DOCX, DA, 0 tabeller**, 3 sider: brev side 1 med underskrift, CV side 2-3 bag hårdt sideskift, sidste side fyldt 0,65. QA: humanisering 100/100 med kun H10-noten (8 overskrifter), ATS 27/27 (0 mangler), sprog DA med 0 engelske ord, style_guard 3/3 mod #538. Bruger-svar 28.12.2026: alle områder direkte generelt inkl. LAR-løsninger, styret opgaver til eksterne/offshore enheder generelt (tildeling, deadlines, kvalitetstjek; ingen Filippinerne-påstand), kontor efter aftale (ingen basispåstand), brev+CV-standard. Tidligere Artelia-domænesager (energi/konstruktion) genbruges ikke. Undgå næste gang: (1) H1-klischeen 'er ikke kun' blokerede ved første byg (75/100) — sætningen 'Projekteringen begynder ved tegnebordet, men den stopper ikke der' løste det; led efter 'er ikke kun' som substring også i sammensatte ord; (2) ATS-ordet 'outsourcing-enhed' krævede bestemt form 'med outsourcing-enheden i Filippinerne' som frasem — definer ordlisten efter den konkrete sætningsform; (3) core.title-replace på donorscriptet skal verificeres (regex-mønsteret fra #538 virker); (4) lokal HEAD igen på acbe042 ved sessionstart — fetch + reset --hard origin/main før appends, commit cherry-picket over på origin/sessionsbranch før push; (5) python-docx manglede igen ved sessionstart. |
| #540 | HOFOR — Projektchef til ledelse af regn- og spildevandsportefølje, Vand Projektudvikling Omegn (DA, motiveret CV alene uden foto jf. opslaget, frist 17.01.2027) | Resultater gennem andre (projektchefens resultater skabes gennem projektlederne) | G (spørgsmålet: hvem holder porteføljen samlet, når projekterne trækker i hver sin retning?) | Retning, ressourcer, mennesker (retning: porteføljen som helhed · ressourcer: projektlederne og linjeledelsen · mennesker: styregrupper, kultur og arbejdsmiljø) | **Motiveret CV alene, DA, 0 tabeller**, 3 sider: motivationsindledning side 1 (Ledelse af porteføljen + tre fagsektioner), CV side 2-3 bag hårdt sideskift (Profil/Fokusområder/Erfaring/Uddannelse/Kompetencer, én kontaktblok), sidste side fyldt 0,66. QA: humanisering 100/100 med kun H10-noten (9 overskrifter), ATS 36/36 (0 mangler), sprog DA med 0 engelske ord, style_guard 3/3 mod #539. Adskilt fra HOFOR seniorprojektleder (#537) på alle akser: portefølle- og menneskerledelse frem for projekteksekvering. Bruger-svar 28.12.2026: 10+ års forsyningsprojekter bredt regnet (sammensætningen synlig i teksten), ledelse/udvikling af projektledere direkte generelt, porteføljestyring direkte generelt, trivselsinitiativer direkte generelt ved siden af dokumenteret APV. Uddannelser kun i CV'et (standing-håndtering fra #537). Undgå næste gang: (1) H6/H11-kæder ved genbrug af samme kernefraser på tværs af intro/profil/kompetencer ('Trivsels- og kulturinitiativer' x3, 'Kontraktstyring efter AB' x3, 'Ledelse' x4) — varér sætningsåbningerne fra første byg, især når tre sektioner bærer samme indhold; (2) ATS-frasen 'ledelse gennem andre' krævede sammenhængende indsættelse midt i sætningen efter omåbningerne — tjek fraser efter humaniser-retten; (3) stavekontrol: 'portefølleledelsen' rettet til 'porteføljeledelsen' efter visuel læsning; (4) ATS-ordet 'fysisk arbejdsmiljø' krævede selvstændig form (ikke 'det fysiske ... arbejdsmiljø'); (5) lokal HEAD igen på acbe042 ved sessionstart — fetch + reset --hard origin/main før appends, commit cherry-picket over på origin/sessionsbranch før push; (6) python-docx manglede igen ved sessionstart. |
| #541 | Hvidovre Kommune — Erfaren projektleder til energi- og klimaprojekter ved ejendomsområdet, Drift og Vedligehold (DA, brev+CV, frist 26.01.2027) | Energi og vedligehold i ét greb (samme krone til energibesparelse og vedligehold) | D (tallet: 18-25 mio. kr. om året åbner brevet) | Klimaplanen, synergierne, opfølgningen (klimaplanen: prioritering i lange planer · synergierne: energi og vedligehold i samme projekt · opfølgningen: fra udbud til dokumenteret effekt) | **Brev+CV på dansk, 0 tabeller**, 3 sider: brev side 1 (talåbning + tre fagsektioner, lukker på side 1), CV side 2-3 efter sideskift (Profil/Fokusområder/Erfaring/Uddannelse/Kompetencer), sidste side fyldt 0,63. QA: humanisering 100/100 med kun H10-noten (8 overskrifter), ATS 37/37 (0 mangler), sprog DA med 0 engelske ord, style_guard 3/3 mod #540. Bruger-svar 28.12.2026: erfaring i alle energiområder direkte generelt (EMS/Ento-typen, energimærker, energirenoveringer, bygningsdrift), politisk/kommunal direkte generelt (Biofos kommunejet), udbud/projektering/byggeledelse direkte generelt med EU-udbud åbent og fagtilsynsgrænsen stående. Maskinmester nævnes i opslaget som relevant baggrund. Undgå næste gang: (1) H5-duplikat på kontaktsætningen 'Base i Måløv, Hvidovre som arbejdsområde' i både Profil og Kompetencer — slås sammen i én sætning med komma fra første byg; (2) H6 'Fire og et' x3 på tværs af brev/profil/kompetencer — varér Biofos-åbningen (4,5 års døgnbemanding / Driftsgrundlaget er...); (3) seg9-patch på enkeltlinje-segment i Kompetencer gav syntaksfejl (tabt åbningsquote) — verificér med ast.parse før build; (4) lokal HEAD igen på acbe042 ved sessionstart — fetch + reset --hard origin/main før appends, cherry-pick over på origin/sessionsbranch før push; (5) python-docx manglede igen ved sessionstart. |
| #542 | VEKS — Projektleder til transmissionsprojekt (overskudsvarme fra Kalundborg østover mod hovedstaden), Plan & Kontrakt, Glostrup (DA, brev+CV uden alder/foto, løbende ansøgninger, proces afsluttes i januar) | Varme på tværs af Sjælland (varmen vestpå, beslutningen og værdien østpå) | A (placen/misplaceringen: fjernvarmeledningen bliver ikke til i Kalundborg, afgørelsen formes i idéfasen) | Idéfasen, beslutningsgrundlaget, interessenterne (idéfasen: afklaring før anlæg · beslutningsgrundlaget: ledelse og bestyrelse · interessenterne: mange bordender, én retning) | **Brev+CV på dansk, 0 tabeller, ingen alder/foto**, 3 sider: brev side 1 (placåbning + tre fagsektioner, lukker på side 1), CV side 2-3 efter sideskift (Profil/Fokusområder/Erfaring/Uddannelse/Kompetencer), sidste side fyldt 0,66. QA: humanisering 100/100 med kun H10-noten (8 overskrifter) allerede i run 1, ATS 34/34 efter patch (0 mangler), sprog DA med 0 engelske ord, style_guard 3/3 mod #541. Bruger-svar 28.12.2026: termisk erfaring direkte generelt (kedler, damp, fjernvarme; varmeregulering som reguleret forsyningsvirkelighed, ingen kraftværksansættelse), bestyrelsesniveau direkte generelt uden sekretariatstitel, skala ærlig metode (ingen milliardprojekt-påstand), dansk brev+CV. Web-kontekst fra VEKS' projektside brugt sparsomt (konsortium, >200 MW, ejerkommunegodkendelse som ramme). Undgå næste gang: (1) ATS-ordet 'overskudsvarme' krævede ubestemt form — 'overskudsvarmen' (bestemt) ramte ikke ordgrænsen; sæt nøgleord i ubestemt form i åbningssætningen fra første byg; (2) H5-gentagelsen af kontaktsætningen undgås ved at slå anden forekomst sammen med komma i stedet for punktum; (3) lokal HEAD igen på acbe042 ved sessionstart — fetch + reset --hard origin/main før appends, cherry-pick over på origin/sessionsbranch før push; (4) python-docx manglede igen ved sessionstart. |
| #543 | Bravida (via Moment Professionals) — Projektleder til el-infrastruktur, El-Infrastruktur Øst, Brøndby (DA, brev+CV, job nr. 205273, fristfelt 16.01.2027) | Fra opstart til sidste regning (ejerskab fra overtagelsen til sidste regning er betalt) | H (dagsforløbet: morgenen begynder ved tavlen på pladsen) | Overtagelsen, pladsen, afleveringen (overtagelsen: vundet projekt, samlet ansvar · pladsen: formænd, montører og produktion · afleveringen: kontrakten holdt til sidste regning) | **Brev+CV på dansk, 0 tabeller**, 3 sider: brev side 1 (dagsforløbsåbning + tre fagsektioner, lukker på side 1), CV side 2-3 efter sideskift (Profil/Fokusområder/Erfaring/Uddannelse/Kompetencer), sidste side fyldt 0,63. QA: humanisering 100/100 med kun H10-noten (8 overskrifter) allerede i run 1, ATS 35/35 efter patch (0 mangler), sprog DA med 0 engelske ord, style_guard 3/3 mod #542. Bruger-svar 28.12.2026: ledelse af egne elektrikere/montører på pladsen direkte generelt (formænd som daglig pladsledelse/samarbejde, ingen formandstitel påstået), højspænding generelt med grænser (delprojektering af tracéer, generelle MV/HV-områder, ingen navngivne stationer/niveauer), dansk brev+CV. Maskinmester-sporet i opslaget; elautoriseret maskinmester, aldrig elinstallatør. Nordhavn-projektet = UNICEF Supply-lageret (web-kontekst fra DR), brevet holder sig til opslagets egen formulering. Undgå næste gang: (1) ATS-ordet 'entrepriser' krævede ubestemt pluralis — 'entrepriserne'/singular ramte ikke; indsæt nøgleord i ubestemt form i profilen fra første byg (samme læring som VEKS 'overskudsvarme'); (2) H5-gentagelsen af kontaktsætningen undgås ved komma-sammenlægning i anden forekomst; (3) lokal HEAD igen på acbe042 ved sessionstart — fetch + reset --hard origin/main før appends, cherry-pick over på origin/sessionsbranch før push; (4) python-docx manglede igen ved sessionstart. |
| #544 | KAB — Projektleder til landskabs- og anlægsprojekter, Område for Byggeri, Enghavevej København (DA, brev+CV, frist 11.01.2027) | Fremtidens boligområder (fremtidssikring bliver konkret på terrænet) | C (stedet først: boligområdet mærker klimaet på terrænet først) | Programmering, anlæg, overdragelse (programmeringen: overblik før anlæg · anlægget: LAR, landskab og ledninger · overdragelsen: beslutninger forklaret klart) | **Brev+CV på dansk, 0 tabeller**, 3 sider: brev side 1 (stedåbning + tre fagsektioner, lukker på side 1), CV side 2-3 efter sideskift (Profil/Fokusområder/Erfaring/Uddannelse/Kompetencer), sidste side fyldt 0,62. QA: humanisering 100/100 med kun H10-noten (8 overskrifter) og ATS 35/35 begge i run 1, sprog DA med 0 engelske ord, style_guard 3/3 mod #543. Bruger-svar 28.12.2026: beboerdemokrati åbent (ingen erfaring almene boliger, profil-grænsen står, kendskabet opbygges i rollen — skrevet åbent i brev, profil og kompetencer), landskab via terræn/blå-grønne/skybrud på terræn direkte generelt ved siden af LAR, dansk brev+CV. Undgå næste gang: (1) ATS-ord i ubestemt form fra første byg ('fremtidssikring', 'ledninger under jorden' — bestemt form rammer ikke ordgrænsen); (2) H5-gentagelsen af kontaktsætningen undgås ved komma-sammenlægning i anden forekomst; (3) lokal HEAD igen på acbe042 ved sessionstart — fetch + reset --hard origin/main før appends, cherry-pick over på origin/sessionsbranch før push; (4) python-docx manglede igen ved sessionstart. |
| #545 | KAB — Seniorbyggeprojektledere til større helhedsplaner, Område for Byggeri, Enghavevej København (DA, brev+CV, frist 11.01.2027) | Retningen før delprojekterne (helheden afgøres i programmeringen, før delprojekterne låses) | E (tidsforskydningen: helhedsplanen bliver afgjort længe før det første stillads rejses) | Retningen, afhængighederne, opfølgningen (retningen: programmering og fælles grundlag · afhængighederne: delprojekter i fremdrift · opfølgningen: beslutninger i tide) | **Brev+CV på dansk, 0 tabeller**, 3 sider: brev side 1 (tidsforskydningsåbning + tre fagsektioner, lukker på side 1), CV side 2-3 efter sideskift (Profil/Fokusområder/Erfaring/Uddannelse/Kompetencer), sidste side fyldt 0,63. QA: humanisering 100/100 efter H6/H11-patch (kun H10-note), ATS 35/35 efter patch (0 mangler), sprog DA med 0 engelske ord, style_guard 3/3 mod #544. Bruger-svar 28.12.2026: samlet tovholder/projektleder på renoverings- og ombygningsprojekter direkte generelt (plan, budget, entreprenører; den jobspecifikke Boligkontoret-grænse i profil.md gjaldt kun den sag og nævnes ikke), beboerdemokrati åbent båret over fra KAB landskabs-sagen samme dag, dansk brev+CV. Søstersag til #544 (landskab/anlæg) adskilt på alle akser: E vs C, byggeri/renovering vs landskab, retning/afhængigheder vs programmering/anlæg. Undgå næste gang: (1) H6/H11-kæden 'Komplekse transformations- og forandringsopgaver ledet som hovedansvarlig' gentaget i brev/profil/kompetencer — varér hovedansvars-sætningen fra første byg (Hovedansvaret for... / Store forandringsopgaver...); (2) ATS-ordet 'byggeprojekter' krævede selvstændig form — 'bygge- og renoveringsprojekter' (bindestregsdeling) ramte ikke; (3) lokal HEAD igen på acbe042 ved sessionstart — fetch + reset --hard origin/main før appends, cherry-pick over på origin/sessionsbranch før push; (4) python-docx manglede igen ved sessionstart. |
| #546 | COWI Renewable Energy — Senior Electrical Project Manager, Lyngby (EN, brev+CV, req. 61793, frist 31.01.2027) | Feasibility to execution, one accountable lead (én ansvarlig fra feasibility til handover med klientfladen ejed) | D (tallet: 37 concurrent CAPEX projects, one plan) | Early advisory, multidisciplinary delivery, client interface (early advisory: feasibility before design locks · multidisciplinary delivery: electrical depth, broad sectors · client interface: decisions in time) | **Brev+CV på engelsk, 0 tabeller**, 3 sider: brev side 1 (talåbning + tre fagsektioner, lukker på side 1), CV side 2-3 efter sideskift (Profile/Priorities and Approach/Experience/Education and Certifications/Skills), sidste side fyldt 0,63. QA: humanisering 100/100 med kun H10-noten (8 overskrifter) i run 1, ATS 34/34 i run 1 (0 mangler), sprog EN bestået efter patch, style_guard 3/3 mod #545. Bruger-svar 28.12.2026: alle sektorområder direkte generelt (elektrisk infrastruktur, power systems, transmission/distribution, industrielle anlæg, datacentre, hydrogen, PtX, energy storage, sol) — vindmøller udeladt efter stående grænse i profil.md; engelsk brev+CV. Højspændingsgrænserne står (delprojektering, ingen navngivne stationer/niveauer/hele tracéer). Undgå næste gang: (1) engelsk sign-off skal være "Kind regards" — dansk "Med venlig hilsen" i EN-donorens brev-tekst gav sprogfejl; (2) STCW-koderne (VI/5, VI/6, VI/6-1) tælles af sprogtjekket som danske ord "vi" — i EN-dokumenter forkortes linjen til "STCW certificates, Danish Maritime Authority" uden kode-liste; (3) lokal HEAD igen på acbe042 ved sessionstart — fetch + reset --hard origin/main før appends, cherry-pick over på origin/sessionsbranch før push; (4) python-docx manglede igen ved sessionstart. |
| #547 | Novo Nordisk — Implementation Lead, novoFMS, Monitoring & Control Solutions, Taastrup (DA brev+CV valgt af brugeren på trods af engelsk opslag, frist 10.01.2027) | Én standard, anlæg for anlæg (global standard rulles ud anlæg for anlæg) | I (teserne: rulleplan, tillid på stedet og overdragelse afgør udrulningen) | Rulleplan, indførelse, overdragelse (rulleplanen: parallelle implementeringer med overblik · indførelsen: tillid på tværs af IT, OT og anlæg · overdragelsen: værdi der kan dokumenteres) | **Brev+CV på dansk, 0 tabeller**, 3 sider: brev side 1 (teseåbning + tre fagsektioner, lukker på side 1), CV side 2-3 efter sideskift (Profil/Fokusområder/Erfaring/Uddannelse/Kompetencer), sidste side fyldt 0,62. QA: humanisering 100/100 efter H5/H6-patch (kun H10-note), ATS 36/36 i run 1 (0 mangler), sprog DA bestået med 0 engelske ord (låneord som novoFMS/RACI/SCADA passerer tjekket), style_guard 3/3 mod #546. Bruger-svar 28.12.2026: validering direkte generelt (GMP/GDP-levering, valideringsaktiviteter ud over IQ/OQ/PQ, nul kritiske afvigelser ved overdragelse; formelt QA-ejerskab påstås ikke), dansk brev+CV valgt på trods af engelsk opslag (flydende engelsk som dokumenteret kompetence i teksten). Udrulningsgrundlaget er profil-bekræftelsen om standardiserede processer på tværs af sites/lande inkl. træning, dokumentation og forandringsledelse. Undgå næste gang: (1) H5/H6-kæden 'træning, dokumentation og forandringsledelse' gentaget i brev/profil/kompetencer — varér listeformen fra første byg (oplæring/dokumentation på stedet; som faste bestanddele); (2) engelske fagtermer (rulleplan/indførelse/idriftsættelse i stedet for roadmap/onboarding/go-live) holder DA-tjekket rent uden at miste JD-match; (3) lokal HEAD igen på acbe042 ved sessionstart — fetch + reset --hard origin/main før appends, cherry-pick over på origin/sessionsbranch før push; (4) python-docx manglede igen ved sessionstart. |
| #548 | General Manager Danmark (via KAR+CO, anonym virksomhed, Vestsjælland, ca. 80 medarbejdere) (DA, brev+CV via rekrutteringssystem) | Fra produktion til forretning (springet fra produktionsledelse til samlet forretning) | G (spørgsmålet: hvem ejer sammenhængen mellem salg, planlægning, produktion og økonomi?) | Ledelse, flow, økonomi (ledelsen: retning, mål og plads til lederne · flowet: produktion, SCM og flaskehalse · økonomien: controlling, HSE og til dørs) | **Brev+CV på dansk, 0 tabeller**, 3 sider: brev side 1 (spørgsmålsåbning + tre fagsektioner, lukker på side 1), CV side 2-3 efter sideskift (Profil/Fokusområder/Erfaring/Uddannelse/Kompetencer), sidste side fyldt 0,65. QA: humanisering 100/100 med kun H10-noten (8 overskrifter) og ATS 33/33 begge i run 1, sprog DA med 0 engelske ord (S&OP/SCM/AI passerer som fagtermer), style_guard 3/3 mod #547. Bruger-svar 28.12.2026: fuldt P&L-ansvar direkte generelt (springet er størrelse, ikke ansvarstype; dokumenterede teamtal står), S&OP/SCM står som bekræftet (ingen CMO-påstand), standard tilstedeværelseshåndtering (Måløv base i CV, Vestsjælland arbejdsplads, daglig tilstedeværelse som vilkår uden pendling/flytning-påstand), dansk brev+CV. AI-projektet spejles med den eneste tilladte dokumenterede AI-effekt (+40 % produktivitet, ELOHVAC). Undgå næste gang: (1) ATS-ordet 'ai' som token krævede bindestragsformer (AI-værktøjer/AI-teknologi) i teksten — tjek ordlisten mod faktiske tokens før byg; (2) H5-gentagelsen af base-sætningen undgås ved komma-sammenlægning i anden forekomst; (3) lokal HEAD igen på acbe042 ved sessionstart — fetch + reset --hard origin/main før appends, cherry-pick over på origin/sessionsbranch før push; (4) python-docx manglede igen ved sessionstart. |
| #549 | Novafos — Teamleder til OT/SRO, IT & Automation, Birkerød (DA brev+CV, genopslag, frist 03.01.2027) | Drift under fornyelse (PLC'er og eltavler skiftes, mens driften kører) | F (konsekvensen: en styring der står af om natten mærkes i vandet før i statusmødet) | Driften, udskiftningen, holdet (driften: SRO/SCADA og eltavler i drift · udskiftningen: selv eller ude, leverandører og NIS2-ramme · holdet: otte specialister med ugentlig opfølgning) | **Brev+CV på dansk, 0 tabeller**, 3 sider: brev side 1 (konsekvensåbning + tre fagsektioner, lukker på side 1), CV side 2-3 efter sideskift (Profil/Fokusområder/Erfaring/Uddannelse/Kompetencer), sidste side fyldt 0,62. QA: humanisering 100/100 med kun H10-noten (8 overskrifter), ATS 39/39, sprog DA bestået med 0 engelske ord, style_guard 3/3 mod #548 og adskilt fra #467 (samme rolle, nov. 2026). Bruger-svar 28.12.2026: PLC alt undtagen kodeskrivning og SRO/SCADA drift/fejlfinding/opbygning/idriftsættelse ført videre generelt fra #467; OT direkte generelt med enterprise-IT som samarbejdsflade (grænsen står), NIS2/OT-synlighed som ramme uden systempåstande; Måløv til Birkerød ca. 20 km dagligt i bil ført videre; frisk dansk brev+CV til genopslaget. Kontakt Thomas Zacho, tza@novafos.dk. Undgå næste gang: (1) tidligere bekræftelser til samme rolle kan ligge i STILREGISTER/gammelt byggescript uden at stå i profil.md, så tjek begge før spørgsmål; (2) gentagne fagkæder som drift/fejlfinding/opbygning/idriftsættelse varieres i form i brev, profil og kompetencer fra første byg; (3) efter merge står lokal HEAD på sessionsbranchen, så fetch + reset --hard origin/main før appends og cherry-pick over på origin/sessionsbranch før push. |
