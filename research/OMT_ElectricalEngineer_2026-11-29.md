# Odense Maritime Technology (OMT) — Electrical Engineer

Research note, 29.11.2026. Kilder: opslaget som brugeren indsatte i samtalen, brugerens fire svar
29.11.2026, og kandidatens master-filer. Der er ikke hentet eksterne sider ind; alt om OMT nedenfor
stammer fra opslaget selv.

## 1. Opslaget i korte træk

- **Stilling:** Electrical Engineer hos OMT, kontorerne i **Odense og København**, med fleksibelt
  arbejdsliv og mulighed for hjemmearbejde. Begrænset rejseaktivitet.
- **Rammen:** udvikling af fremtidens flådeskibe med fokus på **cybersikkerhed**. OMT er blandt
  Europas førende maritime forsvarsteknologivirksomheder, 110+ specialister, skibsdesign,
  projektering, licenssalg, produktionsteknologi og værftslayouts.
- **Opgaver:** koncept-, basis- og detaljeret design af el-systemer; integration af ny teknologi
  (batterisystemer, brændselsceller, autonomi); elbalance og -analyse; spændingsfaldsberegninger;
  FMEA; Ex/ATEX; et-stregsdiagrammer til energiforsyning og distribution; el- og interfacedesign til
  skibssystemer, automatik, navigation og kommunikation; fysisk sikkerhed samt IT- og
  OT-cybersikkerhed; netværksteknologi (standarder, design, topologi); tekniske kontrakt-, design- og
  byggespecifikationer. Hertil en rolle i at udvikle gruppens viden om cybersikkerhed og netværk.
- **Profil:** ingeniør eller maskinmester med specialisering i komplekse elsystemer, netværk eller
  cybersikkerhed. Maritimt kendskab er en fordel, ikke et krav; erfaring fra industri eller
  systemleverandør er lige så god. **Engelsk som forretningssprog er et must.**
- **Rekruttering:** PeopleLink, **Jesper Nielsen**, 24 48 20 15, jn@peoplelink.dk. Ansøgning via
  HR-Manager-link, og de skriver selv "send os dit CV allerede i dag".

## 2. Brugerens fire svar (29.11.2026) og hvordan de er brugt

| Spørgsmål | Svar | Brug i dokumentet |
|---|---|---|
| Lokation | **København** (Odense for langt som daglig pendling) | Skrevet åbent i brevet: København som arbejdssted, Måløv som bopæl, Odense er ikke daglig pendling. Intet forsøg på at påstå andet; hjemmearbejde og fleksibilitet fremhævet som det, det er. |
| Ex/ATEX | **Arbejdet i Ex/ATEX-områder** | Skrevet som arbejde med Ex-områder, udstyrskrav og dokumentation, og som et selvstændigt CV-bullet og kompetenceområde. |
| Batteri/brændselscelle/autonomi | **Både batteri og brændselscelle** | Begge skrevet som praktisk erfaring og som integration i eksisterende anlæg. **Autonomi er ikke bekræftet** og står i matrixen som "ikke noget, jeg har arbejdet med". |
| Netværk | **Designet netværk** | Skrevet som design med standarder og topologi som bevidste valg — segmentering, hvad der skal nås, og hvad der ikke skal. Ikke som drift. |

## 3. Hvad der står som ærlig grænse i dokumentet

- **Skibsdesign er nyt.** Brevet siger det direkte: "Det maritime er ikke nyt for mig, men skibsdesign
  er." STCW og maritim praksis trækkes frem som det, der *er* der.
- **Ingen maritim industri-erfaring.** Matrixen siger, at erfaringen er fra systemleverandør,
  entreprise, pharma og forsyning — ikke fra maritim industri.
- **Autonomi** er ikke dokumenteret og skrives ikke som erfaring.
- **FMEA** er arbejdet med i praksis, ikke certificeret.
- **Odense** er ikke en mulig daglig pendling, og det står i brevet.

## 4. Stilvalg (style_guard 3/3 mod #470)

- **Register:** "Det, der ikke kan repareres fra land". En fejl på et skib kan ikke køres hjem i en
  varevogn: den nærmeste reservedel er en uge væk, og hjælpen er den, man selv har om bord.
- **Åbning:** DR. En tegning er færdig, længe før noget bliver bygget, og den skal holde, når der
  ikke er nogen til at rette den.
- **Struktur:** "Tegningen, tavlen og netværket" — design og dokumentation, installationen, og
  netværk/OT-sikkerhed.
- **Sprog:** dansk. Opslaget er dansk, selv om engelsk er forretningssprog i branchen.

## 5. Gates (endeligt dokument)

- `policy_check`: MATRIX 18 rækker (17 krav), DYBDE 17/17, KULTUR **14/14 (100 %)**, HUMANISERING
  100/100, "jobbet først" opfyldt.
- `ats_check`: **49 nøgleord, 0 mangler.**
- `language_check --lang da`: bestået, ingen blandet tekst.
- `humaniser_check`: blokeringer `[]`, advarsler `[]`.
- `page_audit`: 4 sider, fyldning 0,74 / 0,90 / 0,94 / 0,13.
- `style_guard`: 3/3 skift mod #470.

## 6. Rettelser undervejs (og hvad de lærte)

- **En kulturfrase måtte ud af listen.** "en bred vifte af opgaver inden for eldisciplinen" er
  samtidig en **H1-kliché** ("bred vifte af"). Den kan ikke stå i et dokument, der skal bestå
  humaniseringscheck. Kulturlisten gik fra 15 til **14 fraser**, alle ordrette. Det er første gang en
  JD-frase er blevet droppet for at bestå en anden gate, og det er værd at huske: de to krav kan
  kollidere.
- **Kulturfraser blev bøjet tre gange:** "at designe" i stedet for "at design", "holder mig opdateret"
  i stedet for "holde sig opdateret", og "på baggrund af" byttet ud med "ud fra". Alle tre brød
  KULTUR-gaten. Det er fjerde dokument i dag med samme fælde.
- **H6-tærsklen er 3, ikke 4.** `humaniser_check` flagger en sætningsåbner brugt **3 eller flere
  gange**, ikke 4. Det kostede tre ekstra runder med "det er den".
- **"et-stregsdiagram" tælles ikke i flertal** af `ats_check` (den tillader bøjninger, men
  bindestregsordet deles op). Løst ved at skrive entalsformen ind i brødteksten.
- **Dobbelt "om"** i åbningen ("fordi om nogen læser den") er nu tredje dokument i træk med den fejl.
  Den skal fanges i gennemlæsningen, for ingen af gate-værktøjerne ser den.
- **Side 3 var 43 % fyldt**, fordi kravmatrixen blev skubbet til side 4. Forsøgt: fjernet sideskift,
  smallere matrixkolonner og kortere matrixsvar. Matrixen ligger stadig fast på side 4 (13 % fyldt).
  Fire sider er accepteret frem for at skære indhold.

## 7. Hvad der stadig kræver brugeren

- **Ansøgningen er ikke sendt.** Den skal via HR-Manager-linket.
- Om han vil ringe til Jesper Nielsen (24 48 20 15) først.
- Om Odense på noget tidspunkt bliver relevant (mødedage, rejseaktivitet), eller om København er et
  fast krav, der skal stå tydeligere i brevet.
- Om de fire svar skal gemmes i `profil.md` sammen med de tidligere stillingers.
