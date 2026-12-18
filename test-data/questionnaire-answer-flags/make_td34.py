"""TD-34: answer checks and warning flags for #7364 (config with Max references 1 and Answer length short).

F-1 broad question over several policies -> too_many_references (only 1 document kept), long_answer is not expected
F-2 needs a page and a section from one policy -> page/section cited must match the evidence (page_mismatch or clean)
F-3 asks for an exception -> the answer likely uses "however"/"but": negative_wording or reworded
F-4 a question about the excluded patch document -> never cites it; Not found or another document
F-5 a question only the additional source answers -> additional_source (medium)
F-6 nothing covers it -> Not found, no flag
F-7 asks for a detailed list in many steps -> long_answer when the short limit (2 sentences) is passed
"""
import json, pathlib, openpyxl
HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE
ROWS = [
    ("F-1", "Which company policies cover logging, incident handling, background checks and physical security?"),
    ("F-2", "On which page and in which section are the logging tools described?"),
    ("F-3", "Are there any exceptions where a new employee may start work before the background check is complete?"),
    ("F-4", "How quickly are critical security patches installed on servers?"),
    ("F-5", "How is Elitea deployed in the Kubernetes playground?"),
    ("F-6", "How long is CCTV footage kept at the company office on the Moon?"),
    ("F-7", "List every step of the information security incident handling process, from detection to closure, with the role responsible for each step."),
]
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Flags"
ws.append(["No", "Question"])
for row in ROWS: ws.append(list(row))
ws.column_dimensions["B"].width = 100
path = OUT / "TD-34_answer_flags.xlsx"; wb.save(path)
print("wrote", path)
