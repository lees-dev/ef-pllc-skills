DRAFT - FOR ATTORNEY REVIEW - ef-deadlines-dco v0.2.0

# Deadline schedule: {{LAST}}, {{FIRST}}

File name: `MTD-YY.MM.DD Deadlines; {{LAST}}, {{FIRST}}` (the Outlook entries are in the same file)

- Court: {{court}}  |  Discovery level: {{1 / 2 / 3}} ({{source}})
- Order used: {{DCO title}}, signed {{DATE}} ({{firm file name}}); superseded orders: {{list or none}}
- Triggers: incident {{DATE}} ({{source}}); suit filed {{DATE}}; served {{DATE}} by {{method}}; answer filed {{DATE}} ({{defendant}}); trial {{DATE}}
- Prepared {{YY.MM.DD}} by {{initials}} for {{attorney}}

Every date below is a proposal. **Attorney to confirm each against the court's order, the local rules and the holiday calendar.**

## 1. Limitations

| Item | Date | Rule | Trigger (source) | Weekday / flag | Tolling checks |
|---|---|---|---|---|---|
| SOL (firm date: incident + 730) | {{DATE}} | CPRC 16.003, 16.072 | incident {{DATE}} ({{source}}) | {{weekday}} | {{each check: applies / does not / unknown}} |
| Statutory anniversary | {{DATE}} | CPRC 16.003 | same | {{weekday}} | |
| Notice of claim (governmental unit) | {{DATE or N/A}} | CPRC 101.101 | incident | | {{charter period?}} |

## 2. The DCO, item by item

| DCO item | Event | Kind | Date | Last day to file (heard-by items) | Weekday / flag | DCO words in brief |
|---|---|---|---|---|---|---|
| 1 | Joinder | completed by | {{DATE}} | | | |
| 2(a) | Pltf Expert Designation (w/o Rpt) | served by | {{DATE}} | | | |
| 2(b) | Def Expert Designation (w/o Rpt) | served by | {{DATE}} | | | |
| 3 | Mediation | completed by | {{DATE}} | | | |
| 4 | Discovery | completed by | {{DATE}} | last day to serve written discovery: {{DATE}} | | |
| 5(a) | Dispositive Motions: no-evidence MSJ not heard before | not before | {{DATE}} | | | |
| 5(b) | Dispositive Motions | heard by | {{DATE}} | {{DATE minus 36}} (TRCP 166a(g)(1); TRCP 4) | | |
| 6 | Expert Challenge | heard / filed by | {{DATE}} | {{if heard by: last day to file}} | | |
| 7 | Pleadings | filed by | {{DATE}} | | | |
| 8 | Docket Call | appear on | {{DATE}} | | | |
| 9 | Trial | set for | {{DATE}} | | | |

## 3. Rule deadlines (not dated in the order)

| Item | Date | Rule | Trigger (source) | Computation | Weekday / flag |
|---|---|---|---|---|---|
| Initial disclosures | {{DATE}} | TRCP 194.2(a) | first answer or general appearance filed {{DATE}} (whichever first) | + 30 | |
| 18.001 affidavits and NOFA | {{DATE}} | CPRC 18.001(d), (d-2) | answer filed {{DATE}}; Pltf designation {{DATE}} | earliest of answer + 90 and designation | |
| 18.001 affidavits, later providers | {{DATE}} | CPRC 18.001(d-1) | Pltf designation | designation date | |
| 18.001 supplements | {{DATE}} | CPRC 18.001(h)(1) | trial | trial minus 60 | |
| Def counter-affidavits due | {{DATE}} | CPRC 18.001(e) | answer; Def designation | earliest of answer + 120 and Def designation | |
| Responses to our written discovery | {{DATE}} | TRCP 196.2, 197.2, 198.2, 21a(c) | served {{DATE}} by {{method}} | + 30 (+ 3 if mail) | |
| Our responses to their written discovery | {{DATE}} | same | served {{DATE}} by {{method}} | + 30 (+ 3 if mail); RFAs deemed if late (198.2(c)) | |
| Pretrial disclosures | {{DATE}} | TRCP 194.4(b) | trial | trial minus 30 unless ordered | |
| Supplementation cut-off | {{DATE}} | TRCP 193.5(b) | trial | trial minus 30 | |
| Jury demand and fee | {{DATE or on file}} | TRCP 216 | trial | not less than 30 days before | |
| Business records affidavits served | {{DATE}} | TRE 902(10)(A) | trial | trial minus 14 | |
| Responsible third party motion (Def) | {{DATE}} | CPRC 33.004(a) | trial | trial minus 60 | |
| {{other: MSJ response, DWQ objections, quash}} | {{DATE}} | {{rule}} | {{trigger}} | {{computation}} | |

## 4. Case Checklist rows (for the main workbook's `MTD-` copy, `MTD-0 - <Last>, <First>`; ef-case-workbook)

| Case Checklist row | Status | Date | Initials | Notes |
|---|---|---|---|---|
| Statute of Limitations Date / File petition by | | {{DATE}} | | CPRC 16.003; tolling: {{summary}} |
| Scheduling Order and Trial Date received and calendared? | | {{DATE}} | | {{order}} |
| Plaintiff's Expert Witness Designation Deadline | | {{DATE}} | | {{DCO 2(a) / TRCP 195.2}} |
| File Medical and Billing Record Affidavits (90 days) | | {{DATE}} | | CPRC 18.001(d), earliest-of |
| File ... Affidavits for treatment first received after the 90 day deadline | | {{DATE}} | | CPRC 18.001(d-1) |
| File Supplemental Medical and Billing Record Affidavits 60 days before trial | | {{DATE}} | | CPRC 18.001(h)(1) |
| File Motion to Strike Counteraffidavit | | {{DATE}} | | CPRC 18.001(e), (e-1), (h)(2) |
| Trial Date | | {{DATE}} | | DCO item {{n}} |
| Trial Preparation Order and PreTrial Documents Due Date | | {{DATE}} | | {{order}} |

## Open items for attorney review

- Triggers not found: {{service / answer / method of service / DCO}}
- Tolling questions to decide: {{list}}
- Dates on a weekend or holiday, and how treated: {{list}}
- Where the firm's tools and the current rules differ: {{21-day MSJ reminder vs TRCP 166a(g)(1); Case Checklist "answer is due" vs CPRC 18.001(d) "files an answer"}}
- Local rules and trial preparation order to read: {{list}}
- Citations still `[UNVERIFIED]`: {{list}}
- Every deadline above: attorney to confirm against the court's order.
