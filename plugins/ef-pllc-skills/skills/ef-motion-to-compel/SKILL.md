---
name: ef-motion-to-compel
description: "Use when a defendant's discovery responses or disclosures are late, evasive or full of objections: review sheet, deficiency letter, motion to compel and strike objections, proposed order, NOH/NOS."
metadata:
  version: "0.3.0"
  updated: "2026-12-18"
---

# Motion to Compel and to Strike Objections

> Changelog: 2026-12-18 v0.3.0 - The attorney signs the motion and the notice, never the proposed order: counsel approves the PO for submission and its signature line stays blank for the judge; a person sends the deficiency letter and files the motion only after the attorney approves them.

## What this does

Takes a defendant's written discovery responses (or missing disclosures) from review to a filed motion, in the firm's order: the Written Discovery Review sheet ("Discovery Analysis: Strike and Compel"), the deficiency letter and conference record, then the motion to compel and to strike objections, its proposed order (PO) and its notice of hearing (NOH) or submission (NOS). It does not answer discovery served on the client (`ef-discovery-responses`) and does not seek sanctions for violating an order beyond flagging Rule 215.2 for the attorney.

## Before you start

Gather these. If one is missing, ask for it; if the work cannot be done safely without it, stop and say what is missing.

- The firm's requests as served (`Discovery/z - Plf's Reqs`), with the date and method of service, and the defendant's responses, objections, withholding statement and production (Bates ranges).
- The court, cause number, discovery level, docket control order (end of discovery, expert deadlines, trial setting) and any protective order or Rule 11 agreement on discovery.
- Every conference attempt so far: emails, letters, calls (date, medium, who, what was said). Save each to the correspondence folder.
- What the defendant's own documents, depositions or public records show exists but was not produced (the proof that a "none" is wrong).
- The relief the attorney wants: compel, strike, in camera review, forensic access, expenses and fees, a deadline.

Never assume a date, a conference that did not happen, or that a document exists. A motion with no real conference cannot be filed (Rule 191.2; Harris County Local Rule 3.3.6): stop and send the deficiency letter first.

## Steps

1. **Log and calendar.** Enter the response in the Discovery Index of the `MTD-` copy of the main workbook (`Party | Discovery | Date | Notes`). If no response came by the due date, note that objections are waived (Rule 193.2(e)) and unanswered RFAs are deemed admitted (Rule 198.2(c)): those are used, not compelled. A deemed admission of a non-merits fact may be used; one that would decide the merits supports summary judgment or trial only with evidence of flagrant bad faith or callous disregard for the rules (Marino v. King, `[UNVERIFIED]`); the attorney decides.
2. **Build the review sheet** in that `MTD-` copy (`templates/written-discovery-review.md`): one row per request under the section row `[Party] [Written Response] [Date of Response]`, every column filled, each row coded from `references/review-codes.md`, and Hot (Y/N) with a reason for the requests that matter to liability or damages.
3. **Rank.** Lead with the Hot rows and the clean wins (no answer, waived objections, privilege objected to instead of withheld, missing disclosures, documents shown to exist). Drop rows the firm would lose at a Rule 193.4 hearing.
4. **Draft the deficiency letter** (`templates/deficiency-letter.md`): grouped Rogs, RFP, RFA, request by request, each with the defect, the rule and the cure, a date to respond, and an offer of a call. Once the attorney approves and signs it, a person sends it. Then the attorney, or the person the attorney names, calls. Record every attempt.
5. **Narrow.** Update the sheet with what the defendant agreed, amended or produced; confirm agreements in writing (Rule 11) and keep only what is still in dispute.
6. **Draft the motion** (`templates/motion-to-compel.md`): opening summary, Evidence (exhibit list), Facts, Discovery Issues (request by request), The Court Should Grant Plaintiff's Motion to Compel (the law), Conclusion with specific relief, signature, Certificate of Conference, Certificate of Service.
7. **Draft the PO** (`templates/proposed-order.md`) as a separate instrument (Local Rule 3.3.1) that orders exactly what the motion asks, with day counts and the fee amount left for the attorney. The signature line is the judge's and stays blank.
8. **Choose hearing or submission** with the attorney and draft the NOH or NOS (`templates/notice.md`). Fees under Rule 215.1(d) need an opportunity for hearing; contested privilege needs evidence (Rule 193.4(a)).
9. **After the attorney approves the motion, PO and notice, and signs the motion and the notice, a person files all three per the Pleadings SOP.** Counsel approves the PO for submission only; it goes in unsigned, for the judge. E-file; save the e-filing of the motion, PO and NOH/NOS to `0 - E-File & E-Service`; calendar the setting and the response date; calendar a follow-up; save the file-stamped (FS) copy to the main Pleadings folder; update the Pleadings Index in the `MTD-` copy.
10. **After the ruling.** Calendar the compliance date in the order (or 30 days after an overruled objection, Rule 193.4(b)); review the new production against the sheet; non-compliance goes to the attorney for Rule 215.2(b).

## Playbook

The full list is in `references/playbook.md`. Never miss these:

- **Strike, then compel.** Waived, unspecific or privilege-dressed objections are struck first (Rule 193.2(a), (e), (f)); then the court orders the answer or production (Rule 215.1(b)(3)). An evasive or incomplete answer is a failure to answer (Rule 215.1(c)).
- **Prove the documents exist.** The firm's strongest motions show from the defendant's own production, depositions or public filings that the missing item exists, and name it.
- **Tie each request to a claim.** Discovery reaches matters relevant to the subject matter (Rule 192.3(a)); show each request is tailored to the incident, the parties and a reasonable time (the firm cites In re CSX and In re Graco for tailoring).
- **The certificate of conference tells the story.** List each attempt by date and medium and state the result (opposed, or no response). Email alone may not satisfy the assigned court.
- **Ask for exactly what you want.** Complete answers and production within a stated number of days (the firm's orders use seven), objections struck, a withholding statement or privilege description, in camera review, and reasonable expenses and fees (Rule 215.1(d)).
- **Disclosures are compelled without objection.** No objection or work-product assertion is allowed to a required disclosure (Rule 194.5); the firm's "Motion to Compel TRCP 194 Required Disclosures" is its most repeated compel motion.
- **RFAs are not compelled.** Move to determine the sufficiency of the answers (Rule 215.4(a)).
- **Redact filed exhibits.** Responses and records attached to a motion are filed; redact sensitive data (Rule 21c), including minors' names, birth dates and home addresses.
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Workbook rows go in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - <Last>, <First>`); if that copy exists, add to it. Never cite an `MTD-` file.
- **Nothing goes out until the attorney approves it.** You draft; a person sends, serves or files only after the attorney approves. You never sign: the attorney or the firm's authorized signer signs for the firm, and the client or custodian signs their own part.

