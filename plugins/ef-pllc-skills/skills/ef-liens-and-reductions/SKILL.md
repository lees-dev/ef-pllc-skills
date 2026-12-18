---
name: ef-liens-and-reductions
description: "Use when finding or resolving claims on a recovery: provider reduction requests, hospital liens, Medicare, Medicaid, health-plan or ERISA subrogation, workers' comp, child support, funding payoffs."
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# Liens and subrogation: reduction requests and payoffs

> Changelog: 2026-12-18 v0.2.0 - The Reduction Requests sheet is drafted in `MTD-0 - Reduction Rqst Efforts; <Last>` and Economic Damages figures go to ef-economic-damages; expense figures cite the invoices; an `MTD-` file is never cited; the description is quoted so it parses as YAML; every file it creates starts with `MTD-`, which only a person removes; sending, serving, filing and signing wait for the attorney's approval; the Chapter 140 letter attaches the expense invoices; payoff rows carry the payer's claim; a hospital or EMS lien stays on its provider's row, and a payer payment on an EOB is a possible claim to confirm, not a claim.

## What this does

Finds every claim on a client's recovery, works out what each claimant can lawfully take, and drafts the firm's requests to cut each one down before any money leaves trust: provider reduction requests (RR), hospital and EMS liens, Medicare, Texas Medicaid, health-plan and ERISA subrogation, workers' compensation, child support, litigation-funding payoffs and letters of protection (LOP). The output is the Reduction Requests sheet, drafted in an `MTD-` copy of the firm's `0 - Reduction Rqst Efforts; <Last>`, the letters, and the open-items list the settlement distribution needs.

It does not prepare the settlement distribution statement, cut checks or close the file (`ef-settlement-distribution`), and it does not value the case for mediation (`ef-mediation`).

## Before you start

Gather these from the matter file. Ask for anything missing; stop if the gross recovery or the client's identity data is unknown.

- The gross settlement or judgment, the date it was reached, and whether it is final (signed Rule 11 / mediated settlement agreement or release).
- The fee contract (percentage, and whether expenses come off before or after the fee) and any referring-attorney fee sharing agreement (FSA).
- The Medical Provider List and the Economic Damages sheet: every provider, dates of service, billed charges, what was paid and by whom, and which accounts are on an LOP.
- The client's coverage: health insurance (and whether the plan is insured, self-funded, ERISA or government), Medicare or Medicaid entitlement (ask about Social Security disability), workers' compensation, PIP and MedPay.
- Every lien or subrogation notice in Correspondence, and every funding agreement (FA) in the funding vendor's folder.
- The counties where the client was treated, lives, has a child-support case, or owns property (for the lien check).

Never assume a balance, a payoff, a plan type or that a lien was perfected. A number without a source document goes to Open items.

## Steps

1. **Inventory every claim.** Build the Reduction Requests sheet in `MTD-0 - Reduction Rqst Efforts; <Last>`, a copy of the firm's current file (the blank template for a new one) (`templates/reduction-tracker.md`), with one row per provider, lienholder and subrogation interest, plus the child support, loan and funding blocks. Use `references/claim-types.md` to ask the right question of each type.
2. **Lien check in every county.** Search the county clerk records of each county of treatment for hospital and EMS lien notices, and each county tied to the client for child support liens and abstracts. Record where you searched, the date, and what you found (or "none found").
3. **Request final balances and itemizations**, once the attorney approves the letters, from each provider (stop-treatment letter plus final accounting), each lienholder, each plan, and each funding company (written payoff good through the expected disbursement date). For Medicare and Medicaid, use `templates/government-payor-letters.md`.
4. **Test each claim** against its rule in `references/claim-types.md`: perfection and limits of a hospital lien, plan type and Chapter 140 for a health plan, waiver of subrogation for workers' compensation, unrelated charges for Medicare and Medicaid. Write down every defect you find; it becomes the reasoning in the request.
5. **Set the ask.** Providers: the firm's default is a 70% reduction (propose 30% of the amount owed). Where charges are exorbitant, run the CPT codes against a benchmark and make a reasoned request (see Playbook). Liens, government payors, child support and loans default to full payoff on the sheet; any reduction there is the attorney's call.
6. **Draft the requests**: `templates/reduction-request-letter.md` for providers and lienholders, `templates/subrogation-letter.md` for a health plan under Chapter 140 or a workers' compensation carrier, `templates/government-payor-letters.md` for Medicare and Medicaid. Name each one the firm's way (Output); each goes out only once the attorney approves it.
7. **Follow up until every row has an APPROVED amount or a final demand.** Log each counter. Save the signed acceptance to the payee's final accounting folder.
8. **Hand off.** Update the Reduction Requests sheet's `MTD-` copy, and give the figures to `ef-economic-damages` for the Economic Damages `MTD-` copy, so the settlement spreadsheet and the Settlement Distribution Statement (SDS) can be built. List every claim still open; no disbursement on a claim that is open.

