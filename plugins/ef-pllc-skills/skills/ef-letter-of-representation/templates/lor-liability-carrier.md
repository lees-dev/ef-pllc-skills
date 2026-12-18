DRAFT - FOR ATTORNEY REVIEW - ef-letter-of-representation v0.2.0

<!-- File name: MTD-YY.MM.DD LOR; {{CARRIER}}  (or MTD-YY.MM.DD LOR & POE; {{CARRIER}} when section [POE] is kept). Blocks: ef-house-style templates/blocks.md. Delete comments before review. -->

{{FIRM_LETTERHEAD}}

{{LETTER_DATE}}

Via E-Mail: {{EMAIL}}
Via Facsimile: {{FAX}}                       <!-- keep the methods used -->

{{CARRIER_NAME}}
Attention: {{ADJUSTER_NAME | Claims Department | Legal Department}}
{{ADDRESS}}

Re:   Notice of Legal Representation - Claim for Injury/Damages      <!-- or: Letter of Representation & Preservation of Evidence -->
      Our Client:        {{CLIENT_NAME}}
      Your Insured:      {{INSURED_NAME}}
      Claim No.:         {{CLAIM_NUMBER | unknown}}
      Date of Incident:  {{DATE_OF_INCIDENT}}
      Location:          {{INCIDENT_LOCATION}}

Dear {{ADJUSTER_NAME | Sir or Madam}}:

This firm represents {{CLIENT_NAME}} for the injuries and damages {{he/she}} suffered in the incident above involving your insured. Please direct all further communications about this matter to me.

We do not allow our clients to give recorded statements before litigation.

If you hold any HIPAA authorization that allows you to speak with my client's health care providers, that authorization is revoked. If you hold none, contact with those providers is likely a violation of federal and state law protecting health information. In either case, do not contact my client's health care providers or health insurers.

Neither my client nor I authorize you, or anyone acting for your insured, to make any payment directly to a health care provider or possible lienholder. All of my client's medical bills must be negotiated through this office, and you are not authorized to negotiate with any provider on my client's behalf. If you pay anyone other than my client and this firm, our position will be that the payment was a gift to its recipient and an interference with the contract between my client and this firm, and we will claim our fee on the full value of the payment. {{FIRM_FORM_CASE_CITE [UNVERIFIED - confirm or delete]}}

Please send me the declarations page for every liability policy that may cover your insured, including any excess, supplemental, secondary and umbrella policy. This information is discoverable once suit is filed; we hope suit will not be needed just to obtain it.

Please also send me a copy of any statement you have obtained from your insured, your driver, my client or any witness.

We will send a demand package once we have gathered the supporting documents.

{{IF CLIENT HANDLES PROPERTY DAMAGE: Except for questions about property damage, please make no attempt to contact my client.}}
{{IF FIRM HANDLES PROPERTY DAMAGE: Please make no attempt to contact my client; direct property-damage questions to this office as well.}}

<!-- [POE] Keep this block when your insured holds evidence (vehicle, video, data, logs). Use references/preservation-lists.md. -->
**Preservation of evidence.** Your insured is asked to preserve all evidence and documents related to this incident for the investigation of a potential claim. We formally request immediate preservation of:

1. {{ITEM}}
2. {{ITEM}}

We send this request not to create hostility or hardship, but so the evidence is kept until we can inspect the vehicle and its components. The vehicle and every component are critical evidence; please do not alter, destroy, repair, change, modify or tamper with them in any way. If any component has been changed or removed, please keep it and make it available for inspection. Please confirm in writing that the items above, and any other information or equipment related to the incident, will be preserved. You are on notice that litigation may arise from this incident, and any destruction of evidence will be treated as intentional destruction to avoid responsibility. Please forward this letter to any third party who may hold any of this material. We would like to arrange an inspection of the vehicle; if you have concerns, tell us and we will work them out with you professionally and reasonably.
<!-- [/POE] -->

If you know of anyone else, such as another carrier, an employer or a claims administrator, who should receive this letter, please let me know. Thank you for your prompt attention to this matter.

Sincerely,

{{ATTORNEY_SIGNATURE_BLOCK}}

---

## Open items for attorney review

- [ ] Fee contract or consent to associate signed on {{DATE}} (source: {{DOC}})
- [ ] Carrier, insured, claim number and address confirmed from: {{SOURCE}}
- [ ] Property damage handled by: {{client | firm}}
- [ ] [POE] block kept or removed; list used: {{A | A+C | other}}
- [ ] Payment paragraph's case cite confirmed or removed
- [ ] Follow-ups to calendar: preservation confirmation {{DATE}}; declarations page {{DATE}}
