---
name: ef-18001-affidavits
description: Use when preparing, serving or tracking 18.001 billing, medical or radiology records affidavits, calendaring their deadlines, or answering a defense counteraffidavit (motion to strike).
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# 18.001 and business-records affidavits

> Changelog: 2026-12-18 v0.2.0 - Tracking columns are updated in `MTD-` copies beside the firm's files, never in them; an `MTD-` file is never cited; every file it creates starts with `MTD-`, which only a person removes; sending, serving, filing and signing wait for the attorney's approval; line d of the billing affidavit excludes payments counted in b and c; the affidavit forms and tracker templates give their `MTD-` file names, and a records request is `MTD-` while it is Claude's draft.

## What this does

Gets each provider's medical, billing and radiology records into evidence without a live witness: the custodian affidavits (CPRC 18.001 and 18.002 for the reasonableness and necessity of charges; TRE 803(6) and 902(10) for the records themselves), served on every party on time, with the notice of service filed. It keeps a per-provider tracker against the bills, calendars every 18.001 deadline from its trigger, and, when the defense serves a counteraffidavit, checks it against 18.001(f) and drafts the response.

It does not order the records (ef-records-request; the affidavits travel with that request), total the bills (ef-economic-damages) or keep the general DCO calendar (ef-deadlines-dco).

## Before you start

Gather these. If one is missing, ask; if a deadline cannot be computed without it, stop and say which trigger is missing.

- The defendant's answer: its **file-stamp date** (not the date it was due), for each defendant (Pleadings).
- The docket control order or scheduling order: the plaintiff's and defendants' expert designation deadlines, the discovery period and the trial setting (DCO folder); any Rule 11 agreement changing 18.001 deadlines.
- The provider list (Medical Provider List and Status chart) and, for each provider, its itemized bill, records and any signed affidavit (`M, B, & R Records`).
- Which providers first treated the client after the answer was filed.
- Any counteraffidavit served, its service date, and the counteraffiant's CV if attached.

Never assume a date. A deadline whose trigger you could not confirm goes under Open items as "not calendared".

## Steps

1. **Build the tracker** (`templates/affidavit-tracker.md`): one line per provider and record type (M, B, R), from the provider list and the bills.
2. **Check each returned affidavit** against the checklist in `references/playbook.md` (affiant, oath, itemized statement attached, dates of service, page count, paid / written-off / outstanding figures that reconcile with the bill). A defective one gets a fresh form for the custodian (`templates/affidavits.md`), sent once the attorney approves it; the records file name says `No Aff.` until a good one is back.
3. **Compute the deadlines** (`references/deadlines.md`) from the file-stamped answer, the DCO and the trial setting, and give each calendar entry the firm's form: `{{CLIENT}} - [Deadline] 18.001 Affs` and `{{CLIENT}} - [Reminder; 30 Days] 18.001 Affs`.
4. **Once the attorney approves the set and signs the notice, serve the affidavits with their records** on every party by the 18.001(d) deadline (e-service, TRCP 21a), and **file the notice of service** the same day (`templates/notice-of-service.md`).
5. **New providers** after the answer: once the attorney approves, serve their affidavits by the plaintiff's expert designation deadline (18.001(d-1)), with a notice.
6. **Supplement** for continuing treatment on or before the 60th day before trial (18.001(h)(1)), and, once the attorney approves, re-serve the business-records affidavits at least 14 days before trial (TRE 902(10)(A)) for any record not already served.
7. **Track the defense's side**: calendar the counteraffidavit deadline (120 days after the answer or the defense designation deadline, whichever is earlier) and the 30-day supplemental counteraffidavit deadline.
8. **When a counteraffidavit arrives**, run the 18.001(f) review (`templates/counteraffidavit-response.md`) and give the attorney the choice: move to strike, designate an expert on the controverted charges, or both. Calendar the plaintiff's designation deadline if it has not passed. Designate the treating providers (and, where useful, a billing expert) on the reasonableness and necessity of their charges in every plaintiff's designation as a matter of course, because counteraffidavits to (d-1) affidavits and supplemental counteraffidavits under (h)(2) can arrive after the plaintiff's designation deadline has passed (CPRC 18.001(e-1), (h)(2)). For one that arrives late, calendar an immediate amended or supplemental designation and, where needed, a motion for leave (TRCP 193.5, 193.6, 195.6).
9. **Update the matter's tracking columns** in the `MTD-` copies of the firm's files: Provider List `Aff. Filed`, Client Evidence Checklist `18.001 Filed Date`, Production Index `18.001Filed (Y/N)`.

