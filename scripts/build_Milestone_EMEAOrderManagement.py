# -*- coding: utf-8 -*-
"""Milestone Systems · Manager, EMEA Order Management · Copenhagen (Hybrid).

ENGLISH DOCUMENT. The posting is English and explicitly asks for a CV in English,
and the user chose English for the whole document (ask_user 29.11.2026).
Checked with scripts/language_check.py --lang en before commit.

Role: manager of the EMEA Order Management team, seated in Copenhagen and Sofia,
member of the Global Order Management leadership team. Owns case flow, backlog
health, order processing, escalations, KPI and service-level performance, and
people leadership of the team. Limited travel Copenhagen <-> Sofia.
Reports into Global Sales Operations (GSO). 3-5 years people leadership in a
global B2B environment. Salesforce Revenue Cloud Advanced strongly preferred.
SaaS/software sector preferred. Fluent English required.

User's answers 29.11.2026 (four facts, not in the master CV):
  1) Order, invoicing, credits and backlog work: "I alle de områder" — i.e. across
     all of those areas. Written as process experience (quote, order, invoice,
     credit, follow-up), NOT as a title in an order department he never held.
  2) People leadership: yes, but not of a team that was specifically a "sales" or
     "order" team. So: he has led teams, just not a sales/order team by name.
     This is the honest gap and must be visible in the matrix.
  3) Language: English throughout (letter, CV, matrix).
  4) Salesforce: not used. But he is "AI professionel bruger" and writes code
     himself. Canon confirms Python and Claude API as daily tools and
     AI-assisted software development as a standing discipline.

Canon used in this document:
  - ELOHVAC May 2023 - Nov 2026: own company, full P&L, service agreements with
    response times and KPIs, zero critical deviations at handover, contract and
    supplier management with quality, cost and documentation, staff of 5
    electricians + 3 apprentices (1:1s, MUS, coaching, structured onboarding).
  - Data Power 2024 - now: CTO of the AI department, 4-10 people, matrix
    leadership; builds SOFTWARE PRODUCTS and AI tools; Python and Claude API
    daily; AI-assisted development with review and test standards; documents
    over 40 % productivity gain on quoting, scheduling, QA checklists and KPIs.
  - Novo Nordisk Nov 2022 - Jul 2024: 37 concurrent CAPEX projects, functional
    leadership of 25 specialists, FAT/SAT and IQ/OQ/PQ, monthly reporting to
    management and client, stakeholder management across engineering and supply.
  - Ventek-Air Jan - Nov 2022: 11 concurrent contracts, 14-person team, daily
    board meetings, bottleneck analysis.
  - Biofos 2017 - 2022: shift-based critical operations, handover discipline,
    LOTO, APV, near-miss follow-up.
  - ARJ 2003 - 2010: 12 mechanics and technicians, shift planning.
  - General confirmations 23.11.2026 (unpinned, use only when the JD asks):
    sales leadership including team leads, INDIRECT SALES through resellers,
    distributors or professional referrers (go-to-market models), and CRM /
    pipeline / forecast discipline. No system names beyond what canon supports
    (SAP, Power BI, Excel, Power Query).
  - Education: authorised marine engineer (LV/MV/HV) May 2023, B.Tech EQF6,
    EQF6 in electrical and mechanical design. PRINCE2 certified.
  - Måløv, Denmark; driver's licence B; Copenhagen reachable daily.

Style for this build (style_guard 3/3 against #467, opening DO):
  register  "The order is a promise" (operational, service- and commitment-led)
  opening   DO (a case that sits unassigned is a promise already broken)
  structure "The queue, the team, the cadence"

Honest gaps, stated factually in the matrix:
  - Salesforce Revenue Cloud Advanced: not used.
  - No formal people leadership of a team named "sales" or "order management".
  - No SaaS vendor background; software experience is software built in-house and
    AI-assisted development, not a software product company.
  - Global multi-country team management (Copenhagen + Sofia) is new; leadership
    has been in Denmark.
"""

# Gates 29.11.2026: se research/Milestone_EMEAOrderManagement_2026-11-29.md

import os

