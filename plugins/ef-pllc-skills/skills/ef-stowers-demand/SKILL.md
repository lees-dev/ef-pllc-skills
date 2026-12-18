---
name: ef-stowers-demand
description: Use when asked to draft, review or update a Stowers or policy-limits demand to a liability carrier or defense counsel in a Texas injury case, e.g. "draft the Stowers demand for the limits".
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# Stowers demand letter

> Changelog: 2026-12-18 v0.2.0 - Treatment and damages cite the provider's records by Bates or page, never the Med Chron or an `MTD-` file; every file it creates starts with `MTD-`, which only a person removes; an update is drafted in an `MTD-` copy of the earlier demand; the terms sheet is named `MTD-YY.MM.DD Memo; Stowers Terms Sheet - <Last>`.

## What this does

Drafts the firm's Stowers demand: a time-limited offer to settle every claim against the defendant's insured for the lesser of a stated amount or the available remaining policy limits, built so that a carrier that lets it expire carries the risk of an excess judgment. The letter argues liability through simple safety rules the insured broke, proves damages from the records, and closes with the firm's numbered Stowers terms.

It does not set the amount, the deadline or the release terms (the attorney does), and it never sends anything. Letters of representation and early notices: `ef-letter-of-representation`. Checking every citation before it goes out: `ef-citation-check`. Lien numbers: `ef-liens-and-reductions`.

## Before you start

Collect these from the matter file. Ask for anything missing; never fill a gap with an assumption.

