---
name: ef-records-request
description: "Use when ordering or tracking a client's medical, billing or radiology records (M, B, R Recs): records requests, HIPAA authorizations, the provider list and status chart, follow-ups and re-orders."
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# Records requests (M, B, R Recs)

> Changelog: 2026-12-18 v0.2.0 - The provider list is drafted in an `MTD-` copy beside the firm's chart; an `MTD-` file is never cited; the description is quoted so it parses as YAML; every file it creates starts with `MTD-`, which only a person removes; sending, serving, filing and signing wait for the attorney's approval; the authorization and provider-chart templates give their `MTD-` file names.

## What this does

Orders every medical, billing and radiology record the case needs, from every provider, and tracks each one until it is in the file, signed for by its custodian, produced to the defense and sent to the experts. The work product is the request package for each provider (letter, HIPAA authorization, and the medical, billing and radiology affidavits), the client's Medical Provider List and Status chart, and a short status report with every gap.

It does not prepare or serve the 18.001 affidavits or their deadlines (ef-18001-affidavits), build the chronology (ef-medical-chronology), total the bills (ef-economic-damages) or send reduction requests (ef-liens-and-reductions). Subpoenas and DWQs for records follow the DWQ SOP and the attorney's decision.

## Before you start

Gather these. If one is missing, ask; do not send a request without the signed authorization it relies on.

- The client's full legal name (and any other names on records), date of birth, last four digits of the SSN, and the date of injury (intake, Client Documents).
- The signed HIPAA (EF) authorization, current and unrevoked (`Authorizations` folder). A minor, an incapacitated client or a deceased client needs the right signer and proof of authority.
- Every provider known so far: from the intake questionnaire, the crash report and EMS run, the client's own list, bills and EOBs, and referrals or orders in records already received. For each: the name it bills under, records address, phone, fax and email, and its reduction-request contact.
- The date range to request (the firm's letters ask "from {{DATE}} to present"). Records before the injury (prior treatment of the same body parts) are ordered only when the attorney sets the range.
- Whether the client is still treating, and with whom.

## Steps

1. **Build or update the provider list** in an `MTD-` copy beside the firm's chart: copy the firm's current file for an update, the blank template for a new one (`templates/provider-list-status.md`): one row per provider, with its contact block and status of treatment.
2. **Prepare each request package** (`templates/records-request-letter.md`): the letter to the custodian of records, the signed HIPAA authorization, and the three unsigned custodian affidavits (medical, billing, radiology) from ef-18001-affidavits. Ask for the records electronically, but only if the electronic fee does not exceed the paper fee.
3. **Once the attorney approves the package, send it** by the provider's stated channel (fax, email, portal or mail) and keep the transmission proof. The request's draft is `MTD-YY.MM.DD Records Request w Affidavit (M, B, R); {{PROVIDER}}`; the person who sends it removes the prefix and saves it in `M, B, & R Records`; save the cover correspondence in the main Correspondence folder too.
4. **Log it** on the chart: Date Ordered, and in Comments About Order / What was Ordered the record types, date range and channel.
5. **Follow up** when the statutory response time has run (15 days for a hospital after request and payment; 15 business days for a physician), then by phone and in writing; log each contact in Comments.
6. **Receive and name** each production: `DOS {{FIRST}}-{{LAST}} M. {{PROVIDER}}. Aff ({{YY.MM.DD}}) ({{N}} pg)`, `... B. {{PROVIDER}}. Aff (...) (... pg). ${{AMOUNT}}`, `... R. {{PROVIDER}}. ...`; `No Aff.` when no affidavit came back. Log Date Billing / Medical Records Rx'd and Admis. or Inadmis.
7. **Check for gaps** (Playbook) and order what is missing, including new providers named in the records.
8. **Re-order every 30 days while the client is still treating** (Case Checklist), and once more when treatment ends, asking for records "from the last date received to present".
9. **Once the attorney approves, produce and distribute**: Bates-label and produce to the defense (TRCP 194.2(b)(10), supplement under 193.5), send to the experts, and log Produced in Disc. and Produced to Expert. Hand affidavit status to ef-18001-affidavits.
10. **Report** status and gaps to the attorney (`templates/provider-list-status.md`, status report).

## Playbook

Full rules in `references/playbook.md`. Never miss these:

- **Every request carries the affidavits.** The firm sends the medical, billing and radiology affidavits with the first request so the custodian signs while producing. A production that comes back `No Aff.` gets the forms again.
- **The billing record must be itemized.** A balance statement or ledger summary is not enough for the damages sheet or an 18.001 affidavit. Ask for the itemized statement with CPT codes, payments, adjustments and balance.
- **Every 30 days while treating.** Re-order on a 30-day cycle until treatment ends; at trial preparation confirm every provider was ordered and received.
- **The chart is the truth.** Every request, follow-up, receipt, production and affidavit is logged on the provider's row the day it happens. If it is not on the chart, it did not happen.
- **Authorizations are checked before use.** The HIPAA must have all the federal core elements and statements (45 CFR 164.508(c)), be signed and dated by the right person, and be unexpired. Psychotherapy notes need their own authorization.
- **Watch the defense's subpoenas.** A defense DWQ or subpoena to our client's provider is reviewed at once for scope (limit or quash), and once delivered, the firm asks for a copy (TRCP 203/205 request) before depositions and expert reports, then indexes it.
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Work in a copy beside the firm's Provider List & Status file, named `MTD-` plus its exact file name; if that copy exists, ask before replacing it. Never cite an `MTD-` file.
- **Nothing goes out until the attorney approves it.** You draft; a person sends, serves or files only after the attorney approves. You never sign: the attorney or the firm's authorized signer signs for the firm, and the client or custodian signs their own part.

## Output

Fill `templates/records-request-letter.md` (one per provider), `templates/hipaa-authorization.md` (when a new authorization is needed) and `templates/provider-list-status.md` (the chart and the status report). Each draft is headed:

`DRAFT - FOR ATTORNEY REVIEW - ef-records-request v0.2.0`

The chart is a workbook sheet titled `Medical Provider List and Status Chart`; keep its columns exactly as the template lists them.

## Verify before you hand it over

- Every provider on the chart has a request or a stated reason it was not ordered.
- Each request names the right patient identifiers, the date range, all three record types, and encloses the authorization and the three affidavits.
- The authorization passes the 164.508(c) element check and is signed, dated and unexpired.
- Every received production is named the firm's way, logged with its receipt date and affidavit status, and compared with the bills for gaps.
- Nothing from another matter; no full SSN or full DOB in a letter beyond what the provider needs to find the chart.

## Open items for attorney review

End every status report with: providers not responding (and the follow-ups made), records missing for billed dates, new providers found in the records, productions without a signed affidavit, the pre-injury date range to authorize, authorizations expiring or needing a different signer, defense subpoenas to review, and any request that needs a subpoena or DWQ.
