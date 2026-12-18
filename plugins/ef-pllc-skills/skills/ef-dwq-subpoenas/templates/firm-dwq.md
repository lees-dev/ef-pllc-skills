DRAFT - FOR ATTORNEY REVIEW - ef-dwq-subpoenas v0.2.0

# Plaintiff's DWQ to {{PROVIDER}} - {{M / B / R / P}} records

One DWQ per provider per record type. File name of our notice: `MTD-{{YY.MM.DD}} NOI. {{PROVIDER}} ({{M / B / R}}). (Order {{ORDER_NO}})`.

## Checklist before it goes to the vendor

| Item | Status |
|---|---|
| Provider and record type match the provider list and Med Chron | {{...}} |
| Patient identifiers limited to what the custodian needs (name, date of birth); nothing else from the file | {{...}} |
| Dates of service requested: {{FROM}} to {{TO}} (or "all dates related to {{condition}}" as the attorney decides) | {{...}} |
| Inside the discovery period (TRCP 200.1(a), 190.3(b)(1)) | {{...}} |
| Deposition date at least 20 days after service on witness and all parties (TRCP 200.1(a)) | {{DATE}} |
| Notice and all questions delivered to the deposition officer (TRCP 200.1(a)) | {{...}} |
| Subpoena under TRCP 176 and 200.2 with TRCP 176.1 content | {{...}} |
| Calendar: defense objections and cross-questions due 10 days after service (TRCP 200.3(b)) | {{DATE}} |
| Affidavit alternative considered (CPRC 18.001 / TRE 902(10)) | {{attorney decision}} |

## Direct questions: custodian (all record types)

1. Please state your full name, your employer, and your position or title.
2. Are you a custodian of records of {{PROVIDER}}, or otherwise familiar with how its {{medical / billing / radiology}} records are made and kept?
3. Have you received a subpoena duces tecum for the records of {{PATIENT}} described in the attached exhibit?
4. Are those records in your custody or subject to your control, supervision or direction?
5. Please hand to the officer taking this deposition copies of all records described in the subpoena. Are they the originals or exact duplicates of the originals?
6. Were the records made at or near the time of the acts, events, conditions, opinions or diagnoses they record, by, or from information transmitted by, a person with knowledge of them?
7. Were the records kept in the course of {{PROVIDER}}'s regularly conducted business activity?
8. Was it the regular practice of that business activity to make these records?
9. Have any records described in the subpoena been withheld, removed, altered or destroyed? If so, describe them and state why.
10. Have you produced all records required by the subpoena? If not, what was not produced and why?

## Additional direct questions: billing records (B)

11. What is the total amount charged for the services provided to {{PATIENT}} from {{FROM}} to {{TO}}?
12. What amount has been paid, and by whom: (a) {{PATIENT}} personally; (b) a health insurer or health plan; (c) Medicare; (d) Medicaid; (e) any other payer (state each)?
13. What amount has been adjusted, written off or otherwise not charged, and why?
14. What balance remains owed, and by whom?
15. Is any lien, letter of protection or assignment held for these charges? If so, describe it.
16. Were the charges reasonable at the time and place the services were provided, and were the services necessary? {{Attorney to decide whether to ask; the custodian may lack the knowledge.}}

## Additional direct question: radiology (R)

11. Please produce the imaging studies themselves ({{format}}) together with the radiologists' reports. Are the studies produced complete and exact duplicates?

## After delivery

- Save the received COD or NOD as `{{YY.MM.DD}} COD. {{PROVIDER}} ({{M / B / R}}). (Order {{ORDER_NO}})`; update the Subpoena Index.
- Index in the Chronology of the main workbook's `MTD-` copy; hand the records to `ef-medical-chronology` for the Med Chron's `MTD-` copy; send to experts who need it.
- Produce to any party who asks, at its expense (TRCP 205.3(e)); supplement disclosures (TRCP 193.5).

## Open items for attorney review

1. Dates of service and record types to request.
2. Whether to ask question 16, and whether an 18.001 or 902(10) affidavit is the better route.
3. {{Defense cross-questions received: review and object within the time in TRCP 200.3(b)}}