- **The attorney's terms**: the demand amount (the "lesser of" figure), the deadline (date and time, Central), the delivery methods, and any condition beyond the firm's standard terms. Without an attorney-approved amount and deadline, stop: draft the body only and list the terms as open items.
- **Who is released and who pays**: every insured to be released (driver, owner, employer, motor carrier), each carrier and claim number, and the recipient (defense counsel once counsel appears or suit is filed; otherwise the carrier's legal or claims department).
- **Coverage**: every policy in the insurance tower, its per-person limit, and what has already been paid or claimed against it (other claimants, prior settlements). The demand must fit within what remains.
- **Liens**: hospital and EMS liens (Prop. Code ch. 55), Medicare, Medicaid, ERISA or other health plans, PIP or workers' compensation subrogation. Get the current list from the lien work (`ef-liens-and-reductions`).
- **Liability evidence with Bates numbers**: crash report, video, photos, statements, admissions, deposition testimony, the carrier's own manuals, driver records.
- **Damages proof with Bates numbers**: medical and billing records (the Med Chron points to them; it is not proof) with paid-and-incurred amounts, any life care plan and economist report, wage and tax records, and the client's damages story (Client Evidence Checklist).
- **Case posture**: cause number, court and style if suit is filed; whether there are other claimants against the same limits.

Stop and ask the attorney before drafting the terms when: more than one claimant shares the limits; any insured to be released is unknown; a Medicare or Medicaid interest exists and no lien plan is in the file; or the per-person limit or the remaining limit is unknown and the attorney has not approved the "lesser of" form.

## Steps

1. **Confirm the case is ready, and open the draft file.** The firm's Case Checklist sends the demand only after the reports and records are in: police report, witness statements, records and billing affidavits. List anything still outstanding. A new demand is drafted in `MTD-YY.MM.DD Stowers Demand; <Recipient>`. To update a demand, copy the firm's file beside it as `MTD-` plus its exact file name and work in that copy; if it already exists, ask before replacing it.
2. **Fill the terms sheet** (`templates/demand-terms-sheet.md`) with the attorney's terms, the tower and the liens. Every limit cites its source (declarations page, disclosure, carrier letter).
3. **Facts and Admission.** Tell what happened in short, plain paragraphs, each fact cited. Put the insured's admissions first: crash report contributing factors, recorded or video statements, deposition answers. Label images `Figure N - <source>`.
4. **Evaluation of liability.** State the black-letter safety rules the insured broke (`references/safety-rules.md`, built the `ef-rules-and-themes` way), each with its source and the cited proof of the violation. Then the law, in the firm's order: negligence elements, the specific driving duties, proximate cause, foreseeability, then employer liability. Answer the defense's likely arguments (sudden emergency, comparative fault) briefly.
5. **Injuries & Treatment.** A. Mechanism of Injury and Course of Care, in date order, each visit cited to the provider's record (Bates or page); use the Med Chron to find it, never as the cite.
6. **Damages.** B. Past Medical Expenses (`Provider | Paid and Incurred` table with a total); C. Future Care (life care plan, nominal value); D. Loss of Future Earning Capacity & Loss of Services; E. Human damages. Use only sections the evidence supports.
7. **Write the opening last.** The offer, the value-proposition sentence, and the numbered reasons the offer is reasonable, ending with why the time to evaluate is adequate.
8. **Add the Stowers terms** (numbered 1-7 in the template) and the list of materials incorporated by reference, each with its Bates range.
9. **Verify** (below), then hand the draft and its open items to the attorney, with the citations routed through `ef-citation-check`.
10. **After the attorney sends it**: the person who sent it removes `MTD-` from the sent file's name (`YY.MM.DD Stowers Demand; <Recipient>`, with `YY.MM.DD Demand Cover Page; <Recipient>` for a cover page); you calendar the expiry and reminders (`ef-deadlines-dco`) and log every response.

## Playbook

The full rules are in `references/playbook.md`. Never miss these:

- **Offer the lesser of the amount or the remaining limits.** The firm's offer is always "the lesser of {{AMOUNT}} or the available remaining insurance policy limits", made for the per-person limit when the policy splits limits. It keeps the offer within limits even when the limit is unknown.
- **A full release of every insured, with liens handled.** The release covers all claims by, through or under the client against every insured. The firm adds a lien term: the client will indemnify the insured against liens, and hospital and provider liens are addressed in the settlement papers. A demand silent on liens can fail as a Stowers demand.
- **Sum certain, unconditional, inside coverage.** No term the carrier cannot meet alone (no confidentiality, no payment by others, no admission). Conditions beyond the firm's standard terms go to the attorney as open items.
- **A date and time certain.** The offer stays open until 5:00 p.m. Central on a stated date unless revoked in writing, and once it expires it is never made again. No Texas authority sets a minimum number of days; the attorney sets the time and the letter says why it is enough.
- **Tell the insured.** The letter asks that the insured be told of the demand and of the personal exposure, and invokes the insured's consent where the policy needs it.
- **Defects in writing, before expiry.** The letter asks the carrier and counsel to point out in writing, before the deadline, any way the demand fails Stowers, so the firm can cure it.
- **Liability is rules, not adjectives.** Each rule prescribes conduct, is easy to understand, cannot credibly be disputed, was violated, and matters. Then: "There is no excuse for the conduct."
- **Every fact and figure cites its Bates number.** Totals are recomputed from the records.
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Update a demand in a copy beside the firm's file, named `MTD-` plus its exact file name; if that copy exists, ask before replacing it. Never cite an `MTD-` file.
- **Leave out**: verdict reports, other firms' "comparable verdict" lists with party names, industry stories naming companies, and any figure, plan or fact from another client's matter.

## Output

Fill `templates/stowers-demand.md`; keep the terms sheet (`MTD-YY.MM.DD Memo; Stowers Terms Sheet - <Last>`) with it in the matter file. The draft's first line is:

`DRAFT - FOR ATTORNEY REVIEW - ef-stowers-demand v0.2.0`

The letter itself carries `CONFIDENTIAL - FOR SETTLEMENT PURPOSES ONLY` and a Re: block naming it a TRE 408 Stowers demand. The file is `MTD-YY.MM.DD Stowers Demand; <Recipient>` (`ef-house-style`), or for an update `MTD-` plus the firm's exact file name.

## Verify before you hand it over

Report each of these as confirmed, failed or unverified. Only an attorney turns an unverified item into confirmed.

- **Within limits**: the amount is at or under the cited per-person limit that remains on the date of the demand; prior payments and other claimants are accounted for.
- **Full release**: every insured is released; liens are addressed; any added condition is listed for the attorney.
- **Reasonable time**: the deadline is a date and time; the days it allows are stated; no rule of thumb is claimed as law.
- **Liability evidence attached**: every exhibit named in the letter is in this matter, current, and listed with its Bates range.
- **Clear liability**: each safety rule has a source and each violation a cite.
- Numbers add up: the paid-and-incurred table, the future-care total, and every figure in the opening match their sources.
- Every authority is verified in `references/authorities.md` or marked `[UNVERIFIED]`; none from the "do not cite" list in the playbook.
- The draft is in an `MTD-` file; for an update, the firm's earlier demand is unchanged.
- Nothing from another matter.

## Open items for attorney review

End every draft with this list: the amount, deadline and delivery to approve; limits and remaining limits not yet documented; insureds or carriers not confirmed; liens and any Medicare or Medicaid interest; conditions beyond the standard terms; facts without a Bates cite; citations still `[UNVERIFIED]`; and the expiry date to calendar.
