---
name: ef-expert-designation
description: Use when an EF PLLC matter needs its designation of expert witnesses (DEW), a supplemental or amended DEW, the expert part of required disclosures, or a review of the defense's designation.
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# Designation of Expert Witnesses

> Changelog: 2026-12-18 v0.2.0 - Witness Index, Discovery Index and Case Checklist updates go in the main workbook's `MTD-` copy, never the firm's file; an `MTD-` file is never cited; every file it creates starts with `MTD-`, which only a person removes; sending, serving, filing and signing wait for the attorney's approval; the deadline worksheet and defense-designation review templates give their `MTD-` file names.

## What this does

Drafts the firm's Plaintiff's Designation of Expert Witnesses (DEW) and its supplements and amendments, in the firm's order: retained experts (one lettered block each, items 1 to 4(E) of TRCP 195.5(a), with lettered exhibits), non-retained experts (treating providers, investigators and examiners, custodians of records), cross-designation of the defendants' experts, other and rebuttal witnesses, de-designation, supplementation and reservations. It works out the deadlines (DCO, TRCP 195.2, CPRC 18.001) and reviews the defense's designation for counteraffidavit and reliability-challenge deadlines.

It does not retain experts, write their reports, summarize their depositions (`ef-deposition-summary`), draft the 18.001 affidavits themselves, or keep the calendar (`ef-deadlines-dco` computes and calendars from the triggers given here).

## Before you start

Gather these. If one is missing, ask; if a deadline or an expert's required item cannot be filled, stop and list it.

- **The DCO** (pleadings folder; DCO calculator): Plf Expert designation deadline and whether reports are due with it (the calculator labels it "(w/o Rpt)"), Def Expert deadline, Expert Challenge deadline, end of discovery, trial. Without a DCO: the discovery level and the TRCP 195.2 default.
- **The case's filing date.** Cases filed on or after January 1, 2021 use required disclosures and TRCP 195.5(a); older cases use the former request-for-disclosure rule (the firm keeps both versions).
- **The defendant's answer date** (for CPRC 18.001), and the record of affidavits and counteraffidavits served so far.
- **For each retained expert**: name, credentials, address and phone; field and assignment; report (date) or "report to follow"; resume and bibliography; publications of the last 10 years; cases testified in during the last four years; fee schedule; every document provided, with Bates ranges, and the share link.
- **Treating providers** (provider list, Med Chron), investigating agencies and examiners, and the custodians whose records the case relies on.
- **Prior designations** (to number the next supplement) and, when reviewing, **the defense designation** with its exhibits.
- **Multi-plaintiff case**: which experts are common to all plaintiffs (liability) and which are plaintiff-specific (damages).

Never assume an opinion, a qualification, a fee or a date. An opinion the expert has not given is not designated; it goes to Open items.

## Steps

1. **Fix the deadlines** in `templates/deadline-worksheet.md`: DCO dates; TRCP 195.2 default if no order; CPRC 18.001 affidavit and counteraffidavit dates keyed to the answer and designation deadlines; Expert Challenge; supplementation cut-offs. Calendar with reminders 90, 30 and 7 days before the Plf Expert deadline (firm DCO calculator).
2. **Pick the rule version and the document**: standalone DEW, or designation combined with required disclosures (or, in older cases, responses to requests for disclosure); a master designation of liability experts in a multi-plaintiff case.
3. **Retained experts**: one block per expert, lettered A, B, C. Fill 1 Name, Address and Telephone; 2 Subject Matter; 3 General Substance of Opinions and Brief Summary of Their Basis; 4(A) Documents, Tangible Things, Models or Data Compilations; 4(B) Current Resume and Bibliography; 4(C) Qualifications and Publications; 4(D) List of Other Cases; 4(E) Statement of Compensation. Exhibits carry the expert's letter (B-1, B-2).
4. **Materials (4(A))**: a Bates | Description table in the firm's naming style, the share link, and the supplementation sentence.
5. **Non-retained experts**: treating providers from the disclosures (their records state their opinions); investigating officers, accident investigators and the medical examiner; custodians of medical and billing records (through records, DWQs and affidavits, including reasonableness and necessity).
6. **Closing sections**: Defendants' Experts (cross-designation without waiving challenges); Other Witnesses; Rebuttal Experts; De-Designation of Experts; Supplementation of All Discovery Responses; Reservation of Rights.
7. **Check reliability foundations** for each retained opinion (`references/playbook.md` section 7).
8. **Once the attorney approves and signs it, serve and record**: serve under TRCP 21a, save proof of service to the discovery proof-of-service folder, update the Witness Index (Disclosed?), the Discovery Index and the Case Checklist in the main workbook's `MTD-` copy.
9. **When the defense designates**: fill `templates/defense-designation-review.md` (counteraffidavits, challenge deadline, depositions, rebuttal).
10. **Supplement** whenever an expert gets new material or a new opinion, and in trial preparation (`references/playbook.md` section 8).

