# Ambu · Systems Engineer, Req 10714, Ballerup

Research checked 29 November 2026. English posting pasted by the user; no deadline in the posting, continuous interviews, applications via ambu.com. No named contact person, so the letter opens "Dear hiring team at Ambu,".

## Output
- `output/Shahram_Ajloo_Ambu_SystemsEngineer.docx` — 5 pages: letter page 1, CV pages 2-3, requirement matrix pages 3-5 (no hard break before the matrix, so page 3 carries the end of the CV and the start of the matrix).
- Requirements: `jd/Ambu_SystemsEngineer_krav.txt` (32, verbatim). Culture: `jd/Ambu_SystemsEngineer_kultur.txt` (10 phrases, all found verbatim). ATS: `jd/Ambu_SystemsEngineer_words.txt` (65 words, 0 missing).
- Build: `scripts/build_Ambu_SystemsEngineer.py`

## The role, in the posting's own terms
- Global Systems Engineering, Engineering & Imaging, R&D, Ballerup. Reports to the Systems Engineering Team Manager. Team of 22 across locations.
- The product is a **go-to-market solution that introduces new product features AI capabilities to our existing portfolio of display units**, and it prepares **our next-generation display unit**. It must support the current endoscopy portfolio and lay the foundation for **future platforms, capabilities, and product offerings**.
- Responsibilities: define/plan/document/technically manage development; user and stakeholder needs; decompose into requirements; technical alignment with PM and line managers; architecture alignment and reuse; scope new concepts; overall technical overview with interfaces, dependencies and trade-offs; FDA/ISO/IEC and internal quality; documentation, design inputs, design outputs, technical reviews.
- Profile: degree in EE/mechatronics/mechanical/biomedical plus hands-on product development; medical device design control **or comparable regulated industry**; cross-functional hardware/electronics/mechanics/software; systems mindset; independent and pragmatic; OEM/contract manufacturer/external partner an advantage; IEC 60601-1, IEC 60601-2-18, ISO 80601-2-18 an advantage; fluent English.
- Hybrid, minimum three days on site in Ballerup. Travel about 20 days a year. Production in Malaysia, China, USA and Mexico; KOLs and development centres in Europe, Asia and the US.

## Company research
1. Annual report 2024/25 (via.ritzau.dk, IR file): ZOOM AHEAD strategy; single-use endoscopy is 3-4% of the global endoscopy market and expected to grow about 20% annually to 2030; EBIT margin target above 20% by 2029/30, around 20% by 2027/28.
2. Q1 2025/26 slides (investing.com summary, 6 May 2026): **EndoIntelligence** is positioned as an increasingly significant differentiator; one software solution across two hardware monitors, **aView 2 Advance and aBox 2**, covering respiratory, urology, ENT and GI; ARC (Advanced Red-Color Contrast) imaging; EMR integration; AI-powered bronchoscopy navigation training.
3. Press release 14 September 2026: Ambu acquires **TIMS Medical** to advance EndoIntelligence, about 7,000 installations in US hospitals, strongest immediate opportunity in ENT.
4. Product pages (Praxisdienst, Ambu product page, Ampronix): aView 2 Advance is a portable Full HD 12.8" touchscreen unit, PACS/DICOM over Wi-Fi or LAN, 32 GB internal storage, battery over 3 hours, compatible with aScope 4 Broncho, RhinoLaryngo and Cysto.
5. R&D direction (company analysis, 11 Sep 2025): quadruple new single-use endoscopy launches in coming years; increased investment in image processing and artificial intelligence.
6. Posting text: founded 1937, about 4,500 employees in Europe, North America and Asia Pacific; "fast time-to-market" alongside "the right products to meet customer and user needs"; "a strong culture of innovation"; "a collaborative, professional, and globally connected team".

Nothing here is used as a claim about internal conditions. Where the brief reasons about what the team is likely to face, it is written as a hypothesis.

## Candidate confirmations for this posting (29.11.2026)
Asked as one yes/no list, all answered yes:
1. **IEC 60601-1** worked with in practice.
2. **IEC 60601-2-18 / ISO 80601-2-18** worked with in practice.
3. **Medical device development with design control under ISO 13485** (design inputs, design outputs, DHF) — direct experience.
4. Instruction: build with honest gaps visible.

Written without employer, project, period or result, because none was given. Same treatment as other candidate confirmations that carry no project record (CTR: valves, pressurised equipment and safety equipment; PKA: CTS/BMS and KNX).

## What is documented, and what is not
Documented: B.Tech EQF6 mechanical, EQF6 electrical design, LV/MV/HV authorisation, 37 CAPEX projects, 25 specialists, 11 projects, 14-person team, 12-person team, 5 electricians + 3 apprentices, FAT/SAT, IQ/OQ/PQ, zero critical findings, GMP/FDA/EMA, ISO 9001, audits, FMEA, A3, 5 Whys, Ishikawa, LLM APIs and agents, requirement capture to handover, interface and data-model work, Python, PRINCE2, English as working language since 2017, about 40% productivity gain from AI tools at ELOHVAC.

Not documented, therefore not claimed anywhere: endoscopy hardware design, display-unit electronics design, camera or optics work, sterilisation and biocompatibility, EMC/IEC 60601-1-2, ISO 14971 risk management file, IEC 62366 usability engineering, SaMD classification, PACS/DICOM implementation, Ambu's own QMS. The letter names the QMS gap openly ("what I have not done is run them through Ambu's own quality system").

## Style this build
Checked with `scripts/style_guard.py --register "Verification before confidence" --opening DE --structure "Traceability"` → 3/3 change against #453.
- Register: verification before confidence (evidence, acceptance criteria, what can be shown).
- Opening DE: the second date. The next-generation display unit is decided by what the team learns on the current one.
- Structure: traceability. Need → requirement → interface → trade-off → evidence → gate → 90 days.

## QA
- Policy: 32/32 requirements with documentation over 110 characters; culture 10/10; humanisation 94/100; opening is task-first, not candidate-first.
- ATS: 65 keywords, 0 missing; 9 tables, no nested tables, no wide tables, no textboxes, no columns, no header/footer text.
- Layout: page 1 at 93%, page 2 at 94%, page 3 at 90%, page 4 at 91%, page 5 at 48%. No heading alone at a page foot (matrix rows cannot split; `cantSplit` set). No empty page.
- Visual check of all five pages at 110 dpi.
