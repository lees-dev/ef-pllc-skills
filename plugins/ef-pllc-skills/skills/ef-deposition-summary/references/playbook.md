# Deposition summary playbook (EF PLLC)

The firm's rules for turning a transcript into work product. Built from the Depos SOP, the main case workbook ("0 - Client, Name": Witness Index, Credibility Issues, Deposition Index), the Pretrial Outline (sheets 1 and 9), the Trial Outline's witness sheets (structure only), the firm's own summary drafts (13 across 11 matters) and its designation drafts (113 across 11 matters). No client content is reproduced here.

## 1. Why the firm summarises

- The firm's principles: capture and dominate information, limit what can hurt us, "get to zero". A deposition is not done when the reporter leaves; it is done when its testimony sits, cited, in the summary, the Witness Index and (for trial) the designation sheets.
- The summary serves four later uses: the attorney's evaluation and demand, expert files (experts must have "perfect information"), impeachment (Trial Outline witness sheets have an `Impeachment Reference` column) and deposition designations at trial. Write every line so it can be lifted into one of those by its cite.
- The firm reviews transcripts in its transcript software and annotates the PDF (highlight, underline). The summary does not replace annotation; it indexes it.

## 2. Completeness and reading

- Read the whole transcript before writing. A summary written while reading misplaces topics and misses later corrections ("let me correct what I said earlier").
- Check page continuity from the cover to the reporter's certificate. Note every volume, the read-and-sign status, and the errata sheet if returned (TRCP 203.1(b), 203.2(b)-(c)). Missing pages, volumes or certificate: stop and report.
- Record from the certificate the time used by each party (TRCP 203.2(e)); it matters for the six-hour limit per side per witness (TRCP 199.5(c)) and for the Level 2 fifty-hour budget for opposing parties, their experts and people they control (TRCP 190.3(b)(2)).
- When a vendor or AI summary came with the transcript, treat it as an unverified aid. Every cite and quotation taken from it is re-checked against the transcript or left out.

## 3. Citation form

- In the summary: `45:12-46:3` (page:line-page:line). A single line is `45:12`. Multiple places: `45:12-18; 61:4-9`.
- In designation work (Pretrial Outline and filed designations), the firm writes start and end as `Page:Line - Page:Line`, and its filed tables pad pages to three digits (`005:11 - 005:13`). Use the padded form only on designation rows.
- Cite the original transcript pagination, never a condensed (four-page-per-sheet) or vendor page number. When only a condensed copy is supplied, say so in Open items.
- Exhibits are cited by deposition exhibit number and, when produced, Bates range.

## 4. The firm's summary layout

The firm's own summaries follow one shape; keep it.

1. Header: draft label; cause number and caption; court; DOI (date of incident); "Summary of Deposition of <Deponent>"; date of deposition; mode (in person, remote, video); noticing party; examinations (who examined, in what order, page ranges, approximate time used).
2. Overview: three to six bullets of what the testimony covers and where (no opinion on how it went).
3. Topical sections by case element, in this order: Background; Liability; Causation; Damages; Credibility facts. Under Damages, one sub-heading per element pleaded in the live petition (for example past and future medical expenses, physical pain, mental anguish, physical impairment, disfigurement, lost wages and lost earning capacity, loss of household services, exemplary damages). Skip a heading the testimony does not touch and say "No testimony" rather than inventing one.
4. Notable Admissions.
5. Inconsistencies With Prior Statements.
6. Instructions Not to Answer.
7. Exhibit Index ("Exhibits - none" when none were marked).
8. `Pg : Line | Summary` table in transcript order.
9. Open items for attorney review.

The firm has said it would rather keep deposition summaries in Excel, with hyperlinks to the exhibits and to the page references. So the Pg : Line table has fixed columns (Pg : Line, Topic, Testimony, Exhibit, Link) and pastes straight into a new sheet or an `MTD-` copy, never into a firm workbook; fill Link with the path or anchor the matter file supports, or leave it blank.

### Section rules by deponent type

