"""TD-32: answering engine checks for #7363 (one question per acceptance criterion).

Sheet Security (config QA-Answering: the 10 policy PDFs primary + a Jira additional source, the patch document excluded):
  A-1 IT security vs physical security (AC4)        A-2 physical access (physical security policy is right)
  A-3 logging and monitoring (focused step, refs)   A-4 patching (the excluded document: never cited, AC2)
  A-5 background checks (area routing, AC8)         A-6 Elitea K8s deployment (only in the additional source, AC5)
  A-7 nothing covers it (Not found with a reason)   A-8 a Hungarian question (translated for the search)
Sheet Product (config QA-Answering-NC: Jira + Confluence, no compliance source, AC6):
  P-1 CRM contact search                            P-2 CRM calendar integration
"""
import json, pathlib, openpyxl
HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE
SECURITY = [
    ("A-1", "Is the information security policy protected against unauthorized modification?"),
    ("A-2", "How is physical access to the company offices controlled?"),
    ("A-3", "Are security events logged and monitored?"),
    ("A-4", "How quickly are critical security patches installed on servers?"),
    ("A-5", "Are background checks performed on new employees before hiring?"),
    ("A-6", "How is Elitea deployed in the Kubernetes playground?"),
    ("A-7", "How long is CCTV footage kept at the company office on the Moon?"),
    ("A-8", "Rendelkezik a vállalat incidenskezelési eljárással az információbiztonsági incidensekre?"),
]
PRODUCT = [
    ("P-1", "How can users search and filter contacts in the CRM?"),
    ("P-2", "Does the CRM integrate with a calendar?"),
]
wb = openpyxl.Workbook()
ws = wb.active; ws.title = "Security"
ws.append(["No", "Question"])
for row in SECURITY: ws.append(list(row))
ws.column_dimensions["B"].width = 90
path = OUT / "TD-32_answering_security.xlsx"; wb.save(path)
wb2 = openpyxl.Workbook(); ws2 = wb2.active; ws2.title = "Product"
ws2.append(["No", "Question"])
for row in PRODUCT: ws2.append(list(row))
ws2.column_dimensions["B"].width = 90
path2 = OUT / "TD-32b_answering_product.xlsx"; wb2.save(path2)
print("wrote", path, path2)
