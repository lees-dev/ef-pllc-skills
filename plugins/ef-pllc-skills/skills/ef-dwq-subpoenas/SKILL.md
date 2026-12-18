---
name: ef-dwq-subpoenas
description: Use when a DWQ notice of intent, vendor waiver, subpoena or certificate/notice of delivery arrives in an EF PLLC matter, or the firm must issue a DWQ to a provider or a witness subpoena.
metadata:
  version: "0.3.0"
  updated: "2026-12-18"
---

# DWQs and Subpoenas

> Changelog: 2026-12-18 v0.3.0 - The attorney signs the motion to quash and its certificates, never the proposed order: counsel approves the order for submission and its signature line stays blank for the judge; a person files and serves them only after the attorney approves them.

## What this does

Runs depositions on written questions (DWQ) and subpoenas in both directions, the firm's way. When the defense serves a notice of intent (NOI) or a vendor asks us to waive notice, it saves, names and calendars the notice, reviews it to limit or quash, and drafts the email, motion and order. When a certificate or notice of delivery (COD/NOD) arrives, it saves it by target, drafts the TRCP 203/205 request for the records and indexes them when they come. When the firm issues its own DWQ to a provider or a witness subpoena, it drafts the questions and checks range, fee, service and return. Every step updates the Subpoena Index.

It does not draft written discovery to parties (`ef-discovery-requests`), notice oral depositions, or compute the DCO calendar (`ef-deadlines-dco`; this skill gives it the triggers and rules).

## Before you start

Gather these. If one is missing, ask; if a deadline cannot be computed without it, stop and say so.

- **The document itself**, every page: the NOI with its direct questions, the subpoena and its exhibit or location list, the vendor's waiver form and order number; or the COD/NOD; or the attorney's request to issue.
- **Date and method of service** (e-file notification, email, mail): the clock for every deadline.
- **The DCO**: end of the discovery period, both sides' expert designation deadlines, trial setting.
- **What we already produced**: required disclosures, records and bills, authorizations given (discovery folder), and the provider list and Med Chron, to judge relevance and duplication.
- **The Subpoena Index** (main workbook) and, in a multi-plaintiff case, which plaintiff the DWQ concerns.
- **For a witness subpoena**: the witness's residence and where they will be served, the county of suit, the date and type of appearance, and whether documents are commanded.

Never assume a service date, a deposition date or an order number. Put anything unconfirmed under Open items.

## Steps

**A. Defense NOI or vendor waiver request arrives**

1. Save it to the DWQ folder: issuing party, then entity subpoenaed (the target), then the NOI. Name the received NOI `YY.MM.DD NOI. <Target> (<record type>). (Order <no.>)`.
2. Do not sign the waiver of notice and do not order copies on the vendor's form. The firm almost never waives; a waiver request is treated as notice that the defense intends to subpoena the target.
3. Calendar, the same day: objections to the direct questions and our cross-questions due 10 days after service (TRCP 200.3(b)), entered as the SOP's "deadline to quash" unless the attorney sets another; and the deposition date in the notice (at least 20 days after service, TRCP 200.1(a)), the outer limit for a motion for protection (TRCP 176.6(e), 192.6(a)). Add 3 days if served by mail (TRCP 21a); compute under TRCP 4.
4. Review the request to limit or quash with `references/playbook.md` section 3 (target, time period, record types, privacy, duplication, discovery period, form). Write the review in `templates/defense-dwq.md`.
5. **Limit**: once the attorney approves it, email defense counsel and the vendor (`templates/defense-dwq.md`, limit email): we object, the vendor holds until counsel confer or the court rules, here is the limit we will accept. Save the email in the DWQ folder and the main correspondence folder. If counsel agree, confirm the terms in writing and let the DWQ go forward as limited.
6. **Quash**: draft the motion to quash and for protection, certificate of conference and proposed order (`templates/motion-to-quash.md`); once the attorney approves all three and signs the motion and its certificates, a person files and serves them on all parties and the vendor before compliance, and sets the motion for hearing. Counsel approves the proposed order for submission only; its signature line is the judge's and stays blank.
7. Add the Subpoena Index row in the main workbook's `MTD-` copy (`templates/subpoena-index.md`).

**B. Certificate or notice of delivery arrives (executed DWQ)**

