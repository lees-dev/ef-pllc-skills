DRAFT - FOR ATTORNEY REVIEW - ef-case-workbook v0.2.0

# Workbook update: {{LAST}}, {{FIRST}}

File name of this report: `MTD-YY.MM.DD Workbook Update; {{LAST}}, {{FIRST}}`

- Workbook: `MTD-{{FIRM_FILE_NAME}}` (draft copy; the firm's `{{FIRM_FILE_NAME}}` is unchanged, and so are its tabs and columns). The draft label is in this report only: the workbook has no notes cell for it.
- Event: {{production received / production served / DWQ records / deposition / pleading / answer / expert designation / other}}
- Source: {{firm file name(s)}}; Bates {{range}}; dated {{DATE}}
- Prepared by: {{initials}}  |  For: {{attorney}}

## Rows to add

Give each sheet's rows in its exact column order (see `references/sheets.md`). Leave a sheet out if the event does not touch it.

### {{Sheet tab title}}

`{{header row, exactly as the MTD- copy spells it: the firm file's own headers, which may differ from the blank template's}}`

| {{column 1}} | {{column 2}} | {{...}} | Source |
|---|---|---|---|
| {{value}} | {{value}} | {{...}} | {{file name p. / Bates}} |

(For the Production Index, the first row is the group row `{{Party}} {{YY.MM.DD}} Production`, then the documents in Bates order. For the Wriiten Discovery Review, the first row is `{{Party}} {{Written Response}} {{Date of Response}}`, then one row per request number.)

## Rows to change

| Sheet | Row (identify by its key: name, Bates, date and event) | Column | Was | Now | Source |
|---|---|---|---|---|---|
| Witness Index | {{NAME}} | Deposed | N | Y | {{deposition transcript file name}} |

## Checklist marks

| Sheet | Task | Column | Mark | Source |
|---|---|---|---|---|
| {{Case Checklist / Investigation}} | {{task}} | {{Status / Date / Completed}} | {{value}} | {{source}} |

## Not entered

{{Anything seen but not entered, and why: no source, unclear date, belongs in the Med Chron or another companion workbook, sheet the firm leaves empty.}}

## Open items for attorney review

- Break and Bates-label <file> (each combined original staff have not yet broken and labelled; cited meanwhile by its own pages): {{list}}
- Documents not yet Bates-labelled (indexed by file name and page): {{list}}
- Hot and Admissible proposals to confirm: {{list}}
- Suggested Photo images: {{list}}
- Facts with no source: {{list}}
- Deadlines triggered by this event, for ef-deadlines-dco: {{e.g. responses due, 18.001 affidavit served, counter-affidavit received}}
- Citations still `[UNVERIFIED]`: {{list}}
