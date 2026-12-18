---
name: ef-settlement-distribution
description: "Use when a case settles and the money must reach everyone: release review, settlement statement and client packet, IOLTA deposit, final accounting checks, referring-attorney fee, closing."
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# Settlement to the last check

> Changelog: 2026-12-18 v0.2.0 - Final accounting, settlement and case expense spreadsheets are drafted in `MTD-` copies, never the firm's files; expense figures cite the invoices; an `MTD-` file is never cited; the description is quoted so it parses as YAML; every file it creates starts with `MTD-`, which only a person removes; sending, serving, filing and signing wait for the attorney's approval; only the firm's authorized signer signs checks; lien and medical lines cite payoff letters and signed approvals; the client packet, reduction drafts and release redline carry `MTD-` in the SOP sequence, and every template that saves a draft gives its `MTD-` file name; the settlement spreadsheet, packet and checks deduct an unprotected bill once when the client directs the firm to pay it, never Patient Paid, and a repayment duty on its own line.

## What this does

Runs the firm's Settlement SOP from "case settled" to the last cleared check: notice inside and outside the firm, the release, the settlement spreadsheet, the client settlement packet (Settlement Overview, Settlement Distribution Statement, Case Expenses, cover sheets), the IOLTA deposit, the final accounting checks, the client and referring-attorney distributions and the closing letters. Every output is a draft until the attorney approves it, and no money moves without the attorney's sign-off.

It does not negotiate the provider reductions, liens or subrogation claims (`ef-liens-and-reductions`), and it does not prepare for or run the mediation (`ef-mediation`).

## Before you start

Gather these. Ask for anything missing; stop if the settlement terms or the fee contract are missing.

- The settlement terms in writing: amount, payer(s), any structure, deadlines (the Rule 11 or mediated settlement agreement, or the accepted offer).
- The fee contract and any fee sharing agreement (FSA) or referral agreement with a referring attorney or co-counsel: percentages, whether expenses come off before or after the fee, and each firm's share.
- The case expense spreadsheet and every invoice (check the expert, investigation and miscellaneous folders too), and the referring attorney's expenses.
- The Reduction Requests and Economic Damages sheets with every claim's status from `ef-liens-and-reductions`.
- Funding payoffs, child support payoffs, and any partial distribution already made.
- Whether a client is a minor or incapacitated, whether there are several clients, and whether a UM/UIM claim or another defendant remains.

Never assume an amount, a percentage, a payee or a date. Missing items go to Open items.

## Steps

Follow `references/sequence.md`, which spells out each step with its naming, folder and reason. In short:

1. **Tell the firm** (email or WhatsApp to the team: stop active work). Then, once the attorney approves it, **tell opposing counsel**: drafting instructions, the firm's W-9, and a request for the release in Word for redlines.
2. **Once the attorney approves the letters, tell everyone else and ask for final accounting**: providers (stop treatment, final bill, reduction request), vendors, experts, consultants, lienholders and funding companies (payoff), subrogation interests, and the referring attorney (final case expenses).
3. **Run the county lien check** and the **case expenses review** (folder and spreadsheet agree; invoices named correctly; corrections go in `MTD-00 - Case Expenses & Invoices`).
4. **Build the settlement spreadsheet** as an `MTD-` copy (`templates/settlement-spreadsheet.md`) from what is known; update it as reductions come back.
5. **Review and redline the release** with `templates/release-review.md`; recirculate to opposing counsel.
6. **Draft the client settlement packet** (`templates/client-settlement-packet.md`) once every claim has a final number or a held amount.
7. **Execute the release** once the attorney approves it: send it to the client, help with signing and notarization (in office, digital notary, or a bank or post-office notary, scanned back), send it to the defense and calendar the deadline for the check.
8. **Receive and deposit**: follow up on the check, scan it and the IOLTA deposit receipt to the settlement folder's main page.
9. **Final accounting** (`templates/final-accounting.md`): folders per payee; draft and print each check; the firm's authorized signer signs it once the attorney approves the accounting; then scan and send it (or ACH or wire with confirmations), save tracking, fill the Final Distribution Spreadsheet in `MTD-0 - Final Accounting Spreadsheet; <Last>, <First>`.
10. **Client distribution and signing** of the packet; video testimonial and waiver offered after the distribution.
11. **Referring attorney**: check, thank-you letter (fees and case expenses), agent receipt letter if picked up (`templates/closing-letters.md`).

