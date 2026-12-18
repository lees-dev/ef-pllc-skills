---
name: ef-case-workbook
description: "Use when breaking a new case or updating the firm's main case workbook \"0 - <Last>, <First>\": its witness, production, chronology, glossary and other index sheets."
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# The main case workbook ("0 - Last, First")

> Changelog: 2026-12-18 v0.2.0 - Rows go in an `MTD-` copy beside the firm's main workbook, never into it, because the firm's workbook is its answer key; an update copies the firm's file under its exact name and layout, a new one starts from the blank template; the draft label stays in the report; an `MTD-` file is never a source; the description is quoted so it parses as YAML; every file it creates starts with `MTD-`, which only a person removes, the report included; the report quotes the copied workbook's own header rows; Claude proposes the break and Bates map of a combined PDF and splits only `MTD-` working copies, staff make or approve the broken, Bates-labelled firm documents, and until then the combined original is indexed and cited by its own pages with "break and Bates-label <file>" under Open items.

## What this does

Sets up ("breaks") and keeps current the firm's main case workbook, `0 - <Last>, <First>`, the hub of every matter: 24 sheets from Investigation to Deposition Index. It produces rows in each sheet's exact column order, every row tied to its source document, ready for staff to enter or for the attorney to review.

It does not build the companion workbooks (Med Chron, Provider List & Status, Economic Damages, Case Expenses, Reduction Requests, Settlement, Pretrial and Trial Outlines), compute deadlines (`ef-deadlines-dco`), or write discovery responses (`ef-discovery-responses`).

**The workbook is the firm's answer key.** The firm's case system measures its own extraction against these filled workbooks. A workbook therefore holds only what a person at the firm entered or approved from that matter's own documents. So you never write in `0 - <Last>, <First>` itself: put your rows in a draft copy beside it, `MTD-0 - <Last>, <First>`, and staff move the approved rows into the firm's workbook. An `MTD-` file is never a source. Never copy a row, a sheet or a whole workbook from one matter into another. A new workbook starts from the blank template, never another client's; an update copies the firm's current workbook.

## Before you start

Gather these. If one is missing, ask; if the work cannot be done safely without it, stop and say what is missing.

