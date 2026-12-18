# Playbook: written discovery to defendants

The firm's positions, written as rules. Counts come from the firm's own Word drafts of discovery sent to defendants (file names with interrogatories, production or admissions, excluding responses, objections and amended sets): 643 drafts across 80 matters. Section sizes were measured on 132 interrogatory sections (62 matters), 146 production sections (63 matters) and 118 admission sections (60 matters). Authorities are in `authorities.md`.

## 1. When the firm sends discovery

- **Order of work (Case Checklist, Litigation and Discovery):** Complete Required Disclosures → Review Defendant's Required Disclosures → Send Interrogatories, Request for Production, and Request for Admission to Defendant(s) → Request Defendant Depositions (Request Depositions 1st).
- **Not before the defendant's initial disclosures are due.** In a suit filed on or after Jan. 1, 2021, a party cannot serve discovery on another party until that party's initial disclosures are due, unless agreed or ordered (TRCP 192.2(a)(1)). Disclosures are due 30 days after the filing of the first answer or general appearance, or 30 days after a later party is served or joined (194.2(a)). The firm sends the set as soon as that date passes.
- **Old cases.** A suit filed before Jan. 1, 2021 keeps the old rules, including requests for disclosure (Misc. Dkt. 20-9153). Check the filing date before using this skill's disclosure assumptions.
- **Last day to serve.** Requests must be served at least 30 days before the discovery period ends (196.1(a), 197.1, 198.1). Level 2 period: from the date initial disclosures are due to the earlier of 30 days before trial or nine months after initial disclosures are due (190.3(b)(1)(A)); Level 3: the court's order.
- **Supplement our own discovery** on the Disc'y SOP cycle (separate from this skill): identify new material (medical, billing and radiology records; records with affidavits; studies; articles; plaintiff's photos and video; witnesses; expert materials), stage it in "Attn Review" or "NTP", draft the supplemental document (Supplemental DEW; Supplemental Disclosure); once the attorney approves it, a person serves it by email and saves proof of service to the discovery proof-of-service folder.

## 2. Form of the set

- **One combined document per defendant.** TRCP 192.2(b) allows combining; the firm titles it "Plaintiff's First Set of Interrogatories, Requests for Production, and Requests for Admission to Defendant ___". Later sets: Second, Third.
- **Order inside the set** (as the firm's sets run): caption → title → preamble (respond separately, fully, in writing and under oath; produce within 30 days of service at the firm's office) → signature → certificate of service → Instructions (1-15, with ESI protocol a-o) → Rule 193.7 notice → Definitions, ending with the "please call instead of objecting" item → Interrogatories → Requests for Production in lettered sections → Requests for Admission → verification page.
- **Signature** by an attorney of record (TRCP 191.3); certificate of service on all counsel of record (191.5); served "Via E-Service" or "Via E-mail" (21a). Discovery requests are not filed (191.4).
- **File name:** `YY.MM.DD Plf's 1st ROG, RFP, and RFA to <Def short name>` (`Plfs'` for two or more plaintiffs), with `MTD-` in front while it is Claude's draft. Save to the Discovery folder; proof of service to its proof-of-service folder.

## 3. Limits and size

| Level | Interrogatories | Requests for production | Requests for admission | Source |
|---|---|---|---|---|
| 1 (expedited, TRCP 169) | 15 | 15 | 15 | 190.2(b)(3)-(5) |
| 2 (default) | 25 | no number limit | no number limit | 190.3(b)(3) |
| 3 (court order) | as ordered, otherwise Level 2 | as ordered | as ordered | 190.4(b) |

- Interrogatories that only ask a party to identify or authenticate specific documents do not count; each discrete subpart counts as one (190.2(b)(3), 190.3(b)(3)). The count runs across all sets served on that party.
- **The firm's sets:** interrogatories median 21 (middle half 20 to 22; only 4 of 132 sections ran past 25); requests for production median 170 (recent sets about 200; middle half 96 to 215); requests for admission median 60 (middle half 42 to 75).
- **Subparts risk.** The firm's interrogatories often carry lettered subparts (a-f). Keep subparts that are logically part of one question (details of one accident, one citation); move a subpart that asks a separate question into its own interrogatory and count it. State the final count in the Open items.
- Pleading Level 3 does not lift the limit until the court signs the order; serve within Level 2 limits until then.

