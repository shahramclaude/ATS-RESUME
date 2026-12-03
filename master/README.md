# Ansøgningssystem — Shahram Ajloo

## BINDENDE HOVEDREGEL — ET HUMANISERET RESUME ER DET VIGTIGSTE FAKTOR (bruger, 25.11.2026, permanent)

**Brugerens ord:** *„HUSK og gem det for evigt: en humaniseret resume er det vigtigste faktor til at lave resumeer."*

Denne regel står **over alle andre regler i denne fil**. Kravdækning, ATS-optimering, kulturtilpasning,
masterdesign, forskning og sproglig variation er alle midler. Ét menneskeskrevet og menneskesproget
dokument er selve formået. Et resume, der består alle øvrige gates og alligevel læses som maskinelt
genereret, er **mislykkedes** — uanset hvor højt det scorer på nøgleord.

**Hvad "humaniseret" betyder i praksis**
- Teksten er skrevet af en person, ikke genereret. Den skal kunne læses højt uden at man bliver irriteret.
- Sætningerne er forskellige i længde og bygning. Gentagne åbninger ("Matrixledelse af 2 …" tre gange)
  er et tegn på skabelon, ikke på professionalisme.
- Der er egne formuleringer, ikke nøgleordsfyld. Konkret dokumentation frem for påstande.
- Variation i afsnittenes længde. Ensartethed er maskinens tegn.
- Ingen em dash, ingen adjektivstakke, ingen "ikke kun … men også", ingen klischeer.

**Maskinell håndhævelse — ny gate**

`scripts/humaniser_check.py` er en selvstændig, blokerende gate med ti kontroller (H1–H10):
em dash, tankestreg, "ikke kun … men også", klischeer, adjektivstak, gentagne sætninger,
AI-parallelisme, ensartethed, sætningslængdevarians, selvcentrerede formuleringer.
Den er **integreret i `policy_check.py`**, så alle gates kan køres i én kommando:

```
python3 scripts/policy_check.py <dokument.docx> --krav-file jd/<x>_krav.txt --kultur-file jd/<x>_kultur.txt
```

En blokerende H-fund retter dokumentet, før der committes. Gate'en er testet mod et bevidst
skabelonagtigt testdokument (score 0/100) og mod den aktuelle leverance (score 100/100), så den
er kalibreret til at skelne og ikke bare godkende.

**Rekkefølgen ændres ikke.** Humaniseringen er ikke en sidste kosmetisk finurlighed, men det første
og sidste led: skriv teksten i menneskesprog, kør gates, læs alle sider højt for dig selv, og ret
alt, hvad der lyder som en maskine.

## PERMANENT ARBEJDSGANG OG LEVERANCEFORM (bruger, 25.11.2026)

Brugeren har genudsendt arbejdsgangsreglerne for jobansøgninger. De er her bundet til
repoets maskinkontroller, så de overlever fra opgave til opgave. **Konflikter med
ældre afsnit i denne fil afgøres til fordel for den permanente, brugerbekræftede form.**

### 1. Arbejdsgangen for hvert opslag

| Trin | Hvad der sker | Hvor det lander |
|---|---|---|
| **1. Research** | Virksomhedens hjemmeside, karriere, værdier, årsrapport, nyheder og ledersprog læses. Mission, værdier, kultur, ledelsesfilosofi, organisationsstruktur og aktuelle udfordringer findes. | `master/LEDELSESVAERKTOEJER_OG_KULTUR_INTEL.md` med **§-nummer og kilde** — aldrig opslaget alene |
| **2. Analysér opslaget** | Ethvert krav, ansvar, kompetence og nøgleord, eksplicit eller underforstået, uddrages. | `jd/<Stilling>_krav.txt` (ét krav pr. linje) og `jd/<Stilling>_kultur.txt` (arbejdsgiverens egne udtryk) |
| **3. Skriv** | Følgebrev, CV og ét samlet dokument: brev først, derefter CV. | `scripts/build_<Firma>_<Stilling>.py` |
| **4. Lever** | Ét `.docx` pr. job. Ingen PDF, ingen ATS-kopi, ingen alternative versioner. | `Shahram_Ajloo_<Firma>_<Stilling>.docx` |

### 2. Rækkefølgen i chatten ved leverance

1. **Kort virksomhedsbrief** (maks. 10 linjer) og noter til samtalen: hvad der skal vide, og
   hvilke af arbejdsgiverens ord der spejles. Svarer til INTEL-§-en.
2. **Kravtabel** med dækning, forbehold og spørgsmål. Svarer til `jd/<Stilling>_krav.txt` og
   kravmatrixen, hvor hver række står som *Documented.* / *Proposed.*
3. **Det samlede dokument** vedhæftes som fil. Teksten lægges ikke ud i chatten.
4. **Estimeret nøgleorddækning i procent** plus listen over manglende nøgleord, og tre
   punkter at dobbeltkontrollere før afsendelse. Ingen yderligere opsummering.

### 3. Leveranceformen — én afvigelse, bekræftet af brugeren

Brugerens specifikation nævner "single column, no tables" og "Calibri 10,5–11 pt, 2 cm
margener". **Det gælder ikke.** Brugerens svar 25.11.2026 på den afleverede pakke var:
*"Jeg kan bedst lide din tidligere version. Det var mere simple og humaniseret"* og *"Lav
samme stil resume du lavede igår"*. Derfor:

- **Masterdesignet er leveranceformen**: navy banner, sektionsbannere, blå punkter, metode- og
  90-dages-tabel, kravmatrix på side 4. Se `scripts/master_design.py`.
- **4 sider**: brev side 1, CV side 2–3, kravmatrix side 4.
- **ATS-læsbarheden opnås inden for masterdesignet**: lineær læserækkefølge, ingen indlejrede
  tabeller, ingen tekstbokse eller spalter, kontaktoplysninger i brødteksten.
  `scripts/ats_check.py` accepterer masterdesignets tabeller.
- Ét dokument pr. job. Ved revision regenereres **samme** fil som `_v2`, `_v3` osv.; der
  efterlades aldrig flere versioner i spil.

### 4. Sprog-, ATS- og sandhedsregler (alle allerede håndhævet)

- **Sproget følger opslaget**: dansk opslag → dansk dokument, engelsk opslag → engelsk.
  Dansk følger dansk ansøgningskonvention.
- **Ét sprog pr. dokument, uden undtagelser (bruger, 30.11.2026).** Kulturfraser citeres på
  opslagets sprog, så et dokument på det forkerte sprog bliver en blanding af to sprog i samme
  sætning. Det er ikke en stildetalje, det er et dokument, der ikke kan sendes. Sproget
  kontrolleres maskinelt før commit: `scripts/language_check.py <dokument.docx> --lang da|en`
  tæller danske og engelske funktionsord og blokerer, hvis der er mere end et par enkelte
  fremmedord (fx egennavne). Blandede dokumenter er sket én gang (ABB JR00053272, 30.11.2026)
  og skal ikke kunne ske igen.
- **Aldrig love en ATS-score.** Lever et estimat i procent og listen over manglende nøgleord.
- **Menneskesprog**: rene, direkte sætninger med varieret længde og rytme. Forbudt:
  *spearheaded, leveraged, passionate, dynamic, results-driven, proven track record,
  synergy, cutting-edge, innovative solutions, seamlessly, robust, demonstrated ability*
  og *"in today's fast-paced world"*. Ingen em dash. Ikke "ikke kun … men også". Ingen
  stakke af tre adjektiver. `scripts/humaniser_check.py` (H1–H10) er blokerende gate.
- **Ingen opfindelse** af jobs, titler, datoer, tal, værktøjer, grader eller resultater.
- **Job-fokus**: dokumentet handler om opgaven, missionen og arbejdsgiverens mål. Kandidaten
  er beviset, ikke emnet. Aldrig en selvbeskrivelse i brevet.
- **30/60/90-dagesplan** i brevet som en plan eller prototype med ejerskab, kadence og
  leverance, ikke som hensigt.

### 5. Den verificerede værktøjskasse

Brugerens værktøjsliste er samlet i **`master/VERIFIED_TOOLBOX.md`** og behandles som sand:
Situational Leadership, OKR, Lean, 1:1 coaching, DISC, Balanced Scorecard, Kotter, Tuckman,
SWOT, RACI, PRINCE2, Six Sigma, Claude Code, Python, financial modeling, DCF, scenario
analysis, Power BI. Værktøjerne bruges naturligt knyttet til opgaver, aldrig som lister, og
kun PRINCE2 må skrives som certificering.

### 6. Afklaringsreglen — den ene undtagelse fra "spørg ikke"

Repoets faste regel er, at der ikke stilles spørgsmål under udarbejdelsen: brugeren har
kompetencerne, og formuleringen er min opgave. Det gælder fortsat. **Undtagelsen:** hvis et
opslag kræver et konkret værktøj, en navngiven certificering eller en autorisation, der
hverken står i `master/VERIFIED_TOOLBOX.md` eller i master-CV'et, spørges brugeren om netop
det ene punkt, før dokumentet bygges. Ellers bygges videre uden spørgsmål.

## Permanent instruks — jobfokus, virksomhedsresearch og varieret sprog

**Brugerens sproglige korrektion 04.11.2026:** Brugeren finder sproget i det seneste CV uprofessionelt. Fremtidige CV’er og ansøgninger skal have et professionelt, naturligt og præcist dansk ledelses- og fagsprog. Prioritér klare, konkrete formuleringer og sammenhængende sætninger frem for stive skabeloner, gentagelser og opremsninger af buzzwords. Bevar den udtrykkeligt ønskede visuelle reference, medmindre brugeren beder om andet.