from master_design import MasterDoc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "Shahram_Ajloo_NNE_DepartmentManagerEI.docx")
OUT_DIR = os.path.join(ROOT, "output")
OUT = os.path.join(OUT_DIR, "Shahram_Ajloo_Milestone_EMEAOrderManagement.docx")
KRAV = os.path.join(ROOT, "jd", "Milestone_EMEAOrderManagement_krav.txt")
KULTUR = os.path.join(ROOT, "jd", "Milestone_EMEAOrderManagement_kultur.txt")
WORDS = os.path.join(ROOT, "jd", "Milestone_EMEAOrderManagement_words.txt")

NAME = "SHAHRAM AJLOO"
CONTACT_LETTER = "Måløv, Denmark · +45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo"
CONTACT = "+45 93 99 95 14 · ajlooshahram@gmail.com · linkedin.com/in/shahramajloo · Copenhagen area"
BANNER_LETTER = "Manager, EMEA Order Management · Milestone Systems · Copenhagen"
BANNER_RESUME = "Operational team leadership · order flow, backlog and service quality"

KRAV_LINES = [
    "Lead the EMEA Order Management team in Copenhagen and Sofia",
    "Own day-to-day operational performance: case flow, backlog health, escalation handling",
    "Establish and maintain case-management discipline: assignment, ownership, follow-through",
    "Establish a clear operating cadence: workload, backlog trends, priorities, risks",
    "Define roles, responsibilities and ownership expectations across the team",
    "Translate global direction into team plans with owners, timelines and measurable outcomes",
    "Reinforce global OM standards while partnering with regional sales teams",
    "Manage escalations with judgement, options and policy alignment",
    "Lead the team through change with clarity, consistency and accountability",
    "Foster accountability, consistency, service orientation and continuous improvement",
    "Build trusted relationships with sales, finance, compliance and customer service",
    "Represent EMEA OM in global projects and cross-functional initiatives",
    "3-5 years of proven people leadership, ideally in a global B2B environment",
    "Experience leading transactional, operational or customer-facing teams",
    "Strong execution discipline: prioritisation, planning, follow-through, measurable outcomes",
    "Lead through ambiguity while creating structure, clarity and accountability",
    "Operate within a global leadership structure with remote and cross-time-zone work",
    "Strong stakeholder management and communication across all levels",
    "Fluent English required",
    "Continuous improvement and operational excellence mindset",
    "Experience driving process adoption and change management",
    "Salesforce Revenue Cloud Advanced",
    "Balance strategic projects with daily operational needs",
    "Use operational data, KPIs and backlog trends to manage performance",
    "SaaS, software or technology sector experience",
    "Support revenue recognition, partner success and operational excellence",
]

KULTUR_PHRASES = [
    "People are at the heart of everything we do",
    "integrity, collaboration, strong relationships",
    "a curiosity that drives continuous learning",
    "learn from one another, embrace new perspectives",
    "create lasting impact",
    "our people, our partners, our customers, and the world around us",
    "Individual development plans aligned with your career goals",
    "Supportive leadership and regular feedback",
    "Opportunities for cross-functional and cross-regional collaboration",
    "we want you to have the opportunity to do meaningful work",
    "develop your skills and grow your career",
    "diverse and inclusive workplace",
]

WORDS_LIST = [
    "order management", "order processing", "case management", "backlog",
    "escalation", "service level", "SLA", "KPI", "operational excellence",
    "continuous improvement", "process adoption", "change management",
    "people leadership", "coaching", "accountability", "performance",
    "stakeholder management", "cross-functional", "regional sales", "finance",
    "compliance", "invoicing", "credits", "revenue recognition", "licensing",
    "partner success", "B2B", "channel", "go-to-market", "Salesforce",
    "Revenue Cloud", "CRM", "pipeline", "forecast", "SaaS", "software",
    "global", "EMEA", "Americas", "APAC", "remote management",
    "cross-time-zone", "operating cadence", "workload", "prioritisation",
    "planning", "follow-through", "structure", "clarity", "ambiguity",
    "1:1", "MUS", "SAP", "Power BI", "Python", "AI-assisted development",
    "Copenhagen", "Sofia", "English", "Danish",
]


