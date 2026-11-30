# Energinet — OT-ingeniør til kritisk infrastruktur (Gastransmission), Ballerup

Research note, 29.11.2026. Kilder: opslaget som brugeren indsatte i samtalen, brugerens fire svar
29.11.2026, og kandidatens master-filer. Der er **ikke** hentet eksterne sider ind; alt om Energinet
nedenfor stammer fra opslaget selv.

## 1. Opslaget i korte træk

- **Stilling:** OT-ingeniør i Asset Engineering, Energinet Gastransmission, arbejdssted **Ballerup**.
  Fleksibel arbejdstilrettelæggelse og hjemmearbejde; cirka **2-3 rejsedage om måneden** til
  projektsites og andre Energinet-kontorer.
- **Kernen i rollen:** skabe "et retvisende teknisk overblik og et kvalificeret grundlag for
  beslutninger" om sårbarheder, patching og tekniske sikkerhedskrav. Følge CVE'er og
  leverandørmeddelelser, vurdere deres tekniske og driftsmæssige betydning, og anbefale patching,
  udsættelse eller kompenserende kontroller. **Driftsorganisationen træffer den endelige beslutning**
  på baggrund af den samlede risikovurdering.
- **Projekterne:** kravspecifikationer, design reviews, leverandørdialog, og deltagelse i FAT, SAT,
  idriftsættelse og overdragelse til drift.
- **Opgaver:** asset- og komponentfortegnelser for OT-hardware og -software; identificere og følge
  CVE'er; vurdere sårbarheder; dokumentere beslutninger og følge op; understøtte ændringer og
  vedligehold i driftsfasen.
- **Profil:** relevant teknisk uddannelse som el-ingeniør, **maskinmester** eller elinstallatør, og
  som udgangspunkt ét eller flere års erfaring. Erfaring fra energi og forsyning, procesindustri,
  olie og gas, automation, SCADA/ICS eller andre driftskritiske miljøer. Energisektoren er en fordel,
  ikke et krav. **Kørekort B**, dansk og teknisk engelsk.
- **Interessefelter:** IEC 62443, NIS2/CER, CVE-håndtering, patch management.
- **Vilkår:** baggrundstjek før ansættelse og **årligt** under ansættelsen, og stillingen kræver at
  man kan opnå og opretholde en **sikkerhedsgodkendelse** (PET).
- **Rekruttering:** PeopleLink, Partner **Mikkel Desmareth Palm Nielsen**, 40 31 81 13, mn@peoplelink.dk.
  Ansøgning via HR-Manager-link, samtaler løbende.
- **Om Energinet:** selvstændig offentlig virksomhed under Klima-, Energi- og Forsyningsministeriet;
  2.600 medarbejdere på ni lokationer; hovedkontor Fredericia, stor afdeling Ballerup. Energinet
  opfordrer til at udelade billede, alder og civilstand i ansøgningen.

## 2. Brugerens fire svar (29.11.2026) og hvordan de er brugt

| Spørgsmål | Svar | Brug i dokumentet |
|---|---|---|
| CVE'er, patching, asset-registre | **"Jeg har gjort det i praksis"** | Skrevet som noget, der er gjort: fulgt CVE'er og leverandørmeddelelser, vurderet eksponering og driftsbetydning, anbefalet patch/udsættelse/kompenserende kontrol med dokumenteret begrundelse. Ikke som certificering. |
| IEC 62443, NIS2 og CER | **"Jeg har arbejdet med det"** | Skrevet som arbejde: kravene bevæger sig fra dokument til kravspecifikation, design review og leverandørdialog. Ingen påstand om certifikat. |
| Sikkerhedsgodkendelse og baggrundstjek | **"Nej, det er intet problem"** | Skrevet neutralt og kort: kan gennemgås uden forbehold. Ikke gjort til et tema, ikke dramatiseret. |
| Niveau | **"Ja, bevidst valg"** | Skrevet som et fagligt valg: tættere på faget, hvor vurderingen er hans ansvar, i stedet for at delegere. Ikke som en nødløsning. |

## 3. Hvad der står som ærlig grænse i dokumentet

