DRAFT - FOR ATTORNEY REVIEW - ef-deadlines-dco v0.2.0

# Outlook entries: {{LAST}}, {{FIRST}}

Saved in the same file as the deadline schedule, `MTD-YY.MM.DD Deadlines; {{LAST}}, {{FIRST}}`.

One line per entry, in date order. `{{CLIENT}}` is the client's name exactly as the date calculator's `Case:` cell holds it. Reminders that fall on a weekend or holiday are moved to the business day before (say so in the Flag column). Court-ordered deadlines are never moved; a weekend deadline is flagged.

| Date | Weekday | Entry name | Body (rule; trigger; what to do) | Flag |
|---|---|---|---|---|
| {{DATE}} | {{day}} | `{{CLIENT}} - [Reminder; 180 Days] SOL` | CPRC 16.003; incident {{DATE}}; petition on file by the attorney's target date. Attorney to confirm. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Reminder; 90 Days] SOL` | same | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Deadline] SOL` | CPRC 16.003, 16.072; statutory anniversary {{DATE}}; tolling checked: {{summary}}. Attorney to confirm. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Reminder; 7 Days] Disclosures` | TRCP 194.2(a); answer filed {{DATE}}. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Deadline] Disclosures` | same | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Reminder; 30 Days] NOFA` | CPRC 18.001(d), (d-2); answer filed {{DATE}}; earliest of answer + 90 and Pltf designation {{DATE}}; affidavits served and notice filed. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Deadline] NOFA` | same | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Reminder; 14 Days] Written Disc` | TRCP 196.2/197.2/198.2; served {{DATE}} by {{method}} (+3 if mail). | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Deadline] Written Disc` | same; RFAs deemed admitted if late (198.2(c)). | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Reminder; 90 Days] Joinder` | DCO item 1. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Deadline] Joinder` | DCO item 1. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Reminder; 90 Days] Pltf Expert Designation (w/o Rpt) (SEE NOTES)` | DCO item 2(a); notes: experts and reports; 18.001(d-1) affidavits due by this date; report or no report (TRCP 195.3(a)). | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Deadline] Pltf Expert Designation (w/o Rpt)` | DCO item 2(a). | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Deadline] Def Expert Designation (w/o Rpt)` | DCO item 2(b); check counter-affidavit deadline (CPRC 18.001(e)). | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Reminder; 60 Days] Mediation (See Notes)` | DCO item 3; notes: mediator, date, statement, damages model. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Deadline] Mediation` | DCO item 3. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Reminder; 90 Days] Discovery (See Notes)` | DCO item 4; notes: last day to serve written discovery {{DATE}}; non-party subpoenas by end minus 30 (TRCP 205.3(a)). | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Deadline] Discovery` | DCO item 4. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Deadline] Dispositive Motions (last day to file)` | TRCP 166a(g)(1) (2026): heard-by date {{DATE}} minus 36 (no setting within 35 days after filing; day 36 is the earliest). Added by this skill; the calculator's 21-day reminder reflects the former rule. Attorney to confirm. | added |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Reminder; 21 Days] Dispositive Motions (MUST file dispositive motions TRCP 166a(c))` | The firm's calculator line; see the added entry above. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Deadline] Dispositive Motions` | DCO item 5(b), heard by. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Reminder; 30 Days] Expert Challenge` | DCO item 6. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Deadline] Expert Challenge` | DCO item 6. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Reminder; 7 Days] Pleadings` | DCO item 7; TRCP 63. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Deadline] Pleadings` | DCO item 7. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Reminder; 120 Days] Trial (See Notes)` | DCO item 9; notes: trial preparation list; 18.001 supplements by trial minus 60; pretrial disclosures and jury demand by trial minus 30. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Reminder; 14 Days] Trial (Business/Billing Records TRE 902(10)(A))` | TRE 902(10)(A): records and affidavits served 14 days before trial. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Reminder; 10 Days] Trial (TRCP 193.7 self-authenticating)` | TRCP 193.7: ten days after notice of use. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Reminder; 7 Days] Trial (PRETRIAL docs)` | Court's trial preparation order: {{documents and due date}}. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Reminder; 30 Days] Docket Call` | DCO item 8. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Deadline] Docket Call` | DCO item 8. | |
| {{DATE}} | {{day}} | `{{CLIENT}} - [Deadline] Trial` | DCO item 9. | |

(Add the firm's other reminder lines from `references/playbook.md` in the same pattern: Trial 90 and 30; Docket Call 14 and 7; Dispositive Motions MSJ Hearing, 30 and 7; Mediation 30; Discovery 60, 30 and 7; Expert Challenge 60 and 7; Pltf Expert 30 and 7; Joinder 30 and 7; NOFA 7; Written Disc 7.)

## Entries to remove (superseded order)

| Old entry name | Old date | Replaced by |
|---|---|---|
| {{entry}} | {{DATE}} | {{new entry and date}} |

## Open items for attorney review

- Entries added by this skill beyond the firm's calculator, for approval: {{list}}
- Weekend or holiday dates and how each was treated: {{list}}
- Every entry: attorney to confirm against the court's order before it is calendared.
