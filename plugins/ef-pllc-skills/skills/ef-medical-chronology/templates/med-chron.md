# Med Chron workbook: cell by cell

A new Med Chron fills the firm's blank template, with layout, fonts, fills and widths fixed by `references/layout.md`; an update fills the `MTD-` copy of the firm's current file in its own layout. This page shows where things go in the current template. Every `{{PLACEHOLDER}}` is replaced from a cited source or left for the attorney.

File: `MTD-` plus the firm's exact file name, beside it (a new one: `MTD-0 - Med Chron; {{LAST}}, {{FIRST}}`)  Sheet: `Medical Chronology`

## Title row and draft label

| Cell | Content |
|---|---|
| A1 (merged A1:I1) | `Medical Chronology - {{LAST}}, {{FIRST}}` |
| K1 in the template; in an update, the title-row cell above the copy's Notes column | `DRAFT - FOR ATTORNEY REVIEW - ef-medical-chronology v0.2.0` (deleted when the attorney approves; if the copied layout has no free cell there, the label is in the cover note only) |

## Header block (label in A, value in merged B:E)

| Row | Label | Value |
|---|---|---|
| 2 | Date of Injury | `{{DOI}}` |
| 3 | DOB | `{{DOB}}` |
| 4 | SSN | `XXX-XX-{{LAST4}}` |
| 5 | Mechanism of Injury (MOI) | `{{MOI_IN_ONE_OR_TWO_SENTENCES}}` (Source: `{{INCIDENT_SOURCE}}`) |
| 6 | Diagnoses | `{{DX}}` - first `{{DOS}}`, `{{SOURCE}}`; one line per diagnosis |
| 7 | Symptomology | `{{SYMPTOM}}` - `{{DOS}}`, `{{SOURCE}}`; one line per symptom |
| 8 | Issues (MOI, symptom presentation, gaps, etc.) | `{{ISSUE}}` - `{{DOS_OR_RANGE}}`, `{{SOURCE}}`; one line per issue |
| 9 | Pre-Existing Conditions | `Past medical history:` `{{...}}` / `Past surgical history:` `{{...}}` |
| 10 | Aggravation of Pre-existing Conditions | `{{CONDITION}}` - `{{DOS}}`, `{{SOURCE}}` |
| 11 | Diagnostics | `X-Ray` `{{DOS: body part, impression}}` / `CT Scan` ... / `EMG` ... / `MRI` ... / `DTI MRI` ... |
| 12 | Surgeries and/or procedures | `Procedures` `{{...}}` / `Surgical Recommendation` `{{...}}` / `Surgeries` `{{...}}` |
| 13 | Post-Surgical Complications | `{{...}}` |
| 14 | RX | `{{DRUG, DOSE}}` - `{{DOS}}`, `{{PRESCRIBER}}` |
| 15 | Family History | `{{...}}` |
| 16 | Subequent Injury | `{{...}}` |
| 17 | Pscyhological Complications | `{{...}}` |

Write "None found in records reviewed through `{{DATE}}`" rather than leaving a row blank once the records have been read.

## Grid header (row 21) and incident row (row 23)

Row 21, exactly: `Photo | Date of Service | Healthcare Facility | Treating Provider(s) | Referring Provider(s) | Treatment | Treatment Notes | DX | Symptomology | RX | CF (Compare) | Notes` (11 cells; `Treatment | Treatment Notes` is one cell).

Row 23 (red fill across A:K), cell F23 in a new chronology before any pre-incident row is inserted above it; in an update, the copy's incident row (red fill, date of injury) and its treatment column, found by header:

```
Date of Injury: {{DOI}}
Mechanism of Injury: {{MOI}}
```

## One visit row (row 24 onward)

| Col | Content |
|---|---|
| A Photo | image, or blank |
| B Date of Service | `{{mm-dd-yy}}` or `{{mm-dd-yy h:mm AM/PM}}` |
| C Healthcare Facility | `{{FACILITY_AS_BILLED}}` |
| D Treating Provider(s) | `{{CLINICIAN, CREDENTIAL}}`; one per line |
| E Referring Provider(s) | `{{REFERRER}}` or blank |
| F Treatment \| Treatment Notes | see the cell layout below |
| G DX | `{{DIAGNOSIS AS WRITTEN}} ({{ICD}})`; one per line |
| H Symptomology | `{{CLIENT-REPORTED SYMPTOMS, PAIN n/10, LIMITS}}` in the record's words |
| I RX | `{{DRUG DOSE DIRECTIONS}}`; `started` / `continued` / `stopped` |
| J CF (Compare) | `cf. {{ROW DOS / DOCUMENT p. / DEPO page:line}}` |
| K Notes | firm notes; `Rationale: {{WHY THIS ROW IS FLAGGED}}` on soft yellow |

Cell F, in this order (the words are the record's; only the line breaks and underlines are ours):

```
{{VISIT TYPE}} - {{TREATMENT OR PROCEDURE}}
CC: {{copied text}}                      <- label underlined
HPI: {{copied text}}                     <- label underlined
ROS / Exam: {{copied text}}
Assessment / Impression: {{copied text}}
Plan: {{copied text}}
Source: {{DOCUMENT_NAME}}, p. {{PAGE}} (Bates {{BATES}})
```

Drop the sections the record does not have; never invent a label the record does not use.

---
Open items for attorney review
- {{RECORDS NOT YET RECEIVED OR INCOMPLETE (GAPS IN DATES OF SERVICE)}}
- {{ENTRIES WITHOUT A SOURCE PAGE}}
- {{ISSUES FLAGGED (PRE-EXISTING, GAPS, ALTERNATE CAUSES) FOR THE ATTORNEY'S JUDGEMENT}}
