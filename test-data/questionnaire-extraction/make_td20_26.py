"""Synthetic look-alike questionnaires for #7361 (TD-20..TD-26). No client text: layouts copied, wording invented.

TD-20 ISA-style: info sheets, formula column, Is_Title flag, control number in C, question in H, many extra columns
TD-21 evidence-request CSV (index col, EVD ids, multi-line quoted requests) + the same as .xlsx
TD-22 NIS2-style (Brind-like): help sheet, 11 columns, section rows, merged intro, id in column D, EN + HU sheets
TD-23 answered Q&A Word (from a Markdown-style Q&A): numbered headings are the questions, answers and tables follow
       + the same as .md (unsupported format check)
TD-24 control-area mapping (not a questionnaire): expect no or almost no questions
TD-25 wide sheet with noise: logo/title rows, header on row 5, hidden column, hidden sheet, dropdown answers,
       comment column holding question-like text, formula score column, id in column C, question in F
TD-26 two-row header + merged group cells, numbers like "Q-01", English, plus an answer column pre-filled
Run: python make_td20_26.py   (writes into ../test_data and updates EXPECTED.json)
"""
import csv
import json
import pathlib

import openpyxl
from docx import Document
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

OUT = pathlib.Path(__file__).resolve().parent  # this folder
EXP = OUT / "EXPECTED.json"
expected = json.loads(EXP.read_text(encoding="utf-8"))
BOLD = Font(bold=True)
GREY = PatternFill("solid", fgColor="DDDDDD")


def save(wb, name, questions, language="en", **extra):
    wb.save(OUT / name)
    expected[name] = {"language": language, "count": len(questions), "questions": questions, **extra}
    print(name, len(questions))


# ---------------------------------------------------------------- TD-20 ISA-style
def td20():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Welcome"
    for i, t in enumerate(["Supplier Security Self-Assessment", "This workbook is the basis for a self-assessment and an audit.",
                           "Fill in the yellow cells of the tabs 'Security' and 'Privacy'.", "Publisher: Example Association",
                           "Feedback: send comments to the working group."], 2):
        ws.cell(i, 2, t)
    cov = wb.create_sheet("Cover")
    for i, t in enumerate(["Company / Organization:*", "Address:*", "Scope ID*", "Date of the assessment:*", "Contact person:*"], 3):
        cov.cell(i, 2, t)
    d = wb.create_sheet("Definitions")
    d.append(["Term", "Definition"])
    for t in [("Asset", "Anything that has value to the organization."), ("Control", "A measure that modifies risk."),
              ("Maturity", "The degree to which a process is defined and managed.")]:
        d.append(list(t))
    head = ["Row_Format", "Is_Title?", "Control number", "Maturity level", "Implementation description", "Reference documentation",
            "Findings/Assessment result", "Control question", "Objective", "Requirements (must)", "Requirements (should)",
            "Additional requirements for high protection", "Additional requirements for very high protection", "Simplified group"]
    rows = [
        ("1", "1", "Policies and Organization", None),
        ("2", "1.1", "Security Policies", None),
        ("", "1.1.1", "To what extent are security policies available and kept current?", "The organization needs at least one policy."),
        ("2", "1.2", "Organization of Security", None),
        ("", "1.2.1", "To what extent is security management planned and run inside the organization?", "A management system gives a frame."),
        ("", "1.2.2", "To what extent are security responsibilities defined and assigned?", "Clear roles are needed."),
        ("2", "1.3", "Asset Management", None),
        ("", "1.3.1", "To what extent are information assets identified and recorded?", "Know what to protect."),
        ("", "1.3.2", "To what extent are information assets classified by protection need?", "Classification drives handling."),
        ("", "1.3.3", "To what extent is it ensured that only approved external IT services are used?", "Unchecked services add risk."),
    ]
    q = []
    for title, sheet_rows in (("Security", rows), ("Privacy", [
        ("header", "9", "Data Protection", None),
        ("header", "9.1", "Data Protection Policies", None),
        ("", "9.1.1", "To what extent do data protection policies exist and are they communicated?", "Policies are the base."),
        ("header", "9.2", "Processing records", None),
        ("", "9.2.1", "To what extent are processing activities identified and recorded?", "Accountability duty."),
        ("", "9.2.2", "To what extent is the transfer of personal data to third countries controlled?", "Transfers need safeguards."),
    ])):
        s = wb.create_sheet(title)
        s.merge_cells("B1:H1")
        s["B1"] = "Supplier Security Self-Assessment\nQuestionnaire"
        s.append(head)
        for c in s[2]:
            c.font = BOLD
        for n, (flag, num, text, obj) in enumerate(sheet_rows, 3):
            fmt = f'=IF(AND($B{n}<>"",$C$2="1",NOT(ISBLANK($C{n}))),"title","")' if flag != "header" else "header"
            if obj is None:
                s.append([fmt, flag, num, None, None, None, None, text])
            else:
                s.append([fmt, None, num, "", "", "", "", text, obj, "+ A policy is released.\n+ It is reviewed yearly.", "+ Owners named.", "None", "No", "Yes"])
                q.append([num, text])
    r = wb.create_sheet("Results")
    r["B2"] = "Results"
    r["B3"], r["C3"] = "Company:", "=Cover!C3"
    r["B4"], r["C4"] = "Maximum score:", "=MAX(Security!D3:D12)"
    save(wb, "TD-20_isa_style_multi_tab.xlsx", q, must_skip=["Welcome, Cover, Definitions, Results sheets", "title rows 1, 1.1, 1.2, 1.3, 9, 9.1, 9.2"])