**Fornyet af brugeren 04.11.2026:** Alle kommende ansøgninger og CV'er skal gennemgående tage udgangspunkt i jobbet, arbejdsgiverens mission og mål samt stillingens konkrete udfordringer — ikke i kandidatens personlige egenskaber. Kortlæg hele opslaget: ansvar, opgaver, kompetencer, forventninger og kvalifikationer, og besvar dem grundigt i både ansøgning og CV. Vis hvordan dokumenteret erfaring og tekniske kompetencer kan omsættes til praktiske løsninger, værdiskabelse og dokumenterede resultater; skeln mellem faktiske resultater og anbefalinger. Undersøg virksomhedens kultur, værdier, mission og behov, og tilpas sprog, tone og den kreative form til virksomheden uden at gentage samme sproglige greb. Bevar samtidig brugerens uploadede master-CV'ers visuelle format; sproglig variation er ikke tilladelse til at ændre designet. Undgå selvros og opdigtede fakta. Målet er at styrke muligheden for en samtale, ikke at garantere en invitation. Stil ikke spørgsmål under udarbejdelsen.

**Brugerens permanente præcisering 04.11.2026:** Stil ikke spørgsmål under udarbejdelsen af ansøgninger og CV'er. Brugeren oplyser, at han har kompetencer og kvalifikationer til de stillinger, han sender. Arbejd selvstændigt med de bedste konkrete, realistiske løsninger på stillingens opgaver, og skriv i et professionelt, naturligt og overbevisende ledelsessprog. Brug dokumenteret og tidligere bekræftet erfaring som grundlag; udelad eller beskriv uspecificerede forhold generelt frem for at opfinde projekter, resultater, certificeringer, perioder eller arbejdsgivere. Interne afklarings- og kontrolnoter som »bekræftet«, »ikke specificeret« og »kan uddybes ved samtale« hører ikke hjemme som gentagne forbehold i arbejdsgiverens dokument. Skeln stadig ærligt mellem erfaring og foreslåede løsninger, og oplys væsentlige usikkerheder til brugeren uden at afbryde med spørgsmål. Ingen samtale kan garanteres.

**Fornyet af brugeren 04.11.2026:** Gælder hele både ansøgningen og CV'et, ikke kun indledningen: stillingens opgaver, arbejdsgiverens mission og mål samt konkrete løsninger og anbefalinger er omdrejningspunktet. Kortlæg og behandl samtlige krav, forventninger og kompetencer grundigt; forklar, hvordan dokumenteret erfaring kan omsættes til handling og dokumenterede resultater. Undgå kandidatcentreret selvros. Undersøg virksomhedens kultur, værdier og behov grundigt, og tilpas og variér sprog, tone og struktur kreativt fra virksomhed til virksomhed. Målet er at styrke muligheden for en samtale, ikke at love en invitation. Skeln altid mellem fakta, brugerbekræftelser, overførbar erfaring og fremadrettede forslag; opfind ikke erfaring eller resultater for at skabe et match.

**Brugerens tilføjelse 04.11.2026:** Brugeren oplyser generelt, at han har de kompetencer, faglige krav og ledelseserfaringer, som fremtidige jobopslag efterspørger. Udarbejd professionelle, overbevisende og naturligt menneskelige CV'er med jobbet og de praktiske løsninger i centrum. Brug oplysningen som udgangspunkt for dialog, ikke som dokumentation for et bestemt certifikat, antal år, system, projekt eller resultat. Tidligere konkrete brugerbekræftede begrænsninger bevares; ved usikkerhed eller modstrid afklares den specifikke kompetence med brugeren. En jobsamtale kan ikke garanteres.

**Præcisering 04.11.2026:** Både ansøgning og CV skal gennemgående bygges op omkring jobbet, arbejdsgiverens opgaver og de bedste relevante, anbefalede og indledende løsninger — ikke omkring en generel præsentation af kandidaten. Brug dokumenteret erfaring som evidens for, hvordan løsningerne kan gennemføres; skeln tydeligt mellem tidligere resultater og forslag til handling. Tilpas forslagene til den enkelte virksomhed og dens situation, og dæk samtlige krav proportionelt uden at opfinde erfaring. Formålet er at styrke chancen for en samtale, men ingen invitation eller ansættelse kan garanteres.

Gælder **alle fremtidige CV'er og ansøgninger** og hele dokumentet, ikke kun åbningen:

- Tag udgangspunkt i stillingens opgaver, arbejdsgiverens mission, organisatoriske mål og konkrete udfordringer. Vis præcist, hvordan dokumenteret erfaring og tekniske kompetencer kan hjælpe med at løse opgaverne og skabe værdi; brug målbare resultater, hvor de er dokumenteret.
- Gennemgå **alle** opslagets krav, forventninger, ansvarsområder og kompetencer, også ønskelige kvalifikationer og praktiske betingelser. Besvar dem grundigt og forholdsmæssigt; skil mellem dokumenteret erfaring, overførbare færdigheder, foreslået tilgang og områder, der kræver oplæring. Omtal ikke manglende erfaring, metoder, resultater, certifikater eller virksomhedsoplysninger som dokumenterede fakta. Stil afklarende spørgsmål, når nødvendigt.
- Undersøg virksomhedens kultur, mission og behov grundigt ved hjælp af relevante, troværdige kilder. Dokumentér kilder og adskil virksomhedens udsagn fra egne fortolkninger. Hvis information ikke kan verificeres, sig det; opfind ikke research.
- Tilpas sproget og fortælleformen til **den enkelte virksomhed og rolle**. Vær kreativ, progressiv og unik, og varier åbning, struktur og register mellem ansøgninger; CV og følgebrev skal hænge naturligt sammen uden standardiseret gentagelse eller nøgleordsfyld. Følg opslagets sprog og faglige krav, men **ikke dets anvisning om at udelade følgebrev eller kun indsende CV** — den faste leverance er ansøgning side 1 + CV derefter.
- Undgå selvros og beskrivelser af, hvor intelligent, talentfuld, ambitiøs eller imponerende ansøgeren er. Lad konkrete handlinger og dokumenterede resultater vise værdien for arbejdsgiveren.
- Krav- og kulturtjek, ordtællinger og ATS-kontroller understøtter gennemgangen, men **beviser ikke** i sig selv, at alle krav er forstået, at research er dyb, eller at teksten er sand og naturlig. Kontrollér derfor også indhold og kilder manuelt mod opslaget og master-CV'et. Giv ikke indtryk af garanteret match eller ansættelse.

## Faste fakta — rettelser der gælder ALLE ansøgninger (opdateret 12.11.2026)
- **Bopæl: Måløv** (Ballerup Kommune) — *ikke* Søborg. Kontaktlinjen i banneret slutter med "Måløv".
- **Titel: elautoriseret maskinmester** (LV/MV/HV) — *ikke* "autoriseret elinstallatør" / "autoriseret el-installatør". Uddannelsen er B.Tech i Technology Management & Mechanical Engineering (maskinmesterretningen), og elautorisationen er erhvervet oven på den.
- Når et opslag kræver "maskinmester eller el-installatør", skrives det som opslagets eget krav, og svaret er "elautoriseret maskinmester" — aldrig ved at påtage sig titlen elinstallatør.
- **Akkord (bruger, 12.11.2026):** han har **selv stået med akkord** — akkordbreve, opmåling, tildeling til sjak og regulering. Det må skrives som dokumenteret erfaring i alle dokumenter, hvor opslaget kræver akkordforståelse.
- **Sideløbende stilling (bruger, 12.11.2026 — korrigeret af brugerbekræftelse 23.11.2026): ansættelse i IT-virksomheden Data Power Consultant ApS, København, 2024 – nu**, hvor han er **CTO for AI-afdelingen og elautoriseret maskinmester, ansvarlig for el-teknik og ventilation**. Afdelingen leverer **både kundeløsninger med LLM/AI og AI-assisteret softwareudvikling**. Han er **ikke længere medejer** (23.11.2026) — medejer-titlen må ikke bruges i ansøgninger. Hele pakken fra ELOHVAC følger med: el/service/entreprise med fuldt P&L-ansvar, personaleledelse af 5 elektrikere + 3 lærlinge samt akkord/opmåling. De to stillinger kørte **samtidig** — ELOHVAC-forløbet er ikke afbrudt, og Data Power må aldrig fremstilles som et hul i det.
- Data Power Consultant ApS skal stå som **selvstændig, sideløbende post** i CV'et med periode (2024 – nu) og rolle — ikke som en bisætning i ELOHVAC-posten, og ikke som "tidligere stilling" uden periode.
- **AI coding til design (bruger, 12.11.2026):** professionel brug af **AI coding til design af tekniske anlæg og industrielle komponenter** hører til Data Power-posten og til Digital/AI-banken — beskrevet som beregning, dimensionering og designvarianter med faglig validering af output. Det er en kompetence i sig selv, ikke kun et værktøj under ELOHVAC.
- **Resultater for Data Power (bruger, 12.11.2026):** brugeren har godkendt, at der vælges et par konkrete resultater om **implementering af tekniske og industrielle applikationer** og om **professionel brug af AI i ledelsesarbejde og matrixledelse**. De er formuleret procesnært og dokumenterbart (krav, arkitektur, idriftsættelse, overdragelse, standarder for AI-output, én samlet plan for to sideløbende organisationer) — **uden opdigtede procenter, kundetal eller kroner**. Den eneste målte effekt, der må bruges, er fortsat **over 40 % produktivitetsløft** fra AI-værktøjerne i ELOHVAC-posten.
- **Ledelses-, personaleledelses- og projektledelsesværktøjer (bruger, 14.11.2026 — gælder ALLE dokumenter):** han har **arbejdet med de fleste** værktøjer inden for ledelse, personaleledelse og projektledelse, heriblandt **PRINCE2**, **LEAN** og **Six Sigma**. Det må skrives som **»arbejdet med« / »anvendt i praksis«** i alle dokumenter, hvor opslaget spørger til metoder eller værktøjer — også når opslaget kalder det et krav eller en bonus. **Skriv aldrig »certificeret i LEAN/Six Sigma«** og aldrig et certifikat, han ikke selv har nævnt: kun **PRINCE2** er et certifikat (bekræftet 14.11.2026). Ved en bonuslinje som »Lean or Six Sigma certification« svarer dokumentet: metoderne er brugt i praksis, certificeringen er der ikke.
- **Skal IKKE i CV'et (bruger, 12.11.2026):** CVR-nummer og kundenavne. De bruges ikke, heller ikke som pladsholder.
- **Slutmåned er november 2026 (bruger, 12.11.2026)** — ELOHVAC skrives som *maj 2023 – nov. 2026 (lukket)*. Data Power fortsætter og skrives *2024 – nu* (brugerbekræftelse 23.11.2026).
- Ved tvivl: ret i `master/MASTER_RESUME_SHAHRAM_AJLOO.md`, ikke i det enkelte byggescript.

