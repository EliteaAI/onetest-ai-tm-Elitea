"""TD-29: one merged context cell (column B) spans 5 question rows (columns C/D); 3 blocks; plus a second sheet
where the context sits in a merged cell to the RIGHT of the questions (column E) - not the first text column."""
import json, pathlib
import openpyxl
from openpyxl.styles import Alignment, Font
OUT = pathlib.Path(__file__).resolve().parent  # this folder
EXP = OUT / "EXPECTED.json"
BLOCKS = [
    ("Cloud hosting: the service runs in the vendor's own Azure tenant in the EU (West Europe). Customer data never leaves the EU.",
     [("C-1", "Which Azure region hosts production data?"), ("C-2", "Is a secondary region used for disaster recovery?"),
      ("C-3", "Who can access the Azure subscription?"), ("C-4", "How are Azure resources backed up?"), ("C-5", "Is customer data stored outside the EU?")]),
    ("AI features: the product sends prompts to a large language model to draft answers. Users review every draft.",
     [("A-1", "Which model provider processes the prompts?"), ("A-2", "Are prompts used to train the model?"),
      ("A-3", "How long are prompts and outputs retained?"), ("A-4", "Can customers switch the AI features off?"), ("A-5", "Is a human always in the loop before output is sent?")]),
    ("Support: support is given by the vendor's own staff in two locations, 8x5.",
     [("S-1", "Which countries is support given from?"), ("S-2", "Do support engineers access customer data?"),
      ("S-3", "How is support access logged?"), ("S-4", "What is the response time for a critical ticket?"), ("S-5", "Is support subcontracted?")]),
]
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Left context"
ws.append(["Area", "Context", "No.", "Question", "Answer"])
for c in ws[1]: c.font = Font(bold=True)
row, q, ctx = 2, [], {}
areas = ["Hosting", "AI", "Support"]
for (context, items), area in zip(BLOCKS, areas):
    start = row
    for num, text in items:
        ws.cell(row, 3, num); ws.cell(row, 4, text); q.append([num, text]); ctx[num] = context; row += 1
    ws.cell(start, 1, area); ws.cell(start, 2, context).alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells(start_row=start, start_column=1, end_row=row - 1, end_column=1)
    ws.merge_cells(start_row=start, start_column=2, end_row=row - 1, end_column=2)
r = wb.create_sheet("Right context")
r.append(["No.", "Question", "Answer", "Comment", "Background"])
for c in r[1]: c.font = Font(bold=True)
row = 2
for (context, items) in BLOCKS:
    start = row
    for num, text in items:
        r.cell(row, 1, "R" + num); r.cell(row, 2, text); q.append(["R" + num, text]); ctx["R" + num] = context; row += 1
    r.cell(start, 5, context)
    r.merge_cells(start_row=start, start_column=5, end_row=row - 1, end_column=5)
wb.save(OUT / "TD-29_merged_context_cell.xlsx")
e = json.loads(EXP.read_text(encoding="utf-8"))
e["TD-29_merged_context_cell.xlsx"] = {"language": "en", "count": len(q), "questions": q, "context": ctx,
    "note": "each question must carry the merged context of its block as file_context"}
EXP.write_text(json.dumps(e, ensure_ascii=False, indent=2), encoding="utf-8")
print(len(q))