# ---------------------------------------------------------------- TD-21 evidence CSV + xlsx
REQ = [
    ("EVD0001001", "Please provide documentation describing the monitoring performed for the AI solution, including frequency, owners, thresholds and escalation criteria.", "Monitoring description v2.pdf", "Provided", "See section 3."),
    ("EVD0001002", "Please provide evidence of user issues or usage trends that led to additional training or guidance during the audit period, where applicable", "", "", ""),
    ("EVD0001003", "Please provide a population of changes to the AI solution between 1/1/2026 - 12/31/2026", "https://example.org/release-notes", "In progress", "Changes are product releases.\nNo customer code."),
    ("EVD0001004", "Please provide evidence of monitoring and review performed during the period, including performance,\nquality, security and bias checks.", "", "Open", ""),
    ("EVD0001005", "Provide the approved AI usage policy and the date of its last review.", "AI policy.pdf", "Provided", ""),
    ("EVD0001006", "Describe how access to the model administration console is granted and revoked.", "", "Open", "Owner: platform team"),
    ("EVD0001007", "Please provide the list of third parties that process prompts or outputs.", "", "Open", ""),
    ("EVD0001008", "Is human review required before AI output is sent to a customer?", "", "", "Yes, for regulated content."),
]


def td21():
    path = OUT / "TD-21_evidence_requests.csv"
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["", "Evidence Number", "Request", "Evidence", "Status", "Comments"])
        for i, r in enumerate(REQ, 1):
            w.writerow([i, *r])
    q = [[r[0], r[1]] for r in REQ]
    expected[path.name] = {"language": "en", "count": len(q), "questions": q, "unsupported_format": True}
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Evidence requests"
    ws.append(["", "Evidence Number", "Request", "Evidence", "Status", "Comments"])
    for i, r in enumerate(REQ, 1):
        ws.append([i, *r])
    dv = DataValidation(type="list", formula1='"Open,In progress,Provided"')
    ws.add_data_validation(dv)
    dv.add("E2:E40")
    save(wb, "TD-21_evidence_requests.xlsx", q, note="index number in column A, id in column B: the client number is the EVD id")