## Playbook

Full rules in `references/playbook.md`; deadlines in `references/deadlines.md`. Never miss these:

- **Affidavits ride with the records request.** The firm sends medical, billing and radiology affidavit forms with every records request, for the custodian to sign as the records are produced. Most returned records already carry one; the rest are chased.
- **Count from the answer's file stamp, not its due date.** The firm's Case Checklist says "90 days after Defendant's answer is due"; the statute runs from the date the defendant files its answer, and the plaintiff's expert designation deadline cuts it shorter when earlier. Use the earliest.
- **Serve, then file the notice.** Since 2019 the statute requires service on each party and a notice of service filed with the clerk; the affidavit itself is not filed before trial unless the Rules of Evidence require it. Do not file medical records publicly by habit (TRCP 21c sensitive data).
- **The billing affidavit must show paid or incurred.** The firm's form breaks the charges into paid by insurer, by Medicare/Medicaid, by or for the client, written off, and outstanding. Only paid or incurred amounts are recoverable (CPRC 41.0105).
- **Counteraffidavits after In re Allstate (2021), In re Chefs' Produce (2023) and the Nelapatla decision (No. 23-0953, 2026).** A counteraffidavit is struck only for failing 18.001(f): untimely, not sworn, counteraffiant not qualified, or no reasonable notice of the basis. Reliability goes to a Robinson motion or cross-examination; a causation opinion inside it is not a ground to strike; a partial counteraffidavit leaves the uncontroverted charges in evidence. The firm's older motion (built on Turner v. Peril's "greater burden") must be rewritten to this framework.
- **A compliant counteraffidavit means an expert.** The controverted charges then need expert testimony on reasonableness and necessity, so designate the treating providers on reasonableness and necessity in every designation as a matter of course; a counteraffidavit served after the plaintiff's deadline calls for an amended or supplemental designation and, where needed, leave (TRCP 193.5, 193.6, 195.6).
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Workbook rows go in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - <Last>, <First>`); if that copy exists, add to it. Never cite an `MTD-` file.
- **Nothing goes out until the attorney approves it.** You draft; a person sends, serves or files only after the attorney approves. You never sign: the attorney or the firm's authorized signer signs for the firm, and the client or custodian signs their own part.

## Output

Use `templates/affidavits.md` (medical, billing and radiology records affidavits), `templates/notice-of-service.md`, `templates/affidavit-tracker.md` and, for a counteraffidavit, `templates/counteraffidavit-response.md`. Every draft is headed:

`DRAFT - FOR ATTORNEY REVIEW - ef-18001-affidavits v0.2.0`

File names (ef-house-style): your draft notice is `MTD-YY.MM.DD Plf's Notice of Service of Affidavits (18.001); {{PROVIDERS or "All Providers"}}` (the firm's older notices are named `Notice of Filing Affidavits`), and your draft forms `MTD-YY.MM.DD Medical Records Affidavit; {{PROVIDER}}` (and `Billing`, `Radiology`). A signed affidavit that comes back is saved by staff without the prefix.

## Verify before you hand it over

- Every billed provider has a billing affidavit or an open item saying why not; every affidavit names its provider, dates of service and page count.
- Billing amounts on the affidavit match the itemized statement and the Economic Damages sheet; differences are explained.
- Each deadline states its rule, its trigger and the trigger's source document, computed under TRCP 4 and checked against the DCO and any Rule 11 agreement.
- The notice lists exactly the affidavits served, with affiant, type, amount and date signed.
- Every case citation is listed in `references/authorities.md` as verified or marked `[UNVERIFIED]`. Nothing from another matter.

## Open items for attorney review

End every output with: providers with no signed affidavit or a defective one, amounts that do not reconcile, deadlines not calendared for want of a trigger, any agreed or court-altered deadline (18.001(i)), counteraffidavits served and the decision they need (strike, designate, both), whether to rely on an unsworn declaration, and citations still `[UNVERIFIED]`.
