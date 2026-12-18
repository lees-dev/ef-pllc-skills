DRAFT - FOR ATTORNEY REVIEW - ef-dwq-subpoenas v0.3.0

# Subpoena Index rows (sheet "Subpoena Index" of the main workbook's `MTD-` copy, `MTD-0 - <Last>, <First>`)

Column order is the workbook's. One row per subpoena or DWQ; in a multi-plaintiff case, one row per plaintiff concerned.

| Party | Subpoena | Date | Waiver | Received by OC | Produced by OC | Notes |
|---|---|---|---|---|---|---|
| {{Def (short name) / Plf}}{{ - re {{PLAINTIFF}}}} | DWQ - {{TARGET}} ({{RECORD_TYPE}}) - Order {{ORDER_NO}} | {{DATE SERVED}} | Not waived | {{COD/NOD date, or blank}} | {{date produced to us, or "203/205 requested DATE", or blank}} | {{Proceed / Limited to ... (agreed DATE) / Mtn to Quash filed DATE, hearing DATE, ruling}}; indexed: {{Chron / Disc / Med Chron}}; sent to: {{experts}} |

## Field rules

- **Party**: the issuing party. Add the plaintiff concerned when there is more than one.
- **Subpoena**: DWQ, SDT, trial or deposition subpoena; the target; the record type code (M, B, R, P/Rx, W, Ins, Recs); the vendor's order number.
- **Date**: the date the NOI or subpoena was served.
- **Waiver**: "Not waived" unless the attorney approved a waiver; then "Waived DATE (approved)".
- **Received by OC**: the date on the COD or NOD (the issuing party has the records).
- **Produced by OC**: the date the records reached us after the TRCP 203/205 request.
- **Notes**: status of any limit or motion; agreed terms; which indexes were updated; which experts received the records.

---
Open items for attorney review
- {{NOTICES TO QUASH OR LIMIT, WITH THE DEADLINE}}
- {{WAIVERS ASKED FOR AND NOT APPROVED}}
- {{TRCP 203/205 REQUESTS STILL UNANSWERED}}
