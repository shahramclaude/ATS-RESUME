# Netto (Salling Group) — Serviceleder, Allerød

Research note, 29.11.2026. Kilder: opslaget som brugeren indsatte i samtalen, de fire svar brugeren
gav i `ask_user` 29.11.2026, og kandidatens master-filer. Der er **ikke** hentet eksterne sider ind;
alt om Netto nedenfor stammer fra opslaget selv.

## 1. Opslaget i korte træk

- **Stilling:** serviceleder i Netto, Allerød (3450). Ansøgning online, løbende samtaler, **ingen
  frist** ("søg allerede i dag").
- **Kerneopgaver:** daglig ledelse og motivation af medarbejdere; høj kundeservice og en butik, der
  altid fremstår indbydende; udarbejde vagtplaner og følge op på lønbudget; oplæring og træning af
  nye kolleger; stedfortræder for butikschefen ved behov.
- **Krav:** erfaring med personaleledelse; struktureret og tydelig kommunikation; engagement i
  trivsel og kundeoplevelser; samarbejde i et lederteam med butikschef og driftsleder.
- **Rollen som leder:** synlig og nærværende, til stede på forskellige tidspunkter af butikkens
  åbningstid; går forrest som eksempel; bygger kultur med samarbejde, ansvarlighed og fælles succes;
  sikrer rette bemanding; udvikler kolleger; kunden i centrum.
- **Tilbud:** akademiuddannelse og lederuddannelse, konkurrencedygtig løn, pension og bonus, PFA
  sundhedsforsikring, personalegoder i Salling-koncernen, feriehuse, 35 % rabatordninger.
- **Netto-ånden:** sammenhold, engagement og fællesskab — beskrevet som "den hjælpende hånd", "smilet
  der stadig sidder fast efter en lang dag" og "løftet i flok". Medarbejdere skal føle sig respekteret
  og opleve, at deres indsats er højt værdsat.

## 2. Brugerens fire svar (29.11.2026) og hvordan de er brugt

| Spørgsmål | Svar | Brug i dokumentet |
|---|---|---|
| Butiks-/detailerfaring | **Kort** butikserfaring (uden arbejdsgiver og periode) | Skrevet som "kort butikserfaring" og "ikke butiksmand af baggrund". Aldrig som en butikskarriere, og ingen opdigtede år. |
| Vagtplaner og lønbudget | **Ja, fast** | Bærer matrix-rækkerne om vagtplaner og lønbudget med dokumenterede eksempler: 12 mekanikere i ARJ, døgnbemanding på Biofos, 5+3 i eget selskab, fuldt P&L i to virksomheder. |
| Kundeservice | **Direkte** kundekontakt i drift | Skrevet som mere end femten års direkte kundekontakt: akutte udkald, serviceaftaler med responstid, fejl og reklamationer. Ikke kun B2B. |
| Niveau / brancheskift | **Ja, søg den** | Dokumentet siger åbent, at stillingen ligger et skridt tilbage fra direktørniveau, og at det er et bevidst valg — ikke en nødløsning, og ikke noget der ties ihjel. |

## 3. Hvad der står som ærlig grænse i dokumentet

- **Butikserfaringen er kort** og uden periode. Der er ingen detailkarriere bag profilen.
- **Kasse, vareopfyldning og butiksøkonomi** i Netto-skala er ikke dokumenteret som erfaring; dag 30,
  60 og 90 handler om at lære det.
- **Lønbudget** er fulgt op i eget selskab og i AI-afdelingen, ikke i en butik.
- **Niveauet:** teknisk direktør og CTO med P&L er over serviceleder-niveauet. Det er sagt direkte i
  brevet som et valg, fordi det ellers ville være det første, en butikschef tænkte på.

## 4. Stilvalg (style_guard 3/3 mod #468)

