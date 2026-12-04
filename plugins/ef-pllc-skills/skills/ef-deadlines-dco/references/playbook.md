# Playbook: deadlines, the DCO and the firm's reminders

## Where the firm's practice comes from

- **The DCO date calculator** (the firm's template): a left block computing reminders back from each DCO date, and a "Misc. Deadline Calculator" block computing forward from the answer, the incident and service of written discovery. Each line carries the Outlook entry text and a Notes column where staff mark a date that falls on a Saturday or Sunday.
- **The Case Checklist** in the main case workbook: the limitations and file-by date, the scheduling order and trial date "received and calendared?", the plaintiff's expert designation deadline, four 18.001 rows, the trial date and the pretrial documents.
- **The SOPs**: the Pleadings SOP (after e-filing, calendar whatever was filed and calendar any follow-up), the Depos SOP (calendar a deposition the defendant notices; if it carries a subpoena duces tecum, calendar the response deadline), the DWQ SOP (calendar the deadline to quash a defendant's DWQ), the Settlement SOP (calendar the deadline to receive the check after the executed release is sent).
- **The orders themselves**: the firm's DCOs follow one standard district-court form, "Scheduling and Docket Control Order", in its own order (`references/dco-events.md`).

## Calendar entry names

The firm's calendar is Outlook. Every entry is named:

- `{{CLIENT}} - [Deadline] {{Event}}` for the deadline itself;
- `{{CLIENT}} - [Reminder; {{N}} Days] {{Event}}` for a reminder N days before it, with a short note in parentheses when the calculator has one: `(See Notes)`, `(SEE NOTES)`, `(Business/Billing Records TRE 902(10)(A))`, `(TRCP 193.7 self-authenticating)`, `(PRETRIAL docs)`, `(MUST file dispositive motions TRCP 166a(c))`, `(MSJ Hearing)`;
- `{{CLIENT}}` is the client's name exactly as the calculator's `Case:` cell holds it, the same in every entry of the matter.

The calculator writes some entry names out in full and leaves the rest of its reminder lines with only a date; give those the same pattern. Put in each entry's body: the rule and its trigger, the source document, what has to be done by then, and "Attorney to confirm against the court's order". Where the calculator says "See Notes", the body is where those notes go.

## The firm's reminder schedule (the date calculator)

Reminders count back from the deadline (deadline minus N days).

| Event (entry words) | Deadline from | Reminders (days before) | Calculator notes on reminders |
|---|---|---|---|
| Trial | DCO trial setting | 120, 90, 30, 14, 10, 7 | 120 "(See Notes)"; 14 "(Business/Billing Records TRE 902(10)(A))"; 10 "(TRCP 193.7 self-authenticating)"; 7 "(PRETRIAL docs)" |
| Docket Call | DCO | 30, 14, 7 | |
| Pleadings | DCO | 7 | |
| Dispositive Motions | DCO ("heard by") | an "(MSJ Hearing)" reminder, 30, 21, 7 | 21 "(MUST file dispositive motions TRCP 166a(c))" |
| Mediation | DCO | 60, 30 | 60 "(See Notes)" |
| Discovery | DCO (end of discovery) | 90, 60, 30, 7 | 90 "(See Notes)" |
| Expert Challenge | DCO | 60, 30, 7 | |
| Pltf Expert Designation (w/o Rpt) | DCO (a) | 90, 30, 7 | 90 "(SEE NOTES)" |
| Def Expert Designation (w/o Rpt) | DCO (b) | none | |
| Joinder | DCO | 90, 30, 7 | |
| NOFA | answer filed + 90 days | 30, 7 | |
| Disclosures | first answer or general appearance filed + 30 days | 7 | |
| SOL | incident (DOA) + 730 days | 180, 90 | |
| Written Disc | served + 30 days | 14, 7 | |

Notes the skill writes into the bodies of the "See Notes" reminders (proposed; the attorney adjusts):

- **Trial, 120 days**: start the trial preparation list in the Case Checklist: every record ordered and received; supplement discovery responses, the witness list and the expert designation, including the defendant's witnesses; review the pleadings for amendment; 18.001 supplements due by trial minus 60; pretrial disclosures due by trial minus 30 unless the court orders otherwise (TRCP 194.4(b)); jury demand and fee on file by trial minus 30 if not already (TRCP 216).
- **Trial, 14 days**: TRE 902(10)(A) requires business records and their affidavits served on every party at least 14 days before trial; confirm every record the firm will offer was served in time.
- **Trial, 10 days**: TRCP 193.7 lets a party object to the authenticity of its own produced documents within ten days after actual notice that they will be used. The notice must go out early enough that the ten days end before trial; this reminder is the last safe point, not the target.
- **Trial, 7 days**: pretrial documents under the court's trial preparation order (party and attorney list and scheduling statement, motion in limine, exhibit list, witness list, proposed charge). The order sets the real due date.
- **Mediation, 60 days**: schedule the mediator and date if not set; the mediation spreadsheet and statement; the demand and damages model current.
- **Discovery, 90 days**: last day to serve written discovery so the responses fall inside the period (end minus 30, minus 33 if served by mail); non-party document subpoenas no later than 30 days before the end (TRCP 205.3(a)) with the notice served 10 days before the subpoena (TRCP 205.2); depositions still needed.
- **Pltf Expert Designation, 90 days**: experts retained and reports in progress; 18.001 affidavits for providers first seen after the answer are due by this date (CPRC 18.001(d-1)); decide whether to serve reports with the designation ("w/o Rpt" means the designation is due whether or not a report is served; without a report the expert must be made available for deposition reasonably promptly, TRCP 195.3(a)(1)).

## Forward deadlines the calculator computes, and what the rules add

| Calculator line | Calculator date | What the rule says | What to calendar |
|---|---|---|---|
| NOFA | answer filed + 90 | CPRC 18.001(d): serve each 18.001 affidavit by the earliest of 90 days after the defendant files an answer, the offering party's expert designation date under a court order, or the date under the TRCP; (d-2) file a notice of service with the clerk when serving. | The earlier of answer + 90 and the plaintiff's expert designation date. With several defendants, count from the first answer unless the attorney decides otherwise. |
| Disclosures | answer filed + 30 | TRCP 194.2(a): initial disclosures within 30 days after the first answer or general appearance; a party joined later, 30 days after being served or joined; unless agreed or ordered otherwise. | First answer or general appearance + 30 (the calculator's "answer filed" cell takes whichever came first); a late-joined party's own date. |
| SOL | DOA + 730 | CPRC 16.003: suit not later than two years after the day the cause accrues; death claims accrue at death; CPRC 16.072 extends a weekend or holiday last day to the next day county offices are open. | The calculator's date. When the two years cross a February 29, incident + 730 lands one day before the anniversary: the safe side, keep it. Never calendar later than the anniversary. Run the tolling checklist (`references/limitations.md`). |
| Written Disc | served + 30 | TRCP 196.2(a), 197.2(a), 198.2(a): written responses within 30 days after service; TRCP 21a(c): +3 days when served by mail; a request for admissions not answered in time is deemed admitted (198.2(c)). | Served + 30 (+3 for mail); flag requests for admissions in the entry. |

## Rule deadlines the calculator does not carry

Add these when they apply, each marked as rule-derived and for the attorney to confirm.

| Item | Rule | Trigger | Computation |
|---|---|---|---|
| Defendant's answer due | TRCP 99(b) | service of citation | 10:00 a.m. on the Monday next after 20 days from service |
| 18.001 affidavits, provider first seen after the answer | CPRC 18.001(d-1) | plaintiff's expert designation date | by the earlier of the court-ordered or rule designation date |
| 18.001 supplemental affidavits | CPRC 18.001(h)(1) | trial date | on or before the 60th day before trial |
| Defendant's counter-affidavit due | CPRC 18.001(e) | answer filed; defendant's designation date | earliest of answer + 120, the defendant's court-ordered designation date, or its rule date |
| Counter-affidavit to a (d-1) affidavit | CPRC 18.001(e-1) | service of the (d-1) affidavit | the later of 30 days after service or the defendant's designation date |
| Counter-affidavit supplement | CPRC 18.001(h)(2) | trial date | on or before the 30th day before trial |
| Expert designation with no DCO date | TRCP 195.2 | end of discovery | party seeking affirmative relief: 90 days before; all others: 60 days before |
| End of discovery with no DCO date (Level 2) | TRCP 190.3(b)(1)(A) | first initial disclosures due; trial | the earlier of 30 days before trial or nine months after the first initial disclosures were due |
| Last day to serve written discovery | TRCP 196.2, 197.2, 198.2; the DCO's discovery paragraph | end of discovery | end minus 30 (minus 33 if served by mail) |
| Last day to file an MSJ to be heard by the DCO date | TRCP 166a(g)(1) (2026) | DCO dispositive-motion hearing deadline | hearing deadline minus 36 days (the hearing may not be set within the 35 days after filing, and the filing day is not counted (TRCP 4), so day 36 is the earliest setting); the court must set it within 60 days after filing (90 in the listed cases) |
| Our response to a defense MSJ | TRCP 166a(d)(1) (2026) | the motion's filing | filed + 21 days, unless leave or agreement |
| Our reply to an MSJ response | TRCP 166a(e)(1) (2026) | the response's filing | filed + 7 days |
| Pretrial disclosures (witnesses, exhibits) | TRCP 194.4(b) | trial date | at least 30 days before trial unless the court orders otherwise |
| Supplementation | TRCP 193.5(b) | trial date | a supplement less than 30 days before trial is presumed not reasonably prompt: supplement before trial minus 30 |
| Jury demand and fee | TRCP 216 | trial date | a reasonable time before, and not less than 30 days before, trial |
| Pleadings without leave | TRCP 63 | trial date, or the DCO pleadings date | later pleadings need leave within 7 days of trial or after the court's deadline |
| Responsible third party motion (defendant's) | CPRC 33.004(a) | trial date | on or before the 60th day before trial |
| Our objection to a responsible third party motion | CPRC 33.004(f) | service of the motion for leave | on or before the 15th day after service |
| Defendant's DWQ: objections and cross-questions | TRCP 200.3(b) | service of the notice and direct questions | within 10 days; the notice itself must be served at least 20 days before the deposition (TRCP 200.1(a)) |
| Defendant's DWQ: motion to quash or for protection | TRCP 192.6(a) | the DWQ notice | within the time to respond; calendar it the day the notice arrives (DWQ SOP) |
| Records custodian affidavits for trial | TRE 902(10)(A) | trial date | served at least 14 days before trial |
| Authenticity of produced documents | TRCP 193.7 | actual notice of intended use | objections within ten days after notice; serve the notice well before the pretrial conference |
| Earliest default judgment | TRCP 107(h) | proof of service filed with the clerk | not until the return has been on file ten days, excluding the day of filing and the day of judgment; and only after the answer date has passed (TRCP 99(b)) |

## Computing time

- **TRCP 4**: exclude the day of the trigger; include the last day unless it is a Saturday, Sunday or legal holiday, then the next day that is not. In periods of five days or less, Saturdays, Sundays and legal holidays are not counted, except that they are counted in the three-day mail extension of Rules 21 and 21a.
- **TRCP 21a**: e-service through the filing manager is complete on transmission; mail and commercial delivery on deposit; fax on receipt, and after 5:00 p.m. the recipient's time it counts as the next day. Add 3 days to a period running from service only when the paper was served by mail.
- **TRCP 21(f)(5)**: an e-filed document is timely if filed before midnight on the deadline (unless a time of day is set); filed on a Saturday, Sunday or legal holiday, it is deemed filed the next business day.
- **Statutes**: Gov't Code 311.014 (first day excluded, last included; weekend or legal holiday extends to the next business day; a month period ends on the same numbered day). CPRC 16.072 for limitations.
- **Holidays**: Gov't Code 662.003 lists national and state holidays. Whether a state holiday, or a day the clerk's office is closed, extends a deadline is for the attorney; check the court's holiday schedule.
- **Court-ordered dates** are fixed dates: do not move them for a weekend; flag the weekend instead.
- **Reminders** on a weekend or holiday move to the business day before.

## The Case Checklist's deadline rows

Fill `Status | Date | Initials | Notes` for these rows of the main workbook's Case Checklist (via `ef-case-workbook`):

| Case Checklist row | Date to enter | Notes column |
|---|---|---|
| Statute of Limitations Date / File petition by | the SOL date; file-by = the firm's target before it | CPRC 16.003; tolling checked: {{yes/no, items}} |
| Calendar dates in case Master spreadsheet and Outlook | date calendared | entries created per `templates/calendar-entries.md` |
| Scheduling Order and Trial Date received and calendared? | DCO signed date | which order (original, agreed, amended) |
| Plaintiff's Expert Witness Designation Deadline | DCO (a) date, or TRCP 195.2 | DCO paragraph or rule |
| File Medical and Billing Record Affidavits 90 days after Defendant's answer is due | earliest of answer filed + 90 and the plaintiff's designation date | CPRC 18.001(d); the statute counts from the answer's filing, not its due date; NOFA filed with service |
| File ... Affidavits for treatment first received after the 90 day deadline by plaintiff's expert witness designation deadline | plaintiff's designation date | CPRC 18.001(d-1) |
| File Supplemental Medical and Billing Record Affidavits 60 days before trial | trial minus 60 | CPRC 18.001(h)(1) |
| File Motion to Strike Counteraffidavit (Def: 120 days after answer OR Def's DEW OR 30 days before trial) | defendant's counter-affidavit deadline | CPRC 18.001(e), (e-1); 30 days before trial is the counter-affidavit supplement date, (h)(2) |
| Trial Date | DCO trial setting | DCO paragraph |
| Trial Preparation Order and PreTrial Documents Due Date | the date in the court's trial preparation order | the order; the calculator's 7-day "(PRETRIAL docs)" reminder |

## Where the calculator and the current rules differ

Tell the attorney; do not change the firm's calculator.

1. **Dispositive motions.** The calculator's 21-day reminder "(MUST file dispositive motions TRCP 166a(c))" reflects the former rule (a motion filed at least 21 days before its hearing). Under the 2026 rewrite a hearing or submission cannot be set within 35 days after filing (166a(g)(1)), and the response is due 21 days after filing (166a(d)(1)). Calendar the "last day to file" at hearing deadline minus 36 (day 36 after filing is the earliest permitted setting), and the response deadline on any defense motion. The attorney confirms the effective date of the rewrite and which version governs a motion pending across it.
2. **NOFA.** The calculator counts from the answer's filing, as the statute does; the Case Checklist's row says "answer is due". Use the filing date, and the earlier expert designation date where it comes first.
3. **SOL.** Incident + 730 days is one day short of the anniversary when the period crosses February 29. That is the conservative side; keep it, and record the statutory anniversary in the entry body.
