DRAFT - FOR ATTORNEY REVIEW - ef-mediation v0.1.0

# Economic Damages / Mediation - {{CLIENT_LAST}}, {{CLIENT_FIRST}}

The firm's Economic Damages workbook, used as the mediation spreadsheet, drafted in an `MTD-` copy beside the firm's file, never in it. Keep the column order. Label every assumed figure "assumed" in Notes until it is agreed in writing. Every number cites its source.

## Medical

| HCP | Treatment Dates | Original Price | Patient Paid | Amount Owed | Reduction | Proposed Amount | Insurance/Lien | Lien Reduction | Proposed Amount | Medicare/Medicaid | Reduction | Proposed Amount | Notes/EOB Variance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| {{PROVIDER}} | {{FIRST}} to {{LAST}} | {{AMOUNT}} | {{AMOUNT}} | {{AMOUNT}} | 0.7 | = Amount Owed x 0.3 | {{AMOUNT}} | 0 | = Insurance/Lien x 1 | {{AMOUNT}} | 0 | = Medicare/Medicaid x 1 | {{SOURCE; assumed/agreed; EOB variance}} |
| **Total** | | sum | sum | sum | | sum | sum | | sum | sum | | sum | |

Paid/Incurred = Patient Paid + Amount Owed + Insurance/Lien + Medicare/Medicaid (totals).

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
| Medical Bills (proposed payments from the settlement only) | | | | |
| **Client Share** | | | | |

Rules for this table:

- Fee rate and expense order from the fee contract (the firm's sheets use 33%, or 40% in some matters).
- Medical Bills = provider Proposed Amounts + lien Proposed Amounts + Medicare/Medicaid Proposed Amounts. Do not include Patient Paid (the client already paid it); the blank template's formula adds it, so check the cell.
- Recompute every column by hand once; the scenario numbers are the attorney's to choose.
- Liens still estimated are shown as estimates, with the range.

## Open items for attorney review

- {{ASSUMED REDUCTIONS NOT YET AGREED}}
- {{ESTIMATED LIENS OR PAYOFFS}}
- {{SCENARIO NUMBERS TO SET}}
