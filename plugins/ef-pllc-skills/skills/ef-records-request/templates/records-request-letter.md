DRAFT - FOR ATTORNEY REVIEW - ef-records-request v0.2.0

# Records request letter (with affidavits)

File name: `MTD-YY.MM.DD Records Request w Affidavit (M, B, R); {{PROVIDER}}`. Letterhead, delivery line and signature block per ef-house-style. One letter per billing provider.

```
{{DATE}}

Via {{Facsimile / Email / Portal / Certified Mail}}: {{FAX / EMAIL}}

{{PROVIDER}}
Attention: Custodian of Records
{{RECORDS ADDRESS}}

Re:   Request medical, billing and radiology records from {{START_DATE}} to present.
      Patient: {{CLIENT FULL NAME}}
      DOB: {{DOB}}
      SSN: XXX-XX-{{LAST4}}

Dear Custodian:

This firm represents {{CLIENT}}, who received treatment at your facility. Please
provide us with copies of any and all medical, billing and radiology records for
any and all services rendered from {{START_DATE}} to the present, including:

  - the complete medical record (not an abstract), including notes, orders,
    test results, reports and correspondence;
  - the itemized billing statement showing each service with its CPT code,
    date, charge, payments, adjustments and current balance; and
  - all radiology reports and the images themselves (CD, flash drive or a
    secure share link).

We have enclosed a medical authorization allowing you to release this
information to us, as well as a medical affidavit, a billing affidavit and a
radiology affidavit for signature by the individual preparing these records.
Please return the signed affidavits with the records.

Under Section 241.154 of the Texas Health and Safety Code (House Bill 4029), if
the requested records are kept electronically and the requesting party asks for
delivery in a digital or electronic medium, including electronic mail, the fee
may not exceed the statutory retrieval or processing fee plus the actual cost of
delivery. We request that the records be delivered to us in a digital or
electronic medium only if the fee for an electronic copy does not exceed the fee
for a paper copy. If a fee is due, please send an itemized invoice before
copying.

If you have any questions or need further information, please contact
{{STAFF NAME}} at {{PHONE}} or {{EMAIL}}.

Thank you in advance for your assistance in this matter.

{{SIGNATURE BLOCK per ef-house-style}}

Enclosures: HIPAA, Medical, Billing, and Radiology Affidavits
```

Variants:

- **Billing only** (e.g. a provider whose records are already in): `Re: Request billing records ...`, file name `(B)`, enclose HIPAA and Billing Affidavit.
- **Medical and billing, no imaging:** `(M, B)`, drop the radiology bullet and affidavit.
- **Update / re-order** while treating: `Re: Request updated medical, billing and radiology records from {{LAST_DATE_RECEIVED}} to present.` Same enclosures (new affidavits for the new dates).
- **Follow-up:** `Re: Second request ...`, cite the first request's date and channel, and ask for a date by which the records will be sent.

Notes:

- `{{START_DATE}}` is the date of injury unless the attorney sets an earlier date for prior records.
- Section 241.154 binds hospitals. For a physician's office, keep the electronic-delivery request but do not cite the section as binding; physician fees follow Texas Medical Board rule.
- Send the date of birth only to the provider (it identifies the chart); never in anything filed (TRCP 21c).

## Open items for attorney review

- Date range, if earlier than the date of injury.
- Any fee invoice above the statutory amounts.
- Providers that refuse the firm's authorization and require their own form.