# ---------------------------------------------------------------- TD-22 NIS2-style
NIS_EN = [
    ("1. Program Management", None),
    ("1.1. Security Policy", "Requirement text:\n1.1. The organization:\na) defines and documents a security policy;\nb) reviews it."),
    (("1.1.", "K91.001_P[1]", "the frequency of review and update of the security policy is defined"), None),
    (("1.1.", "K91.001_P[2]", "the events that trigger a review of the security policy are defined"), None),
    (("1.1.1.1.", "K91.001_O.1.1.1.1.(a)", "the security policy gives an overview of the security requirements"), None),
    (("1.1.1.1.", "K91.001_O.1.1.1.1.(b)", "the security policy describes the controls in place to meet the requirements"), None),
    (("1.1.1.2.", "K91.001_O.1.1.1.2.(a)", "the security policy defines the objectives of the program"), None),
    ("1.2. Security Roles", "Requirement text:\n1.2. The organization appoints a security officer."),
    (("1.2.", "K91.002_O.1.2.(a)", "a senior security officer with the mission and resources to run the program is appointed"), None),
    (("1.2.", "K91.002_O.1.2.(b)", "the security officer reports to top management at least yearly"), None),
]
NIS_HU = [
    ("2. Hozzáférés-felügyelet", None),
    ("2.1. Szabályzat és eljárásrendek", "Követelmény szövege:\n2.1. A szervezet:\na) kidolgozza a hozzáférés-felügyeleti szabályzatot."),
    (("2.1.", "K92.001_P[1]", "meghatározott azon személyek vagy szerepkörök listája, akik a szabályzatot megkapják"), None),
    (("2.1.", "K92.001_P[2]", "meghatározott a szabályzat felülvizsgálatának gyakorisága"), None),
    (("2.1.1.", "K92.001_O.2.1.1.(a)", "a hozzáférés-felügyeleti szabályzatot a vezetés jóváhagyta"), None),
    (("2.1.1.", "K92.001_O.2.1.1.(b)", "a szabályzatot az érintett munkatársakkal megismertették"), None),
    (("2.1.2.", "K92.002_O.2.1.2.(a)", "a jogosultságokat a legkisebb jogosultság elve szerint osztják ki"), None),
]


def td22():
    wb = openpyxl.Workbook()
    h = wb.active
    h.title = "Kitöltési segédlet"
    h.append(["A táblázat az audit támogatását célzó eszköz. Kérjük, olvassa el a lépéseket."])
    for n, t in [("1.", "Másolja le a munkalapot annyiszor, ahány rendszer van."), ("2.", "Nevezze el a munkalapokat a rendszer nevével."),
                 ("3.", "Az F oszlopban adja meg az értékelést."), ("3.1.", "A G oszlopba írja a megjegyzést.")]:
        h.append([n, t])
    q_all = []
    for title, data, head, level, ev in (
        ("SYS-A", NIS_EN, ["", "", "7/2024 Decree", "1/2025 Authority", "Elementary requirement / Basic requirement", "Evaluation",
                           "Comment", "Link to related evidence", "Where it is found in the evidence",
                           "Description of alternative protective measure", "Responsible person/department"], "Basic", "Completed"),
        ("SYS-B", NIS_HU, ["", "", "7/2024 rendelet", "1/2025 hatóság", "Elemi követelmény", "Értékelés", "Jegyzet",
                           "Kapcsolódó evidencia linkje", "Hol található az evidenciában", "Helyettesítő védelmi intézkedés leírása",
                           "Illetékes a szervezeten belül"], "Alap", "Megvalósult"),
    ):
        ws = wb.create_sheet(title)
        ws.append(head)
        row = 2
        intro_start = None
        for item, intro in data:
            if isinstance(item, str):
                if intro_start:
                    ws.merge_cells(start_row=intro_start, start_column=1, end_row=row - 1, end_column=1)
                    intro_start = None
                ws.cell(row, 1, item).font = BOLD
                ws.cell(row, 2, level if "." in item.split(" ")[0][:-1] else None)
                row += 1
                if intro:
                    ws.cell(row, 1, intro)
                    intro_start = row
                continue
            sec, rid, text = item
            ws.cell(row, 2, level)
            ws.cell(row, 3, sec)
            ws.cell(row, 4, rid)
            ws.cell(row, 5, text)
            ws.cell(row, 6, ev)
            ws.cell(row, 8, "https://intranet.example/evidence/" + rid[:8])
            q_all.append([rid, text])
            row += 1
        if intro_start:
            ws.merge_cells(start_row=intro_start, start_column=1, end_row=row - 1, end_column=1)
        dv = DataValidation(type="list", formula1=f'"{ev},Folyamatban,Hiányzik,Nem releváns"' if title == "SYS-B" else '"Completed,In progress,Missing,Not relevant"')
        ws.add_data_validation(dv)
        dv.add("F2:F200")
    save(wb, "TD-22_nis2_style_two_systems.xlsx", q_all, language="en",
         note="id in column D (not the section number in C); SYS-B is Hungarian, so the file is mixed; language vote may be en or hu",
         must_skip=["help sheet", "section rows", "merged 'Requirement text' intro"])


