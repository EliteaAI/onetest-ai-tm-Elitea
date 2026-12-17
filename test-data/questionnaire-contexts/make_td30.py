"""TD-30: 4 questions in 2 sheets for the context levels of #7358 (overall, group, question, run, file)."""
import json, pathlib, openpyxl
HERE = pathlib.Path(__file__).resolve().parent
wb = openpyxl.Workbook()
ws = wb.active; ws.title = "General"
ws.append(["No", "Question"])
ws.append(["G-1", "What is our company name?"])
ws.append(["G-2", "Who manages the CCTV cameras?"])
ws.append(["G-3", "Who manages the CCTV cameras at the Szeged office?"])
ws2 = wb.create_sheet("Security")
ws2.append(["No", "Question"])
ws2.append(["S-1", "Which team manages the CCTV cameras at the Budapest office?"])
path = HERE / "TD-30_context_levels.xlsx"; wb.save(path)
print("wrote", path)
