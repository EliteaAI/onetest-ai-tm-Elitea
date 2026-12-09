"""Build the PDFs for the CL-03 test site (https://epam.sharepoint.com/sites/EPAMAlita_test_sam).

Run:  .venv-td\\Scripts\\python.exe make_portal_test_data.py [--library "Shared Documents"]
Out:  test_data/portal_site/<folder>/<file>.pdf  +  test_data/portal_site/EXPECTED_PORTAL.json

Each PDF has body text and (for most) a "Related artifacts" style section whose links point to
the other files at their final SharePoint URL, so the SDK can match them by URL.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from urllib.parse import quote

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

SITE = "https://epam.sharepoint.com/sites/EPAMAlita_test_sam"
ROOT = ""   # files go straight into the library folders, so document_type = Policies / Procedures
OUT = Path(__file__).resolve().parent / "test_data" / "portal_site"

# folder (= document_type), file, related-section heading, related targets (keys of FILES or "MISSING"/"EXTERNAL")
FILES = {
    "A": ("Policies", "QA_PolicyA.pdf", "Related artifacts", ["B", "C", "MISSING"]),
    "B": ("Policies", "QA_PolicyB.pdf", "Related artifacts", ["A"]),          # cycle A<->B
    "C": ("Policies", "QA_PolicyC.pdf", "Related documents", ["D", "EXTERNAL"]),
    "D": ("Procedures", "QA_ProcedureD.pdf", None, []),
    "E": ("Policies", "QA_PolicyE.pdf", "Related artifacts", ["D"]),          # global of E-IN
    "E_IN": ("Policies", "QA_PolicyE-IN.pdf", None, []),                       # country_variant IN
    "G_IT": ("Policies", "QA_PolicyG-IT.pdf", None, []),                       # no global twin -> GLOBAL
    "DUP1": ("Policies", "QA_Duplicate.pdf", None, []),                        # same name twice -> ambiguous
    "DUP2": ("Procedures", "QA_Duplicate.pdf", None, []),
    "H": ("Policies", "QA_PolicyH.pdf", "See also", ["A", "DUPNAME"]),       # custom section name; name-only link
    "ROOTDOC": ("", "QA_RootDoc.pdf", None, []),                               # library root -> document_type Unassigned
    "F": ("_attach", "QA_AttachedF.pdf", "Related artifacts", ["A"]),         # attach to a page, NOT in the library
}


def url_of(key: str, library: str) -> str:
    folder, name, *_ = FILES[key]
    path = "/".join(p for p in (library, ROOT, folder, name) if p)
    return f"{SITE}/{quote(path)}"


def make_pdf(path: Path, title: str, heading: str | None, links: list[tuple[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    c = canvas.Canvas(str(path), pagesize=A4)
    w, h = A4
    y = h - 72
    c.setFont("Helvetica-Bold", 16)
    c.drawString(72, y, title)
    y -= 30
    c.setFont("Helvetica", 11)
    for line in (f"This is the QA test document {title}.",
                 "Purpose: test SharePoint portal mode (sections, relations, change detection).",
                 "1. Scope. All QA employees must follow this document.",
                 "2. Rules. Access to systems is granted on a need-to-know basis.",
                 "3. Review. The document is reviewed once a year."):
        c.drawString(72, y, line)
        y -= 18
    if heading:
        y -= 20
        c.setFont("Helvetica-Bold", 13)
        c.drawString(72, y, heading)
        y -= 22
        c.setFont("Helvetica", 11)
        for text, href in links:
            c.setFillColorRGB(0, 0, 0.8)
            c.drawString(90, y, text)
            if href:
                c.linkURL(href, (90, y - 2, 90 + c.stringWidth(text, "Helvetica", 11), y + 11), relative=0)
            c.setFillColorRGB(0, 0, 0)
            y -= 18
    c.showPage()
    c.save()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--library", default="QA_Portal", help="URL name of a NEW document library on the test site")
    args = ap.parse_args()
    expected = {"site": SITE, "library": args.library, "root_folder": ROOT, "files": {}}
    for key, (folder, name, heading, targets) in FILES.items():
        links, related, unmatched, external = [], [], [], []
        for t in targets:
            if t == "MISSING":
                href = f"{SITE}/{quote(args.library)}/Policies/QA_DoesNotExist.pdf"
                links.append(("QA Missing Document", href))
                unmatched.append("QA Missing Document (no indexed document matches)")
            elif t == "EXTERNAL":
                links.append(("EPAM KB page", "https://kb.epam.com/display/EPMALTA/Home"))
                external.append("kb.epam.com")
            elif t == "DUPNAME":
                links.append(("QA_Duplicate.pdf", None))   # text only, two files share the name
                unmatched.append("QA_Duplicate.pdf (ambiguous)")
            else:
                links.append((FILES[t][1].removesuffix(".pdf"), url_of(t, args.library)))
                related.append(t)
        sub = "attach_to_page" if folder == "_attach" else folder
        make_pdf(OUT / sub / name, name.removesuffix(".pdf"), heading, links)
        expected["files"][key] = {
            "name": name, "upload_to": None if folder == "_attach" else "/".join(p for p in (ROOT, folder) if p),
            "url": None if folder == "_attach" else url_of(key, args.library),
            "document_type": "Unassigned" if not folder else (None if folder == "_attach" else folder),
            "related_section": heading, "related_docs": related, "unmatched": unmatched, "external": external,
        }
    # referenced_by = reverse of related_docs
    for key, info in expected["files"].items():
        info["referenced_by"] = sorted(k for k, v in expected["files"].items() if key in v["related_docs"])
    expected["country_variant"] = {"QA_PolicyE-IN.pdf": {"country_variant": "IN", "global_policy": "QA_PolicyE.pdf"},
                                   "QA_PolicyG-IT.pdf": {"country_variant": "GLOBAL", "note": "no global twin"}}
    expected["notes"] = [
        "document_type = first folder below the library root (Policies / Procedures); a file at the library root gets 'Unassigned'.",
        "H uses the heading 'See also': matched only when related_sections includes 'See also'.",
        "DUP1/DUP2 share the name QA_Duplicate.pdf: a name-only link to it must be 'ambiguous'.",
    ]
    (OUT / "EXPECTED_PORTAL.json").write_text(json.dumps(expected, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"written {sum(1 for _ in OUT.rglob('*.pdf'))} PDFs and EXPECTED_PORTAL.json to {OUT}")


if __name__ == "__main__":
    main()
