# COWI — High Voltage Specialist, req. 62070 — 29.11.2026

## Opslaget

- **Virksomhed:** COWI — rådgivende ingeniørvirksomhed, 7.500+ medarbejdere, primært Norden,
  Storbritannien, Nordamerika og Indien. Arbejder med energi-, arkitektur-, miljø- og
  infrastrukturprojekter, bl.a. kritisk energiinfrastruktur i Danmark.
- **Stilling:** **High Voltage Specialist**, req. **62070**. Fuldtid, fast.
- **Lokationer:** **Aalborg, Aarhus, Lyngby eller Vejle** — fire kontorer at vælge mellem.
- **Kontakt:** Head of Power Systems and Wind, **David Victor Tackie, dvta@cowi.com**.
- **Frist:** **28. december 2026**. Ansøgning via career55.sapsf.eu.

### ⚠️ Opslaget kræver KUN CV
> *"All you need to include in your application is your CV – no photo or application letter."*

Derfor er dokumentet et **sekundært CV uden brev**: profil, løst-opgaver, erfaring,
uddannelse, kompetencer, sprog og kravmatrix. **Ingen 30-60-90-dagesplan** — den hører til i et
brev, og COWI har udtrykkeligt frabedt sig et. Ingen foto.

### ⚠️ Sproget er ENGELSK
Opslaget er på engelsk, og de to tidligere COWI-ansøgninger (req. 61798 og 61899) blev også
bygget på engelsk. Dokumentet er derfor **engelsk**, kontrolleret med
`language_check --lang en`.

Jeg byggede det først på dansk efter det generelle "dokument på opslagets sprog"-princip, og
**sproggaten fangede det**: 17 engelske ord i et dokument, der skulle være DA, fordi
kulturfraserne nødvendigvis må citeres ordret på engelsk. Det er samme fælde som blandet
sprog i det hele taget: **man kan ikke citere en engelsk arbejdsgiver ordret ind i et dansk
dokument uden at dokumentet bliver blandet.** Løsningen var at vende dokumentet til engelsk,
ikke at fjerne citaterne.

**Dansk er stadig nødvendigt i dokumentet** — "Professional proficiency in English and Danish" er et
krav, og det dokumenteres i sprogafsnittet og i matrixen.

## Opgaver (opslagets seks punkter)

1. Specialist i **primært højspændingsudstyr og højspændingsanlæg**; bidrage til
   specialistteamet med **standarder, tekniske krav og designretningslinjer** samt
   **detaljeret design** af højspændingsanlæg.
2. **Gennemgå og vurdere teknisk dokumentation**, herunder leverandørdokumentation og datablade.
3. Deltage i **tekniske afklaringer** og vurdere mulige tekniske løsninger.
4. Bidrage til **udbudsdokumentation og tekniske specifikationer**.
5. Støtte projekter med rådgivning om **funktionskrav, grænseflader og tekniske løsninger**.
6. **Koordinere med andre ingeniørdiscipliner**: anlæg, HV-kabler, luftledninger og automation,
   herunder **kontrol- og beskyttelsessystemer**.

### Krav
- Høj teknisk ekspertise i højspændingsanlæg og primærudstyr, understøttet af solid
  ingeniørerfaring.
- Kendskab til **relevant dansk lovgivning og IEC/EN-standarder** for primærudstyr og
  højspændingsanlæg.
- Erfaring med **tværfagligt samarbejde**.
- **Professionel engelsk og dansk.**
- Personligt: samarbejdende, leverer det, der loves, nysgerrig og ikke fastlåst.

## Match — og hvad der ikke er dækket

| Krav | Dækning | Grundlag |
|---|---|---|
| Primærudstyr og HV-anlæg | **Stærk (generel)** | Bekræftet: MV/HV-kabler, transformere, koblingsanlæg, beskyttelsesrelæer/-systemer, RTU/SCADA, jording/potentialudligning, overspændings-/lynbeskyttelse samt design af hele eller dele af MV/HV-stationer |
| Standarder, krav, designretningslinjer | **Dækket** | IEC 61936 og EN 50522 anvendt i praksis; DS/HD 60364, SB-vejledning, Installationsbekendtgørelsen omsat til krav |
| Detaljeret design af HV-anlæg | **Dækket** | MV/HV-stationer, AutoCAD, SEE, EPLAN |
| Leverandørdokumentation og datablade | **Stærk** | Vurderet i entrepriser og CAPEX-projekter; AB18/ABT 18, afleveringspakker |
| Tekniske afklaringer | **Stærk** | 37 CAPEX- og 11 samtidige anlægsprojekter |
| Udbud og tekniske specifikationer | **Stærk** | Ventek-Air og ELOHVAC, eget P&L |
| Rådgivning om funktionskrav og grænseflader | **Dækket** | Tværfaglig koordinering el/mekanik/ventilation/styring |
| Tværfaglig koordinering | **Stærk** | 25 specialister, 14-mands entrepriseteam |
| Dansk lovgivning + IEC/EN | **Stærk** | Elautorisation LV/MV/HV, maj 2023 |
| Engelsk og dansk | **Stærk** | Dansk modersmål, engelsk professionelt |

