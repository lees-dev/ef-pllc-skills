DRAFT - FOR ATTORNEY REVIEW - ef-expert-designation v0.2.0

# Expert and 18.001 deadline worksheet: {{CLIENT}} - Cause No. {{CAUSE_NO}}

File name: `MTD-YY.MM.DD Memo; Expert and 18.001 Deadlines - {{CLIENT}}`

Inputs (with source):

| Input | Value | Source |
|---|---|---|
| Case filed | {{DATE}} | {{petition FS}} |
| Rule version | {{Current (filed on or after January 1, 2021) / Former}} | Misc. Docket No. 20-9153 |
| Defendant's answer filed | {{DATE}} ({{each defendant}}) | {{answer FS}} |
| DCO signed | {{DATE / none}} | {{DCO}} |
| Discovery level and period end | {{Level 2 / 3}}; ends {{DATE}} | {{DCO para / TRCP 190.3(b)(1)}} |
| Trial setting | {{DATE}} | {{DCO / order}} |

Deadlines (attorney confirms each; TRCP 4 for computing; holidays; any order or agreement):

| Deadline | Date | Rule or order | Trigger | Calendar label |
|---|---|---|---|---|
| Plf expert designation | {{DATE}} | {{DCO para}} / default TRCP 195.2(a): 90 days before discovery ends | {{...}} | `{{CLIENT}} - [Deadline] Pltf Expert Designation ({{w/o Rpt / w/ Rpt}})` + reminders 90, 30, 7 days |
| Def expert designation | {{DATE}} | {{DCO para}} / default TRCP 195.2(b): 60 days before discovery ends | {{...}} | `{{CLIENT}} - [Deadline] Def Expert Designation ({{w/o Rpt}})` |
| Report produced with our designation? | {{Y/N}} | TRCP 195.3(a) | If no: tender expert for deposition reasonably promptly | |
| Our 18.001 affidavits (providers seen before the answer) | {{earlier of A or B}} | CPRC 18.001(d) | A = answer + 90 days ({{DATE}}); B = Plf designation deadline ({{DATE}}) | `{{CLIENT}} - [Deadline] 18.001 Affs` |
| Our 18.001 affidavits (providers first seen after the answer) | {{DATE}} | CPRC 18.001(d-1) | Plf designation deadline | |
| Notice of service of affidavits filed | with each service | CPRC 18.001(d-2) | | |
| Defense counteraffidavits due | {{earlier of C or D}} | CPRC 18.001(e) | C = answer + 120 days ({{DATE}}); D = Def designation deadline ({{DATE}}) | `{{CLIENT}} - [Deadline] Def Counteraffs` |
| Counteraffidavit to a (d-1) affidavit | {{later of}} | CPRC 18.001(e-1) | 30 days after that affidavit was served, or Def designation deadline | |
| Supplemental affidavits (continuing care) | {{trial - 60 days}} | CPRC 18.001(h)(1) | Trial date | `{{CLIENT}} - [Deadline] Supp 18.001 Affs` |
| Supplemental counteraffidavits | {{trial - 30 days}} | CPRC 18.001(h)(2) | Trial date | |
| Motion to strike counteraffidavits | {{attorney sets}} | Case Checklist practice | Counteraffidavit served | |
| Expert challenge | {{DATE}} | {{DCO "Expert Challenge" para}} | | `{{CLIENT}} - [Deadline] Expert Challenge` + reminders 60, 30, 7 days |
| Supplementation cut-off (presumed untimely) | {{trial - 30 days}} | TRCP 193.5(b) | Trial date | |
| Business-records affidavits served (if used) | {{trial - 14 days}} | TRE 902(10)(A) | Trial date | `{{CLIENT}} - [Reminder; 14 Days] Trial (Business/Billing Records TRE 902(10)(A))` |

Where the Case Checklist's wording and the statute differ, the statute controls; calendar the earlier date and flag it here.

## Open items for attorney review

1. Confirm every date above and enter it in the DCO calendar (`ef-deadlines-dco`).
2. {{Any agreement or order changing an 18.001 deadline (CPRC 18.001(i))}}
3. {{Missing inputs}}
