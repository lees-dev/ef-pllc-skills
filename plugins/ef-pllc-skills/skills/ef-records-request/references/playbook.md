# Records requests playbook

How the firm orders and tracks medical, billing and radiology records, from its letters, authorizations, file names, workbooks and checklists. Written as rules. Law and its verification status: `authorities.md`.

## When records are ordered (Case Checklist)

- **Pre-litigation:** have the client complete the authorizations (HIPAA (EF), Consent to Investigate (EF), Employment Records (EF), Tax Authorization (EF), Social Security Authorization (EF), and the defendant's HIPAA where one is requested); break the case, including the Medical Provider List (MPL); send the welcome letter with the questionnaire and authorizations; order medical and billing records from the providers. The demand goes out only after reports and records are received.
- **Litigation:** order medical and billing records every 30 days while the client is still treating. Serving the 18.001 affidavits and filing the notice belong to ef-18001-affidavits, not this skill: once the attorney approves the affidavits and signs the notice of service, a person serves the affidavits and their records on every party on time, and files only the signed notice of service with the clerk (CPRC 18.001(d), (d-1), (d-2)). The affidavits and records are filed only when another rule or a court order requires it, and then with sensitive data redacted (TRCP 21c).
- **Trial preparation:** confirm every provider's medical and billing records were ordered and received.

## The provider list

- One row per provider that bills separately: the hospital, its ER physicians group, the radiology group that read the films, the imaging centre, EMS, each clinic, therapy, chiropractic, pain management, surgery centre, the surgeon, anaesthesia, pharmacy, DME supplier. One facility often means several billers; each needs its own request.
- Find providers in: the intake questionnaire; the crash report and EMS run sheet; the client's own list; health-insurer EOBs and Medicare or Medicaid claims histories; and inside records already received (referrals, orders, imaging requisitions, prescriptions, "seen at" history). Every name found is added the same day.
- The status column says what is being treated, the type of treatment and whether treatment is complete; update it from the client and the records.
- The contact column keeps two blocks: records (phone, email, fax) and reduction requests (phone, email, fax). The second is used at settlement (ef-liens-and-reductions).

## The request package

- **Letter** to "Attention: Custodian of Records", with a `Re:` line asking for medical, billing and radiology records "from {{DATE}} to present", identifying the client by name, date of birth and the last four digits of the SSN, and stating that the firm represents the client who was treated there.
- **Enclosures:** the signed HIPAA authorization and the unsigned medical, billing and radiology affidavits for signature by the person preparing the records ("Enclosures: HIPAA, Medical, Billing, and Radiology Affidavits"). Leave out the radiology affidavit only for a provider that takes no images.
- **Fees:** the firm's letter quotes the electronic-records fee rule enacted by House Bill 4029 (2009), now Health & Safety Code 241.154(b)(3): for records kept and delivered electronically on request, a retrieval or processing fee capped by statute (adjusted for inflation) plus delivery cost. The firm asks for electronic delivery only if the electronic fee does not exceed the paper fee. Section 241.154 binds hospitals; physicians charge under Texas Medical Board rule (Occupations Code 159.008). Never prepay an invoice above the statutory amounts without the attorney's approval; ask for an itemized invoice.
- **What to ask for:** complete records (not an abstract), the itemized billing statement with CPT codes, payments, adjustments and current balance, and for imaging the reports and the images (CD, flash drive or share link). For a hospital, ask for the ER, admission, nursing, orders, medication administration and discharge records. For a pharmacy, the prescription history.
- **Naming:** `YY.MM.DD Records Request w Affidavit (M, B, R); {{PROVIDER}}`, with `MTD-` in front while it is Claude's draft. Use `(M, B)` or `(B)` when only those were requested. The firm's 964 named requests use this form; variants spell out `(Medical, Billing, Radiology)`.

## Follow-up and re-ordering

- Statutory response times are the follow-up points: a hospital must make the records available within 15 days after it receives the request and payment (H&S Code 241.154(a)); a physician within 15 business days after the written consent (Occ. Code 159.006(d)). A patient's own HIPAA access request must be acted on within 30 days, extendable once by 30 (45 CFR 164.524(b)(2)).
- Log each follow-up (date, channel, who, what was said) in Comments About Order. Correspondence about the request is saved in the provider's records folder and in the main Correspondence folder.
- Re-order every 30 days while the client is treating, for the dates since the last production. When treatment ends, order the final records and bill.
- No response after two written follow-ups and a call: tell the attorney. Options are: the client requests a copy of their own records for themselves (the individual's right of access, 164.524); a directive by the client to send records to the firm, which binds the provider only for an electronic copy of information held in an electronic health record (Ciox Health, LLC v. Azar, No. 18-cv-00040 (D.D.C. Jan. 23, 2020)), and to which the fee limit for an individual's own request does not apply; or, in suit, a deposition on written questions or a records subpoena (TRCP 200, 205) under the DWQ SOP. Never tell a provider that a directive to the firm obliges it to send paper or billing records, or caps its fee at the rate for an individual's own request.

## Receiving records

- Name each production by its dates of service, its type, provider and affidavit status: `DOS {{FIRST}}-{{LAST}} M. {{PROVIDER}}. Aff ({{YY.MM.DD signed}}) ({{N}} pg)`; for bills add the amount: `DOS ... B. {{PROVIDER}}. Aff (...) (... pg). ${{AMOUNT}}`; `No Aff.` when none came. This is how 4,410 received records in the firm's matters are named.
- Log on the chart: Date Billing Records Rx'd, Date Medical Records Rx'd, and Billing / Medical `Admis. or Inadmis.`: "Admis." only when a signed affidavit that passes ef-18001-affidavits' checklist came with it; otherwise "Inadmis." and re-send the affidavit.
- Check completeness at once:
  - every billed date of service has a record, and every record date has a bill;
  - the records run through the date requested, or the provider says treatment ended;
  - the bill is itemized, not a balance letter;
  - imaging includes the images, not only the reports;
  - referrals, orders and prescriptions in the records point only to providers already on the list.
  Each gap is a new request or a follow-up, logged the same day.

## Producing and distributing

- Bates-label before any production (General SOP). Produce to the defense with the initial disclosures (TRCP 194.2(b)(10)) and supplement reasonably promptly as records arrive (TRCP 193.5); not less than 30 days before trial.
- Log `Produced in Disc.` (date and Bates range) and `Produced to Expert`. The Client Evidence Checklist's Medical and Billing columns carry the same events: `Date Ordered | Comments re Order | Date Billing Rx'd | Billing Admis. / Inadmis. | Date Medical Rx'd | Medical Admis. / Inadmis. | Date produced to Def. | 18.001 Filed Date | Produced Expert | Notes/Analysis`.
- Records the defense obtains by authorization must be produced to us (TRCP 194.2(b)(11)); ask for them.

## Authorizations

- The firm's own HIPAA (EF) authorization is a numbered form: whose records; who may disclose (all covered entities and business associates under HIPAA and Texas Health & Safety Code chapter 181); who may receive (the client's attorneys and their agents: record services, experts, nurse reviewers); a broad description of the records; HIV/AIDS and other specially protected information; the purpose (review, analysis and evaluation in the claim or lawsuit, and use as evidence); redisclosure; revocation in writing; no conditioning of treatment; copies as valid as the original; expiry at the end of the claim or lawsuit; signature and date, and the representative's authority if someone signs for the client.
- Check every authorization against 45 CFR 164.508(c) before it is used (`templates/hipaa-authorization.md`), and against Occ. Code 159.005 (records covered, purpose, recipient, signed by the right person).
- Psychotherapy notes need a separate authorization that is not combined with another (164.508(a)(2), (b)(3)(ii)). Substance-use treatment records and some mental-health records carry extra federal or state protection `[UNVERIFIED]`: ask the provider what form it needs.
- Electronic disclosure: Texas requires an authorization for each electronic disclosure outside treatment, payment and the other listed exceptions (H&S Code 181.154(b)). Make the authorization cover electronic delivery, and expect some providers to want their own form.
- **The defendant's authorization:** never let the client sign a defense or insurer authorization without the attorney reviewing its scope (providers, date range, record types, expiry). The firm limits or refuses an overbroad one.
- Keep each signed authorization in `Authorizations`, named the firm's way: `HIPAA Authorization (EF PLLC) ({{CLIENT}}) (signed)`, led by the signing date `YY.MM.DD` (163 files in 68 matters carry this name, about half without the date; add it), and note its expiry on the chart.

## Defense subpoenas and DWQs to our client's providers (DWQ SOP)

1. Save the notice of intent (NOI); calendar the time to object or quash (a DWQ notice must be served at least 20 days before the deposition, TRCP 200.1(a); a records subpoena to a nonparty needs 10 days' prior notice, TRCP 205.2).
2. Review the scope; if too broad, write to defense counsel and the vendor to limit it, or move to quash. Save the emails in the DWQ folder and the main Correspondence folder.
3. When the certificate of delivery (COD) is filed, ask the defense for the records (TRCP 203/205 request) before any deposition, expert designation or expert report.
4. Index what comes back, in `MTD-` copies only: Med Chron (`ef-medical-chronology`), discovery index, chronology. Compare it with what the provider sent us; any difference is a gap or an issue.
