DRAFT - FOR ATTORNEY REVIEW - ef-settlement-distribution v0.2.0

# Client Settlement Packet - {{CLIENT}}

Order of the packet: 1. Settlement Overview; 2. Settlement Distribution Statement (signed and notarized); 3. Settlement Case Expenses; then the cover sheets with their attachments (Case Expenses, Client Advances, Protected Bills, Unprotected Bills). Every amount ties to the settlement spreadsheet and to a source document in the file.

File names: `MTD-YY.MM.DD Settlement Statement; Overview [{{CLIENT}}]`, `MTD-YY.MM.DD Settlement Statement; Distribution Statement [{{CLIENT}}]`, `MTD-YY.MM.DD Settlement Statement; Case Expenses [{{CLIENT}}]`.

---

## 1. Settlement Overview

{{FIRM_NAME}}

Settlement Statement

Client: {{CLIENT}}            Date Closed: {{DATE}}
Case Number: {{EF_CASE_NO}}
Co-Counsel: {{CO_COUNSEL or none}}

| | | |
|---|---|---|
| Settlement | | {{AMOUNT}} |
| Attorneys' Fees | | -{{AMOUNT}} |
| | EF PLLC | {{AMOUNT}} |
| | {{CO_COUNSEL / REFERRING FIRM}} | {{AMOUNT}} |
| Case Expenses | | -{{AMOUNT}} |
| | EF PLLC [Community] | {{AMOUNT}} |
| | EF PLLC [Individual] | {{AMOUNT}} |
| | {{OTHER FIRM}} | {{AMOUNT}} |
| Court Costs | | included in case expenses |
| Cash Advances | {{FUNDING_COMPANY}} | -{{AMOUNT}} |
| Guaranteed Bills | | -{{AMOUNT}} |
| Medical Expenses (protected bills, plus each unprotected bill paid at the client's direction; a bill left as the client's responsibility is not included) | | {{AMOUNT}} |
| Net to Client | | {{AMOUNT}} |

I acknowledge the receipt of ________________ in full and final settlement of my case.

_____________________________   Date: __________
{{CLIENT}}, Client

---

## 2. Settlement Distribution Statement (SDS)

{{CLIENT}}

SETTLEMENT STATEMENT

{{CLIENT}} v. {{DEFENDANT(S)}}        Attorney: {{ATTORNEY}}        Case Number: {{EF_CASE_NO}}

SETTLEMENT BREAKDOWN

| | |
|---|---|
| Settlement: | {{AMOUNT}} |
| Attorney's Fees: | {{AMOUNT}} |
| Case Expenses: | {{AMOUNT}} |
| NET RECOVERY TO CLIENT: | {{AMOUNT}} |

Protected Bills - Liens/LOPs:

| Payee | Approved amount |
|---|---|
| {{PROVIDER_OR_LIENHOLDER}} | {{AMOUNT}} (or "--" if written off) |

Unprotected Bills (1):

| Payee | Amount |
|---|---|
| {{PROVIDER}} | {{AMOUNT}} paid from the settlement at the client's direction of {{DATE}} (included in Balance to Medical Expenses) |
| {{PROVIDER}} | {{AMOUNT}} client responsibility, not paid from the settlement |
| or: None | |

Each unprotected bill appears once, on one of the two rows: paid at the client's direction, or client responsibility.

