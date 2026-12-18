DRAFT - FOR ATTORNEY REVIEW - ef-records-request v0.2.0

# HIPAA (EF) authorization: structure and element check

File name of the form you fill: `MTD-YY.MM.DD HIPAA (EF); {{LAST}}, {{FIRST}}`. The form the client signs and returns is saved by staff without the prefix.

The firm's authorization is a numbered form titled "Authorization for the Disclosure of Protected Health Information Pursuant to 45 C.F.R. § 164.508(a)(1)". This is its structure in the pack's words; use the firm's current form from Forms when it exists, and run the element check on whatever form is used.

```
AUTHORIZATION FOR THE DISCLOSURE OF PROTECTED HEALTH INFORMATION
PURSUANT TO 45 C.F.R. § 164.508

1. Patient. I authorize the disclosure of protected health information, as
   described below, from the records of: {{CLIENT FULL NAME}}, date of birth
   {{DOB}}, SSN XXX-XX-{{LAST4}}.

2. Who may disclose. All "covered entities" and their "business associates" as
   defined under HIPAA and under Chapter 181 of the Texas Health and Safety Code,
   including all health care providers, health plans, health care
   clearinghouses, physicians, hospitals, pharmacies and any other provider that
   holds protected health information about me.

3. Who may receive. {{FIRM}} PLLC, my attorneys in {{"the claim arising from the
   incident of DATE" / "the lawsuit styled CAUSE NO., STYLE"}}, and their agents,
   including record-service representatives, expert witnesses, nurse reviewers
   and any other person assisting them.

4. Information to be disclosed. All records of every kind, including: in- and
   out-patient, emergency, admission and discharge records; histories,
   physicals, consultations, progress, nursing and physician notes and orders;
   diagnostic and imaging reports and the images; laboratory and pathology
   results; therapy and rehabilitation records; pharmacy and prescription
   records; billing records, itemized statements, ledgers, payments, adjustments
   and liens; and insurance, Medicare and Medicaid claim and payment records.
   [Psychotherapy notes are NOT included; they need a separate authorization.]

5. Specially protected information. I understand this may include information
   about HIV/AIDS, and {{other categories the attorney approves}}.

6. Purpose. For review, analysis and evaluation of my {{claim / lawsuit}}, and
   for use as evidence in it.

7. Redisclosure. I understand that information disclosed under this
   authorization may be redisclosed by the recipient and may no longer be
   protected by federal or state privacy law.

8. Revocation. I may revoke this authorization at any time by written notice to
   the disclosing party. Revocation does not undo anything already done in
   reliance on it.

9. No conditioning. The entity receiving this authorization may not condition
   my treatment, payment, enrollment or eligibility for benefits on whether I
   sign it.

10. Copies. A copy, fax or electronic copy of this authorization is as valid as
    the original, and it covers disclosure on paper and in electronic form.

11. Expiration. This authorization expires at the conclusion of the
    {{claim / lawsuit}}, unless revoked earlier.

____________________________________      Date: ______________
Signature of Patient or Patient's Legal Representative

Printed name: ______________________
If signed by a representative: relationship and authority to act for the
person named in item 1 (attach proof: guardianship, power of attorney, letters
testamentary / of administration, parent of a minor): ______________________
```

## Element check (run before every use)

| Requirement | Source | Where in the form | Pass? |
|---|---|---|---|
| Specific description of the information | 164.508(c)(1)(i) | 4 | |
| Who may disclose | (c)(1)(ii) | 2 | |
| Who may receive | (c)(1)(iii) | 3 | |
| Each purpose | (c)(1)(iv) | 6 | |
| Expiration date or event | (c)(1)(v) | 11 | |
| Signature and date; representative's authority | (c)(1)(vi) | signature block | |
| Right to revoke in writing, and how | (c)(2)(i) | 8 | |
| Conditioning statement | (c)(2)(ii) | 9 | |
| Redisclosure statement | (c)(2)(iii) | 7 | |
| Plain language | (c)(3) | whole form | |
| Psychotherapy notes excluded or on a separate form | (a)(2), (b)(3)(ii) | 4 | |
| Records, purpose and recipient specified; signed by the right person | Tex. Occ. Code 159.005 | 1, 3, 4, 6 | |
| Covers electronic disclosure | Tex. H&S Code 181.154(b) | 10 | |
| Not expired, not revoked, fully completed | 164.508(b)(2) | | |

A fail on any line: do not send; fix the form or get a new signature. Give the client a copy of what they signed.

## Open items for attorney review

- Who signs (client, parent, guardian, personal representative) and the proof of authority.
- Whether to include any specially protected category.
- Claim or lawsuit wording, and the expiration event.
