# The Economic Damages template, cell by cell

From the firm's blank Economic Damages template. A new sheet keeps every label (the template's spellings included), cell and formula where it is. An update keeps the copied sheet's own layout: the addresses below are the template's, so find each cell there by its label. One sheet, `Economic Damages`.

## Provider block (rows 1 to 17)

| Cell | Label / formula |
|---|---|
| A1 | `Economic Damages - Last, First` (replace with the client's name) |
| A2:N2 | `HCP` \| `Treatment Dates` \| `Original Price` \| `Patient Paid` \| `Amount Owed` \| `Reduction` \| `Proposed Amount` \| `Insurance/Lien` \| `Lien Reduction` \| `Propsoed Amount` \| `Medicare/Medicaid` \| `Reduction2` \| `Proposed Amount3` \| `Notes/EOB Varriance` |
| A3:A14 | one provider per row (the template's placeholders read `Healthcare Provider A`, `B`, `C`) |
| C3:E14 | Original Price, Patient Paid, Amount Owed (typed figures) |
| F3:F14 | `0.7` (the reduction requested on Amount Owed) |
| G3:G14 | `=(E3*0.3)` and so on: the proposed payment on Amount Owed |
| H3:H14, I3:I14 | Insurance/Lien: what a private insurer or plan paid; Lien Reduction `0` |
| J3:J14 | `=(H3*1)`: the proposed payment on the payer's reimbursement claim (see check 5) |
| K3:K14, L3:L14 | Medicare/Medicaid: what Medicare or Medicaid paid; Reduction2 `0` |
| M3:M14 | `=(K3*1)`: the proposed payment on Medicare's or Medicaid's claim (see check 5) |
| N3:N14 | Notes/EOB Varriance (text) |
| A15 | `Total`; C15 `=SUM(C3:C14)`, D15 `=SUM(D3:D14)`, E15 `=SUM(E3:E14)`, G15 `=SUM(G3:G14)`, H15 `=SUM(H3:H14)`, J15 `=SUM(J3:J14)`, K15 `=SUM(K3:K14)`, M15 `=SUM(M3:M14)` |
| A17 / B17 | `Paid/Incurred` / `=SUM(D15,E15,H15,K15)` |

More than twelve providers: insert rows between 4 and 13 so the SUM ranges grow with them, then re-check every total's range.

## Other losses (rows 20 to 35)

| Cell | Label / formula |
|---|---|
| A20; C20:E20 | `Child Support`; `Amount Owed` \| `Reduction` \| `Proposed Amount` |
| C21 / D21 / E21 | amount owed / `0.2` / `=(C21*0.8)` |
| A23; C23:E23 | `Loan`; `Amount Owed` \| `Reduction` \| `Proposed Amount` |
| C24 / D24 / E24 | amount owed / `0.2` / `=(C24*0.8)` |
| A26; C26 / C27 | `Property Damange`; `Amount` / figure |
| A29; C29 / C30 | `Wage Loss/Business Interruption`; `Amount` / figure |
| A32; C32 / C33 | `Miscellaneous`; `Amount` / figure |
| A35 / C35 | `Total Economic Damages` / `=SUM(B17, C27, C30, C33)` |

Child support and loans are not damages: they are paid out of the client's share, so they are not in the Total Economic Damages.

## Settlement roll-up (rows 37 to 52, values in column E)

| Row | Label (column A) | Column E |
|---|---|---|
| 37 | `Gross Settlement` | typed |
| 38 | `Fees (33%)` | `=E37*0.33` |
| 39 | `Referring Attorney = N/A` | typed (0) |
| 40 | `Balance After Attorneys Fees` | `=E37-E38` |
| 41 | `Case Expenses` | typed (0) |
| 42 | `Balance after Case Expenses` | `=E40-E41` |
| 43 | `Child Support` | `=E21` |
| 44 | `Loan` | `=E24` |
| 45 | `Medical Bills` | `=SUM(D15,G15, J15,M15)` |
| 46 | `Client Share` | `=E37-E38-E41-E45-E39-E43-E44` |
| 48 | `Case Expenses Law Firm` | typed (0) |
| 49 | `Case Expenses from Referring Attorney` | typed |
| 52 | `Total` | `=SUM(E48:E49)` |

## Template checks (flag each one that applies; do not fix silently)

1. **Proposed Amount ignores the Reduction cell.** G is `E*0.3` whatever F says. When the reduction is not 70%, change G for that row to `=E3*(1-F3)` (and the same for J with I, M with L) and say so in the review note.
2. **Medical Bills includes Patient Paid.** E45 adds D15, money the client has already paid; deducting it again lowers the client's share. Keep the formula, but whenever D15 is not 0 (or G15 includes an unprotected bill the client has not directed the firm to pay), mark E45 and E46 not to be relied on until the attorney reviews them, and give the corrected Medical Bills (only the payments the settlement will make) and the corrected Client Share in the review note. Never deduct Patient Paid itself. A documented duty to repay whoever funded a payment (a funding advance, or a payer's reimbursement claim) is a separate obligation: deduct it once, on its own line (Loan for a funding payoff, the payer's claim-based Proposed Amount in J or M), never through Patient Paid.
3. **The referring attorney's share is deducted on top of the fee.** E46 subtracts E39 as well as E38. Where the referral share is paid out of the firm's fee, E39 must stay 0 in this sheet or E46 must not subtract it. Confirm against the fee-sharing agreement.
4. **Case Expenses is typed, not linked.** E41 should equal E52 (firm plus referring attorney expenses). Link it (`=E52`) or reconcile the two and note it.
5. **Proposed payer payments assume the claim equals the payment.** J is `H*1` and M is `K*1`, but a payer's reimbursement claim can differ from what it paid (the CPRC ch. 140 limit, Medicare's procurement-cost reduction under 42 CFR § 411.37, the payer's own final figure). When it does, keep H and K as payments, type the claim-based payment in J (or `=<claim>*(1-I3)`, the Lien Reduction) or M (or `=<claim>*(1-L3)`, Reduction2), and say so in the review note.

Also check the fee label against the formula (a `Fees (40%)` label with `*0.33` is an error).

## Related firm sheets (other skills)

- `Reduction Requests` template: `HCP | CPT Codes | Original Price | Patient Paid | Insurance/Lien | Adjustment | Medicare/Medicad | Amount Owed | Reduction | Proposed Amount | Reduction Notes` (ef-liens-and-reductions).
- `Final Distribution Spreadsheet`: `Entity | Type (Client, Ref Attn, Vendor, Expert, Medical, Lien Holder) | Apprvd Date | $ Amount | $ Refund | Paid Date | Payment Method (Check | Wire | CC) | Payment Details | Tracking | Notes` (ef-settlement-distribution).

Layouts found across the firm's matters (header rows of 769 damages-type sheets): the full template above (262), the same without the lien and Medicare columns (301), a reduction-request layout (100), the CPT-code layout (75) and a final-accounting layout (16). A new sheet uses the full template. An update keeps whichever layout the firm's sheet has; where it lacks a column (the lien and Medicare columns in the shorter layout), the figure goes in Notes and Open items, not in a new column. Whenever the sheet's Paid/Incurred leaves a documented payment out, whether for a missing column or because its formula skips a column that holds one, the review note gives the reconciled Paid/Incurred and marks the sheet's totals not to be relied on until the attorney reviews them (SKILL.md, Playbook).
