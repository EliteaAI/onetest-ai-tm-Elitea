"""TD-38: 30 English security questions for #7366 (ELITEA-5576..5584).
Enough batches (3 questions per call, 4 parallel calls) that a pause or cancel lands in the middle of answering."""
import pathlib, openpyxl
HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE
TOPICS = [
    "Are security events logged and monitored centrally?", "How long are security logs retained?",
    "Are background checks performed before hiring?", "May a new employee start before the background check ends?",
    "After how many failed logins is an account locked?", "How long does the first account lockout last?",
    "How is physical access to offices controlled?", "Are visitors registered and escorted?",
    "Is multi-factor authentication required for remote access?", "How often are access rights reviewed?",
    "Are vulnerability scans performed regularly?", "How fast must critical vulnerabilities be fixed?",
    "Is there a documented incident response process?", "Who must be informed of a security incident?",
    "Are employees trained on information security?", "How often is security awareness training repeated?",
    "Is data encrypted at rest?", "Is data encrypted in transit?", "Are backups tested?",
    "Is there a business continuity plan?", "Are passwords required to meet complexity rules?",
    "Must screens be locked when a workstation is left unattended?", "Is a clear desk rule in place?",
    "Are removable media allowed?", "How is malware protection managed on laptops?",
    "Are third-party suppliers assessed for security?", "Is security tested before a system goes live?",
    "Who approves changes to production systems?", "Are privileged accounts monitored?",
    "How long is CCTV footage kept in the office on the Moon?",
]
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Security"
ws.append(["No", "Question"])
for i, t in enumerate(TOPICS, 1): ws.append([f"L-{i}", t])
ws.column_dimensions["B"].width = 80
p = OUT / "TD-38_long_run_30q.xlsx"; wb.save(p)
print("wrote", p, len(TOPICS))
