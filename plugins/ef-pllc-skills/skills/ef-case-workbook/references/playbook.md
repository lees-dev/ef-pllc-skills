# Playbook: the main case workbook

How the firm uses `0 - <Last>, <First>`, sheet by sheet, in the order the firm actually fills them.

## Why the workbook matters

- The General SOP's principles apply here first: simplicity and clarity; capture, dominate and move information; "how you do anything is how you do everything"; get to zero; clean station. The workbook is where information is captured so anyone at the firm can find it at a glance.
- **Breaking the file** has two halves (General SOP glossary): (1) take a received file apart so it fits the firm's folders and names, and (2) enter the case information into the workbook and the other organizing documents. "Breaking a document" or "breaking the production" means separating a combined PDF into its individual Bates-labelled documents. Do both halves, in that order. You propose the break and the Bates map (each document's page range in the combined original, firm file name, folder and Bates range); any file you split out is an `MTD-` working copy. Staff make or approve the broken, Bates-labelled firm documents. Until they exist, index and cite the combined original by its own page numbers (and Bates where printed), never an `MTD-` split, and list "break and Bates-label <file>" under Open items.
- **The answer key.** The firm's case system measures its own extraction against these filled workbooks, so a workbook must hold only what the firm entered from that matter's own documents. Never copy rows, sheets or a workbook between matters, never seed one matter from another, and never put a fact from one matter into another's workbook.

## How much the firm uses each sheet

Measured on the firm's server, counts only: 180 main workbooks (files holding at least four of the six index sheets) in 165 client matters, out of 4,061 reference spreadsheets in 169 matters. A row counts as filled when it differs from every row of the blank template for that sheet.

| Sheet | Matters with 2+ filled rows | 5+ rows | 20+ rows | Median rows where used |
|---|---|---|---|---|
| Witness Index | 85 | 76 | 43 | 21 |
| Production Index | 43 | 43 | 30 | 59 |
| Chronology | 49 | 24 | 6 | 5 |
| Glossary | 34 | 20 | 16 | 6 |
| Rules/Principles/Themes (tab 14) | 8 | 5 | 3 | 12 |
| Concepts | 7 | 5 | 0 | 5 |
| Defense Arguments | 17 | 4 | 0 | 2 |
| Investigation | 86 | 3 | 0 | 4 |
| Case Checklist | 69 | 3 | 0 | 4 |
| Motion in Limine | 5 | 2 | 1 | 3 |
| Evidence Index | 4 | 1 | 1 | 3 |
| Theory & Law | 1 | 1 | 0 | 10 |
| Client Evidence Checklist | 1 | 1 | 0 | 7 |
| Voir Dire | 1 | 1 | 0 | 15 |
| Pleadings Index, Discovery Index, Deposition Index, Subpoena Index, Wriiten Discovery Review, Client Evidence Index, Credibility Issues, Jury Charge, Language of Case, Anchors | 0 | 0 | 0 | - |

Reading the table:

- **Witness Index and Production Index are the workhorses.** Where the Production Index is used it is long (median 59 rows; the longest past 1,000).
- **Investigation and Case Checklist** rows differ from the current template in many matters mostly because older template versions worded the tasks differently; the `Requested`/`Completed` and `Status` columns are marked in only 2 and 4 matters. Mark them anyway: an unmarked checklist tells nobody what was done.
- **The provider list lives in its own workbook**, not here: a separate Provider List & Status workbook is in 157 matters, while the main workbook's Client Evidence Checklist is filled in one. Do not keep a second list of record orders in the main workbook: orders live in the provider list (its sheets carry a Date Ordered column but no 18.001 column). The 18.001 status does live here: `18.001Filed (Y/N)` on the Production Index rows, and the date in the Client Evidence Checklist's `18.001 Filed Date` on that provider's row. Use the rest of the Client Evidence Checklist for the non-medical damages evidence.
- **Ten sheets have never been filled** in the main workbook. They stay in the template for trial work. Fill one only when the attorney asks, and then follow its columns exactly.
- **Companion workbooks** sit beside this one (matters holding each): Medical Chronology 163, Economic Damages 162, Case Expenses 161, Reduction Requests 160, Provider List & Status 157, the Pretrial Outline's witness, exhibit and limine sheets about 156, the Trial Outline's opening, closing, voir dire, trial and order-of-proof sheets about 158, Settlement Spreadsheet 153. Their content does not belong in the main workbook; cross-reference it with CF.