## 4. Instructions, ESI and definitions (firm blocks)

The full text, in the firm's structure and our words, is in `instructions-definitions.md`. Positions:

- **Call, don't object.** The instruction asking defense counsel to call rather than object to "vague" or "overbroad" is in sets from 59 matters; keep it.
- **Supplementation demand** under TRCP 193.5; **partial objections** must still answer the rest (193.2(b)); **inability to answer** must be explained; **admissions** must admit, deny or explain, and lack of information needs a reasonable inquiry (198.2(b)); **deemed admissions** if not timely answered (198.2(c)).
- **Possession, custody or control** means physical possession, or a right to possession equal or superior to that of the person who has it (192.7(b)). Define it that way; documents held by the defendant's attorneys, agents, insurers, investigators, parents or affiliates are reached only where the defendant has that right.
- **Identify production by Bates range for each request**, keep hard copies in original form, list lost or destroyed documents, log privileges.
- **ESI in native form**, with near-native fallback, a native-format table, de-duplication by hash, Bates naming protocol, confidentiality legend, load files with metadata fields, redaction protocol, PHI redaction accepted with rights reserved, and a preservation notice. TRCP 196.4 requires the request to specify the form; this block does that (In re Weekley Homes).
- **Ten-year default period** for documents, unless a request states another window.
- **Confidentiality:** the firm offers to agree to a protective order rather than fight over confidential material; ask counsel to raise it before the response date.
- **Rule 193.7 notice** in every set: produced documents will be used and are authentic unless objected to within the rule's time.

## 5. What the firm asks, by defendant type

The request bank (`request-bank.md`) holds each module. Positions:

