# WSP Danmark · Projektleder til indledende forureningsundersøgelser

**Kilde:** opslaget, indsendt af brugeren 29.11.2026 (LinkedIn/Workday-lignende portal, ingen requisition-id i opslaget).
**Ansøgningsvej:** WSP's egen portal, med CV, motiveret ansøgning og relevante dokumenter. **Ingen frist** i opslaget — der står "vi inviterer løbende kandidater til samtale". Derfor sendes ansøgningen med det samme.
**Kontaktpersoner:** afdelingschef Morten Reher-Langberg, 2167 0707 · Projektchef Anne Meinert Toft, 2349 5627.
**Kontor:** Århus. Teamet er jordforurening i afdelingen for jord, grundvand og råstoffer. Sagerne ligger i Jylland og på Fyn.

## Hvorfor dokumentet er dansk

Opslaget er dansk, kunden er dansk (regionerne), og WSP's egen fagterminologi er dansk. Hele dokumentet er derfor dansk, og sproget er kontrolleret med `scripts/language_check.py --lang da`: 0 engelske ord. Kulturfraserne er citeret ordret på dansk, som opslaget skriver dem.

## De to hårde krav, der ikke er dækket

Brugeren blev spurgt før byg (24.11.2026-reglen i `master/README.md`), fordi to formelle krav reelt ikke er opfyldt:

1. **"Du har erfaring med forureningsundersøgelser for regionerne"** og **"Et solidt kendskab til at arbejde med indledende forureningsundersøgelser for regionerne."** Der findes intet jordforurenings-, grundvands- eller regionsearbejde i kanon. Ingen boreentreprenører, laboratorier, besigtigelser eller regionale sagsbehandlere som opdragsgiver.
2. **"En relevant uddannelse som geolog, ingeniør eller lignende."** B.Tech (EQF6) teknologiledelse og maskinteknik + EQF6 el- og maskinteknik + elautoriseret maskinmester dækker "ingeniør eller lignende", men ikke geologi og ikke miljøfag.

## Brugerens beslutninger 29.11.2026

- **Spørgsmål 1 (hvordan håndteres hullet):** *"Byg med Biofos og feltkoordinering som bro"* — altså ærlighed om forureningsfaget, men med fem år i miljøreguleret drift på Lynetten, feltkoordinering og entreprenør- og myndighedsdialog som det bærende i brevet.
- **Spørgsmål 2 (erfaring ud over kanon):** *"Ja, jeg har stået i felt med prøvetagning eller boringer"*.

**Sådan er den nye bekræftelse brugt:** som praksis — "Jeg har selv stået i felt med prøvetagning og boringer" — og **aldrig** knyttet til en navngivet arbejdsgiver, en periode, et konkret anlæg eller en region. Der står ikke, at prøverne var jordprøver for en region. Biofos-beskrivelsen af prøvetagning og analyser er holdt på driftsniveau (vand, slam, restprodukter, udledning, lugt, støj).

## Hvad der IKKE står i dokumentet

- Ingen påstand om forureningsundersøgelser for regionerne.
- Ingen påstand om geologuddannelse.
- Ingen påstand om at have skrevet undersøgelsesoplæg eller historiske redegørelser før; matrixrækkerne siger det modsatte og beskriver, hvad der i stedet er dokumenteret.
- Ingen navngivne regioner, sager eller laboratorier som kunde.
- Ingen påstand om kendskab til WSP's systemer eller skabeloner.

## Fakta fra kanon, som dokumentet bygger på

- 37 samtidige CAPEX-projekter, 2-10 mio. kr., Novo Nordisk, nov. 2022 til jul. 2024; 25 specialister; nul kritiske fund; SAP ERP.
- 11 samtidige entrepriser, Ventek-Air, jan. til nov. 2022, team på 14.
- Fuldt P&L i ELOHVAC (maj 2023 til nov. 2026) og 5 elektrikere + 3 lærlinge.
- Biofos/Lynetten, aug. 2017 til jan. 2022: kritisk drift, spildevand, LOTO/APV, 5S/PDCA.
- Uddannelse: B.Tech EQF6 2017-2022 (GPA 7,6/12), EQF6 2000-2003, elautorisation maj 2023, PRINCE2.
- Dansk modersmål, engelsk arbejdssprog siden 2017.
- Flytning: formuleret som kanon gør det for andre stillinger — **"kan flytte, hvis jobbet er det rigtige"**. Ikke "flytter gerne", ikke en adresse i Århus.

## Stil

`style_guard.py --register "Fundet før maskinen" --opening E --structure "Arkivet, grunden, felt, rapporten, økonomien"` → **3/3** mod #459.
Registeret er tidsforskydningen: den dyre beslutning træffes i arkivet og i oplægget, længe før boret kommer ud af bilen. Det er ikke brugt før i denne serie, og åbningen E er ikke brugt i de seneste dokumenter (seneste: DI, DH, DG, DF, DE, CC, CB, CA).
WSP-ansøgningen 05.11.2026 (Afdelingschef, Havne og Geoteknik, Høje-Taastrup) er ikke genbrugt: anden by, andet fag, anden rolle.

## Gates

- policy_check: 13/13 krav med dokumentation, matrix 14 rækker (13 krav + 1 ekstra), dybde 13/13 over 110 tegn.
- kultur: 7/7 ordret, 100 %.
- humaniser_check: 100/100, 0 em dash.
- ATS: 57 nøgleord, 0 manglende, 0 blokeringer. Mail og telefon i brødteksten.
- language_check `--lang da`: 0 engelske ord.
- Layout: 4 sider, fyldning 72 / 91 / 93 / 79 %. Brevet slutter s.1, CV s.2-3, kravmatrix s.3-4, 90 dage og spørgsmål s.4.

## Åbne punkter til brugeren

1. **Match:** ærligt estimat ca. 40-45 %. Projektledelse, økonomi, entreprise og myndighedsdialog er stærkt dokumenteret; forureningsfaget og geologien mangler og står åbent i matrixen.
2. **Løn og vilkår** er ikke berørt; opslaget nævner pensionsordning, sundhedsforsikring og aktiekøbsprogram, men intet om løn.
3. **Felt-bekræftelsen** er ny og står ikke i `profil.md`. Den bør gemmes der, så den ikke skal spørges om igen — brugeren er ikke spurgt endnu.