### Ærlige huller, der står i dokumentet
- **Primærudstyrserfaringen er bekræftet i generelle termer** — ingen navngivne anlæg, projekter,
  arbejdsgivere eller perioder. Dokumentet skriver "the broad experience" og opfinder intet.
- **AIS, GIS, offshore og turnkey**: bekræftet for **nogle** af typerne, men ikke hvilke. Derfor
  står der **"some of the types, not all of them"** — aldrig en bestemt type.
- **Rådgivende rolle er ikke en tidligere ansættelse.** Kandidaten kommer fra drift, entreprise,
  commissioning og eget selskab. Det står som et **skift i rolle**, ikke som erfaring.
- **Luftledninger er ikke dokumenteret** — kun HV-kabler og automation. Står ligeud i matrixen.
- **PowerFactory, ETAP, PSCAD og Primtech er ikke anvendt.** Nævnt eksplicit som ikke anvendt.
- **Lokation:** opslaget har fire kontorer. Dokumentet siger, at han er åben for at drøfte,
  hvilket kontor der passer, og at han **ikke** har antaget flytning for denne ansøgning.
  (I modsætning til MES/Brande, hvor flytning er bekræftet og skrevet som plan.)

## Stil

- **Register #475: "The primary component"** — primærudstyr, specifikation, leverandørdata,
  grænseflade, dokumentation, standard.
- **Åbning: DU** — en specifikation er kun så god som den, der har skullet levere på den.
- **Struktur: "The standard, the documentation and the interfaces"**.
- `style_guard`: **3/3 skift** mod #474 (MES). Sprog: engelsk.

## Gates (endeligt byg)

| Gate | Resultat |
|---|---|
| `policy_check` | ✓ MATRIX 18 rækker (17 krav), **DYBDE 17/17**, **KULTUR 15/15 (100 %)** |
| `ats_check` | **60 nøgleord, 0 mangler** |
| `humaniser_check` | **100/100**, ingen blokeringer, ingen advarsler |
| `language_check --lang en` | ✓ bestået, 0 danske ord i blandet tekst |
| `page_audit` | **3 sider**, fyldning sidste side **0,59** |
| **tekst-scanning** | **"el-installatør"/"elinstallatør": `False`** |
| `style_guard` | **3/3** |

## Rettelser undervejs — og hvad de lærte

1. **KULTUR 0/15 → 15/15.** Jeg troede, at det var nok at *begynde* fraserne ("Review and assess
   technical documentation…"). **Gaten kræver dem ordret og fuldt ud.** Den lærte lektie er
   vigtig: en forkortet frase ser rigtig ud for et menneske og tæller nul for gaten.
2. **Dansk → engelsk.** Sproggaten fangede 17 engelske ord i et dansk dokument. At citere COWI
   ordret ind i et dansk dokument **gør dokumentet blandet, uanset hvor korrekt citatet er**.
   Dokumentet skulle vendes, ikke citaterne fjernes.
3. **"chartered maskinmester" er ikke en dansk titel.** "Chartered" betyder britisk
   professionsgodkendelse og er misvisende på engelsk. Rettet til **"authorised maskinmester"**
   med den danske autorisation som forklaring.
4. **"Maaloev" var en nødløsning**, der blev stående. Dansk ortografi i engelsk tekst er korrekt
   og går gennem EN-gaten: **Måløv**.
5. **"Experience" x4 som sætningsåbner** — humaniseringsgaten fangede det som parallelisme.
   Fire sætninger omskrevet til "Practical work with…", "AIS, GIS… are covered…", "Working
   across disciplines".
6. **Em dash i matrixceller** tæller som H2-overtrædelse, også når det er en tabel, ikke en
   overskrift.
7. **"The experience" i flertal gav en sprogfejl**: en blog overskrift-agtig sætning, der ikke
   betød noget. Manuel læsning fangede den; ingen gate gør.

## Åbne spørgsmål til brugeren

1. **Kontoret.** Aalborg, Aarhus, Lyngby eller Vejle? Dokumentet siger "åben for at drøfte" og
   antager ikke flytning. Vil du pege på ét kontor, bliver CV'et skarpere.
2. **AIS/GIS/offshore/turnkey.** Du har bekræftet erfaring med *nogle* af dem. Hvis du vil sige
   hvilke, kan CV'et skrive det konkret i stedet for "some of the types".
3. **Primærudstyret.** Erfaringen er bekræftet i generelle termer. Hvis der er et anlæg eller en
   opgavetype, du må navngive, bliver den stærkeste sektion mærkbart stærkere.
4. **David Victor Tackie** (dvta@cowi.com) er faglig kontakt, ikke rekrutterer. Et spørgsmål om
   kontorplacering og teamets sammensætning ville være en naturlig anledning.
