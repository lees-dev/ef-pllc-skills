DRAFT - FOR ATTORNEY REVIEW - ef-liens-and-reductions v0.2.0

Two letters: (A) a health plan under CPRC Chapter 140, (B) a workers' compensation carrier that waived subrogation. Confirm the plan type or the waiver from documents before choosing one. A self-funded ERISA plan is not a Chapter 140 plan; use (A) only as a negotiation letter for it and remove the statutory demand.

---

## A. Health plan: Chapter 140 calculation

File name: `MTD-YY.MM.DD Ltr to {{PLAN}} (Subro); {{CLIENT}} - Chapter 140 Calculation`

{{FIRM_LETTERHEAD}}

{{DATE}}

{{PLAN_OR_RECOVERY_VENDOR}}
{{ADDRESS}}
Via Facsimile / Email: {{CONTACT}}

Re: Our Client: {{CLIENT_NAME}} | Member ID: {{MEMBER_ID}} | Date of Incident: {{DOI}} | Your Reference: {{CLAIM_REF}}

Dear {{CONTACT_NAME}}:

Thank you for the subrogation itemization dated {{ITEMIZATION_DATE}}. This letter tells you that our client's claim has resolved and gives you the documents and the calculation of the reduced subrogation interest that may be repaid from the settlement.

Our client's gross recovery is {{GROSS}}. {{IF_LIMITS: The responsible parties' liability coverage was {{LIMITS}}, and there is no other coverage or responsible party, so {{GROSS}} is the total gross recovery.}} Attached as Exhibit A is {{the release / the settlement agreement}}. Attached as Exhibit B are the invoices for the case expenses and costs, which total {{EXPENSES}}. Attached as Exhibit C is Chapter 140 of the Texas Civil Practice and Remedies Code.

<!-- Before filling the fee lines, establish the fee basis under section 140.007 and record it in Open items: (a) a fee agreed between the firm and the plan, if the plan's interest is not actively represented by an attorney; (b) absent an agreement, a reasonable fee the court awards, not to exceed one-third of the plan's recovery; or (c) if the plan's own attorney actively participated in obtaining the recovery, a fee the court awards and apportions between the attorneys. One-third is a ceiling, not an automatic fee. If no agreement or award exists yet, the one-third figure is the firm's proposal and the letter says so. -->

Chapter 140 applies to your plan because {{REASON: insured plan / self-funded non-ERISA plan; source}}. Under section 140.005(c), the plan's share is the lesser of:

| Line | (c)(1) one-half of the gross recovery | (c)(2) total cost of benefits paid |
|---|---|---|
| Starting amount | one-half of {{GROSS}} = {{HALF_GROSS}} | benefits paid as of the last itemization = {{BENEFITS}} |
| Less attorney's fees under 140.007 ({{FEE_BASIS: the agreed fee of {{RATE}} / the court-awarded fee / proposed: one-third, the most section 140.007(b) allows}}) | ({{FEE_1}}) | ({{FEE_2}}) |
| Less pro rata share of expenses under 140.007 (starting amount / gross recovery x total expenses) | ({{EXP_1}}) | ({{EXP_2}}) |
| Total | {{TOTAL_1}} | {{TOTAL_2}} |

The lesser amount is {{LESSER}}. {{IF_AGREED_OR_AWARDED: With the fee {{agreed / awarded}} under section 140.007, that is the plan's share under section 140.005(c).}} {{IF_PROPOSED: We propose a fee of one-third, the most section 140.007(b) allows absent agreement; on that basis the plan's share under section 140.005(c) is {{LESSER}}. Please tell us if you agree to that fee.}} {{IF_FIRST_PARTY: The plan may not recover from our client's own UM/UIM or MedPay benefits, for which our client paid the premiums (section 140.008).}}

The firm is ready to pay {{LESSER}} once you have reviewed the exhibits and checked our calculation. Please confirm in writing that you accept {{LESSER}} in full satisfaction of the plan's interest, with payment instructions and a W-9. If you disagree, please send a written explanation of your calculation and how you arrived at it. The disputed amount will stay in our trust account until this is resolved.

{{SIGNATURE_BLOCK}}

Enclosures: Exhibit A ({{RELEASE / AGREEMENT}}); Exhibit B (case expense invoices); Exhibit C (CPRC Chapter 140)

---

## B. Workers' compensation carrier: waiver of subrogation

File name: `MTD-YY.MM.DD Ltr to {{CARRIER}} (Subro); {{CLIENT}} - Waiver of Subrogation`

{{FIRM_LETTERHEAD}}

{{DATE}}

{{CARRIER_OR_TPA}}
{{ADDRESS}}
Via Facsimile / Email: {{CONTACT}}

Re: {{STYLE_AND_CAUSE_NO}} | Employee: {{CLIENT_NAME}} | Claim No.: {{WC_CLAIM_NO}} | Date of Injury: {{DOI}}

Dear {{CONTACT_NAME}}:

This follows our calls and emails asking you to confirm that {{CARRIER}} is not asserting a lien on any recovery our client makes on the claims in the above lawsuit. For the reasons below, the carrier has no valid lien, because it agreed by contract to waive its right of subrogation.

1. On the date of injury our client worked for {{EMPLOYER}}, which {{CARRIER}} insured under a workers' compensation policy in effect that day. The declarations page and the relevant policy pages are attached.
2. The declarations page shows that the employer paid an additional premium for a waiver-of-subrogation endorsement. The endorsement waives the carrier's right of recovery against the persons or organizations shown in its schedule ({{SCHEDULE_WORDING}}).
3. The schedule reaches {{DEFENDANT}} because {{the employer's contract with the defendant (attached, relevant sections) required the waiver / the defendant is named}}.
4. Texas courts enforce these waivers, and a waiver of subrogation also waives reimbursement from the employee's recovery and future credits: Wausau Underwriters Ins. Co. v. Wedel (Tex. 2018); Hartford Accident & Indemnity Co. v. Buckland, 882 S.W.2d 440 (Tex. App.—Dallas 1994, writ denied) [UNVERIFIED]; American Risk Funding Ins. Co. v. Lambert, 59 S.W.3d 254 (Tex. App.—Corpus Christi 2001, pet. denied) [UNVERIFIED].

If {{CARRIER}} disagrees that it waived subrogation, please tell me immediately and give the legal and factual basis for its position. Otherwise, please confirm in writing that it asserts no lien or credit against any recovery by our client in this lawsuit.

{{SIGNATURE_BLOCK}}

Enclosures: declarations page and endorsement; contract excerpts

---

Open items for attorney review:
- Plan type proof (insured, self-funded, ERISA) or the endorsement and contract that create the waiver.
- The fee and expense figures used, from the fee contract and the expense invoices (not the case expense spreadsheet alone).
- Whether the employer's responsibility share (Labor Code 417.001(b)) or an advance against future benefits (417.002) affects the WC numbers if the waiver fails.
- Citations still [UNVERIFIED]; run `ef-citation-check` before sending.