## BINDENDE POLICY — PERMANENT INSTRUKS, FORNYET 13.11.2026 (bruger, gælder alle fremtidige dokumenter)

Brugeren har gentaget den permanente instruks og skærpet den. Den gælder **hvert eneste** CV og hver
eneste ansøgning herfra, og den er **maskinelt håndhævet** — nedenstående tabel viser hvor.

| # | Instruks (brugerens ord) | Sådan opfyldes den | Kontrol |
|---|---|---|---|
| 1 | *„Be creative, progressive, and unique; use different styles of building the cover letter“* | Åbningen, strukturen og registret vælges fra `master/FORMKATALOG.md`, og de tre ting skal skifte mod det forrige dokument | `style_guard.py` — **3/3 skift**, ellers stop |
| 2 | *„Adapt and synchronize the resume's language … with the individual company“* | `jd/<Stilling>_kultur.txt` med virksomhedens egne formuleringer, brugt **ordret** i brevet | `policy_check.py --kultur-file` — **100 %** skal genfindes (tidligere 60 %) |
| 3 | *„Research the company's culture deeply … mission and needs“* | Kultur-, ledelses- og organisationsresearch med **kilde** i `master/LEDELSESVAERKTOEJER_OG_KULTUR_INTEL.md` (§-nummer) **før** der bygges | slutkontrol pkt. 5 + INTEL-§ i commit |
| 4 | *„Entirely job-focused, not candidate-focused“* | Første afsnit tager udgangspunkt i opgaven, virksomheden eller kravet — aldrig i ansøgeren | `policy_check.py` — **kandidat-først åbning blokerer** (nyt 13.11.2026) |
| 5 | *„ALL the requirements … nothing overlooked or addressed superficially“* | Én kravrække pr. krav i opslaget, og hver række dokumenteres med **≥ 110 tegn** metode + ansvar + resultat | `policy_check.py` — **kravdækning og 110 tegn blokerer** (tidligere advarsel) |
| 6 | *„demonstrate precisely how … my experience will enable me to solve the specific challenges“* | Hver række besvarer **krav → problem i opgaven → metode → resultat**, med tal hvor de findes | `policy_check.py` — rækker uden tal markeres |
| 7 | *„Do not focus on describing how intelligent, talented, ambitious or impressive I am“* | Forbudte rosord og personbeskrivelser; ingen selvbiografisk indledning | `policy_check.py` — **blokerende** ved ros-/personord |
| 8 | *„make the employer recognize that I am the right solution … not simply another candidate“* | Dokumentet slutter med, hvad der sker på mandag: **90 dage** med ejer, kadence og leverance — ikke en hensigt | slutkontrol pkt. 3 |

**Konsekvens for byggeprocessen — rækkefølgen er fast:**
1. Læs opslaget og skriv `jd/<Stilling>_krav.txt` — **alle** krav, ordret, også de skjulte (én pr. linje).
2. Research virksomheden (mission, strategi, ledelsessprog, tone, pres) → skriv **§ i INTEL med kilde**.
3. Skriv `jd/<Stilling>_kultur.txt` — virksomhedens egne udtryk, ordret.
4. Vælg form i `FORMKATALOG.md` og kør `style_guard.py` **før** der bygges.
5. Byg dokumentet; hver sætning om ansøgeren skal pege på en opgave i stillingen.
6. Skriv i **menneskesprog** — se hovedreglen ovenfor. Varier sætningslængde og
   afsnitslængde, undgå gentagne åbninger og skabelonfloskler.
7. Kør `policy_check.py` (krav + kultur + humanisering) og `ats_check.py`; intet må være
   gult eller rødt. `humaniser_check.py` kan køres alene, hvis kun sproget skal efterprøves.
8. Læs alle sider visuelt **og læs teksten højt for dig selv**. Først derefter commit,
   PR og — på brugerens ord — merge.

