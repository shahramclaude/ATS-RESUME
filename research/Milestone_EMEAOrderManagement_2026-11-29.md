# Milestone Systems — Manager, EMEA Order Management (Copenhagen, hybrid)

Research note, 29.11.2026. Sources: the posting pasted by the user in the conversation, the four
answers the user gave in `ask_user` 29.11.2026, and the candidate's master files. No external
pages were fetched for this application; everything about Milestone below comes from the posting
itself and must not be extended beyond it.

## 1. The posting in brief

- **Role:** Manager, EMEA Order Management. Member of the Global Order Management leadership
  team. Leads a team of professionals located in **Copenhagen, Denmark and Sofia, Bulgaria**.
  Hybrid working model. Limited travel, primarily between the two offices.
- **Scope:** team leadership, operational performance, service quality, workload management, and
  execution against established KPIs and service levels.
- **Core duties (verbatim from the posting):** own day-to-day operational performance including
  case flow, backlog health, order processing, escalation handling and adherence to global OM
  standards; lead, coach and develop the team; establish and maintain case-management discipline;
  establish a clear operating cadence; define roles and ownership; translate global direction into
  team plans with actions, owners, timelines and measurable outcomes; reinforce global OM
  standards while partnering with regional sales; manage escalations with judgement; lead through
  change; foster accountability, consistency, service orientation and continuous improvement;
  build trusted relationships with sales, finance, compliance and customer service; represent
  EMEA OM in global projects.
- **Requirements:** 3–5 years of proven people leadership, ideally in a global B2B environment
  and/or channel sales go-to-market; experience leading transactional, operational or
  customer-facing teams; strong execution discipline; leading through ambiguity; operating
  discipline; ability to work in a global leadership structure with remote management and
  cross-time-zone collaboration; strong stakeholder management and communication; **fluent
  English** required; continuous improvement mindset; process adoption and change management;
  **Salesforce Revenue Cloud Advanced strongly preferred**; balancing strategic projects with
  daily operations; comfortable with operational data, KPIs and backlog trends; SaaS/software or
  technology sector preferred.
- **Organisation:** EMEA Order Management sits inside Global Order Management within Global Sales
  Operations (GSO), with counterparts in the Americas (AMS) and APAC. The team supports partners
  and sales teams across EMEA through order processing, licensing, invoicing, operational support,
  issue resolution and business process execution, and enables revenue recognition.
- **Process:** background check for all employees; credit check for fiscal roles. CV in English.
- **About the company (from the posting only):** data-driven video technology software; portfolio
  includes XProtect video management software, Arcules video surveillance as a service, and
  BriefCam analytics.

## 2. Why the document is in English

The posting is in English, the role is an EMEA/global leadership role, the hiring process will be
in English, and the posting explicitly asks for a CV in English. The user chose English for the
whole document in `ask_user` 29.11.2026, including the letter and the requirement matrix. The
document was checked with `language_check.py --lang en`, and two incidental Danish words in the
template were what the gate caught before the final build.

## 3. The user's four answers (29.11.2026) and how they were used

| Question | Answer (user's own words) | How it appears |
|---|---|---|
| Order flow, invoicing, credits, backlog | **"I alle de områder"** — all of those areas | Written as process experience in the CV and letter: order processing, invoicing, credits and backlog follow-up, described as part of running his own company. Not dressed up as an "order department" title he never held. |
| People leadership of a sales or order team | **"Ja, men ikke specifit for et salg eller ordre team"** | The matrix says plainly that the team he led has not been an order or sales team by name. Team leadership itself is documented: 5 electricians + 3 apprentices, 4–10 in the AI department, 25 specialists functionally. |
| Language | **English throughout** | Entire document in English, `lang="en-GB"` in the build script. |
| Salesforce / SaaS gap | **"Jeg skriver coder og er AI professionel bruger"** | The matrix states Revenue Cloud is not a system he has used, then gives the real counterweight: writes code himself, Python and Claude API daily, builds reporting on SAP, Excel, Power Query and Power BI, introduced AI-assisted development with review and test standards. The SaaS row is equally honest: software built in-house, not a software product company. |

## 4. What remains an honest gap in the document

- **Salesforce Revenue Cloud Advanced:** not used. Stated directly, twice, and never softened.
- **SaaS vendor background:** none. The company is a software product company; his software
  experience is software built in-house plus AI-assisted development.
- **Two-country team (Copenhagen + Sofia):** not managed. The matrix says the two-site setup is
  untested and that the first month would be spent learning how the two sites actually work.
- **Order management as a named discipline:** the process work is real (order, invoice, credit,
  backlog), but there is no prior title of "order management manager".
- **Channel/channel-sales go-to-market:** documented only at the level canon supports — indirect
  sales through resellers and professional referrers, no named partner programmes.

## 5. Style choice (style_guard 3/3 against #467)

- **Register:** "The order is a promise" — operational, service- and commitment-led. The document
  talks about the promise, the queue and the person who has to keep it, not about the candidate's
  personality.
- **Opening:** DO. An order sitting in a queue is a promise already late; it does not matter
  whether the customer is a partner in Italy or a sales manager in Copenhagen who needs a date.
- **Structure:** "The queue, the team, the cadence" — the three things an order operation is made
  of, in the order they fail.
- **Letter sections:** opening → who I am and what is missing → what a small company teaches →
  the queue → the team → the cadence → on change → on tools → the culture paragraph → on
  Milestone → availability.
- **CV:** 6 rows in WHAT I HAVE DELIVERED, 6 jobs, 7 competency rows, 26 requirements in the
  matrix, 90-day plan and questions for the conversation in one closing section.

## 6. Gates (final document)

- policy_check: MATRIX 27 rows (26 requirements), DYBDE 26/26, KULTUR 12/12 (100 %),
  HUMANISERING 100/100, policy "job first" satisfied.
- ats_check: 60 keywords, 0 missing, no blockers.
- language_check --lang en: passed, no mixed language.
- humaniser_check: no blockers, no warnings.
- page_audit: 4 pages, fill 0,81 / 0,94 / 0,94 / 0,88.

## 7. Corrections worth remembering

- **H5 blocker from a table header.** The competencies table used the same phrase in the banner
  and in the header cell ("Capabilities, methods and tools" twice), which the gate read as a
  repeated sentence. Fixed by renaming the header cell to "What I bring".
- **H11 counts every occurrence, not just sentence openers.** Removing sentence-initial "what"
  and "that" was not enough while the words still appeared elsewhere; the gate only cleared when
  the total count dropped below four.
- **Page count fought back.** The first build was five pages with a 27 % last page. Table widths
  (2860/7686 → 2450/8096), merging the 90-day table and the questions into one prose section, and
  trimming redundant CV bullets brought it to four pages at 0,88 on the last page. Deleting three
  matrix rows was a mistake: policy requires one row per requirement, so they came back as short
  rows.
- **Grammar caught by reading, not by gates:** "The one thing missing is leading a team…" had lost
  its "I have not done", and "people who run it" had become a singular. Both were only visible in
  the rendered page.

## 8. Still needs the user

- Whether the four answers and the earlier confirmations should be stored in `profil.md` so they
  are not asked again.
- Whether to apply through Milestone's Oracle careers site or to find a named contact; the posting
  gives no hiring manager, only "Dear Hiring Team".
- Whether the salary expectation should be stated if the application form asks; nothing about pay
  is in the document today.