| | |
|---|---|
| BALANCE TO MEDICAL EXPENSES (total of protected and guaranteed bills paid, plus any unprotected bill paid at the client's direction): | {{AMOUNT}} |
| Cash Advances: {{FUNDING_COMPANY}} | {{AMOUNT}} |
| Child Support: {{PAYEE}} | {{AMOUNT}} |
| TOTAL CLIENT RECOVERY: | {{AMOUNT}} |
| Partial Settlement Paid ({{DATE}}): | -{{AMOUNT}} |
| BALANCE TO CLIENT RECOVERY: | {{AMOUNT}} |

(1) Unprotected bills are bills not protected by a lien or a contractual obligation to repay within the lawsuit. They are the client's responsibility to resolve unless the client directs the attorney to resolve them on the client's behalf.

Acknowledgments (the firm's standard terms, in plain words):

1. I have read this Settlement Statement. I approve the settlement and the payment or withholding of each amount listed above.
2. {{IF NO OTHER CLAIM REMAINS: I understand that this settlement ends my claims for the injuries I sustained in the incident on or about {{DOI}}, and I will not receive any more money from the parties released.}} {{IF ANOTHER CLAIM REMAINS (UM/UIM, PIP, another defendant): This settlement resolves my claims against {{RELEASED PARTIES}} only; my claim against {{REMAINING}} continues.}}
3. Any outstanding medical bills for treatment of this incident that are not listed above remain my responsibility. {{FIRM_NAME}} {{and CO_COUNSEL}} apportioned the settlement as I requested.
4. My attorney will not pay any medical bill out of the settlement other than those listed on this statement. If more medical bills arrive after the settlement is final and the funds are disbursed, I am responsible for paying them.
5. I SPECIFICALLY RELEASE MY ATTORNEYS FROM PAYING ANY MEDICAL BILL NOT LISTED AND WITHHELD ON THIS SETTLEMENT STATEMENT.
6. If my health insurance, workers' compensation, Medicaid or Medicare paid my medical bills or other benefits, they may have a right to be repaid from my recovery, to the extent the law and their contract allow. I will pay any valid claim as finally resolved, and my attorneys will contest any claim that is invalid or excessive (for example, a claim limited by CPRC Chapter 140 or waived by the payor). If I am told later of a valid interest, I will pay it and indemnify my attorneys against it. If more lien notices or bills arrive after the settlement is final and the funds are disbursed, I am responsible for paying all liens.

ACCEPTED AND APPROVED:

_____________________________          _______________
{{CLIENT}}                                    Date

STATE OF TEXAS        §
COUNTY OF {{COUNTY}}  §

ACKNOWLEDGED and SUBSCRIBED before me, the undersigned Notary Public, on this ___ day of __________, 20__, to certify which witness my hand and seal of office.

_____________________________
Notary Public in and for the State of Texas
My Commission Expires: __________

(Several clients: one signature and jurat block per client. Each client's statement shows only that client's protected and unprotected bills, plus the Global balance line and any family-settlement-agreement percentages.)

---

## 3. Settlement Case Expenses

Case Expenses & Court Costs

| Expense Entity/Description | Check | Account | Attn | Amount |
|---|---|---|---|---|
| {{VENDOR / COURT / EXPERT}}: {{DESCRIPTION}} | {{CHECK_NO}} | {{ACCOUNT}} | {{ATTY}} | {{AMOUNT}} |
| Subtotal Case Expenses | | | | {{AMOUNT}} |
| (Several clients) Split | | | | {{AMOUNT}} |

Guaranteed Bills & Liens

| Payee | | | | Amount |
|---|---|---|---|---|
| {{PAYEE}} | | | | {{AMOUNT}} |
| Subtotal Guaranteed Bills | | | | {{AMOUNT}} |

Unprotected Bills Paid at the Client's Direction

| Payee | | | | Amount |
|---|---|---|---|---|
| {{PAYEE}} (paid at the client's direction of {{DATE}}) | | | | {{AMOUNT}} |
| Subtotal Unprotected Bills Paid | | | | {{AMOUNT}} |

Unprotected bills that remain the client's responsibility (not paid from the settlement and not in Total Expenses): {{PAYEE}} {{AMOUNT}}, or None. A bill paid at the client's direction is not listed here.

Advances

| Payee | | | | Amount |
|---|---|---|---|---|
| {{FUNDING_COMPANY / ADVANCE}} | | | | {{AMOUNT}} |
| Subtotal Advances | | | | {{AMOUNT}} |

Total Expenses: {{AMOUNT}}

---

## 4. Cover sheets

One page each, titled: Case Expenses | Client Advances | Protected Bills | Unprotected Bills. Each lists what is attached behind it (invoices, payoff letters, approved reduction requests, bills).

---

## Open items for attorney review

- {{ANY LINE THAT IS STILL AN ESTIMATE}}
- {{ANY BILL WHOSE CATEGORY (protected / guaranteed / unprotected) IS UNCLEAR}}
- {{TRANSLATION NEEDED?}}
- {{NOTARY ARRANGEMENT}}