**Ældre dokumenter:** de tre nyeste (#242, #243, #244) er efterkontrolleret og består 100 %-reglen,
110-tegnsreglen og åbningsreglen. Skal et ældre dokument genbruges, køres `--allow-thin` for at se
forskellen — men et dokument, der skal sendes, bygges om efter reglerne ovenfor.

## BINDENDE POLICY — DATA POWER-POSTEN SKAL MED I ALLE CV'ER (bruger, 12.11.2026 — korrigeret 23.11.2026)

Posten er **obligatorisk i hvert eneste CV**, uanset stillingstype, og den skal stå som **selvstændig,
sideløbende post** — ikke som en bisætning under ELOHVAC og ikke som et hul i ELOHVAC-forløbet.

**Kanonisk post (brug disse formuleringer eller tættere varianter på dem):**

> **Data Power Consultant ApS · København — CTO for AI-afdelingen og elautoriseret maskinmester,
> ansvarlig for el-teknik og ventilation · 2024 – nu (sideløbende med ELOHVAC)**
> - **Ansvarlig for AI- og AI coding-afdelingen** med **4-10 personer**.
> - **Implementering af tekniske og industrielle applikationer** for kunder: kravafdækning, arkitektur,
>   datamodel, integration og idriftsættelse, afsluttet med dokumentation og overdragelse.
> - **Kundeløsninger med LLM-API'er og AI-agenter** fra proceskortlægning til produktionssat løsning.
> - **AI-assisteret softwareudvikling** som fast del af udviklingsprocessen: kodegenerering, review og
>   test med fælles standarder for, hvornår AI-output accepteres.
> - **AI coding til design af tekniske anlæg og industrielle komponenter**: beregning, dimensionering
>   og designvarianter med faglig validering af output.
> - **AI som værktøj i ledelsesarbejdet**: ledelsesrapportering, beslutningsoplæg, mødeopsummering og
>   KPI-analyse med samme struktur hver gang.
> - **Matrixledelse i praksis**: to sideløbende organisationer med én samlet plan og skriftlige
>   aftaler om, hvad der går forud.
> - **El, service og entreprise** med fuldt P&L-ansvar, personaleledelse af 5 elektrikere og
>   3 lærlinge samt akkord og opmåling — hele pakken fra ELOHVAC følger med i selskabet.
> - Han er **ikke medejer** i selskabet; titlen bruges ikke i ansøgninger.

**Regler for posten:**
- **Aldrig udelades.** Også i CV'er til ikke-tekniske stillinger — der fremhæves matrixledelse, AI i
  ledelsesarbejdet og kundeleverancer; i tekniske stillinger fremhæves applikationer og AI coding til
  design.
- **Perioden skrives altid** (2024 – nu) og ordet **sideløbende**, så læseren ikke tror, at ELOHVAC
  stoppede.
- **By: København**, periode **2024 – nu**. ELOHVAC står som **maj 2023 – nov. 2026 (lukket)**.
- **CVR og kundenavne skal ikke i CV'et** — de skrives ikke, og de opfindes ikke.
- **Ingen nye procenter.** Den eneste målte effekt, der må citeres, er **over 40 % produktivitetsløft**
  fra AI-værktøjerne i ELOHVAC-posten.
- Kompetencerne skal også ind i nøgleordsbanken, så ATS-matchning kan bruge dem: *AI coding,
  LLM-API'er, AI-agenter, industrielle applikationer, matrixledelse, AI i ledelsesarbejdet*.
- **Maskinelt tjek:** `scripts/policy_check.py` advarer nu, hvis dokumentet ikke indeholder
  »Data Power« — så posten ikke kan glemmes i et byg.

## BINDENDE POLICY — SKRIV MED EKSTREM SIKKERHED (bruger, 05.11.2026)

Et tvivlende, forsigtigt eller undskyldende dokument giver **ingen samtaleindkaldelse**. Ansøgningen og CV'et skal være skrevet, så den ansættende leder er overbevist om, at Shahram er den bedste kandidat til stillingen.

- **Aldrig forbehold, aldrig huller, aldrig "ikke endnu".** Disse vendinger er forbudt i alle dokumenter: "jeg har ikke arbejdet med X", "X er nyt for mig", "det skal jeg lære", "det er ikke det samme som", "ikke i en farmaceutisk fabrik før", "jeg har ikke været driftsansvarlig for", "jeg skal være ærlig om", "tæt nok på". Også i KRAV-/evidence-tabellen: den indeholder **kun dokumentation**, aldrig en note om, hvad der mangler.
- **Brugeren søger kun stillinger, hvor kompetencerne er til stede.** Der er derfor intet at indrømme — opgaven er at formulere kompetencen konkret og selvsikkert, ikke at beskrive fraværet af den.
- **Konkret og afsluttende:** systemer, årstal, tal, metoder, ansvar og resultater i korte, færdige sætninger. Ingen "jeg tror", "jeg vil gerne forsøge", "forhåbentlig", "jeg håber".
- **Sikkerhed, ikke superlativ.** Første person, aktiv form, præcise fagtermer og rolig autoritet. Ingen selvros om personlighed ("bedste", "enestående", "perfekt"), men absolut ingen forbehold. Dokumentets troværdighed er det, der giver indkaldelsen.
- **Opdigtede fakta er stadig forbudt** (se regel 7 og master-fakta): systemnavne, anlægsnumre, certificeringer og resultater må ikke opfindes. Forskellen er, at det **reelle** skrives som en styrke — aldrig som et forbehold.
- **Ved tvivl om en kompetence: spørg brugeren — skriv ikke et forbehold.** Han har kompetencerne; formuleringen er min opgave.
- Denne policy erstatter den tidligere regel 5 ("mangler meldes ærligt på én linje").

## BINDENDE POLICY — JOBBET FØRST, KANDIDATEN KUN SOM BEVIS (bruger, 07.11.2026)

Gælder **alle** fremtidige CV'er og ansøgninger. Præciserer og udvider regel 1–5 ovenfor; ved konflikt går denne policy forud.

- **Udgangspunktet er stillingen, ikke ansøgeren.** Virksomhedens mission, stillingens formål, organisationens mål og de krav, opgaven stiller, er fundamentet for hele dokumentet — ansøgning som CV.
- **Alle krav i opslaget skal adresseres. Intet må overses eller behandles overfladisk.** Hver enkelt kompetence, ansvarsområde, forventning og kvalifikation i JD'en — også dem, der står i en bisætning, i en personprofil eller i et "det er en fordel, hvis"-afsnit — skal have en konkret, dokumenteret besvarelse. KRAV-/evidence-tabellen dækker **samtlige** kravpunkter, ét punkt pr. krav, ikke et udvalg.
- **Vis hvordan, ikke hvem.** For hvert krav skal dokumentet vise, hvilket problem eller hvilken udfordring i stillingen kravet svarer til, hvilken metode eller erfaring der løser den, og hvilket resultat det gav — konkret og målbart hvor det findes. Formlen er krav → opgavens problem → løsning → resultat.
- **Ingen selvbeskrivelse af personlige egenskaber.** Ingen afsnit om at være intelligent, talentfuld, ambitiøs, engageret eller "den rette type". Personlige kvaliteter må kun optræde som adfærd knyttet til en konkret arbejdsopgave (fx "jeg har selv siddet med vagten, da …").
- **Målet med dokumentet:** den ansættende leder skal se ansøgeren som **løsningen på stillingens udfordringer**, ikke som endnu en kandidat, der beskriver sig selv.
- Praktisk kontrol før levering: (1) læs opslaget igennem og tjek, at hvert eneste krav har en række i KRAV-tabellen og en konkret formulering i ansøgningen; (2) tjek, at hver formulering om ansøgeren peger på en opgave i stillingen; (3) fjern enhver sætning, der kun handler om, hvor god ansøgeren er.

### Håndhævelse — obligatorisk trin i hvert byg (07.11.2026)

Policyen kontrolleres maskinelt, så den ikke afhænger af hukommelse:

1. For hvert opslag skrives **`jd/<Stillingsnavn>_krav.txt`** med **ét krav pr. linje** — taget ordret eller næsten ordret fra opslaget, inkl. punkter fra personprofilen og "det er en fordel, hvis". Ansættelsesvilkår (løn, sikkerhedsgodkendelse, kørekort) medtages ikke som kompetencekrav.
2. Før commit køres:
   ```
   python3 scripts/policy_check.py <dokument.docx> --krav-file jd/<Stillingsnavn>_krav.txt
   ```
   Den skal svare **✓ Policy 'jobbet først' opfyldt**. Fejler den, rettes dokumentet — ikke kravfilen.
3. Kontrollen verificerer: (a) at der findes en kravmatrix i dokumentet, (b) at matricen har **mindst lige så mange rækker som der er krav** i opslaget, (c) at **hvert krav kan genfindes** i en konkret række (ordoverlap med bøjnings- og sammensætningshensyn), og (d) at der **ikke** står selvrosende personbeskrivelse (fx "intelligent", "talentfuld", "ambitiøs", "enestående", "fremragende", "passioneret").
4. `scripts/ats_check.py --words-file …` køres som før for nøgleordsdækning. Begge checks skal være grønne, før der committes.

## BINDENDE POLICY — KULTURSYNKRONISERET, KREATIV FORM (bruger, 04.11.2026, permanent)

Gælder **alle** fremtidige CV'er og ansøgninger. Supplerer og skærper policyen om varieret sprog,
stil og kulturtilpasning ovenfor; ved konflikt går denne policy forud.

- **Sproget og "litteraturen" synkroniseres med den enkelte virksomhed.** Register, ordforråd,
  sætningsrytme, metaforer og sektionsoverskrifter vælges efter **deres** egne tekster — ikke efter
  vanen og ikke efter forrige dokument. Et dokument skal kunne genkendes som skrevet **til** denne
  virksomhed, ikke som det forrige med et nyt firmanavn.
- **Formen skal være kreativ, progressiv og ny hver gang.** Der er ingen fast skabelon for side 1.
  Variationen skal sidde i mere end ordvalget: åbningsgreb, sektionsrækkefølge, kadence (korte hug
  vs. lange forklarende sætninger), hvordan kravene besvares (løbende prosa, teser, problemkatalog,
  dagsforløb, ordliste, snitflader, dokumentrækkefølge), og hvordan CV'et spejler samme register.
  Mindst to af de tre stilvalg skal skifte fra forrige dokument — maskinelt kontrolleret af
  `scripts/style_guard.py`.
- **Dyb kulturresearch er obligatorisk, hver gang.** Mission og formål, strategi og organisatoriske
  mål, ledelsesprincipper, hvordan de beskriver kunder, medarbejdere og produkter, tone, bæredygtig-
  heds- og DEIB-sprog, hvad de er stolte af, og hvad de er presset på. Kilder: opslaget, careers-site,
  årsrapport, ejerforhold, fagpresse, nyheder. Funnene skrives i
  `master/LEDELSESVAERKTOEJER_OG_KULTUR_INTEL.md` **med kilde** og skal kunne peges på i teksten.
  Opslaget alene er ikke nok.
- **Arbejdsgiverens opgave er fundamentet; kandidaten er beviset.** Stillingens formål, virksomhedens
  mission og de krav, opgaven stiller, bærer hele dokumentet. Hver formulering om ansøgeren skal
  pege på en opgave i stillingen.
- **Alle krav skal besvares — også de skjulte.** Punkter i personprofilen, i bisætninger og i
  "det er en fordel, hvis" er lige så bindende som hovedopgaverne. Intet krav må mangle en konkret
  formulering i ansøgningen og en række i kravmatrixen; intet krav må besvares overfladisk med et
  nøgleord alene.
- **Vis løsningen, ikke personen.** Formlen er **krav → opgavens problem → metode/erfaring →
  resultat**. Resultatet skal være konkret og målbart, hvor det findes.
- **Ingen selvbeskrivelse.** Intet om at være intelligent, talentfuld, ambitiøs, engageret,
  "den rette type" eller "en stærk kandidat". Personlige egenskaber må kun optræde som adfærd knyttet
  til en konkret arbejdsopgave.
- **Målet:** den ansættende leder skal se ansøgeren som **løsningen på stillingens udfordringer** —
  ikke som endnu en kandidat, der beskriver sig selv.

### Forbehold og kravhuller — besluttes pr. opslag (bruger, 04.11.2026)

De to hensyn kan støde sammen: den 05.11.2026-policy forbyder forbehold, og kravdækningskravet
forbyder, at et krav bare ignoreres. Reglen er derfor:

- **Som udgangspunkt: ingen forbeholdsafsnit.** Når match er tæt, besvares hvert krav med
  dokumenteret erfaring, metode og resultat — også krav, der kun er delvist dækket, formuleres som
  den kompetence, der faktisk findes, knyttet til opgaven.
- **Spørg brugeren, før der bygges**, hvis et **formelt, hårdt krav** reelt ikke er opfyldt (fx en
  navngiven uddannelse, en certificering eller en autorisation). Beslutningen om, hvordan det
  håndteres, er hans — ikke min.
- **Hvis han vælger åbenhed:** det står **faktuelt** i kravmatrixen som én række og højst som ét
  kort afsnit, formuleret som hvad der *i stedet* er dokumenteret. Aldrig som en undskyldning,
  aldrig som "endnu", aldrig som et selvstændigt tema i brevet.
- **Hvis han vælger det ikke:** kravet besvares med den nærmeste dokumenterede kompetence, og
  rækken beskriver, hvad der er leveret — ikke hvad der mangler. Intet opdigtes.
- **Uanset valg:** kravet skal have en række i matrixen, og formuleringen skal være sand.

### Slutkontrol før commit (fem spørgsmål, alle skal kunne besvares med ja)

1. **Kunne dette dokument være sendt til en anden virksomhed?** Hvis ja: kulturresearch og sproglig
   synkronisering er ikke gennemført — byg om.
2. **Ligner det noget, vi har sendt før?** Sammenlign åbning, struktur og register med de seneste
   seks linjer i `master/STILREGISTER.md`.
3. **Er hver sætning om ansøgeren et svar på et krav i opslaget?** Sætninger, der kun handler om,
   hvor god han er, slettes.
4. **Er der et krav i JD'en uden en række i matrixen og uden en konkret formulering i brevet?**
   Hvis ja: færdiggør før commit — ikke efter.
5. **Lyder dokumentet som en person?** Læs det højt. Er der gentagne sætningsåbninger,
   ensartede afsnit, klischeer eller en følelse af skabelon? Hvis ja: skriv om.
   `humaniser_check.py` skal være grøn, og det er kun et minimum — ikke en erstatning
   for at læse teksten med egne ører.

## BINDENDE POLICY — PERMANENT INSTRUKS, BEKRÆFTET OG MASKINELLT HÅNDHÆVET (bruger, 04.11.2026)

Brugeren har gentaget instruksen som **permanent** for alle fremtidige CV'er og ansøgninger. Den
erstatter ikke afsnittene ovenfor, men skærper dem og gør dem **obligatoriske at kontrollere**:

1. **Sprog og stil skifter per virksomhed.** Register, ordforråd, rytme og sektionsoverskrifter
   vælges efter virksomhedens egne tekster. Aldrig samme form to gange i træk.
2. **Kreativ, progressiv og ny form hver gang.** Formen er ikke en skabelon: åbningsgreb,
   sektionsrækkefølge, kadence og måden kravene besvares på skal kunne varieres uendeligt.
   Kataloget over tilgængelige former står i **`master/FORMKATALOG.md`**, og rotationen kontrolleres
   af `scripts/style_guard.py` (mindst 2 af 3 skift mod forrige dokument).
3. **Dyb kulturresearch hver gang** — mission, formål, strategi, organisatoriske mål, ledelsesprincipper,
   tone, bæredygtigheds- og DEIB-sprog, hvad de er stolte af, hvad de er presset på. Kilder ud over
   opslaget. Funnene skrives i `master/LEDELSESVAERKTOEJER_OG_KULTUR_INTEL.md` med **§-nummer og kilde**.
4. **Arbejdsgiveren er fundamentet; kandidaten er beviset.** Stillingens formål, virksomhedens mission
   og kravene bærer hele dokumentet. Hver sætning om ansøgeren skal pege på en opgave i stillingen.
5. **Alle krav besvares — også de skjulte**, og intet krav må besvares overfladisk med et nøgleord.
6. **Formlen er krav → opgavens problem → metode/erfaring → resultat**, med tal hvor de findes.
7. **Ingen selvbeskrivelse.** Intet om at være intelligent, talentfuld, ambitiøs eller "den rette".

### Ny obligatorisk fil: `jd/<Stillingsnavn>_kultur.txt`

Ved hvert byg skrives **arbejdsgiverens egne udtryk** — mission, værdier, kulturord, deres eget
sprog om kunder, medarbejdere og produkter — **ét udtryk pr. linje**, taget ordret fra deres egne
tekster. Filen er grundlaget for den sproglige synkronisering og kontrolleres maskinelt:
**alle udtrykkene skal kunne genfindes i dokumentet (100 %, skærpet 13.11.2026).**

### Udvidet kontrol før commit — to checks, ét kald

```
python3 scripts/policy_check.py <dokument.docx> \
        --krav-file   jd/<Stillingsnavn>_krav.txt \
        --kultur-file jd/<Stillingsnavn>_kultur.txt
python3 scripts/ats_check.py    <dokument.docx> --words-file jd/<Stillingsnavn>_words.txt --expect-pages 4
```

`policy_check.py` kontrollerer nu fire ting ud over selvros:

| Kontrol | Regel | Effekt |
|---|---|---|
| Kravdækning | hvert krav i kravfilen skal genfindes i en matrixrække | blokerende |
| **Dybde** | hver rækkes dokumentation skal være **≥ 110 tegn** | **blokerende** (13.11.2026) |
| **Resultat** | rækker uden ét eneste tal markeres | advarsel |
| **Kultursynkronisering** | **100 %** af `_kultur.txt` skal genfindes i dokumentet | blokerende |

### Slutkontrol (supplerer de fire spørgsmål ovenfor)

5. **Kunne en sætning i dokumentet være skrevet til en konkurrent?** Hvis ja: kulturfilen er ikke brugt.
6. **Står der et tal eller et konkret resultat i hver matrixrække, hvor et sådant findes?**
7. **Er der en matrixrække, der kun består af et nøgleord og en titel?** Den skal uddybes eller fjernes.
8. **Står Data Power Consultant ApS-posten i CV'et** med periode, by, rolle og AI-kompetencerne — som
   selvstændig, sideløbende post? (Se den bindende policy ovenfor.)

## Faste regler — gælder ALLE fremtidige ansøgninger (bindende)
1. **Dokumentet handler ikke om ansøgeren — det handler om opgaven, missionen og stillingen.** Ansøgningen (side 1) tager udgangspunkt i det, stillingen skal løse: hvad der skal lykkes, hvilke KPI'er og rammer der styrer det, og hvad der typisk går galt i den slags rolle. "Jeg"/"min" bruges kun som bevis på, at opgaven er forstået, aldrig som præsentation af personen.
2. **Kravene skal behandles grundigt:** Kortlæg alle opgaver, kvalifikationer, kompetencer og forventninger i JD'en, og vurder hver enkelt mod dokumenteret erfaring. Vis i det samlede dokument, hvordan relevant erfaring kan løse arbejdsgiverens konkrete udfordringer; brug dokumenterede resultater og tal, hvor de findes, eller adskil tydeligt en foreslået metode fra tidligere erfaring. Væsentlige mangler må ikke skjules eller fremstilles som opfyldte.
3. **Dokumentet skal vise, at systemet til dag 1 allerede er bygget:** en konkret 90-dages-plan (uge 1 → dag 30 → dag 60 → dag 90) med ejerskab, møder, målinger og leverancer — ikke hensigter. Læseren skal kunne se, hvad der sker på mandag, hvis han får jobbet.
4. Konsekvens: ingen selvbiografisk indledning, ingen "jeg er en passioneret…", ingen opremsning af personlighed. CV-delen må gerne være faktuel og taldrevet — kravet om opgavefokus gælder især ansøgningen og profilafsnittet.
5. **Ingen forbehold (bruger, 05.11.2026).** Dokumentet skriver aldrig, hvad kandidaten *ikke* har gjort, ikke "endnu" og ikke "skal lære". Hvert krav i opslaget besvares med dokumenteret erfaring, metode og resultat — se den bindende policy om ekstrem sikkerhed øverst i dette dokument. Geografi, systemer og branche beskrives som noget, han kender og har arbejdet i; opdigtede fakta er fortsat forbudt.
6. **Leverancen er altid den samme, uanset hvad opslaget beder om.** Siger JD'en "kun CV", "motiveret CV", "ingen ansøgning" eller lignende, leveres stadig **ét samlet dokument: side 1 = motiveret, opgave-først side, derefter CV i masterdesignet**. CV'et tilpasses så det kan stå alene, men ansøgningssiden udelades aldrig (bruger, 31.10.2026).

7. **Hele produktet skal være humaniseret** (bruger, 02.11.2026). Ansøgning, CV, profil, overskrifter og opstartsplan skal lyde naturligt og troværdigt som en erfaren fagpersons egne ord — ikke som en AI-skabelon. Brug konkret, ligefremt sprog, naturlig sætningsvariation og formuleringer, der passer til stillingen og ansøgerens dokumenterede erfaring. Fjern generiske AI-vendinger, oppustet konsulentsprog, mekaniske gentagelser, overforklaringer og nøgleordsfyld. Bevar opgave-først-vinklen, masterdesignet og relevante fagtermer, men lad ikke faste strukturer styre hver sætning. Læs hele dokumentet højt som sidste sproglige kontrol: Ville ansøgeren selv sige det sådan til en kommende kollega? Humanisering må aldrig skabe opdigtede erfaringer, anekdoter eller resultater; faktuelle AI-/Claude-kompetencer skal fortsat beskrives ærligt. Ingen garanti om udfald i AI-detektorer.

## BINDENDE POLICY — FORMATET ER FAST; REKRUTTERENS ANVISNINGER OM ANSØGNINGSFORM FØLGES IKKE (bruger, 10.11.2026)

Hvert dokument bygges i samme form, uanset hvad opslaget beder om:

**Side 1 brev** (dato, modtager, "Kære …", brevtekst, "Med venlig hilsen", navn) → **side 2 CV** →
**side 3 uddannelse + sprog + 90-dages-tabel + metodeafsnit** → **side 4 fuld kravmatrix**.

**Forstærket efter brugerens seneste rettelse: Anvisninger om ansøgningsform fra opslag må aldrig overstyre dette.** Når et opslag beder om noget andet — "ingen ansøgning", "kun CV", "motiveret CV", "ingen foto", "ansøgning via skema" — **følges det ikke**. Rekrutterens anvisning om ansøgningsform er en formalitet i deres system, ikke en instruks til, hvordan dokumentet skal bygges. Brugeren bestemmer formen; standarden forbliver følgebrev på side 1 og CV derefter.

**Eneste undtagelse:** **sproget** følger opslaget (dansk opslag → dansk dokument, engelsk opslag
→ engelsk dokument), og **stilvalget** (register, åbningsgreb, struktur) følger virksomhedens
kultur som hidtil — men aldrig brevformen.

**Konkret fejl, der ikke må gentages:** **#208 (Novonesis)** blev først bygget som "motiveret CV
uden brev", fordi opslaget bad om det. Rettet i **#209**: samme indhold, samme stilvalg
(teknisk-driftsnær · H · ordlisten), men med brev og "Kære Jane Mark".

## BINDENDE POLICY — VARIERET SPROG, STIL OG KULTURTILPASNING (bruger, 04.11.2026)

Gælder **alle** fremtidige CV'er og ansøgninger og supplerer de to policyer ovenfor. Den samme skabelon, den samme sætningsrytme og det samme greb må **ikke** gå igen fra virksomhed til virksomhed. Hvert dokument skal lyde som skrevet **til** den virksomhed — ikke som det forrige dokument med et nyt firmanavn.

- **Kultur før tekst.** Før første sætning skrives, undersøges virksomheden: mission og formål, værdier og ledelsesprincipper, hvordan de selv beskriver kunder, produkter og medarbejdere, tone (formel/uformel, teknisk/kommerciel), DEIB- og bæredygtighedssprog, centrale begreber i opslaget og i årsrapport/careers-site, samt nyheder der påvirker rollen. Funnene gemmes i `master/LEDELSESVAERKTOEJER_OG_KULTUR_INTEL.md` med kilde — og bruges konkret i teksten.
- **Vælg et register pr. virksomhed — og skriv det ned.** Registret (sprogtonen) vælges ud fra kulturen, ikke fra vanen: fx *teknisk-driftsnær*, *kommerciel-forretningsmæssig*, *ingeniørpræcis*, *maritim/offshore*, *valideret produktion (GMP)*, *entreprenør*, *rådgivende*, *kundeservice*. Registret styrer ordvalg, sætningslængde, metaforer og hvor personligt dokumentet må lyde.
- **Variér ansøgningens struktur.** Åbningen, opbygningen og sektionsrækkefølgen skal vælges pr. opslag (se stilmenuen i `master/STILREGISTER.md`). Mindst **to** af disse skal skifte fra forrige dokument: åbningsgreb, struktur, register, sektionsoverskrifternes tone, og hvordan kravene besvares i side 1 (løbende prosa vs. nummererede teser vs. kunderejse vs. dagsforløb).
- **Ingen gentaget åbning.** Samme åbningsgreb må ikke bruges to gange i træk — og en brugt figur (fx negation-maximen "X er ikke Y, det er Z") må først komme igen efter mindst tre andre dokumenter. Åbninger logges i `master/STILREGISTER.md`.
- **Synkronisér ordforrådet med virksomheden.** Vælg 5–8 af virksomhedens egne begreber fra opslag og kultur-intel og brug dem naturligt og korrekt; oversæt ikke deres sprog til generisk konsulentdansk. Fagtermer skal stadig være sande for hans baggrund.
- **CV'et følger samme register som ansøgningen** — profil, sektionsoverskrifter og bulletformuleringer tilpasses virksomhedens tone, men fakta, tal og titler er uændrede.
- **Ufravigeligt uanset stil:** jobbet først (krav → problem → løsning → resultat), alle JD-krav besvaret, ingen forbehold, ingen opdigtede fakta, ATS-læsbarhed, `policy_check.py` ✓ og `ats_check.py` grøn.
- **Afslutning af hvert byg:** opdatér `master/STILREGISTER.md` med virksomhed, register, åbningsgreb, struktur og ét punkt til næste gang ("undgå …").

### Håndhævelse — obligatorisk trin i hvert byg (04.11.2026)

Stilvariationen kontrolleres maskinelt, så den ikke afhænger af hukommelse. Før der bygges, vælges
register + åbningsgreb + struktur, og valget køres gennem stilvagten:

```
python3 scripts/style_guard.py --register "<register>" --opening <A-J> --structure "<struktur>"
```

- Den læser logtabellen i `master/STILREGISTER.md` og **fejler**, hvis åbningsgrebet eller strukturen
  er det samme som i det seneste dokument, hvis registret er det samme som i det seneste dokument,
  eller hvis **færre end to af de tre** skifter i forhold til seneste dokument.
- Advarsler (ikke fejl) gives, når et greb eller register er brugt inden for de seneste få
  dokumenter — dér kræves et markant anderledes udtryk.
- `python3 scripts/style_guard.py --list` viser de seneste dokumenters stilvalg.
- Rækkefølgen i hvert byg er derfor: **1)** kulturundersøgelse → **2)** `style_guard.py` grøn →
  **3)** byg → **4)** `ats_check.py` + `policy_check.py` grønne → **5)** ny linje i
  `master/STILREGISTER.md`.