## Playbook

The full rules are in `references/playbook.md`; the per-claim rules are in `references/claim-types.md`. Never miss these:

- **Find it before the money moves.** A claim found after disbursement is the client's problem and the firm's exposure. The SOP requires a lien check in every county where treatment occurred or a child support lien may be filed.
- **70% is the opening ask for providers.** The template proposes 30% of the amount owed. For exorbitant charges, compare each CPT code's charge with a benchmark rate and ask for a multiple of it, with the reasoning in the letter.
- **Reasons, not pleas.** Each request states why: the settlement was lower than expected, the LOP's own terms (usual, reasonable and necessary charges, paid only from a recovery and after fees and expenses), charges above a reasonable and regular rate, charges that should have been billed to insurance, timely-billing defects, and the procurement cost the client paid to create the fund.
- **Statutory limits are calculated, not negotiated.** Hospital liens, Chapter 140 plans, workers' compensation and Medicare each have a formula. Compute it, show the work, and ask for a written explanation if they disagree.
- **Government payors are paid in full on their final number.** Medicare and Medicaid amounts stay in trust until the final demand or final lien letter arrives; then pay promptly. Plan Medicare's windows before the case settles: resolve disputes, then download the time-stamped summary no more than 3 business days before the settlement date and settle inside that window; after settlement, submit the settlement information through the portal within 30 days (or the final amount is void), and reimburse within 60 days of receiving the payment (`references/claim-types.md`).
- **The plan document decides ERISA.** Get the plan documents before conceding anything; a self-funded ERISA plan is outside Chapter 140.
- **Disputed money stays in trust.** Pay the undisputed portion; hold the disputed portion until it is resolved (TDRPC 1.15).
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Work in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - Reduction Rqst Efforts; <Last>`); if that copy exists, ask before replacing it. Never cite an `MTD-` file.
- **Nothing goes out until the attorney approves it.** You draft; a person sends, serves or files only after the attorney approves. You never sign: the attorney or the firm's authorized signer signs for the firm, and the client or custodian signs their own part.

## Output

Fill `templates/reduction-tracker.md` and the letters it calls for. Every draft is headed:

`DRAFT - FOR ATTORNEY REVIEW - ef-liens-and-reductions v0.2.0`

Name files the firm's way (`ef-house-style`). Your drafts:

- `MTD-YY.MM.DD OFFER. RR. {{PROVIDER}}. {{CLIENT}} [{{BILLED}}] - {{OFFER}}`
- `MTD-YY.MM.DD COUNTER. RR. {{PROVIDER}}. {{CLIENT}} [{{BILLED}}] - {{COUNTER}}`

What staff save when it comes back:

- `YY.MM.DD APPROVED. RR. {{PROVIDER}}. {{CLIENT}} [{{BILLED}}] - {{APPROVED}}`
- `YY.MM.DD Funding Agreement [No {{N}}] - ${{N}}K` (saved to the funding vendor's main page)

## Verify before you hand it over

- Every row cites its source: the bill or itemization, the lien notice, the payment summary or the payoff letter, with its date and page.
- The sheet's arithmetic is recomputed: Amount Owed times (1 - Reduction) = Proposed Amount; totals, Paid/Incurred and the roll-up agree with the source documents.
- Each statutory calculation (Property Code ch. 55, CPRC ch. 140, Labor Code 417, 42 CFR 411.37) is shown line by line and uses the gross recovery, fee and expenses from the fee contract and the expense invoices (the case expense spreadsheet indexes them but is not the source).
- Every authority is listed as verified in `references/authorities.md` or marked `[UNVERIFIED]`. No invented citation, pin cite or quotation.
- The county lien check is recorded for every county, with the search date.
- Nothing from another matter, and no other client's provider terms used as a precedent in a letter.

## Open items for attorney review

End every output with this list:

- Claims with no final number yet (who, what was asked, when to follow up).
- Plan type or lien validity still unconfirmed, and the documents needed.
- Any reduction ask on a lien, government payor, child support or loan, and any reasoned CPT-based ask.
- Disputed claims to be held in trust, and the amount.
- Whether a Medicare set-aside or future-medical allocation needs consideration.
- Citations still `[UNVERIFIED]`, and follow-up dates to calendar.
