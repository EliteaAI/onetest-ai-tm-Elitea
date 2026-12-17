"""TD-31: one question per context level and conflict questions for the precedence (#7358).

Every fact is made up (KESTREL, MANGO-GUEST, teal badges ...) so no source document can hold it.
Sheet General: question / run / overall / file levels alone, plus run vs overall and overall vs file.
Sheet Facilities: group level alone, question vs group vs run vs overall, group vs run vs overall.
Column C "Context" is the file context of a row (only F-1 and C-4 have one).
"""
import json, pathlib, openpyxl
HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE
GENERAL = [
    ("L-Q", "What is the code name of our internal parking app?", ""),
    ("L-R", "What is the name of the visitor Wi-Fi network?", ""),
    ("L-O", "What colour are the visitor badges?", ""),
    ("L-F", "How many days in advance must a meeting room be booked?", "Meeting rooms must be booked 3 days in advance."),
    ("C-3", "What is the name of the staff gym?", ""),
    ("C-4", "On which weekday is the fire drill held?", "The fire drill is held on Thursday."),
]
FACILITIES = [
    ("L-G", "On which floor is the server room?", ""),
    ("C-1", "What is the name of the staff canteen?", ""),
    ("C-2", "What is the name of the bike room?", ""),
]
wb = openpyxl.Workbook()
ws = wb.active; ws.title = "General"
ws.append(["No", "Question", "Context"])
for row in GENERAL: ws.append(list(row))
ws2 = wb.create_sheet("Facilities")
ws2.append(["No", "Question", "Context"])
for row in FACILITIES: ws2.append(list(row))
for s in (ws, ws2):
    s.column_dimensions["B"].width = 60; s.column_dimensions["C"].width = 50
path = OUT / "TD-31_context_each_level.xlsx"; wb.save(path)
print("wrote", path)
