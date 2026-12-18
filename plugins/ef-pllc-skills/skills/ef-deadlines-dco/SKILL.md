---
name: ef-deadlines-dco
description: "Use when computing or calendaring a case's deadlines: limitations, the docket control order, rule deadlines, the firm's reminder schedule and Outlook entries."
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# Deadlines, the DCO and the firm's reminders

> Changelog: 2026-12-18 v0.2.0 - Case Checklist rows are for the main workbook's `MTD-` copy, never the firm's file; an `MTD-` file is never cited; the description is quoted so it parses as YAML; every file it creates starts with `MTD-`, which only a person removes; the schedule and calendar templates give their `MTD-` file name.

## What this does

Builds a matter's deadline schedule the firm's way: the limitations date and the tolling questions to check; every date in the docket control order (DCO); the rule deadlines the DCO leaves to the rules (answer, disclosures, written discovery, 18.001 affidavits and counter-affidavits, expert designation, pretrial items); the firm's reminder schedule from its date calculator; and the Outlook entries named `<Client> - [Deadline] <Event>` and `<Client> - [Reminder; N Days] <Event>`. It also fills the Case Checklist's deadline rows.

It does not put anything on the calendar itself, decide whether to file or move for anything, or extend a deadline. It does not keep the workbook (`ef-case-workbook`).

Every deadline it gives states **its rule, its trigger, and that the attorney confirms it against the court's order** (and the local rules, holidays under TRCP 4, and any amendment). A computed date is a proposal until an attorney confirms it.

## Before you start

Gather these, each with its source document. If one is missing, ask; if a deadline cannot be computed safely without it, stop for that deadline and list it under Open items.

- **The client's name** as the calendar uses it (the calculator's `Case:` cell).
- **The incident date** (DOA) and the facts that can move limitations: the client's date of birth (a minor?), a death, a governmental defendant, a health care defendant, a defendant out of state, a prior suit in the wrong court.
- **Suit**: filing date, court, each defendant's service date and how served, and each answer's filing date (file-stamped).
- **The DCO**: the signed, file-stamped order and every amended or agreed amended order. The latest signed order controls.
- **The trial setting** and the trial preparation order, if any; the discovery level pleaded (TRCP 190).
- **Written discovery**: each set's date and method of service (e-service, mail, fax, hand).
- **The 18.001 picture**: providers first seen after the answer, affidavits served, counter-affidavits received.

Never assume a date, a method of service, a holiday or which order is current.

## Steps

1. **Collect the triggers** (incident, service, answer, DCO dates, trial, discovery served) with their sources.
2. **Limitations.** Compute the two-year date (CPRC 16.003) and run the tolling checklist in `references/limitations.md`. Calendar the firm's date (incident + 730 days, which is the safe side of the anniversary) with its 180- and 90-day reminders. Never calendar a tolled, later date unless the attorney has decided tolling applies.
3. **Read the DCO.** List every numbered item in the order's own order and words (`references/dco-events.md`): joinder, expert designation (a) and (b), mediation, discovery, dispositive motions (a) and (b), expert challenges, pleadings, docket call, trial, and any variant item. Note for each whether it is "filed by", "heard by" or "completed by". Where the order gives no date, it says the TRCP governs: use the rule deadline.
4. **Add the rule deadlines** the order leaves open (`references/playbook.md`, "Rule deadlines the calculator does not carry"). For each: rule, trigger, computation.
5. **Compute with TRCP 4.** Exclude the trigger day, count the last day; if it falls on a Saturday, Sunday or legal holiday, the deadline runs to the next day that is not. Add 3 days only when the triggering paper was served by mail (TRCP 21a(c)); e-service is complete on transmission. A date the court ordered is a date, not a period: do not move it.
6. **Derive the "last day to file" for "heard by" items.** A summary judgment motion cannot be heard or submitted within 35 days after filing (TRCP 166a(g)(1), 2026 rewrite): the last day to file is the DCO's hearing deadline minus 36 days (the hearing may not be set within the 35 days after filing, and the filing day is not counted (TRCP 4), so day 36 is the earliest setting); file earlier where the court's setting practice or a weekend or holiday makes day 36 unusable. Flag that the calculator's 21-day reminder reflects the old rule.
7. **Apply the firm's reminder schedule** (Playbook below; full table in `references/playbook.md`). Count reminders back from the deadline; when a reminder lands on a weekend or holiday, move it to the business day before and say so.
8. **Name every entry the firm's way** and write its body: the rule, the trigger, what to do, and "Attorney to confirm against the court's order".
9. **Fill the Case Checklist's deadline rows** (limitations, scheduling order received and calendared, plaintiff's expert designation, the four 18.001 rows, trial, pretrial documents) for `ef-case-workbook`.
10. **Verify** and hand over with Open items.

