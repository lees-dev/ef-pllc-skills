---
name: ef-economic-damages
description: Use when asked to build or update a client's Economic Damages spreadsheet (medical paid or incurred, reductions, liens, Medicare or Medicaid, wage loss, property damage) or its settlement roll-up.
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# Economic Damages spreadsheet

> Changelog: 2026-12-18 v0.2.0 - Drafts go in an `MTD-` copy beside the firm's sheet (an update keeps its exact name and layout, cells found by label); bill lines are read by their printed sign and only charges set Original Price and Treatment Dates; payer columns hold payments and a payer's reimbursement claim sits in Notes (template check 5); an `MTD-` file is never a source; every file it creates starts with `MTD-`, which only a person removes; where an older sheet cannot hold every documented payment, whenever the sheet's Paid/Incurred formula leaves out a documented payment, the review note gives the reconciled Paid/Incurred and marks the sheet totals not to be relied on until attorney review; check 5 reduces M by L; a settlement roll-up always gets a corrected Medical Bills and Client Share that leave out Patient Paid and unprotected bills; template check 2 never deducts Patient Paid itself, and a documented duty to repay whoever funded a payment comes off once on its own line.

## What this does

Builds a new Economic Damages spreadsheet from the firm's template, or updates the firm's existing one in its own layout, always as a draft copy named `MTD-` plus the firm's file name (`MTD-0 - Economic Damages Spreadsheet. {{CLIENT}}` for a new one): one row per healthcare provider with what was billed, paid, owed and written off; the proposed reductions of the amounts owed, the health-insurer liens and the Medicare or Medicaid claims; the client's Paid/Incurred total; child support, loans, property damage, wage loss and other economic losses; and, once there is an offer or a settlement, the roll-up from gross settlement to client share. It also drafts the "amount and method of calculating economic damages" paragraph for the client's disclosures.

It does not send or negotiate reduction requests or lien payoffs (ef-liens-and-reductions), prepare the settlement distribution statement or final accounting (ef-settlement-distribution), prepare 18.001 affidavits (ef-18001-affidavits), or order records (ef-records-request).

## Before you start

Gather these. If one is missing, ask; if the figure cannot be stated without it, leave the cell at 0 and list it under Open items. Never estimate an amount.

- Each provider's itemized statement and, where served, its billing-records affidavit with the firm's paid / written-off / outstanding breakdown (`M, B, & R Records`).
- Health-insurer EOBs and any lien or subrogation notice; Medicare conditional-payment or final-demand letters; Medicaid lien letters (`Liens & Subrogation`).
- Hospital or EMS lien notices, letters of protection (LOPs), and any reduction already approved.
- Child-support arrears or lien information, and every litigation-funding agreement (FA) with its current payoff.
- Property damage: repair estimate or invoice, total-loss valuation, rental, out-of-pocket.
- Wage loss: pay stubs, W-2s or tax returns, employer verification, Social Security earnings, business records (Client Evidence Checklist, "Lost Earning Capacity Lost Wages").
- For the roll-up only: the gross settlement or offer, the fee percentage in the client's fee contract, the referring attorney's agreed share (POA.CTR.FSA folder), and the case expenses of the firm and of the referring attorney.

## Steps

