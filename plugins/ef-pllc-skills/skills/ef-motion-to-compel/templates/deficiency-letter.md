DRAFT - FOR ATTORNEY REVIEW - ef-motion-to-compel v0.3.0

<!-- The firm sends deficiency letters as short emails from the attorney to defense counsel. One item per coded row of the review sheet, Hot rows first within each group. Plain, firm, specific. Save the sent email and every reply to the correspondence folder in the firm's naming; they become exhibits and the certificate of conference. Draft file name: MTD-YY.MM.DD Ltr; {{OC_NAME}} (Discovery Deficiencies - {{DEFENDANT_SHORT}}). -->

To: {{OC_EMAILS}}
Cc: {{FIRM_TEAM}}
Subject: {{STYLE_SHORT}} - {{DEFENDANT_SHORT}} Discovery Deficiencies

{{OC_FIRST_NAME}},

I have reviewed {{DEFENDANT_SHORT}}'s responses to Plaintiff's {{ORDINAL}} {{SETS}}, served {{RESPONSE_DATE}}. The items below need to be fixed. Let me know if we can work these out.

**Rogs**

- **Rog {{N}} - {{topic}}.** {{What the response did: e.g. "You did not answer and instead raised a string of objections."}} {{Rule: e.g. "Objections obscured by numerous unfounded objections are waived. TRCP 193.2(e)."}} {{Why it matters: e.g. "Persons to whom the incident was reported are persons with knowledge of relevant facts (TRCP 192.3(c))."}} {{Cure: "Please withdraw the objections and answer."}}
- **Rog {{N}} - {{topic}}.** {{e.g. "You answered by reference to business records but have not produced or identified them. TRCP 197.2(c) requires the records to be specified in enough detail to find them as readily as you can. Please answer, or identify and produce the records."}}

**RFP**

- **RFP {{N}} - {{topic}}.** {{e.g. "The request is limited to the incident and the {{PERIOD}} before it, so it is not overbroad. Your response says documents will be produced, but none have been. TRCP 196.2(b), 196.3(a). Please produce them by {{DATE}}."}}
- **RFP {{N}} - {{topic}}.** {{e.g. "You objected on work product but served no withholding statement. Privilege is not an objection; if anything was withheld, say what and on what privilege. TRCP 193.2(f), 193.3(a)."}}

**RFA**

- **RFA {{N}} - {{topic}}.** {{e.g. "The answer neither admits nor denies and does not state that a reasonable inquiry was made. TRCP 198.2(b). Please amend."}}

**Disclosures** {{if applicable}}

- {{e.g. "Your required disclosures were due {{DATE}}, {{30 days after the filing of the first answer or general appearance / 30 days after you were served or joined}} (TRCP 194.2(a)), and no objection is permitted to them (TRCP 194.5). Please serve complete disclosures, including any insurance agreement (TRCP 194.2(b)(7))."}}

Please respond in writing by {{DATE}}. I am available to confer by phone on {{DATES_TIMES}}; if we cannot resolve these items, Plaintiff will ask the Court to compel the responses and strike the objections, and will request expenses under TRCP 215.1(d).

{{ATTORNEY_SIGNATURE_BLOCK}}

---

## Conference log (keep with the file; it feeds the certificate of conference)

| Date | Medium (email / letter / call) | With | Result | Saved as |
|---|---|---|---|---|
| {{DATE}} | email | {{OC_NAME}} | {{sent deficiency letter}} | {{YY.MM.DD file name}} |
| {{DATE}} | call | {{OC_NAME}} | {{agreed to supplement Rogs 3, 9 by DATE; opposed on RFP 22}} | {{call note file name}} |

## Open items for attorney review

- Items to concede or narrow before sending: {{LIST}}.
- The response deadline in the letter and the follow-up call date to calendar: {{DATES}}.
- Agreements reached to confirm in a Rule 11 letter: {{LIST}}.