## Playbook

The full rules are in `references/playbook.md`. Never miss these:

- **No disbursement before cleared funds and final numbers.** Every payee's amount is an APPROVED reduction, a written payoff or final demand, or an invoice. A disputed amount stays in trust (TDRPC 1.15).
- **The fee comes from the contract, not the template.** The templates default to 33% (some matters 40%). Use the contract's percentage for the stage reached, and its rule on whether expenses come off before or after the fee (TDRPC 1.04(d)).
- **The statement must show the method.** The Settlement Distribution Statement is the written closing statement TDRPC 1.04(d) requires: outcome, remittance to the client, and how it was computed.
- **Three kinds of bills.** Protected bills (liens and LOPs) and guaranteed bills are paid from the settlement; unprotected bills are listed as "(client responsibility)" unless the client directs the firm to resolve them.
- **Several clients: consent to the aggregate.** Each client consents after disclosure of all the claims and each person's share (TDRPC 1.08(f)); one Global sheet and one sheet per client.
- **Minors need a court.** A next friend may compromise only with court approval (TRCP 44); the court decides a guardian ad litem and where the money goes (TRCP 173; Property Code ch. 142).
- **Check memos and names follow the SOP exactly**, so every check can be traced from the bank to the folder.
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Work in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - Final Accounting Spreadsheet; <Last>, <First>`, `MTD-00 - Case Expenses & Invoices`); if that copy exists, ask before replacing it. Never cite an `MTD-` file.
- **Nothing goes out until the attorney approves it.** You draft; a person sends, serves or files only after the attorney approves. You never sign: the attorney or the firm's authorized signer signs for the firm, and the client or custodian signs their own part.

## Output

Fill the templates the step calls for. Every draft is headed:

`DRAFT - FOR ATTORNEY REVIEW - ef-settlement-distribution v0.2.0`

Your drafts start with `MTD-`, followed by the template's file name. Staff name what they sign, scan or receive (`ef-house-style`):

- `YY.MM.DD Check {{NUM}}. FA. {{PAYEE}}. {{CLIENT}} - {{AMOUNT}}`
- `YY.MM.DD Check {{NUM}}. Client Disbursement. {{CLIENT}} - {{AMOUNT}}`
- `YY.MM.DD APPROVED. RR. {{PROVIDER}}. {{CLIENT}} [{{BILLED}}] - {{APPROVED}}` (saved in the provider's final accounting folder)

## Verify before you hand it over

- The packet foots: Settlement - fees - case expenses - medical (protected and guaranteed, plus any unprotected bill the client directed the firm to pay) - advances and loans - child support - partial distributions = net to client, on every page and every client's sheet, and the Global sheet equals the sum of the clients.
- Each line cites its source: agreement, fee contract, FSA, invoice, approved RR, payoff letter or final demand.
- Each obligation the settlement pays comes off once: an unprotected bill only with the client's cited direction, never Patient Paid, and a repayment duty on its own line.
- The fee percentage and the expense order match the fee contract; the referring-attorney share matches the FSA.
- Every payee on the statement has a final accounting folder and a row in the Final Distribution Spreadsheet; every check's memo and file name follow the SOP.
- Every authority is verified in `references/authorities.md` or marked `[UNVERIFIED]`.
- Nothing from another matter.

## Open items for attorney review

End every output with this list:

- Claims or invoices without a final number, and the amount held in trust for each.
- The fee and expense order, referring-attorney share, and any fee reduction the attorney chooses.
- Release terms to redline (indemnity, confidentiality, Medicare language, dismissal), and UM/UIM consent if a UM/UIM claim exists.
- Court approval steps for a minor or incapacitated client; aggregate-settlement consent for several clients.
- Deadlines to calendar: release return, check receipt, payments to Medicare or other payors.
- Citations still `[UNVERIFIED]`.
