# Economic damages playbook

The firm's rules for its Economic Damages spreadsheet and the economic part of its damage model, from the template, the main case workbook's checklists, the Settlement SOP and the firm's disclosures. Written as rules. Law is in `authorities.md`; anything marked `[UNVERIFIED]` there is not relied on until checked.

## Where the figures come from

Map each provider's figures to the template from the provider's own documents. The firm's billing-records affidavit (ef-18001-affidavits) asks the custodian for exactly this breakdown, so use it when it is signed:

| Billing affidavit line | Template column |
|---|---|
| a. total amount charged | Original Price (C) |
| b. total paid by private insurer | Insurance/Lien (H) |
| c. total paid by Medicare/Medicaid | Medicare/Medicaid (K) |
| d. total paid by the client or on the client's behalf, other than the payments in b and c | Patient Paid (D) |
| e. total written off or charged off | not recoverable; record in Notes/EOB Varriance |
| f. total presently outstanding that the provider may collect | Amount Owed (E) |
| g. total paid plus total outstanding | check figure: D + E + H + K |

Without an affidavit, use the itemized statement and ledger and the insurer's EOBs. Each payment counts once, as a positive amount, in the column of whoever paid it, even when the ledger prints it as a credit. Adjustments and write-offs go in Notes/EOB Varriance. The payer's lien or subrogation letter states its reimbursement claim, which is not a payment: record it in Notes (template check 5). A figure with no document stays 0 and goes to Open items.

## Paid or incurred

- Recovery of past medical expenses is limited to what was actually paid or incurred by or on behalf of the client (CPRC § 41.0105; Haygood v. De Escabedo). Only recoverable expenses are admissible at trial; a bill that shows non-recoverable charges must be redacted or explained (CPRC § 18.002(b-2)).
- The template's `Paid/Incurred` (B17) is the past-medical figure for the damage model, disclosures and demands. Original Price (C15) is never presented as the client's medical damages.
- § 41.0105 caps recovery at what was paid or incurred; it does not make an amount recoverable because it appears on the sheet. Whether each expense is recoverable is the attorney's call. Settlement reductions and payers' reimbursement claims never change Paid/Incurred.
- An uninsured client or an LOP provider: the full amount owed is "incurred", but the defense may discover the provider's negotiated rates and costs to attack reasonableness (In re North Cypress; In re K & L Auto Crushers). Note LOP providers in Notes so the attorney can weigh that risk.

## Reductions (settlement only)

- The proposed amounts (G, J, M) are what the firm will ask payees to accept at settlement. They never change Paid/Incurred.
- **Amount Owed:** the firm's opening request is a 70% reduction (Settlement SOP: "70% reduction request is typical"). Across the firm's sheets the Reduction cell is 0.7 in 1,225 rows; other values used are 0.5 (102), 0.6 (80), 0.8 (54) and 0.4 (34). For providers that charge exorbitant amounts, run the CPT codes for the procedures and make a request from them (ef-liens-and-reductions).
- **Insurance/Lien:** the column holds what the plan paid; the plan's reimbursement claim is recorded in Notes, and the proposed payment (J) follows the claim, not the column (template check 5). The template proposes full payment (`*1`) until there is a basis to reduce. Texas limits most health-plan subrogation recoveries when the client has a lawyer (CPRC ch. 140: the lesser of half the gross recovery less fees and costs, or the benefits paid less fees and costs). A self-funded ERISA plan may claim it is not bound by Texas law `[UNVERIFIED]`: get the plan documents.
- **Medicare/Medicaid:** full payment until the final demand. Medicare reduces its recovery for the costs of procuring the settlement (42 CFR § 411.37). Medicaid's recovery is limited to what it paid (Tex. Hum. Res. Code § 32.033(e)). Never close a file on a conditional-payment figure.
- **Hospital and EMS liens** (Tex. Prop. Code ch. 55) secure the provider's own balance, which is already in Amount Owed. Record the lien (filed or not, amount, date) in Notes; do not add it again in Insurance/Lien. A hospital lien is capped by statute (Prop. Code § 55.004).
- **Child support:** arrears attach as a lien to a personal-injury settlement or award (Fam. Code § 157.317). The template's default is a 20% reduction request (`*0.8`); a figure goes in only from the child-support agency's or obligee's payoff.
- **Loans:** litigation-funding advances, from the funding agreement (FA) and a current payoff letter. The template's default is a 20% reduction request.

## Other economic losses (Client Evidence Checklist)

The main case workbook's Client Evidence Checklist names the categories the firm proves, each tracked with `Date Requested | Date Rx'd | Bates Beg. | Bates End | Date Prod. To Def. | Date Prod. To Expert | Disclosed | Notes/Analysis`:

- **Lost earning capacity / lost wages:** tax returns (W-2 and returns), Social Security earnings, pay stubs, bank statements.
- **Education records:** high school, college, graduate studies, trade schooling, certifications, honours.
- **Employment records:** jobs with years begun and ended and why; positions, dates and pay; commendations.
- **Loss of other economic benefits:** employment contract (fringe benefits and wage), employee benefits, pension, IRA / 401(k).
- **Loss of household services:** childcare and elder care the client performed; loss of financial support to a parent, child or spouse.
- **Death (economic):** death expenses; funeral and burial expenses, kept separate for the survival action and the wrongful-death action.
- Loss of consortium and exemplary damages are tracked on the same sheet but are not economic damages; they are not entered in this spreadsheet.

Rules:

- **Wage loss in the spreadsheet** is the documented figure with its basis (period, rate, source). For trial, lost earnings and earning capacity must be proved as a net loss after federal income tax (CPRC § 18.091); say whether the figure is gross or net.
- **Property damage** is the repair invoice or total-loss value plus documented loss of use and out-of-pocket; one line per item in Notes when there is more than one.
- **Future medical expenses** are not in this template. The firm discloses them as left to the jury's discretion based on the nature of the injuries and past treatment and expenses, with the life care planner or treating physicians giving the figures when retained. Track them in the review note, not in a cell.

## The settlement roll-up

- Use it only for an actual offer or settlement the attorney gives you. The Settlement SOP's settlement spreadsheet takes: settlement amount, referring attorney fees (set percentage), case expenses, referring attorney case expenses, anticipated reduced medical expenses, loans and funding, child support, Medicare or other subrogation interests.
- Fee: the rate in the client's signed fee contract. The template's label and formula say 33%; the firm's sheets also use 40% and 45%. Change both together.
- Referring attorney: the share in the fee-sharing agreement. A referral fee is normally divided out of the attorney's fee, not charged to the client on top `[UNVERIFIED: Tex. Disciplinary R. Prof'l Conduct 1.04(f)]`; see template check 3.
- Case expenses: from the invoices and the referring attorney's final expense statement; the case expense spreadsheet (`00 - Case Expenses & Invoices`) indexes them but is not the source.
- The roll-up is a planning figure. The client's settlement distribution statement is built by ef-settlement-distribution from approved figures only.

## Disclosures: amount and method of economic damages

The firm answers TRCP 194.2(b)(4) with: the elements in the live petition; a computation to date (medical expenses to date, then each other category, "Will Supplement" where not yet known: medical expenses in the future, past and future lost earning capacity, loss of services in the past and future); that economic damages are computed by addition and by the methodologies experts in their fields reasonably rely on, through expert and lay testimony under the scheduling order; and that some elements (future medical expenses, earning capacity) are left to the jury's discretion on the evidence. Supplement it whenever the Paid/Incurred figure changes (TRCP 193.5) and before the expert designation deadline. `templates/damages-disclosure.md` holds the shape.
