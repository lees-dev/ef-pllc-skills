DRAFT - FOR ATTORNEY REVIEW - ef-letter-of-representation v0.2.0

<!-- File name: MTD-YY.MM.DD LOR; {{CLIENT_CARRIER}} (PIP & UM). Send to the carrier on the client's own policy, and to the carrier of the vehicle the client occupied if different. Delete comments before review. -->

{{FIRM_LETTERHEAD}}

{{LETTER_DATE}}

Via Facsimile: {{FAX}}
Via E-Mail: {{EMAIL}}

{{CARRIER_NAME}}
Attention: {{ADJUSTER_NAME | Claims Department}}
{{ADDRESS}}

Re:   Notice of Claim, Request for Insurance Declarations Page, Applicable PIP Forms, and Permission to Settle
      Your Insured:      {{NAMED_INSURED}}
      Our Client:        {{CLIENT_NAME}}
      Policy No.:        {{POLICY_NUMBER | unknown}}
      Claim No.:         {{CLAIM_NUMBER | unknown}}
      Date of Incident:  {{DATE_OF_INCIDENT}}

Dear {{ADJUSTER_NAME | Sir or Madam}}:

This firm represents {{CLIENT_NAME}} for injuries and damages from the incident above. Please direct all communications about this claim to me.

If applicable, we will make a claim for Uninsured/Underinsured Motorist (UM/UIM) benefits and for Personal Injury Protection (PIP) benefits for our client. Please send us:

1. A certified copy of the automobile policy in effect on the date of the incident, including the declarations page;
2. Every form needed to make the PIP and UM/UIM claims; and
3. If you contend that PIP or UM/UIM coverage was rejected under the policy, the signed rejection forms.

Please also give us written permission to settle with the at-fault driver's liability carrier for its policy limits, and to file suit against the at-fault driver if a policy-limits settlement cannot be reached. If you withhold either permission, please explain why in writing. If any other policy provision requires your approval for our client to pursue all legal rights, please tell me now.

We do not allow our clients to give recorded statements before litigation. Any HIPAA authorization you hold that allows you to speak with our client's health care providers is revoked; please do not contact our client's providers or health insurers. Neither our client nor this firm authorizes direct payment to any provider or lienholder; all bills are to be negotiated through this office.

We will forward medical bills and supporting records for the PIP claim as we receive them.

Thank you for your prompt attention to this matter.

Sincerely,

{{ATTORNEY_SIGNATURE_BLOCK}}

---

## Open items for attorney review

- [ ] Policy, named insured and carrier confirmed from: {{DEC_PAGE | questionnaire | other}}
- [ ] Is the client the named insured, a household member, or an occupant of another's vehicle? {{ }}
- [ ] Health insurer, Medicare or Medicaid notices handled in the lien work (ef-liens-and-reductions)
- [ ] Calendar: PIP payment due 30 days after each proof of claim is received; follow-up for the declarations page and rejection forms