# ---------------------------------------------------------------- TD-23 answered Q&A (docx + md)
QA = [
    ("SECTION 1 — Basic Security", [
        ("1.1", "Please provide the full name of your company", ["Example Systems Ltd., registered in 2001."], None),
        ("1.2", "Primary contact (Security/Cyber/IT)", ["Name: Jane Roe", "Role: Security Officer"], None),
        ("1.3", "Cyber security certifications held", ["The certifications are listed below."], [("Certification", "Description"), ("ISO/IEC 27001", "ISMS"), ("SOC 2 Type 2", "Security, Availability")]),
        ("1.4", "Background checks on employees prior to joining", ["Yes. Checks are run for every new hire, subject to local law."], None),
    ]),
    ("SECTION 2 — Access and Data", [
        ("2.1", "Password policies", ["Minimum 14 characters, MFA for all remote access."], None),
        ("2.2", "Is customer data encrypted at rest and in transit?", ["Yes: AES-256 at rest, TLS 1.2+ in transit."], None),
        ("2.3", "How long are audit logs retained?", ["12 months online, 7 years archived."], None),
    ]),
]


def td23():
    doc = Document()
    doc.add_heading("Product Security Questionnaire — Complete Q&A", 0)
    doc.add_heading("Third-Party Security Questionnaire v3.1 — Full Response", 1)
    doc.add_paragraph("Prepared by the vendor security team. Answers are current as of 2026.")
    md = ["# Product Security Questionnaire — Complete Q&A", "## Third-Party Security Questionnaire v3.1 — Full Response", "",
          "Prepared by the vendor security team. Answers are current as of 2026.", ""]
    q = []
    for section, items in QA:
        doc.add_heading(section, 2)
        md += [f"## {section}", ""]
        for num, text, answers, table in items:
            doc.add_heading(f"{num} {text}", 3)
            md += [f"### {num} {text}", ""]
            for a in answers:
                doc.add_paragraph(a)
                md += [a, ""]
            if table:
                t = doc.add_table(rows=0, cols=2)
                for a, b in table:
                    c = t.add_row().cells
                    c[0].text, c[1].text = a, b
                md += [f"| {table[0][0]} | {table[0][1]} |", "|---|---|"] + [f"| {a} | {b} |" for a, b in table[1:]] + [""]
            q.append([num, text])
    doc.save(OUT / "TD-23_answered_qa.docx")
    expected["TD-23_answered_qa.docx"] = {"language": "en", "count": len(q), "questions": q,
                                         "must_skip": ["answer paragraphs", "certification table rows", "title, intro"]}
    (OUT / "TD-23_answered_qa.md").write_text("\n".join(md), encoding="utf-8")
    expected["TD-23_answered_qa.md"] = {"language": "en", "count": len(q), "questions": q, "unsupported_format": True}
    print("TD-23_answered_qa.docx", len(q))


# ---------------------------------------------------------------- TD-24 mapping (negative)
def td24():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Control Areas"
    ws.append(["No.", "Consolidated control area", "Policies", "Links", "Original areas combined", "Common synonyms", "Scope notes"])
    for n, area in enumerate(["IT governance and compliance", "AI governance", "Identity and access management", "Information security",
                              "Data privacy", "Cloud security", "Secure development", "Incident management"], 1):
        ws.append([n, area, f"1. {area} Policy", f"https://policy.example/{n}", f"Area {n}a; Area {n}b", f"{area.lower()}; controls",
                   "Covers the full lifecycle."])
    c = wb.create_sheet("Coverage Check")
    c.append(["Validation", "Previous", "New", "Result", "Explanation"])
    c.append(["Top-level domains", 30, 25, "PASS", "30 old domains map to 25"])
    c.append(["Unmapped areas", 0, 0, "PASS", "No area left"])
    r = wb.create_sheet("Read Me")
    r.append(["Topic", "Guidance"])
    r.append(["Purpose", "An audit control taxonomy, not a questionnaire."])
    save(wb, "TD-24_control_mapping_not_questionnaire.xlsx", [], negative=True,
         note="not a questionnaire: expect 0 questions or a clear message; at most a few rows")


