# Economic Damages spreadsheet and review note

## The sheet (new: the firm's blank template, cells per `references/layout.md`; update: the `MTD-` copy of the firm's sheet in its own layout, each cell found by its label)

File: `MTD-` plus the firm's exact file name, beside it (a new one: `MTD-0 - Economic Damages Spreadsheet. {{CLIENT}}`)  Sheet: `Economic Damages`  N1 (above Notes/EOB Varriance; if not free, the label is in the review note only): `DRAFT - FOR ATTORNEY REVIEW - ef-economic-damages v0.2.0`

A1: `Economic Damages - {{LAST}}, {{FIRST}}`

| HCP | Treatment Dates | Original Price | Patient Paid | Amount Owed | Reduction | Proposed Amount | Insurance/Lien | Lien Reduction | Propsoed Amount | Medicare/Medicaid | Reduction2 | Proposed Amount3 | Notes/EOB Varriance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| {{PROVIDER}} | {{FIRST_DOS}} - {{LAST_DOS}} | {{AMOUNT}} | {{AMOUNT}} | {{AMOUNT}} | 0.7 | =(E*0.3) | {{AMOUNT}} | 0 | =(H*1) | {{AMOUNT}} | 0 | =(K*1) | Source: {{DOC p.}}; adjustments and write-offs {{AMOUNT}}; payer's reimbursement claim {{AMOUNT, letter, date}}; {{LOP / lien filed / approved RR}} |
| Total | | =SUM | =SUM | =SUM | | =SUM | =SUM | | =SUM | =SUM | | =SUM | |

`Paid/Incurred` (B17) `=SUM(D15,E15,H15,K15)`

| Child Support | | Amount Owed | Reduction | Proposed Amount |
|---|---|---|---|---|
| {{PAYEE}} | | {{AMOUNT from payoff dated {{DATE}}}} | 0.2 | =(C21*0.8) |

| Loan | | Amount Owed | Reduction | Proposed Amount |
|---|---|---|---|---|
| {{FUNDING COMPANY}} | | {{AMOUNT from payoff dated {{DATE}}}} | 0.2 | =(C24*0.8) |

Property Damange: `{{AMOUNT}}` ({{source}}). Wage Loss/Business Interruption: `{{AMOUNT}}` ({{period, rate, gross or net, source}}). Miscellaneous: `{{AMOUNT}}` ({{what, source}}).

`Total Economic Damages` (C35) `=SUM(B17, C27, C30, C33)`

Roll-up (only with an offer or settlement from the attorney): Gross Settlement `{{AMOUNT}}`; Fees (`{{RATE}}`%) `=E37*{{RATE}}`; Referring Attorney `{{0 or AMOUNT, see check 3}}`; Case Expenses `=E52`; Child Support `=E21`; Loan `=E24`; Medical Bills `=SUM(D15,G15, J15,M15)` (see check 2); Client Share `=E37-E38-E41-E45-E39-E43-E44`. Keep these formulas. When `Medical Bills` adds a non-zero Patient Paid or an unprotected bill, mark it and `Client Share` not to be relied on until attorney review, and give the corrected figures in the review note.

## Review note

DRAFT - FOR ATTORNEY REVIEW - ef-economic-damages v0.2.0

**Client:** {{LAST}}, {{FIRST}}  **Sheet:** `MTD-{{FIRM_FILE_NAME}}`, layout {{template / the firm file's own}}, draft label {{in the cell above Notes / in this note only}}  **Sheet updated through:** {{DATE}}  **File name of this note:** `MTD-YY.MM.DD Memo; Economic Damages update - {{LAST}}`

Cell references below are working aids (template addresses; in an update, the cell with that label); each figure's evidence is the documents its rows cite.

| | Figure | From |
|---|---|---|
| Original Price (all providers) | {{AMOUNT}} | C15 |
| Paid/Incurred (the sheet's cell) | {{AMOUNT}}{{; not to be relied on until attorney review, see the reconciled figure}} | B17 |
| Reconciled Paid/Incurred (whenever the sheet's formula leaves out a documented payment: no column for it, or a total that skips the column holding it) | {{AMOUNT}} | Patient Paid + Amount Owed + each documented payer payment once: {{payer, amount, document and page}} |
| Adjusted or written off (not recoverable) | {{AMOUNT}} | Notes column |
| Payers' reimbursement claims (not damages) | {{AMOUNT}} | Notes column, claim letters |
| Proposed medical payments (G15 + J15 + M15) | {{AMOUNT}} | |
| Corrected Medical Bills (with a settlement figure only) | {{AMOUNT}} | Proposed Amounts of the bills the settlement pays (protected by a lien or letter of protection, or guaranteed by the firm in writing) and the payers' claim-based amounts; never Patient Paid; an unprotected bill only on the client's direction: {{document}} |
| Corrected Client Share (with a settlement figure only) | {{AMOUNT}}{{; the sheet's Client Share AMOUNT is not to be relied on until attorney review}} | Gross - Fees - Referring Attorney (only if paid on top of the fee) - Case Expenses - Child Support - Loan - Corrected Medical Bills |
| Total Economic Damages | {{AMOUNT}}{{; not to be relied on until attorney review, when Paid/Incurred is}} | C35 |

Per provider: sources used, and whether the row reconciles (Original Price = Patient Paid + Amount Owed + Insurance/Lien + Medicare/Medicaid + adjustments and write-offs). Paid/Incurred is the § 41.0105 ceiling, not a finding that the amounts are recoverable.

Template checks that applied: {{1 hard-coded 30% / 2 Patient Paid in Medical Bills / 3 referral share / 4 Case Expenses link / 5 claim differs from payment / fee label}}.

Future medical (not in the template): {{basis and source, or "no life care plan yet"}}.

### Open items for attorney review

- Sheet totals marked not to be relied on until attorney review, the payments they leave out, and the reconciled Paid/Incurred: {{list or none}}
- Bill lines left out because their sign was unclear: {{list}}
- Unprotected bills left out of Corrected Medical Bills as the client's responsibility, and any client direction to pay one: {{list}}
- Providers without an itemized bill or billing affidavit: {{list}}
- Rows that do not reconcile, and by how much: {{list}}
- Payers or lienholders without a final figure (Medicare final demand, Medicaid, plan): {{list}}
- Reductions proposed but not approved: {{list}}
- Fee rate and referring attorney share to confirm from the contract and fee-sharing agreement.
- Wage and property figures that are estimates or lack documents: {{list}}
- Citations still `[UNVERIFIED]` in `references/authorities.md` that this figure relies on.
