DRAFT - FOR ATTORNEY REVIEW - ef-deposition-summary v0.2.0

Workbook entries for one deposition. Paste into the `MTD-` copy of the matter's main case workbook (`MTD-0 - <Last>, <First>`) and, when trial is set, of its Pretrial Outline (`MTD-0 - Pretrial Outline; <Plaintiff> v. <Defendant>`), never into the firm's own files. Column order is the workbooks'; do not add or reorder columns.

## Deposition Index (main workbook)

| Party Noticing | Deponent | Date | Affiliation | Notes |
|---|---|---|---|---|
| {{Plf / Def (short name) / X-NOD}} | {{DEPONENT}} | {{DEPO_DATE}} | {{entity - role}} | {{mode}}; {{volumes, pages}}; read and sign {{status}}, errata due {{DATE}}; summary: `{{YY.MM.DD}} Deposition Summary; {{DEPONENT}} (Depo {{DEPO_DATE}})`; key: {{point}} ({{cite}}); follow-up: {{item}} |

## Witness Index (main workbook)

Update the deponent's row; add a row for each new person named in the testimony.

| Photo | Name | Affliation | Role | References | Deposed | Disclosed? | Subpoena Range? (Tex -150 miles) (Fed - 100 miles) | Notes / Potential Admissions |
|---|---|---|---|---|---|---|---|---|
| | {{DEPONENT}} | {{ENTITY}} | {{ROLE}} | {{summary file}}; {{transcript}} | Y - {{DEPO_DATE}} | {{leave as is}} | {{leave as is}} | {{admission}} ({{page:line-page:line}}); {{admission}} ({{cite}}) |
| | {{NEW PERSON}} | {{ENTITY}} | {{ROLE}} | named at {{page:line}} | N | {{unknown - check disclosures}} | {{unknown - see ef-dwq-subpoenas}} | |

(The workbook spells the column "Affliation"; keep its spelling when pasting.)

## Designation candidates (Pretrial Outline)

Sheet: `{{Plf's / Def's}} Deposition Designations - {{DEPONENT}}` (sheet 1 for Plf, sheet 9 for Def).

| Section | Page : Line | Cut | | Note | Objection | Counter-Cut | Cross Reference |
|---|---|---|---|---|---|---|---|
| {{Liability / Causation / Damages: element}} | {{045:12 - 046:03}} | {{testimony in brief; video clip and run time}} | | {{why it matters}} | {{objection made on the record inside the range, or blank}} | {{likely fairness counter-cut, page:line}} | {{Ex. #; witness; Med Chron row}} |

These are proposals for the attorney. Filing, counter-designations, objections and de-designations go through `ef-trial-outline` on the dates in the court's pretrial or trial preparation order.

---
Open items for attorney review
- {{RANGES WHOSE MEANING OR CONTEXT IS UNCLEAR}}
- {{EXHIBITS MENTIONED BUT NOT SUPPLIED}}
- {{DESIGNATIONS TO APPROVE OR DROP}}