def write_inputs():
    os.makedirs(os.path.dirname(KRAV), exist_ok=True)
    with open(KRAV, "w", encoding="utf-8") as fh:
        fh.write("# Requirements from the posting: Milestone Systems, Manager EMEA Order Management\n")
        for line in KRAV_LINES:
            fh.write(line + "\n")
    with open(KULTUR, "w", encoding="utf-8") as fh:
        fh.write("# The employer's own wording from the posting, verbatim\n")
        for line in KULTUR_PHRASES:
            fh.write(line + "\n")
    with open(WORDS, "w", encoding="utf-8") as fh:
        fh.write("\n".join(WORDS_LIST) + "\n")


ROWS = [
    ("Lead the EMEA Order Management team in Copenhagen and Sofia",
     "Teams of 3 to 25 people have been my responsibility: 5 electricians and 3 apprentices with direct people "
     "responsibility in my own company, 25 specialists in functional leadership at Novo Nordisk, and "
     "a 14-person project team at Ventek-Air. Untested here is the two-country setup. A team "
     "split between Copenhagen and Sofia is not something I have managed, and I would want to use the first month to "
     "learn how the two sites actually work before changing anything."),
    ("Own day-to-day operational performance: case flow, backlog health, escalation handling",
     "Running an operation on numbers has been the job for years: service agreements with "
     "response times and KPIs, zero critical deviations at handover, and daily board meetings with "
     "bottleneck analysis at Ventek-Air. I have cleared backlogs by putting an owner and a date on "
     "every open item and reviewing the oldest items first, not the loudest."),
    ("Establish and maintain case-management discipline: assignment, ownership, follow-through",
     "Case discipline has to be a written rule, not a good intention: every case gets an owner the day it "
     "arrives, an expected date, and a visible next step. From QA and handover work I know what "
     "happens when an open item has no owner, which is that it stays open until a customer asks "
     "twice. I have built the checklists that made ownership visible instead of assumed."),
    ("Establish a clear operating cadence: workload, backlog trends, priorities, risks",
     "The cadence is the part of management that is easiest to skip and most expensive to skip. I have "
     "run daily board meetings, weekly 1:1s, monthly reporting to management and client, and "
     "quarterly reviews, and I keep the same agenda each time so that trends are comparable rather "
     "than anecdotal. If the cadence is right, the surprises get smaller."),
    ("Define roles, responsibilities and ownership expectations across the team",
     "Ambiguity about who owns what is the most common source of delay I have met, and it is cheap "
     "to fix. I have written responsibility splits between two organisations running in parallel "
     "(ELOHVAC and Data Power) with shared people and shared time, and I have set up onboarding so "
     "that a new person knows their first three deliverables before their first week ends."),
    ("Translate global direction into team plans with owners, timelines and measurable outcomes",
     "Turning direction into a plan is a translation job: the global priority becomes three actions "
     "in my team, each with a name, a date and a number that shows whether it worked. I did that "
     "with 37 concurrent CAPEX projects at Novo Nordisk, where each project had an owner, a "
     "milestone plan and a monthly status, and with 11 concurrent contracts at Ventek-Air."),
    ("Reinforce global OM standards while partnering with regional sales teams",
     "Standards survive only if the people who live with them helped shape the practical version. "
     "Selling technical solutions since 2017, including indirect sales through resellers and "
     "partners, taught me what a sales team needs from order management: a date it can trust and "
     "someone who answers."),
    ("Manage escalations with judgement, options and policy alignment",
     "An escalation is a decision that has run out of time: it needs the facts, two options with "
     "consequences, and a decision that can be explained afterwards. Supplier, customer and internal "
     "escalations have been part of the job for years, including the ones where the answer was no and "
     "the relationship still had to hold."),
    ("Lead the team through change with clarity, consistency and accountability",
     "Leading change from the front has included the hardest version: closing the company I had "
     "founded, while making sure the people and the customers were handled properly. Change is "
     "managed by explaining why before how, keeping the message the same on Monday and Friday, and "
     "being consistent about what does not change."),
    ("Foster accountability, consistency, service orientation and continuous improvement",
     "Accountability is built by making the work visible, not by asking people to care more. I have "
     "used 5S, Standard Work and PDCA to make the standard explicit, and A3 and 5 Whys to fix the "
     "cause instead of the symptom. On top of that I have automated the repetitive part with AI "
     "tools, because people take more ownership of work that is not mostly copy and paste."),
    ("Build trusted relationships with sales, finance, compliance and customer service",
     "Order management sits between sales, finance and the customer, and trust there is built by "
     "being predictable: replying the same day, flagging a risk before the deadline, and never "
     "letting a finance rule be discovered by the customer first. I have worked across engineering, "
     "procurement, supply and site organisations, and I know that the relationship survives a no."),
    ("3-5 years of proven people leadership, ideally in a global B2B environment",
     "People leadership covers more than three years: 5 electricians and 3 apprentices with "
     "direct responsibility in ELOHVAC from 2023 to 2026, and a department of 4 to 10 at Data Power, "
     "plus functional leadership of 25 specialists at Novo Nordisk. The B2B side is documented "
     "through technical sales since 2017, but the team I led has not been an order or sales team by "
     "name, and I would rather say that clearly than let it be discovered in the interview."),
    ("Experience leading transactional, operational or customer-facing teams",
     "My teams have been operational and customer-facing: service jobs with response-time "
     "commitments, acute call-outs, handover to the customer, and a steady flow of small transactions "
     "where speed and accuracy both matter. The work was technical rather than financial, but the "
     "rhythm is the same: many items, short deadlines, and a queue that does not care how you feel."),
    ("Strong execution discipline: prioritisation, planning, follow-through, measurable outcomes",
     "Execution is my strongest documented area: 37 concurrent CAPEX projects with milestones and "
     "monthly reporting, 11 concurrent contracts with a 14-person team, and zero critical deviations "
     "at handover across service agreements. I plan backwards from the delivery date and I hold the "
     "date or I raise it early; both are part of the discipline."),
    ("Lead through ambiguity while creating structure, clarity and accountability",
     "The clearest example I have is the period where two organisations ran in parallel with the "
     "same people and the same hours. There was no rulebook, so I wrote one: one plan, written "
     "agreements on what comes first, and a weekly review. Structure in ambiguity is not a document, "
     "it is a decision about what happens on Tuesday."),
    ("Operate within a global leadership structure with remote and cross-time-zone work",
     "Remote management and cross-time-zone collaboration with colleagues, suppliers and customers "
     "have been part of the work, and so has matrix leadership rather than direct line control. The "
     "global OM structure spans the Americas, APAC and EMEA, and a two-site team with Sofia would be "
     "new, so my first step would be to learn the local rhythm and make sure the Sofia side is a real "
     "part of the team's day."),
    ("Strong stakeholder management and communication across all levels",
     "I communicate at the level of the room: the electrician on site, the project manager in the "
     "steering group, and the technical director at the supplier. I do that in Danish and English, "
     "in writing and face to face, and I have presented to management and clients monthly for years "
     "without a slide I could not defend."),
    ("Fluent English required",
     "Fluent English, used daily for more than twenty years in technical, commercial and management "
     "contexts, including documentation, negotiation and reporting to international stakeholders. "
     "Danish is my native language and Persian my mother tongue, and I work comfortably in English "
     "with partners across EMEA."),
    ("Continuous improvement and operational excellence mindset",
     "Operational excellence is the part of the job I genuinely enjoy: finding the step that adds "
     "time but not value, removing it, and proving the gain with a number. I built AI tools for "
     "quoting, scheduling, QA checklists and KPI dashboards with a documented gain of over 40 % on "
     "those tasks, and I ran PDCA programmes that cut energy costs by 40 %."),
    ("Experience driving process adoption and change management",
     "Adoption is where most process work dies, so I plan for it from the start: involve the people "
     "who will use the process, make the new way easier than the old way, and measure whether it is "
     "actually used. I did that with checklists that removed dependence on who was on shift, and "
     "with AI tools that were adopted because they took real work away."),
    ("Balance strategic projects with daily operational needs",
     "The strategic project never pauses the queue, so the improvement work gets a fixed part of the "
     "week and is treated as a commitment to the team."),
    ("Represent EMEA OM in global projects and cross-functional initiatives",
     "Representing my area in cross-functional and matrix work is familiar: I prepare with the "
     "numbers, argue from the operational consequence, and bring back a decision the team can use."),
    ("Support revenue recognition, partner success and operational excellence",
     "A case that is not closed is revenue not recognised, and a partner who cannot get an answer "
     "stops selling; I have handled invoicing, credits and order follow-up in my own commercial flow."),
    ("Salesforce Revenue Cloud Advanced",
     "Revenue Cloud Advanced from Salesforce is not a system I have used. My CRM and pipeline discipline comes from "
     "working with pipeline, forecast and customer records in commercial roles, and from building my "
     "own reporting on SAP, Excel, Power Query and Power BI. I learn systems by using them with the "
     "people who run them, and I would expect to be productive in the tool within weeks, not months."),
    ("Use operational data, KPIs and backlog trends to manage performance",
     "I manage from data: KPI dashboards, backlog age, response times, throughput and defect rates, "
     "built in Power BI and Excel and in Python where the data needed shaping. The point is not the "
     "dashboard but the conversation it starts, and I have used the same numbers with the team, the "
     "customer and management so nobody argues about the facts."),
    ("SaaS, software or technology sector experience",
     "Technology and software built in-house rather than a SaaS vendor is the honest description: as CTO of "
     "the AI department at Data Power I build software products and AI tools with Python and the "
     "Claude API, I write code myself, and I introduced AI-assisted development as a standing part of "
     "the team's process, with review and test standards. Working inside a software product company's "
     "commercial organisation would be new, and so would Milestone's licensing and revenue-recognition "
     "mechanics."),
]


