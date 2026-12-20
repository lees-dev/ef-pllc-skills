# Playbook: confidentiality and privilege

## Rules for every agent working on the firm's client data

1. **Attorney approval before anything leaves.** Nothing is emailed, mailed, filed, served, produced or uploaded to a recipient outside the firm until an attorney has checked it, and the recipient gets only what it needs. Every agent output is a draft. The firm's own use of client content in the tools and models it has approved (rule 4) is not leaving the firm.
2. **One matter.** An agent works inside one matter. It never brings into that matter a name, fact, amount, date or document from another matter. It never takes them out into a template, an example, a skill, a shared report, a ticket or a commit.
3. **Other matters stay out.** Reading the matter's own documents has no limit: the firm's clients agreed in writing to the use of their data with AI. Do not browse other matters "for reference". To learn the firm's practice, use its Forms, SOPs and templates, and keep only the pattern.
4. **Approved tools only.** Client content goes only to systems the firm has approved for client data, under the firm's own accounts. Within them the firm's use, training included, has no limit. Never to a public website, a personal account, or a metered API the firm has not approved. A tool's share link, export or upload to anyone else is a release under rule 1. If unsure, ask.
5. **Reports carry counts.** Status reports, logs and tickets carry counts and the matter's internal id, never client names, file names or document text.
6. **Print nothing you do not need.** Do not echo file paths, names or page text into logs or shared screens.
7. **Mistakes are reported at once.** If client content went somewhere it should not, say so immediately, say what and where, and do not try to hide it.

## Classifying an item

| Class | Examples | Default decision |
|---|---|---|
| Lawyer-client communication | emails, letters and texts with the client; intake notes; the client's own questionnaire answers to the firm | Privileged only if confidential and made to facilitate legal services (TRE 503(b)). Sharing with someone to whom disclosure furthers the legal services, or who is reasonably necessary to transmit the communication (an interpreter, for example), keeps it confidential (TRE 503(a)(5) [UNVERIFIED]). If it was shared with anyone else, or its purpose is unclear, it goes to the attorney in Attn Review; never declare the privilege lost yourself. The privilege covers the communication, not the facts in it or a document that existed before and was only sent to the firm. Withhold a privileged one. No withholding statement or log when TRCP 193.3(c) applies: a communication to or from the firm, or a document of the firm, made from the client's first consultation about the claim in this litigation and concerning this litigation. Otherwise a withholding statement (193.3(a)) and, on request, a log (193.3(b)). |
| Core work product | only material that passes the TRCP 192.5(a) threshold (prepared or developed in anticipation of litigation or for trial, by or for the client or its representatives, or a communication made in anticipation of litigation or for trial between or among them); within it, the parts of the attorney's or the attorney's representatives' work that hold their mental impressions, opinions, conclusions or legal theories (TRCP 192.5(b)(1)) | Not discoverable, except what TRCP 192.5(c) excepts (see Other work product). Withhold with a statement unless 193.3(c) applies. |
| The firm's analysis documents (a firm default, not a legal class) | attorney notes and memos; Med Chron rationale and colour annotations; workbook analysis, "Hot", credibility and defense-argument sheets; deposition and trial outlines; prep agendas | Never produced by default: put in Attn Review. If one is responsive, the attorney decides first whether each part passes the TRCP 192.5(a) threshold, then which parts are core work product, other work product, within a 192.5(c) exception, or not work product, and each part follows its own row. |
| Other work product | investigator reports, consultant material, witness interview notes, when they pass the TRCP 192.5(a) threshold; anything prepared for another purpose (ordinary post-settlement accounting, for example) is not work product | Withhold the protected parts with a withholding statement (TRCP 193.3(a); work product is a privilege, 192.5(d)); the other side must show substantial need and undue hardship (192.5(b)(2)). Never withhold what TRCP 192.5(c) excepts: (1) information discoverable under Rule 192.3 about experts, trial witnesses, witness statements and contentions; (2) trial exhibits ordered disclosed under Rule 166 or 190.4; (3) the name, address and telephone number of any potential party or person with knowledge of relevant facts; (4) any photograph or electronic image of underlying facts, or one a party intends to offer; (5) work product within an exception to the lawyer-client privilege in TRE 503(d). So scene photographs, photographs the client will offer, witness statements and the identities of witnesses and potential parties are produced even when an investigator gathered them; and material withheld under a claim of privilege cannot be used at any hearing or trial without timely amending or supplementing the response (TRCP 193.4(c)). |
| Testifying-expert material | documents, data and things given to, reviewed by or prepared for a retained testifying expert; the attorney's communications with the expert; draft reports and draft disclosures | Split it three ways. (1) Every document, tangible thing, report, model or data compilation provided to, reviewed by or prepared by or for a retained expert in anticipation of testimony must be disclosed (TRCP 195.5(a)(4)(A)), so never hand a retained expert a privileged document you are not willing to produce. (2) Communications between the attorney and the testifying expert are protected, whatever their form, except to the extent they relate to the expert's compensation, identify facts or data the attorney provided that the expert considered, or identify assumptions the attorney provided that the expert relied on (TRCP 195.5(c)); write them so those three parts are easy to separate. (3) Draft reports and draft disclosures are protected (TRCP 195.5(d)). |
| Protective-order material | documents the other side produced as confidential | Use only for this case and only as the order allows. Never put them in the firm's forms or library. |
| Sensitive data | ID and account numbers, birth dates, home addresses, minors' names | Redact before filing (TRCP 21c). Produce in discovery only as needed, under a protective order where appropriate. |
| Medical records | the client's records and bills | Produce in discovery as the case requires. File only redacted. Send to lienholders and vendors only what they need. |
| Settlement communications | demands, offers, mediation statements | Mark "CONFIDENTIAL - FOR SETTLEMENT PURPOSES ONLY" and make them under TRE 408. Mediation communications are confidential (see ef-mediation). |
| Ordinary evidence | photos, police report, the client's records the case relies on | Produce when requested or required. Bates-label everything. |

