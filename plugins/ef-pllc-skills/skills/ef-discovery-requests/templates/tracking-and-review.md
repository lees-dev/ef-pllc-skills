DRAFT - FOR ATTORNEY REVIEW - ef-discovery-requests v0.3.0
Discovery tracking and review: {{CLIENT}} | prepared {{YY.MM.DD}}
File name: `MTD-YY.MM.DD Memo; Discovery Tracking and Review - {{DEF}}`. The index and review rows go in the main workbook's `MTD-` copy.

## 1. On service

Save the served set to the Discovery folder as `{{YY.MM.DD}} Plf's 1st ROG, RFP, and RFA to {{DEF}}`, and the email or e-service confirmation to the discovery proof-of-service folder (Disc'y SOP).

**Discovery Index row** (sheet "Discovery Index" of the main workbook's `MTD-` copy, `MTD-0 - <Last>, <First>`):

| Party | Discovery | Date | Notes |
|---|---|---|---|
| {{Plf to Def short name}} | {{Plf's 1st ROG ({{n}}), RFP ({{n}}), RFA ({{n}})}} | {{YY.MM.DD served}} | {{e-service/email; responses due YY.MM.DD; authorizations attached}} |

**Calendar** (DCO calculator naming; dates recomputed by staff from the trigger):

| Entry | Date | Rule and trigger |
|---|---|---|
| {{CLIENT}} - [Deadline] Written Disc Rsp ({{DEF}}) | {{service + 30 days}} | TRCP 196.2, 197.2, 198.2; +3 days if served by mail (21a(c)); weekend or holiday rolls forward (TRCP 4) |
| {{CLIENT}} - [Reminder; 14 Days] Written Disc Rsp ({{DEF}}) | {{date}} | DCO calculator reminder |
| {{CLIENT}} - [Reminder; 7 Days] Written Disc Rsp ({{DEF}}) | {{date}} | DCO calculator reminder |

**Case Checklist**: tick "Send Interrogatories, Request for Production, and Request for Admission to Defendant(s)" with date and initials; next row "Request Defendant Depositions (Request Depositions 1st)".

## 2. On receipt of responses

Add a Discovery Index row: `{{Def}} | {{Def's Rsp to Plf's 1st ROG, RFP, RFA; production Bates range}} | {{YY.MM.DD}} | {{timely / late; verification signed or not; withholding statement yes/no}}`.

If admission responses were late, write "DEEMED (TRCP 198.2(c))" in Notes and tell the attorney the same day.

**Written Discovery Review** (sheet title "Discovery Analysis: Strike and Compel"). One block per party and response:

**{{Party}} | {{Written Response title}} | {{Date of Response}}**

| Number | Request | Objections | Response/Production | Compel/Strike Objection | Notes/Analysis | Hot (Y/N) Reason |
|---|---|---|---|---|---|---|
| ROG 1 | {{request as served}} | {{objections as served, or "None"}} | {{answer as served; Bates range of anything produced; "none"}} | {{Strike: no specific basis or extent stated (193.2(a)) / Compel: incomplete or evasive (193.1) / 193.3(b) request / Deemed (198.2(c)) / None}} | {{what it means for the case; follow-up; conference date}} | {{Y - reason / N}} |
| RFP 1 | | | | | | |
| RFA 1 | | | | | | |

Rules for the sheet:
- One row per request, numbered as served (ROG, RFP, RFA). Request, Objections and Response/Production hold the served text word for word, never paraphrased; summaries and analysis go in Notes/Analysis. ef-motion-to-compel fills the same sheet the same way.
- Every fact in Response/Production cites its source: response page or Bates number.
- "Hot" is Y only with a reason (an admission of course and scope, a prior accident, a log violation, video that existed and is gone).
- When material was withheld, draft the written request to identify it (answer due in 15 days, 193.3(b)) for the attorney. A person serves it only after the attorney approves it; then calendar the answer date.
- Copy hot items to the Production Index (`Photo | Description | Date (of document) | Type | Bates Beginning | Bates End | Notes/Analysis | Hot (Y/N) Reason | Redaction Log | Admissible (Y/N/Analysis) | 18.001Filed (Y/N)`) or the Defense Arguments sheet as fits.

## 3. Get to zero

Each row ends in one of: answered and complete; produced and indexed; resolved at conference (date); motion to compel filed (date); withdrawn. List open rows for the attorney.

## Open items for attorney review

- Rows marked Strike or Compel, for the conference letter and any motion (hearing under TRCP 193.4; motion under 215.1)
- Deemed admissions and whether to rely on them (a merits-preclusive deemed admission cannot stand absent flagrant bad faith or callous disregard for the rules: Marino v. King [UNVERIFIED])
- Withheld material and the 193.3(b) request date
- Missing verification on interrogatory answers (197.2(d))
- Dates to calendar: conference, 193.3(b) response (15 days), supplementation follow-ups, end of discovery period
