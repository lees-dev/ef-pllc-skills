DRAFT - FOR ATTORNEY REVIEW - ef-case-intake v0.2.0

PRIVILEGED AND CONFIDENTIAL - ATTORNEY WORK PRODUCT

# Intake and case evaluation: {{CLIENT_LAST}}, {{CLIENT_FIRST}}

File name: `MTD-YY.MM.DD Memo; Intake Evaluation - {{CLIENT_LAST}}`

<!-- Internal. One to two pages plus the tables. Every fact cites its source: "Q" = questionnaire answer (section), "CR p." = crash report page, or the document name. Unknown stays "unknown". Delete comments before review. -->

Prepared: {{DATE}}    By: {{NAME}}    Case type: {{AUTO | TRUCK | PREMISES | OTHER}}    Referred by: {{SOURCE}}

## Deadlines (top of every memo)

| Deadline | Date | Rule and trigger | Computation | Status |
|---|---|---|---|---|
| Limitations (DCO: DOA + 730) | {{DATE}} | CPRC § 16.003; accrual {{DOA}} | DOA + 730 days | calendared / to calendar |
| Limitations (two-year anniversary) | {{DATE}} | same | anniversary | note only |
| **Date to calendar (earlier of the two)** | **{{DATE}}** | | reminders at 180 and 90 days | |
| Governmental notice (if any) | {{DATE}} | CPRC § 101.101; charter {{PROVISION or none}} | six months / charter period | |
| Health care notice (if any) | stop: attorney | CPRC § 74.051 | | |
| Disability or other tolling noted (not relied on) | {{NONE / DETAIL}} | §§ 16.001, 16.063 | | |

## 1. Client and incident

- Client: {{NAME}}, age {{AGE}} {{(minor: parents {{NAMES}})}}; contact {{PREFERRED}}; language {{ENGLISH | SPANISH}}. [Q1]
- Incident: {{DATE, TIME, PLACE}}; {{ONE-PARAGRAPH ACCOUNT IN PLAIN WORDS}} [Q3; CR p. ]
- Investigating agency and report number: {{ }} [Q3]
- Client's vehicle and condition: {{ }} [Q4]
- Working at the time: {{YES / NO}} [Q5]

## 2. Conflict check

| Name searched | Role | Result | Action |
|---|---|---|---|
| {{CLIENT}} | client | | |
| {{ADVERSE_DRIVER}} | adverse | | |
| {{OWNER / EMPLOYER / CARRIER}} | adverse | | |
| {{PASSENGER / FAMILY}} | possible co-client | | waiver needed? |

Similar case handled by the firm (report only, no details from it): {{YES / NO / UNKNOWN}}.

## 3. Insurance tower

| Side | Layer | Carrier | Named insured | Limits | Source | Next step |
|---|---|---|---|---|---|---|
| Client | Auto: PIP | | | | dec page / Q6 | notice-own-carrier |
| Client | Auto: UM/UIM | | | | | |
| Client | Health / Medicare / Medicaid | | | | Q10 | lien work |
| Defendant | Driver's auto | | | unknown | | LOR, dec page request |
| Defendant | Owner / employer / motor carrier | | | | | |
| Defendant | Excess / umbrella | | | | | |

Insurance and Contractual Issues to answer: Named Insured; Additional insured status; Scheduled driver; Scheduled Vehicles; Schedule of other insurance (the tower); Endorsements; Reservations of Rights Letters; Circular Indemnity; Tendering of Defense.

## 4. Evaluation

**Liability.** {{WHO BROKE WHICH RULE, AND THE PROOF}} [cites]. Possible defendants: {{LIST WITH BASIS}}. Client's possible share of responsibility: {{NONE APPARENT / DETAIL}} (a claimant over 50 percent responsible recovers nothing). Evidence still needed: {{ }}.

**Damages.** Injuries: {{ }} [Q9; records]. Treatment so far: {{ }}; planned: {{ }}. Gaps in treatment: {{ }}. Prior injuries or claims to the same body part: {{ }} [Q12]. Medical expenses to date (paid or incurred, as known): {{ }} [source]. Lost earnings: {{ }} [Q12]. Human harms: {{ }}.

**Coverage.** {{SUMMARY OF THE TOWER; WHAT IS KNOWN AND UNKNOWN}}

**Risks.** {{DEADLINES; CREDIBILITY (PRIOR CLAIMS, CONVICTIONS); LOW PROPERTY DAMAGE OR DELAYED CARE; BANKRUPTCY; LIENS (HOSPITAL, MEDICARE, MEDICAID, CHILD SUPPORT); VENUE; REFERRING FILE; OTHER}}

**Recommendation for the attorney.** {{TAKE | DECLINE | TAKE AFTER: STEP}}, because {{ONE OR TWO SENTENCES}}.

## 5. If the attorney says yes: opening tasks

| Task (Case Checklist / Investigation) | Who | Requested | Completed |
|---|---|---|---|
| Letter agreement and power of attorney signed | | | |
| Authorizations signed (HIPAA EF, Consent to Investigate, HIPAA Defendant, Employment, Tax, Social Security) | | | |
| Conflict waiver signed (if joint clients) | | | |
| Consent to associate signed (if referred) | | | |
| Open case; break the case (indexes, spreadsheet, MPL) | | | |
| Welcome letter with questionnaire and authorizations | | | |
| Thank-you letter and fee arrangement to referring attorney | | | |
| Preservation, notice and LOR letters (ef-letter-of-representation) | | | |
| Certified crash report; agency records and 911 (PIA) | | | |
| Vehicles photographed and secured; video requests | | | |
| Witnesses located and contacted | | | |
| Medical and billing records ordered | | | |
| SOL and notice deadlines calendared (ef-deadlines-dco) | | | |

---

## Open items for attorney review

- [ ] Go / no-go decision
- [ ] Conflicts to clear or waive: {{ }}
- [ ] Deadlines to calendar and confirm: {{ }}
- [ ] Unknown parties, policies and limits: {{ }}
- [ ] Signatures still needed: {{ }}
- [ ] Referring attorney: split, basis and expenses to date: {{ }}
- [ ] Facts without a source: {{ }}
- [ ] Citations still [UNVERIFIED]: {{ }}
