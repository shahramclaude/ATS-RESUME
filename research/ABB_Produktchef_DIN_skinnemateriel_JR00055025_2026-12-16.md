# ABB · Produktchef, DIN-skinnemateriel (JR00055025), Ballerup — research 16.12.2026

Dansk opslag indsat af brugeren 16.12.2026. Frist 13.01.2027. Fast base Ballerup, hybrid med
hjemmearbejde. Kontakt: afdelingschef Klaus E. Lund, +45 40 33 64 10. Opslaget siger både
"reports to Product Marketing Manager" og "refererer til Afdelingschef Klaus E. Lund" — samme
dublet som #458 (JR00052245); brevet retter sig til Klaus Lund uden at gætte på hierarkiet.

## Output
- `output/Shahram_Ajloo_ABB_Produktchef_DIN_skinnemateriel_JR00055025_v2.docx` (v1 findes fra
  en tidligere bygning uden masterdesign; røres ikke)
- `jd/ABB_Produktchef_DIN_skinnemateriel_JR00055025_{krav,kultur,words}.txt`
- `scripts/build_ABB_Produktchef_DIN_skinnemateriel_v2.py`

## Genansøgning
Fjerde ABB-dokument (#458 Maksimalafbrydere, #459 Associate PM MV, samt v1 af denne). Intet
genbruges: nyt register, ny åbning, ny struktur, ny kravfil, ny matrix.

## Kilder læst
- Opslaget (bruger, 16.12.2026) — hele teksten.
- ABB Nyhedscenter10.07.2026 "Nye EU-krav om bygningsdrift i ét samlet system"
  (new.abb.com/news/da/detail/137379): ABB Ability BuildingPro, åbne protokoller KNX, BACnet,
  Modbus, LonWorks, MQTT, edge + cloud; BR18/EPBD:290 kW gælder fra 1.1.2026 for eksisterende
  bygninger,70 kW indfasning frem mod 2030, ca. 68.000 danske erhvervsbygninger (brancheestimat
  citeret af ABB).
- Byggematerialer.dk 16.01.2026 "Dokumentér din sparede energi…": samme krav, SCU200 nævnt som
  modulopbygget enhed, der kan samle energidata på flere måder (pulsudgange, CSV, cloud).
- new.abb.com SCU200 produktside (2CCG001158R0001): central enhed i InSite-platformen,
  DIN-skinne, Modbus RTU (16), Modbus TCP (16), InSite Bus (32), REST API, Ethernet, RS485,
  webserver, alarmværdier, CSV/E-mail/FTP-eksport, IEC 61010-1 og IEC 61326-1, -25 til +55 °C.
- new.abb.com/news 03.03.2024 og 31.03.2025: InSite-udvidelser (EV, PV, utility meters,
  auto-reclosing), InSite Energy Pro (AWS-cloud, ISO 50001-rapportering), citater fra ABB
  Electrification Smart Buildings (Sebastiano Paganini, Andrea Menti).
- new.abb.com/dk "Electrification | Vores forretning": lavspændingsportefølje sælges via
  grossister, tavlebyggere, OEM og systemintegratorer; "vi elektrificerer Danmark".
- careers.abb.com "Life at ABB": purpose, fire værdier (Care, Courage, Curiosity, Collaboration)
  med adfærd (speak openly, co-create, connect the dots, go beyond, innovate), ABB Way med
  divisionsansvar, lifelong learning.
- Libr. ABB-præsentationer 2025/2026: "Engineered to Outrun",140+ år,110.000+ ansatte,
  Electrification "source to socket".
- ABB-jobside: samme tekst som brugerens opslag (frist15.01.2027 hos tredjepart; opslagets egen
  frist13.01.2027 bruges).

## Værdier og sprog (bruges ordret)
- "omsorg, mod, nysgerrighed og samarbejde" (kerneværdier, opslaget)
- "kombinere din forståelse for installationsbranchen med et kommercielt syn på produkterne"
- "omsætte input fra kunder og marked til konkrete produktbeslutninger"
- "fra produktstrategi og lancering til ændringer og udfasning"
- "samarbejde og holdånd er centrale elementer"
- "investerer løbende og kontinuerligt i uddannelse og udvikling"
- "rigtig god trivsel"
- "en mere bæredygtig fremtid med effektivt brug af ressourcer"
- "muligheden for hjemmearbejde nogle dage om ugen"

## Markedsmomentum (hypoteser markeret som hypoteser i brevet)
EPBD/BR18-trappen (290 → 70 kW, ~68.000 bygninger) er dokumenteret og er den primære
efterspørgselsskytte for SCU200/målere. Kanalen (rådgiver, tavlebygger, installatør, grossist)
bestiller længe før ABB ser ordren — kendsgerning fra #458-brugerbekræftelse, bruges igen her
som kanalfaktum, ikke som påstand om ABB's interne forhold.

## Stil dette byg
`style_guard.py --register "Markedet" --opening D --structure "Dokumentrækken"` → 3/3 mod #483
(Kundeservice/rekruttering · F · Kunderejsen).
- Register "Markedet" (efterspørgsel, pris, konkurrent) — markeret udestående i FORMKATALOG.
- Åbning D (tallet):68.000 bygninger /290 →70 kW som løftestang.
- Struktur "Dokumentrækken": roadmappet · udfasningsplanen · kravarket · markedsnotatet ·
  energisiden · prioriteringslisten, ét dokument pr. afsnit.

## Ærlige grænser (ingen forbeholdsafsnit, jf. policy 05.11 + #458-præcedens)
- SCU200/InSite: ikke arbejdet med før → skrives som plan (uge1 til4 hos produktspecialister),
  aldrig som erfaring, aldrig som "jeg har ikke".
- Formel produktchefrolle/global portefølje: samme ærlige linje som #458 i matrix
  ("Delvist dokumenteret"), uden undskyldningstone.
- Modbus/IEC 61850: bekræftet29.11.2026 (ABB #458-spørgsmålet). IoT/sensorer/gateways:
  bekræftet26.11.2026 (Enity). CTS/BMS Siemens/Schneider: profil.md05.12.2026.
- Markeds-/konkurrentanalyse: kunde- og grossistdialog bekræftet29.11.2026; ARJ's
  pris-/investeringsbeslutninger i kanon; analyserform ikke specificeret → skrives som praksis
  uden opdigtede metoder.

## QA (mål)
policy14/14 + DYBDE14/14, kultur9/9 (100%), humanisering uden blokeringer, sprogtjek DA,
ats0 mangler, preview4 sider med fyldning ≥0,65 på sidste side, style_guard3/3.