- **Register:** "Skiftet før dørene åbner" — det konkrete arbejde, der ligger før kunden kommer ind.
- **Åbning:** DP. Klokken otte står butikken klar, og det er ikke tilfældigt: nogen har lagt
  vagtplanen, talt med den kollega der kører på syvende dag og ryddet op efter i går.
- **Struktur:** "Gulvet, vagten og menneskene" — butikken og kunden, bemanding og drift, ledelse og
  trivsel.
- **Sprog:** dansk, fordi opslaget er dansk og Netto er en dansk kæde.

## 5. Gates (endeligt dokument)

- policy_check: MATRIX 20 rækker (19 krav), DYBDE 19/19, KULTUR 10/10 (100 %), HUMANISERING
  100/100, policy "jobbet først" opfyldt.
- ats_check: 57 nøgleord, 0 mangler.
- language_check --lang da: bestået.
- humaniser_check: ingen blokeringer, ingen advarsler.
- page_audit: 4 sider, fyldning 0,56 / 0,86 / 0,88 / 0,19.
- style_guard: 3/3 skift mod #468 (kørt korrekt mod registeret uden #469's egen række).

## 6. Rettelser undervejs

- **Fire em dashes blokerede** i første build (H2). Alle erstattet af komma eller ny sætning.
- **"Det er ikke" x3 som sætningsåbner** (H6) og **"Daglig" x4** (H11). Omskrevet til bl.a. "Ikke som
  en nødløsning, men …", "Møder skaber ikke forskellen" og "Ledelse i hverdagen".
- **Kultur 1/10 → 10/10:** Netto-ånden skal stå ordret, så den fik sin egen paragraf i brevet frem for
  at være spredt som løse ord.
- **"arbjede" → "arbejde"** i åbningen (slåfejl, fanget ved læsning).
- **Sproglig gennemlæsning 29.11.2026 (efter brugerens spørgsmål) fandt og rettede 24 fejl.** De vigtigste:
  en matrixsætning var brudt i stykker ("Møder skaber ikke forskellen; det forskellen, men at…"), "korte
  formænd" stod i stedet for "korte, klare beskeder", "har bemanderet" for "har lagt bemandingen", "lede
  med mennesker og en butik", "et spørgsmål om, om der er tid", dobbelt "med" i profilafsnittet, komma-
  splice i profilen ("…af baggrund, søger stillingen") og en gentaget pendlingssætning i spørgsmålene.
  Desuden "dagligt" → "hver dag" tre steder, "Fast 1:1" → "Faste 1:1-samtaler", "arbejdet med
  kundeservice som en del af den daglige drift" → "som en del af driften", "et slide" → "en præsentation",
  og "alle tre ledere i huset" → "butikschef, driftsleder og serviceleder".
- **To rettelser blev rullet tilbage**, fordi de brød gates: kommaer inde i kulturudtrykket "smilet der
  stadig sidder fast efter en lang dag" (KULTUR faldt til 9/10), og fjernelse af "Sammenhold, engagement
  og fællesskab" (ATS manglede "engagement" og "fællesskab"). Kulturudtryk skal stå helt ordret, og
  nøgleord skal stå som løse ord et sted i teksten.
- **Fire sider, ikke tre.** Sidste side er 19 % fyldt. Det blev forsøgt med smallere tabeller,
  sammenslåede sektioner og kortere matrixrækker, men "DE FØRSTE 90 DAGE"-tabellen kan ikke splittes,
  så den flytter sig samlet. Fire sider er accepteret som formatet for denne ansøgning.

## 7. Hvad der stadig kræver brugeren

- Om butikserfaringen skal have arbejdsgiver og periode på et senere tidspunkt. Nu står den som
  "kort" uden navn, præcis som brugeren svarede.
- Om der skal søges direkte via opslagets online-knap, eller om der er en lokal butikschef, der bør
  kontaktes først.
- Om de fire svar skal gemmes i `profil.md` sammen med de tidligere stillingers.