- **The matter**: the client's name as the firm writes it (Last, First), and confirmation that you are working in that one matter.
- **The job**: break a new file (a new sign-up or a referring attorney's file), or update after an event (a production served or received, records from a DWQ or subpoena, a deposition, a pleading, a new witness, an answer).
- **The firm's current workbook**, if one exists; its draft copy is `MTD-` plus its exact file name, whatever that name is. If none exists, the blank template `0 - Client, Name`, saved as `MTD-0 - <Last>, <First>` at the matter's top level.
- **The source documents** the firm received or filed, named the firm's way (`YY.MM.DD Type; Detail`, see `ef-house-style`) with Bates numbers where they have them.
- **For a production**: the producing party and the date of production. **For written discovery**: the party, the response and its date.

Never assume a date, a Bates number, a party's role or whether someone was deposed or disclosed. A fact without a source goes under Open items, not into a cell.

## Steps

1. **Open the right workbook, and work in its copy.** One matter. For an update, copy the firm's current workbook to `MTD-` plus its exact file name; for a new file, copy the blank template to `MTD-0 - <Last>, <First>`. Work there. If that copy already exists, ask before replacing it. Keep every tab, its order, its title and its header row exactly as the file has them; a new workbook has the template's 24, spelled as the template spells them, typos included (`Wriiten Discovery Review`, `Affliation`, `Defintion`, `Refernce`, `18.001Filed (Y/N)`): the firm's tools find sheets and columns by those exact words. Never rename, reorder or delete a tab or a column. Add rows; do not add columns.
2. **Break the file first, then index it** (General SOP). Propose the break: for each combined PDF or production, the individual documents in it, each with its page range in the combined original, its firm file name and folder (`ef-house-style`) and its Bates range (the Bates map). Any file you split out is an `MTD-` working copy, never a firm document; staff make or approve the broken, Bates-labelled firm documents. Index from those once they exist. Until then, index and cite the combined original by its own page numbers (and Bates where printed), never an `MTD-` split, and list "break and Bates-label <file>" under Open items.
3. **Fill the sheets the firm actually uses, in this order** (counts are matters with five or more filled rows, of 165): Witness Index (76), Production Index (43), Chronology (24), Glossary (20). Then, as the case moves toward mediation and trial: Rules/Principles/Themes, tab 14 (5), Concepts (5), Defense Arguments (4), Motion in Limine (2). The checklists (Investigation, Case Checklist, Client Evidence Checklist) are in every workbook; mark them as tasks are done. `references/playbook.md` has each sheet: what goes in, from which documents, when, and its conventions.
4. **Leave the sheets the firm has not used as they are**, unless the attorney asks. In all 165 matters the main workbook's Pleadings Index, Discovery Index, Deposition Index, Subpoena Index, Written Discovery Review, Client Evidence Index, Credibility Issues, Jury Charge, Language of Case and Anchors hold nothing beyond the template's rows (one stray row on one Anchors sheet aside). If the attorney wants one filled (a motion to compel, trial preparation), fill it with that sheet's columns and conventions.
5. **Write each row in the sheet's column order** (`references/sheets.md`). Dates as real, sortable dates (with a time when the source gives one, so same-day events sort). Bates in `Bates Beginning` and `Bates End`. The document by its firm file name or Bates range, plus page.
6. **Apply the firm's flags** (Playbook below): Photo, Hot (Y/N) Reason, Admissible, 18.001 Filed, Deposed, Disclosed?, Subpoena Range?, CF cross-references.
7. **Carry the event into every sheet it touches.** A new production adds a group row and document rows to the Production Index, new people to the Witness Index, dated events to the Chronology, new terms to the Glossary. Records from a DWQ go to the Production Index, the Chronology and the Med Chron (DWQ SOP).
8. **Mark the checklists.** Investigation: `Requested` and `Completed` dates. Case Checklist: `Status | Date | Initials | Notes`. Deadline rows in the Case Checklist come from `ef-deadlines-dco`.
9. **Report what changed** using the template, with every row's source, and list Open items.

## Playbook

The rules never to miss. The full sheet-by-sheet guide is in `references/playbook.md`; the exact columns are in `references/sheets.md`.

- **One matter.** A new workbook starts from the blank template; an update copies the firm's current workbook. Never carry rows, terms, witnesses or themes from another matter, even "as an example". The workbook is the answer key the firm measures against.
- **Production Index group rows.** Each production opens with a one-cell group row in the Description column, `[Party] [Date of Production]` (for example `{{Producing party}} {{YY.MM.DD}} Production`), followed by one row per document in Bates order.
- **Written Discovery Review group rows.** Each response opens with `[Party] [Written Response] [Date of Response]`, then one row per request: `Number | Request | Objections | Response/Production | Compel/Strike Objection | Notes/Analysis | Hot (Y/N) Reason`.
- **Hot (Y/N) Reason.** `Y - <one line on why it matters>` or `N`. Hot is a proposal; the attorney decides.
- **Admissible.** `Y`, `N` or a short analysis naming the predicate (business-records affidavit, 18.001 affidavit, produced by the opposing party, party admission) or the problem. Mark it as a proposal for the attorney.
- **18.001 Filed.** `Y` only when the 18.001 affidavit covering that record was served and its notice (the firm's NOFA) filed; the date goes in the Client Evidence Checklist's `18.001 Filed Date`.
- **Photo.** The first column of the visual sheets holds an image (the person, the page, the scene, the vehicle), not text. You cannot place images: leave it blank and list suggested images, with their source, under Open items.
- **CF.** "CF" columns cross-reference another sheet or document: `CF <Sheet>: <item> (<Bates or page>)`.
- **Witness Index flags.** `Deposed` Y/N (the firm's most-used flag), `Disclosed?` (by whom and in which disclosure), `Subpoena Range?` (Texas 150 miles, TRCP 176.3(a); federal 100 miles, or anywhere in the state for a party, a party's officer, or a trial witness who would not incur substantial expense, FRCP 45(c)(1)(B); give the residence county and courthouse county or say "unknown").
- **Every row cites its source.** No source, no row.
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Work in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - <Last>, <First>`); if that copy exists, ask before replacing it. Never cite an `MTD-` file.

## Output

Fill `templates/break-the-case.md` for a new file and `templates/workbook-update.md` for an update. The header reads:

`DRAFT - FOR ATTORNEY REVIEW - ef-case-workbook v0.2.0`

Your rows are in the draft copy, `MTD-` plus the firm's file name (`MTD-0 - <Last>, <First>` for a new one); the firm's workbook keeps its name and changes only when staff move approved rows into it. The main workbook's template has no notes cell outside its sheets' columns (`references/sheets.md`), so the draft label goes in the report only, and the report says so; the `MTD-` name marks the workbook as a draft. The report is a file you create, so it is named `MTD-YY.MM.DD Workbook Update; <Last>, <First>` (a new file: `MTD-YY.MM.DD Break the Case; <Last>, <First>`).

## Verify before you hand it over

- Every row cites its source (firm file name and page, or Bates range), never an `MTD-` file. Nothing from another matter.
- A combined original that staff have not yet broken and Bates-labelled is cited by its own page numbers (and Bates where printed), and "break and Bates-label <file>" is under Open items.
- The firm's `0 - <Last>, <First>` is unchanged; the work is in the `MTD-` copy.
- A new workbook's tab titles, header rows and column order match `references/sheets.md` exactly; an updated one keeps the firm file's own, and the report quotes each header row as the `MTD-` copy spells it. No tab or column renamed, moved or added.
- The report's file name starts with `MTD-`.
- Every production has its group row; document rows run in Bates order; `Bates Beginning` is not after `Bates End`.
- Chronology rows sort by date; a row with an unknown date is in Open items, not guessed.
- Each person appears once in the Witness Index; each term once in the Glossary.
- Hot, Admissible and 18.001 Filed entries are marked as proposals where an attorney has not confirmed them.
- Every statute or rule named in a cell is listed as verified in `references/authorities.md` or marked `[UNVERIFIED]`.

## Open items for attorney review

End every output with this list: "break and Bates-label <file>" for each combined original staff have not yet broken and Bates-labelled; every other document not yet Bates-labelled, indexed by file name and page; facts with no source; Hot and Admissible calls to confirm; suggested Photo images; people whose role, deposition or disclosure status is unknown; sheets the firm usually leaves empty that this matter may need; and deadlines seen in the documents, to hand to `ef-deadlines-dco`.
