#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_LEO_ExternalManufacturingLead.py
LEO Pharma — External Manufacturing Lead, Ballerup (Job ID 5116). English CV with a short introduction.

Opslaget: "You do not need to upload a cover letter, but feel free to add a few sentences in your resume
or CV on why this position has your interest." Derfor ét CV-dokument med introduktion øverst, intet brev,
intet foto.

Stilvalg (style_guard 3/3 mod #520):
  register : The partner who has to say yes
  åbning   : E
  struktur : Supply, partners, evidence
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_LEO_ExternalManufacturingLead.docx")

NAME = "Shahram Ajloo"
CONTACT = "+45 93 99 95 14 | ajlooshahram@gmail.com | Måløv, Denmark | linkedin.com/in/shahramajloo"
ROLE_LINE = "External Manufacturing Lead · LEO Pharma · Job ID 5116"


def configure(doc):
    st = doc.styles

    normal = st["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.line_spacing = 1.05

    rpr = normal.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for a in ("w:ascii", "w:hAnsi", "w:cs"):
        rfonts.set(qn(a), "Calibri")

    for hname, before, after in (("Heading 1", 10, 3), ("Heading 2", 8, 3)):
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
    lb.paragraph_format.space_after = Pt(2)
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


def bullet(doc, text):
    return doc.add_paragraph(text, style="List Bullet")


def page_break(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.add_run().add_break(WD_BREAK.PAGE)


def name_block(doc):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(NAME)
    r.bold = True
    r.font.size = Pt(17)

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(2)
    r2 = p2.add_run(CONTACT)
    r2.font.size = Pt(9.5)

    p3 = doc.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p3.paragraph_format.space_after = Pt(10)
    r3 = p3.add_run(ROLE_LINE)
    r3.font.size = Pt(9.5)
    r3.italic = True


def cv(doc):
    name_block(doc)

    h1(doc, "Why this role")

    para(doc,
         "A product that LEO Pharma does not make itself, a partner who does, and a supply to market that "
         "depends on both. External manufacturing is where specification, quality and cost are agreed with "
         "somebody outside the company and then held for years. That is the part of pharmaceutical work I "
         "have been closest to: the meeting point between a supplier, a requirement and a release decision.")

    para(doc,
         "What I do not bring belongs in the first paragraph, so nothing has to be clarified later. I have "
         "not been accountable for external manufacturing, I have not managed a contract manufacturing "
         "partner, and I have not owned a commercial supply chain. What I have done is specify, buy, "
         "negotiate and follow up on suppliers from the technical side, in an environment where the "
         "documentation had to satisfy an inspector before anything was released.")

    para(doc,
         "The posting asks for eight years in the pharmaceutical industry. Close to two of them are Novo "
         "Nordisk inside a GMP organisation, and more than five years of pharma and medtech work sit around "
         "that period in projects and supply. I will not stretch it into eight years in a pharma supply "
         "chain. I will argue that the work this role is made of, which is making an agreement with an "
         "outside party hold in practice, is what I have been doing, one step removed from the product.")

    para(doc,
         "LEO Pharma has 118 years in medical dermatology and close to 100 million people having a better "
         "day because of the medicines, and external manufacturing is a growing part of how that "
         "continues. I am applying because the difficult half of this job is the half I know: the partner "
         "who has to deliver what was agreed, on somebody else's schedule.")

    h1(doc, "Profile")

    para(doc,
         "Technical project and operations manager with more than five years in pharmaceutical and medtech "
         "environments, including close to two years at Novo Nordisk in a cGMP organisation with FDA and EMA "
         "requirements around the work. Supplier relationship management from the technical side: suppliers and "
         "contractors specified, purchased and followed up, scope, price and schedule negotiated, and "
         "supplier designs, certificates and documentation reviewed personally.")

    para(doc,
         "Non-conformances, CAPA and change control handled as daily practice, with root cause, impact assessment "
         "and closure in writing. Has worked under both GMP and GDP, and through qualification and handover "
         "of equipment where documentation and traceability were conditions for release rather than "
         "paperwork around it.")

    para(doc,
         "Used to leading complex, cross-functional initiatives without owning every resource: 37 concurrent "
         "CAPEX projects, up to 25 specialists across production, quality, procurement and vendors, and "
         "escalations to senior management written down so the decision could be followed afterwards. Project "
         "management and business acumen from an owner led business, where price, quality and delivery were "
         "argued in the same meeting. Danish "
         "and English at professional level, Persian as native, based in Måløv and able to work in Ballerup.")

    h1(doc, "How I read the role")

    para(doc,
         "LEO Pharma describes a culture where We build trusted relationships and deliver with impact, and "
         "where We focus on where we can make the greatest difference and have the courage to explore new "
         "possibilities. A supplier relationship is exactly that: trust built on the small deliveries going "
         "right, and on the conversation when one of them does not.")

    para(doc,
         "It also says that We collaborate across boundaries and take accountability for our part, and that "
         "you can grow, contribute with confidence, and make a meaningful difference together with others. "
         "That matches how I have worked across production, quality, suppliers and authorities, where the "
         "part I owned was the part I answered for, including the week it went wrong.")

    para(doc,
         "The Curiosity Beyond programme and the note that embracing differences creates a workplace where "
         "we can all thrive and innovate describe a company I would fit into, and We value teamwork, "
         "innovation, and a shared commitment to excellence is the standard I have tried to hold in my own "
         "teams. A flat organizational structure empowers you to make a visible impact, which is one of the "
         "reasons this role interests me: the distance between a decision and the person who has to carry it "
         "out looks short.")

    para(doc,
         "We are global leaders in medical dermatology, and the ambition to go beyond the skin to make a "
         "lasting impact is a clear enough purpose to work towards. I recognise the value of recognizing "
         "that our different perspectives, backgrounds, and attitudes enable us to make the best decisions, "
         "because the supplier meeting is usually where those differences show up first.")

    h1(doc, "External partners and supplier relationships")

    bullet(doc,
           "Suppliers specified, selected and followed up from the technical side: what was ordered, what "
           "arrived, what had to be documented before acceptance, and who signed it off.")
    bullet(doc,
           "Contracts negotiated and bought, with scope, price, schedule and acceptance criteria written into the "
           "contract before the first delivery rather than after the last one.")
    bullet(doc,
           "Tender material written by me: technical descriptions, specifications and requirements complete "
           "enough that a supplier could price the work without a meeting.")
    bullet(doc,
           "Supplier documentation reviewed personally, including electrical design, technical "
           "specifications, certificates and manuals for industrial equipment.")
    bullet(doc,
           "Deviations from a supplier followed to a written conclusion, with the cost of the delay recorded "
           "where the business would see it.")
    bullet(doc,
           "Strategic collaborations with suppliers and partners, including the ones that started as a single "
           "project and became a standing relationship. Service commitments and KPIs followed up monthly, "
           "including the conversation when a supplier underdelivered.")
    bullet(doc,
           "No CMO accountability and no external manufacturing responsibility so far. The partner side of "
           "the work, which is the part I have done, is the part I would be building on.")

    h1(doc, "GxP, deviations and change control")

    bullet(doc,
           "Deviations, CAPA and change control handled as daily practice in a regulated environment, with "
           "root cause found and closure recorded instead of assumed.")
    bullet(doc,
           "GMP and GDP both, including storage and distribution requirements, so the regulated chain is "
           "familiar from more than one side.")
    bullet(doc,
           "Complaints and non-conformances taken to a written conclusion with the supplier and the customer "
           "in the same loop, and the lesson fed back into the specification.")
    bullet(doc,
           "Change control with the impact assessed before the change was made: what it touched, whether it "
           "reached regulatory filings, who had to approve it, and how it would be verified.")
    bullet(doc,
           "Qualification and handover through FAT, SAT and IQ/OQ/PQ, with acceptance criteria agreed in "
           "advance and documentation assembled while the work happened.")
    bullet(doc,
           "FDA and EMA requirements around the projects I ran, and inspections passed with zero critical "
           "findings because the deviations were raised during the work.")

    h1(doc, "Cross-functional execution and escalation")

    bullet(doc,
           "37 concurrent CAPEX projects with production, quality, finance and authorities around them, each "
           "with its own schedule and its own owner in the business.")
    bullet(doc,
           "Up to 25 specialists coordinated across production, quality, automation and vendors, with one "
           "plan and one set of priorities for all of them.")
    bullet(doc,
           "Initiatives led without owning the people in them, which is the normal condition when the "
           "technical, the regulatory and the commercial view have to land in one decision.")
    bullet(doc,
           "Escalation to senior management as a written decision, with options, consequences and a "
           "recommendation, so the answer could be carried out the same week.")
    bullet(doc,
           "Stakeholders at every level in the same week: a technician on the floor, a site manager and a "
           "director who wanted three sentences.")
    bullet(doc,
           "International collaboration with teams and suppliers across cultures and time zones, with English "
           "as the working language and schedules that crossed borders.")

    h1(doc, "Supply, cost and risk")

    bullet(doc,
           "Supply chain strategy at the level I have worked at: which supplier, which route, which buffer, "
           "decided before the schedule was fixed rather than after it slipped.")
    bullet(doc,
           "Robust compliant supply and uninterrupted supply are the same promise, and it is kept with "
           "buffers, honest capacity figures and a plan for the week the partner cannot deliver.")
    bullet(doc,
           "Risk management in practice: what could stop a delivery, who would notice first, what the "
           "fallback was, and who owned it.")
    bullet(doc,
           "Problem solving with the supplier in the room rather than over email, and the answer written "
           "down before anyone left.")
    bullet(doc,
           "Continuous optimisation and standardisation of department processes, with the variants named "
           "and reduced rather than tolerated.")
    bullet(doc,
           "Planning and resource management across eleven parallel projects and fourteen people, with one "
           "overview and one weekly review instead of eleven separate truths.")
    bullet(doc,
           "Cost follow-up with full profit and loss accountability in an owner led business, where price, "
           "quality and delivery were argued in the same meeting.")
    bullet(doc,
           "Risk assessed before execution and followed during it: what could stop the delivery, who would "
           "notice first, and what the fallback was.")
    bullet(doc,
           "Technical stock and spare parts responsibility, including purchasing, min and max levels, goods "
           "receipt and the supplier contact that keeps a critical part available.")
    bullet(doc,
           "Critical operations around the clock with uptime obligations, where the supply of a service had "
           "the same weight as the supply of a product.")
    bullet(doc,
           "Continuous improvement kept as a list with value, effort, owner and date, re-ranked rather than "
           "extended when the month ran out.")

    h1(doc, "Selected results")

    bullet(doc,
           "37 concurrent CAPEX projects in a GMP environment delivered to handover with zero critical "
           "findings at inspection.")
    bullet(doc,
           "Deviations and change controls closed with root cause recorded, so the same fault did not return "
           "under a new number.")
    bullet(doc,
           "Suppliers and contractors held to written scope and schedule on projects where a late delivery "
           "stopped a production line.")
    bullet(doc,
           "An owner led service business run with full profit and loss accountability, where response times "
           "and quality were measured monthly with the same weight as margin.")

    page_break(doc)

    h1(doc, "Experience")

    para(doc, "Data Power Consultant ApS · Copenhagen · CTO, AI department, and responsible for electrical "
              "and ventilation engineering (LV/MV/HV)",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 to present · full P&L accountability, 4-10 specialists", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Customer solutions delivered from requirement to handover, with acceptance criteria agreed "
           "before start and adoption measured afterwards.")
    bullet(doc,
           "Suppliers and subcontractors coordinated against one plan, with cost and schedule followed in "
           "the same review.")
    bullet(doc,
           "Quoting, negotiation and delivery accountability towards public and private customers, "
           "including work won through tender.")

    para(doc, "ELOHVAC ApS · Copenhagen · Owner and Technical Director, authorised marine engineer "
              "(LV/MV/HV)",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "May 2023 to November 2026 · full P&L accountability, 5 electricians and 3 apprentices",
         space_after=3, keep_with_next=True)
    bullet(doc,
           "Suppliers, subcontractors and customers held to the same schedule, with quality and safety in "
           "the same review and the escalation route agreed in advance.")
    bullet(doc,
           "Response times, availability and quality commitments followed up with customers, and the "
           "conversation held when a commitment was missed.")
    bullet(doc,
           "Electricians and apprentices recruited, trained and given responsibility, including the ones "
           "who stayed for years rather than months.")

    para(doc, "Novo Nordisk A/S · Kalundborg and Bagsværd · Senior Commissioning Engineer and Project "
              "Manager, electrical systems",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "November 2022 to July 2024 · 37 concurrent CAPEX projects, DKK 2-10 m each", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Projects run with production, quality, suppliers and authorities around them, in an environment "
           "where documentation and traceability were conditions for delivering at all.")
    bullet(doc,
           "Change control and CAPA handled with the impact assessed before execution and the "
           "closure documented afterwards.")
    bullet(doc,
           "Handover through FAT, SAT and IQ/OQ/PQ with zero critical findings at inspection, and SAP used for "
           "purchase and project follow-up on the same packages.")

    para(doc, "Ventek-Air A/S · Copenhagen · Project Manager, ventilation", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "January 2022 to November 2022 · 14 people, 11 projects", space_after=3, keep_with_next=True)
    bullet(doc,
           "Fourteen technicians and fitters led across eleven projects in parallel, with one resource "
           "overview and one weekly review.")
    bullet(doc,
           "Change cases and customer meetings handled at the interface between sales, engineering and "
           "installation.")

    para(doc, "Biofos A/S (Lynetten) · Copenhagen · Operations and Maintenance Engineer", bold=True,
         space_after=2, keep_with_next=True)
    para(doc, "2017 to 2022 · 24/7 critical infrastructure, SCADA and high voltage", space_after=3,
         keep_with_next=True)
    bullet(doc,
           "Critical electrical and mechanical operations around the clock: pumps, HVAC, high voltage "
           "switchgear and SCADA, with uptime, preventive maintenance and acute fault finding.")
    bullet(doc,
           "Shift operations with safety discipline: LOTO, risk assessment, APV and near misses recorded "
           "and followed up.")

    para(doc, "ARJ · Tehran · Production and Product Manager", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "2003 to 2010 · 12 people, product portfolio and launch", space_after=3, keep_with_next=True)
    bullet(doc,
           "Twelve people led in production, with launch timing and quality follow-up as own "
           "responsibility.")
    bullet(doc,
           "Product portfolio managed from specification and supplier dialogue to production start and "
           "customer handover.")

    h1(doc, "Education")

    para(doc, "Marine Engineer, B.Tech (EQF6), Technology Management and Mechanical Engineering · "
              "Copenhagen School of Marine Engineering & Technology Management · 2017-2022 · GPA 7.6/12",
         space_after=3)
    para(doc, "Electromechanical Engineer (EQF6), electrical and mechanical plant design · Tehran Technical "
              "University · 1999-2003", space_after=3)
    para(doc, "PRINCE2 Foundation · STCW A-III/1 · AMU refrigeration and air conditioning (2021) · HF "
              "2012-2017", space_after=3)

    h1(doc, "Languages and other")

    para(doc, "Danish and English at professional level, Persian as native. Driving licence and car "
              "available. Resident in Denmark since 2010 with permanent residence. No objection to a "
              "background check carried out by a third party.", space_after=3)


def main():
    doc = Document()
    configure(doc)
    cv(doc)
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