- **Party (ours or theirs)**: background, prior claims, prior injuries and treatment, the occurrence step by step, post-occurrence conduct and statements, treatment, work and daily life, damages elements.
- **Defendant driver or employee**: training, qualifications, hours and duties that day, phone and device use, the occurrence, statements at the scene, policies known, course and scope.
- **Corporate representative**: list the noticed topics first; under each, the testimony given on it and whether the witness was prepared on it (TRCP 199.2(b)(1) requires an organisation to produce someone on matters known or reasonably available to it). Note topics on which the witness could not answer; that is a fact, not a judgement.
- **Treating provider**: qualifications as stated, history taken, findings, diagnoses, treatment, causation testimony and the words used for probability, future care, billing knowledge, records reviewed. Keep the provider's own words for causation ("more likely than not", "reasonable medical probability").
- **Retained expert**: qualifications, assignment, materials reviewed, methodology, opinions, bases, assumptions given by counsel, fees, prior testimony. These feed a reliability challenge or its defence; see `ef-expert-designation`.

## 5. Neutrality (no credibility judgements)

- Report content, not belief. Banned: "evasive", "lied", "not credible", "reluctantly admitted", "conveniently forgot", "strong witness", "weak witness".
- Allowed facts: the witness said they did not recall (cite), changed an answer (both cites), asked for a question to be repeated (only when it matters, cite), was instructed not to answer (cite).
- The workbook's Credibility Issues sheet belongs to the attorney. The summary's "Credibility facts" section lists cited facts a jury may weigh (prior convictions mentioned, prior claims, prior or later accidents, discipline, financial interest, relationships to parties). The attorney decides what goes on the sheet.

## 6. Objections, colloquy and instructions

- Leave out objections (`Objection, form`, `leading`, `non-responsive`), speaking objections, scheduling, breaks and exhibit-handling talk. They matter only at designation time, where attorney objections inside a designated range are excluded from what is read or played.
- Keep every instruction not to answer, in its own list: the question (short paraphrase), the ground stated (privilege, court order or rule, abusive question, any answer necessarily misleading, to secure a ruling: TRCP 199.5(f)), the cite, and whether the question was answered later. Flag any instruction that gave no ground or a ground outside 199.5(f), including one given only because a question was confusing or "misleading" when an answer was possible (a form objection is the remedy then); a hearing can be requested at any reasonable time (TRCP 199.6).
- Note suspensions of the deposition (TRCP 199.5(g)) and on-the-record agreements between counsel (for example to leave the deposition open or to produce documents). An agreement is cited and listed in Open items; whether it binds is for the attorney (TRCP 11).

## 7. Notable Admissions

- An admission here is testimony that helps prove one of our elements or defeats a defense: course and scope, a policy or rule and its breach, what the witness saw, the mechanism of injury, absence of prior complaints, need for treatment, inability to work.
- From an opposing party or its agent or employee within the scope of the relationship, the testimony may be offered as an opposing party's statement (TRE 801(e)(2)); any deponent's testimony in the same proceeding is not hearsay in a civil case (TRE 801(e)(3), with "same proceeding" as defined in TRCP 203.6(b)). The label in the summary is descriptive; the attorney decides use.
- Each admission is one line: the point, in plain words, and its cite. Add the element it bears on in brackets, e.g. `[Liability: duty]`.
- The same entries feed the Witness Index "Potential Admissions" column in short form.

## 8. Inconsistencies With Prior Statements

- Compare only against prior statements supplied for this purpose and listed in the summary header. Never compare against memory, another matter, or a summary.
- Each entry: topic; deposition testimony with cite; prior statement with document name and page (or Bates); a neutral description of the difference ("states the light was green; the recorded statement states it was yellow").
- If no prior statements were supplied, the section reads: "No prior statements were supplied for comparison. Inconsistencies not assessed." List the statements that should be compared in Open items.
- Inconsistencies inside the deposition itself (an answer later changed) go here too, with both cites.
- Impeachment use needs a foundation (TRE 613(a)); a prior inconsistent statement given under penalty of perjury in a deposition or other proceeding may be substantive evidence in a civil case (TRE 801(e)(1)(A)). The attorney decides.

## 9. Exhibits

- Index every exhibit marked or discussed: deposition exhibit number, description in the firm's naming style, page first marked or discussed, offered by, Bates range if produced, supplied (Y/N).
- An exhibit referred to but not attached, or a document the witness says exists but was not produced (a log, a policy, a photo, a phone record), goes to Open items as possible follow-up discovery. Documents handed over at the deposition are annexed on request (TRCP 203.4).
- Exhibits marked at the deposition are named the firm's way: `Ex. <#> - <Description>`.