1. **Work in a draft copy** beside the firm's sheet; never write in the firm's file. For an update, copy the firm's current sheet to `MTD-` plus its exact file name and keep its layout, labels and formulas as they are. For a new one, copy the blank template (never another client's sheet) to `MTD-0 - Economic Damages Spreadsheet. {{CLIENT}}`, set the title `Economic Damages - {{LAST}}, {{FIRST}}`, and keep every column, label and formula where the template puts it (`references/layout.md`). If the `MTD-` copy already exists, ask before replacing it.
2. **One row per provider** (HCP), with Treatment Dates as the first and last date of service that carries a charge; a date with only credit, payment or adjustment lines does not count. Add rows inside the provider block so every total's range still covers them.
3. **Fill the money columns from the provider's own figures**, each payment in exactly one column: Original Price (total charged); Insurance/Lien (what a private insurer or health plan actually paid); Medicare/Medicaid (what either actually paid); Patient Paid (what the client, or anyone else on the client's behalf, paid that is not already in Insurance/Lien or Medicare/Medicaid); Amount Owed (the balance the provider may still lawfully collect after adjustments). A payment printed as a credit adds its amount, without the sign, once to the payer's column; it is never entered as a negative. Adjustments and write-offs have no column: record them in Notes/EOB Varriance. Each figure cites its document and page.
4. **Reconcile.** Original Price must equal Patient Paid + Amount Owed + Insurance/Lien + Medicare/Medicaid + adjustments and write-offs. Any difference, and every adjustment and write-off, goes in Notes/EOB Varriance with its source.
5. **Set the proposed reductions.** Amount Owed: 70% reduction unless the attorney sets another (Playbook). Insurance/Lien and Medicare/Medicaid: no reduction until there is a basis (statute, plan terms, procurement costs or an approved reduction). A payer's reimbursement claim is not the same figure as what it paid: record the claim in Notes with its letter, and base the proposed payment on the claim (template check 5).
6. **Fill the other economic losses**: child support and loans (from payoff letters), property damage, wage loss or business interruption, miscellaneous.
7. **Check the totals** (`Paid/Incurred`, `Total Economic Damages`, each found by its label) by hand against the column sums. If the sheet's `Paid/Incurred` formula does not add every documented payment once (no column for it, or a total that leaves out a column holding it), compute the reconciled Paid/Incurred and mark the sheet totals (Playbook).
8. **Roll up a settlement** only when the attorney gives a gross figure: fee at the contract rate, referring attorney share, case expenses, child support, loans, medical bills, client share. Medical bills are only what the settlement will pay: never Patient Paid, and never an unprotected bill (one with no lien, letter of protection or written guarantee by the firm) unless the client directs the firm to pay it. The template's `Medical Bills` adds Patient Paid (template check 2); keep the formula, give the corrected Medical Bills and Client Share in the review note, and mark the sheet's `Medical Bills` and `Client Share` not to be relied on until the attorney reviews them whenever they differ.
9. **Draft the disclosure paragraph** if asked (`templates/damages-disclosure.md`).
10. **Hand over** with the review note (`templates/economic-damages.md`), including the template checks below.

## Playbook

Full rules in `references/playbook.md`. The ones never to miss:

- **Paid or incurred.** Recoverable past medical expenses are what was actually paid or incurred by or on behalf of the client (CPRC § 41.0105). Written-off amounts are not. The template's `Paid/Incurred` cell adds Patient Paid, Amount Owed, Insurance/Lien and Medicare/Medicaid, never Original Price. That figure is the most § 41.0105 allows; it does not make any amount recoverable just because it is on the sheet. Recoverability is the attorney's call; flag any doubt in Open items.
- **70% is the firm's opening reduction request** on amounts owed (Settlement SOP; 1,225 of the firm's reduction cells hold 0.7). For a provider whose charges are exorbitant, run the CPT codes and propose a reduction from them instead (ef-liens-and-reductions).
- **Read each line's sign as printed.** Take the full printed amount, cents included. A minus before or after the figure (`-150.00`, `150.00-`), parentheses or `CR` mark a credit. A payment credit counts once, as a positive amount, in the column of whoever paid; an adjustment or write-off goes in Notes/EOB Varriance. A line counts toward Original Price only when the bill shows it as a charge. If you cannot tell, leave it out and list it under Open items.
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Work in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - Economic Damages Spreadsheet. <Client>`); if that copy exists, ask before replacing it. Never cite an `MTD-` file.
- **Figures from documents only.** Every amount cites its bill, ledger, EOB, affidavit, lien letter or payoff, with page. No amount is carried from memory, a phone call or another sheet without a document.
- **Keep payments, balances and claims apart.** Insurance/Lien and Medicare/Medicaid hold what the payer actually paid. Amount Owed holds what the provider may still collect; a hospital or provider lien secures that balance, so record the lien in Notes only. A payer's reimbursement claim (health plan, Medicare, Medicaid) is a third figure: record it in Notes and use it only to set the proposed payment (template check 5).
- **The fee follows the contract.** The template says 33%; the firm's sheets also use 40% (79 sheets) and 45% (10). Change the label and the formula together, only from the signed contract.
- **Cells by label, not address.** The cell addresses in this skill are the blank template's. In a copied sheet, find each cell by its label: inserted provider rows move the totals, and older sheets have no Insurance/Lien or Medicare/Medicaid columns. Never add a column; a figure with no column goes in Notes/EOB Varriance with its source and in Open items.
- **When the sheet cannot hold the whole figure, say so.** Whenever the sheet's `Paid/Incurred` formula leaves out a documented insurer or government payment (an older sheet with no payer columns, or a total formula that skips a payer column), give the reconciled Paid/Incurred separately in the review note (Patient Paid + Amount Owed + every documented payer payment, each counted once, each with its document and page), and mark the sheet's `Paid/Incurred` and `Total Economic Damages` as not to be relied on until the attorney reviews them: always in the review note, and in the cell beside each total when that cell is free. Never change the firm's formulas to make the figure fit.
- **Template checks.** The template has five formulas that can mislead; flag them every time, never change them silently (`references/layout.md`, "Template checks").

## Output

Fill `templates/economic-damages.md` (the sheet, cell by cell, and the review note) and, when asked, `templates/damages-disclosure.md`. The review note's header reads:

`DRAFT - FOR ATTORNEY REVIEW - ef-economic-damages v0.2.0`

The workbook carries the same label in row 1 above the Notes/EOB Varriance column (N1 in the template), deleted when the attorney approves. If the copied layout has no free cell there, the label goes in the review note only, and the note says so.

## Verify before you hand it over

- Every provider row cites its sources; every non-zero cell traces to a document and page, never to an `MTD-` file.
- Original Price adds charges only, and Treatment Dates run from the first to the last charged date: no credit, payment or adjustment line is counted as a charge or sets a date.
- The firm's own sheet is unchanged; the work is in the `MTD-` copy.
- For each row: Original Price = Patient Paid + Amount Owed + Insurance/Lien + Medicare/Medicaid + adjustments and write-offs (difference explained in Notes/EOB Varriance).
- Each payment is in one column only, as a positive amount, or, where the copied layout has no column for it, in Notes/EOB Varriance and in the reconciled Paid/Incurred; no reimbursement claim or lien amount sits in Insurance/Lien, Medicare/Medicaid or Amount Owed on top of what it secures.
- A new sheet's layout matches `references/layout.md`; an updated one keeps the firm file's name, columns and layout.
- Totals recomputed by hand match the sheet's SUM cells, found by their labels; no provider row sits outside a SUM range. Where the sheet's Paid/Incurred leaves out a documented payment, the review note gives the reconciled figure and marks both sheet totals not to be relied on until the attorney reviews them.
- Reduction percentages match the Proposed Amount formulas (the template hard-codes 30%).
- With a settlement figure, the review note's corrected Client Share deducts each obligation the settlement pays once: no Patient Paid, and no unprotected bill the client has not directed the firm to pay. Where the sheet's `Client Share` differs, it is marked not to be relied on.
- The fee label and formula match the contract; the referring attorney's share is not deducted twice.
- Child support, loans and liens come from current payoff letters, dated.
- Nothing from another matter.

## Open items for attorney review

End every review note with: sheet totals marked not to be relied on, with the reconciled figure; bill lines left out because their sign was unclear, providers without an itemized bill or affidavit, unreconciled differences, liens and payers without a final figure, reductions not yet approved, the fee rate and referral share to confirm, the template checks that applied, wage and property figures still estimates or undocumented, and citations still `[UNVERIFIED]`.
