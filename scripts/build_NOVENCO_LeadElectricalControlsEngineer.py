#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_NOVENCO_LeadElectricalControlsEngineer.py
NOVENCO Building & Industry A/S — Lead Electrical & Controls Engineer, Næstved. English document.

Stilvalg (style_guard 3/3 mod #503):
  register : Tavlen som dokumentation (en tavle er et dokument, man kan tage på)
  åbning   : AM (den anden godkendelse: kunden åbner lågen, inspektøren læser mærkaten)
  struktur : Panels, protocols, proof
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join("output", "Shahram_Ajloo_NOVENCO_LeadElectricalControlsEngineer.docx")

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

    for hname, before, after in (("Heading 1", 12, 3), ("Heading 2", 10, 3)):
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
    for line in ("NOVENCO Building & Industry A/S",
                 "Product Development & R&D, Design to Order",
                 "Næstved, Denmark"):
        para(doc, line, space_after=0)
    para(doc, "", space_after=6)
    para(doc, "Dear Hiring Manager,", space_after=8)

    para(doc,
         "A control panel is approved twice. The first time is in the workshop, when the customer opens "
         "the door, reads the drawing and finds what the order said. The second is years later, when an "
         "inspector looks at the rating plate, the spacing, the cable entries and the markings, and "
         "decides whether the enclosure was built to the standard it claims. A lead electrical and "
         "controls engineer is the person who makes those two approvals the same event, and that is the "
         "part of this role I want.")

    para(doc,
         "NOVENCO makes that job harder in an interesting way. Life-safety ventilation runs in critical "
         "applications such as stairwells, tunnels and car parks, where the fan has to start when nothing "
         "else in the building works, and Design-to-Order means the panel is rarely a copy of last "
         "year's. Every DTO order pushes a new "
         "combination of motor, drive, sensors and control logic through a design process that still has "
         "to produce the same documentation quality, the same certified components and the same "
         "end-of-line proof. A technical lead who only owns the schematic cannot carry that. The role "
         "needs someone who also owns the enclosure, the component standard, the purchasing "
         "specification behind it and the test that shows it works before the crate is closed.")

    para(doc,
         "I have that mix. I design and document electrical systems in EPLAN, the electrical design "
         "software I use most, and I have also worked in AutoCAD, PCSCHEMATIC and SEE Electrical, so I "
         "know what a template library costs when it is allowed to drift. I have built control panels "
         "myself rather than only specified them, which is why I can tell a good layout from a drawing "
         "that will be rebuilt in the workshop. Motors and drives are familiar ground: asynchronous and "
         "permanent magnet motors, variable frequency drives, and electronically commutated motors, "
         "including the commissioning and fault-finding that follows. UL and cUL certification work has "
         "been mine to coordinate, with designs to European standards, US standards and Canadian "
         "standards, and I have run technical projects from requirement to validated handover under GMP "
         "documentation discipline. What I would have to learn here is your product platforms and your "
         "certified configurations, and I would rather say that on page one.")

    h2(doc, "The panel is the document")
    para(doc,
         "A schematic that is right and a panel that is wrong is a documentation failure, not a "
         "production failure. My working rule is that the drawing set is finished when a fitter can build "
         "from it without asking, and when a service technician can fault-find from it three years later "
         "without calling me. That means wiring diagrams with the same terminal numbering as the physical "
         "rail, component references that match the purchasing specification, and a bill of materials "
         "where the chosen part is the part that actually ships.")

    para(doc,
         "Standardisation is where the cost is won in a DTO business, and customers who ask for "
         "sustainable systems with low life-cycle costs usually get them from a standard rather than from "
         "a special. Fewer component variants, one "
         "enclosure family per product range, reusable circuit blocks for the safety and control "
         "functions that recur, and a review gate that asks whether a deviation is really a customer "
         "requirement or just a habit. I have worked both sides of that trade: as the owner of a small "
         "company where every extra variant cost real money, and as the engineer who had to explain to a "
         "purchasing colleague why the cheaper contactor was not the cheaper decision.")

    h2(doc, "Working across the house")
    para(doc,
         "A Design-to-Order business runs on the handover between functions. R&D defines the platform, "
         "Engineering adapts it, Production builds it, Sales promises it and Purchasing buys it, and the "
         "electrical lead is the one who keeps those five honest with each other. I am used to that "
         "position: cross-functional projects where the mechanical engineers owned the frame and I owned "
         "everything that carried current, where a sales colleague needed a delivery date I could defend, "
         "and where a purchasing decision had to be challenged with a specification rather than an "
         "opinion. In my reading, technical ownership means the design is mine to defend in all five "
         "rooms, including the one where the answer is no.")

    para(doc,
         "Technical standards are part of that work rather than an overhead beside it. Processes and "
         "methodologies that live in a document nobody opens are worth less than one checklist a "
         "colleague actually uses, and product innovation in a DTO company usually arrives as a small "
         "improvement to a repeated circuit rather than as a new platform. Those improvements stay safe "
         "through structured problem-solving: define the fault, find the cause, change one thing, prove "
         "it, and write down what is now the standard. International customers notice whether that "
         "discipline exists, because it is the difference between a supplier who explains a deviation and "
         "one who hides it.")

    h2(doc, "Standards that travel")
    para(doc,
         "Selling into Europe, North America and Canada means the same product has to satisfy three "
         "expectations of what a safe enclosure is. The differences are practical: component ratings and "
         "recognised components, wire colour and identification, short-circuit current ratings, spacing "
         "and markings, and the paperwork that the certification body will read. I have coordinated UL "
         "and cUL certification processes, taken product certification from drawing to certificate, and "
         "worked to US and Canadian electrical codes as well as the European ones. Product certification "
         "is a design input in week one rather than a hurdle at the end of the project.")

    para(doc,
         "Protocols belong to the same picture, though I want to be precise about my experience. My "
         "protocol work has come through SCADA and BMS integration, where Modbus and comparable "
         "industrial communication protocols had to be read, mapped and made to behave in a live system. The design of the "
         "protocol layer itself, and sensor-level buses such as IO-Link, is an area where I would be "
         "learning on your platforms rather than teaching.")

    h2(doc, "Proof at the end of the line")
    para(doc,
         "An end-of-line test is the last chance to find the fault while the panel is still on your floor. "
         "It only works if the test specification is written at the same time as the design: which "
         "functions are proven, at which values, with which instrument, and what the pass criterion is. I "
         "have built and commissioned control systems and taken them through acceptance testing, and I "
         "have written the documentation that made the acceptance defensible. End-of-line testing also "
         "has to be cost-conscious: a test station produces nothing else, so it should prove the "
         "functions that carry a quality requirement and not every function that exists. In life-safety ventilation "
         "the customer is not buying a fan, they are buying the certainty that it runs on the day of a "
         "fire, and the test file is how that certainty is transferred from your workshop to their "
         "building.")

    h2(doc, "The first ninety days")
    para(doc,
         "First 30 days: learn the platforms and the certified configurations, walk the workshop and the "
         "test area, read the last ten DTO projects that went out, and map where the electrical design "
         "standard is written down and where it only exists in someone's head. By day 60: one review "
         "checklist that engineering, purchasing and production all accept, a component standard for the "
         "most repeated circuits, and a first pass on what the US and Canadian markets require that the "
         "European templates do not cover. By day 90: an end-of-line test template tied to the design "
         "package, a certification plan for the next product change, and two or three standards that are "
         "written down for the first time.")

    para(doc,
         "NOVENCO describes its mission as Engineering a Greener and Safer World, and the promise behind "
         "it is Reliability for Life Safety. Innovation Since 1947 is a product history rather than a "
         "slogan, and continuous improvement is what has kept it credible. The products are about high "
         "energy efficiency with minimal environmental impact, and the panel is where that promise either "
         "holds or fails. I note that NOVENCO is an equal opportunities employer, which is one more reason "
         "this application was straightforward to write. I live in Måløv, about an hour from Næstved, and travel for customer and "
         "supplier visits is part of the job I am applying for, not a condition I would negotiate away.")

    para(doc, "Yours sincerely,", space_after=2)
    para(doc, NAME, bold=True)


def cv(doc):
    doc.add_page_break()

    name_block(doc, CONTACT_CV)

    h1(doc, "Profile")
    para(doc,
         "Electrical and controls engineer with 20+ years in electrical systems, industrial controls, "
         "machinery and technical projects, and with the hands-on habit still intact. I design and document in EPLAN, "
         "have worked in AutoCAD, PCSCHEMATIC and SEE Electrical, and have built control panels myself. "
         "Motors and drives are everyday ground: asynchronous and permanent magnet motors, variable "
         "frequency drives and EC motors, including commissioning and fault-finding. UL and cUL "
         "certification has been coordinated with the certification body and the supply chain, and the "
         "designs behind it met European, US and Canadian electrical standards. My project "
         "record comes from Novo Nordisk, where I ran 37 concurrent CAPEX projects under GMP, FDA and EMA "
         "requirements with documentation written as the work happened, and from owning a small "
         "electrical and ventilation contractor with full P&L responsibility, five electricians and three "
         "apprentices.")

    h1(doc, "Priorities and Approach")

    bullet(doc,
           "Electrical design. Schematics, wiring diagrams and panel layouts that a fitter can build from "
           "and a technician can fault-find from, in EPLAN with templates that are maintained rather than "
           "inherited.")

    bullet(doc,
           "Control systems. Control panels, sensors, actuators and the safety functions around them, "
           "specified as a system rather than a list of components.")

    bullet(doc,
           "Motors and drives. Asynchronous and permanent magnet motors, variable frequency drives and EC "
           "motors, with the commissioning, parameter setting and fault-finding that belongs to them.")

    bullet(doc,
           "Standards and compliance. European, US and Canadian electrical standards and codes applied at "
           "design stage, and UL and cUL certification coordinated with the certification body and the "
           "supply chain.")

    bullet(doc,
           "Purchasing specifications. Component specifications written with purchasing so the approved "
           "part is available, recognised and the one that actually arrives.")

    bullet(doc,
           "End-of-line testing. Test specifications and test solutions developed alongside the design, "
           "with pass criteria agreed with production before the first unit is built.")

    bullet(doc,
           "Technical leadership. Review of designs across Design-to-Order projects, technical guidance to "
           "engineers, mechanical colleagues and production, and decisions documented rather than "
           "remembered.")

    bullet(doc,
           "Standards and methods. Reusable circuit blocks, one enclosure family per product range, and a "
           "review gate that separates a customer requirement from a habit.")

    bullet(doc,
           "Integration. SCADA and BMS integration where Modbus and comparable interfaces had to be read, "
           "mapped and made to work in a live system, alongside PLC and building automation experience.")

    bullet(doc,
           "Commissioning and problem-solving. Structured fault-finding on live installations, "
           "acceptance testing with the customer, and corrective actions that close rather than recur.")

    bullet(doc,
           "Cost and delivery. Full P&L responsibility in a small company, so cost-effective solutions "
           "means a number on a sheet rather than an adjective in a slide.")

    bullet(doc,
           "Suppliers and customers. Requirements and technical challenges resolved directly with "
           "suppliers and international customers, with the agreement written down before the order is "
           "placed.")
    bullet(doc,
           "Languages and mobility. Danish and English as working languages, based in Måløv with travel "
           "to Næstved and to customers and suppliers in Europe and North America.")

    h1(doc, "Experience")

    para(doc, "Data Power Consultant ApS · Copenhagen · CTO, AI department, and authorised marine "
              "engineer (LV/MV/HV) responsible for electrical engineering and ventilation",
         bold=True, space_after=2, keep_with_next=True)
    para(doc, "2024 - present · full P&L responsibility, 4-10 specialists", space_after=3)
    bullet(doc,
           "Electrical and ventilation engineering for customer projects, from requirement and design to "
           "commissioning and documented handover.")
    bullet(doc,
           "AI solutions built and put into use in a technology department, including technical "
           "documentation and reporting generated from source data.")
    bullet(doc,
           "Matrix leadership of two parallel organisations with shared specialists and one combined "
           "plan.")

    para(doc, "ELOHVAC ApS · Copenhagen · Owner and technical director, authorised marine engineer "
              "(LV/MV/HV)", bold=True, space_after=2, keep_with_next=True)
    para(doc, "May 2023 - November 2026 · full P&L responsibility, 5 electricians and 3 apprentices",
         space_after=3)
    bullet(doc,
           "Electrical, ventilation and climate installations designed, built and handed over for public "
           "and private customers, with panels, control systems and documentation owned by the same small "
           "team.")
    bullet(doc,
           "Motors, drives and controls commissioned and fault-found on site, including the cases where "
           "the fault was in the interface between two suppliers rather than in either panel.")
    bullet(doc,
           "Service agreements and customer relationships carried over years, measured on zero critical "
           "findings and on customers returning with the next project.")

    para(doc, "Novo Nordisk A/S · Kalundborg and Bagsværd · Senior commissioning engineer and project "
              "leader, electrical systems", bold=True, space_after=2, keep_with_next=True)
    para(doc, "November 2022 - July 2024 · 37 concurrent CAPEX projects, DKK 2-10 million each",
         space_after=3)
    bullet(doc,
           "37 concurrent CAPEX projects planned and followed to handover, with dependencies between "
           "contractors, internal specialists and production in one plan.")
    bullet(doc,
           "Commissioning and qualification under GMP, FDA and EMA requirements, with documentation "
           "written as the work happened and zero critical findings at handover.")
    bullet(doc,
           "Technical documentation and supplier designs reviewed against specification, with deviations "
           "raised before installation rather than after.")

    para(doc, "Ventek-Air A/S · Copenhagen · Project manager, ventilation", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "January 2022 - November 2022 · 14-person team, 11 projects", space_after=3)
    bullet(doc,
           "Eleven ventilation projects in parallel with one plan, one resource overview and one weekly "
           "review, in a company where the same people were installers and specialists.")
    bullet(doc,
           "Technical problems resolved at the interface between design, installation and the customer's "
           "own contractors, with the decision documented afterwards.")

    para(doc, "Biofos A/S (Lynetten) · Copenhagen · Operations and maintenance engineer, 24/7 critical "
              "infrastructure", bold=True, space_after=2, keep_with_next=True)
    para(doc, "2017 - 2022 · SCADA, high-voltage installations, wastewater treatment", space_after=3)
    bullet(doc,
           "SCADA and high-voltage installations used and maintained in a plant that could not stop, with "
           "alarms, trends and documentation as the basis for decisions.")
    bullet(doc,
           "Upgrades carried out on a plant in full operation, with switching plans, LOTO and "
           "documentation discipline agreed with operations before work started.")

    para(doc, "ARJ · Tehran · Production and product responsible", bold=True, space_after=2,
         keep_with_next=True)
    para(doc, "2003 - 2010 · 12-person team, product portfolio and launch", space_after=3)
    bullet(doc,
           "Product portfolio and launch from specification and supplier dialogue to production start and "
           "customer handover.")
    bullet(doc,
           "Supplier selection and testing of new components before production release, with deviations "
           "handled before launch rather than after.")

    h1(doc, "Education")
    para(doc, "B.Tech degree (EQF6), Technology Management and Mechanical Engineering · Copenhagen "
              "School of Marine Engineering & Technology Management · 2017-2022 · GPA 7.6/12",
         space_after=3)
    para(doc, "Electromechanical Engineering degree (EQF6), Electrical and Mechanical Plant Design · "
              "Tehran Technical University · 1999-2003", space_after=3)
    para(doc, "Authorised marine engineer (elautoriseret maskinmester), LV/MV/HV · Danish Safety "
              "Technology Authority · May 2023", space_after=3)
    para(doc, "PRINCE2, certified project manager · AXELOS/PeopleCert", space_after=3)
    para(doc, "Refrigeration and climate systems (AMU) · Mercantec · 2021", space_after=3)
    para(doc, "STCW, engine room watchkeeping (A-III/1) and designated security duties · Danish "
              "Maritime Authority · 2021-2023", space_after=3)
    para(doc, "HF, mathematics and physics · VUC · 2012-2017", space_after=3)

    h1(doc, "Skills")
    para(doc, "Electrical design: EPLAN, AutoCAD, PCSCHEMATIC, SEE Electrical, schematics, wiring "
              "diagrams, panel layout, terminal numbering and documentation structure.")
    para(doc, "Controls: control panels and electrical panels, safety functions, sensors and actuators, "
              "PLC and building automation, SCADA, BMS and integration of Modbus and comparable "
              "interfaces.")
    para(doc, "Motors and drives: asynchronous motors, permanent magnet motors, variable frequency drives "
              "(VFD) and EC motors, commissioning, parameter setting and troubleshooting.")
    para(doc, "Standards: European, US and Canadian electrical standards and codes, UL and cUL "
              "certification, CE-related documentation, DS/HD 60364 and SB guidance.")
    para(doc, "Testing: end-of-line testing, acceptance testing with the customer, test specifications, "
              "validation and pass criteria, quality requirements agreed with production, instrument "
              "calibration and traceability.")
    para(doc, "Problem-solving: structured technical problem-solving on live installations, fault "
              "analysis to root cause, and corrective actions written down so the same fault does not "
              "return.")
    para(doc, "Quality systems: ISO 9001, GMP documentation discipline, deviations and change control, "
              "FMEA and HAZOP as working methods.")
    para(doc, "Tools: SAP, Power BI, Excel at advanced level, Dalux FM, Python for calculations and "
              "reports.")
    para(doc, "Languages: Danish (native), English (professional working proficiency), Persian (native).")
    para(doc, "Availability: resident in Måløv, commutable to Næstved, and available for the customer and "
              "supplier travel the role describes.")


def main():
    doc = Document()
    configure(doc)
    letter(doc)
    cv(doc)
    os.makedirs("output", exist_ok=True)
    doc.save(OUT)
    print("Saved:", OUT)


if __name__ == "__main__":
    main()
