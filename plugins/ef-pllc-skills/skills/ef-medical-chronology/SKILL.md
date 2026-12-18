---
name: ef-medical-chronology
description: Use when asked to build or update a client's Med Chron (medical chronology) from medical, billing and radiology records, e.g. "start the med chron" or "add the new PT records to the chronology".
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# Medical chronology (Med Chron)

> Changelog: 2026-12-18 v0.2.0 - Drafts go in an `MTD-` copy beside the firm's Med Chron (an update keeps its exact name and layout); only charged dates on bills matched to the client by name and date of birth become dates of service, and every exclusion is listed; an `MTD-` file is never a source; every file it creates starts with `MTD-`, which only a person removes; an update finds the incident row and label cell by fill and header, not F23 or K1; verification checks the incident row by its fill, text and date, wherever pre-incident rows put it.

## What this does

Builds a new Med Chron in the firm's exact template layout, or updates the firm's existing one in its own layout, always as a draft copy named `MTD-` plus the firm's file name (`MTD-0 - Med Chron; {{LAST}}, {{FIRST}}` for a new one): a header block that summarises the injury story (date and mechanism of injury, diagnoses, symptoms, issues, pre-existing conditions, diagnostics, procedures, medications) and a visit grid with one row per date of service, holding the record's own words copied with fidelity and annotated in the firm's colour code. The attorney uses it to understand and prove medical causation, injury, symptoms, effect on daily living, permanence and future care, and to find every credibility issue before the defense does.

The lead attorney's favourite thing about the firm's Med Chron is its layout. A new Med Chron reproduces it exactly (`references/layout.md`): same sheet, same rows, same 11 grid columns, same labels, same fonts and fills. An update keeps the layout the firm's file already has.

It does not order records (ef-records-request), total bills or damages (ef-economic-damages), prepare 18.001 affidavits (ef-18001-affidavits), or keep the main workbook's general Chronology sheet (ef-case-workbook).

## Before you start

Gather these. If one is missing, ask; if the work cannot be done safely without it, stop and say what is missing.

- The client's legal name as the records print it, and date of birth (intake, Client Documents).
- Date of injury (DOI) and mechanism of injury (MOI), from the petition, crash report or intake. Never take them from a medical record alone; if a record states a different date or mechanism, that is an Issue, not a correction.
- The medical, billing and radiology records for each provider (`M, B, & R Records` folder), with Bates numbers if they have been produced. Billing records are needed first: they set the dates of service.
- The Medical Provider List and Status chart (ef-records-request), to know which providers' records are complete and through what date.
- The existing Med Chron, if this is an update. Keep the layout it already has.
- Whether the attorney wants the SSN row filled. Default: last four digits only (`XXX-XX-{{LAST4}}`).

Never assume a date, provider, diagnosis or medication. A row whose source you cannot cite goes under Open items, not into the grid.

## Steps

The firm's "mise en place" order (Med Chron SOP), with the General SOP's format rules:

1. **Set up the workbook** in a draft copy beside the firm's Med Chron; never write in the firm's file. For an update, copy the firm's current Med Chron to `MTD-` plus its exact file name, and keep its layout as it is. For a new chronology, copy the blank template (never a filled chronology from another matter) to `MTD-0 - Med Chron; {{LAST}}, {{FIRST}}`. If the `MTD-` copy already exists, ask before replacing it. Fill the title, Date of Injury, DOB and (masked) SSN, and write the date and mechanism of injury in the incident row's treatment cell. In a new chronology that is F23 until pre-incident rows are inserted above it. In an update, find the incident row by its red fill and date and the treatment column by its header in the copy, never by address: pre-incident rows move the incident row, and the older nine-column grid has no Photo column. If the copy has no incident row, add one at the date of injury (rows may be added, columns never) and say so in the cover note.
2. **Dates of service from the billing records.** Read each provider's itemized statement and list each date of service (DOS) that passes both checks (Playbook): the record matches the client by name and date of birth, and the bill shows a charge on that date. List every date or record that fails either check under Open items. One grid row per DOS per provider. If the record gives the time of a visit or procedure, put it in the DOS cell (`mm-dd-yy h:mm AM/PM`) so same-day entries sort exactly.
3. **OCR and locate.** OCR each record (keep the OCR copy) and find the note for each DOS.
4. **Copy with fidelity.** Copy the relevant sections of the note into `Treatment | Treatment Notes`: the visit type and treatment first, then the note text. Do not change a word. Only reformat (line breaks, spacing) so the entry sits in the cell, and underline the section labels (CC, HPI, ROS, Exam, Assessment, Impression, Plan) to call them out. End the cell with its source line (`templates/med-chron.md`).
5. **Fill the row.** Healthcare Facility, Treating Provider(s), Referring Provider(s), DX (the visit's diagnoses as written, with ICD codes), Symptomology (the symptoms, pain ratings and limits the client reported that day, in the record's words), RX, CF (Compare) and Notes. Photo only when there is an image of that visit or injury.
6. **Order the grid.** Strictly chronological, oldest first. The incident row sits at the date of injury; any pre-incident record goes above it.
7. **Annotate** with the firm's colour code (Playbook below), and put the reason for each flag beside it in the row's Notes cell, starting `Rationale:`, on a soft yellow fill.
8. **Fill the header block** from the grid: each item with its DOS and source, so every header fact leads back to a row.
9. **List the Issues** in the header's Issues row: gaps in treatment, symptom mismatches, prior and later injuries, alternative causes and every other credibility problem (`references/playbook.md`).
10. **Check and hand over** with the cover note (`templates/cover-note.md`).