## Sheet by sheet, in the order the firm uses them

### 1. Witness Index

- **What**: every person or entity with knowledge: the client, family and before-and-after witnesses, the defendant and its employees, eyewitnesses, the investigating officer, treating providers, records custodians, corporate representatives, the firm's and the defendant's experts.
- **From**: the crash or incident report, client intake and questionnaire, initial disclosures and responses (both sides), records, deposition notices and transcripts, expert designations.
- **When**: at break; then whenever a new person appears in a production, a disclosure or a deposition; when someone is deposed; before each expert designation and supplementation.
- **Columns**: `Photo | Name | Affliation | Role | References | Deposed | Disclosed? | Subpoena Range? (Tex -150 miles) (Fed - 100 miles) | Notes`, with `Potential Admissions` under Notes.
- **Conventions**: one row per person. `Affliation` is who they are with (party, employer, provider). `Role` is their part in the story (driver, eyewitness, treating physician, records custodian, corporate representative). `References` lists where they appear (Bates or file name and page). `Deposed` is `Y` or `N` (the flag the firm marks most). `Disclosed?` says by whom and in which disclosure. `Subpoena Range?` compares where the person lives or is served with the trial court's county: within 150 miles for a Texas subpoena, 100 miles for a federal one; write "unknown" rather than guess. `Potential Admissions` lists what the witness should concede, each with its source.

### 2. Production Index

- **What**: every document any party produced, the firm's own productions included, document by document.
- **From**: the production as received or served, once staff have broken it into individual Bates-labelled documents; until then, the combined original by its own page numbers (and Bates where printed), with "break and Bates-label <file>" under Open items.
- **When**: the day a production is served or received; again when the attorney marks Hot or Admissible; when an 18.001 affidavit is served.
- **Columns**: `Photo | Description | Date (of document) | Type [Contract, Email, Photo, Medical, Billing, Video, Manual] | Bates Beginning | Bates End | Notes/Analysis | Hot (Y/N) Reason | Redaction Log | Admissible (Y/N/Analysis) | 18.001Filed (Y/N)`.
- **Conventions**:
  - Open each production with its group row in the Description column: `[Party] [Date of Production]`, for example `{{Def}} {{YY.MM.DD}} Production` or `{{Plf}} {{YY.MM.DD}} Supp Production`. Rows for that production follow in Bates order.
  - `Description` names the document plainly; `Date (of document)` is the document's own date, not the production date.
  - `Type` uses the template's words: Contract, Email, Photo, Medical, Billing, Video, Manual (add another plain word only when none fits).
  - `Hot (Y/N) Reason`: `Y - <why, in one line>` or `N`.
  - `Redaction Log`: what was redacted and why, for the firm's own productions.
  - `Admissible (Y/N/Analysis)`: `Y`, `N`, or the predicate or problem in a few words (see "Admissibility notes" below).
  - `18.001Filed (Y/N)`: `Y` once the CPRC 18.001 affidavit for that billing or record was served and its notice filed.

### 3. Chronology

- **What**: the case story by date: the incident, the report, first treatment and key medical events (detail stays in the Med Chron), notice and preservation letters, claim correspondence, the demand, suit, service, answer, key discovery, depositions, mediation, settings.
- **From**: every document with a date; the firm's file names already lead with the date.
- **When**: at break; after each production or records set (the DWQ SOP sends subpoenaed records to the Chronology, the Discovery index and the Med Chron); after each deposition.
- **Columns**: `Photo | Date | Event | Document | Notes | Reference Cross-Reference (CF)`.
- **Conventions**: one event per row, in date order; add the time when the source has it, so same-day events sort (Med Chron SOP). `Event` is a short statement of what happened, in the case's own words. `Document` is the file name or Bates range and page. `Notes` says why it matters. CF points to the sheet or workbook holding the detail, for example `CF Med Chron: {{date of service}}` or `CF Witness Index: {{witness}}`.

