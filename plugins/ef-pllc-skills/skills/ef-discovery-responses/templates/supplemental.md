DRAFT - FOR ATTORNEY REVIEW - ef-discovery-responses v0.2.0

<!-- The Disc'y SOP routine: (1) identify what is new (M, B, R records with affidavits; studies and articles; client documents, photos, video; witnesses; expert materials); (2) stage each item in Attn Rev or NTP; (3) draft the supplemental document; (4) serve by email on all counsel of record; (5) save the service email to the discovery proof-of-service folder.
Pick the form: A for a supplemental response to a defendant's ROG/RFP/RFA set; B for supplemental required disclosures; C for a supplemental expert disclosure (supplemental DEW). -->

## Supplementation checklist

| New item | Received | Stage (NTP / Attn Rev) | Goes into | Bates range |
|---|---|---|---|---|
| {{e.g. records and billing affidavit from {{PROVIDER_ROLE}}}} | {{DATE}} | {{NTP}} | {{B: item (10)}} | {{INITIALS}} {{RANGE}} |

Timing: reasonably promptly after the need arises; a supplement served less than 30 days before trial is presumed late (Rule 193.5(b)). Trial date: {{TRIAL_DATE}}; last safe service date: {{DATE}}.

## Form A: supplemental response to a written discovery set

File name: `MTD-YY.MM.DD - Plf's {{ORDINAL}} Supp Rsp Def {{ORDINAL}} {{ROG|RFP|RFA}}; {{DEF_SHORT}}`

Title: `Plaintiff's {{ORDINAL}} Supplemental Responses to Defendant {{DEFENDANT}}'s {{ORDINAL}} {{SET}}` (same form as the original, templates/plaintiff-responses.md).

Under each request that changes, keep the original response and add:

`Supplemental Response - {{DATE}}:` Subject to and without waiving the foregoing objections, {{NEW_INFORMATION}}; see documents produced herewith at {{INITIALS}} {{BATES_START}} - {{BATES_END}}.

Requests that do not change may be omitted or marked "No change." Interrogatory answers are re-verified only if the originals required verification (Rule 193.5(b)).

## Form B: supplemental required disclosures

File name: `MTD-YY.MM.DD - Plf's {{ORDINAL}} Supp Disclosures`

# Plaintiff's {{ORDINAL}} Supplemental Disclosures

To: All Defendants, by and through their attorneys of record.

Plaintiff provides these {{ordinal}} supplemental disclosures as follows:

(1) The correct names of the parties to the lawsuit: {{ANSWER}}
(2) The name, address and telephone number of any potential parties: {{ANSWER or "Plaintiff knows of no other potential parties."}}
(3) The legal theories and, in general, the factual bases of Plaintiff's claims: {{ANSWER or "See Plaintiff's live petition."}}
(4) The amount and any method of calculating economic damages:

| Element | Amount |
|---|---|
| Medical expenses to date | {{AMOUNT}} (billing summary, {{INITIALS}} {{RANGE}}) |
| Medical expenses in the future | {{AMOUNT or "Will Supplement"}} |
| Past lost earning capacity | {{AMOUNT or "Will Supplement"}} |
| Future lost earning capacity | {{AMOUNT or "Will Supplement"}} |
| Loss of services in the past | {{AMOUNT or "Will Supplement"}} |
| Loss of services in the future | {{AMOUNT or "Will Supplement"}} |

Method: Plaintiff computes economic damages by addition and by methods experts in the relevant fields reasonably rely on; past medical expenses are the amounts shown in the billing records produced. Future medical expenses, lost earning capacity and loss of household services are matters on which the jury may use its discretion, considering factors such as the nature of the injuries, past treatment and expenses, past earnings and jobs held, the natural progression of the injury, work-life expectancy, health before the injury, the household services Plaintiff provided, and lost fringe benefits. Plaintiff will supplement as discovery continues.

(5) Persons having knowledge of relevant facts, with each person's connection to the case: {{LIST}}. Treating providers: the providers listed below, including their employees and records custodians, have knowledge of Plaintiff's injuries and medical treatment and may testify about care, treatment, diagnosis, prognosis, causation, physical restrictions, the reasonable cost of past and future care, and the need for future treatment: {{PROVIDER_LIST}}.
(6) Documents, electronically stored information and tangible things Plaintiff may use: see the table below and the documents produced herewith.
(7) Indemnity and insuring agreements: {{ANSWER}}
(8) Settlement agreements: {{ANSWER}}
(9) Witness statements: {{ANSWER}}
(10) Medical records and bills reasonably related to the injuries, or an authorization: {{see table}}
(11) Medical records and bills obtained by authorization furnished by the requesting party: {{ANSWER}}
(12) Any person who may be designated as a responsible third party: {{ANSWER}}

Under any item that changes, keep the earlier answer and add `Supplemental Response - {{DATE}}:` with the new information.

| Bates | Record | Description |
|---|---|---|
| {{INITIALS}} {{START}} - {{END}} | {{record type}} | {{description}} |

No objections or General Reservations appear in disclosures (Rule 194.5).

## Form C: supplemental expert disclosure (supplemental DEW)

File name: `MTD-YY.MM.DD Plf {{ORDINAL}} Supp DEW`

# Plaintiff's {{ORDINAL}} Supplemental Expert Disclosure

Pursuant to Texas Rules of Civil Procedure 194.3 and 195.5, and the Court's Docket Control Order, Plaintiff serves this {{ordinal}} supplemental expert disclosure.

Retained Experts:

{{EXPERT_ROLE}} ({{name, address, telephone}})
1. Name, address and telephone number: {{ANSWER}}
2. Subject matter: {{ANSWER}}
3. General substance of opinions and brief summary of their basis: {{ANSWER}}
4. Required documents:
   4(A). Documents, tangible things, reports, models or data compilations provided to, reviewed by, or prepared by or for the expert: {{Bates or link}}
   4(B). Current resume and bibliography: {{Bates}}
   4(C). Qualifications, including publications of the last 10 years: {{Bates}}
   4(D). Cases testified in at trial or deposition during the last four years: {{Bates}}
   4(E). Compensation for study and testimony: {{ANSWER}}

Non-Retained Experts: {{treating providers, with documents reflecting their opinions (Rule 195.5(a)(3))}}

Reservation of rights: {{the firm's standard reservation, attorney to confirm wording}}

## Service (all forms)

Dated, signed, with a Certificate of Service; serve by email on all counsel of record; save the service email to `Discovery/z - Plf's Rsp/0 - Proof of Service`; update the Discovery Index and Client Evidence Index in the main workbook's `MTD-` copy.

---

## Open items for attorney review

- New items in Attn Rev: {{LIST}}.
- Economic damages amounts and their sources: {{LIST}}.
- Expert materials still missing for Rule 195.5(a)(4): {{LIST}}.
- Next supplementation date (records every 30 days while the client treats): {{DATE}}.
- DCO deadlines affected (designation, end of discovery, pretrial disclosures): {{LIST}}.