## Playbook

The rules never to miss. The full schedule, rule table and Case Checklist mapping are in `references/playbook.md`.

- **The DCO controls; the rules fill the gaps.** The standard order itself says items with no date are governed by the TRCP. An agreed or amended DCO replaces the earlier one only once signed.
- **Entry names.** `{{CLIENT}} - [Deadline] {{Event}}` and `{{CLIENT}} - [Reminder; {{N}} Days] {{Event}} ({{note}})`. Use the calculator's event words: Trial, Docket Call, Pleadings, Dispositive Motions, Mediation, Discovery, Expert Challenge, Pltf Expert Designation (w/o Rpt), Def Expert Designation (w/o Rpt), Joinder, NOFA, Disclosures, SOL, Written Disc.
- **The firm's reminders** (days before the deadline): Trial 120, 90, 30, 14 (TRE 902(10)(A) business and billing records), 10 (TRCP 193.7 self-authentication), 7 (pretrial documents). Docket Call 30, 14, 7. Pleadings 7. Dispositive Motions: an MSJ-hearing reminder, then 30, 21, 7. Mediation 60, 30. Discovery 90, 60, 30, 7. Expert Challenge 60, 30, 7. Plaintiff Expert 90, 30, 7. Defendant Expert: deadline only. Joinder 90, 30, 7. NOFA 30, 7. Disclosures 7. SOL 180, 90. Written discovery 14, 7.
- **The calculator's forward dates**: NOFA = answer filed + 90; Disclosures = answer filed + 30, which the skill computes from the first answer or general appearance, whichever was filed first (TRCP 194.2(a)); SOL = incident + 730; Written Disc = served + 30 (the rules add 3 days when the requests were served by mail, TRCP 21a(c)).
- **18.001 is "earliest of".** Serve affidavits by the earlier of 90 days after the answer is filed or the plaintiff's expert designation date (CPRC 18.001(d)); a provider first seen after the answer, by the expert designation date ((d-1)); supplements by the 60th day before trial ((h)). File the notice of service, the firm's NOFA, when serving ((d-2)). Calendar the defendant's counter-affidavit deadline too ((e), (e-1)) so a late one is struck.
- **Dispositive motions under the 2026 rule.** A defense MSJ starts our clock on filing: our response is due 21 days after the motion is filed (TRCP 166a(d)(1)), and the defense reply 7 days after our response ((e)(1)). Calendar both the day the motion is filed.
- **Weekends are flagged**, as the calculator's Notes column does, never silently moved.
- **Every deadline line carries**: rule, trigger, date, and "attorney to confirm against the court's order".
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Workbook rows go in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - <Last>, <First>`); if that copy exists, add to it. Never cite an `MTD-` file.

## Output

Fill `templates/deadline-schedule.md` (the schedule and the Case Checklist rows) and `templates/calendar-entries.md` (one line per Outlook entry). The header reads:

`DRAFT - FOR ATTORNEY REVIEW - ef-deadlines-dco v0.2.0`

Name the file `MTD-YY.MM.DD Deadlines; <Last>, <First>`.

## Verify before you hand it over

- Every date recomputed from its trigger, and its weekday checked; each weekend or holiday flagged.
- Every deadline cites its source (the DCO paragraph, or the rule with its trigger document) and the rule is in `references/authorities.md` as verified or marked `[UNVERIFIED]`.
- The latest signed DCO was used; superseded orders are named as superseded.
- For each "heard by" date, a "last day to file" date is listed.
- The 18.001 dates use "earliest of" (and "later of" for (e-1)), from the answer's filing date, not its due date.
- Reminders fall before their deadlines, in the firm's schedule; none on a weekend.
- Nothing from another matter.

## Open items for attorney review

End every output with this list: triggers not found (service, answer, DCO, method of service); tolling questions to decide; dates that fell on a weekend or holiday and how they were treated; where the firm's tools and the current rules differ (the calculator's 21-day MSJ reminder; the Case Checklist's "answer is due" wording for the 18.001 deadline, which the statute counts from the answer's filing); local rules and the trial preparation order to read; and every deadline still to be confirmed against the court's order.
