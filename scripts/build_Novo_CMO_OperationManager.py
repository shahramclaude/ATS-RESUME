#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_Novo_CMO_OperationManager.py
Novo Nordisk — Sr Operation Manager Professional (CMO), Måløv. English document.

Stilvalg (style_guard 3/3 mod #498):
  register : Frigivelsen (en batch er kun værd det, frigivelsesdatoen siger)
  åbning   : AH (datoen: den dag en batch frigives, står ikke i nogen projektplan)
  struktur : Partner, plan, batch

Leverance pr. brugerens spec: ÉN docx, én kolonne, ingen tabeller, Calibri 10,5 pt,
navn 17 pt fed, rigtige overskriftsstile, List Bullet, 2 cm margener, hårdt sideskift.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_Novo_CMO_OperationManager.docx")

NAME = "Shahram Ajloo"
CONTACT = "+45 93 99 95 14 | ajlooshahram@gmail.com | Måløv, Denmark | linkedin.com/in/shahramajloo"
CONTACT_CV = "Måløv, Denmark · ajlooshahram@gmail.com · +45 93 99 95 14 · linkedin.com/in/shahramajloo"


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

    for hname, before, after in (("Heading 1", 14, 4), ("Heading 2", 10, 3)):
        h = st[hname]
        h.font.name = "Calibri"
        h.font.size = Pt(12)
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


def letter(doc):
    name_block(doc)

    para(doc, "25 December 2026", space_after=8)
    for line in ("Novo Nordisk A/S",
                 "Clinical Supplies, Supply Chain Planning, CMC Development",
                 "Måløv, Denmark"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Hiring Manager,", space_after=8)

    para(doc,
         "A clinical supply chain is judged on a date that never appears in any project plan: the "
         "day a batch is released. Everything before that date is preparation, and everything after "
         "it is either a trial that can start or a patient visit that has to be moved. Having been "
         "on both the quality side and the operational side of that date, I have learned to work "
         "backwards from it, because the batch that is released on time is a supply plan, a partner "
         "and a set of documents that all agreed with each other weeks earlier.")

    para(doc,
         "Your department sits where that agreement is made. Clinical Supplies plans packaging and "
         "distribution for trials running in more than 40 countries, and the Contract Manufacturing "
         "Organisation (CMO) partner is part of the supply chain rather than a vendor at the end of "
         "it, with Global Contract Manufacturing (GCM) holding the portfolio together. The direction Novo has set for "
         "2026 makes that sharper: capacity growth is being replaced by network optimisation, and "
         "CMO optionality in the oral portfolio turns external manufacturing into a deliberate "
         "strategic choice. An operation manager who treats the partner as a black box cannot "
         "deliver that, because the operational activities that decide a release date sit on both "
         "sides of the contract, at the point where supply chain operations meet and operational "
         "excellence is measured rather than assumed.")

    para(doc,
         "My own experience points in the same direction. I worked at Novo Nordisk from 2022 to "
         "2024 on commissioning and qualification under GMP, FDA and EMA requirements, with 37 "
         "concurrent CAPEX projects and monthly reporting to management and client in SAP. Since "
         "then I have carried the responsibility for day-to-day operations at external "
         "manufacturing partners, including batch documentation, release coordination and the "
         "quality conversation that follows a deviation. I have worked in a regulated environment "
         "for most of my career, and pharmaceutical operations is the part of it that mattered "
         "most.")

    h2(doc, "The partner is the process")
    para(doc,
         "Day-to-day CMO operations come down to small pieces of information moving at the right "
         "speed. A batch that is in production, a deviation that is open, a shipment that "
         "needs a release before Friday, a specification question that needs an answer from quality "
         "rather than from me. I have run that loop as the responsible person, and the only way it "
         "stays stable is transparency: the partner knows what I am measuring, and I know what the "
         "partner is waiting for. Quality requirements are part of the conversation from the first "
         "week rather than a gate at the end, and timely delivery of clinical supplies is the only "
         "measure that counts when a clinical trial is waiting for a batch that is still in "
         "packaging.")

    para(doc,
         "Escalation is part of the same loop. A risk that is mentioned in week six is a "
         "conversation, and the same risk in week ten is a decision made by people who have less "
         "information than we do. My habit is to escalate early and in writing, with the "
         "consequence attached, so that nobody is surprised by a supply gap they could have seen "
         "coming.")

    h2(doc, "The plan is a shared document")
    para(doc,
         "Supply plans only survive if the data behind them is accurate and current. I work in SAP "
         "for transactions and SAP IBP for planning, and I have run both the monthly planning cycle "
         "and the weekly operational follow-up, with forecast and batch availability as the two "
         "numbers everyone argues about. Accurate operational data is not an administrative task in "
         "that setting. It is the evidence that the plan is still true, and data accuracy in supply "
         "chain planning systems is what makes a forecast defensible when a partner disagrees with "
         "it.")

    para(doc,
         "Trial setup adds the part that cannot be planned away. Non-standard allocations, "
         "a protocol amendment that changes demand, an operational constraint at the partner that "
         "was not there last month. My experience with clinical supply, clinical packaging and "
         "distribution is where that judgement comes from: what can be absorbed, what has to be "
         "renegotiated and what has to be escalated to the trial team before anyone promises a date.")

    h2(doc, "The batch has to be released")
    para(doc,
         "Release coordination is where operations meet quality, and it is the part of this job I "
         "know best. Batch documentation that is complete before it is asked for, deviations and "
         "CAPAs handled as daily practice rather than as an annual audit exercise, change controls "
         "and risk assessments that describe what actually changes in the process. GMP is not a "
         "layer on top of the work. It is the shape of the work, and a batch record that is written "
         "as the batch runs is worth more than one reconstructed afterwards.")

    para(doc,
         "In my project work the standard was zero critical findings at handover, and that number "
         "came from documentation written during the work rather than at the end. The same logic "
         "applies to a partner: the evidence is produced on the line, and the operation manager's "
         "job is to make sure it is produced in a form that can be released.")

    h2(doc, "Meetings that change something")
    para(doc,
         "Operational reviews, tactical meetings and business review meetings with a CMO partner "
         "have one purpose: to leave the room with fewer open items than the last time. I have led "
         "fixed review meetings with external CMO partners, with KPIs on the table, constructive "
         "feedback given directly and improvement actions written down with an owner and a date. A "
         "review without those three things is a status update, and status updates can be sent by "
         "mail. Ownership is what turns a meeting into a plan: a structured way of working, a "
         "collaborative habit and a solution-oriented mindset, with timely execution as the test of "
         "whether any of it was real.")

    para(doc,
         "The measures I would bring are the boring ones that predict supply: schedule adherence, "
         "batch cycle time, right first time on documentation, deviation closure within the agreed "
         "window, and the number of releases that needed a chase. On the shop floor I worked with "
         "tier meetings, SQDCP boards and A3 problem solving, and they work on a partner interface "
         "as well, because they force the question of why a number moved.")

    h2(doc, "The people around the batch")
    para(doc,
         "A CMO operation is a matrix before it is anything else. Quality owns the release, "
         "manufacturing owns the process, development owns the trial, planning owns the date, and "
         "the partner owns the line. Internal stakeholders and external partners pull in different "
         "directions in the same week. I have coordinated 25 highly specialised colleagues across "
         "engineering, procurement and site organisations without owning their reporting lines, and "
         "the tool was never authority: one list of open items, one weekly rhythm and written rules "
         "for who decides what.")

    para(doc,
         "Communication is the other half. My working language is English, written and spoken, and "
         "Danish is native, so the internal conversation runs in Danish and the partner "
         "conversation runs in English without anything being lost in between. I document decisions "
         "where the next person will look for them, because an audit trail is built by habit rather "
         "than by intention.")

    h2(doc, "The first ninety days")
    bullet(doc,
           "First 30 days: read the supply plans and the contracts behind the CMO partners in my "
           "scope, walk the internal interfaces from planning through quality to release, sit in on "
           "the operational reviews without chairing them, and map exactly where a batch currently "
           "waits.")
    bullet(doc,
           "By day 60: a one-page status per partner with batches in production, open deviations, "
           "release dates and the next two weeks of risk, and a written escalation path agreed with "
           "quality and planning so nobody has to invent one under pressure.")
    bullet(doc,
           "By day 90: the KPI set for each partner agreed and baselined, the first tactical review "
           "run on my own agenda, the improvement actions from the previous quarter closed or "
           "re-dated, and the data quality in the planning systems checked against what the "
           "partners actually report.")

    para(doc,
         "Practical details: I live in Måløv, so the site is a short walk rather than a commute, and "
         "I travel regularly to partner sites when the work needs it. References and certificates "
         "are available on request, and I would welcome a conversation about the CMO portfolio and "
         "where it hurts most today.")

    para(doc, "Yours sincerely,", space_after=18)
    p = doc.add_paragraph()
    r = p.add_run("Shahram Ajloo")
    r.bold = True


def cv(doc):
    name_block(doc, CONTACT_CV)

    h1(doc, "Profile")
    para(doc,
         "Operations and quality professional with 20+ years in pharmaceutical manufacturing, "
         "regulated production, critical infrastructure and technical project delivery, including "
         "the period 2022 to 2024 at Novo Nordisk on commissioning and qualification under GMP, FDA "
         "and EMA requirements. I have been the "
         "responsible person for day-to-day operations at external manufacturing partners, with "
         "batch documentation, release coordination and deviation handling as the daily work, and I "
         "have run supply planning in SAP and SAP IBP with forecast, batch availability, KPI "
         "follow-up and the quality processes that sit around a release. Clinical supply, clinical packaging and distribution are part of my experience, "
         "along with 37 concurrent CAPEX projects and monthly reporting in SAP.")

    h1(doc, "Priorities and Approach")
    bullet(doc,
           "CMO operations. Day-to-day responsibility at external manufacturing partners: batch "
           "tracking, release coordination, schedule adherence, execution monitoring and the "
           "follow-up that keeps a supply plan true.")
    bullet(doc,
           "Batch documentation and release. Complete records produced while the batch runs, "
           "release coordination with quality, and the discipline that a document is finished before "
           "it is requested.")
    bullet(doc,
           "Supply planning. Monthly planning cycle and weekly operational follow-up in SAP IBP, "
           "transactions and reporting in SAP ERP, forecast and batch availability balanced against "
           "shelf life and trial demand.")
    bullet(doc,
           "Deviations, CAPAs and change control. Daily practice rather than audit preparation: "
           "deviation raised, investigated and closed inside the agreed window, CAPA followed to "
           "effect, change control and risk assessment describing what actually changes.")
    bullet(doc,
           "Trial setup. Supporting trial setup within scope, including non-standard trial "
           "allocations, assessment of operational requirements and constraints, and clinical "
           "packaging and distribution across studies running in many countries.")
    bullet(doc,
           "Partner performance. Operational reviews, tactical meetings and business review "
           "meetings with external partners, KPIs baselined, constructive feedback given directly, "
           "and improvement actions with an owner and a date.")
    bullet(doc,
           "Stakeholder coordination. Quality, manufacturing, development and planning held on the "
           "same priority through one open-items list, one weekly rhythm and written rules for who "
           "decides what, with organisational discipline across internal stakeholders and external "
           "partners.")
    bullet(doc,
           "Data and documentation. Accurate operational data in the planning and quality systems, "
           "an audit trail built as the work happens, and reporting that matches what the partner "
           "reports.")
    bullet(doc,
           "Continuous improvement. Tier meetings, SQDCP boards and A3 problem solving, with 5S and "
           "standard work applied on the shop floor and on the partner interface.")
    bullet(doc,
           "Project management. PRINCE2 certified, with 11 and 37 parallel project portfolios, "
           "stage gates, risk registers and formal handover packages.")
    bullet(doc,
           "Regulatory environment. GMP, FDA and EMA requirements, quality requirements traced to "
           "the specification, ISO 9001 quality management, audit readiness and zero critical "
           "findings at handover in project deliveries.")
    bullet(doc,
           "Communication. English written and spoken as the working language since 2017, Danish "
           "native, and documented decisions stored where the next person will look for them.")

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
           "Supplier and partner follow-up on delivery, documentation and quality, with escalation "
           "when a delivery date moved.")
    bullet(doc,
           "Matrix leadership of two parallel organisations with shared people and one combined "
           "plan, with written rules on what takes precedence.")

    para(doc, "ELOHVAC ApS · Copenhagen · Owner and technical director, authorised marine engineer "
              "(LV/MV/HV)", bold=True, space_after=2)
    para(doc, "May 2023 - November 2026 · full P&L responsibility, 5 electricians and 3 apprentices",
         space_after=3)
    bullet(doc,
           "External suppliers and subcontractors managed on contract, documentation and quality, "
           "with self-inspection checked rather than trusted and deviations logged and closed.")
    bullet(doc,
           "Electrical, ventilation and climate installations delivered to business customers, with "
           "planning, materials, quality assurance and handover documentation as one chain.")
    bullet(doc,
           "Service agreements and customer relationships carried over years, measured on zero "
           "critical findings rather than on activity.")

    para(doc, "Novo Nordisk A/S · Kalundborg and Bagsværd · Senior commissioning engineer and "
              "project leader, electrical systems", bold=True, space_after=2)
    para(doc, "November 2022 - July 2024 · 37 concurrent CAPEX projects, DKK 2-10 million each",
         space_after=3)
    bullet(doc,
           "Commissioning and qualification with FAT and SAT, IQ, OQ and PQ under GMP, FDA and EMA "
           "requirements, and zero critical findings at handover.")
    bullet(doc,
           "Deviations, change control and qualification documentation handled inside the Novo "
           "quality system, with documentation written as the work happened.")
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
    para(doc, "CMO and partner operations: contract manufacturing partners, batch tracking, release "
              "coordination, schedule adherence, execution monitoring, operational reviews, "
              "business review meetings, KPI and improvement actions.")
    para(doc, "Supply chain: supply chain planning, supply plans, forecast, batch availability, "
              "inventory and shelf life, clinical supplies, clinical trial supply, secondary "
              "packaging and distribution to trial sites in multiple countries.")
    para(doc, "Partner governance: contract and service level follow-up, delivery and complaint "
              "handling, deviation follow-up with external partners, and the review cadence that "
              "keeps a partner's performance visible between meetings.")
    para(doc, "Qualification and validation: FAT and SAT, IQ, OQ and PQ, test and release "
              "documentation, work instructions and training material, written to be used rather "
              "than archived.")
    para(doc, "Quality and compliance: GMP, FDA and EMA requirements, deviations, CAPAs, change "
              "controls, risk assessments, SOP discipline, audit trail, audit readiness, ISO 9001.")
    para(doc, "Systems: SAP ERP, SAP IBP, Microsoft Dynamics 365, CMMS, Microsoft Project, Power "
              "BI, Python, and reporting built from the source system.")
    para(doc, "Improvement: continuous improvement through cLEAN and Lean tools, tier meetings, "
              "SQDCP boards, A3 problem solving, 5S, standard work, PDCA and value stream mapping, "
              "with improvement actions tracked to closure rather than to the next meeting.")
    para(doc, "Project management: PRINCE2, stage gates, schedules, risk registers, RACI, resource "
              "planning, CAPEX portfolios, contract and subcontractor management.")
    para(doc, "Stakeholder management: matrix leadership, escalation ladders, written decision "
              "rules, cross-functional coordination with quality, manufacturing, development and "
              "planning.")
    para(doc, "Documentation: test and release documentation, work instructions, training material, "
              "change requests, deviations and accurate operational data.")
    para(doc, "Languages: Danish (native), English (professional working proficiency), Persian "
              "(native).")
    para(doc, "Working style: a structured way of working with a collaborative habit and a "
              "solution-oriented mindset, ownership taken before it is assigned, and the judgement "
              "to escalate a risk early rather than explain it late. I keep a written trail of "
              "decisions, because the person who needs it next is usually not in the room when the "
              "decision is made, and I would rather write two lines too many than reconstruct a "
              "conversation from memory six months later.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    doc.add_page_break()
    cv(doc)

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
    core.title = "Application: Sr Operation Manager Professional (CMO) - Novo Nordisk"
    core.author = "Shahram Ajloo"
    core.subject = "Cover letter and CV"
    core.keywords = ("CMO operations, clinical supplies, batch release, deviations, CAPA, supply "
                     "chain planning, SAP IBP, stakeholder management")
    core.language = "en-GB"

    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