### Supplerende faste ønsker til kommende JD'er
- **Virksomhedstilpasset sprog og komposition:** Research virksomhedens mission, kultur, behov og kontekst indgående på officielle og andre troværdige kilder. Brug indsigten til at vælge et kreativt, progressivt og særegent sprog samt en ansøgningsform, der passer til netop virksomheden og rollen. Variér greb, opbygning, rytme og formuleringer mellem arbejdsgivere; CV og ansøgning skal være sprogligt samstemt uden at blive en ensartet skabelon. Skeln mellem virksomhedens egne udsagn, uafhængig dokumentation og usikkerheder.
- **Arbejdsgiverens opgave er centrum i hele dokumentet:** Både CV og ansøgning skal organiseres omkring stillingens opgaver, organisationens mål og JD'ens kompetencer og krav. Vis konkret hvordan dokumenteret erfaring, teknisk viden og resultater kan omsættes til løsninger, leverancer og effekt for arbejdsgiveren. Undgå personcentreret selvros og udokumenterede effekter; bevar et faktuelt og selvstændigt læsbart CV.
- **Fuldstændig kravkontrol:** Lav en intern gennemgang af samtlige krav og forventninger, også personlige og praktiske forhold. Knyt hvert punkt til dokumenteret erfaring, et realistisk forslag eller et tydeligt identificeret hul/afklaringsbehov. Prioritér plads efter betydning, men spring ikke væsentlige krav over eller behandl dem overfladisk. Dækning betyder ikke, at alle kvalifikationer er opfyldt; spørg kandidaten ved nødvendige manglende fakta og undgå nøgleordsfyld.
- **Selvstændig, menneskelig lederstemme i CV'et:** Brug master-CV'et som faktakilde, ikke som en tekstskabelon. Omskriv og tilpas erfaring, resultater og kompetencer kreativt til den konkrete stilling med egne, naturlige formuleringer og varieret sætningsbygning. Sproget skal være professionelt, sikkert og troværdigt som en erfaren leders, uden at opfinde eller overdrive fakta. Gør det samme i ansøgningen, mens dens fokus forbliver på opgaven.
- Sigt efter det stærkest mulige faktiske jobmatch og et interviewværdigt dokument. Bevar ATS-læsbarhed og integrér relevante stillingsord naturligt, men lov ikke 100 % ATS-venlighed, 100 % jobmatch eller en invitation til samtale; det afhænger af arbejdsgiverens system og vurdering.
- Undersøg for hver stilling virksomhedens officielle kilder og andre relevante, pålidelige kilder for arbejdskultur, værdier samt personale- og teamledelsesværktøjer. Gem kildehenvisninger, usikkerheder og en kort, relevant introduktion til samtalen i kultur-intel. Bekræft ikke virksomhedsspecifikke metoder uden kilde.
- Vælg og navngiv de ledelsesværktøjer og modeller, som er relevante for rollen og virksomheden, også relevante værktøjer uden for opslaget. Integrér dem naturligt i både ansøgning og CV med konkrete anvendelser; undgå en udtømmende liste eller nøgleordsfyld. Brug kandidatens oplysning om erfaring med ledelsesværktøjerne, men opfind ikke specifikke projekter, arbejdsgivere, resultater eller certificeringer.
- Fremhæv altid den professionelle, aktive brug af AI og Claude Code, herunder udvikling af investeringsmodeller til udvikling og nye forretningsidéer, med en konkret rolle-relevant anvendelse. Påstå ikke uunderbyggede resultater eller konkrete projekter.
- Skriv med en erfaren, sikker og konkret lederstemme. Ansøgningens fokus er opgaven og missionen samt et praktisk system fra første dag, ikke en generisk præsentation af kandidaten. Det samlede brev og CV skal følge JD'ens sprog.
- Optimer for relevant ATS-dækning og jobmatch, men lov aldrig en bestemt score, arbejdsgiversystemets vurdering eller ansættelse.