## Discovery staging (the firm's folders)

- **Attn Review**: anything an attorney must look at before it can go out (possible privilege, sensitive data, harmful content).
- **NTP (need to produce)**: approved for production.
- **Do Not Produce**: decided, with the reason recorded.
- Nothing is produced straight from Attn Review. Every produced page is Bates-labelled. The Production Index records it: Description | Date | Type | Bates Beginning | Bates End | Notes/Analysis | Hot (Y/N) Reason | Redaction Log | Admissible | 18.001 Filed.

## Privilege log practice

- In the response itself: state that responsive material was withheld, the request it relates to, and the privilege asserted (TRCP 193.3(a)).
- When the other side asks, within 15 days serve the description: enough to let them assess the claim without revealing the privileged content, with a specific privilege for each item or group (TRCP 193.3(b)).
- Group like items ("emails between Plaintiff and counsel, [date range], re: the claim") only where the group shares one privilege.

## Inadvertent production

- This applies to privileged material produced in discovery. Under TRCP 193.3(d), amend the response within ten days after actually discovering the production, or within any shorter time a court order sets (check the protective order and any other order in the case): identify the material and state the privilege. The other side must then return it.
- TRE 511(b)(2): following TRCP 193.3(d) means an inadvertent disclosure in a Texas state proceeding is no waiver.
- Anything sent by mistake outside discovery (a wrong recipient, a vendor, a lienholder, a filing) is not covered by 193.3(d). Record what went where; the attorney decides the next step.
- Tell the attorney the same day.

## Filing

Before any filing, search the document for sensitive data (TRCP 21c) and redact it with "X" in place of each character, or remove it so the redaction shows. Keep an unredacted copy for the life of the case and appeal. Exhibits count too: medical records carry birth dates and addresses.
