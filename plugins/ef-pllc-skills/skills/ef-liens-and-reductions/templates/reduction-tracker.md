DRAFT - FOR ATTORNEY REVIEW - ef-liens-and-reductions v0.1.0

# Reduction Requests - {{CLIENT_LAST}}, {{CLIENT_FIRST}} ({{EF_CASE_NO}})

Built on the firm's Reduction Requests workbook. Column order and labels are the firm's; keep them. Every number cites its source document (name and page) in Reduction Notes or the Source column.

## Proposed Medical Reduction Amounts

| HCP | CPT Codes | Original Price | Patient Paid | Insurance/Lien | Adjustment | Medicare/Medicaid | Amount Owed | Reduction | Proposed Amount | Reduction Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| {{PROVIDER_1}} | {{CPT_LIST}} | {{AMOUNT}} | {{AMOUNT}} | {{AMOUNT}} | {{AMOUNT}} | {{AMOUNT}} | {{AMOUNT}} | 0.7 | = Amount Owed x 0.3 | {{CATEGORY: Protected (LOP/lien) / Guaranteed / Unprotected}}; {{SOURCE}} |
| {{LIEN_HOLDER}} | | | | {{AMOUNT}} | | | {{AMOUNT}} | 0 | = Amount Owed x 1 | {{STATUTE / FORMULA}}; {{SOURCE}} |
| {{SUBROGATION_INTEREST}} | | | | {{AMOUNT}} | | {{AMOUNT}} | {{AMOUNT}} | 0 | = Amount Owed x 1 | {{PLAN TYPE; FORMULA}}; {{SOURCE}} |
| **Total** | | sum | sum | sum | sum | sum | sum | | sum | |

Paid/Incurred = Patient Paid + Insurance/Lien + Medicare/Medicaid + Amount Owed (totals row).

Default Reduction is 0.7 for providers (the firm's 70% ask) and 0 for liens and subrogation interests until a formula or an approved reduction changes it. Change a provider's Reduction only with a reason in Reduction Notes (CPT benchmark, LOP terms, timely-billing defect).

## Child Support

| | | Amount Owed | Reduction | Proposed Amount |
|---|---|---|---|---|
| {{OBLIGEE / AGENCY}} | | {{AMOUNT}} | 0 | = Amount Owed x 1 |

## Loan

| | | Amount Owed | Reduction | Proposed Amount |
|---|---|---|---|---|
| {{FUNDING_COMPANY}} (FA No. {{N}}, payoff good through {{DATE}}) | | {{AMOUNT}} | 0 | = Amount Owed x 1 |

## Property Damage | Wage Loss/Business Interruption | Miscellaneous

| Item | | Amount |
|---|---|---|
| Property Damage | | {{AMOUNT}} |
| Wage Loss/Business Interruption | | {{AMOUNT}} |
| Miscellaneous | | {{AMOUNT}} |

Total Economic Damages = Paid/Incurred + Property Damage + Wage Loss + Miscellaneous.

## Settlement roll-up

| Line | Amount | Source |
|---|---|---|
| Gross Settlement | {{AMOUNT}} | {{AGREEMENT}} |
| Attorneys' Fees ({{FEE_PCT}}% per fee contract) | = Gross x {{FEE_PCT}} | {{FEE CONTRACT}} |
| Referring Attorney ({{REF_PCT}} or N/A per FSA) | {{AMOUNT}} | {{FSA}} |
| Balance After Attorneys Fees | = Gross - Fees | |
| Case Expenses | {{AMOUNT}} | case expense spreadsheet |
| Balance after Case Expenses | = Balance after fees - Case Expenses | |
| Child Support | = Proposed Amount (child support block) | |
| Loan | = Proposed Amount (loan block) | |
| Medical Bills | = total of APPROVED amounts (Proposed until approved) to be paid from the settlement | |
| Client Share | = Gross - Fees - Referring Attorney (if paid on top) - Case Expenses - Medical Bills - Child Support - Loan | |
| Case Expenses (firm) | {{AMOUNT}} | |
| Case Expenses from Referring Attorney | {{AMOUNT}} | |
| Total case expenses | = sum of the two lines above | |

Check before use: the blank template's Medical Bills cell points at the sum of the column headed Patient Paid. Amounts the client already paid are not paid again from the settlement. Point Medical Bills at the amounts actually to be paid (approved or proposed), and confirm with the attorney. Also confirm whether the referring attorney's fee comes out of the firm's fee or on top of it (FSA).

## Claim status log

| Claimant | Type | Request sent (date, method) | File name | Response | Next follow-up | Status (OFFER / COUNTER / APPROVED / FINAL DEMAND / PAID) |
|---|---|---|---|---|---|---|
| {{CLAIMANT}} | {{LOP provider / hospital lien / EMS lien / Medicare / Medicaid / health plan / ERISA / WC / child support / funding / unprotected}} | {{DATE}}, {{FAX/EMAIL}} | YY.MM.DD OFFER. RR. ... | {{SUMMARY}} | {{DATE}} | {{STATUS}} |

## County lien check

| County | Why searched (treatment / residence / child-support court / property) | Records searched | Date | Result |
|---|---|---|---|---|
| {{COUNTY}} | {{REASON}} | {{CLERK RECORDS}} | {{DATE}} | {{none found / notice found: details and source}} |

## Open items for attorney review

- {{CLAIMS WITHOUT A FINAL NUMBER}}
- {{PLAN TYPE OR LIEN VALIDITY TO CONFIRM}}
- {{REDUCTION ASKS ON LIENS, GOVERNMENT PAYORS, CHILD SUPPORT OR LOANS}}
- {{DISPUTED AMOUNTS TO HOLD IN TRUST}}
- {{CITATIONS STILL [UNVERIFIED]}}