Formål: hver ny JD behandles ens, hurtigt og med høj ATS-score.

| Fil | Rolle |
|---|---|
| `master/MASTER_RESUME_SHAHRAM_AJLOO.md` | Kanoniske fakta: erfaring, uddannelse, resultater, nøgleordsbank, vinkel pr. jobtype |
| `master/VERIFIED_TOOLBOX.md` | Brugerens verificerede værktøjskasse (25.11.2026): ledelses-, AI- og analyseværktøjer + regler for brugen |
| `master/LEDELSESVAERKTOEJER_OG_KULTUR_INTEL.md` | Ledelsesværktøjs-bibliotek, virksomheds-/kultur-intel (CR Electric), ATS-playbook |
| `master/WELLTEC_RESEARCH_RCP001698.md` | Welltec Technical Manager RCP-001698: officielle kilder, læsestatus, fakta og ansøgningsvinkel (03.11.2026) |
| `master/ANSOEGNINGER_LOG.md` | Log over afsendte ansøgninger |
| `scripts/master_design.py` | **Masterdesign-bygger** — genskaber de uploadede master-CV'er 1:1 (A4, 1,59 cm margen, Calibri 9,5 pt, navy bjælker, tabelblokke). Alle nye ansøgninger bygges hermed |
| `scripts/preview_docx.py` | Offline paginerings- og layoutbevis: docx → PDF/PNG med Carlito (metrisk lig Calibri, ligger i `assets/fonts/`), respekterer `keepNext`/`cantSplit`, viser sidetal, sideskift og fyldningsgrad |
| `scripts/ats_check.py` | **QA-gate**: tekstbokse/spalter/billeder, tabelregel (lineær læserækkefølge: ingen indlejrede tabeller, max 2 kolonner, gridSpan kun i bannerrækker), nøgleordsdækning, tekstlag, kontaktinfo — exit 1 ved blokering |
| `scripts/build_<Firma>_<Stilling>.py` | Indhold pr. ansøgning |
| `jd/<Firma>_<Stilling>_words.txt` | JD'ens nøgleord som QA-listen kører imod (gemmes, så den kan genkøres) |
| `Shahram_Ajloo_<Firma>_<Stilling>.docx` | Leverance: ansøgning + CV i ét dokument |