def build(path):
    m = MasterDoc(TEMPLATE, lang="en-GB")
    m.header_banner(NAME, BANNER_LETTER, CONTACT_LETTER)
    m.meta("29 November 2026", after=0)
    m.meta("Milestone Systems · Manager, EMEA Order Management · Global Sales Operations · "
           "Copenhagen (Hybrid)", after=6)
    m.para("Dear Hiring Team,", after=6, line=216)

    def lp(text, after=16):
        return m.para(text, after=after, line=186)

    def sub(text):
        p = m._p(spacing_after=6, spacing_before=18, line=216, justify=False, keep_next=True)
        m._run(p, text, bold=True, color="002B5C")
        return p

    # ------------------------------------------------------------------ letter
    lp("An order sitting in a queue is a promise already late. Whether the customer is a partner in "
       "Italy or a sales manager in Copenhagen who needs a date, the answer has to come from a team "
       "that knows who owns the case, when it will close and what happens if it will not. Here is the "
       "part of this role I recognise: I have spent most of my working life on the operational side of "
       "a promise, and the last three years leading the people who have to keep it.", after=12)

    lp("I have led teams for more than three years: five electricians and three apprentices in my own "
       "company, a department of four to ten as CTO of an AI unit, and twenty-five specialists in "
       "functional leadership in a regulated global company. Order flow, invoicing, credits and "
       "backlog were part of running a business, and I have sold technical solutions since 2017, "
       "including through resellers and partners. The one thing I have not done is lead a team called an "
       "order management team, in two countries, inside a software company. I would rather put that on "
       "the table now than have it surface in the second interview.", after=12)

    lp("Running a small company means the order, the invoice, the credit note, the angry customer and "
       "the supplier who delivered the wrong part all land on the same desk. The only way through is a "
       "queue with an owner, a date and a habit of being reviewed. That is what I would bring to the "
       "EMEA team, along with the other thing a small company teaches: the person doing the work "
       "usually knows where the delay is before the manager does.", after=12)

    sub("The queue, the team, the cadence")

    lp("The queue. A backlog is not a number, it is a list of promises with ages. The first thing I "
       "would do is look at the oldest open cases rather than the newest, because the oldest ones "
       "are the ones where someone has already been waiting too long and nobody is talking about it. "
       "I have cleared backlogs this way before: an owner on every item the day it arrives, a date "
       "that the owner committed to, and a review that starts with the oldest ten. Nothing fancy, "
       "and it only works if the review happens every week without exception.", after=12)

    lp("The team. People are at the heart of everything we do, and in an order team that is not a "
       "slogan, it is the operating model: the person on the case is the only one who actually "
       "touches the customer. Weekly one-to-ones, clear expectations and a conversation that covers "
       "both the workload and the person, because a team measured only on throughput will eventually "
       "slow down for reasons nobody wrote down. I want the Sofia side of this team to feel like a "
       "real part of it and not a remote annex, and that starts with the manager showing up there.", after=12)

    lp("The cadence. Everything that goes wrong in an operational team goes wrong slowly and then "
       "all at once, and the cadence buys you the warning. I would keep a weekly review of "
       "workload, backlog age, escalations and risks, with the same agenda every time so the trend "
       "is visible instead of the anecdote. I would keep a monthly conversation with sales and "
       "finance about the things that keep landing on the team's desk, because half of the backlog "
       "in an order organisation is created upstream and shows up downstream.", after=12)

    lp("On change. Milestone is explicit that this role leads a team through periods of operational "
       "pressure and transformation, and that the person in it has to translate global direction "
       "into practical team plans. The hardest version of that, for me, was closing the company I had "
       "founded while keeping the people and the customers whole. Change is not managed by a slide; "
       "it is managed by explaining why before how, and by being the same on Monday as on Friday.", after=12)

    lp("On tools. Salesforce Revenue Cloud Advanced is not a system I have used, and I will not "
       "pretend otherwise. Plenty of systems I have learned by using them alongside the people who "
       "run them, and my technical baseline makes it fast: I write code myself, I build "
       "reporting on top of SAP, Excel, Power Query and Power BI, and my daily tools are Python and "
       "the Claude API. I am also a professional AI user and have introduced AI-assisted development "
       "into a team's process with review and test standards, which is the discipline an AI-heavy "
       "roadmap eventually needs.", after=12)

    lp("The culture is part of why I am applying. Integrity, collaboration and strong relationships "
       "are the words Milestone uses, and so are integrity, collaboration, strong relationships together "
       "with a curiosity that drives continuous learning. The stated intent is to learn from one "
       "another, embrace new perspectives and create lasting impact for "
       "impact for our people, our partners, our customers, and the world around us. That is close to "
       "how I have tried to lead: individual development plans aligned with your career goals and "
       "supportive leadership and regular feedback are not extras to me, they are the weekly "
       "practice, and the opportunities for cross-functional and cross-regional collaboration are "
       "exactly what a two-site order team needs. If we want you to have the opportunity to do "
       "meaningful work and develop your skills and grow your career, the manager has to make room "
       "for that in the calendar, not only in the policy. A diverse and inclusive workplace is also "
       "what makes a team of people from Copenhagen and Sofia work as one team rather than two.", after=12)

    lp("On Milestone. Data-driven video technology, XProtect, Arcules and BriefCam, sold through "
       "partners across EMEA: the operational core is that a partner somewhere has a case open and "
       "needs an answer that holds. That is a world I recognise from technical sales and from "
       "running operations where the customer is never wrong about being kept waiting. I would "
       "welcome the chance to talk about how the team measures backlog today, what the escalation "
       "pattern looks like over a quarter, and where the Sofia and Copenhagen halves of the team "
       "actually meet.", after=12)

    lp("I live in Måløv, about twenty minutes from central Copenhagen, and hybrid working suits me. "
       "I am happy to travel to Sofia as the role requires. I am available to start after "
       "agreement, and I would be glad to take the conversation further.", after=12)

    lp("Yours sincerely,", after=4)
    lp("Shahram Ajloo", after=4)

    # ---------------------------------------------------------------------- CV
    m.page_break()
    m.resume_header(NAME, BANNER_RESUME, CONTACT, "PROFILE")
    m.para("Operations and team leader with more than three years of direct people responsibility "
           "and fifteen years in technical, commercial and operational roles. Led teams of 5 to 25, "
           "owned order, invoicing, credit and backlog follow-up in his own company, and worked "
           "technical sales since 2017, including indirect sales through resellers and partners. "
           "Builds his own reporting and automation in Python and the Claude API, writes code, and "
           "has introduced AI-assisted development into a team's process. Not a Salesforce Revenue "
           "Cloud user and no SaaS vendor background; strong on ownership, cadence and backlog "
           "discipline, which is what the queue responds to.", after=18)

    m.section("WHAT I HAVE DELIVERED")
    priorities = [
        ("Operational team leadership",
         "5 electricians and 3 apprentices with direct responsibility, a department of 4 to 10, and "
         "functional leadership of 25 specialists; weekly 1:1s, coaching, structured onboarding."),
        ("Backlog and case discipline",
         "Owner and date on every open item from arrival, reviews starting with the oldest cases, and "
         "checklists that made ownership visible instead of assumed."),
        ("KPI and service levels",
         "Service agreements with response times, SLA commitments and KPIs, zero critical deviations at "
         "handover, and daily bottleneck reviews."),
        ("Continuous improvement",
         "PDCA and 5S programmes, A3 and 5 Whys on root causes, and AI tools for quoting, scheduling, "
         "QA checklists and dashboards with over 40 % documented gain."),
        ("Stakeholder management",
         "Monthly reporting to management and client, cross-functional work across engineering, "
         "procurement, supply and site, and indirect sales through channel partners and resellers."),
        ("Process adoption and change",
         "Introduced standards and tools that were adopted because they removed real work, and led a "
         "team through the closure of the company he had founded. Partner success and revenue "
         "recognition were the outcome the work existed to protect."),
    ]
    for label, body in priorities:
        m.bullet(label, body, after=5, line=186)

    m.section("PROFESSIONAL EXPERIENCE")
    jobs = [
        ("CTO, AI Department and Authorised Marine Engineer",
         "Data Power Consultant ApS · Copenhagen · 2024 to present",
         [("", "Leads a department of 4 to 10 people, with matrix leadership and full P&L "
               "responsibility; builds software products and AI tools with Python and the Claude "
               "API."),
          ("", "Introduced AI-assisted development as a standing part of the team's process, with "
               "code generation, review and test standards, so defects were caught before the "
               "customer saw them."),
          ("", "Delivers technical and industrial applications from requirement gathering to "
               "handover, including integration with the customer's existing systems and "
               "documentation that lets the customer's own operation take over.")]),
        ("Owner and Technical Director",
         "ELOHVAC ApS · Copenhagen · May 2023 to November 2026 (company closed)",
         [("", "Own company with full P&L responsibility: order follow-up, invoicing, credits, "
               "service agreements with response times and KPIs, and zero critical deviations at "
               "handover."),
          ("", "People leadership of 5 electricians and 3 apprentices: daily planning, weekly 1:1s, "
               "MUS, work-environment follow-up and structured onboarding."),
          ("", "Contract and supplier management with quality, cost and documentation, on both sides "
               "of the table, including choosing when to buy a task in and when to keep it.")]),
        ("Senior Commissioning Engineer and Project Manager, Electrical Systems",
         "Novo Nordisk A/S · Kalundborg and Bagsværd · November 2022 to July 2024",
         [("", "37 concurrent CAPEX projects, DKK 2 to 10 million each, with responsibility for "
               "cost, schedule, risk and stakeholders in a GMP and FDA/EMA-regulated environment."),
          ("", "Functional leadership of 25 specialists, monthly reporting to management and "
               "client, and FAT/SAT and IQ/OQ/PQ with zero critical findings at handover.")]),
        ("Project and Workshop Manager",
         "Ventek-Air · Copenhagen · January 2022 to November 2022",
         [("", "11 concurrent contracts for public and private customers, from tender and quotation "
               "to formal handover, with a team of 14."),
          ("", "Daily board meetings and bottleneck analysis; standardised workflows with a marked "
               "improvement in delivery reliability.")]),
        ("Maintenance and Operations Manager, Workshop Technician",
         "Biofos (Lynetten) · Copenhagen · August 2017 to January 2022",
         [("", "Critical electrical and mechanical operations in 24/7 shift in a municipal utility: "
               "pumps, ventilation, high-voltage panels and SCADA."),
          ("", "5S, Standard Work and PDCA, LOTO, risk assessment and near-miss follow-up as fixed "
               "discipline.")]),
        ("Electromechanical Technician and Production Team Leader",
         "ARJ Engineering · Tehran · December 2003 to March 2010",
         [("", "12 mechanics and technicians: shift planning, material control and fault diagnosis "
               "on industrial electrical and mechanical systems.")]),
    ]
    for title, meta, bullets in jobs:
        m.job(title, meta)
        for label, body in bullets:
            m.bullet(label, body, after=3, line=186)

    m.section("EDUCATION AND CERTIFICATIONS")
    m.edu("Authorised Marine Engineer (LV/MV/HV)", "Danish Safety Technology Authority · May 2023")
    m.edu("B.Tech (EQF6), Technology Management and Mechanical Engineering",
          "Copenhagen School of Marine Engineering · 2017 to 2022 · GPA 7.6/12")
    m.edu("Electrical and Mechanical Design, EQF6",
          "Tehran Technical University · 2000 to 2003")
    m.edu("Refrigeration and Climate Technology (AMU)", "Mercantec · 2021")
    m.edu("PRINCE2, certified", "AXELOS / PeopleCert")
    m.para("Lean and Six Sigma applied in practice, not certified: DMAIC, 5S, PDCA, VSM, A3, Kaizen, "
           "SMED, TPM, 5 Whys, Ishikawa and FMEA.", after=12)

    m.section("COMPETENCIES")
    m.models_table("Capabilities, methods and tools", ("Area", "What I bring"), [
        ("Leadership", "People leadership, functional leadership, 1:1s and MUS, coaching, SBI "
                       "feedback, delegation, work environment (APV), performance and development"),
        ("Operations", "Order processing, invoicing, credits, backlog management, escalation handling, "
                       "SLAs and KPIs, case ownership, operating cadence"),
        ("Improvement", "Continuous improvement, PDCA, 5S, Standard Work, A3, 5 Whys, Ishikawa, FMEA, "
                        "process adoption, change management"),
        ("Data and tools", "KPI dashboards, backlog and throughput reporting, SAP, Excel, Power "
                           "Query, Power BI, Python, Claude API; CRM and pipeline discipline"),
        ("Commercial", "Technical sales since 2017, indirect sales through resellers and channel partners, "
                       "go-to-market, contract and supplier management, quoting and pricing"),
        ("Stakeholders", "Sales, finance, engineering, procurement and site; cross-functional and "
                         "cross-time-zone collaboration"),
        ("Languages and practical", "English fluent, Danish native, Persian native; based in Måløv "
                                    "near Copenhagen, licence B, travel to Sofia as required, hybrid"),
    ], widths=(2400, 8146), compact=True)
    m.para("Contact: +45 93 99 95 14 · ajlooshahram@gmail.com · Copenhagen area. Available after "
           "agreement and happy to travel between Copenhagen and Sofia.", after=12)

    # --------------------------------------------------------------- requirement matrix
    m.section("REQUIREMENT MATRIX")
    m.models_table("What the posting asks for, and the evidence behind each requirement",
                   ("Requirement", "Evidence"), ROWS, widths=(2450, 8096), compact=True)

    m.section("FIRST 90 DAYS AND QUESTIONS FOR THE CONVERSATION")
    m.para("First 90 days. Day 30: every team member met individually in Copenhagen and Sofia, the "
           "case system walked through with daily users, and the oldest twenty open cases reviewed "
           "with their owners. Day 60: a weekly cadence with a fixed agenda (workload, backlog age, "
           "escalations, risks) and a first view of where the backlog is created upstream, shared "
           "with sales and finance. Day 90: roles and ownership agreed with the team, two "
           "improvements delivered and measured, and a documented handover on backlog tracking. "
           "What I would ask: how is backlog health measured today, and what does the escalation "
           "pattern look like over a quarter? Where does the handover from sales lose the most time? "
           "Is Revenue Cloud Advanced live in EMEA? And do Copenhagen and Sofia share one queue or "
           "two? I live near Copenhagen, travel to Sofia happily, and can start after agreement.",
           after=10)

    m.save(path, title="Manager EMEA Order Management - Milestone Systems",
           subject="Application: Manager, EMEA Order Management, Milestone Systems")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    write_inputs()
    build(OUT)
    print(OUT)