### 4. Glossary

- **What**: the terms a reader of this file must know: medical terms and abbreviations from the records, vehicle, product or industry terms, roles and agency names.
- **From**: the records, reports, depositions and expert reports where the term appears.
- **When**: whenever a new term appears; before depositions and expert work.
- **Columns**: `Photo | Term | Defintion | Document Refernce (Bates) | Notes | Link`.
- **Conventions**: a plain-words definition, with the document where the term is used. `Link` holds a source for the definition when one is used. The Glossary explains terms; Language of Case (below) fixes the words the firm will use for the jury.

### 5. Rules/Principles/Themes (tab 14)

- **What**: the case's rule statements, the principles behind them and the themes.
- **Columns**: `Statement | Rules, Principle, Theme | Source (Annotation) | Type (Case Type) | Rule, Principle or Theme (Area) | Notes`.
- **The template's method**: build each rule statement in four steps: 1. Rule (the general rule), 2. Principle (its purpose), 3. Harm (the worst that happens when it is broken), 4. Public (how it protects everyone), plus the basic facts no one can dispute. A rule prescribes conduct, is easy to understand, cannot credibly be disputed, was violated by the defendant, and matters. Write it in active voice with a named actor and words like should, must, has to, can't, is responsible for. Put rules on screen; principles less often. Sources of rules: statutes and regulations, case law, contracts, court rulings in the case, jury instructions, expert and lay testimony, policy and training manuals, quality procedures, admissions in pleadings, professional literature, industry guides and mission statements, ethical codes, and common sense. Annotate every rule and principle with its source.
- **When**: before depositions of the defendant and its people, before mediation, before trial. A themes skill, where the pack has one, does the drafting; this sheet records the result.

### 6. Concepts

- **What**: what the jury must understand, in three kinds: scientific, medical, and human harms and damages.
- **Columns**: `Concept | What the Jury Needs to Understand | Who to Teach | How to Teach | Admissibility Issue Case Cite | Notes`.
- **Conventions**: `Who to Teach` is the witness who will teach it; `How to Teach` the method (demonstrative, model, analogy). Any case cite goes in as `[UNVERIFIED]` until checked.

### 7. Defense Arguments

- **What**: each argument the defense makes or will make.
- **Columns**: `Photo | Argument [General Area i.e., Liabilty, Damages, Causation - Argument] | Document Refernce (Bates) | Notes | Link`.
- **Conventions**: start the Argument cell with its area, then a dash: `Liability - {{argument}}`, `Causation - {{argument}}`, `Damages - {{argument}}`. Cite where the defense makes it (answer, responses, letters, deposition page:line). Notes holds the firm's answer and its evidence.

### 8. Investigation

- **What**: the initial investigation tasks, each with `Requested` and `Completed` dates.
- **The template's tasks, in order**: attend the sign-up meeting; give the client a contact for more witnesses and facts; attend update meetings; flag possible employment conflicts; flag similar cases handled in the office; meet the attorney on liability, damages and whether to go forward; certified crash report; investigating agency records and 911 recordings or transcripts (Texas Public Information Act requests); other agency reports (OSHA, FAA, NTSB, FMCSA, motor-carrier and local police); certified driving records on everyone involved (TxDPS); vehicle history and VIN records; news articles, photos, video and raw footage; verify the defendant's service address; comprehensive background search of the defendant; criminal history on everyone involved; one more named background check on the defendant; the corporate web site (download it by its site map); the business's Secretary of State filings (download them all); the company's safety record (federal motor-carrier snapshot, OSHA, NTSB); locate and interview witnesses; contact the officer; locate and photograph the vehicles; store the vehicle or product; satellite view of the scene; photograph and measure the scene; ask nearby businesses for security footage; photograph the client; evaluate a products case; order recall reports and vehicle history reports; recommend experts; evaluate an accident reconstructionist; attend expert meetings.
- **When**: at sign-up and through the first weeks; mark each task the day it is requested and the day it is done. Write `N/A` with a reason for a task that does not apply.