## Playbook

The full rules are in `references/playbook.md`. Never miss these:

- **The DCO controls; TRCP 195.2 is only the default** (90 days before the end of discovery for the party seeking relief, 60 for others).
- **The 18.001 clock runs with the designation clock.** Affidavits are due by the earlier of 90 days after the answer or our designation deadline; providers first seen after the answer by our designation deadline; counteraffidavits by the earlier of 120 days after the answer or the defendant's designation deadline.
- **Every retained expert has all of items 1 to 4(E)**, or the gap is named and dated for supplementation. "Plaintiff will supplement" is allowed only for an item that truly does not exist yet.
- **Designate what the expert will say, with a basis.** The general substance and a brief summary of the basis; never an opinion the expert has not reached.
- **Every document given to a retained expert is listed or linked** (Bates and description), and new material is added by supplement before the expert relies on it.
- **Cross-designate all of the defendants' experts and witnesses**, reserving every challenge.
- **Reserve de-designation**: a withdrawn expert may be re-designated as consulting only.
- **Supplement reasonably promptly** and never inside 30 days of trial without the attorney's decision (TRCP 193.5, 193.6).
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Workbook rows go in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - <Last>, <First>`); if that copy exists, add to it. Never cite an `MTD-` file.
- **Nothing goes out until the attorney approves it.** You draft; a person sends, serves or files only after the attorney approves. You never sign: the attorney or the firm's authorized signer signs for the firm, and the client or custodian signs their own part.

## Output

Fill `templates/designation.md` (the DEW), `templates/deadline-worksheet.md`, and, for a defense designation, `templates/defense-designation-review.md`. Each starts with:

`DRAFT - FOR ATTORNEY REVIEW - ef-expert-designation v0.2.0`

Name your drafts the firm's way (`ef-house-style`): `MTD-YY.MM.DD Plf DEW`, `MTD-YY.MM.DD Plf 1st Supp DEW`, `MTD-YY.MM.DD Plf 1st Amd DEW`, `MTD-YY.MM.DD Plf 2nd Supp to 1st Amd DEW`. Staff save the defense's as `YY.MM.DD Def DEW (<Def short name>)`.

## Verify before you hand it over

- Every deadline shows its rule, trigger and source (DCO paragraph or statute), and is listed for the attorney to confirm (TRCP 4; holidays; any order or agreement changing it).
- The rule version matches the filing date, and the items listed match that version.
- Each retained expert block has items 1 to 4(E) filled or a named gap; exhibit letters and numbers match the attachments.
- Every opinion stated comes from the expert's report, CV, engagement or the attorney's notes, with its source; none is invented.
- The 4(A) list matches what was actually sent (share link contents and Bates ranges).
- Every rule and case is verified in `references/authorities.md` or marked `[UNVERIFIED]`.
- Nothing from another matter; no expert or provider from another case.

## Open items for attorney review

End every output with: deadlines to confirm and calendar; missing items per expert (report, CV, publications, testimony list, compensation); opinions not yet confirmed by the expert; materials not yet sent to an expert (including DWQ records); 18.001 affidavits and counteraffidavits outstanding; reliability-challenge risks on our experts and grounds against theirs; and citations still `[UNVERIFIED]`.
