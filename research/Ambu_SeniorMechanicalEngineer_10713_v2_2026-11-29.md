# Ambu · Senior Mechanical Engineer, Camera Mechanical Design, Req 10713 — v2

Full posting pasted 29 November 2026 (v1 was built 28.11 from a partial posting). v2 supersedes v1; v1 is left untouched in the repo and in PR #488.

## Output
- `output/Shahram_Ajloo_Ambu_SeniorMechanicalEngineer_v2.docx` — 4 pages: letter page 1, CV pages 2-3, requirement matrix pages 3-4.
- `jd/Ambu_SeniorMechanicalEngineer_v2_krav.txt` — 23 requirements, verbatim (9 qualification lines, 8 responsibility lines, 6 profile lines).
- `jd/Ambu_SeniorMechanicalEngineer_v2_kultur.txt` — 8 employer phrases, all verbatim in the document.
- `jd/Ambu_SeniorMechanicalEngineer_v2_words.txt` — 61 ATS keywords, 0 missing.
- `scripts/build_Ambu_SeniorMechanicalEngineer_v2.py`

## What changed from v1
1. The eight responsibility lines are now answered row by row, including camera module ownership, miniature assemblies, ultra-compact design and clinical care.
2. Both bases are addressed: Måløv to Ballerup is ten minutes, and "I will move to Augsburg if that is where the team needs the mechanical design to sit. I do not speak German today." That is the only honest form available: Augsburg and the German language are not documented anywhere in the master.
3. The larger "why join Ambu" section is used verbatim in the closing (visionary and international workplace, informal working environment), and the English-only instruction is folded into the first page.
4. Culture file expanded from 7 to 8 phrases with the two new verbatim strings.

## Style this build
`style_guard.py --register "Hands before drawings" --opening DF --structure "Proof of concept"` → 3/3 against #455 Ambu Systems Engineer (the previous document).
Opening DF, inverted: a camera module has one real date, and it is the day the assembly comes back from the moulder and is held against the drawing. Everything before that is opinion.
Register: hands before drawings. Structure: concept, prototype, the three problems, plastic and process, clinical spec, three sites, 90 days.

## Honest gaps kept in the matrix, not hidden
3D printing prototyping; injection moulding and overmoulding design; miniature camera modules and optics; stack-up and DFMA as documented practice; collaboration with physicians; Augsburg and German. All written as gaps or "partly documented", with the adjacent documented experience named next to each.

## QA
Policy 23/23 requirements with documentation over 110 characters, culture 8/8, humanisation 100/100, ATS 61/61 keywords, 0 blocking findings.
Layout: 93 / 95 / 91 / 85 percent fill, no empty page, no heading alone at a page foot. The letter ends on page 1 with the signature.
Banned-word check: "robust" appears only inside the two verbatim posting requirements in the matrix; "passionate", "innovative solutions", "dynamic" and the rest of the list do not appear at all.