## Output

Fill `templates/written-discovery-review.md`, `templates/deficiency-letter.md`, `templates/motion-to-compel.md`, `templates/proposed-order.md` and `templates/notice.md`. Every draft is headed:

`DRAFT - FOR ATTORNEY REVIEW - ef-motion-to-compel v0.3.0`

File names (see ef-house-style): `MTD-YY.MM.DD Plf's MTC {{Subject}}`, `MTD-YY.MM.DD [Proposed] Order re Plf's MTC {{Subject}}`, `MTD-YY.MM.DD - NOH; Plf's MTC {{Subject}}` or `MTD-YY.MM.DD - NOS; Plf's MTC {{Subject}}`. Staff save a defendant-proposed order with `[Def Proposed]` after the date.

## Verify before you hand it over

- Every row of the review sheet quotes the request, objection and response as served, with its source (document and page or Bates); every motion fact cites an exhibit and page.
- Every conference attempt in the certificate is backed by a saved email, letter or call note; none is invented.
- Every rule is listed in `references/authorities.md` or marked `[UNVERIFIED]`; case law appears only from that file, and pin cites and quotations stay `[UNVERIFIED]` until read. No invented citation.
- The PO's signature line is blank, for the judge; the attorney's signature block is on the motion and the notice, not the PO.
- The relief in the motion, the PO and the notice match each other; the submission date is a Monday at least 10 days after filing, or the hearing date comes from the court clerk.
- Exhibits are redacted under Rule 21c. Nothing from another matter.

## Open items for attorney review

End every output with this list: rows to drop or keep; relief and day counts; the fee amount and its support; hearing or submission; conference attempts still needed; facts without an exhibit; citations still `[UNVERIFIED]`; and every date to calendar (response to the motion, setting, compliance date).
