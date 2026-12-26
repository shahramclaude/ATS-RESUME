# AFRY — El-ingeniør, Projects & Engineering, Herlev

Research brief, 27 December 2026. Sources: the Danish posting (AFRY Projects & Engineering, Herlev, contact Jan Roos, løbende samtaler), `profil.md`, `master/MASTER_RESUME_SHAHRAM_AJLOO.md`, and the user's answers of 27.12.2026.

## 1. The role

AFRY Projects & Engineering helps Danish industrial and pharma companies develop, modernise and optimise complex technical plants and installations. The Electrical Engineer owns design (projektering) and technical advice for electrical installations in industrial plants and process industry, inside interdisciplinary project teams:

- technical responsibility for design of switchboards (eltavler), supply, distribution and technical installations
- self-inspection (egenkontrol) and high technical quality
- integration with BMS/CTS and the other technical disciplines
- technical decisions and compliance with authority requirements, customer requirements and standards
- supporting project delivery with focus on quality, time and economy

Requirements: trained electrical engineer, installer (installatør) or marine engineer (maskinmester); 2-5 years designing electrical installations, preferably pharma or industry; knowledge of dimensioning electrical and industrial installations; experience with or interest in security installations (sikringsinstallationer); structured, solution-oriented, motivated by technically complex tasks; comfortable in dialogue with customers and colleagues and able to turn plans and timelines into concrete action.

Location: Herlev, nine Danish locations. Applications continuously. Contact: Jan Roos.

## 2. User confirmations, 27 December 2026 (binding)

1. **Technical responsibility** for design of switchboards, supply, distribution and technical installations: yes.
2. **Egenkontrol** carried out and documented: yes.
3. **BMS/CTS or SRO** integrated with electrical in projects: yes.
4. **Sikringsinstallationer:** experience, not only interest. Employer, period and specific system type are not stated and must not be invented.
5. **No installatør education**; the answer is the electrical authorisation as maskinmester (LV/MV/HV).

Written into `profil.md`.

## 3. What is not claimed

- No installatør education. The letter says so explicitly and puts the authorisation and the design responsibility in its place.
- No named security system, employer or project for the sikringsinstallationer experience.
- No invented customers or projects.

## 4. Delivery and QA

One Danish DOCX, four pages: letter 1-2 with the signature at the foot of page 2, CV 3-4 behind an explicit page break. No photo, Calibri 10.5, real Heading 1 styles, 2 cm margins, no dashes, no tables.

- Humaniser 100/100, only the non-blocking H10 heading note.
- ATS 77 of 77 keywords, 0 missing, 0 blockers.
- Culture phrases 18 of 18, Danish, from the Danish posting.
- Language: Danish, no mixed text.
- Preview: 4 pages, letter ends page 2 with the signature, CV starts at the top of page 3, last page fill 0.66.
- Style: #514 "Egenkontrol som faglighed", opening AW (the self-inspection), structure "Projektering, egenkontrol, drift" (style_guard 3/3 vs #513).

## 5. Notes from this build

- "as-built" trips the language gate: the hyphen splits the word and "as" counts as English. Write "som bygget".
- H11 flagged "Egenkontrol" as a sentence opener five times; variation is required even when the word is the professional core.
- Culture phrases must appear with the exact word order of the culture file, otherwise the literal grep fails.
- When a builder is copied from the previous document, update the docstring and OUT, or the previous document is overwritten.

## 6. Logged

STILREGISTER #514, ANSOEGNINGER_LOG 2026-12-27, INTEL §122.
