"""TD-36 (Hungarian) and TD-37 (Czech) for ELITEA-5569..5575 (#7365). Run: python make_td36.py"""
import pathlib, openpyxl
HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE
HU = [
    ("H-1", "Naplózzák és felügyelik a biztonsági eseményeket?"),                       # logging and monitoring
    ("H-2", "Végeznek háttérellenőrzést az új munkavállalóknál a felvétel előtt?"),      # background checks
    ("H-3", "Hány sikertelen bejelentkezési kísérlet után zárolják a felhasználói fiókot?"),  # account lockout
    ("H-4", "Hogyan szabályozzák a fizikai hozzáférést az irodákhoz?"),                 # physical access
    ("H-5", "Mennyi ideig őrzik a kamerafelvételeket a Holdon lévő irodában?"),          # CCTV on the Moon -> not found
]
CZ = [
    ("C-1", "Jsou bezpečnostní události zaznamenávány a monitorovány?"),
    ("C-2", "Provádějí se prověrky nových zaměstnanců před nástupem?"),
    ("C-3", "Musí zaměstnanci zamykat obrazovku, když opouštějí pracoviště?"),          # clear screen
    ("C-4", "Jak dlouho se uchovávají záznamy z kamer v kanceláři na Měsíci?"),          # not found
]
def save(rows, sheet, name):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = sheet
    ws.append(["Sorszám" if sheet == "Biztonság" else "Číslo", "Kérdés" if sheet == "Biztonság" else "Otázka"])
    for r in rows: ws.append(list(r))
    ws.column_dimensions["B"].width = 90
    path = OUT / name; wb.save(path); return path
p1 = save(HU, "Biztonság", "TD-36_translation_hu.xlsx")
p2 = save(CZ, "Bezpečnost", "TD-37_translation_cs.xlsx")
print("wrote", p1, p2)
