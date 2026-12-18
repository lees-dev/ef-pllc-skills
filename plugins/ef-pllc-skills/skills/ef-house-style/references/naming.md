# Naming convention

Measured on the firm's matters (counts only): of the file names that start with a date, 73,318 use the six-digit `NN.NN.NN` form. In 71,876 of those the first pair is above 12, so it is the year. The firm writes **year, month, day**. The SOPs call this the "6 number date".

## General form

```
YY.MM.DD <Type>; <Detail>
```

- `YY.MM.DD` is the document's own date (signed, sent, file-stamped or received), not the day it was saved.
- `<Type>` is the document type in the firm's abbreviations (`glossary.md`): Ltr, NOD, COD, NOI, Mtn, PO, Aff, ROG, RFP, RFA, Rsp, Supp, Amd, RR, FA, and so on.
- `; ` separates the type from the detail. About 23,000 file names follow this exact shape.
- `<Detail>` says who and what: the party, the target, the record type, an order number, an amount.

## Patterns the SOPs set

| Document | Pattern |
|---|---|
| Email from the other side | `YY.MM.DD HHMM <Sender> (<Party>) to EF - <subject>` |
| Email from the firm | `YY.MM.DD HHMM EF to <Recipient> (<Party>) - <subject>` |
| Defendant's deposition notice | `YY.MM.DD Def (<Party>) NOD; <Deponent> (<date> @ <time> in person / via Zoom)`; `NOD & SDT` when a subpoena duces tecum is attached |
| DWQ notice of intent | `YY.MM.DD NOI. <Target> (<Record type>). (Order <no.>)` |
| DWQ certificate / notice of delivery | `YY.MM.DD COD. <Target> (<Record type>). (Order <no.>)` |
| A filing the defendant proposes | `YY.MM.DD [Def Proposed] <Document>`, e.g. `[Def Proposed] Mtn for Continuance` |
| Reduction request | `YY.MM.DD OFFER. RR. <Provider>. <Client> [<billed>] - <offered>`; the same with `COUNTER.` and `APPROVED.` |
| Final-accounting check | `YY.MM.DD Check <no.>. FA. <Payee>. <Client> - <amount>` |
| Client disbursement check | `YY.MM.DD Check <no.>. Client Disbursement. <Client> - <amount>` |
| Funding agreement | `YY.MM.DD Funding Agreement [No. <n>] - <amount>K` |

File counts behind the email form: 29,814 names carry a time after the date; 9,820 are emails to the firm and 7,764 from it.

## Workbooks

The firm's own workbooks lead with `0 - ` (or `--`) so they sort first in the folder:

- `0 - <Last>, <First>`: the main case workbook.
- `0 - Med Chron; <Last>, <First>`
- `0 - Economic Damages Spreadsheet. <Client>`
- `0 - Reduction Rqst Efforts; <Last>`
- `0 - Final Accounting Spreadsheet; <Last>, <First>`
- `00 - Case Expenses & Invoices`
- `0 - Pretrial Outline; <Plaintiff> v. <Defendant>`, `0 - Trial Outline; <Plaintiff> v. <Defendant>`

A draft that Matilda or Claude makes of one of these workbooks is a new file beside it, named `MTD-` followed by the firm's file name exactly (`MTD-0 - Med Chron; <Last>, <First>`), even when that name departs from the patterns above; a new workbook's draft uses the pattern. It never replaces the firm's file, and it is never cited as a source.

## Claude's drafts

Every file Claude creates in the firm's folders starts with `MTD-`, followed by the name it would otherwise have under this page: `MTD-YY.MM.DD Plf's Original Petition`, `MTD-YY.MM.DD Ltr to Client; Mediation`, `MTD-0 - <Last>, <First>`. That covers a workbook copy, an updated document (`MTD-` plus the firm's exact file name) and every new draft: petition, demand, discovery set, letter, memo. A person removes the prefix when they approve, file or send the file; Claude never removes it. Matilda reads every file in the firm's folders as evidence unless its name starts with `MTD-`, so an unprefixed draft would later be read as the firm's own work.

## Abbreviations inside names

`w` (with), `w.o` (without), `re` (regarding), `apprvd` (approved), `FS` (file stamp: never written into a name, because only file-stamped pleadings are kept in the main Pleadings folder), `v.` (version, in drafts).

## Calendar entries

`<Client> - [Deadline] <Event>`, and for reminders `<Client> - [Reminder; <N> Days] <Event>` (see ef-deadlines-dco).
