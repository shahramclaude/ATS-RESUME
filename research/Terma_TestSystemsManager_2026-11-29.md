# Terma A/S · Test Systems Manager, Space Electronics

**Kilde:** opslaget, indsendt af brugeren 29.11.2026. Ansøgning **kun** via terma.com. Resume påkrævet, brev valgfrit (dokumentet har både CV og brev i masterdesignet).
**Kontakt:** intet navn i opslaget, kun Hiring Manager på **kp@terma.com**. Brevet er adresseret "Dear Hiring Manager", samme form som Terma Quality Manager 26.11.2026.
**Arbejdssted:** **ikke angivet** i opslaget. Dokumentet skriver Lystrup, fordi det er Termas HQ og der, hvor space-elektronik produceres. Det står også som spørgsmål i "QUESTIONS FOR THE CONVERSATION" — samme behandling som ved Maintenance & Tooling Manager 05.11.2026.
**Frist:** ingen. "Applications will be processed continuously", så ansøgningen skal sendes med det samme.
**Team:** 45-55 ingenører, teknikere og fysikere. Opgaven er overvejende teknisk ledelse og design af testsystemer, resten people leadership.

## De tre hårde krav der ikke er dækket

Brugeren blev spurgt før byg (reglen i `master/README.md`), fordi kravene er formelle og reelt ikke opfyldt:

1. **"A degree in Electronics Engineering or a similar relevant engineering discipline."** Kanon har B.Tech (EQF6) teknologiledelse og maskinteknik, EQF6 el- og maskinteknisk design og elautoriseret maskinmester (LV/MV/HV). Det er tungt på el og maskin, ikke på elektronik. Matrixrækken siger det direkte.
2. **"Experience working with hardware and software test systems in a development, production, or verification environment."** Kanon har FAT/SAT, IQ/OQ/PQ, loop checks, funktionstest og idriftsættelse af anlæg samt SCADA/PLC-drift på Biofos. Det er verifikation af udstyr og anlæg, ikke testsystemer for rum-elektronik.
3. **Rumfart og space-elektronik:** ingen erfaring i kanon. ECSS og space qualification flow nævnes som noget, der skal læres.

## Sikkerhedsgodkendelsen — den vigtigste åbne risiko

Opslaget kræver, at ansøgeren kan godkendes af **Forsvarets Efterretningstjeneste (DDIS)**, og at alle voksne i husstanden ikke udgør en risiko. Konkret kræves ophold i **NATO/EU/MISWG-lande de sidste 7 år**, kun afbrudt af ophold under 6 måneder, og ingen alvorlig kriminalitet.

**Brugerens valg 29.11.2026:** *"Byg ansøgningen, nævn godkendelsen åbent."*

**Sådan er det skrevet:**
- Brevet siger: klar til at gå gennem processen, husstanden er familien, ren straffeattest, **dansk permanent opholdstilladelse og bopæl/arbejde i Danmark siden 2010**.
- Brevet siger **ikke**, at godkendelsen er i hus. "A vetting is not something I have before, so an outcome is not something I can promise."
- Opholdshistorikken de sidste syv år er henvist til selve vurderingen: "My actual travel history for the last seven years is a question for the vetting itself, and I will document it fully and truthfully."
- **Iransk statsborgerskab er IKKE nævnt i brevet.** Det følger den bindende praksis fra 26.11.2026 (Terma Quality Manager): statsborgerskab nævnes ikke i brevet medmindre brugeren beder om det, men nævnes altid i rapportens tjekpunkter.

**TJEKPUNKTER TIL BRUGEREN — disse skal han selv afklare, før han sender:**
1. **Har han opholdt sig uden for NATO/EU/MISWG i mere end 6 måneder inden for de sidste 7 år?** Hvis ja, er det et formelt afslagsgrundlag, og ansøgningen bør ikke sendes uden at han ved det.
2. **Er alle voksne i husstanden danske/EU-borgere uden de samme forhold?** Kravet omfatter hele husstanden, ikke kun ansøgeren.
3. **Statsborgerskab:** iransk statsborger med dansk permanent opholdstilladelse. FE vurderer selv; dokumentet påstår hverken det ene eller det andet udfald. Det kan være en reel hindring, og det skal siges til brugeren, ikke skjules i dokumentet.
4. **Straffeattest:** dokumentet siger "no criminal record". Hvis det ikke er korrekt, skal formuleringen ændres.

## Brugerens andet svar 29.11.2026

*"Ja, jeg har lavet verifikation og test af udstyr."* Brugt som praksis gennem de dokumenterede FAT/SAT-, IQ/OQ/PQ- og idriftsættelsesforløb, som allerede står i kanon. Der er **ikke** opfundet nye projekter, kunder eller udstyrstyper.

## Fakta fra kanon, som dokumentet bygger på

- 37 samtidige CAPEX-projekter, 2-10 mio. kr., Novo Nordisk nov. 2022 til jul. 2024; 25 specialister; nul kritiske fund; SAP ERP; 40 % lavere energikost via PDCA.
- 11 samtidige entrepriser, Ventek-Air 2022, team på 14.
- Fuldt P&L i ELOHVAC 2023-2026, 5 elektrikere + 3 lærlinge, daglig planlægning, 1:1 og MUS.
- Data Power: afdeling 4-10, matrixledelse, AI-værktøjer med over 40 % gevinst.
- Biofos/Lynetten 2017-2022: SCADA/PLC i 24/7 drift, LOTO, APV, 5S/PDCA.
- Uddannelse: B.Tech EQF6 2017-2022 (GPA 7,6/12), EQF6 2000-2003, elautorisation maj 2023, PRINCE2.
- Ledelsesværktøjer fra `VERIFIED_TOOLBOX.md`: Situational Leadership, GROW, SBI, MUS/GRUS.
- Flytning: **"kan flytte, hvis jobbet er det rigtige"** — ikke en adresse i Aarhus.

## Stil

`style_guard.py --register "The team is the instrument" --opening F --structure "Architecture, verification, non-conformance, people"` → **3/3** mod #460.
Registeret er verifikationens logik: et testsystem dømmes på den første fejl, det overser. Åbning F er konsekvensen, der viser sig et helt andet sted og et helt andet tidspunkt (satellitten, der ikke kan repareres).
**Mod Terma Quality Manager 26.11.2026 (#431, register "Mission-critical quality", åbning BG):** intet genbrugt. Mod Terma Maintenance & Tooling 05.11.2026: intet genbrugt.

## Gates

- policy_check: 14/14 krav med dokumentation, matrix 15 rækker, dybde 14/14 over 110 tegn.
- kultur: 7/7 ordret, 100 %.
- humaniser_check: 100/100, 0 em dash.
- ATS: 73 nøgleord, 0 manglende, 0 blokeringer.
- language_check `--lang en`: 0 danske ord.
- Layout: 4 sider, 84 / 94 / 91 / 93 %.

## Åbent til brugeren

1. **Sikkerhedsgodkendelsen er den reelle risiko, ikke fagligheden.** De fire tjekpunkter ovenfor skal han svare på, før ansøgningen sendes.
2. **Match:** ærligt estimat ca. 45-50 %. People leadership, verifikationsdisciplin, non-conformance og stakeholderarbejde er stærkt dokumenteret; elektronikuddannelse, testsystemer og rumdomænet mangler.
3. **Løn** er ikke oplyst. Personalegoder er beskrevet: 10 % pension, sundheds- og forsikringspakke, internet, massageordning, op til to dage hjemme.