## Playbook

The full rules are in `references/playbook.md`. Never miss these:

- **Exact layout.** Never add, remove, rename, merge or reorder a column or header row. The template's own spellings stay as they are. Updating an older workbook, keep its older layout.
- **Fidelity.** The Treatment column holds the record's words, not a summary. Reformat only. The point is to move through the record fast without losing what it says.
- **Billing sets the DOS list.** Every charged date of service on the client's own bills gets a row. A billed DOS with no note is a missing record; a note with no bill is flagged. Both go to Open items.
- **Charges set dates of service, credits do not.** A line printed with a minus before or after the amount (`-150.00`, `150.00-`), in parentheses or marked `CR`, or labelled as a payment, adjustment or write-off, is not a charge. A date that has only such lines is not a date of service. If you cannot tell whether a line is a charge, list it under Open items.
- **The client's records only.** Match every record to the client by name and date of birth. A record for someone with the same name and a different or missing date of birth stays out of the grid until the attorney confirms it; list it under Open items.
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Work in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - Med Chron; <Last>, <First>`); if that copy exists, ask before replacing it. Never cite an `MTD-` file.
- **Sources are the records, never a draft.** Every source line names the provider's record, never a Med Chron or other derived file.
- **Subjective statements matter.** What the client told the provider (chief complaint, history, pain ratings, limits in daily activities) is often the most important text in the record. Copy it in full.
- **Symptom matching.** The mechanism must be capable of causing the injury, the findings must fit the mechanism, and the symptoms must fit the injury. Flag every place one of these does not fit.
- **Colour code.** Boxes: red = the incident (date of loss); orange = a pre- or post-incident event that could be an alternative cause; yellow = a diagnostic; green = a procedure or surgery; purple = another event. Text: green = good, orange = potentially bad, red = bad. Bold or underline = significant.
- **CF (Compare)** holds cross-references (cf.) to another row, record or testimony the reader should compare with this entry.
- **Work product.** The Med Chron is attorney work product. It is never produced, filed or sent to an expert without the attorney's decision.

## Output

Fill `templates/med-chron.md` (the workbook, cell by cell, as `references/layout.md` fixes it) and `templates/cover-note.md` (what was reviewed, what is missing, the Issues found). The cover note's header reads:

`DRAFT - FOR ATTORNEY REVIEW - ef-medical-chronology v0.2.0`

The workbook itself carries the same label in the title row's cell above the Notes column (K1 in the current template), which the attorney deletes on approval. If the copied layout has no free cell there, the label goes in the cover note only, and the note says so.

## Verify before you hand it over

- A new Med Chron's layout matches `references/layout.md`: sheet name, title row, header labels in rows 2 to 17, grid header in row 21 with the 11 columns in order, fonts, fills and widths. The incident row is checked by what it is, not where it ends up: one row, at the date of injury, with the salmon fill across the grid and `Date of Injury:` and `Mechanism of Injury:` in its treatment cell, every pre-incident row above it and every later visit below it (row 23 only when no pre-incident row was inserted). An updated one keeps the firm file's name, columns and layout; only rows were added.
- Every charged DOS on a bill matched to the client by name and date of birth has a row; every row has a DOS, a facility and a source line (document and page or Bates number).
- Every record kept out for a different or missing date of birth, and every date with only credit, payment or adjustment lines, is listed in Open items. A same-name record is in the grid only with the attorney's confirmation, recorded in the cover note with its date.
- No row comes from a credit, payment or adjustment line alone, and no source line names an `MTD-` file.
- The firm's own Med Chron is unchanged; the work is in the `MTD-` copy.
- Dates ascend; same-day rows are ordered by time when known.
- Three rows picked at random match their source word for word.
- Every header item names its DOS and source and appears in the grid.
- Gaps in treatment are computed from the DOS list, not estimated.
- No SSN beyond the last four digits unless the attorney asked for it. Nothing from another matter.

## Open items for attorney review

End every Med Chron cover note with this list: records kept out of the grid (same name with a different or missing date of birth; dates with only credit, payment or adjustment lines; lines whose sign is unclear), records missing for billed dates, notes with no bill, providers not yet complete (with the date the records run through), facts the records state differently (dates of injury, mechanism, history), Issues that need a decision, rows without a page or Bates cite, and whether the chronology may go to an expert.
