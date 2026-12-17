"""TD-27: large synthetic questionnaire for #7361 AC7 (1,200 questions, 3 sheets, sections, noise columns). No client text."""
import json, pathlib, random
import openpyxl
from openpyxl.styles import Font
OUT = pathlib.Path(__file__).resolve().parent  # this folder
EXP = OUT / "EXPECTED.json"
random.seed(7361)
topics = ["access control", "backup", "logging", "encryption", "incident response", "supplier risk", "patching", "training",
          "change management", "asset inventory", "network segmentation", "physical security"]
verbs = ["Is there a documented process for", "How often do you review", "Who approves", "Describe the controls for",
         "Provide evidence of", "Do you monitor", "Are records kept for", "Confirm the owner of"]
objs = ["privileged accounts", "third-party connections", "production databases", "laptops", "cloud subscriptions",
        "source code repositories", "customer data exports", "remote access", "service accounts", "mobile devices"]
wb = openpyxl.Workbook(); wb.remove(wb.active)
q = []
for s, (name, n) in enumerate([("Organisation", 400), ("Technology", 500), ("Operations", 300)], 1):
    ws = wb.create_sheet(name)
    ws.append(["Section", "Req ID", "Requirement", "Weight", "Answer", "Evidence", "Comment", "Owner", "Internal ref"])
    for c in ws[1]: c.font = Font(bold=True)
    for i in range(1, n + 1):
        if i % 25 == 1:
            ws.append([f"{s}.{(i // 25) + 1} {topics[(i // 25) % len(topics)].title()}"])
        rid = f"R{s}-{i:04}"
        text = f"{random.choice(verbs)} {random.choice(topics)} of {random.choice(objs)} (item {s}.{i})?"
        ws.append([None, rid, text, random.choice([1, 2, 3]), None, None, None, None, f"X{random.randint(1000, 9999)}"])
        q.append([rid, text])
wb.save(OUT / "TD-27_large_1200q_3sheets.xlsx")
e = json.loads(EXP.read_text(encoding="utf-8"))
e["TD-27_large_1200q_3sheets.xlsx"] = {"language": "en", "count": len(q), "questions": q,
                                      "note": "AC7 large file: section rows every 25 rows; guideline about 15 min for 3,400 rows"}
EXP.write_text(json.dumps(e, ensure_ascii=False, indent=2), encoding="utf-8")
print(len(q))