1. Download it from the e-file notification (or other transmission) and save the received certificate in the target's folder as `YY.MM.DD COD. <Target> (<record type>). (Order <no.>)`, or `NOD` when the vendor titles it a notice of delivery.
2. Update the Subpoena Index in the `MTD-` copy: date the issuing party received the records.
3. Once the attorney approves it, request the records from the issuing party under TRCP 203 and 205 by email (`templates/defense-dwq.md`, records request) and save the email to the main correspondence folder. It need not go out the same day, but it always goes out before any deposition, expert designation or expert report.
4. When the records come: save them as produced, review them, and index them in the Chronology and the Discovery Index of the main workbook's `MTD-` copy; hand the medical, billing and radiology records to `ef-medical-chronology` for the Med Chron's `MTD-` copy. Compare them with our records: gaps, providers we did not know, and records our experts have not seen. With the attorney's approval, send them to every expert and treating doctor who needs them (`ef-expert-designation`), and supplement our disclosures if they reveal a new provider or witness (TRCP 193.5).

**C. The firm issues a DWQ to a provider**

1. One DWQ per provider per record type (M, B or R), each with its own vendor order number. Draft the direct questions from `templates/firm-dwq.md` (custodian foundation; billing amounts paid and incurred).
2. Once the attorney approves and signs it, serve the NOI with the questions on the witness and all parties at least 20 days before the deposition, inside the discovery period, and deliver notice and questions to the deposition officer (TRCP 200.1(a)). Calendar the 10-day window for the defense's objections and cross-questions.
3. On delivery: save, index, produce to the other parties on request (TRCP 205.3(e)), and decide with the attorney whether the records also need a CPRC 18.001 affidavit or a TRE 902(10) business-records affidavit.

**D. The firm issues a witness or trial subpoena**

Use `templates/witness-subpoena.md`: content (TRCP 176.1), range (150 miles, TRCP 176.3(a); CPRC 22.002), fee tender (CPRC 22.001), service and return (TRCP 176.5), and the Witness Index "Subpoena Range?" entry.

## Playbook

The full rules are in `references/playbook.md`. Never miss these:

- **We do not waive notice.** No signed waiver and no copy order without the attorney's written approval; copy orders bind the firm to pay.
- **Calendar the deadline to quash the day the NOI is saved.** Ten days after service for objections and cross-questions; the deposition date as the outer limit; plus 3 days for mail.
- **Limit first, quash when needed.** Email counsel and the vendor to hold; move to quash when no agreement comes before the deadline.
- **Every executed DWQ gets a TRCP 203/205 request** before the next deposition, expert designation or expert report. The goal is no gaps: everyone, experts included, works from complete information.
- **Every subpoena is a row in the Subpoena Index**, per plaintiff in a multi-plaintiff case.
- **The firm's names and folders** (issuing party, then target, then correspondence and production) are not optional.
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Workbook rows go in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - <Last>, <First>`); if that copy exists, add to it. Never cite an `MTD-` file.
- **Nothing goes out until the attorney approves it.** You draft; a person sends, serves or files only after the attorney approves. You never sign: the attorney or the firm's authorized signer signs for the firm, and the client or custodian signs their own part.

## Output

Fill the template for the task: `templates/defense-dwq.md` (review memo, limit email, records request), `templates/motion-to-quash.md`, `templates/firm-dwq.md`, `templates/witness-subpoena.md`, and always `templates/subpoena-index.md`. Each starts with:

`DRAFT - FOR ATTORNEY REVIEW - ef-dwq-subpoenas v0.3.0`

## Verify before you hand it over

- Service date, method and every computed date are shown with the rule and trigger (TRCP 4, 21a, 200.1, 200.3, 176.6, 205.2, 205.3) and listed for the attorney to confirm.
- The target, record type and order number match the NOI or COD exactly.
- Every limit or quash ground ties to a page of the NOI and a rule or case in `references/authorities.md`, or is marked `[UNVERIFIED]`.
- The motion carries a certificate of conference and a proposed order; nothing is filed or sent without the attorney's approval.
- The proposed order's signature line is blank, for the judge; the attorney's signature is on the motion and its certificates, not the order.
- The Subpoena Index row is complete.
- Nothing from another matter, and no other party's records quoted beyond what the task needs.

## Open items for attorney review

End every output with: deadlines to confirm and calendar; the limit or quash decision and its grounds; any request to waive notice or order copies; records requested but not yet produced by the issuing party; gaps found against our records; experts and providers who need the new records; disclosures to supplement; and citations still `[UNVERIFIED]`.
