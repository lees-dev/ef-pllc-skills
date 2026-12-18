DRAFT - FOR ATTORNEY REVIEW - ef-case-intake v0.2.0

<!-- Two documents for a referred case. The consent is signed BEFORE the association (Rule 1.04(f)(2)). File names: MTD-YY.MM.DD CTA; {{REFERRING_ATTORNEY}} and MTD-YY.MM.DD Ltr; {{REFERRING_ATTORNEY}} (Thank You & Fee Arrangement). A Spanish consent exists in the firm's Forms. Delete comments before review. -->

## Document 1: Consent to associate counsel (structure of the firm's form)

{{FIRM_NAME}}

Privileged - Attorney-Client Communication

CONSENT TO ASSOCIATE COUNSEL

Client understands and is advised that this case has been referred to {{FIRM_NAME}}.

Client agrees to the association of {{FIRM_NAME}} ("EF") and {{REFERRING_FIRM}} ("Referring Attorney") in handling this case. Client agrees and understands that:

1. **Joint Responsibility.** EF and Referring Attorney assume joint responsibility for representing Client for the incident of {{DATE_OF_INCIDENT}} ("joint responsibility" as defined in Rule 1.04 of the Texas Disciplinary Rules of Professional Conduct);

2. **Fee Division.** If a recovery is made for Client, the total attorneys' fees will be divided {{EF_PERCENT}} percent to EF and {{REF_PERCENT}} percent to Referring Attorney. The fee paid to EF or to Referring Attorney will not increase the total fee owed by Client; and

3. **Consent to Use AI.** {{FIRM_FORM_AI_PARAGRAPH}}

4. **Explanation.** Apart from the consent to use AI, this consent does not change any term of the attorney-client agreement between Referring Attorney and Client; it explains how responsibility and fees are divided between EF and Referring Attorney.

Client's signature below shows Client's understanding of and consent to the co-counsel arrangement and to the division of fees to be paid if there is a recovery.

CLIENT SIGNATURE: ______________________  Date: __________

REFERRING ATTORNEY: ____________________  Date: __________

{{FIRM_NAME}}: _________________________  Date: __________

<!-- Rule 1.04(f) check before it goes to the client:
  [ ] every lawyer or firm sharing the fee is named
  [ ] the basis is stated (joint responsibility, or proportion of services and how measured)
  [ ] each firm's share is stated and the shares total 100 percent
  [ ] the client's total fee does not increase
  [ ] signed before the association
  [ ] more than two firms: each one named with its share -->

## Document 2: Thank-you letter and fee arrangement to the referring attorney

<!-- No firm exemplar of this letter was found; this structure follows the Case Checklist row, Rule 1.04(f) and the Settlement SOP. The attorney approves the wording. -->

{{FIRM_LETTERHEAD}}

{{LETTER_DATE}}

Via E-Mail: {{EMAIL}}

{{REFERRING_ATTORNEY}}
{{REFERRING_FIRM}}
{{ADDRESS}}

Re:   {{CLIENT_NAME}}; incident of {{DATE_OF_INCIDENT}}

Dear {{NAME}}:

Thank you for referring {{CLIENT_NAME}} to us. We are glad to work with you on this case.

As set out in the Consent to Associate Counsel {{CLIENT_NAME}} signed on {{DATE}}, our firms share joint responsibility for the representation, and the total attorneys' fees on any recovery will be divided {{EF_PERCENT}} percent to this firm and {{REF_PERCENT}} percent to your firm, without increasing the client's total fee. A copy is enclosed.

To get the case moving, please send us:

1. Your complete file, including the client's documents, photographs, correspondence and any insurance information;
2. Any letters of representation or notices you have already sent, and any replies;
3. A list of your case expenses to date, with receipts, so we can account for them at the end of the case.

We will keep you informed of significant developments {{by FREQUENCY / at each milestone}}. Please call me with anything you learn about the client or the case.

Thank you again for your trust.

Sincerely,

{{ATTORNEY_SIGNATURE_BLOCK}}

Enclosure: Consent to Associate Counsel

---

## Open items for attorney review

- [ ] Split and basis agreed with the referring attorney (and any fee sharing agreement between the firms matches)
- [ ] Consent signed before the association; date: {{ }}
- [ ] Referring attorney's file and expense list requested; record the split and expenses in the intake memo, for the Final Accounting workbook's referring-attorney sheet (`ef-settlement-distribution`)
- [ ] Update schedule promised to the referring attorney