## 10. Our client's transcript

- When the transcript arrives with the read-and-sign letter, compute the errata window: 20 days from the date the transcript was provided to the witness or the witness's attorney, after which changes may be deemed waived (TRCP 203.1(b)). Calendar it (`ef-deadlines-dco`) and put it at the top of Open items.
- Flag (do not fix) testimony that conflicts with the records, the Med Chron, earlier discovery answers or the petition. Changes to testimony are the attorney's decision with the client; any change needs the written reasons the rule requires.
- Answers that disclose a new provider, witness, prior claim or document also trigger supplementation of our discovery responses (TRCP 193.5).

## 11. Workbook pieces

### Deposition Index (main workbook, sheet "Deposition Index")

Columns, in order: `Party Noticing | Deponent | Date | Affiliation | Notes`.

- Party Noticing: `Plf`, `Def (<short name>)` or `X-NOD` when cross-noticed.
- Date: date the deposition was taken (from the transcript, not the notice).
- Affiliation: the party or entity the deponent is tied to and role (e.g. `Def employee - driver`, `Treating - orthopedics`, `Plf retained - life care planner`).
- Notes: mode; volumes and pages; read-and-sign status and errata due date; the transcript's file name; the two or three most important points, each cited by page:line; follow-ups; and, last and labelled as a locator, not a source, the draft summary's current `MTD-` name. Never assume the summary has been approved or renamed.

### Witness Index (main workbook, sheet "Witness Index")

Columns: `Photo | Name | Affiliation | Role | References | Deposed | Disclosed? | Subpoena Range? (Tex -150 miles) (Fed - 100 miles) | Notes`; the Notes column carries the sub-heading `Potential Admissions`.

- Set `Deposed` to `Y - <date>`, and add to `References` the transcript (file name and page:line) and any exhibit the witness discussed (Bates, or exhibit number and page). The summary never goes in `References`: it is an `MTD-` draft, not a source.
- Under Potential Admissions, one short line per admission with its cite. Do not change `Disclosed?` or `Subpoena Range?` here; those come from disclosures and `ef-dwq-subpoenas`.
- Add any new person named in the testimony as a new row with `References` = the transcript and the page:line where they are named.

### Deposition designation candidates (Pretrial Outline, sheet 1 or 9)

Sheet title: `Plf's Deposition Designations - <Deponent>` (sheet 1) or `Def's Deposition Designations - <Deponent>` (sheet 9). Columns, in order: `Section | Page : Line | Cut | (blank) | Note | Objection | Counter-Cut | Cross Reference`.

- Section: the topical heading the cut proves (Liability, Causation, Damages element).
- Page : Line: start and end, padded (`045:12 - 046:03`).
- Cut: the testimony in brief; for video, the clip and its run time.
- Note: why it matters (element, theme); leave the blank fourth column blank.
- Objection: an objection made on the record inside the range (only form, leading and non-responsive must have been made at the deposition, TRCP 199.5(e)); attorney objections inside a designated range are excluded from what is played or read.
- Counter-Cut: the testimony the other side will likely add in fairness (TRE 106, 107); designate it ourselves when the cut would otherwise be unfair or confusing.
- Cross Reference: exhibit numbers, other witnesses, Med Chron rows.
- Candidates are a proposal. Filing designations, answering the other side's and de-designating are done in `ef-trial-outline`, on the dates in the court's pretrial or trial preparation order.

## 12. File handling

- Save as `MTD-YY.MM.DD Deposition Summary; <Deponent> (Depo <date>)` in the deposition's folder; a person removes `MTD-` when the attorney approves it. Per `ef-house-style`, the date is the summary's own; the deposition date goes in the detail. Keep the transcript, exhibits and summary together.
- Update the Deposition Index and Witness Index in the `MTD-` copy the same day ("clean station"), citing the transcript and exhibits; the summary appears only as the labelled locator in the Deposition Index Notes.
- If the summary is shared outside the firm (an expert, co-counsel), check `ef-confidentiality-privilege` first; the summary is work product.
