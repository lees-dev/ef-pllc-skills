DRAFT - FOR ATTORNEY REVIEW - ef-settlement-distribution v0.3.0

# Settlement Spreadsheet - {{CLIENT_LAST}}, {{CLIENT_FIRST}} ({{EF_CASE_NO}})

Working sheet for the settlement (Settlement SOP step 6), drafted in a copy beside the firm's file, never in it: `MTD-` plus the firm's exact file name (a new one: `MTD-YY.MM.DD Settlement Spreadsheet; {{CLIENT_LAST}}, {{CLIENT_FIRST}}`). Same roll-up as the bottom of the firm's Economic Damages and Reduction Requests workbooks. Update it each time a reduction, payoff or invoice comes back. One copy per client, plus a Global copy when there are several clients.

| Line | Amount | Status (estimate / final) | Source |
|---|---|---|---|
| Gross Settlement | {{AMOUNT}} | final | {{AGREEMENT, page}} |
| Fees ({{FEE_PCT}}%) = Gross x {{FEE_PCT}} | {{AMOUNT}} | final | fee contract, page {{N}} |
| Referring Attorney ({{REF_SHARE}} or N/A) | {{AMOUNT}} | final | FSA, page {{N}} |
| Balance After Attorneys Fees | = Gross - Fees | | |
| Case Expenses (firm) | {{AMOUNT}} | {{estimate/final}} | expense invoices, indexed in the case expense spreadsheet as of {{DATE}} |
| Case Expenses from Referring Attorney | {{AMOUNT}} | {{estimate/final}} | referring attorney's statement |
| Balance after Case Expenses | = Balance After Fees - all Case Expenses | | |
| Child Support | {{AMOUNT}} | {{estimate/final}} | payoff, {{DATE}} |
| Loan (funding payoffs, each FA listed) | {{AMOUNT}} | {{estimate/final}} | payoff letter good through {{DATE}} |
| Liens / Medicare / Medicaid / subrogation | {{AMOUNT}} | {{estimate/final}} | each final demand, payoff letter or written agreement, by document and page (the Reduction Requests sheet's Payoffs total is a calculation aid only) |
| Medical Bills (protected and guaranteed, approved amounts, plus each unprotected bill the client directed the firm to pay) | {{AMOUNT}} | {{estimate/final}} | each provider's signed approval (`APPROVED. RR.` file) or itemized bill, by document and page, and for an unprotected bill the client's direction, by document and page; providers only, never the payoffs on the line above (the Reduction Requests sheet's provider rows are a calculation aid only) |
| Partial distributions already paid | {{AMOUNT}} | final | Partial Distribution Confirmation Letter |
| **Client Share** | = Gross - Fees - Referring Attorney (only if paid on top of the firm's fee) - Case Expenses - Child Support - Loan - Liens / Medicare / Medicaid / subrogation - Medical Bills - Partial distributions (each payee appears on one line only) | | |

Notes:

- Fee percentage: the contract's percentage for the stage reached (settlement, trial, appeal). The templates' default is 33%; some matters use 40%. Confirm whether expenses come off before or after the fee.
- Referring attorney: usually a share of the firm's fee under the FSA; confirm. List the referring attorney's case expenses separately.
- An unprotected bill is not deducted; list it for the client as client responsibility, unless the client directs the firm to pay it from the settlement. Then it goes in Medical Bills once, citing that direction, and comes off the client responsibility list.
- Never deduct what the client already paid a provider (Patient Paid). A documented duty to repay whoever funded a payment is a separate obligation, deducted once on its own line (Loan, or Liens / Medicare / Medicaid / subrogation).
- Estimates stay labelled "estimate" until the written final number arrives. No disbursement on an estimate.

## Several clients

| | Global | Client 1 ({{EF_CASE_NO}}A) | Client 2 ({{EF_CASE_NO}}B) |
|---|---|---|---|
| Allocation of gross (per signed allocation or family settlement agreement) | {{AMOUNT}} | {{AMOUNT}} ({{PCT}}%) | {{AMOUNT}} ({{PCT}}%) |
| Fees | | | |
| Community case expenses (split per agreement) | | | |
| Individual case expenses | | | |
| Medical, liens, loans, child support (each client's own) | | | |
| Partial distributions | | | |
| Net to client | | | |

The Global column must equal the sum of the client columns on every line. Each client signs an aggregate-settlement consent (TDRPC 1.08(f)) before the agreement is signed.

## Open items for attorney review

- {{ESTIMATED LINES STILL OPEN}}
- {{FEE PERCENTAGE / EXPENSE ORDER / REFERRING SHARE TO CONFIRM}}
- {{ALLOCATION AMONG CLIENTS TO APPROVE}}