# ---------------------------------------------------------------- TD-25 wide noise
WIDE = [
    ("SEC-01", "Access", "Do you enforce multi-factor authentication for all administrator accounts?"),
    ("SEC-02", "Access", "How often are user access rights reviewed?"),
    ("SEC-03", "Access", "Describe the process to remove access when an employee leaves."),
    ("SEC-04", "Network", "Are production networks separated from office networks?"),
    ("SEC-05", "Network", "Which firewall rules review frequency do you apply?"),
    ("SEC-06", "Operations", "Do you run vulnerability scans at least monthly?"),
    ("SEC-07", "Operations", "Confirm that backups are tested by a restore at least once a year."),
    ("SEC-08", "Operations", "Provide your patching timelines for critical vulnerabilities."),
]


def td25():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Vendor assessment"
    ws["A1"] = "[LOGO]"
    ws["C1"] = "Vendor Risk Assessment 2026"
    ws["C2"] = "Confidential - fill in columns G to J only"
    ws["C3"] = "Version 4.2 | Owner: Procurement"
    head = ["#", "Hidden key", "Question ID", "Domain", "Weight", "Question", "Answer", "Evidence link", "Comment", "Due date", "Score",
            "Reviewer note", "Internal ref"]
    ws.append([])
    ws.append(head)
    for c in ws[5]:
        c.font, c.fill = BOLD, GREY
    notes = ["", "Why is this needed for low-risk vendors?", "", "", "Is this still relevant?", "", "", ""]
    for i, (qid, dom, text) in enumerate(WIDE, 1):
        r = 5 + i
        ws.append([i, f"k{i:03}", qid, dom, 3 if dom == "Access" else 1, text, "Yes" if i % 3 == 0 else None, None, None,
                   "2026-03-31", f'=IF(G{r}="Yes",E{r},0)', notes[i - 1], f"INT-{900 + i}"])
    ws.column_dimensions["B"].hidden = True
    dv = DataValidation(type="list", formula1='"Yes,No,Partly,N/A"')
    ws.add_data_validation(dv)
    dv.add("G6:G100")
    ws.cell(16, 6, "Total score")
    ws.cell(16, 11, "=SUM(K6:K13)")
    hid = wb.create_sheet("lists")
    for v in ["Yes", "No", "Partly", "N/A"]:
        hid.append([v])
    hid.sheet_state = "hidden"
    q = [[a, c] for a, _, c in WIDE]
    save(wb, "TD-25_wide_noise_columns.xlsx", q,
         must_skip=["title rows 1-3", "header row 5", "total row", "hidden 'lists' sheet",
                    "reviewer-note column (question-like text, not a question)"],
         note="id in column C (row number in A, key in hidden B), question in F; reviewer notes in L must not become questions")


# ---------------------------------------------------------------- TD-26 two-row header + merged groups
GROUPED = [
    ("Governance", [("Q-01", "Is there an approved information security policy?"), ("Q-02", "Who owns the risk register?")]),
    ("Supplier management", [("Q-03", "Do you assess the security of your own subcontractors?"),
                             ("Q-04", "Are security clauses part of every supplier contract?"),
                             ("Q-05", "How do you monitor supplier compliance?")]),
    ("Resilience", [("Q-06", "When was the business continuity plan last tested?")]),
]


def td26():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Questionnaire"
    ws.merge_cells("A1:B1")
    ws["A1"] = "Question"
    ws.merge_cells("C1:E1")
    ws["C1"] = "Vendor response"
    ws.append(["Group", "No. / Question", "Answer (Yes/No)", "Details", "Attachment"])
    row = 3
    q = []
    for group, items in GROUPED:
        start = row
        for num, text in items:
            ws.cell(row, 2, f"{num} {text}")
            ws.cell(row, 3, "Yes")
            ws.cell(row, 4, "Pre-filled by the last year's answer.")
            q.append([num, text])
            row += 1
        ws.cell(start, 1, group)
        if row - start > 1:
            ws.merge_cells(start_row=start, start_column=1, end_row=row - 1, end_column=1)
    save(wb, "TD-26_two_row_header_merged_groups.xlsx", q,
         note="number and text in one cell (\"Q-01 Is there…\"); group from merged column A; answers pre-filled")


for fn in (td20, td21, td22, td23, td24, td25, td26):
    fn()
EXP.write_text(json.dumps(expected, ensure_ascii=False, indent=2), encoding="utf-8")
