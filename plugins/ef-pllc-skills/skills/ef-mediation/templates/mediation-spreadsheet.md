DRAFT - FOR ATTORNEY REVIEW - ef-mediation v0.2.0

# Mediation Spreadsheet - {{CLIENT_LAST}}, {{CLIENT_FIRST}}

The Economic Damages workbook's layout, saved as its own file, never in the Economic Damages copy (`ef-economic-damages` owns that one): `MTD-` plus the exact name of the firm's separate mediation spreadsheet if it has one, otherwise `MTD-YY.MM.DD Mediation Spreadsheet; {{CLIENT_LAST}}, {{CLIENT_FIRST}}`. The medical rows and totals come from the Economic Damages copy `ef-economic-damages` brought current; carry its review note's reconciled figures and every not-to-be-relied-on mark. Keep the column order. Label every assumed figure "assumed" in Notes until it is agreed in writing. Every number cites its source.

## Medical

| HCP | Treatment Dates | Original Price | Patient Paid | Amount Owed | Reduction | Proposed Amount | Insurance/Lien | Lien Reduction | Proposed Amount | Medicare/Medicaid | Reduction | Proposed Amount | Notes/EOB Variance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| {{PROVIDER}} | {{FIRST}} to {{LAST}} | {{AMOUNT}} | {{AMOUNT}} | {{AMOUNT}} | 0.7 | = Amount Owed x 0.3 | {{AMOUNT}} | 0 | = documented claim x (1 - Lien Reduction) | {{AMOUNT}} | 0 | = documented claim x (1 - Reduction) | {{SOURCE; protected (lien or LOP) / guaranteed by the firm in writing / unprotected; assumed/agreed; EOB variance}} |
| **Total** | | sum | sum | sum | | sum | sum | | sum | sum | | sum | |

Insurance/Lien and Medicare/Medicaid hold what each payer paid. Their Proposed Amounts come from the payer's documented reimbursement claim (its itemization, its final demand, the CPRC 140.005 figure for a health plan within CPRC 140.002, or a procurement-cost figure, recorded in Notes with its letter), never from what it paid: a payer that paid 100 and claims 60 is proposed at 60 before any reduction. With no claim letter yet, the Proposed Amount is an estimate, labelled so with its range, and an open item.

Paid/Incurred = Patient Paid + Amount Owed + Insurance/Lien + Medicare/Medicaid (totals), each payment counted once. It is the most CPRC 41.0105 allows, not proof that the amount is recoverable. Whenever the Economic Damages review note marks the sheet's Paid/Incurred not to be relied on, for any reason (a missing payer column, or a total formula that leaves one out), use the note's reconciled Paid/Incurred here, with the payments and documents it lists, and mark the sheet's totals the same way.

## Other economic damages

| Item | Amount Owed | Reduction | Proposed Amount | Source |
|---|---|---|---|---|
| Child Support | {{AMOUNT}} | 0.2 (scenario) | = Amount Owed x 0.8 | {{PAYOFF}} |
| Loan (each funding agreement) | {{AMOUNT}} | 0.2 (scenario) | = Amount Owed x 0.8 | {{PAYOFF good through DATE}} |

| Item | Amount | Source |
|---|---|---|
| Property Damage | {{AMOUNT}} | |
| Wage Loss/Business Interruption | {{AMOUNT}} | |
| Miscellaneous | {{AMOUNT}} | |
| **Total Economic Damages** = Paid/Incurred + Property Damage + Wage Loss + Miscellaneous | {{AMOUNT}} | |

## Net to client at each scenario

| Line | Demand ({{AMOUNT}}) | Expected middle ({{AMOUNT}}) | Recommended floor ({{AMOUNT}}) | Client's number ({{AMOUNT}}) |
|---|---|---|---|---|
| Gross Settlement | | | | |
| Fees ({{FEE_PCT}}%) | | | | |
| Referring Attorney ({{SHARE}} or N/A) | | | | |
| Balance After Attorneys Fees | | | | |
| Case Expenses (firm + referring attorney) | | | | |
| Balance after Case Expenses | | | | |
| Child Support (proposed) | | | | |
| Loan (proposed) | | | | |
| Medical Bills (proposed payments the settlement will make) | | | | |
| **Client Share** | | | | |

Rules for this table:

- Fee rate and expense order from the fee contract (the firm's sheets use 33%, or 40% in some matters).
- Medical Bills = the Proposed Amounts of the provider bills the settlement will pay (protected by a lien or letter of protection, or guaranteed by the firm in writing) + the payers' claim-based Proposed Amounts (each documented reimbursement claim after its reduction, never what the payer paid). Each deduction is one obligation the settlement pays, counted once.
- An unprotected bill stays out of Medical Bills. List it below the table as the client's responsibility, unless the client directs the firm to resolve it from the settlement; then include it and cite that direction.
- Do not include Patient Paid (the client already paid it). The blank template's Medical Bills formula adds it, so a sheet that uses that formula has a Client Share not to be relied on: compute Client Share here by hand and say so.
- Recompute every column by hand once; the scenario numbers are the attorney's to choose.
- Liens still estimated are shown as estimates, with the range.

## Open items for attorney review

- {{ASSUMED REDUCTIONS NOT YET AGREED}}
- {{ESTIMATED LIENS OR PAYOFFS}}
- {{PAYERS WITHOUT A DOCUMENTED REIMBURSEMENT CLAIM (PROPOSED AMOUNT ESTIMATED)}}
- {{UNPROTECTED BILLS LEFT AS THE CLIENT'S RESPONSIBILITY, AND ANY CLIENT DIRECTION TO PAY ONE}}
- {{SCENARIO NUMBERS TO SET}}
