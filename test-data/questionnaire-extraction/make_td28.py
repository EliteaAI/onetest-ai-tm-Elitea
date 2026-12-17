"""TD-28: evidence-request list (layout of the RedCross evidence CSV) re-checking bugs 1-3 with a real-world layout.
TD-28_evidence_id_col_a.xlsx  id in column A (no index column), a near-duplicate request (E-06 ~ E-04), an exact one (E-07 = E-01)
TD-28b_evidence_screenshot.png the same table as a screenshot (row number + id + request), for the vision path
"""
import json, pathlib
import openpyxl
from openpyxl.styles import Font
from PIL import Image, ImageDraw, ImageFont
OUT = pathlib.Path(__file__).resolve().parent  # this folder
EXP = OUT / "EXPECTED.json"
ROWS = [
    ("E-01", "Please provide the approved AI usage policy and the date of its last review."),
    ("E-02", "Please provide a population of changes to the AI solution during the audit period."),
    ("E-03", "Describe how access to the model administration console is granted and revoked."),
    ("E-04", "Please provide evidence of monitoring and review performed during the audit period, including performance, security and bias checks."),
    ("E-05", "Please provide the list of third parties that process prompts or outputs."),
    ("E-06", "Please provide evidence of monitoring and review performed during the audit period, including performance, security and bias checks where applicable."),
    ("E-07", "please provide the approved AI usage policy and the date of its last review"),
]
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Requests"
ws.append(["Evidence Number", "Request", "Evidence", "Status", "Comments"])
for c in ws[1]: c.font = Font(bold=True)
for rid, text in ROWS:
    ws.append([rid, text, None, "Open", None])
wb.save(OUT / "TD-28_evidence_id_col_a.xlsx")
# screenshot
W, rh = 1400, 46
img = Image.new("RGB", (W, rh * (len(ROWS) + 1) + 2), "white"); d = ImageDraw.Draw(img)
try: f = ImageFont.truetype("arial.ttf", 17); fb = ImageFont.truetype("arialbd.ttf", 17)
except OSError: f = fb = ImageFont.load_default()
cols = [0, 50, 180, W - 1]
d.rectangle([0, 0, W - 1, rh], fill="#e8e8e8")
for x, t in zip(cols, ["", "Evidence No.", "Request"]): d.text((x + 6, 13), t, font=fb, fill="black")
for i, (rid, text) in enumerate(ROWS, 1):
    y = i * rh
    d.text((6, y + 13), str(i), font=f, fill="black"); d.text((56, y + 13), rid, font=f, fill="black")
    d.text((186, y + 13), text if len(text) < 118 else text[:115] + "...", font=f, fill="black")
for i in range(len(ROWS) + 2): d.line([0, i * rh, W, i * rh], fill="#bbbbbb")
for x in cols: d.line([x, 0, x, rh * (len(ROWS) + 1)], fill="#bbbbbb")
img.save(OUT / "TD-28b_evidence_screenshot.png")
e = json.loads(EXP.read_text(encoding="utf-8"))
e["TD-28_evidence_id_col_a.xlsx"] = {"language": "en", "count": 7, "questions": [list(r) for r in ROWS],
    "duplicates": {"exact": ["E-07"], "near": ["E-06"], "never": ["E-02", "E-03", "E-05"]}}
e["TD-28b_evidence_screenshot.png"] = {"language": "en", "count": 7, "path": "vision",
    "questions": [[r[0], r[1] if len(r[1]) < 118 else r[1][:115]] for r in ROWS]}
EXP.write_text(json.dumps(e, ensure_ascii=False, indent=2), encoding="utf-8")
print("ok")
