# SharePoint portal mode test data (EliteaAI/elitea_issues#7382: #7691, #7692, #7705)

Used by ELITEA-5457..5467 (`tests/elitea-platform/questionnaire/`).

## Portal test site (any SharePoint site you can edit)
1. Create a document library `QA_Portal`, with folders `Policies` and `Procedures`.
2. Upload the PDFs from this folder: `Policies/*` and `Procedures/*` into the matching folders, `QA_RootDoc.pdf` into the library root.
   Do **not** upload `attach_to_page/QA_AttachedF.pdf` to the library.
3. Create and **publish** these site pages, with links (Insert link → file URL):

| Page | In site navigation | Links |
|---|---|---|
| QA-Section-Security | yes, "QA Security" | QA_PolicyA, QA_PolicyB, QA_PolicyH |
| QA-Section-HR | yes, "QA HR" | QA_PolicyC, QA_PolicyE, QA_PolicyE-IN, QA_ProcedureD, QA-Sub-Onboarding page, one link to another host (e.g. kb.epam.com) |
| QA-Sub-Onboarding | yes, under "QA HR" | QA_PolicyG-IT + a File viewer web part with `QA_AttachedF.pdf` uploaded from the page (goes to Site Assets) |
| QA-Orphan | no | QA_RootDoc, a link to another host |

The links inside the PDFs point to `https://epam.sharepoint.com/sites/EPAMAlita_test_sam/QA_Portal/...`.
For another site, rebuild them: edit `SITE` in `make_portal_test_data.py` and run it (needs `reportlab`).

## Expected relations
See `EXPECTED_PORTAL.json`. Summary: A→B, C (+ missing link); B→A (cycle); C→D (+ external link); E→D; F→A; H→A only when
`related_sections` includes "See also"; H's text link "QA_Duplicate.pdf" is ambiguous (two files share the name).

## Policy portal
`https://epam.sharepoint.com/sites/policy` (policy.epam.com), library `EPAM Regulations`. Read-only.
