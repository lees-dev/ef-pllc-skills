# 18.001 and records-affidavit deadlines

Each deadline with its source, its trigger and how to compute it. Verified against the current text of CPRC 18.001 (as amended by H.B. 1693, 2019) and the current TRE and TRCP on 2026-12-04. The attorney confirms every computed date: a docket control order, a Rule 11 agreement or leave of court can change any of them (18.001(i)), and local rules and holidays move them.

## Plaintiff's deadlines

| # | What | Deadline | Source | Trigger and notes |
|---|---|---|---|---|
| 1 | Serve 18.001 affidavits (all services by providers who treated before the answer, including their continuing care) | The **earliest** of: 90 days after the defendant files its answer; the plaintiff's expert designation deadline under a court order; or, with no order, the designation date under the TRCP | CPRC 18.001(d) | Trigger: the answer's file-stamp date (the firm's Case Checklist says "after Defendant's answer is due": use the filing date). With several defendants, compute from each answer and use the earliest unless the attorney decides otherwise. Without a DCO, TRCP 195.2(a): 90 days before the end of the discovery period. |
| 2 | Serve affidavits for a provider that **first** treated the client after the answer was filed | The earlier of the plaintiff's designation deadline under a court order or under the TRCP | CPRC 18.001(d-1) | The firm's checklist words this as treatment first received "after the 90 day deadline"; the statute's trigger is first service after the answer. |
| 3 | File notice of service with the clerk | When the affidavit is served | CPRC 18.001(d-2) | The affidavit itself need not be filed before trial except as the Rules of Evidence provide. |
| 4 | Supplement affidavits for continuing services after a deadline | On or before the 60th day before trial commences | CPRC 18.001(h)(1) | Matches the Case Checklist ("60 days before trial"). Re-compute when trial is reset. |
| 5 | Serve each business record and its 902(10) affidavit | At least 14 days before trial | TRE 902(10)(A) | The DCO calculator's "[Reminder; 14 Days] Trial (Business/Billing Records TRE 902(10)(A))". Any method under TRCP 21a. |
| 6 | Use of documents the defense produced | The defense has 10 days after actual notice that the document will be used to object to its authenticity | TRCP 193.7 | The DCO calculator's 10-day reminder: give the notice early enough. |

## Defendant's deadlines (calendar them to know when a counteraffidavit is late)

| # | What | Deadline | Source |
|---|---|---|---|
| 7 | Serve a counteraffidavit | The **earliest** of: 120 days after the defendant files its answer; the defendant's designation deadline under a court order; or under the TRCP (TRCP 195.2(b): 60 days before the end of the discovery period) | CPRC 18.001(e) |
| 8 | Counteraffidavit to a (d-1) affidavit (new provider) | The **latest** of: 30 days after service of the affidavit; the defendant's designation deadline under a court order; or under the TRCP | CPRC 18.001(e-1) |
| 9 | Supplement a counteraffidavit | On or before the 30th day before trial | CPRC 18.001(h)(2) |
| 10 | File notice of service of a counteraffidavit | When serving it | CPRC 18.001(g) |

The firm's Case Checklist line "File Motion to Strike Counteraffidavit (Deadlines for Def: 120 days after defendant answer OR Defendants DEW OR 30 days before trial)" is rows 7 and 9. The statute sets no deadline for a motion to strike: calendar the review the day a counteraffidavit is served, and the decision well before the plaintiff's own designation deadline, because a compliant counteraffidavit means the plaintiff must designate an expert on those charges.

## Computing the dates

- **TRCP 4:** do not count the day of the trigger; count the last day unless it is a Saturday, Sunday or legal holiday, in which case the period runs to the next day that is not. Service by mail adds three days to a period that runs from service (TRCP 21a(c)); whether that applies to the statute's 30-day period in 18.001(e-1) is for the attorney to confirm.
- **Counting back from trial** (rows 4, 5, 9): count back the stated days from the trial date. If the day lands on a weekend or holiday, serve on the business day before; never rely on rolling forward toward trial. Flag it for the attorney.
- **Trial resets** move rows 4, 5 and 9; designation-deadline changes move rows 1, 2, 7 and 8. Re-run the table whenever a DCO is amended.
- Calendar entries in the DCO calculator's form: `{{CLIENT}} - [Deadline] 18.001 Affs`, `{{CLIENT}} - [Reminder; 30 Days] 18.001 Affs`, `{{CLIENT}} - [Deadline] Def 18.001 Counteraffs`, `{{CLIENT}} - [Reminder; 14 Days] Trial (Business/Billing Records TRE 902(10)(A))`.

## Worked shape (no real dates)

Answer filed `{{ANSWER_FILED}}`; plaintiff's designation deadline `{{PLF_DEW}}`; trial `{{TRIAL}}`.

- Row 1 = earliest of (`{{ANSWER_FILED}}` + 90 days) and `{{PLF_DEW}}`, adjusted under TRCP 4.
- Row 2 = `{{PLF_DEW}}`.
- Row 4 = `{{TRIAL}}` - 60 days, moved earlier off a weekend or holiday.
- Row 5 = `{{TRIAL}}` - 14 days, same rule.
- Row 7 = earliest of (`{{ANSWER_FILED}}` + 120 days) and `{{DEF_DEW}}`.