- **Ingen formel OT-sikkerhedscertificering.** Matrixen siger det direkte: "Jeg har ikke en formel
  OT-sikkerhedscertificering, og det siger jeg, som det er; arbejdet er gjort, certifikatet er ikke
  taget."
- **Gastransmission er nyt.** Erfaringen er fra renseanlæg (Biofos), pharma (Novo Nordisk) og
  el-installationer/entreprise (ELOHVAC). Det står i både brev og matrix.
- **Patch management i mindre skala.** "Min erfaring er fra mindre porteføljer end Energinets."
- **Rollen er under tidligere niveau** (CTO/teknisk direktør med P&L). Det er skrevet som et bevidst
  valg, ikke som noget der skal undskyldes.

## 4. Stilvalg (style_guard 3/3 mod #469)

- **Register:** "Fejlen der ikke når ud til anlægget" — den tavse fejl i et kontrolsystem: det der
  ikke bliver opdaget, fordi ingen kigger på listen eller meddelelsen.
- **Åbning:** DQ. En CVE lander som en meddelelse på en liste. Den ændrer sig ikke, fordi nogen
  læser den, og den forsvinder ikke, fordi nogen udsætter svaret.
- **Struktur:** "Fra liste til beslutning" — assetlisten, sårbarheden, beslutningen, og projektvejen.
- **Sprog:** dansk, fordi opslaget er dansk og Energinet er en dansk myndighedsnær virksomhed.

## 5. Gates (endeligt dokument)

- `policy_check`: MATRIX 19 rækker (18 krav), DYBDE 18/18, KULTUR **15/15 (100 %)**, HUMANISERING
  100/100, "jobbet først" opfyldt.
- `ats_check`: **48 nøgleord, 0 mangler.**
- `language_check --lang da`: bestået, ingen blandet tekst.
- `humaniser_check`: blokeringer `[]`, advarsler `[]`.
- `page_audit`: 4 sider, fyldning 0,76 / 0,89 / 0,37 / 0,73.
- `style_guard`: 3/3 skift mod #469.

## 6. Rettelser undervejs (og hvad de lærte)

- **Dobbelt "om" i åbningen** ("fordi om nogen læser den") — samme fejltype som blev fanget i
  Netto-dokumentet. Rettet til "fordi nogen læser den".
- **Betydningsfejl:** "Et overblik er kun værd noget, hvis nogen kan handle på det" → "har kun værdi".
- **Kultur 4/15 → 15/15:** de fleste fraser blev først samlet i én kulturparagraf. **Tre gange**
  brød en rettelse kultur-gaten, fordi frasen blev bøjet eller fik ord indskudt:
  - "tage højde for" var skrevet som "tager højde for" (opslagets form er infinitiv)
  - "fører dine opgaver til dørs" var ændret til "fører opgaver til dørs" (tiltaleformen forsvandt)
  - "Ansvar for teknisk komplekse…" fik "Netop" foran (samme fælde som i Kemp-dokumentet)
  **Lære:** kulturfraser er ordrette strenge, og bøjning, pronomen og indskudte ord brækker dem.
- **H6-advarsel** ("det er den" x4) krævede fem omskrivninger, fordi tallet skal under 4.
- **ATS 48/48** krævede at "risikovurdering", "driftsfase", "energi og forsyning", "procesindustri"
  og "automation" blev skrevet ind som selvstændige ord — "driftsfasen" tæller ikke som "driftsfase".
- **`m.save()` manglede** i første version, så scriptet rapporterede succes uden at skrive filen.
- **Sidelayout:** uddannelse og kompetencer begyndte midt i et sideskift (side 3 var 32 % fyldt).
  Løst med et sideskift før UDDANNELSE; fordelingen blev 0,76 / 0,89 / 0,37 / 0,73.

## 7. Hvad der stadig kræver brugeren

- **Ansøgningen er ikke sendt.** Den skal sendes via HR-Manager-linket, og samtalerne løbende.
- Om han vil ringe til Mikkel Desmareth Palm Nielsen (40 31 81 13) først.
- Om de fire svar skal gemmes i `profil.md` sammen med de tidligere stillingers.
- Energinet opfordrer til at udelade billede og alder — det er allerede tilfældet i dokumentet.