- **Driver (every motor-vehicle case):** identity and history, how the crash happened, causes, avoidance, scene conversations, employer and course and scope, trip, medication and alcohol in 24 hours, vision and impairments, 10-year driving and citation history, license history, lawsuits and convictions in 10 years, phone and devices in the vehicle, training, the investigation, contentions (other causes, pre-existing injuries, unreasonable treatment), consulting experts, Rule 609(f) conviction notice.
- **Commercial driver:** add hours driven in 48 hours, 14-day activity timeline, hours of service, logs, the employer's accident-avoidance policies, and the driver-file documents.
- **Employer or motor carrier:** correct name, ownership and lease of tractor and trailer, permission, the driving-record check before entrustment, trip origin and route, course and scope, the driver's employment history (the application lists all employers for 3 years and, for a part 383 CMV driver, the CMV-driving employers for the 7 years before that: 49 C.F.R. § 391.21(b)(10)-(11)), moving violations in 60 months, the load and its shipper, broker and consignee, the hiring process, hours-of-service compliance for eight days, DOT audits, the safety and dispatch people, who received the report, medical fitness steps, the investigation, prior accidents and discipline. Production runs in lettered sections A to N (Insurance Coverage through Other Document Requests).
- **Premises owner or occupier:** the firm has no recurring premises set (premises requests do not recur across the firm's sets). The bank's premises module applies the firm's structure to the premises elements; the attorney reviews it before first use.
- **Rideshare driver:** add the transportation-network-company definitions and the logged-in, on-the-clock and on-trip questions (firm sets from 14 matters).

## 6. Requests for admission: what they are for

- The firm's standard opening admissions (sets from 48 to 58 matters): properly named; venue proper; convenient forum; personal and subject-matter jurisdiction; no basis for affirmative defenses of lack of jurisdiction, comparative or contributory negligence, sudden emergency, failure to state a claim; investigating officer qualified, methods adequate, findings and causal factors accurate and undisputed, no effort to dispute them with the police; investigation and root cause analysis performed or outsourced; statements given; insurance covering the claim; surveillance conducted; statements taken from the plaintiff.
- **Equipment admissions** (telematics, GPS, dash camera, driver-facing camera, collision avoidance technology) lock in what exists before the preservation fight.
- **Merits admissions** ("your conduct was negligent, negligent per se, reckless, grossly negligent and a proximate cause") are in the firm's sets. Serving them is allowed (198.1 covers application of law to fact), but a merits-preclusive deemed admission will be set aside absent flagrant bad faith or callous disregard (Marino v. King [UNVERIFIED]). Keep them only if the attorney wants them, and never treat a deemed merits admission as proof.
- If a response is late, record the deemed admission in the review sheet (198.2(c)) and tell the attorney the same day; the defense will move to withdraw (198.3).

## 7. Known errors in the firm's bank: fix every time

| In the bank | Write instead | Why |
|---|---|---|
| "record of violations ... as required under 49 C.F.R. § 391.27(d)" | the annual driving-record inquiry and review, and the reviewer's note, under 49 C.F.R. § 391.25 | § 391.27 is now [Reserved] in the eCFR; the annual review lives in § 391.25. |
| "Vehicle (Tractor, Tailer, Equipment)" | "Trailer" | typo in section headings (sets from 10 to 15 matters) |
| "fontal radar technology" | "frontal" | typo in the collision-avoidance definition (51 matters) |
| "casual factor" | "causal factor" | typo in an admission (15 matters) |
| "the incident mad the basis" | "made" | typo in an admission (42 matters) |
| "diver call-in records" | "driver" | typo in a request (15 matters) |
| "governmental repots" | "reports" | typo in a request (20 matters) |
| "describe the extend it has been corrected" | "extent" | typo in an interrogatory (29 matters) |
| "sate how such policies were enforced" | "state" | typo in an interrogatory (25 matters) |
| Testifying-expert production requests (CV, prior testimony list, publications, file) | delete, or limit to consulting experts reviewed by a testifying expert | TRCP 195.1 limits testifying-expert discovery to disclosures, reports and depositions. |
| Social security number in the identity interrogatory | keep only if needed; never file the answer unredacted | TRCP 21c sensitive data. |

## 8. Objections the defense will make, and how the set heads them off

- **Overbroad in time or scope** (In re CSX Corp. [UNVERIFIED]): use the bank's windows (24 hours, 72 hours, 14 days, 30 days, 6 months, 3 years, 5 years, 10 years) tied to the record type, not "all documents ever".
- **ESI not reasonably available** (196.4; In re Weekley Homes): name the form; ask for the telematics dashboard access as an alternative; offer to confer.
- **Work product and anticipation of litigation** (192.5) for investigation files and root-cause analyses: ask the interrogatory about the investigation anyway (facts are discoverable); when material is withheld, draft a written request to identify it, answered in 15 days (193.3(b)); a person serves it only after the attorney approves it.
- **Nonparty medical records**: requesting a defendant's or nonparty's medical records requires serving the nonparty (196.1(c)); do not ask the carrier for its driver's medical records without that step or a release.

## 9. Tracking and review

- **Discovery Index** (main case workbook): one row per set served and per response received: `Party | Discovery | Date | Notes`.
- **Calendar** with the DCO calculator naming: Written Disc "Served" date → Deadline 30 days later (196.2, 197.2, 198.2), reminders at 14 and 7 days; add 3 days for mail service (21a(c)); weekends and holidays per TRCP 4. Entry names: `<Client> - [Deadline] Written Disc Rsp (<Def>)`.
- **Written Discovery Review** sheet, titled "Discovery Analysis: Strike and Compel": one block per party and response, headed `[Party] [Written Response] [Date of Response]`, then one row per request: `Number | Request | Objections | Response/Production | Compel/Strike Objection | Notes/Analysis | Hot (Y/N) Reason`. Request, Objections and Response/Production hold the served text word for word; summaries go in Notes/Analysis, so a motion to compel can use the rows as they are.
- **What goes in Compel/Strike Objection:** "Strike" for boilerplate objections without a specific basis or a stated extent of refusal (193.2(a)); "Compel" for evasive or incomplete answers (193.1), missing production, no Bates identification, withheld material without the 193.3 statement; "Deemed" for late admission responses (198.2(c)); "193.3(b) request" for privilege withholding. The attorney decides what goes to a conference and a motion (hearing under 193.4; motion under 215.1).
- **Hot (Y/N) Reason:** Y when an answer or document matters to liability, damages, a defense or a witness (an admission of course and scope, a prior accident, a log violation, a missing video). Copy hot items to the case's Production Index or Defense Arguments sheet as fits.
- **Get to zero.** Every request on the sheet ends with an answer, a production, a conference result or a motion; nothing is left open.