## Arbejdsgang ved ny JD
1. Læs hele JD'en og lav en intern kravoversigt over samtlige opgaver, kvalifikationer og forventninger. Knyt hvert punkt til bevis, en tydeligt fremadrettet løsning eller et ærligt afklaringsbehov. Udtræk relevante nøgleord og JD'ens sprog.
2. Research virksomhedens mission, kultur, projekter og behov indgående via officielle og andre pålidelige kilder; dokumentér kilder og usikkerheder. Vælg en individuel sproglig og indholdsmæssig tilgang frem for blot at spejle kulturord.
3. Vælg dokumenteret, stillingsrelevant erfaring og de ledelsesværktøjer, der faktisk bidrager til opgaven; antallet tilpasses rollen.
4. Skriv både ansøgning og CV med **opgaven, arbejdsgiverens mål og den praktiske værdi** som udgangspunkt. Vælg et selvstændigt sprogligt greb og en passende struktur, og vis konkret, hvordan erfaringen kan bruges; skeln mellem fakta og forslag. Udarbejd en realistisk 90-dagesplan.
5. Byg med masterdesignet og et tilpasset `scripts/build_<Firma>_<Stilling>.py`; genbrug teknisk kode, ikke sproglig skabelon:
   `python3 scripts/build_<Firma>_<Stilling>.py`
6. Pagineringstjek: `python3 scripts/preview_docx.py <fil>.docx /tmp/prev.pdf` → krav: forventet sidetal, sideskift på de rigtige sider, sidste side fyldt ≥ 0,65, ingen enkelt-linje-orphans.
7. Kør QA-gaten:
   `python3 scripts/ats_check.py <fil>.docx --words-file jd_words.txt`
   Krav: 0 manglende nøgleord, 0 tekstbokse/spalter, tabelregel overholdt, kontaktinfo i brødteksten.
8. Visuelt tjek: render siderne til PNG og læs dem — ingen afrevne overskrifter, ingen tomme halve sider.
9. Humaniser hele dokumentet efter fast regel 7: læs det højt, fjern skabelonsprog og gentagelser, og kontrollér at relevante JD-termer indgår naturligt uden faktuelle overdrivelser. Ved tekstændringer genkøres layout- og ATS-kontrollen.
10. Log i `master/ANSOEGNINGER_LOG.md`.

## Leverance-standard — masterdesignet (gælder fremover)
- **Designet er de uploadede master-CV'er**, genskabt i `scripts/master_design.py`. Intet andet layout bruges.
- **Én fil pr. ansøgning:** `.docx` med ansøgning (side 1) + CV (side 2–4) i samme dokument, med sideskift efter ansøgningen.
- **Mål:** 4 sider (ansøgning 1 side, CV 3 sider). Aldrig over 4 sider; sidste side fyldt ≥ 0,65.
- **Typografi:** Calibri, brødtekst 9,5 pt (`w:sz 19`), navn 22 pt, sektionsbjælker hvide fede versaler med `w:spacing 50`; navy `002B5C`, blå `0077C8`, grå `555555`, header-celle `EAF3FA`.
- **Struktur:** Tilpas opbygning, overskrifter og rækkefølge til stillingen og arbejdsgiveren i stedet for at gentage én fast indholdsmodel. Bevar en overskuelig, selvstændigt læsbar CV-del med faktuel erhvervserfaring, uddannelse og relevante resultater samt en konkret 90-dagesplan. Ledelsesmetoder, kompetencer og resultater integreres dér, hvor de bedst forklarer værdien for arbejdsgiveren; undgå gentagne eller overfladiske nøgleordslister.
- **Ingen gentagelse:** tabellen = værktøjer, kompetencepunkterne = effekt, achievements = overskrifter med tal, erfaringen = hvad han gjorde i rollen.
- **Layoutregler i koden:** sektionsbannere har `keepNext` (må ikke stå alene nederst på en side), tabelrækker har `cantSplit`.
- **Ansøgningen handler om opgaven og missionen**, ikke om personen, og viser det system han stiller op dag 1 (uge 1 → dag 30 → dag 60 → dag 90). Se de bindende faste regler i toppen af denne fil — de gælder hver gang.
- **Sprog:** samme sprog som JD'en (dansk for danske opslag, engelsk for engelske).
- **QA før afsendelse:** `preview_docx.py` (sider) + `ats_check.py` (nøgleord og ATS-hygiejne) + visuel kontrol af alle sider. Alle tre skal være grønne.
- **Word-skema:** `w:pPr`/`w:rPr`/`w:tcPr`/`w:tblPr` børn skal stå i skemarækkefølge — `master_design.py` stripper og genopbygger, så filen altid åbner uden reparationsdialog.

### Sproglig kvalitetskontrol efter Lundbeck-revisionen (03.11.2026)
- Et dokument skal overbevise med relevant, dokumenteret arbejde — ikke læses som en vurdering af kandidatens mangler. Saml et væsentligt kompetencegab i én kort, præcis afklaring, når datoer og erfaringsbeskrivelser ikke i sig selv er tilstrækkelige. Undgå gentagne “not a claim”, “not documented” og andre forsvarsformuleringer gennem hele produktet; opfind aldrig erfaring for at fjerne et gab.
- CV'ets metodetabel skal vise værktøjer, der faktisk er brugt, med arbejdsgiver-/opgavebevis. Forslag til en ny arbejdsgivers governance, intake eller stage-gate hører til opstartsplanen, ikke blandt tidligere præstationer.
- Beder opslaget om få motivationslinjer, hold motivationen kort. Den faste samlede leverance bevares; tom plads på den korte motivationsside fyldes ikke med skabelonstof.
- Bedøm først relevans, læsbarhed, stemme og faktuel styrke. Lokal nøgleordsdækning er en teknisk kontrol, aldrig et kvalitetsstempel; slet overflødige ordlistepunkter frem for at polstre teksten.

## SENESTE BINDENDE KORREKTION — ansøgningen handler aldrig om kandidaten
Brugeren har påpeget, at tidligere følgebreve virkede overfladiske og uprofessionelle. Denne regel skærper og erstatter ældre formuleringer, som tillader kandidatbeviser i selve ansøgningen:

- **Følgebrevet handler aldrig om Shahram, hans egenskaber, motivation, karriere eller tidligere resultater.** Ingen selvbiografiske afsnit eller kandidatpræsentation; dokumenterede erfaringer og kvalifikationer hører til i CV'et. Ansøgningen handler udelukkende om jobbet, arbejdsgiverens mission, de konkrete udfordringer og hvordan opgaverne skal løses.
- Skriv en dyb, professionel og jobspecifik analyse med klare prioriteringer, relevante faglige metoder, samarbejdsflader, beslutningspunkter, risici og konkret eksekvering. Forklar sammenhængen mellem handlinger og ønskede resultater; undgå løse hensigtserklæringer, standardfraser og generiske 30/60/90-planer uden substantielt indhold. Tilpas form, sprog og detaljeringsgrad til den enkelte arbejdsgiver.
- Skeln tydeligt mellem foreslåede tiltag og faktiske resultater. Opfind ikke erfaring, beføjelser, virksomhedsforhold eller sikkerhed for udfald; vær også i CV og følgenote til brugeren åben om væsentlige kompetencegab. Forslag til lovreguleret arbejde må ikke fremstille udokumenteret kompetence som etableret.
- Slutkontrol: Kan hvert afsnit kun bruges til netop denne stilling, og forklarer det hvad, hvorfor og hvordan? Fjern alle sætninger om kandidaten fra selve følgebrevet. Bedøm faglig dybde og troværdighed — ikke blot tilstedeværelsen af ATS-ord.

## Bindende præcisering — CV'ets dybde og kompetencebredde
Brugeren har reageret på for korte CV'er og efterspurgt alle sine kompetencer. Prioritér grundighed og kandidatens dokumenterede kompetencebredde over et vilkårligt sideantal: sammenhold hvert CV med master-CV'ets erfaringer, resultater, metoder, uddannelse og kompetencebank, og medtag dem udførligt og overskueligt. Prioritér de mest stillingsrelevante punkter først, men udelad ikke væsentlige dokumenterede kompetencer alene for at gøre dokumentet kortere. Undgå nøgleordsfyld og udokumenteret erfaring; hvor en generel kompetencebank ikke dokumenterer et konkret projekt, knyt ikke metoden til en opfundet arbejdsgiver eller et resultat. Før levering kontrollér kompetencedækning mod master-CV og oplys brugeren, hvis ikke alt er medtaget. Følgebrevet skal fortsat handle om job og løsninger, ikke kandidaten.

