DRAFT - FOR ATTORNEY REVIEW - ef-18001-affidavits v0.2.0

# 18.001 affidavit tracker: {{LAST}}, {{FIRST}}

Kept with the Medical Provider List and Status chart, in the same `MTD-` copy of the firm's Provider List & Status file (`MTD-` plus its exact file name), never in the firm's file. One line per provider per record type. Dates `YY.MM.DD`.

**Triggers:** answer filed `{{ANSWER_FILED}}` (source: file-stamped answer) | Plf designation `{{PLF_DEW}}` | Def designation `{{DEF_DEW}}` | trial `{{TRIAL}}` (source: DCO dated `{{DCO_DATE}}`) | Rule 11 / leave changing 18.001 deadlines: `{{NONE or cite}}`

**Deadlines** (see `references/deadlines.md`): affidavits `{{D1}}` | new providers `{{D2}}` | Def counteraffidavits `{{D7}}` | supplements `{{D4}}` | 902(10) service `{{D5}}` | Def supplemental counteraffidavits `{{D9}}`

| Provider | Type (M/B/R) | First treated after answer? | Records through | Aff signed (date) | Checklist pass? | Billing total (a) / paid + outstanding (g) | Served (date, method) | Notice filed | Counteraff served? | Status / next step |
|---|---|---|---|---|---|---|---|---|---|---|
| {{PROVIDER}} | B | {{Y/N}} | {{DATE}} | {{YY.MM.DD or No Aff.}} | {{Y / defect}} | {{AMOUNT}} / {{AMOUNT}} | {{DATE, e-service}} | {{DATE}} | {{N or date}} | {{re-send form / serve / supplement}} |

Reconciliation: billing affidavit totals against the Economic Damages sheet, provider by provider: `{{matches / difference and why}}`.

## Open items for attorney review

- Providers billed but without a signed billing affidavit: {{list}}
- Affidavits that failed the checklist: {{list and defect}}
- Deadlines that could not be computed and why: {{list}}
- Counteraffidavits served and awaiting a decision: {{list}}
