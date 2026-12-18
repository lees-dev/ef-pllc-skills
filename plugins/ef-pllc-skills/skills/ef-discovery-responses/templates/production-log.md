DRAFT - FOR ATTORNEY REVIEW - ef-discovery-responses v0.2.0

<!-- Staging and Bates log for one production set. The rows below become Client Evidence Index rows in the main workbook's `MTD-` copy (`MTD-0 - <Last>, <First>`), never the firm's own; the set gets a Production Index section row. Fill from the documents themselves: never describe a document you have not opened. -->

# Production set: {{YY.MM.DD}} Plf's {{Initial | Supp}} Prod [{{FIRST_NUMBER}}-{{LAST_NUMBER}}]

File name of this log: `MTD-YY.MM.DD Memo; Production Log - Plf's {{Initial | Supp}} Prod [{{FIRST_NUMBER}}-{{LAST_NUMBER}}]`

- Matter: {{MATTER_SHORT}} | Produced to: {{DEFENDANTS}} | With: {{RESPONSE_OR_DISCLOSURE_TITLE}}
- Bates prefix: {{INITIALS}} (client's initials), six digits, a space before the number: `{{INITIALS}} 000001`
- Continues from the last range produced: {{INITIALS}} {{LAST_PRIOR_NUMBER}} (Client Evidence Index)
- Folder: `Discovery/z - Plf's Rsp/{{YY.MM.DD}} Plf's {{Initial | Supp}} Prod [{{FIRST_NUMBER}}-{{LAST_NUMBER}}]`

## 1. Staging (before labelling)

| Document (as named in the file) | Source folder | Stage | Why | Attorney decision |
|---|---|---|---|---|
| {{YY.MM.DD Type; Detail}} | {{folder}} | NTP | {{responsive to RFP No. N / Rule 194.2(b)(10) medical records and bills}} | n/a |
| {{YY.MM.DD Type; Detail}} | {{folder}} | Attn Rev | {{privilege / unrelated treatment / privacy / social media / tax / SSA / prior claim}} | {{produce / redact / withhold (DNP) / produce under protective order}} |
| {{YY.MM.DD Type; Detail}} | {{folder}} | DNP | {{privilege or sustained objection, with the withholding statement entry}} | {{confirmed by attorney on DATE}} |

Rules: nothing leaves Attn Rev without the attorney's decision; every DNP item matches a withholding statement entry or a sustained objection; break combined PDFs into individual documents before labelling.

## 2. Client Evidence Index rows (after labelling)

| Description/Document | Date | Bates Beginning | Bates End | Date Produced | Notes/Analysis | Hot (Y/N) Reason |
|---|---|---|---|---|---|---|
| {{Description}} | {{document date}} | {{INITIALS}} {{000001}} | {{INITIALS}} {{000045}} | {{DATE}} | {{responsive to RFP Nos. ...; redactions: ...}} | {{Y - reason / N}} |

## 3. Production Index section row

`[{{PARTY: Plaintiff}}] [{{DATE_OF_PRODUCTION}}]`, then one row per document: `Photo | Description | Date (of document) | Type [Contract, Email, Photo, Medical, Billing, Video, Manual] | Bates Beginning | Bates End | Notes/Analysis | Hot (Y/N) Reason | Redaction Log | Admissible (Y/N/Analysis) | 18.001Filed (Y/N)`

## 4. Checks

- Ranges are continuous with no gaps or overlaps; first and last numbers match the folder name.
- Every range cited in the written response appears in section 2.
- Redactions logged in the Redaction Log column; the unredacted original kept.
- Anything produced without labels is recorded in `0 - Produced (non-Bates'd)` and labelled before the next set.

---

## Open items for attorney review

- Attn Rev decisions still open: {{LIST}}.
- DNP items and their withholding statement entries: {{LIST}}.
- Documents expected but not yet received (outstanding records requests): {{LIST}}; next supplementation date {{DATE}}.
