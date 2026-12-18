DRAFT - FOR ATTORNEY REVIEW - ef-liens-and-reductions v0.2.0

File name: `MTD-YY.MM.DD OFFER. RR. {{PROVIDER}}. {{CLIENT}} [{{BILLED}}] - {{OFFER}}`

---

{{FIRM_LETTERHEAD}}

{{DATE}}

{{PROVIDER_OR_ACCOUNT_HOLDER}}
Attn: {{REDUCTION_CONTACT}} (optional)
{{ADDRESS}}
Via Facsimile: {{FAX}} / Via Email: {{EMAIL}}

Re: Final Accounting
Our Client: {{CLIENT_NAME}}
DOB: {{DOB}}
Date of Incident: {{DOI}}
Bill Amount: {{BILLED_BALANCE}}
Offer: {{OFFER_AMOUNT}}

To Whom it May Concern:

Please be advised that we have settled the matter arising from the above referenced incident. {{IF_LOW_SETTLEMENT: Because the settlement was lower than expected, we ask you to reduce your bill so that our client receives a fair share of the recovery.}}

We are asking for confirmation of your outstanding balance of {{BILLED_BALANCE}}. Please accept {{OFFER_AMOUNT}} as full and final payment of the above account.

{{OPTIONAL_REASONS: one short paragraph per reason that applies, each with its source:
- the letter of protection dated {{LOP_DATE}} covers the usual, reasonable and necessary charges related to the incident, and is paid from the recovery after attorney's fees and expenses;
- the charges for CPT {{CODES}} exceed {{BENCHMARK}} by {{MULTIPLE}} (table attached);
- the account should have been billed to {{PLAN}}, which would have paid {{AMOUNT}};
- our client paid fees and expenses of {{PCT}}% of the recovery to create the fund from which this bill is paid.}}

If you are agreeable to discounting your outstanding bill and accepting the reduced amount, please confirm the amount of {{OFFER_AMOUNT}} in full and final compromised settlement of the balance due by signing below, providing check drafting and mailing instructions, and returning this letter to my office by email at {{FIRM_EMAIL}} or by fax at {{FIRM_FAX}}.

Thank you for your attention to this matter. Your cooperation and assistance are greatly appreciated.

{{SIGNATURE_BLOCK}}

---

AGREED to accept the amount of ________________ in full and final settlement of the outstanding balance owed by {{CLIENT_NAME}}.

Please make the check payable to ________________________________,

and mail to ________________________________.

Our tax identification number is ________________.

_____________________________          _______________
{{PROVIDER}} (authorized representative)          Date

Printed name and title: ________________________

---

Variant for a counteroffer: same letter, Re line "Reduction Request", the provider's counter stated, the firm's new figure as the Offer, file name `MTD-YY.MM.DD COUNTER. RR. ...`.

Variant before settlement (pre-settlement reduction request): replace the first paragraph with a short statement that the firm is trying to resolve the claim without litigation, that litigation would delay any payment and make the outcome uncertain, and that a reduction now lets the client resolve the case and pay every provider. Keep the same acceptance block and add a response date ({{N}} days).

Open items for attorney review:
- {{OFFER AMOUNT AND REASONS TO APPROVE}}
- {{WHO HOLDS THE ACCOUNT (provider, billing company, funding company) CONFIRMED?}}
- {{ANY CITATION OR BENCHMARK STILL [UNVERIFIED]}}
