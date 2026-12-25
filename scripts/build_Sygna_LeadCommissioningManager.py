#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Sygna_LeadCommissioningManager.py
Sygna — Lead Commissioning Manager, EU. English document.

Stilvalg (kørt gennem style_guard, 3/3 skift mod #496):
  register : Bevisbyrden (hvert system skal bevise sig selv, før bygningen gør)
  åbning   : AF (beviset: et system er ikke i drift, fordi det er spændingssat)
  struktur : Playbook, witnessing, handover (+ de første 90 dage)

Leverance pr. brugerens spec: ÉN docx, én kolonne, ingen tabeller, Calibri 10,5 pt,
navn 17 pt fed, rigtige overskriftsstile, List Bullet, 2 cm margener, hårdt sideskift.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Sygna_LeadCommissioningManager.docx")

NAME = "Shahram Ajloo"
CONTACT = "+45 93 99 95 14 | ajlooshahram@gmail.com | Måløv, Denmark | linkedin.com/in/shahramajloo"
CONTACT_CV = "Måløv, Denmark · ajlooshahram@gmail.com · +45 93 99 95 14 · linkedin.com/in/shahramajloo"


# ---------------------------------------------------------------- styles ----
def configure(doc):
    st = doc.styles

    normal = st["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.line_spacing = 1.08

    rpr = normal.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for a in ("w:ascii", "w:hAnsi", "w:cs"):
        rfonts.set(qn(a), "Calibri")

    for hname, size, before, after in (("Heading 1", 12, 14, 4),
                                       ("Heading 2", 12, 10, 3)):
        h = st[hname]
        h.font.name = "Calibri"
        h.font.size = Pt(size)
        h.font.bold = True
        h.font.italic = False
        h.font.color.rgb = RGBColor(0, 0, 0)
        h.paragraph_format.space_before = Pt(before)
        h.paragraph_format.space_after = Pt(after)
        h.paragraph_format.keep_with_next = True
        h.paragraph_format.line_spacing = 1.0
        hrpr = h.element.get_or_add_rPr()
        hrfonts = hrpr.find(qn("w:rFonts"))
        if hrfonts is None:
            hrfonts = OxmlElement("w:rFonts")
            hrpr.append(hrfonts)
        for a in ("w:ascii", "w:hAnsi", "w:cs"):
            hrfonts.set(qn(a), "Calibri")
        for tag in ("w:color", "w:sz", "w:szCs", "w:u"):
            el = hrpr.find(qn(tag))
            if el is not None:
                hrpr.remove(el)
                hrpr.append(el)

    lb = st["List Bullet"]
    lb.font.name = "Calibri"
    lb.font.size = Pt(10.5)
    lb.font.color.rgb = RGBColor(0, 0, 0)
    lb.paragraph_format.space_after = Pt(3)
    lb.paragraph_format.line_spacing = 1.05

    for section in doc.sections:
        section.top_margin = Cm(2)
        section.bottom_margin = Cm(2)
        section.left_margin = Cm(2)
        section.right_margin = Cm(2)


def para(doc, text, style=None, bold=False, size=None, align=None,
         space_after=None, keep_with_next=None):
    p = doc.add_paragraph(style=style)
    r = p.add_run(text)
    if bold:
        r.bold = True
    if size:
        r.font.size = Pt(size)
    if align is not None:
        p.alignment = align
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    if keep_with_next is not None:
        p.paragraph_format.keep_with_next = keep_with_next
    return p


def h1(doc, text):
    pg = doc.add_paragraph(text, style="Heading 1")
    pg.paragraph_format.keep_with_next = True
    return pg


def h2(doc, text):
    pg = doc.add_paragraph(text, style="Heading 2")
    pg.paragraph_format.keep_with_next = True
    return pg


def bullet(doc, text):
    return doc.add_paragraph(text, style="List Bullet")


def name_block(doc, contact=CONTACT):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(NAME)
    r.bold = True
    r.font.size = Pt(17)
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(10)
    r2 = p2.add_run(contact)
    r2.font.size = Pt(9.5)


# --------------------------------------------------------------- letter ----
def letter(doc):
    name_block(doc)

    para(doc, "25 December 2026", space_after=8)
    for line in ("Sygna",
                 "Commissioning and Technical Project Management",
                 "Canary Wharf, London, United Kingdom"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Hiring Manager,", space_after=8)

    para(doc,
         "A system is not in operation because it has been energised. It is in operation when it "
         "has been started, loaded, failed on purpose, restarted and witnessed, and when someone "
         "other than the installer has signed that it behaves as the design said it would. That "
         "belief is the whole of commissioning management, and it is what I would bring to a lead "
         "role at Sygna: the burden of proof moved from the contractor's word to a record.")

    para(doc,
         "Your position in the market makes that discipline commercial. Ninety specialists, more "
         "than a hundred projects across 2024 and 2025, client-side commissioning for hyperscalers "
         "and contractor-side commissioning for general contractors, and since 1 July 2026 a "
         "majority owner in Apleona whose stated purpose is to accelerate your European roll-out. "
         "Growth of that kind is carried by lead commissioning managers who can run a playbook "
         "across countries without the quality dropping when the third project starts in a new "
         "market. Whether best-in-class commissioning services have actually been delivered is "
         "settled on site rather than in a brochure, and high-performance building solutions are "
         "only high-performance once they have been proven.")

    para(doc,
         "Denmark is one of your markets, which matters for practical reasons. I live near "
         "Copenhagen, I work in Danish and English, and travel of 50 to 75 percent across European "
         "projects is a condition I accept rather than a problem to solve. Weeks on site followed "
         "by handover documentation written at home is how I have worked for years.")

    para(doc,
         "One thing in the posting is worth naming. The title is lead commissioning manager, while "
         "the duties are written as support to the lead commissioning manager. Both fit the way I "
         "work. I carry my own scope from the first schedule to the signed handover, and I am "
         "comfortable being the person the lead relies on when a programme moves, because that is "
         "where the technical judgement is actually tested.")

    h2(doc, "Playbook before programme")
    para(doc,
         "A commissioning playbook is worth writing once and worth reading every week. Mine would "
         "carry the sequence from static completion through energisation, functional testing and "
         "integrated systems testing through to handing over to the FM teams, with the gateway "
         "criteria for "
         "each step written as questions that can be answered yes or no. A gateway that can be "
         "argued about is not a gateway.")

    para(doc,
         "Schedules come from that sequence, not from a wish to finish before a date. On 37 "
         "concurrent CAPEX projects of DKK 2 to 10 million each, progress, economy, risk and "
         "resources sat on one plan, and the plan was rebuilt every month against what had actually "
         "been witnessed. A look-ahead that nobody updates is a decoration.")

    h2(doc, "Witnessing is where the evidence is created")
    para(doc,
         "I have spent years on the witnessing side of the table: FAT and SAT, IQ, OQ and PQ under "
         "GMP, FDA and EMA requirements, with zero critical findings at handover. The method is the "
         "same whether the acceptance criteria come from a pharmaceutical validation plan or from a "
         "data centre commissioning level document. The test is written before the system is "
         "started, the criteria are numerical, the witness is named, and the result is filed where "
         "the next person can find it.")

    para(doc,
         "That is how I would run commissioning levels and integrated systems testing: L1 to L5 as a progression "
         "where each level earns the next, and IST as the moment the building proves itself as one "
         "system rather than as a list of equipment that each works on its own. In my experience "
         "the failures that reach the client are almost always interface failures: the chiller is "
         "fine, the BMS is fine, and the sequence that connects them was never witnessed end to end.")

    h2(doc, "The technical ground I stand on")
    para(doc,
         "My background is electrical and mechanical, with an authorisation in LV, MV and HV and an "
         "engineering education in plant design behind it. Data centre infrastructure is familiar "
         "territory: UPS and battery systems, cooling and chilled water, MV and HV switchgear, "
         "substations, EPMS and DCIM, and building controls from Siemens and Schneider. I have "
         "commissioned equipment and handed installations over to operations, including the "
         "documentation that made the handover acceptable. The work I know runs from design to "
         "post-handover: reviewing what is going to be installed, testing what was installed, and "
         "staying close enough afterwards to know whether it performs.")

    para(doc,
         "Pharmaceutical work I know from the inside, with clean utilities, qualification and an "
         "audit trail that had to survive inspectors. Power infrastructure, MV/LV distribution and "
         "substations come from the electrical side of my career. Historic buildings are the hardest of the sectors "
         "in your posting, because the building was not designed for the services that now have to "
         "pass through it, and I have worked in protected and heritage-sensitive buildings where "
         "every fixing needed a decision.")

    h2(doc, "Quality, risk and the paperwork that protects everyone")
    para(doc,
         "Quality assurance in commissioning is not an audit at the end. It is the inspection and "
         "test plan written at the start, the acceptance criteria agreed before the first witness "
         "arrives, and the deviation closed before the gateway is passed. I have worked with an ISO "
         "9001-based quality management system and with documented project and process audits. "
         "Method statements were reviewed before work started, and contract quality assurance meant "
         "the contractor's own self-inspection was checked rather than trusted.")

    para(doc,
         "Every line in the risk register has an owner and a date, and the top five risks are "
         "reviewed in the same meeting every week so that a slipping item moves up while there is "
         "still time to act. "
         "Health and safety follows the same logic. LOTO, risk assessment, permit discipline and "
         "near-miss reporting have been daily practice in 24/7 operations, and the records are "
         "kept because a record is the only proof that the system was followed.")

    h2(doc, "Handing over to the FM team")
    para(doc,
         "A handover is finished when the FM team can run the building without the commissioning "
         "team, and not before. In my own company every delivery closed with documentation and a "
         "handover, so the customer's operation could take over without us, and nothing was "
         "finished until that handover was accepted. The same standard applies here: as-built "
         "information, test records, operation and maintenance manuals, training completed, defects "
         "closed or formally accepted with a date.")

    para(doc,
         "The part of the cycle I have not practised as a discipline is post-occupancy evaluation "
         "and soft landings. I know the method and the reason for it, and I would expect to learn your version quickly, "
         "because the questions it asks are the ones I already ask in a handover review: does the "
         "building do what it promised, in the season it was designed for, with the people who "
         "actually use it.")

    h2(doc, "Leading people who do not report to me")
    para(doc,
         "Influence without authority is the shape of this job. The contractor has a programme, "
         "the designer has a drawing, the client has a date, and none of them reports to the "
         "commissioning manager. I have led 25 highly specialised colleagues across engineering, "
         "procurement and site organisations without owning their reporting lines, and a "
         "fourteen-person project team through daily prioritisation.")

    para(doc,
         "What makes that work is clarity and predictability. One list of open items with an owner "
         "and a date, one weekly review where the same five risks are read out, and one rule that a "
         "test is not passed until the evidence is filed. Five electricians and three apprentices "
         "under me learned that a checklist that is not signed is a rumour, and it is the same "
         "lesson on a commissioning programme with thirty subcontractors.")

    h2(doc, "Part of the solution")
    para(doc,
         "Your philosophy is to be part of the solution, not the problem, which is the principle I "
         "have worked by without ever naming it. A commissioning manager who only writes findings "
         "becomes a cost for the project. The useful version turns up with the finding, the proposed "
         "fix and the consequence of doing nothing, in the same conversation, and then helps the "
         "contractor close it. That is how you provide certainty to a client, and it is the reason "
         "I would rather be on site than in a report.")

    para(doc,
         "The values on your site read as a description of a handover: we think deeply, we "
         "communicate with clarity, we evolve constantly, we work with conscience, we provide "
         "certainty. I would add sustainability to that list, because the handover file is also "
         "where energy performance is either documented or lost. The report that nobody reads is the "
         "one written for the file; the one that gets read is short, factual, and sent on the day "
         "the witness stood there.")

    h2(doc, "The first ninety days on a project")
    bullet(doc,
           "First 30 days: read the commissioning playbook and the project programme against each "
           "other, walk every plant room and riser with the contractor's commissioning manager, "
           "confirm which gateways the client and the contract actually require, and put the open "
           "items list and the risk register in one place with owners and dates.")
    bullet(doc,
           "By day 60: the witnessing schedule agreed with dates and named witnesses, the "
           "inspection and test plan checked against the contract specification, the top five risks "
           "reviewed weekly, and the documentation structure agreed with the FM team so the "
           "handover file is built during the project rather than after it.")
    bullet(doc,
           "By day 90: the first gateways passed with evidence filed, the integrated systems test "
           "planned as a sequence with the trades that have to be present, a short weekly report to "
           "the lead and the client showing planned versus achieved, and the lessons from the first "
           "quarter written into the next project's playbook.")

    para(doc,
         "What I bring is a can-do attitude the posting asks for, the habit of finishing what a "
         "schedule started, and an interest in exceeding customer expectations rather than meeting "
         "them. The appeal of a high-performing team is that the standard is already set when you "
         "arrive, and working inside a schedule of delegated authority is familiar ground.")

    para(doc,
         "Practical details: I am based near Copenhagen, willing to travel 50 to 75 percent across "
         "for projects across Europe, and fluent in Danish and English with 20 years of international project "
         "work behind me. References and certificates are available on request, and I would welcome "
         "a conversation about which project would be first.")

    para(doc, "Yours sincerely,", space_after=18)
    p = doc.add_paragraph()
    r = p.add_run("Shahram Ajloo")
    r.bold = True


# ------------------------------------------------------------------- cv ----
def cv(doc):
    name_block(doc, CONTACT_CV)

    h1(doc, "Profile")
    para(doc,
         "Commissioning and technical project manager with 20+ years in building services, MEP and "
         "critical infrastructure, with hands-on work on mechanical and electrical systems and "
         "regulated production behind it. I work on the evidence side of a project: the "
         "playbook that sequences the work, the witnessing that creates the record, the quality "
         "gateways that hold the contractor to the specification, and the handover that leaves the "
         "FM team able to run the building. Behind that sits hands-on commissioning of electrical, "
         "mechanical and control systems, data centre infrastructure, LV to HV authorisation, and "
         "the habit of leading specialists across functions without owning their reporting lines.")

    h1(doc, "Priorities and Approach")
    bullet(doc,
           "Playbook and programme for commissioning. Sequence from static completion through "
           "energisation, functional testing and integrated systems testing to handover, with "
           "gateway criteria written as yes or no questions. Basis: 37 concurrent CAPEX projects of "
           "DKK 2 to 10 million each with progress, economy, risk and resources on one plan.")
    bullet(doc,
           "Witnessing and verification. FAT and SAT, IQ, OQ and PQ under GMP, FDA and EMA "
           "requirements, with zero critical findings at handover. Test procedure written before the "
           "system starts, numerical acceptance criteria, named witness and a filed result.")
    bullet(doc,
           "Levels and integrated systems testing. L1 to L5 followed as a progression "
           "where each level earns the next, and IST planned as one sequence with the trades that "
           "have to be present, because interface failures are what reach the client.")
    bullet(doc,
           "Mission-critical systems and data centre infrastructure. UPS and battery installations, "
           "standby generators, cooling and "
           "chilled water, MV and HV switchgear, substations, EPMS and DCIM, and building controls "
           "from Siemens and Schneider.")
    bullet(doc,
           "Quality assurance at the gateway. Inspection and test plans with acceptance criteria agreed "
           "in advance, witness testing against method statements, contractor coordination on the "
           "shop floor, ISO 9001-based quality management, documented project and process audits, "
           "and deviations closed before the gateway is passed.")
    bullet(doc,
           "Risk and health and safety. Risk register with owner and date, top five risks reviewed "
           "weekly, LOTO, risk assessment, permit discipline and near-miss reporting from 24/7 "
           "operations where the record was the only proof.")
    bullet(doc,
           "Documentation and audit trail. Test procedures, witnessed results, as-built information, O&M "
           "manuals, defect lists and compliance records structured so a client, an auditor "
           "or an FM team can follow the project without asking me. A clear audit trail is the only "
         "defence a commissioning manager has when a system fails in service two winters later.")
    bullet(doc,
           "Handover to FM teams. Documentation and training completed, defects closed or formally "
           "accepted with a date, and nothing signed off until the receiving operation could run the "
           "building without the commissioning team.")
    bullet(doc,
           "Leading without authority. 25 highly specialised colleagues across engineering, "
           "procurement and site organisations led without owning their reporting lines, plus a "
           "fourteen-person project team and five electricians with three apprentices.")
    bullet(doc,
           "Client communication. Weekly planned versus achieved, one page with the numbers and the "
           "decisions needed, and monthly reporting to management and client across 37 projects in "
           "SAP.")
    bullet(doc,
           "Sector range. Data centres and mission-critical facilities, pharmaceutical laboratory and "
           "cleanroom environments under GMP, power infrastructure, energy projects and MV/LV substations, "
           "commercial office and industrial buildings, gigafactory-scale production halls, and "
           "protected or heritage-sensitive buildings.")
    bullet(doc,
           "Practical mobility. Danish base near Copenhagen, 50 to 75 percent travel across European "
           "projects accepted, Danish and English as working languages, and full LV/MV/HV "
           "authorisation for the electrical side of commissioning.")

    h1(doc, "Experience")

    para(doc, "Data Power Consultant ApS · Copenhagen · CTO, AI department, and authorised marine "
              "engineer (LV/MV/HV) responsible for electrical engineering and ventilation",
         bold=True, space_after=2)
    para(doc, "2024 - present · full P&L responsibility, 4-10 specialists", space_after=3)
    bullet(doc,
           "Industrial and technical applications for business customers: requirement analysis, "
           "system architecture, integration with the customer's own systems, commissioning and a "
           "handover the customer's operation could run without us.")
    bullet(doc,
           "Infrastructure for data centres delivered and documented: UPS and battery systems, standby "
           "generators, cooling, "
           "power monitoring (EPMS) and DCIM, with test records and handover documentation.")
    bullet(doc,
           "Matrix leadership of two parallel organisations with shared people and one combined "
           "plan, with written rules on what takes precedence.")

    para(doc, "ELOHVAC ApS · Copenhagen · Owner and technical director, authorised marine engineer "
              "(LV/MV/HV)", bold=True, space_after=2)
    para(doc, "May 2023 - November 2026 · full P&L responsibility, 5 electricians and 3 apprentices",
         space_after=3)
    bullet(doc,
           "Electrical, ventilation and climate installations for business customers, from first "
           "call to handed-over installation, with planning, materials, subcontractors, quality "
           "assurance and handover documentation.")
    bullet(doc,
           "Contract quality assurance and self-inspection on every site: measurement protocols, "
           "logged deviations, defect lists and zero critical findings in the service agreements.")
    bullet(doc,
           "Protection, access control and monitoring systems (ABA/ABV, PDS, fibre) installed, "
           "tested and handed over with as-built documentation.")

    para(doc, "Novo Nordisk A/S · Kalundborg and Bagsværd · Senior commissioning engineer and "
              "project leader, electrical systems", bold=True, space_after=2)
    para(doc, "November 2022 - July 2024 · 37 concurrent CAPEX projects, DKK 2-10 million each",
         space_after=3)
    bullet(doc,
           "Commissioning and qualification with FAT and SAT, IQ, OQ and PQ under GMP, FDA and EMA "
           "requirements, and zero critical findings at handover.")
    bullet(doc,
           "Electrical systems and utilities: switchboards and controls, UPS, emergency lighting, "
           "ABA/ABV access control and PDS, with fault-finding through A3, 5 Why and Ishikawa.")
    bullet(doc,
           "Team leadership of 25 highly specialised colleagues across engineering, procurement and "
           "site organisations, with monthly reporting to management and client in SAP.")

    para(doc, "Ventek-Air · Copenhagen · Project and workshop manager", bold=True, space_after=2)
    para(doc, "January 2022 - November 2022 · 14-person project team, 11 concurrent projects",
         space_after=3)
    bullet(doc,
           "Eleven construction projects of DKK 2 to 10 million from specification to formal "
           "handover, with tender, contract basis, subcontractors and delivery packages.")
    bullet(doc,
           "Daily board meetings and bottleneck analysis, and standardised workflows that lifted "
           "delivery capacity with the same team.")

    para(doc, "Biofos (Lynetten) · Copenhagen · Maintenance and operations manager, workshop "
              "technician", bold=True, space_after=2)
    para(doc, "August 2017 - January 2022 · 24/7 shift operation, critical infrastructure",
         space_after=3)
    bullet(doc,
           "Critical electrical and mechanical operations with pumps, HVAC, high-voltage switchgear "
           "and SCADA, including preventive maintenance and acute fault-finding on all three shifts.")
    bullet(doc,
           "5S, standard work and PDCA on workshop and stores, with LOTO, risk assessment and "
           "near-miss reporting as daily practice.")

    para(doc, "ARJ Engineering · Tehran · Electromechanical technician and production team leader",
         bold=True, space_after=2)
    para(doc, "December 2003 - March 2010 · 12 technicians, fitters and engineers", space_after=3)
    bullet(doc,
           "Machine workshop production of electric motors, pumps and submersible pumps, with "
           "tolerance-critical machining and final inspection and testing against the drawing.")
    bullet(doc,
           "Shift planning, materials management and target steering, with root cause analysis and "
           "corrective actions on recurring defects.")

    h1(doc, "Education")
    para(doc, "B.Tech degree (EQF6), Technology Management and Mechanical Engineering · Copenhagen "
              "School of Marine Engineering & Technology Management · 2017-2022 · GPA 7.6/12",
         space_after=3)
    para(doc, "Electromechanical Engineering degree (EQF6), Electrical and Mechanical Plant Design · "
              "Tehran Technical University · 1999-2003", space_after=3)
    para(doc, "Authorised marine engineer (elautoriseret maskinmester), LV/MV/HV · Danish Safety "
              "Technology Authority · May 2023", space_after=3)
    para(doc, "PRINCE2, certified project manager · AXELOS/PeopleCert", space_after=3)
    para(doc, "STCW, engine room watchkeeping (A-III/1) and designated security duties · Danish "
              "Maritime Authority · 2021-2023", space_after=3)
    para(doc, "Refrigeration and climate systems (AMU) · Mercantec · 2021", space_after=3)
    para(doc, "HF, mathematics and physics · VUC · 2012-2017", space_after=3)

    h1(doc, "Skills")
    para(doc, "Witnessing and commissioning: commissioning management, levels L1 to L5, integrated "
              "systems testing, witnessing, FAT and SAT, IQ, OQ and PQ, inspection and test plans, "
              "snagging and defect closeout, handover and post-occupancy review.")
    para(doc, "Building services and MEP: HVAC, chillers and chilled water, BMS and controls, UPS and "
              "batteries, standby generators, MV/LV and HV switchgear, substations, EPMS and DCIM, fire and "
              "access systems, "
              "electrical distribution and lighting.")
    para(doc, "Quality and compliance: ISO 9001 quality management, QA/QC, contract quality "
              "assurance, GMP validation, deviation and change control, audit readiness, operation "
              "and maintenance documentation, and as-built records.")
    para(doc, "Project and programme: PRINCE2, stage gates, schedules and look-ahead plans, risk "
              "registers, RACI, resource planning, CAPEX portfolios, contract and subcontractor "
              "management, P&L responsibility.")
    para(doc, "Health, safety and site: LOTO, risk assessment, permit to work, near-miss reporting, "
              "toolbox talks and site inductions, with 24/7 operations experience.")
    para(doc, "Leadership: functional and matrix leadership, situational leadership (SLII), "
              "one-to-one coaching, MUS, GROW, SBI, stakeholder management, conflict handling, "
              "team charters, escalation ladders and a written rule that decisions sit in the "
              "system rather than in a person.")
    para(doc, "Systems and data: SAP ERP, CMMS, Microsoft Project, Power BI, Python, and reporting "
              "built from the source system rather than from a hand-maintained spreadsheet.")
    para(doc, "Site practice: plant room walkdowns, static completion checks, energisation under "
              "LOTO, pre-start checks, snagging rounds, witness scheduling and defect closeout on "
              "live sites with other trades working around the test.")
    para(doc, "Languages: Danish (native), English (professional working proficiency), Persian "
              "(native).")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    doc.add_page_break()
    cv(doc)

    # Ingen overskrift eller stillingslinje må stå alene nederst på en side.
    paras = doc.paragraphs
    for i, pg in enumerate(paras):
        if pg.style.name in ("Heading 1", "Heading 2"):
            pg.paragraph_format.keep_with_next = True
        if (pg.style.name == "Normal" and pg.runs and pg.runs[0].bold
                and "\u00b7" in pg.text and i + 1 < len(paras)):
            pg.paragraph_format.keep_with_next = True
            nxt = paras[i + 1]
            if nxt.style.name == "Normal":
                nxt.paragraph_format.keep_with_next = True

    core = doc.core_properties
    core.title = "Application: Lead Commissioning Manager - Sygna"
    core.author = "Shahram Ajloo"
    core.subject = "Cover letter and CV"
    core.keywords = ("commissioning management, building services, data centre, witnessing, "
                     "integrated systems testing, quality assurance, handover")
    core.language = "en-GB"

    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