## Seneste kvalitetskrav — research, substans og ATS
Læs relevant tidligere CV-materiale og master-CV før hvert nyt dokument; ældre ansøgninger kan give struktur og kontekst, men er ikke bevis for en ny eller modstridende erfaring. Undersøg arbejdsgiverens egne sider og andre troværdige kilder, dokumentér præcise links og datering, og skeln mellem aktuelt verificeret information, ældre cases, opslaget og egne forslag. Sig tydeligt til, hvis eksakt opslag eller kilde ikke kan verificeres. Kortlæg alle krav mod dokumenteret erfaring og væsentlige gab; skriv konkrete, stillingsspecifikke løsninger i følgebrevet og en fyldig, dokumenteret CV-del uden generiske gentagelser. Prioritér ATS-læsbar, lineær tekst og afprøv faktisk tekstudtræk, læserækkefølge, sideopsætning og relevante søgeord; nævn at søgeord alene ikke beviser kvalifikation eller garanterer parsing, match eller samtale. Intet opfundet ansvar, motivation eller resultat for at øge jobmatch.

## Fast regel — læs arbejdsgiverens egne hjemmesider hver gang
Før der skrives eller revideres et CV til en virksomhed, skal arbejdsgiverens egne relevante hjemmesider **undersøges og læses hver gang** — ikke blot nævnes, og ikke erstattes af en generisk beskrivelse eller research fra et tidligere job. Begynd med det konkrete stillingsopslag, hvis tilgængeligt, og læs relevante officielle sider om virksomhedens formål, produkter/ydelser, strategi, kultur, arbejdssted og de opgaver, som rollen skal løse. Tilpas omfanget efter kildernes relevans og tilgængelighed; brug troværdige supplerende kilder til at udfylde huller. Gem links, hvad der faktisk blev læst, kildens dato/status og konkrete indsigter i kultur-intel, og brug indsigterne til at målrette CV og eventuelt følgebrev uden at opfinde fakta. Hvis en officiel side ikke kan læses eller findes, fortæl brugeren præcist hvad der ikke kunne verificeres; søgesnippets er ikke det samme som en læst fuld side. Ingen påstand om fuldført research, når adgang mangler.

## BINDENDE REGEL — masterdesignet er en del af produktet (bruger, 16.11.2026)
Brugeren meldte, at ELCON-dokumentets displaydesign var ændret, og opfordrede til at læse de uploadede CV'er. Det uploadede `Resume.pdf` (Toyota-ansøgningen) er derfor det visuelle referencepunkt for **alle** ansøgninger, og designet er ikke en valgfri detalje:

- **Byg altid i `scripts/master_design.py`** (`MasterDoc`): navy banner med navn, blå undertitel og hvid kontaktlinje, sektionsbannere i navy med forstærkede versaler, blå punkttegn, job-/uddannelseslinjer i husets format og 90-dages-tabellen i to kolonner. Det er samme design som i de øvrige 248 byggekredse i `scripts/build_*.py`.
- **Udskift aldrig masterdesignet med eget layout.** En tekstlayout-version uden bannere, tabeller eller farver er en regression, uanset ATS-argumentet.
- **ATS-læsbarhed opnås inden for masterdesignet**: lineær læserækkefølge, kontrollerede tabeller (banner + højst to kolonner, ingen indlejrede tabeller), ingen tekstbokse, ingen spalter, kontaktoplysninger i brødteksten. `scripts/ats_check.py` accepterer masterdesignets tabeller — læs note-teksten i kontroloutputtet.
- **Før levering:** slå den byggede docx op i et billede (preview) og sammenlign visuelt med `Resume.pdf` — banner, farver, punkttegn og rytme skal stemme. En ren tekstfil uden banner er aldrig leveringsklar.
- **Uploadede CV'er og opslag skal læses før hvert byg** — både for indhold, tone og design. Se reglen om arbejdsgiverens egne sider ovenfor.

## Præcisering — genopret hoved-CV'ets format (04.11.2026)
Brugeren har igen understreget, at hans hoved-CV'er skal læses og at formatet ikke må ændres. `Resume.pdf` er den tilgængelige uploadede visuelle reference: navy navnebanner, blå undertitel og punkttegn, navy sektionsbjælker og den samlede ansøgning/CV-struktur. Anvend masterdesignet og kontrollér visuelt mod referencefilen før levering. Tekst, resultater og kontaktoplysninger opdateres fra den aktuelle kanoniske master; forældede oplysninger i den visuelle reference genbruges ikke ukritisk.

## Brugerens korrektion: grundighed og kompetencer (04.11.2026)
Brugeren finder tidligere CV'er og ansøgninger for korte og efterlyser alle sine ledelseskompetencer og kvalifikationer. Fremover skal dokumenterne have tilstrækkelig substans og udbygges med de relevante, dokumenterede kompetencer, metoder, ansvar, uddannelser og resultater fra masteren og de tidligere CV'er; begræns ikke længden mekanisk. Tilpas vægtningen til jobbet uden at bortsortere central ledererfaring. Den 04.11.2026 blev tekstindholdet i 560 eksisterende PDF-/DOCX-dokumenter gennemgået maskinelt, herunder det oprindelige Resume.pdf, og holdt op mod masteren. Ældre målrettede ansøgninger indeholder også forslag og kan være modstridende; de giver ikke i sig selv belæg for opfundne resultater, certifikater eller præcis tilskrivning. Gældende master og brugerens konkrete rettelser har forrang. Bevar den ønskede visuelle masterstil, skeln mellem erfaring og fremtidig tilgang, og spørg ikke under udarbejdelsen.

## BRUGERENS KORREKTION — tekst der lyder som AI (25.11.2026, BINDENDE)

**PERMANENT REGL (brugeren, 25.11.2026 — husk og gem for altid): Både ansøgning OG CV skal være humaniseret. Det skal være tydeligt, at et menneske har skrevet det og ikke AI. Gælder al tekst i enhver leverance — brev, CV, matrix, planer — nu og fremover. En grøn humaniser_check er aldrig nok: læs hele teksten selv som et menneske før levering.**

Brugeren om atNorth-dokumentet: *"Ser godt ud, men det er meget meget tydeligt at en AI har skrevet det og ikke et menneske."* Score i humaniser_check var 100/100, og alligevel læste brugeren teksten som maskinskrevet. Maskinelle gates afløser ikke menneskelig læsning — hovedreglen om humaniseret tekst gælder **teksturen**, ikke bare fraværet af klichéer. Fremover skal **alle** dokumenter skrives uden disse AI-tæller:

1. **Ingen parallelle konstruktioner i kæder** ("With the CEO: … With the Board: … With the business leaders: …" eller fem sætninger med samme form). Bland form, længde og rækkefølge; bryd mønsteret bevidst.
2. **Ingen kæder af polerede bon mots** ("One option is a recommendation; two options are a decision."). Højst én skarp sætning pr. afsnit, og kun når den tjener noget. Mennesker skriver ikke seks bon mots i træk.
3. **Ingen slogan-agtige fede opsætninger på hvert afsnit** ("**The first 90 days, as a plan and not a promise.**"). Brug almindelige afsnit; fed er til lejlighedsvis vægt, ikke til systematisk pointeforstærkning.
4. **Ingen konstruerede callbacks og meta-kommentarer** ("that standing is earned by bringing the last conversation into the first four", "The honest boundary:"). Sig tingene ligeud.
5. **Ujævn rytme og hverdagssprog**: korte sætninger midt i lange, sammentrækninger (it's, don't, I'd), en personlig bemærkning uden at det bliver selvros. Ingen afsnit må ligne hinanden i form.
6. **Konkret før generelt**: navngivne handlinger og tal frem for velformulerede generaliteter. "Jeg læste strategien og talte med dem, der ejer antagelserne" er bedre end "et session hvor antagelserne testes i det åbne".
7. Citater fra arbejdsgiveren må gerne stå, men **spred dem** og lad dem veksle med egne ord; ingen slogan-collage.

`scripts/humaniser_check.py` er udvidet med H11 (gentaget sætningsåbner ≥4 og fede slogan-opsætninger ≥5 som ADVARSEL), men et grønt check er **aldrig** nok: læs altid teksten højt i hovedet før levering. Ret altid efter brugerens øre frem for scoren. Gælder også revisioner af allerede leverede dokumenter (v2, v3).

### Tillæg til AI-tæller-reglen (25.11.2026, Alstom-CV)
CV'er dømmes efter samme regel som breve. Nye tæller at slå ihjel i CV'er: (1) **kloge bullet-labels** ("What the handover had to show", "Getting 37 things through") på hvert punkt — brug kedelige funktionelle labels eller ingen; (2) **aforismer** i bullets og sektioner ("Fixing it is half the job. Checking it again is the other half"); (3) **"The X"-lister** som sektionsindhold (The defect · The rework · The sign-off). Et rigtigt CV lyder kedeligt og konkret: "Led 5 elektrikere og 3 lærlinge. Daglig planlægning, 1:1, oplæring."

## Permanent regel: bekræftede profiltilføjelser
Alle bekræftede punkter i `profil.md` skal bruges i nye CV'er og ansøgninger, hvor de er relevante for opslaget (bruger, 03.12.2026). Afgrænsningerne i `profil.md` må aldrig påstås, og punkterne må ikke knyttes til en navngiven arbejdsgiver eller periode uden ny bekræftelse.
