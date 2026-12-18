# The Med Chron workbook layout

Read from the firm's blank Med Chron template and checked against Matilda's MedChron export, which reproduces it (`spine/api/medchron.py`, `ai/render/medchron-layout.json`). A new Med Chron reproduces every point here; when in doubt, copy the blank template rather than rebuilding it. An update keeps the layout of the firm's file ("Older layouts" below).

## Workbook

- File name: `0 - Med Chron; {{LAST}}, {{FIRST}}` (see ef-house-style). A draft is `MTD-` plus the firm's exact file name, beside it, even when that name departs from the pattern; a new one is `MTD-0 - Med Chron; {{LAST}}, {{FIRST}}`. It sits with the records in `M, B, & R Records`, or at the matter's top level.
- One sheet, named `Medical Chronology`.
- Fonts: Times New Roman throughout (title 18 pt underlined; everything else 11 pt).
- Dates: number format `mm-dd-yy`. Add the time (`h:mm AM/PM`) when the record gives it.

## Title and header block (rows 1 to 17)

Labels sit in column A (Times New Roman 11, bold, centred). Each value cell is B to E merged (`B2:E2` through `B17:E17`). The title is `A1:I1` merged, centred.

| Row | Column A label (exactly as the template spells it) | What goes in B:E |
|---|---|---|
| 1 | `Medical Chronology - [Last Name, First Name]` (title; replace the bracket with the client's name) | |
| 2 | Date of Injury | the DOI, `mm-dd-yy` |
| 3 | DOB | date of birth |
| 4 | SSN | `XXX-XX-{{LAST4}}` unless the attorney directs otherwise |
| 5 | Mechanism of Injury (MOI) | how the client was hurt, from the incident sources, with cite |
| 6 | Diagnoses | the core diagnoses driving the damage model, each with first DOS and source |
| 7 | Symptomology | the documented effects of the injury: pain, mental anguish, limits in daily activities |
| 8 | Issues (MOI, symptom presentation, gaps, etc.) | every credibility issue found (see playbook) |
| 9 | Pre-Existing Conditions | the template's prompts `Past medical history:` and `Past surgical history:` |
| 10 | Aggravation of Pre-existing Conditions | which prior condition was made worse, with the records that show it |
| 11 | Diagnostics | the template's prompts, one per modality: `X-Ray`, `CT Scan`, `EMG`, `MRI`, `DTI MRI` |
| 12 | Surgeries and/or procedures | the template's prompts: `Procedures`, `Surgical Recommendation`, `Surgeries` |
| 13 | Post-Surgical Complications | |
| 14 | RX | medications prescribed after the incident |
| 15 | Family History | |
| 16 | Subequent Injury | (template spelling, keep it) later injuries or events |
| 17 | Pscyhological Complications | (template spelling, keep it) |

Rows 18 to 20 and 22 are left blank.

## Visit grid (row 21 header, entries from row 23)

Row 21 is the grid header: Times New Roman 11, bold, centred, wrapped, on a solid fill of theme colour "Text 2, Lighter 60%" (theme index 3, tint 0.6). Eleven columns, in this order:

| Col | Header (exact) | Width | Holds |
|---|---|---|---|
| A | Photo | 14.8 | an image of the visit or injury, when one exists |
| B | Date of Service | 14.0 | DOS (`mm-dd-yy`, time when known) |
| C | Healthcare Facility | 16.2 | the facility or practice that billed the visit |
| D | Treating Provider(s) | 17.5 | each clinician who treated that day, as printed |
| E | Referring Provider(s) | 18.2 | who referred the client there, as printed |
| F | Treatment \| Treatment Notes | 123.6 | one cell: the visit type and treatment, then the note text, then the source line |
| G | DX | 33.8 | that visit's diagnoses as written, with ICD codes |
| H | Symptomology | default | what the client reported that day: symptoms, pain ratings, limits |
| I | RX | 30.8 | medications prescribed or continued |
| J | CF (Compare) | 27.4 | cross-references to compare (another row, record, deposition page:line) |
| K | Notes | 64.4 | the firm's notes, and the `Rationale:` for each annotation (soft yellow fill) |

`Treatment | Treatment Notes` is one column with that literal header, a pipe between the two words. It is not two columns. The cell holds Treatment first, then Treatment Notes.

Row 23 is the incident row: its whole width A to K has the salmon fill (RGB `FF7C80`), the "red box" of the colour code, and cell F23 reads `Date of Injury:` and `Mechanism of Injury:` with the values from rows 2 and 5. Visit rows follow from row 24, oldest first; pre-incident rows go above row 23 (insert rows so the incident row keeps its fill). Row 23 and F23 are the blank template's addresses. In a filled or updated workbook, find the incident row by its fill and its `Date of Injury:` text, and each column by its header.

Body cells: Times New Roman 11, wrapped text, thin borders, no fill unless an annotation adds one.

## Older layouts in the firm's matters

Counts from the filled Med Chron sheets in the firm's matters (110 sheets, 72 matters):

- 58 sheets use the earlier nine-column grid: no Photo, no DX.
- 43 sheets use a 2024-2025 wide grid that adds a type column (`Type [procedure | diagnostic | ovn | discharge | intiial consultation]`), `Pain & Suffering (rating)`, `Physical Limitationss (ADL)`, `Mental Anguish`, `Orders | Referrals` and `Glossary` columns.
- 8 sheets carry Photo; 2 carry both Photo and DX, as the current template does.

A new Med Chron uses the current template above. An existing one keeps its own layout: add rows, never convert columns, unless the attorney asks for a conversion.

What filled sheets actually use (rows with a value, of 1,410 dated rows): Healthcare Facility 1,290; Treatment | Treatment Notes 1,020; Treating Provider(s) 1,006; Referring Provider(s) 218; Symptomology 132; RX 85; Notes 33; CF (Compare) 1. Symptomology, RX and CF are the columns the firm under-fills; fill them.