### 9. Case Checklist

- **What**: the matter's task list from sign-up to trial, with `Status | Date | Initials | Notes`.
- **Sections**: Pre-Litigation (power of attorney; authorizations: HIPAA for the firm and for the defendant, consent to investigate, employment, tax and Social Security; open the case; complete the organization documents, "Break Case": indexes spreadsheet and the Medical Provider List; welcome letter with questionnaire and authorizations; thank-you letter and fee arrangement to a referring attorney; preservation letters; notice letters to possible defendants and to insurance; secure evidence; whether a TRO is needed; police report; witness statements; order medical and billing records; autopsy; identify eyewitnesses and experts; demand letter once reports and records are in). Litigation and Discovery (limitations date and file-by date; service; return of service filed; when the answer comes in, enter opposing counsel on the docket sheet, fax sheet, court letter and style; calendar dates in the master spreadsheet and Outlook; required disclosures, ours and the defendant's; written discovery to each defendant; request defendant depositions first; scheduling order and trial date calendared; plaintiff's expert designation deadline; records every 30 days while the client treats; witnesses to depose; the 18.001 affidavit deadlines and the motion to strike counter-affidavits). Trial Preparation (trial date; all records ordered and received; supplement discovery responses, witness list and expert designation, including the defendant's witnesses; review pleadings for amendment; the trial preparation order and pretrial documents due date: party and attorney list and scheduling statement, motion in limine, exhibit list, witness list, formal jury charge; trial notebooks and exhibits). Additional Notes from EF.
- **Deadline rows** (limitations, 18.001 affidavits and counter-affidavits, expert designation, pretrial documents) are computed by `ef-deadlines-dco`; this skill copies the computed date into the `Date` column and the rule into `Notes`.

### 10. Motion in Limine

- **Columns**: `Number | Limine | Source & Basis | Agreed | Granted | Denied | Modified`. Numbers 1 to 23 are pre-filled.
- **Conventions**: one limine per number; `Source & Basis` names the rule or case (`[UNVERIFIED]` until checked) and the fact that makes it necessary; mark the ruling in Agreed, Granted, Denied or Modified after the pretrial hearing. The Pretrial Outline's P's and D's Motion in Limine sheets hold the drafts; this sheet records the outcome.

### 11. Evidence Index

- **What**: the evidence the firm intends to use, a curated subset of all productions.
- **Columns**: `Photo | Description/Document | Date | Type [...] | Bates Beginning | Bates End | Notes/Analysis | Hot (/YN) Reason | Admissible (Y/N) (Analysis)`.
- **When**: from the expert stage through trial; it feeds the exhibit list.

### 12. Theory & Law, Jury Charge, Anchors

- **Columns** (the same five in all three): `Legal Issues & Elements & Fact Issues` (Jury Charge: `Charge & Special Instruction`) `| Note (CF) | Evidence | Evidence in Case | Case Law`.
- **Theory & Law**: each claim's elements, the fact issues under each, the evidence for each element and where it is in the case.
- **Jury Charge**: each question and instruction the firm wants, with its pattern-charge source (`[UNVERIFIED]` until checked) and the evidence that supports submitting it.
- **Anchors**: chances to put large numbers before the jury that the non-economic damages ask can be tied to; each with its evidence.

### 13. Voir Dire

- **Columns**: `Issue, Fact, Theme | Questions to Ask | Who to Teach | How to Teach | Admissibility Issue Case Cite | Notes`. For each critical fact, issue or principle: a strategy (theme, visual, question, scaled question) and its place in the sequence. The Trial Outline's Voir Dire sheet holds the script.

### 14. The sheets the firm has left empty

Fill only on the attorney's request, with these conventions:

- **Pleadings Index** `Party | Pleading | Date | Notes`: each pleading by filing party, from the file-stamped copy (the only copy kept in the main Pleadings folder).
- **Discovery Index** `Party | Discovery | Date | Notes`: each discovery instrument served, by serving party, with its date of service.
- **Deposition Index** `Party Noticing | Deponent | Date | Affiliation | Notes`: each deposition, by noticing party; update the Witness Index `Deposed` flag at the same time.
- **Subpoena Index** `Party | Subpoena | Date | Waiver | Received by OC | Produced by OC | Notes`: each subpoena or DWQ by any party; `Waiver` records the vendor's waiver notice and the firm's answer (the firm almost never waives the notice period); `Received by OC` and `Produced by OC` track whether opposing counsel got the records and produced them to the firm.
- **Wriiten Discovery Review** (heading "Discovery Analaysis: Strike and Compel"): open each response with `[Party] [Written Response] [Date of Response]`, then one row per request number with the request, the objections, the response or production, whether to move to compel or strike the objection, the analysis, and Hot.
- **Client Evidence Index (Non-Medical)** `Description/Document | Date | Bates Beginning | Bates End | Date Produced | Notes/Analysis | Hot (Y/N) Reason`: the client's own non-medical documents and when each was produced.
- **Credibility Issues** `Term | Defintion | Document Refernce (Bates) | Notes | Link`: each issue that attacks the client's or a witness's credibility (gaps, inconsistencies, prior and later injuries, prior statements), what it is, where it appears, and the answer.
- **Language of Case** `Term | Defintion | Document Refernce (Bates) | Notes | Link`: the one word the firm will use for each thing, every time ("the crash", not three names for it).

## Flags and columns that recur

- **Photo**: an image in the cell, not text. Suggest images; never paste an image from another matter.
- **Bates**: `Bates Beginning` and `Bates End` hold the exact labels as stamped. Every outgoing production is Bates-labelled (General SOP). A document without Bates goes in with its file name and page, and an Open item.
- **Hot (Y/N) Reason**: `Y - <reason>` or `N`; the attorney confirms.
- **CF**: "compare / cross-reference". Point to the sheet, workbook or document that holds the detail; never restate the detail.
- **Notes/Analysis**: why the row matters to liability, causation, damages or credibility, in one or two sentences.
- **Dates**: sortable dates; the document's own date, never the date it was received unless the column asks for that (`Date Rx'd`, `Date produced to Def.`).

## Admissibility notes (for the Admissible columns)

A short note, for the attorney to confirm, naming the route in or the problem:

- business records with a custodian's affidavit served at least 14 days before trial (TRE 803(6), 902(10));
- billing proved by a CPRC 18.001 affidavit served on time (reasonableness and necessity, not causation);
- produced by the party it will be used against: self-authenticating against that party unless it objects within ten days of actual notice (TRCP 193.7);
- an opposing party's own statement, offered against that party (TRE 801(e)(2));
- problems: hearsay within the record, no sponsor, late disclosure (TRCP 193.6), a privilege or redaction issue.

## When the workbook is updated

| Event | Sheets |
|---|---|
| Sign-up or referring attorney's file broken | Investigation, Case Checklist (Pre-Litigation), Witness Index, Chronology, Glossary |
| Production received or served | Production Index (group row and documents), Witness Index, Chronology, Glossary, Evidence Index if it is trial evidence |
| Records from a DWQ or subpoena | Production Index, Chronology, and the Med Chron (DWQ SOP) |
| Answer received | Case Checklist (opposing counsel on docket sheet, fax sheet, court letter, style); deadlines to `ef-deadlines-dco` |
| Deposition taken | Witness Index (`Deposed`, Potential Admissions), Chronology, Defense Arguments |
| Expert designation (either side) | Witness Index, Concepts, Defense Arguments |
| Before mediation or trial | Rules/Principles/Themes; Concepts; Defense Arguments; Motion in Limine; Evidence Index; and, if the attorney asks, Theory & Law, Jury Charge, Anchors, Voir Dire |
